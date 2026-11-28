"""Free 3D releases around the separated-circle family with full complex-mode histories."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from search import OUT
from modes import J,rot
from multirelease import metrics
from pathrelease import LIB,controls as path_controls


def evolve(c,q,w,amp,alpha,nu,dt,steps,stride,retention,limit):
    n=len(q);ns=steps//stride+3
    y=np.zeros((ns,n,6));t=np.zeros(ns);a=np.zeros((n,3));d=np.zeros(8)
    imaginary=np.zeros((n,10));imaginary[:,:3]=amp.imag
    kick=np.ascontiguousarray(amp.real)
    status=LIB.release_paths(n,c,q,w,kick,alpha,dt,steps,stride,y,t,a,d,-3,imaginary,0.,nu,0.,retention,limit)
    nw=int(d[1])
    if not nw:raise ValueError(['unavailable history',status])
    return status,t[:nw],y[:nw],d


def controls():
    path_controls()
    # A free point whose prescribed past has a rotating and exponentially modulated
    # complex displacement transitions onto the exact tangent of that prescribed past.
    c=np.array([[.8,.21,.7]]);q=np.ones(1);w=.37;a=.17;nu=.61
    p=np.array([[.017+.008j,-.005+.02j,.011-.007j]])
    status,t,y,_=evolve(c,q,w,p,a,nu,.012,200,2,1.,0.)
    base=rot(.21)@np.array([.8,0.,.7])
    x0=base+p.real[0];v0=w*J@(base+p.real[0])+a*p.real[0]-nu*p.imag[0]
    err=float(np.max(abs(y[:,0,:3]-x0-t[:,None]*v0)))
    assert status==0 and err<2e-13
    guarded,*_=evolve(c,q,w,p,a,nu,.012,200,2,1.,.001)
    assert guarded==6
    print(json.dumps(dict(controls='pass',known_complex_history_affine_error=err,
                          known_circle_departure_status=guarded)),flush=True)


def solve(rec,mode,kind,refine,eps,seed):
    n=rec['n'];c=np.array(rec['cyl']);q=np.array(rec['signs']);a=float(rec['radius']);L=float(rec['separation'])
    w=float(rec['omega']);P=2*np.pi/w;nu=mode['lam_im'];alpha=mode['lam_re']
    if kind=='mode':
        coeff=np.array(mode['local_re'])+1j*np.array(mode['local_im'])
        perturb=np.array([rot(c[j,1])@coeff[j//2]*(-1)**((j%2)*mode['k']) for j in range(4)])
        # Vary the mode phase continuously so different quadratures are also sampled.
        perturb*=np.exp(1j*seed)
    elif kind=='random':
        perturb=np.random.default_rng(seed).standard_normal((4,3)).astype(complex)
        perturb-=np.mean(perturb,axis=0)
    else:perturb=np.zeros((4,3),complex)
    perturb*=eps*a/max(1.,max(np.linalg.norm(perturb,axis=1)))
    h=min(P/(400*refine),.65*a/refine)
    tmax=(np.log(.25/max(1e-8,eps))+3)/alpha if eps else (np.log(.25/1e-5)+3)/alpha
    strides=max(1,int(P/h/40))
    st,t,y,d=evolve(c,q,w,perturb,alpha if kind=='mode' else .3,nu if kind=='mode' else 0.,
                    h,int(np.ceil(tmax/h)),strides,4*L+3*P,.25)
    z=y[:,:,:3];ph=c[None,:,1]+w*t[:,None]
    ref=np.stack([a*np.cos(ph),a*np.sin(ph),np.broadcast_to(c[None,:,2],ph.shape)],axis=2)
    rho=np.linalg.norm(z[:,:,:2],axis=2)
    distance=np.max(np.hypot(rho-a,z[:,:,2]-c[None,:,2]),axis=1)/a
    sphere=np.max(abs(np.linalg.norm(z,axis=2)/np.hypot(a,L/2)-1),axis=1)
    centre=(z[:,::2]+z[:,1::2])/2
    centre_shift=np.max(np.linalg.norm(centre-c[None,::2,2,None]*[0,0,1],axis=2),axis=1)/a
    baseline_dist=np.max(np.linalg.norm(z-ref,axis=2),axis=1)/a
    matched=None
    if kind=='mode':
        exponential=np.exp((alpha+1j*nu)*t)
        prediction=(exponential[:,None,None]*perturb[None,:,:]).real
        cp=np.cos(w*t)[:,None];sp=np.sin(w*t)[:,None]
        px=prediction[:,:,0].copy()
        prediction[:,:,0]=cp*px-sp*prediction[:,:,1]
        prediction[:,:,1]=sp*px+cp*prediction[:,:,1]
        predicted=np.max(np.linalg.norm(prediction,axis=2),axis=1)/a
        mask=(predicted>=5*eps)&(eps*np.exp(alpha*t)<.001)
        if any(mask):
            error=np.max(np.linalg.norm(z[mask]-ref[mask]-prediction[mask],axis=2),axis=1)
            matched=float(np.max(error/(a*eps*np.exp(alpha*t[mask]))))
    tag=f'separated-release-{n}-{kind}-{refine}-{eps}-{seed}'
    np.savez_compressed(OUT/f'{tag}.npz',t=t,x=z,v=y[:,:,3:],circle=distance,sphere=sphere,centre=centre_shift)
    return dict(tag=tag,n=n,kind=kind,refine=refine,eps=eps,seed=seed,status=st,dt=h,period=P,
                final_t=t[-1],accepted=int(d[0]),rows=int(d[6]),generated=int(d[7]),max_root_defect=d[3],
                certified_speed=d[4],Dmin=d[2],min_delay=d[5],growth=[alpha,nu],small_mode_envelope_error=matched,
                circle=metrics(t,distance),sphere=metrics(t,sphere),centre=metrics(t,centre_shift),
                position=metrics(t,baseline_dist))


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','screen','refine','deep'])
    p.add_argument('--workers',type=int,default=6);args=p.parse_args();controls()
    if args.mode=='controls':return
    rs={v['n']:v for l in (OUT/'separated-32.jsonl').open() if (v:=json.loads(l))}
    modes={}
    for l in (OUT/'separated-modes-12.jsonl').open():
        r=json.loads(l)
        roots=[dict(**v,k=s['k']) for s in r['sectors'] for v in s['roots'] if v['lam_im']>0]
        modes[r['n']]=max(roots,key=lambda j:j['lam_re'])
    if args.mode=='screen':
        jobs=[(rs[k],modes[k],kind,1,eps,seed) for k in [1,2,3] for kind,eps,seed in
            [('mode',1e-5,0),('mode',1e-5,1),('random',1e-5,17),('none',0.,0)]]
    elif args.mode=='refine':
        jobs=[(rs[k],modes[k],kind,ref,eps,seed) for k in [1,2,3] for kind,ref,eps,seed in
            [('mode',2,1e-5,0),('mode',2,1e-6,0),('random',2,1e-5,17),('none',2,0.,0)]]
    else:
        jobs=[(rs[k],modes[k],'mode',ref,1e-5,0) for k in [4,5] for ref in [1,2]]
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'separated-release-{args.mode}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(solve,*j) for j in jobs]
        for i,f in enumerate(as_completed(fs)):
            r=f.result();dest.write(json.dumps(r)+'\n');print(i+1,len(fs),r['tag'],r['status'],flush=True)


if __name__=='__main__':main()
