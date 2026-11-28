"""Independent all-member audit and unconstrained Cartesian releases of nonrigid periodic candidates."""
import argparse
import ctypes
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from scipy.optimize import brentq
from scipy.spatial.distance import pdist
from choreo import OUT,PI,unpack
from multirelease import metrics
from search import PTR

LIB=ctypes.CDLL(str(OUT/'choreo-release.dylib'))
LIB.choreo_release.argtypes=[ctypes.c_int,ctypes.c_int,PTR,PTR,PTR,ctypes.c_double,ctypes.c_double,
                  PTR,ctypes.c_double,ctypes.c_double,ctypes.c_int,ctypes.c_int,ctypes.c_double,PTR,PTR,PTR,PTR]
LIB.choreo_release.restype=ctypes.c_int


def embedding(m,twist):
    E=[];q=[]
    for j in range(m):
        for k in [0,1]:
            E.append([2*PI*j/m,(-1.)**j,PI*k,0,0,0,0,0,0,0])
            q.append(twist**j*(-1.)**k)
    return np.array(E),np.array(q)


def complex_coefficients(c):
    return np.column_stack([c[:,0],c[:,1::2]-1j*c[:,2::2]])


def curve(C,e,ph,order=0):
    coeff=C*(1j*np.arange(C.shape[1]))**order
    angles=np.asarray(ph)+e[2]
    val=np.polynomial.polynomial.polyval(np.exp(1j*angles),coeff.T).real
    return np.stack([val[0]*np.cos(e[0]),val[0]*np.sin(e[0]),val[1]*e[1]],axis=-1)


def all_curve(C,E,ph,order=0):
    return np.stack([curve(C,e,ph,order) for e in E],axis=-2)


def audit(rec,phases=17):
    H,m,twist=rec['H'],rec['m'],rec['twist'];c,w,_=unpack(H,np.array(rec['pars']));C=complex_coefficients(c)
    E,q=embedding(m,twist)
    upper=2*np.hypot(*(np.sum(abs(C),axis=1)))+1e-9
    maxres=0.;squares=[];needs=[];maxg=0.;mind=1.
    times=2*PI*(np.arange(phases)+.683)/phases
    n=len(E)
    for ph in times:
        X=all_curve(C,E,ph);want=w*w*all_curve(C,E,ph,2)
        field=np.zeros_like(X)
        # Solve all distinct ordered retarded events in a single vector bracket; each
        # component has its own endpoints and no Newton derivative or row sharing.
        ii,jj=np.where(~np.eye(n,dtype=bool))
        radii=np.full(len(ii),upper);lo=np.zeros_like(radii)
        cc=C[:, :, None];freq=np.arange(C.shape[1])[:,None]
        angles=E[jj,2]+ph
        ca,sa,zs=np.cos(E[jj,0]),np.sin(E[jj,0]),E[jj,1]
        def batch(t,derivative=False):
            # Polynomial Horner evaluation avoids sharing the collocation harmonic recurrence.
            z=np.exp(1j*(angles-w*t));co=C*(1j*np.arange(C.shape[1])) if derivative else C
            val=np.polynomial.polynomial.polyval(z,co.T).real
            return np.column_stack([ca*val[0],sa*val[0],zs*val[1]])
        for _ in range(54):
            mid=(lo+radii)/2
            g=mid-np.linalg.norm(X[ii]-batch(mid),axis=1)
            radii=np.where(g>=0,mid,radii);lo=np.where(g<0,mid,lo)
        lag=(lo+radii)/2
        r=X[ii]-batch(lag);norm=np.linalg.norm(r,axis=1)
        v=w*batch(lag,True)
        D=1-np.sum(r*v,axis=1)/norm
        weight=q[ii]*q[jj]/((1+norm*norm)**1.5*D)
        np.add.at(field,ii,weight[:,None]*r)
        err=np.linalg.norm(field-want,axis=1);maxres=max(maxres,float(max(err)))
        squares.extend(err**2);needs.extend(np.sum(want*want,axis=1))
        maxg=max(maxg,float(np.max(abs(lag-norm))));mind=min(mind,float(min(D)))
    norm=np.sqrt(np.mean(needs))
    return dict(phases=phases,ordered_rows=phases*n*(n-1),relative_rms=float(np.sqrt(np.mean(squares))/norm),
                maximum_relative=maxres/norm,max_root_defect=maxg,Dmin=mind)


def integrate(c,E,q,w,vmax,kick,gamma,h,steps,stride,retention):
    n=len(q);H=(c.shape[1]-1)//2;ns=steps//stride+3
    y=np.zeros((ns,n,6));t=np.zeros(ns);a=np.zeros((n,3));d=np.zeros(8)
    st=LIB.choreo_release(n,H,np.ascontiguousarray(c),np.ascontiguousarray(E),np.ascontiguousarray(q),w,vmax,
               np.ascontiguousarray(kick),gamma,h,steps,stride,retention,y,t,a,d)
    ns=int(d[1])
    if ns<1:raise RuntimeError(['bad history',st])
    return st,t[:ns],y[:ns],a,d


def controls():
    a=.31;alpha=.7;R=2.2;tau=2*a*np.cos(alpha/2);w=alpha/tau
    c=np.array([[R,a,0.],[0.,0.,a]])
    C=complex_coefficients(c);E,q=embedding(1,1)
    exact=-np.array([a*(1+np.cos(alpha)),0.,-a*np.sin(alpha)])/((1+tau*tau)**1.5*(1+w*a*a*np.sin(alpha)/tau))
    st,t,y,initial,_=integrate(c,E,q,w,w*a,np.zeros((2,3)),0.,.01,50,2,5.)
    err=float(max(abs(initial[0]-exact)));assert st==0 and err<2e-13
    st,t,y,_,_=integrate(c,E[:1],q[:1],w,w*a,np.zeros((1,3)),0.,.01,250,2,.3)
    expected=curve(C,E[0],0)+t[:,None]*w*curve(C,E[0],0,1)
    free=float(np.max(abs(y[:,0,:3]-expected)));assert st==0 and free<1e-13
    test=np.array([R,0.,np.log(a),np.log(w),0.,1.])
    rec={'H':1,'m':1,'twist':1,'pars':test}
    independent=audit(rec,15)
    rowscale=a*w*w
    mismatch=np.linalg.norm(exact+[rowscale,0.,0.])/rowscale
    assert abs(independent['relative_rms']-mismatch)<2e-13
    print(json.dumps(dict(controls='pass',independent_single_pair_residual_error=abs(independent['relative_rms']-mismatch),
                         release_first_row_error=err,single_member_horner_affine_error=free)),flush=True)


def nonlinear(index,rec,refine,eps,seed,periods):
    H,m=rec['H'],rec['m'];c,w,_=unpack(H,np.array(rec['pars']));C=complex_coefficients(c);E,q=embedding(m,rec['twist'])
    a=c[0,1];P=2*PI/w;n=len(q)
    h=min(P/600,rec['min_gap']*.23)/refine;steps=int(np.ceil(P*periods/h))
    stride=max(1,int(P/h/100))
    rnd=np.random.default_rng(seed).normal(size=(n,3));rnd-=rnd.mean(axis=0)
    kick=rnd*eps*a/np.max(np.linalg.norm(rnd,axis=1))
    rad=2*np.linalg.norm(np.sum(abs(C),axis=1))
    st,t,y,initial,d=integrate(c,E,q,w,rec['speed_bound'],kick,.3,h,steps,stride,3*rad)
    x=y[:,:,:3];ref=all_curve(C,E,w*t)
    fixed=np.max(np.linalg.norm(x-ref,axis=2),axis=1)/a
    phases=np.arange(8192)*2*PI/8192
    regular=all_curve(C,E,phases)
    ii,jj=np.triu_indices(n,1)
    refd=np.linalg.norm(regular[:,ii]-regular[:,jj],axis=2)
    # Distance derivative is at most twice the uniform member speed. Each phase
    # lies within pi/8192 of a sampled phase. This enlarges the exact distance range.
    margin=2*rec['speed_bound']/w*PI/8192
    lo=np.min(refd,axis=0)-margin;hi=np.max(refd,axis=0)+margin
    actual=np.linalg.norm(x[:,ii]-x[:,jj],axis=2)
    intrinsic=np.maximum(0.,np.maximum(np.max(actual-hi,axis=1),np.max(lo-actual,axis=1)))/a
    meridian=np.max(abs(-x[:,:,0]*np.sin(E[:,0])+x[:,:,1]*np.cos(E[:,0])),axis=1)/a
    nom=rec['geometry'];rho=np.linalg.norm(x[:,:,:2],axis=2);z=x[:,:,2]
    diffs={'fixed_phase':fixed,'shape_outside_all_nominal_phases':intrinsic,'original_meridian':meridian,
           'sphere_fraction':np.max(abs(np.hypot(rho,z)/nom['spherical_best_radius']-1),axis=1)}
    if nom['proper_torus']:
        diffs['torus_fraction']=np.max(abs(np.hypot(rho-nom['major'],z)/nom['tube']-1),axis=1)
    if nom['oblate']:
        v=nom['oblate'];diffs['oblate_level_fraction']=np.max(abs(np.hypot(rho/v['equator'],z/v['pole'])-1),axis=1)
    j=int(np.argmin(abs(t-P)))
    tag=f'choreo-release-{index}-{refine}-{eps}-{seed}-{periods}'
    np.savez_compressed(OUT/(tag+'.npz'),t=t,x=x,v=y[:,:,3:],nominal=ref,**diffs)
    return dict(tag=tag,index=index,n=n,refine=refine,eps=eps,seed=seed,period=P,step=h,accepted=int(d[0]),
          status=st,final_t=float(t[-1]),rows=int(d[6]),generated_rows=int(d[7]),all_history_after=rad+2*eps*a,
          root_defect=d[3],speed_bound=d[4],min_delay=d[5],one_period_time=t[j],one_period_discrepancy=fixed[j],
          phase_independent_distance_margin=margin/a,metrics={k:metrics(t,v) for k,v in diffs.items()})


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','audit','release','refine','long','dwell'])
    p.add_argument('--workers',type=int,default=6);args=p.parse_args();controls()
    if args.mode=='controls':return
    rows=[json.loads(l) for l in (OUT/'choreo-final.jsonl').open()]
    if args.mode=='audit':
        with (OUT/'choreo-independent.jsonl').open('w',buffering=1) as out:
            for r in rows:
                z=audit(r['refinements'][-1],49)
                out.write(json.dumps(dict(index=r['index'],**z))+'\n');print(r['index'],z,flush=True)
        return
    jobs=[]
    for r in rows:
        index=r['index'];z=r['refinements'][-1]
        if args.mode=='dwell':
            if index in [4,19]:
                for level,eps,seed in [(1,1e-5,123),(2,1e-5,123),(1,1e-5,231),(1,1e-6,123),(1,0.,123)]:
                    jobs.append((index,z,level,eps,seed,240))
        elif args.mode=='release':
            for eps in [0.,1e-5]:jobs.append((index,z,1,eps,123,8))
        elif args.mode=='long':
            for level,eps,seed in [(1,0.,123),(1,1e-5,123),(1,1e-5,231),(1,1e-6,123)]:
                jobs.append((index,z,level,eps,seed,70))
        elif index in [3,4,13,19]:
            for level,eps,seed in [(2,0.,123),(4,0.,123),(2,1e-5,123),(4,1e-5,123),(4,1e-6,123),(2,1e-5,231)]:
                jobs.append((index,z,level,eps,seed,8))
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'choreo-free-{args.mode}.jsonl').open('w',buffering=1) as out:
        fs=[ex.submit(nonlinear,*j) for j in jobs]
        for i,f in enumerate(as_completed(fs)):
            r=f.result();out.write(json.dumps(r)+'\n');print(i+1,len(fs),r['tag'],r['status'],flush=True)


if __name__=='__main__':main()
