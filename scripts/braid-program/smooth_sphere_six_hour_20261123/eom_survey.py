"""Point-provider cohort with a full exact request recoverable from each retained label."""
import argparse
import concurrent.futures
import itertools
import json
import time
import traceback
import numpy as np
from prepare import DATA
from eom_runs import run
from measure import summary


def survey_one(case):
    name,kind,r,speed,seed,surface,t,h,v,phase=case
    folder=DATA/name
    tag=f'{kind}_{r:g}_{speed:g}_{seed}_{int(surface)}_{t:g}_{h:g}_{v}_{phase:g}'
    fname=folder/(tag+'.json')
    if fname.exists(): return
    s=time.monotonic()
    out,x,vv,a,cost=run(kind,r,speed,seed,surface,t,h,v,phase)
    row=dict(kind=kind,radius=r,speed=speed,seed=seed,surface=surface,T=t,h=h,velocity=v,phase_step=phase,
             accepted=out['acceptedStepCount'],status=out['status'],halt=out['halt']['code'],seconds=cost)
    if len(x):
        tt=np.array([0]+[float(b['end']) for b in out['publishedExtensions'][0]['segments']])
        support=net=None
        if surface:
            diag=out['surfaceDiagnostics']
            diag=sorted(diag,key=lambda k:(float(k['receptionTime'][0] if 'receptionTime' in k else k['reception'][0]),k['pathId']))
            def pointvector(k):
                return np.array([r[k] for r in diag],float).mean(axis=-1).reshape(len(tt)-1,6,3)
            support,net=pointvector('support'),pointvector('netInteraction')
        np.savez_compressed(folder/(tag+'.npz'),time=tt,x=x,v=vv,support=support if surface else [],net=net if surface else [])
        row.update(summary(tt,x,vv,r,support,net))
    fname.write_text(json.dumps(row,indent=2,allow_nan=False))
    return tag


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--batch',default='base')
    p.add_argument('--workers',type=int,default=3)
    p.add_argument('--seeds',type=int,default=4)
    a=p.parse_args()
    cases=[]
    for k,r,w,seed,m in itertools.product(['random','close','octa','staggered','hex','distant'],[.1,.5,1.2,4.,12.],[.08,.30,.60],range(a.seeds),[False,True]):
        cases.append((a.batch,k,r,w,17001+seed,m,8.,.04,'independent',.18))
    if a.batch not in ('base','base-sphere-transport'):
        p.error('unknown batch')
    (DATA/a.batch).mkdir(exist_ok=True)
    with concurrent.futures.ProcessPoolExecutor(a.workers) as pool:
        futures=[pool.submit(survey_one,c) for c in cases]
        for i,f in enumerate(concurrent.futures.as_completed(futures),1):
            f.result()
            if i%30==0 or i==len(cases):
                print(f'{i}/{len(cases)} official trajectories complete',flush=True)
if __name__=='__main__': main()
