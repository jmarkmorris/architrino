"""Unconstrained Cartesian releases prepared on a prescribed catalogue surface."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed

import numpy as np
from choreo import OUT,PI,basis
from polar_path import direct
from tangent_surface_branch import chart,frame,init
from twisted_release import free,controls as previous_controls


def cartesian(kind,angles,R,f,phi):
    th,az=np.einsum('pk,dk->dp',basis((angles.shape[1]-1)//2,phi)[0],angles)
    rho=R*(1+f*np.cos(th)) if kind==2 else R*np.sin(th)
    z=R*f*(np.sin(th) if kind==2 else np.cos(th))
    return np.column_stack((rho*np.cos(az),rho*np.sin(az),z))


def convert(kind,angles,R,f,H=12):
    N=256
    phi=2*PI*np.arange(N)/N
    c=2*np.fft.rfft(cartesian(kind,angles,R,f,phi),axis=0)[:H+1].T/N
    out=np.zeros((3,2*H+1))
    out[:,0]=c[:,0].real/2
    out[:,1::2]=c[:,1:].real
    out[:,2::2]=-c[:,1:].imag
    test=2*PI*(np.arange(N)+.4)/(N+1)
    err=np.max(np.linalg.norm(cartesian(kind,angles,R,f,test)-np.einsum('pk,dk->pd',basis(H,test)[0],out),axis=1))
    return out,err


def controls():
    previous_controls()
    fa=(4,-1,2,-1)
    for kind in [0,1,2]:
        u=init(kind,fa,2,[2.,.5,1.75,.56,.03],1,.15,1)
        c,R,A,w,s,f,v=chart(kind,2,u)
        z,err=convert(kind,c,R,f)
        E,q=frame(*fa)
        st,Y,req,acc,d=direct(kind,c,E,q,list(range(8)),np.array([0.]),R,R*w,R*s,f)
        fam=(fa[0],fa[1],fa[3],fa[2])
        status,t,y,actual,D=free(z,w,s,fam,np.zeros((8,3)),.005,2,1,.2,0,1,0)
        independent=np.max(abs(actual-acc[0]/R))
        assert st==status==0 and err<2e-14 and independent<7e-14,(st,status,err,independent)
    # An oblate pole and equator give unit quadratic radius.
    assert np.allclose(np.hypot([2.,0.],np.array([0.,.8])/.4),2.)
    print('Known oblate axes and independent three-surface full Cartesian release rows passed.',flush=True)


def selected(H,per):
    allrows=[r for l in (OUT/f'meridian-catalogue-{H}.jsonl').open() for r in json.loads(l)['best']]
    out=[]
    for k in [0,1,2]:
        rows=sorted([z for z in allrows if z['kind']==k],key=lambda z:z['rms'])
        out.extend(rows[:per])
    return out


def run(i,z,level,epsilon,seed,turns,comparison):
    kind=z['kind'];m,tw,k,flip=z['family'];H=z['H']
    c,R,A,w,s,f,v=chart(kind,H,np.array(z['pars']));C,err=convert(kind,c,R,f)
    assert err<3e-13
    if 'isolated' in comparison:m=1
    if 'planar' in comparison:
        C[2,1:]=0.
        flip=1
    P=2*PI/w
    kick=np.random.default_rng(seed).normal(size=(2*m,3))
    if 'planar' in comparison:kick[:,2]=0.
    kick-=kick.mean(axis=0)
    kick*=epsilon*A/max(np.linalg.norm(kick,axis=1))
    major=R if kind==2 else -1/f
    size=R*f if kind==2 else R
    status,t,y,acc,d=free(C,w,s,(m,tw,flip,k),kick,P/(160*level),turns*160*level,4*level,.3,major,size,.01)
    x=y[:,:,:3];rho=np.linalg.norm(x[:,:,:2],axis=2)
    distance=np.hypot(rho-R,x[:,:,2]) if kind==2 else np.hypot(rho,x[:,:,2]/f)
    error=np.max(abs(distance-size),axis=1)
    def first(b):
        hits=np.flatnonzero(error>=b)
        if not len(hits):return None
        j=hits[0]
        return t[j]/P if j==0 else np.interp(b,error[j-1:j+1],t[j-1:j+1])/P
    relative=x[:,::2,:]-x[:,1::2,:]
    angle=np.unwrap(np.arctan2(relative[:,:,1],relative[:,:,0]),axis=0)
    projected_revs=(angle-angle[0])/(2*PI)
    normal_shift=np.max(abs(x[:,:,2]-x[0,:,2]),axis=1)
    pairgap=np.linalg.norm(relative,axis=2).max(axis=1)
    paircenter=(x[:,::2,:]+x[:,1::2,:])/2
    drift=np.max(np.linalg.norm(paircenter-paircenter[0],axis=2),axis=1)
    label='' if comparison=='full' else '-'+comparison
    np.savez_compressed(OUT/f'catalogue-free-{H}-{i}-{level}-{epsilon}-{seed}{label}.npz',turn=t/P,error=error,local=error/A,
                         min_revs=projected_revs.min(1),max_revs=projected_revs.max(1),max_pair_gap=pairgap,max_midpoint_drift=drift,max_z_shift=normal_shift)
    return dict(index=i,H=H,kind=kind,comparison=comparison,active_members=2*m,local_revolutions_at_end=projected_revs[-1].tolist(),family=z['family'],scaled_rms=z['rms'],A=A,R=R,f=f,level=level,epsilon=epsilon,
                seed=seed,status=status,turn=t[-1]/P,local_first_1pct=first(.01*A),local_first_10pct=first(.1*A),
                local_first_100pct=first(A),surface_first_1pct=first(.01*size),phase_interpolation_maximum=err,
                root_residual=d[3],within_stage=int(d[8]),root_count=int(d[6]))


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','release']);p.add_argument('--H',type=int,default=2);p.add_argument('--per',type=int,default=2);p.add_argument('--workers',type=int,default=3);p.add_argument('--level',type=int,default=1);p.add_argument('--epsilon',type=float,default=0.);p.add_argument('--seed',type=int,default=123);p.add_argument('--turns',type=int,default=320);p.add_argument('--indices',type=int,nargs='*');p.add_argument('--comparison',choices=['full','planar','isolated','isolated-planar'],default='full');a=p.parse_args()
    controls()
    if a.mode=='controls':return
    jobs=[(i,z,a.level,a.epsilon,a.seed,a.turns,a.comparison) for i,z in enumerate(selected(a.H,a.per)) if not a.indices or i in a.indices]
    tag='-'.join(map(str,a.indices or ['all']))
    if a.comparison!='full':tag+='-'+a.comparison
    with ProcessPoolExecutor(max_workers=a.workers) as ex,(OUT/f'catalogue-free-{a.H}-{tag}-{a.level}-{a.epsilon}-{a.seed}.jsonl').open('w',buffering=1) as f:
        fs=[ex.submit(run,*j) for j in jobs]
        for ft in as_completed(fs):
            r=ft.result();f.write(json.dumps(r)+'\n');print(r,flush=True)
if __name__=='__main__':main()
