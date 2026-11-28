"""Phase-dependent rates on two true Villarceau circles. All post-release trajectories are free."""
import argparse
import concurrent.futures
import ctypes
import itertools
import json
import numpy as np
from scipy.optimize import brentq
from prepare import DATA
from research import PTR

LIB=None
def trajectory(t,r,b,w,c):
    t=np.asarray(t)[...,None]
    th=c[:,2]+c[:,1]*w*t
    d=c[:,1]+np.zeros_like(th)
    dd=np.zeros_like(th)
    for k in range(1,(c.shape[1]-3)//2+1):
        sn=np.sin(k*w*t);cs=np.cos(k*w*t)
        a=c[:,1+2*k];f=c[:,2+2*k]
        th+=a*sn+f*(cs-1);d+=k*(a*cs-f*sn);dd-=k*k*(a*sn+f*cs)
    cs=np.cos(th);sn=np.sin(th);A=np.sqrt(1-b*b)
    x=r*np.stack((A*cs,c[:,0]*b+sn,b*cs),axis=-1)
    tangent=np.stack((-A*sn,cs,-b*sn),axis=-1)
    radial=np.stack((A*cs,sn,b*cs),axis=-1)
    return x,r*w*d[...,None]*tangent,r*w*w*(dd[...,None]*tangent-(d*d)[...,None]*radial)


def coeff(phase=0.,rate=0.,amplitude=0.,phase_offset=0.,sense=1,scheme='opposed'):
    c=np.zeros((4,7))
    c[:,0]=[1,1,-1,-1];c[:,1]=[1,1,sense,sense];c[:,2]=[phase,phase+np.pi,phase+phase_offset,phase+phase_offset+np.pi]
    pattern={'opposed':np.array([1.,-1.,-1.,1.]),'common':np.ones(4),'pair':np.array([1.,1.,-1.,-1.]),
             'independent':np.array([1.,-.37,.63,-.81])}[scheme]
    c[:,3]=rate*pattern
    c[:,4]=amplitude*pattern
    return c


def run(r,b,w,c,mesh,cycles,tol=.01,q=None,save=False):
    global LIB
    if LIB is None:
        LIB=ctypes.CDLL(str(DATA/'sphere.dylib'))
        LIB.evolve_quartet.argtypes=[ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_double,ctypes.c_int,
            ctypes.c_double,ctypes.c_int,ctypes.c_int,ctypes.c_double,PTR,PTR,PTR,PTR,ctypes.POINTER(ctypes.c_int)]
    n=len(c)
    if q is None:q=np.array([1.,-1.,1.,-1.])[:n]
    stride=max(1,mesh//32);steps=int(mesh*cycles)
    data=np.empty((steps//stride+3,1+12*n));info=np.full(10,np.nan);actual=ctypes.c_int(0)
    period=2*np.pi/w
    st=LIB.evolve_quartet(n,r,b,w,(c.shape[1]-3)//2,period/mesh,steps,stride,tol,np.ascontiguousarray(q,float),
            np.ascontiguousarray(c,dtype=float),data,info,ctypes.byref(actual))
    if not actual.value:return dict(status=st)
    data=data[:actual.value];tt=data[:,0];rows=data[:,1:].reshape(-1,n,4,3);x=rows[:,:,0,:];v=rows[:,:,1,:]
    rho=np.linalg.norm(x[:,:,:2],axis=-1);tube=np.hypot(rho-r,x[:,:,2])
    ph=np.unwrap(np.arctan2(x[:,:,2],rho-r),axis=0);az=np.unwrap(np.arctan2(x[:,:,1],x[:,:,0]),axis=0)
    gaps=np.linalg.norm(x[:,:,None,:]-x[:,None,:,:],axis=-1)
    pairs=np.triu_indices(n,1)
    out=dict(status=st,exit_or_end=float(tt[-1]/period),steps_per_period=mesh,residual=float(info[2]),
             bound=float(info[3]),initial_past_bound=float(info[9]),min_J=float(info[1]),
             dyadic_work_roots=int(info[7]),min_chord=float(np.min(gaps[:,pairs[0],pairs[1]])) if n>1 else None,
             initial_field=rows[0,:,2,:].tolist(),actual_tube_error=float(np.max(abs(tube[-1]/(b*r)-1))),
             azimuth=((az[-1]-az[0])/(2*np.pi)).tolist(),poloidal=((ph[-1]-ph[0])/(2*np.pi)).tolist())
    if save:
        np.savez_compressed(save,time=tt,x=x,v=v)
    return out


def controls():
    r=.1;b=.5;w=.8
    c=coeff(.4,.02,.03)[:2]
    t=np.arange(1025)*2*np.pi/(1024*w)
    x,v,a=trajectory(t,r,b,w,c)
    assert np.max(abs(np.hypot(np.linalg.norm(x[:,:,:2],axis=-1)-r,x[:,:,2])-r*b))<1e-15
    eps=1e-6
    xx=trajectory([eps,-eps],r,b,w,c)[0]
    assert np.max(abs((xx[0]-xx[1])/(2*eps)-v[0]))<2e-11
    # A single moving member has no field and continues on its straight Cartesian tangent.
    ans=run(r,b,w,c[:1],256,.1,tol=0)
    assert ans['status']==0 and max(map(abs,ans['initial_field'][0]))==0
    c=coeff(.26)[:2]
    x0,v0,_=trajectory(0,r,b,w,c)
    age=brentq(lambda z:z-2*r*np.cos(w*z/2),0,2*r)
    past,vel,_=trajectory(-age,r,b,w,c)
    chord=x0[0]-past[1]
    expected=-chord/((1+age*age)**1.5*(1-chord@vel[1]/age))
    ans=run(r,b,w,c,256,.1)
    assert np.max(abs(np.asarray(ans['initial_field'][0])-expected))<1e-11
    print('Genuine Villarceau radius, phase-rate derivative, free single path, and independently inverted partner reception passed.',flush=True)


def job(arg):
    r,b,phase,rate,amp,offset,sense,scheme,mesh=arg
    c=coeff(phase,rate,amp,offset,sense,scheme)
    cycles=min(4000,max(8,np.ceil(.003/r+20)))
    tag=f'R{r:g}_b{b:g}_ph{phase:g}_rate{rate:g}_amp{amp:g}_off{offset:g}_s{sense}_{scheme}_n{mesh}'
    folder=DATA/'villarceau'
    f=folder/(tag+'.json')
    if f.exists():return
    record=run(r,b,2.,c,mesh,cycles,save=(folder/(tag+'.npz')) if r>=1e-4 and phase==0 else False)
    record.update(r=r,b=b,phase=phase,rate=rate,amplitude=amp,offset=offset,sense=sense,scheme=scheme,cycles=float(cycles))
    f.write_text(json.dumps(record,indent=1))


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','survey','fine'])
    a=p.parse_args()
    if a.mode=='controls':return controls()
    (DATA/'villarceau').mkdir(exist_ok=True)
    if a.mode=='survey':
        cases=[(r,b,ph,rate,amp,off,sense,scheme,256)
               for r,b,ph,kind in itertools.product([.1,.03,.01,.003,.001,.0003,.0001],[.25,.5,.75],
               [0.,.7,1.57],range(12))
               for rate,amp,off,sense,scheme in [[(0,0,0,1,'common'),(.04,.03,0,1,'common'),(.04,.03,0,1,'opposed'),
                    (.04,.03,0,1,'independent'),(0,.15,0,1,'independent'),(.02,0,.3,1,'opposed'),
                    (0,.1,1.,1,'pair'),(0,0,0,-1,'common'),(.04,.03,0,-1,'opposed'),
                    (.5*r,r,0,1,'opposed'),(-.5*r,r,0,1,'opposed'),(r,-r,r,1,'independent')][kind]]]
    else:
        cases=[(r,.5,0.,mul*r,r,0.,1,'opposed',n) for r,mul,n in itertools.product([1e-4,3e-5,1e-5,3e-6],[0.,-.5,.5],[256,512,1024])]
    with concurrent.futures.ProcessPoolExecutor(2) as pool:
        for i,_ in enumerate(pool.map(job,cases),1):
            if i%100==0 or i==len(cases):print(i,len(cases),flush=True)
if __name__=='__main__':main()
