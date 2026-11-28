import argparse
import concurrent.futures
import itertools
import json
import time
from pathlib import Path
import numpy as np
from prepare import DATA,draw
from measure import summary
from research import integrate


def run_case(case):
    name,k,r,w,seed,m,t,h,v,ph,sw,save=case
    folder=DATA/name
    tag=f'{k}_{r:g}_{w:g}_{seed}_{int(m)}_{t:g}_{h:g}_{v}_{ph:g}_{sw:g}'
    fname=folder/(tag+'.json')
    if fname.exists():return
    p0,v0,q=draw(k,r,w,seed,v)
    start=time.monotonic()
    stride=max(1,min(round(.06/h),round(t/(h*800))))
    tt,x,vv,net,support,info=integrate(p0,v0,q,r,m,h,t,stride,ph,sw)
    row=dict(kind=k,radius=r,speed=w,seed=seed,surface=m,T=t,h=h,stride=stride,velocity=v,phase=ph,swivel=sw,
             seconds=time.monotonic()-start,**info)
    if len(tt):
        row.update(summary(tt,x,vv,r,support if m else None,net))
        if save:np.savez_compressed(folder/(tag+'.npz'),time=tt,x=x,v=vv,net=net,support=support)
    fname.write_text(json.dumps(row,indent=2,allow_nan=False))
    return tag


def build(batch,seeds):
    if batch=='independent':
        return [(batch,k,r,w,17001+z,m,24.,min(.025,.045*r/w),'independent',0.,0.,True)
            for k,r,w,z,m in itertools.product(['random','close','octa','staggered','hex','distant'],
            [.1,.5,1.2,4.,12.],[.08,.30,.60],range(seeds),[False,True])]
    if batch=='pair-orientation':
        return [(batch,k,r,w,17001+z,m,40.,min(.025,.045*r/w),v,0.,0.,False)
            for k,r,w,z,m,v in itertools.product(['close','parallel','close-random'],[.1,.5,1.2,4.,12.],
            [.08,.30,.60],range(seeds),[False,True],['matched','counter','independent'])]
    if batch=='small-slow':
        return [(batch,k,r,r*scale,17001+z,m,50.,.02,'independent',0.,0.,True)
            for k,r,scale,z,m in itertools.product(['random','close','octa'],[.01,.025,.05,.10],
            [.1,.33,1.],range(seeds),[False,True])]
    raise ValueError(batch)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('batch');p.add_argument('--seeds',type=int,default=4);p.add_argument('--workers',type=int,default=3)
    a=p.parse_args()
    cases=build(a.batch,a.seeds)
    folder=DATA/a.batch;folder.mkdir(exist_ok=True)
    with concurrent.futures.ProcessPoolExecutor(a.workers) as pool:
        fs=[pool.submit(run_case,c) for c in cases]
        for j,f in enumerate(concurrent.futures.as_completed(fs),1):
            f.result()
            if j%100==0 or j==len(fs):print(f'{a.batch} {j}/{len(fs)}',flush=True)
if __name__=='__main__':main()
