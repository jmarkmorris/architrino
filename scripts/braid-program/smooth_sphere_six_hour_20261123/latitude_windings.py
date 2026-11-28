"""Free, genuinely separated six-member sphere-band trajectories at three latitudes."""
import argparse
import concurrent.futures
import itertools
import json
import numpy as np
from prepare import DATA,CHARGES,unit,tangent
from research import integrate

W=np.sqrt(6.);PERIOD=2*np.pi/W

def prep(r,height,epsilon,seed):
    z=np.repeat([-height,0,height],2);a=np.sqrt(1-z*z);amp=np.mean(a)
    u=np.stack((CHARGES*a,np.zeros(6),z),axis=1)
    v=np.stack((np.zeros(6),CHARGES*amp*W,np.zeros(6)),axis=1)
    if epsilon:
        rng=np.random.default_rng(seed)
        u=unit(u+epsilon*tangent(u,rng.normal(size=(6,3))))
        # Separate random tangent components for each member, with the resulting speed retained.
        v=v-np.sum(v*u,axis=1,keepdims=True)*u+epsilon*amp*W*tangent(u,rng.normal(size=(6,3)))
    return r*u,r*v


def limit(t,height):
    z=np.repeat([-height,0,height],2);a=np.sqrt(1-z*z);amp=np.mean(a)
    t=np.asarray(t)[:,None]
    return np.stack((CHARGES*(a-amp+amp*np.cos(W*t)),
                     CHARGES*amp*np.sin(W*t)+0*t*CHARGES, z+0*t),axis=-1)


def winding(t,x,r):
    theta=np.unwrap(np.arctan2(x[:,:,1],x[:,:,0]),axis=0)
    u=unit(x);du=np.diff(u,axis=0)
    arclength=(2*np.arcsin(np.minimum(1,np.linalg.norm(du,axis=-1)/2))).sum(axis=0)/(2*np.pi)
    az=(theta[-1]-theta[0])/(2*np.pi)
    i,j=np.triu_indices(6,1)
    return dict(azimuths=az.tolist(),least_wind=float(min(az)),least_arclength=float(min(arclength)),
                min_pair_distance_per_R=float(np.min(np.linalg.norm(x[:,i]-x[:,j],axis=-1)/r)),
                max_surface_deviation=float(np.max(abs(np.linalg.norm(x,axis=-1)/r-1))),
                end_surface_deviation=(np.linalg.norm(x[-1],axis=-1)/r-1).tolist())


def controls():
    h=.1;t=np.arange(513)*PERIOD/512
    xx=limit(t,h)
    y,v=prep(1,h,0,1)
    assert np.max(abs(y-xx[0]))<1e-14
    assert abs(np.max(abs(np.linalg.norm(xx,axis=-1)-1))-(1-np.min(np.linalg.norm(xx[256],axis=-1))))<1e-14
    amp=np.mean(np.sqrt(1-np.repeat([-h,0,h],2)**2))
    expected=1-abs(2*amp-1)
    assert abs(expected-(1-np.min(np.linalg.norm(xx[256],axis=-1))))<1e-14
    assert np.max(abs(np.array(winding(t,xx,1)['azimuths'])-1))<1e-13
    # Direct first acceleration against a separate scalar bisection of every geodesic lag.
    from scipy.optimize import brentq
    from prepare import history
    r=.013;y,v=prep(r,h,0,1);tt,x,vv,net,_,info=integrate(y,v,CHARGES,r,False,.002,0)
    direct=np.zeros_like(y)
    for i in range(6):
        for j in range(6):
            if i==j:continue
            def sample(age):return history(-age,y,v,r)
            age=brentq(lambda age:age-np.linalg.norm(y[i]-sample(age)[0][j]),0,2*r,xtol=1e-15)
            past,pv=sample(age);ch=y[i]-past[j]
            direct[i]+=CHARGES[i]*CHARGES[j]*ch/((1+age*age)**1.5*(1-ch@pv[j]/age))
    assert np.max(abs(direct-net[0]))<1e-13
    print('Limiting six circles, exact maximum mismatch, six windings and independent 30-root launch field passed.',flush=True)


def one(task):
    r,height,eps,seed,mesh,constrained=task
    folder=DATA/'latitude-windings'
    tag=f'R{r:g}_z{height:g}_eps{eps:g}_s{seed}_n{mesh}_m{int(constrained)}'
    dst=folder/(tag+'.json')
    if dst.exists():return
    y,v=prep(r,height,eps,seed)
    pred=.0016/r
    cycles= max(3,min(40000,np.ceil(1.6*pred+5)))
    if eps:cycles=min(cycles,np.ceil(.01/eps+15))
    if constrained:cycles=min(32,cycles)
    h=PERIOD/mesh
    t,x,v,net,sup,info=integrate(y,v,CHARGES,r,constrained,h,cycles*PERIOD,stride=mesh//32,
                                 free_band=None if constrained else .01)
    row=dict(r=r,height=height,eps=eps,seed=seed,mesh=mesh,surface=constrained,
             nominal_period=PERIOD,periods=float(t[-1]/PERIOD),**winding(t,x,r),**info)
    row.update(support_ratio_rms=float(np.sqrt(np.mean(sup**2)/np.mean(net**2))))
    dst.write_text(json.dumps(row,indent=1))
    if (r==1e-4 and mesh==512 and (eps==0 or seed==801)) or (r==1e-5 and mesh==512 and eps==0):
        np.savez_compressed(folder/(tag+'.npz'),time=t,x=x,v=v,net=net,support=sup)
    return row['periods']


def main():
    p=argparse.ArgumentParser();p.add_argument('job',choices=['controls','mesh','perturb','long'])
    a=p.parse_args()
    if a.job=='controls':return controls()
    (DATA/'latitude-windings').mkdir(exist_ok=True)
    if a.job=='mesh':
        jobs=[(r,z,0,0,n,m)for r,z,n,m in itertools.product([.01,.003,.001,.0003,.0001,3e-5,1e-5,3e-6],
                [.075,.1,.115],[256,512,1024],[False,True])]
    elif a.job=='perturb':
        jobs=[(r,.1,e,s,512,False) for r,e,s in itertools.product([1e-4,1e-5,1e-6],[.01,.001,.0001,1e-5,1e-6],range(801,813))]
    else:
        jobs=[(r,.1,0,0,n,False)for r,n in itertools.product([1e-6,3e-7,1e-7,3e-8],[256,512])]
    with concurrent.futures.ProcessPoolExecutor(2) as pool:
        for i,_ in enumerate(pool.map(one,jobs),1):
            if i%30==0 or i==len(jobs):print(i,len(jobs),flush=True)
if __name__=='__main__':main()
