"""Whole-period residual search for six freely interacting members on named curved surfaces."""
import argparse
import ctypes
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from scipy.optimize import least_squares
from search import OUT,PTR,field,controls as rigid_controls

LIB=ctypes.CDLL(str(OUT/'pathfield.dylib'))
LIB.pathfield.argtypes=[ctypes.c_int,ctypes.c_int,PTR,PTR,ctypes.c_double,ctypes.c_double,
                        ctypes.c_int,PTR,PTR,PTR]
LIB.pathfield.restype=ctypes.c_int
PI=np.pi


def geometry(fam,v):
    surface,sense,polarity,poloidal,toroidal,opposite=fam
    R,b=np.exp(v[:2]);dimension=v[2];phases=[0.,v[3],v[4]]
    normals=[0,2*PI/3,4*PI/3]
    speeds=[1,1,sense]; rows=[]
    polarities=[[1,-1]]*3 if polarity=='dipoles' else [[1,1],[-1,-1],[1,-1]]
    q=np.array(polarities,dtype=float).flatten()
    if surface in ('sphere','oblate'):
        zscale=.6 if surface=='oblate' else 1.
        for alpha,shift,speed in zip(normals,phases,speeds):
            a=np.array([np.cos(dimension)*np.cos(alpha),np.cos(dimension)*np.sin(alpha),-np.sin(dimension)*zscale])
            c=np.array([-np.sin(alpha),np.cos(alpha),0.])
            e=a*np.cos(shift)+c*np.sin(shift)
            f=-a*np.sin(shift)+c*np.cos(shift)
            for sign in [1,-1]:
                rows.append([0.,0.,0.,*(e*sign),*(f*sign),speed])
        rate=b;kind=0;vbound=1.
    else:
        for alpha,shift,speed in zip(normals,phases,speeds):
            for member in range(2):
                rows.append([alpha+member*opposite*PI,shift+member*PI,toroidal,
                             speed*poloidal,dimension,0.,0.,0.,0.,0.])
        vbound=np.hypot((1+dimension)*toroidal,dimension*poloidal)
        rate=b/vbound;kind=1
    return R,b,rate,kind,np.ascontiguousarray(rows),q,vbound


def path(coef,kind,phases):
    t=np.asarray(phases)[:,None]
    if kind==0:
        speed=coef[None,:,9];ang=t*speed;c=np.cos(ang)[:,:,None];s=np.sin(ang)[:,:,None]
        dis=coef[None,:,3:6]*c+coef[None,:,6:9]*s
        return (coef[None,:,:3]+dis,speed[:,:,None]*(-coef[None,:,3:6]*s+coef[None,:,6:9]*c),
                -speed[:,:,None]**2*dis)
    a=coef[None,:,0]+t*coef[None,:,2];b=coef[None,:,1]+t*coef[None,:,3]
    p=coef[None,:,2];q=coef[None,:,3];s=coef[None,:,4]
    ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b)
    rho=1+s*cb;vr=-s*q*sb;vt=rho*p;ar=-s*q*q*cb-rho*p*p;at=2*vr*p
    return (np.stack([rho*ca,rho*sa,s*sb],axis=2),
            np.stack([vr*ca-vt*sa,vr*sa+vt*ca,s*q*cb],axis=2),
            np.stack([ar*ca-at*sa,ar*sa+at*ca,-s*q*q*sb],axis=2))


def direct(kind,coef,q,R,rate,phases):
    n=len(q);phases=np.ascontiguousarray(phases,dtype=float)
    out=np.zeros((len(phases),n,3));diag=np.zeros(3)
    status=LIB.pathfield(n,kind,coef,q,R,rate,len(phases),phases,out,diag)
    return status,out,diag


def whole(fam,v,phases,full=False):
    R,b,rate,kind,c,q,vbound=geometry(fam,v)
    status,residual,diag=direct(kind,c,q,R,rate,phases)
    if status:
        if full:return None
        return np.full((len(phases)*6*3,),10.,dtype=float)
    x,velocity,a=path(c,kind,phases)
    normalizer=np.sqrt(np.mean(np.sum(a*a,axis=2)))
    defect=residual/normalizer
    if not full:return defect.flatten()
    # A speed-based lower bound on all instantaneous pair distances between phase samples.
    gaps=np.linalg.norm(x[:,:,None,:]-x[:,None,:,:],axis=3)[:,np.triu_indices(len(q),1)[0],np.triu_indices(len(q),1)[1]]
    return dict(family=fam,pars=v.tolist(),phase_samples=len(phases),R=R,rate=rate,omega=rate/R,
                speed_upper=b,kind=kind,coefs=c.tolist(),signs=q.tolist(),Dmin=diag[0],root_defect=diag[2],
                min_gap_sampled=float(gaps.min()),min_gap_lower=float(gaps.min()-vbound*2*PI/len(phases)),
                pair_distance_variation=float(np.max(np.ptp(gaps,axis=0))),
                rms_relative=float(np.sqrt(np.mean(np.sum(defect**2,axis=2)))),
                maximum_relative=float(np.max(np.linalg.norm(defect,axis=2))),
                maximum_per_phase=np.max(np.linalg.norm(defect,axis=2),axis=1).tolist())


def controls():
    rigid_controls()
    # Equal co-rotation on a single unit circle reproduces analytic constructed moving row.
    R,b=1.7,.62;phi=PI/2+b*np.sqrt(2)
    coef=np.array([[0,0,0,1,0,0,0,1,0,1],[0,0,0,np.cos(phi),np.sin(phi),0,-np.sin(phi),np.cos(phi),0,1]],float)
    q=np.array([1,-1],float)
    st,y,_=direct(0,coef,q,R,b,[0]);expected=-np.array([R,-R,0])/((1+2*R*R)**1.5*(1+b/np.sqrt(2)))
    expected=expected*R/b**2+np.array([1.,0,0])
    err=np.max(abs(y[0,0]-expected))
    assert st==0 and err<1e-13
    # A lone toroidal winding has zero interaction. Its residual is -U'' exactly.
    co=np.array([[.3,.18,1.,-2.,.4,0,0,0,0,0]])
    t=np.array([.17,1.28,2.7])
    st,z,_=direct(1,co,np.ones(1),1.3,.22,t)
    exact=path(co,1,t)[2]
    e=np.max(abs(z+exact))
    assert st==0 and e<1e-13
    print(json.dumps(dict(controls='pass',constructed_sharp_row_error=err,
                          toroidal_derivative_error=e)),flush=True)


def families():
    for surf in ('sphere','oblate'):
        for sense in [-1,1]:
            for pol in ['dipoles','mixed']:yield (surf,sense,pol,1,0,0)
    for n,p in [(1,0),(1,1),(2,1),(1,2)]:
        for opp in [0,1]:
            for sense in [-1,1]:
                for pol in ['dipoles','mixed']:yield ('torus',sense,pol,n,p,opp)


def solve(fam,nstarts,seed):
    rng=np.random.default_rng(seed);torus=fam[0]=='torus'
    lo=[np.log(.15),np.log(.06),.15 if torus else PI/9,-2*PI,-2*PI]
    hi=[np.log(11.),np.log(.93),.78 if torus else 4*PI/9,2*PI,2*PI]
    phases=2*PI*np.arange(9)/9+.071
    heldout=2*PI*(np.arange(192)+.437)/192
    candidates=[]
    for trial in range(nstarts):
        initial=rng.uniform(lo,hi)
        out=least_squares(lambda v:whole(fam,v,phases),initial,bounds=(lo,hi),max_nfev=80,
                          ftol=1e-7,xtol=1e-7,gtol=1e-7)
        rec=whole(fam,out.x,heldout,True)
        if rec is None or rec['min_gap_lower']<.025 or rec['pair_distance_variation']<.15:continue
        rec['train_rms']=float(np.sqrt(3*np.mean(out.fun**2)))
        candidates.append(rec)
    good=sorted(candidates,key=lambda r:r['rms_relative'])
    return dict(family=fam,nstarts=nstarts,seed=seed,eligible=len(candidates),best=good[:3])


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','search'])
    p.add_argument('--workers',type=int,default=6);p.add_argument('--starts',type=int,default=10)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    jobs=[(f,args.starts,113611+243*i) for i,f in enumerate(families())]
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'nonrigid-{args.starts}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(solve,*j) for j in jobs]
        for i,f in enumerate(as_completed(fs)):
            rec=f.result();dest.write(json.dumps(rec)+'\n')
            print(i+1,len(jobs),rec['family'],len(rec['best']),flush=True)


if __name__=='__main__':
    main()
