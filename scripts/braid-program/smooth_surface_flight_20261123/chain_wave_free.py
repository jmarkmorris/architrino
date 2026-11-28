"""Unrestricted Cartesian releases of the candidate stationary-midpoint five-member breather."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np

from search import OUT,PTR
from chain_breather import independent

LIB=ctypes.CDLL(str(OUT/'chain-wave-release.dylib'))
LIB.chain_wave_release.argtypes=[ctypes.c_int,ctypes.c_int,PTR,PTR,ctypes.c_double,ctypes.c_double,PTR,ctypes.c_double,
         ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_double,PTR,PTR,ctypes.c_double,ctypes.c_int,
         ctypes.c_int,ctypes.c_double,PTR,PTR,PTR,PTR]
LIB.chain_wave_release.restype=ctypes.c_int


def selected():
    return next(json.loads(l)['refinements'][-1] for l in (OUT/'chain-breather-refine-2-32.jsonl').open() if json.loads(l)['start']['n']==5)


def shape(c):
    return np.ascontiguousarray(np.vstack((-c[::-1],np.zeros(c.shape[1]),c)),float)


def path_values(c,phase,w,der=0):
    z=np.column_stack((c[:,0],c[:,1::2]-1j*c[:,2::2]))
    return np.polynomial.polynomial.polyval(np.exp(1j*phase),(z*(1j*w*np.arange(z.shape[1]))**der).T).real.T


def motion(c,q,w,vmax,kick,gamma,mode,lam,scale,h,T):
    n=len(c);steps=int(np.ceil(T/h));stride=max(1,round(.025/h));ns=steps//stride+4
    if mode is None:K=-1;real=imag=np.zeros((1,1));scale=0.
    else:
        K=(mode.shape[1]-1)//2;real=np.ascontiguousarray(mode.real);imag=np.ascontiguousarray(mode.imag)
    y=np.zeros((ns,n,6));t=np.zeros(ns);a=np.zeros((n,3));d=np.zeros(11)
    st=LIB.chain_wave_release(n,(c.shape[1]-1)//2,np.ascontiguousarray(c),np.ascontiguousarray(q,float),
               w,vmax,np.ascontiguousarray(kick),gamma,K,lam.real,lam.imag,scale,real,imag,h,steps,stride,0.,
               y,t,a,d)
    use=int(d[1])
    if not use:raise RuntimeError(['initial chart failed',st])
    return st,t[:use],y[:use],a,d


def controls():
    # A single smooth Fourier path is released along its exact tangent.
    c=np.array([[.6,.12,.035,-.008,.012]])
    st,t,y,_,d=motion(c,[1.],.82,.24,np.zeros((1,3)),0.,None,0j,0.,.013,6.5)
    want=path_values(c,0.,.82)[0]+t*path_values(c,0.,.82,1)[0]
    err=np.max(abs(y[:,0,2]-want));assert st==0 and err<2e-13
    # The outer pair and centre form an independently known moving event.
    r=.4;a=.08;theta=.77;tau=2*r+a*(1+np.cos(theta));w=theta/tau
    c0=np.array([[r,a*np.cos(theta),-a*np.sin(theta)]])
    c=shape(c0);st,t,y,A,d=motion(c,[1.,-1.,1.],w,a*w,np.zeros((3,3)),0.,None,0j,0.,.01,.8)
    x=r+a*np.cos(theta)
    predicted=-x/(1+x*x)**1.5+tau/(1+tau*tau)**1.5
    moving=abs(A[2,2]-predicted)
    assert st==0 and moving<1e-13
    # A multimode one-body launch also has the exact affine continuation.
    mode=np.zeros((1,3,3),complex);mode[0,0]=[.5+.15j,.7,0];mode[0,2]=[-.1j,.2,.4]
    lam=.32+.19j;scale=.018
    empty=np.zeros((1,3));st,t,y,_,_=motion(empty,[1.],w,.16,np.zeros((1,3)),0.,mode,lam,scale,.016,4.)
    x0=scale*np.sum(mode[0],axis=0).real
    v0=scale*np.sum(mode[0]*(lam+1j*w*np.arange(-1,2))[:,None],axis=0).real
    modal=np.max(abs(y[:,0,:3]-x0-t[:,None]*v0));assert st==0 and modal<1e-13
    print(json.dumps(dict(controls='pass',one_member_affine=err,constructed_moving_row=moving,
                          independent_mode_affine=modal)),flush=True)


def run(rec,kind,eps,seed,h,periods,mode_data=None):
    c=shape(np.array(rec['c']));n=len(c);w=rec['w'];P=2*np.pi/w;a=rec['a'];q=(-1.)**np.arange(n)
    rng=np.random.default_rng(seed);kick=rng.normal(size=(n,3));kick-=kick.mean(axis=0)
    mode=None;lam=0j;scale=0.;extra=0.
    if kind=='odd_axial':
        kick[:,:2]=0.;kick[len(q)//2]=0;half=len(q)//2;kick[:half]=-kick[:half:-1]
    elif kind=='odd_transverse':
        kick[:,2]=0.;kick[n//2]=0;kick[:n//2]=-kick[:n//2:-1]
    elif kind=='even_axial':
        kick[:,:2]=0.;kick[:n//2]=kick[:n//2:-1]
    elif kind=='mode':
        mode=np.array(mode_data['real'])+1j*np.array(mode_data['imag'])
        z=mode_data['root'];lam=complex(*z)
        phase=np.exp(1j*np.arange(512)[:,None]*2*np.pi/512*np.arange(-(mode.shape[1]//2),mode.shape[1]//2+1))
        size=max(np.linalg.norm(np.einsum('tb,nbj->tnj',phase,mode),axis=2).flat)
        scale=eps*a/size;kick[:]=0.
        spec=lam+1j*w*np.arange(-(mode.shape[1]//2),mode.shape[1]//2+1)
        extra=scale*max(np.sum(np.linalg.norm(mode*spec[None,:,None],axis=2),axis=1))
    kick*=eps*a/max(1e-15,max(np.linalg.norm(kick,axis=1)))
    st,t,y,A,d=motion(c,q,w,rec['speed_bound']+extra,kick,.34,mode,lam,scale,h,P*periods)
    x=y[:,:,:3];nom=np.zeros_like(x);nom[:,:,2]=path_values(c,w*t,w)
    delta=x-nom;phase_error=np.max(np.linalg.norm(delta,axis=2),axis=1)/a
    # A labeled distance outside its range over the complete periodic orbit
    # excludes all translations, phase changes, and rigid rotations.
    grid=8192;nominal=path_values(c,2*np.pi*np.arange(grid)/grid,w)
    ii,jj=np.triu_indices(n,1)
    distance=abs(nominal[:,ii]-nominal[:,jj]);cover=2*rec['speed_bound']/w*np.pi/grid
    actual=np.linalg.norm(x[:,ii]-x[:,jj],axis=2)
    intrinsic=np.maximum(0.,np.maximum(np.max(actual-np.max(distance,axis=0)-cover,axis=1),
                                      np.max(np.min(distance,axis=0)-actual-cover,axis=1)))/a
    perpendicular=np.max(np.linalg.norm(x[:,:,:2],axis=2),axis=1)/a
    current_axis=x[:,-1]-x[:,0];current_axis/=np.linalg.norm(current_axis,axis=1)[:,None]
    offset=x-x[:,0,None,:];line_error=np.max(np.linalg.norm(np.cross(offset,current_axis[:,None,:]),axis=2),axis=1)/a
    metrics={}
    for name,z in [('phase',phase_error),('intrinsic',intrinsic),('transverse',perpendicular),('line',line_error)]:
        crossings={}
        for level in [.0001,.001,.01,.1,1.]:
            ind=np.flatnonzero(z>=level)
            if len(ind):
                i=ind[0];crossings[str(level)]=float(t[i] if i==0 else np.interp(level,z[i-1:i+1],t[i-1:i+1]))
        metrics[name]=dict(maximum=float(max(z)),last=float(z[-1]),crossings=crossings)
    matched=None
    if mode is not None:
        harms=np.arange(-(mode.shape[1]//2),mode.shape[1]//2+1)
        osc=np.exp(1j*w*t[:,None]*harms[None,:])
        expected=scale*(np.exp(lam*t)[:,None,None]*np.einsum('tb,nbj->tnj',osc,mode)).real
        size=eps*np.exp(lam.real*t)
        mask=(size>=5*eps)&(size<=.001)&(t>2.)
        if any(mask):matched=float(max((np.max(np.linalg.norm(delta[mask]-expected[mask],axis=2),axis=1)/(size[mask]*a))))
    tag=f'chain-wave-free-{kind}-{eps}-{seed}-{h}-{periods}'
    np.savez_compressed(OUT/(tag+'.npz'),t=t,x=x,v=y[:,:,3:],nominal=nom,phase=phase_error,
                        intrinsic=intrinsic,perpendicular=perpendicular,line=line_error)
    sampled={}
    for turns in [1,2,4,6,8,12]:
        if turns*P<=t[-1]:
            j=np.argmin(abs(t-turns*P));sampled[str(turns)]=float(phase_error[j])
    return dict(tag=tag,eps=eps,seed=seed,kind=kind,h=h,period=P,periods=periods,
                status=st,end=t[-1],turns=t[-1]/P,phase_samples=sampled,metrics=metrics,
                mode_error=matched,minimum_D=d[2],maximum_root_defect=d[3],maximum_speed_bound=d[4],
                positive_roots=int(d[6]),generated=int(d[7]),within_stage_roots=int(d[8]),min_gap=d[10])


def main():
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['controls','free','modes']);ap.add_argument('--workers',type=int,default=5)
    args=ap.parse_args();controls()
    if args.mode=='controls':return
    rec=selected()
    with ProcessPoolExecutor(max_workers=args.workers) as pool,(OUT/f'chain-wave-release-{args.mode}.jsonl').open('w',buffering=1) as out:
        if args.mode=='free':
            jobs=[pool.submit(run,rec,kind,eps,seed,h,35) for kind,eps,seed in
                  [('nominal',0.,0),('generic',1e-5,912),('generic',1e-6,912),('generic',1e-5,37),
                   ('odd_axial',1e-5,32),('odd_transverse',1e-5,32),('even_axial',1e-5,32)]
                  for h in [.004,.002,.001]]
        else:
            allrows=[json.loads(l) for l in (OUT/'chain-wave-floquet.jsonl').open()]
            jobs=[]
            for i,row in enumerate(allrows):
                if not row['modes']:continue
                mode=row['modes'][0]
                for eps,h in [(1e-5,.002),(1e-5,.001),(1e-6,.001)]:
                    jobs.append(pool.submit(run,rec,'mode',eps,i,h,35,mode))
        for i,f in enumerate(as_completed(jobs)):
            r=f.result();out.write(json.dumps(r)+'\n')
            print(i+1,len(jobs),r['tag'],r['turns'],flush=True)


if __name__=='__main__':main()
