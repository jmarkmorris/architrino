"""Real growing modes and their closed-surface normal components on multiring equilibria."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from scipy.optimize import brentq
from modes import I,J,rot,ledger,modal_matrix,controls as mode_controls
from multirelease import cases,track_shapes,metrics
from release import LIB
from pathrelease import simulate
from search import OUT,PTR
import ctypes


def normals(c,shapes):
    r,z=c[:,0],c[:,2]
    out={}
    for k,d in shapes.items():
        if k=='sphere': v=np.column_stack([r,r*0,z])
        elif k=='oblate': v=np.column_stack([r/d[0]**2,r*0,z/d[1]**2])
        else:v=np.column_stack([r-d[0],r*0,z])
        out[k]=v/np.linalg.norm(v,axis=1)[:,None]
    return out


def solve(key,case):
    fam,sol,shapes=case;m=fam[1];c=np.array(sol['cyl']);q=np.array(sol['signs']);w=sol['w']
    reps=list(range(0,len(c),m));groups=len(reps)
    nrm=normals(c[reps],shapes);rows=[ledger(c,q,w,i)[1] for i in reps]
    record=[]
    for k in [0,m//2] if m%2==0 else [0]:
        M=modal_matrix(k,m,w,reps,rows)
        def determinant(l):
            matrix=M(np.atleast_1d(l));return np.linalg.det(matrix).real
        # Both selected sectors have real characters; scalar determinants are real.
        ls=np.geomspace(.0007,3.,680)
        ds=determinant(ls)
        for idx in np.flatnonzero(ds[:-1]*ds[1:]<0):
            val=brentq(lambda z:determinant(z)[0],ls[idx],ls[idx+1],xtol=1e-14)
            A=M(val)[0]
            _,s,vh=np.linalg.svd(A)
            v=vh[-1].conj()
            v*=np.exp(-1j*np.angle(v[np.argmax(abs(v))]))
            if s[-1]>2e-8 or max(abs(v.imag))>1e-7:continue
            v=v.real.reshape(groups,3)
            v/=np.max(np.linalg.norm(v,axis=1))
            normal={shape:float(np.max(np.abs(np.sum(N*v,axis=1)))) for shape,N in nrm.items()}
            record.append(dict(k=k,lambda_real=val,minimum_singular=float(s[-1]),
                        normal_component=normal,local_coefficients=v.tolist()))
    return dict(key=key,family=fam,shapes=shapes,roots=record)


def mode_release(key,case,mode,div,eps,sgn):
    fam,sol,shapes=case;m=fam[1];c=np.array(sol['cyl']);q=np.array(sol['signs']);w=sol['w'];P=2*np.pi/w;R=max(c[:,0])
    v=np.array(mode['local_coefficients']);k=mode['k'];lam=mode['lambda_real'];n=len(q)
    perturb=[]
    for j in range(n):
        g,offset=divmod(j,m)
        perturb.append(rot(c[j,1])@v[g]*np.cos(2*np.pi*k*offset/m))
    perturb=np.ascontiguousarray(np.array(perturb)*R*eps*sgn)
    dt=P/div;steps=2*div;stride=max(1,div//300);ns=steps//stride+3
    y=np.zeros((ns,n,6));t=np.zeros(ns);a=np.zeros((n,3));diag=np.zeros(8)
    st=LIB.release_paths(n,c,q,w,perturb,lam,dt,steps,stride,y,t,a,diag,-2,
                         np.zeros((n,10)),0.,0.,0.,0.,0.)
    nw=int(diag[1]);t=t[:nw];y=y[:nw]
    surf=track_shapes(y[:,:,:3],shapes)
    surface={k:metrics(t,v) for k,v in surf.items()}
    polar=np.stack([np.cos(c[:,1]+w*t[:,None]),np.sin(c[:,1]+w*t[:,None])],axis=2)
    ref=np.concatenate([polar*c[None,:,0,None],np.broadcast_to(c[None,:,2,None],(*polar.shape[:2],1))],axis=2)
    prediction=np.array([np.stack([rot(w*tt)@a for a in perturb])*np.exp(lam*tt) for tt in t])
    observed=y[:,:,:3]-ref
    fraction=np.max(np.linalg.norm(prediction,axis=2),axis=1)/R
    mask=(fraction>=5*eps)&(fraction<=.0005)
    rel=np.max(np.linalg.norm(observed[mask]-prediction[mask],axis=2),axis=1)/(R*fraction[mask]) if any(mask) else []
    tag=f'mode-release-{key}-{k}-{lam:.8f}-{sgn}-{div}'
    np.savez_compressed(OUT/f'{tag}.npz',t=t,x=y[:,:,:3],v=y[:,:,3:],prediction=prediction)
    return dict(key=key,tag=tag,mode=mode,div=div,eps=eps,sign=sgn,status=st,final_t=t[-1],
                matched_small_amplitude_relative_error=float(max(rel)) if len(rel) else None,
                max_field_speed=diag[4],min_delay=diag[5],surface=surface)


def controls():
    mode_controls()
    # At a torus tube top and outer equator the normals are respectively vertical and radial.
    n=normals(np.array([[2.,0.,.5],[2.5,0,0]]),{'torus':[2.,.5]})['torus']
    assert np.max(abs(n-[[0,0,1],[1,0,0]]))<1e-15
    # A single co-rotating exponential perturbation has a known tangent, then affine future.
    cyl=np.array([[1.,.3,0.]])
    kick=np.array([[.012,.004,-.009]])
    w=.27;lam=.19;h=.017;steps=60;stride=1
    y=np.zeros((63,1,6));t=np.zeros(63);a=np.zeros((1,3));d=np.zeros(8)
    st=LIB.release_paths(1,cyl,np.ones(1),w,kick,lam,h,steps,stride,y,t,a,d,-2,np.zeros((1,10)),0.,0.,0.,0.,0.)
    base=rot(.3)@np.array([1.,0.,0.]);x0=base+kick[0];v0=w*J@base+(lam*I+w*J)@kick[0]
    err=np.max(abs(y[:steps+1,0,:3]-(x0+t[:steps+1,None]*v0)))
    assert st==0 and err<1e-13
    print(json.dumps(dict(controls='pass',normal_projection='axis checked',rotating_perturbation_error=float(err))),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','scan','release'])
    p.add_argument('--workers',type=int,default=6);args=p.parse_args();controls()
    if args.mode=='controls':return
    cc=cases()
    if args.mode=='scan':jobs=list(cc.items());fn=solve
    else:
        jobs=[];fn=mode_release
        data=[json.loads(l) for l in (OUT/'multiple-modes-scan.jsonl').open()]
        for r in data:
            if r['key'] not in ['3a616b5d585c','1521937a0e2d','59f5faaa11ed']:continue
            if not r['roots']:continue
            modes=[max(r['roots'],key=lambda z:z['lambda_real']),
                   max(r['roots'],key=lambda z:max(z['normal_component'].values()))]
            used=set()
            for mode in modes:
                if mode['lambda_real'] in used:continue
                used.add(mode['lambda_real'])
                for div in [600,1200]:
                    for sign in [-1,1]:jobs.append((r['key'],cc[r['key']],mode,div,1e-5,sign))
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'multiple-modes-{args.mode}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(fn,*j) for j in jobs]
        for i,f in enumerate(as_completed(fs)):
            rec=f.result();dest.write(json.dumps(rec)+'\n');print(i+1,len(jobs),rec['key'],flush=True)


if __name__=='__main__':
    main()
