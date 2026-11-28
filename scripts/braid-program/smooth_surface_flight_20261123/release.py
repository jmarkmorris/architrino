"""Independent research-only three-dimensional releases from analytic circular histories."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import ctypes
import json
import time
import numpy as np
from scipy.spatial.distance import pdist
from search import OUT, PTR

LIB=ctypes.CDLL(str(OUT/'release.dylib'))
LIB.release.argtypes=[ctypes.c_int,PTR,PTR,ctypes.c_double,PTR,ctypes.c_double,ctypes.c_double,
                      ctypes.c_int,ctypes.c_int,PTR,PTR,PTR,PTR]
LIB.release.restype=ctypes.c_int


def run(cyl,q,w,kick,gamma,h,steps,stride):
    cyl,kick,q=[np.ascontiguousarray(v,dtype=float) for v in (cyl,kick,q)]
    n=len(q); ns=steps//stride+3
    samples=np.zeros((ns,n,6)); times=np.zeros(ns); initial=np.zeros((n,3));diag=np.zeros(8)
    status=LIB.release(n,cyl,q,w,kick,gamma,h,steps,stride,samples,times,initial,diag)
    ns=int(diag[1]);return status,times[:ns],samples[:ns],initial,diag


def controls():
    # For one subwake member the future is straight whatever its smooth past.
    h=.013; steps=550; displacement=np.array([[.015,-.012,.036]])
    status,t,x,_,_=run([[.8,0,.32]],[1],.4,displacement,.3,h,steps,11)
    x0=np.array([.8,0,.32])+displacement[0]
    v0=np.array([0,.32,0])+.3*displacement[0]
    err_free=np.max(abs(x[:,0,:3]-(x0+t[:,None]*v0)))
    assert status==0 and err_free<4e-13
    r,b=1.7,.62
    cyl=[[r,0,.25],[r,np.pi/2+b*np.sqrt(2),.25]]
    expected=-np.array([r,-r,0])/((1+2*r*r)**1.5*(1+b/np.sqrt(2)))
    status,_,_,a,_=run(cyl,[1,-1],b/r,np.zeros((2,3)),0.,.005,5,1)
    err_row=float(np.max(abs(a[0]-expected)))
    assert status==0 and err_row<1e-13
    # The two repulsive endpoints and opposite centre balance at this separation.
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    cyl=[[r,0,0],[0,0,0],[r,np.pi,0]]
    status,t,x,_,diag=run(cyl,[1,-1,1],0.,np.zeros((3,3)),0.,.011,1400,5)
    err_static=float(np.max(abs(x-x[0])))
    assert status==0 and err_static<3e-12 and diag[7]>.7*diag[6]
    rec=dict(controls='pass',free_affine_error=float(err_free),moving_first_row_error=err_row,
             balanced_static_error=err_static,static_generated_rows=int(diag[7]))
    print(json.dumps(rec),flush=True)


def candidate(family,sol,perturb,eps,div,periods,seed=61123):
    cyl=np.array(sol['cyl']);q=np.array(sol['signs']);w=sol['w']
    scale=cyl[0,0];n=len(q);period=2*np.pi/w
    angle=cyl[:,1]
    if perturb=='generic':
        kick=np.random.default_rng(seed).normal(size=(n,3))
        kick-=np.mean(kick,axis=0)
    elif perturb=='alternating':
        kick=np.column_stack([q*np.cos(angle),q*np.sin(angle),np.zeros(n)])
    elif perturb=='vertical':
        kick=np.column_stack([np.zeros(n),np.zeros(n),q])
    elif perturb=='radial':
        kick=np.column_stack([np.cos(angle),np.sin(angle),np.zeros(n)])
    elif perturb=='none':
        kick=np.zeros((n,3))
    else:
        raise ValueError(perturb)
    kick*=eps*scale/max(1.,np.max(np.linalg.norm(kick,axis=1)))
    # The perturbed history displaces each member along a fixed inertial vector
    # with a decaying amplitude into its prescribed past. No kick at release.
    gamma=.3
    t0=time.monotonic()
    status,t,vals,first,diag=run(cyl,q,w,kick,gamma,period/div,round(periods*div),max(1,div//200))
    x=vals[:,:,:3];v=vals[:,:,3:]
    X0=np.column_stack([cyl[:,0]*np.cos(angle),cyl[:,0]*np.sin(angle),cyl[:,2]])
    shape0=pdist(X0)
    shape=np.array([max(abs(pdist(y)-shape0))/scale for y in x])
    rho=np.linalg.norm(x[:,:,:2],axis=2)
    z=x[:,:,2];h=abs(cyl[0,2]);rs=np.hypot(scale,h)
    oblate_eq=np.hypot(scale,h/.6)
    major=max(.75*scale,(scale**2+h**2)/(2*scale)+.25*scale) if h else .75*scale
    tube=np.hypot(scale-major,h)
    metrics=dict(shape=shape,sphere=np.max(abs(np.hypot(rho,z)-rs),axis=1)/rs,
                 oblate=np.max(abs(np.hypot(rho,z/.6)-oblate_eq),axis=1)/oblate_eq,
                 torus=np.max(abs(np.hypot(rho-major,z)-tube),axis=1)/scale,
                 circle=np.max(np.hypot(rho-scale,z-cyl[None,:,2]),axis=1)/scale,
                 centre=np.linalg.norm(np.mean(x,axis=1)-np.mean(X0,axis=0),axis=1)/scale)
    per=[]
    for label,M in metrics.items():
        thresholds={}
        for cut in [.0001,.001,.01,.05,.1,.25]:
            above=np.flatnonzero(M>=cut)
            if len(above):
                i=above[0]
                hit=t[0] if i==0 else np.interp(cut,M[i-1:i+1],t[i-1:i+1])
                thresholds[str(cut)]=float(hit)
        per.append((label,dict(max=float(np.max(M)),final=float(M[-1]),crossings=thresholds)))
    tag='-'.join(str(v) for v in [family[0],family[1],family[3],perturb,eps,div,periods,seed])
    np.savez_compressed(OUT/f'release-{tag}.npz',t=t,x=x,v=v,**metrics)
    return dict(tag=tag,family=family,pars=sol['pars'],seed=seed,period=period,perturb=perturb,
                eps=eps,div=div,periods=periods,status=status,final_t=float(t[-1]),rows=int(diag[6]),
                generated=int(diag[7]),Dmin=diag[2],max_root_defect=diag[3],certified_speed_bound=diag[4],
                min_delay=diag[5],first_a=first.tolist(),metrics=dict(per),
                shape_dimensions=dict(sphere=rs,oblate_eq=oblate_eq,oblate_polar=.6*oblate_eq,
                    torus_major=major,torus_tube=tube),seconds=time.monotonic()-t0)


def make_jobs(group):
    jobs=[]
    for line in (OUT/'family-search-14.jsonl').open():
        rec=json.loads(line);fam=rec['family']
        if not fam[2] or fam[-1]!=0 or fam[0] not in ('ring','rims'): continue
        sols=sorted((s for s in rec['roots'] if s['defect']<1e-10),key=lambda s:s['pars'][-1])
        if not sols: continue
        sol=sols[0]
        if group=='main' and fam[0]=='ring' and fam[1] in (4,6):
            for p,eps in [('none',0.),('generic',1e-5),('alternating',1e-5),('vertical',1e-5),('radial',1e-5)]:
                for div in (400,800,1600):
                    jobs.append((fam,sol,p,eps,div,4,61123))
        if group=='main' and fam[0]=='rims' and fam[1] in (4,6):
            for p,eps in [('none',0.),('generic',1e-5),('alternating',1e-5)]:
                for div in (400,800):
                    jobs.append((fam,sol,p,eps,div,4,61123))
        if group=='secondary' and fam[0]=='ring' and fam[1] in (8,12,16,24):
            for p,eps in [('generic',1e-5),('radial',1e-5)]:
                for div in (400,800):
                    jobs.append((fam,sol,p,eps,div,3,61123))
        if group=='amplitude' and fam[0]=='ring' and fam[1] in (4,6):
            for seed in [2,17,131,632,2111]:
                for eps in [1e-4,1e-5,1e-6]:
                    jobs.append((fam,sol,'generic',eps,1600,4,seed))
    return jobs


def main():
    p=argparse.ArgumentParser()
    p.add_argument('group',choices=['controls','main','secondary','amplitude'])
    p.add_argument('--workers',type=int,default=5)
    args=p.parse_args();controls()
    if args.group=='controls':return
    jobs=make_jobs(args.group)
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'release-{args.group}.jsonl').open('w',buffering=1) as out:
        fut=[ex.submit(candidate,*j) for j in jobs]
        for i,f in enumerate(as_completed(fut)):
            rec=f.result();out.write(json.dumps(rec)+'\n')
            print(i+1,len(jobs),rec['tag'],rec['status'],rec['final_t'],flush=True)


if __name__=='__main__':
    main()
