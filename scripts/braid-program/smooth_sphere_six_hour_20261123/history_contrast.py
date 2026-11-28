"""Same physical endpoint jets, different entire past. Ancestor caustics for a prescribed escaping ray."""
import argparse
import concurrent.futures
import itertools
import json
import numpy as np
from scipy.optimize import brentq
from prepare import DATA,history
from staged import path,make_paths,offsets
from eom_runs import run_paths


def ancient_source_phase(s,r,u,phase=0.):
    theta=s*u/r+phase
    return r*np.array([np.cos(theta),np.sin(theta)]),u*np.array([-np.sin(theta),np.cos(theta)])


def detector(s,r=1.,u=2.,phase=0.):
    e,v=ancient_source_phase(s,r,u,phase)
    # x(t)=(r,ut), causal distance=t-s. Select the late positive solution.
    b=s-u*e[1];c=(r-e[0])**2+e[1]**2-s*s
    disc=b*b-(u*u-1)*c
    if disc<=0:return None
    t=(-b+np.sqrt(disc))/(u*u-1)
    n=(np.array([r,u*t])-e)/(t-s)
    return t,1-n@v,1-u*n[1],np.linalg.norm(n)


def controls():
    # When the old source is exactly at the launch point, its late ray intersection is explicit.
    for k in [1,3,11]:
        s=-k*np.pi
        t,J,K,norm=detector(s)
        assert abs(t+s)<2e-13 and abs(norm-1)<2e-14 and abs(J+1)<1e-12 and abs(K+1)<1e-12
    print('Closed-form ancestor phases and both root derivatives passed.',flush=True)


def caustics():
    phases=np.linspace(-np.pi*80,-2*np.pi,78*120+1)
    vals=[detector(s)[1]for s in phases]
    result=[]
    for a,b,f,g in zip(phases,phases[1:],vals,vals[1:]):
        if f*g>=0:continue
        s=brentq(lambda z:detector(z)[1],a,b)
        t,J,K,_=detector(s)
        dd=(detector(s+1e-5)[1]-detector(s-1e-5)[1])/2e-5
        result.append(dict(source_time=s,reception_time=t,age=t-s,J=J,receiver_factor=K,
                           source_derivative=dd))
    (DATA/'ancient-periodic-self-caustics.json').write_text(json.dumps(result,indent=1))
    print('Located',len(result),'folds of reference escaping ray',flush=True)


def prepare_geodesic(r,t,seed,noise,step):
    dv=offsets(seed,noise)
    xv=[path(0,i,r,dv)for i in range(6)]
    x,v=map(np.array,zip(*xv))
    depth=5*r+5*t+100
    nodes=np.linspace(-depth,0,int(np.ceil(depth*2/(r*step)))+1)
    xx,vv=history(nodes,x,v,r)
    paths=[]
    for i in range(6):
        cc=[]
        for j,dt in enumerate(np.diff(nodes)):
            delta=xx[j+1,i]-xx[j,i]
            c=np.stack((xx[j,i],vv[j,i],3*delta/dt**2-(2*vv[j,i]+vv[j+1,i])/dt,
                        -2*delta/dt**3+(vv[j,i]+vv[j+1,i])/dt**2),axis=1)
            cc.append(dict(start=str(nodes[j]),end=str(nodes[j+1]),coefficients=c.astype(str).tolist(),
                           positionErrors=['1e-9']*3,velocityErrors=['1e-9']*3))
        paths.append(dict(pathId=f'p{i}',charge=str(1-2*(i%2)),history=dict(kind='cubic',segments=cc)))
    return paths


def compare(a):
    r,h,t,mode=a
    tag=f'geo-r{r:g}-h{h:g}-T{t:g}-surface{int(mode)}'
    folder=DATA/'history-contrast'
    paths=prepare_geodesic(r,t,6719,.012,.035)
    out,x,v,aa,sec=run_paths(tag,r,paths,mode,t,h)
    if not len(x):raise ValueError(out.get('halt'))
    tt=np.array([0]+[float(p['end'])for p in out['publishedExtensions'][0]['segments']])
    ds=np.linalg.norm(x[:,::2]-x[:,1::2],axis=-1)
    dev=np.max(abs(np.linalg.norm(x,axis=-1)/r-1),axis=1)
    row=dict(radius=r,h=h,T=t,surface=mode,status=out['status'],halt=out['halt']['code'],accepted=tt[-1],
             min_gap=ds.min(axis=0).tolist(),max_gap=ds.max(axis=0).tolist(),
             leader_deflection=float(np.max(np.linalg.norm(v[:,::2]-v[0,::2],axis=-1))),
             max_sphere_deviation=float(np.max(dev)),seconds=sec)
    (folder/(tag+'.json')).write_text(json.dumps(row,indent=2));np.savez_compressed(folder/(tag+'.npz'),time=tt,x=x,v=v)
    print(tag,row['accepted'],flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','caustics','eom']);a=p.parse_args()
    if a.mode=='controls':return controls()
    if a.mode=='caustics':return caustics()
    (DATA/'history-contrast').mkdir(exist_ok=True)
    tasks=itertools.product([160.,320.],[.1,.05],[85.],[False,True])
    with concurrent.futures.ProcessPoolExecutor(2) as pool:list(pool.map(compare,tasks))
if __name__=='__main__':main()
