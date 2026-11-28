"""Free Cartesian tests of growing Floquet histories, including phase-independent shape diagnostics."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from choreo import PI,OUT,unpack
from choreo_free import LIB,PTR,embedding,complex_coefficients,all_curve,controls as prior_controls
from multirelease import metrics
LIB.choreo_mode_release.argtypes=[ctypes.c_int,ctypes.c_int,PTR,PTR,PTR,ctypes.c_double,ctypes.c_double,
    ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_double,PTR,PTR,ctypes.c_double,
    ctypes.c_int,ctypes.c_int,ctypes.c_double,PTR,PTR,PTR,PTR]
LIB.choreo_mode_release.restype=ctypes.c_int


def mode_vectors(coeff,k,E,w,t,lam):
    H=(coeff.shape[1]-1)//2
    S=np.exp(1j*np.outer(w*t,np.arange(-H,H+1)))
    vectors=np.einsum('tl,sld->tsd',S,coeff)
    a=np.stack([vectors[:,j%2] for j in range(len(E))],axis=1)*np.exp(1j*k*E[None,:,0])[:,:,None]
    ca,sa=np.cos(E[:,0]),np.sin(E[:,0]);xx=a[:,:,0].copy();yy=a[:,:,1].copy()
    a[:,:,0]=ca*xx-sa*yy;a[:,:,1]=sa*xx+ca*yy;a[:,:,2]*=E[None,:,1]
    return a*np.exp(lam*t)[:,None,None]


def integrate_mode(c,E,q,w,vbound,coeff,k,lam,scale,h,steps,stride,retain):
    n=len(q);H=(c.shape[1]-1)//2;K=(coeff.shape[1]-1)//2
    ns=steps//stride+3;y=np.zeros((ns,n,6));t=np.zeros(ns);initial=np.zeros((n,3));d=np.zeros(8)
    st=LIB.choreo_mode_release(n,H,np.ascontiguousarray(c),E,q,w,vbound,K,k,lam.real,lam.imag,scale,
        np.ascontiguousarray(coeff.real),np.ascontiguousarray(coeff.imag),h,steps,stride,retain,y,t,initial,d)
    ns=int(d[1])
    if not ns:raise RuntimeError(['inadmissible prehistory',st])
    return st,t[:ns],y[:ns],d


def controls():
    prior_controls()
    c=np.array([[2.,.14,0.],[0.,0.,.14]])
    E,q=embedding(1,1);E=E[:1];q=q[:1];w=.48
    coeff=np.zeros((2,3,3),complex);coeff[0]=[[.3+.2j,.2j,-.1],[.1,.2-.03j,.09],[.27j,.09,.04]]
    lam=.14+.23j;scale=.007;h=.02
    st,t,y,d=integrate_mode(c,E,q,w,.2,coeff,0,lam,scale,h,100,1,.2)
    C=complex_coefficients(c);base=all_curve(C,E,0.)
    xr=base+scale*mode_vectors(coeff,0,E,w,np.array([0.]),lam)[0].real
    filtered=coeff*(lam+1j*np.arange(-1,2)*w)[None,:,None]
    vr=w*all_curve(C,E,0.,1)+scale*mode_vectors(filtered,0,E,w,np.array([0.]),lam)[0].real
    err=float(np.max(abs(y[:,:,:3]-(xr[None,:,:]+t[:,None,None]*vr[None,:,:]))))
    assert st==0 and err<1e-13
    print(json.dumps(dict(controls='pass',single_member_floquet_affine_error=err)),flush=True)


def run(index,rec,mode,k,refine,eps):
    H,m=rec['H'],rec['m'];c,w,_=unpack(H,np.array(rec['pars']));E,q=embedding(m,rec['twist'])
    v=np.array(mode['coeff_real'])+1j*np.array(mode['coeff_imag']);a=c[0,1];P=2*PI/w
    deg,Q,gr,im,res=mode['values'][-1];lam=complex(gr,im)
    phase=np.linspace(0,P,513);env=mode_vectors(v,k,E,w,phase,0.)
    v/=np.max(np.linalg.norm(env,axis=2))
    freq=np.arange(-deg,deg+1)
    velocity_bound=eps*a*np.max(np.sum(np.linalg.norm(v,axis=2)*abs(lam+1j*w*freq)[None,:],axis=1))
    h=min(P/650,rec['min_gap']*.23)/refine
    steps=int(np.ceil(min(180*P,(np.log(.20/eps)+1.)/gr)/h));stride=max(1,int(P/h/75))
    C=complex_coefficients(c);diam=2*np.linalg.norm(np.sum(abs(C),axis=1))
    st,t,y,d=integrate_mode(c,E,q,w,rec['speed_bound']+velocity_bound,v,k,lam,eps*a,h,steps,stride,3*diam)
    x=y[:,:,:3];base=all_curve(C,E,w*t);pert=eps*a*mode_vectors(v,k,E,w,t,lam).real
    absolute=np.max(np.linalg.norm(x-base,axis=2),axis=1)/a
    pred=np.max(np.linalg.norm(pert,axis=2),axis=1)/a;envelope=eps*np.exp(gr*t)
    rel=np.max(np.linalg.norm(x-base-pert,axis=2),axis=1)/(a*envelope)
    mask=(envelope>=5*eps)&(envelope<.001)
    ii,jj=np.triu_indices(len(E),1)
    rr=all_curve(C,E,2*PI*np.arange(4096)/4096)
    dist=np.linalg.norm(rr[:,ii]-rr[:,jj],axis=2);margin=2*rec['speed_bound']/w*PI/4096
    lo=np.min(dist,axis=0)-margin;hi=np.max(dist,axis=0)+margin;dist=np.linalg.norm(x[:,ii]-x[:,jj],axis=2)
    intrinsic=np.maximum(0.,np.maximum(np.max(dist-hi,axis=1),np.max(lo-dist,axis=1)))/a
    mplane=np.max(abs(-x[:,:,0]*np.sin(E[:,0])+x[:,:,1]*np.cos(E[:,0])),axis=1)/a
    g=rec['geometry'];rho=np.linalg.norm(x[:,:,:2],axis=2);z=x[:,:,2]
    obs=dict(fixed=absolute,intrinsic_shape=intrinsic,plane=mplane,sphere=np.max(abs(np.hypot(rho,z)/g['spherical_best_radius']-1),axis=1))
    if g['proper_torus']:obs['torus']=np.max(abs(np.hypot(rho-g['major'],z)/g['tube']-1),axis=1)
    if g['oblate']:
        o=g['oblate'];obs['oblate']=np.max(abs(np.hypot(rho/o['equator'],z/o['pole'])-1),axis=1)
    boundary=np.max(np.linalg.norm(x[:,:,None]-x[0,None,:],axis=3),axis=(1,2));post=np.flatnonzero(t>boundary)
    tag=f'choreo-mode-{index}-{k}-{refine}-{eps}'
    np.savez_compressed(OUT/(tag+'.npz'),t=t,x=x,v=y[:,:,3:],base=base,prediction=pert,**obs)
    return dict(index=index,tag=tag,k=k,degree=deg,qnodes=Q,lambda_re=gr,lambda_im=im,eps=eps,refine=refine,
          Dmin=d[2],root_defect=d[3],maximum_speed_bound=d[4],min_delay=d[5],period=P,dt=h,final_t=t[-1],status=st,
          matched_early_max=float(np.max(rel[mask])) if np.any(mask) else None,matched_early_median=float(np.median(rel[mask])) if np.any(mask) else None,
          first_fully_evolved_sample=float(t[post[0]]) if len(post) else None,rows=int(d[6]),generated=int(d[7]),
          metrics={k:metrics(t,vals) for k,vals in obs.items()})


def chosen():
    opts={}
    for p in sorted(OUT.glob('choreo-floquet-*.jsonl')):
        for l in p.open():
            r=json.loads(l)
            for v in r['roots']:
                vals=v['values']
                if vals[-1][0]!=12 or len(vals)<3 or abs(vals[-1][2]-vals[-2][2])>2e-4:continue
                if r['index'] not in opts or vals[-1][2]>opts[r['index']][1]['values'][-1][2]:
                    opts[r['index']]=(r['k'],v)
    return opts


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','release','refine'])
    p.add_argument('--workers',type=int,default=5);args=p.parse_args();controls()
    if args.mode=='controls':return
    opts=chosen();jobs=[]
    for l in (OUT/'choreo-final.jsonl').open():
        r=json.loads(l);idx=r['index'];z=r['refinements'][-1];k,v=opts[idx]
        for lev,eps in ([(1,1e-5)] if args.mode=='release' else [(2,1e-5),(2,1e-6)]):
            jobs.append((idx,z,v,k,lev,eps))
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'choreo-mode-{args.mode}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(run,*j) for j in jobs]
        for i,f in enumerate(as_completed(fs)):
            r=f.result();dest.write(json.dumps(r)+'\n');print(i+1,len(fs),r['tag'],r['matched_early_max'],flush=True)


if __name__=='__main__':main()
