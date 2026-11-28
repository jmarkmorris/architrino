"""Unrestricted Cartesian continuations of the traveling-phase relative-periodic histories."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from choreo import OUT,PI,PTR
from twisted_meridian import chart,field,vbound
from twisted_stability import material,controls as field_controls
from choreo_overlap import LIB as old

def prepare():
    lib=ctypes.CDLL(str(OUT/'twisted-release.dylib'));fn=lib.twisted_dense_free
    fn.argtypes=old.choreo_dense_release.argtypes;fn.restype=ctypes.c_int;return fn
def free(c,w,s,fam,kick,h,steps,stride,gamma,major,tube,limit):
    m,tw,flip,k=fam;n=2*m;E=[];q=[]
    for j in range(m):
        for side in [0,1]:
            a=2*PI*j/m;E.append([a,flip**j,k*a+PI*side,s/w,0,0,0,0,0,0]);q.append(tw**j*(-1)**side)
    E=np.array(E,float);q=np.array(q,float);ns=steps//stride+4;y=np.zeros((ns,n,6));ts=np.zeros(ns);A=np.zeros((n,3));D=np.zeros(11);v=vbound(c,w,s)
    S=prepare()(n,(c.shape[1]-1)//2,np.ascontiguousarray(c),E,q,w,v,kick,gamma,h,steps,stride,max(70.,6*np.linalg.norm(c[:,0])),major,tube,limit,y,ts,A,D)
    return S,ts[:int(D[1])],y[:int(D[1])],A,D
def controls():
    field_controls();c=np.array([[2.,.15,0.,.01,.02],[0.,.03,.04,.02,-.03],[.2,-.04,.11,.01,.01]]);w=.92;s=.037;fam=(4,-1,-1,1)
    st,t,y,A,d=free(c,w,s,fam,np.zeros((8,3)),.002,2,1,.2,0,1,0.)
    _,F,_,_=field(fam,2,c,w,s,np.array([0.]),False);_,_,acc=material(c,w,s,np.array([0.]))
    assert st==0 and max(abs(A[0]-F[0]-acc[0]))<2e-13
    p=0.0;target=np.array([2.16,.05,.17]);assert max(abs(y[0,0,:3]-c[:,0]-c[:,1::2].sum(1)))<1e-14
    print(json.dumps(dict(controls='pass',all_roots_at_release=8*7,independent_field_error=max(abs(A[0]-F[0]-acc[0])))),flush=True)
def selected(H,limit):
    rows=[z for l in (OUT/f'meridian-twisted-{H}.jsonl').open() for z in json.loads(l)['best'] if z['projected_max']<1e-5 and z['proper']]
    rows.sort(key=lambda z:z['max_tube_fraction']);out=[]
    for z in rows:
        if any(max(abs(z['omega']-r['omega']),abs(z['mean_radius']-r['mean_radius']),abs(abs(z['mean_height'])-abs(r['mean_height'])))<1e-4 for r in out):continue
        out.append(z)
        if len(out)==limit:break
    return out
def run(i,z,level,eps,seed,turns):
    fam=z['family'];c,w,s,_=chart(z['H'],np.array(z['pars']),fam[2]);P=2*PI/w;n=2*fam[0]
    rnd=np.random.default_rng(seed).normal(size=(n,3));rnd-=rnd.mean(axis=0);rnd*=eps*c[0,1]/max(np.linalg.norm(rnd,axis=1))
    h=P/(160*level);major,tube=z['major'],z['tube']
    st,t,y,A,d=free(c,w,s,fam,rnd,h,turns*160*level,4*level,.3,major,tube,.01)
    x=y[:,:,:3];rho=np.linalg.norm(x[:,:,:2],axis=2);miss=np.max(abs(np.hypot(rho-major,x[:,:,2])/tube-1),axis=1)
    hits=np.flatnonzero(miss>=.01);hit=None
    if len(hits):
        k=hits[0];hit=t[k]/P if k==0 else np.interp(.01,miss[k-1:k+1],t[k-1:k+1])/P
    np.savez_compressed(OUT/f'travel-release-{i}-{level}-{eps}-{seed}.npz',t=t,miss=miss)
    return dict(index=i,family=fam,H=z['H'],level=level,epsilon=eps,seed=seed,status=st,turns=t[-1]/P,first_one_percent_turn=hit,amplitude=c[0,1],spin=s,nominal_max_fraction=z['max_tube_fraction'],ending_fraction=miss[-1],max_root_resid=d[3],arrivals=int(d[6]),within_stage=int(d[8]))
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','release']);p.add_argument('--level',type=int,default=1);p.add_argument('--workers',type=int,default=3);p.add_argument('--limit',type=int,default=5);p.add_argument('--H',type=int,default=48);p.add_argument('--epsilon',type=float,default=1e-5);p.add_argument('--seed',type=int,default=123);p.add_argument('--horizon',type=int,default=320);p.add_argument('--indices',type=int,nargs='*');a=p.parse_args();controls()
    if a.mode=='controls':return
    jobs=[(i,z,a.level,a.epsilon,a.seed,a.horizon) for i,z in enumerate(selected(a.H,a.limit)) if not a.indices or i in a.indices]
    tag='-'.join(map(str,a.indices or ['all']))
    with ProcessPoolExecutor(max_workers=a.workers) as ex,(OUT/f'travel-release-{a.H}-{tag}-{a.level}-{a.epsilon}-{a.seed}.jsonl').open('w',buffering=1) as f:
        fs=[ex.submit(run,*j) for j in jobs]
        for i,ft in enumerate(as_completed(fs)):
            z=ft.result();f.write(json.dumps(z)+'\n');print(i+1,len(fs),z,flush=True)
if __name__=='__main__':main()
