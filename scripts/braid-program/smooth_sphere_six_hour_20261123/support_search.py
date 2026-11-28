"""Large initial-support screen and two independent rankings of free fixed-sphere residence."""
import argparse
import ctypes
import itertools
import json
import numpy as np
from prepare import DATA,unit,tangent,draw,CHARGES
from research import PTR,integrate

LIB=None

def field(x,vhat,r,w,polish=False):
    global LIB
    if LIB is None:
        LIB=ctypes.CDLL(str(DATA/'support.dylib'))
        LIB.screen_support.argtypes=[ctypes.c_int,PTR,PTR,PTR,PTR,ctypes.c_int,PTR]
        LIB.screen_support.restype=None
    radii=np.ascontiguousarray(r,dtype=float)
    x,vhat=(np.ascontiguousarray(i,dtype=float)for i in (x,vhat))
    speed=np.array(w,dtype=float,order='C',copy=True)
    out=np.empty_like(speed)
    LIB.screen_support(len(r),x,vhat,radii,speed,int(polish),out)
    return speed,out


def controls():
    r=1.2138489833703026;s=.4545431340634045
    x,v,q=draw('hex',r,s,1,'rotation')
    w,res=field([x/r],[v/s],[r],np.full((1,6),s))
    assert np.max(abs(res))<2e-13
    w,res=field([x/r],[v/s],[r],np.full((1,6),s+.02),True)
    assert np.max(abs(w-s))<1e-9 and np.max(abs(res))<2e-11
    # Opposite octahedral partners. At rest every other row has an equal and opposite signed copy.
    x,v,q=draw('octa',1,.2,100)
    _,res=field([x],[v/.2],[1],np.zeros((1,6)))
    assert np.max(abs(res+2/5**1.5))<1e-13
    x0,v0,q0=draw('one',1.,.4,1)
    tt,xx,*_=integrate(x0,v0,q0,1.,False,.002,2.,free_band=.01)
    exact=np.sqrt(1.01**2-1)/.4
    assert tt[-2]<exact<=tt[-1] and abs(np.linalg.norm(xx[-1,0])-np.sqrt(1+(.4*tt[-1])**2))<1e-13
    print('Exact six hexagon initial support and speed-recovery plus signed octahedron static support controls passed.',flush=True)


def prep(k,seed,n):
    rng=np.random.default_rng(seed)
    r=np.exp(rng.uniform(np.log(.08),np.log(18.),n))
    if k=='random':
        x=unit(rng.normal(size=(n,6,3)))
    elif k in ['octa','triangle','close','bands']:
        x=np.zeros((n,6,3))
        if k=='octa':
            x[:,::2,:]=np.eye(3);x[:,1::2,:]=-np.eye(3)
            mag=rng.uniform(.02,.48,(n,1,1));x=unit(x+mag*rng.normal(size=x.shape))
        elif k=='bands':
            z=rng.uniform(.15,.85,(n,1))*CHARGES[None,:]
            phi=np.arange(6)*np.pi/3+rng.uniform(-.3,.3,(n,6))
            x=np.stack((np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z),axis=-1)
        else:
            if k=='triangle':
                phi=np.arange(3)*2*np.pi/3;ctr=np.broadcast_to(np.stack((np.cos(phi),np.sin(phi),0*phi),axis=-1),(n,3,3))
            else:ctr=unit(rng.normal(size=(n,3,3)))
            hh=tangent(ctr,rng.normal(size=ctr.shape));g=rng.uniform(.1,1.1,(n,3,1))
            x[:,::2,:]=ctr;x[:,1::2,:]=np.cos(g)*ctr+np.sin(g)*hh
    else:raise ValueError(k)
    h=tangent(x,rng.normal(size=x.shape))
    # Speed scale from the static antipodal radial row, allowing independent magnitudes and a global scale.
    base=np.sqrt(2*r*r/(1+4*r*r)**1.5)[:,None]
    w=np.clip(base*np.exp(rng.uniform(-.75,.65,(n,1))+rng.uniform(-.3,.3,(n,6))),.025,.85)
    return x,h,r,w


def simulate(x,h,r,w,dt_scale=.020,t_cut=.01,cycles=1,save=None):
    ref_omega=np.min(w)/r
    dt=min(.035,dt_scale*r/max(w))
    # Low speeds can imply a long horizon. The rank uses traversed arc, not the chosen horizon.
    last=min(170.,cycles*2*np.pi/ref_omega)
    tt,xx,vv,net,support,info=integrate(r*x,h*w[:,None],CHARGES,r,False,dt,last,1,free_band=t_cut)
    dev=np.max(abs(np.linalg.norm(xx,axis=-1)/r-1),axis=1)
    kk=np.flatnonzero(dev>=t_cut);cut=int(kk[0])if len(kk)else len(tt)-1
    uu=unit(xx[:cut+1]);d=uu[1:]-uu[:-1]
    arcs=2*np.arcsin(np.minimum(1,np.linalg.norm(d,axis=2)/2)).sum(axis=0)/(2*np.pi)
    if save:np.savez_compressed(save,time=tt[:cut+1],x=xx[:cut+1],v=vv[:cut+1])
    return dict(t=float(tt[cut]),previous_t=float(tt[max(0,cut-1)]),status='exit'if len(kk)else info['status'],
                arc=arcs.tolist(),min_arc=float(np.min(arcs)),mean_arc=float(np.mean(arcs)),
                max_deviation=float(np.max(dev[:cut+1])),step=dt)


def screen(k,batches,n,seed):
    candidates=[];raw_kept=0;success=0
    for z in range(batches):
        x,h,r,w=prep(k,seed+z,n)
        _,res=field(x,h,r,w)
        score=np.max(abs(res),axis=1)/np.mean(w*w,axis=1)
        # Preserve both the strongest raw draws and the strongest sixth of each batch for polishing.
        raw=np.argsort(score)[:6]
        pool=np.argsort(score)[:n//6]
        wp,fp=field(x[pool],h[pool],r[pool],w[pool],True)
        good=np.where(np.max(abs(fp),axis=1)<2e-9)[0];success+=len(good)
        raw_kept+=len(raw)
        for i in raw:
            candidates.append((x[i],h[i],r[i],w[i],seed+z,int(i),False,float(score[i])))
        if len(good):
            rng=np.random.default_rng(90000+seed+z)
            for l in rng.choice(good,min(56,len(good)),replace=False):
                i=pool[l]
                candidates.append((x[i],h[i],r[i],wp[l],seed+z,int(i),True,float(np.max(abs(fp[l])))))
    rows=[]
    for x,h,r,w,gen,i,pol,score in candidates:
        r=float(r)
        out=simulate(x,h,r,w,dt_scale=.025)
        rows.append(dict(kind=k,batch_seed=gen,index=i,polished=pol,score=score,radius=r,x=x.tolist(),direction=h.tolist(),
                         speed=w.tolist(),**out))
    tag=f'{k}_{seed}_{batches}x{n}'
    folder=DATA/'support-search'
    (folder/(tag+'.json')).write_text(json.dumps(dict(draws=batches*n,polished=batches*(n//6),success=int(success),
                         raw_kept=raw_kept,rows=sorted(rows,key=lambda r:-r['min_arc'])),separators=(',',':')))
    print(tag,'polished',success,'free',len(rows),'best arc',max(z['min_arc']for z in rows),flush=True)


def main():
    import concurrent.futures
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--batches',type=int,default=6)
    p.add_argument('--size',type=int,default=3000);p.add_argument('--start',type=int,default=71300);p.add_argument('--workers',type=int,default=3)
    a=p.parse_args()
    if a.controls:return controls()
    (DATA/'support-search').mkdir(exist_ok=True)
    with concurrent.futures.ProcessPoolExecutor(a.workers) as pool:
        fs=[pool.submit(screen,k,a.batches,a.size,a.start+400*j+80*z)for j,k in enumerate(['random','octa','triangle','close','bands'])for z in range(4)]
        for f in concurrent.futures.as_completed(fs):f.result()
if __name__=='__main__':main()
