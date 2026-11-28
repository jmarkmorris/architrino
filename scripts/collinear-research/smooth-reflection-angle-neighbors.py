"""Locally refine the successful ordinary spatial reflections at large incoming angle."""
import argparse
import importlib.util
import json
import math
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from scipy.stats import qmc

spec=importlib.util.spec_from_file_location('wide',Path(__file__).with_name('smooth-reflection-wide-angle.py'))
scan=importlib.util.module_from_spec(spec);spec.loader.exec_module(scan)

def nearby(seed,u,baseU,n,idx,gen):
    vals=qmc.Sobol(d=6,scramble=True,seed=27391+47*idx+863*gen).random_base2(n)
    g0=seed['g0'];ratio=seed['rho']/g0*math.sqrt((baseU*baseU-1)/(u*u-1))
    for i,vals0 in enumerate(vals):
        delta=[2*x-1 for x in vals0]
        scale=(.65**gen)*(.5 if i%2 else 1.)
        t=round(seed['t0']+delta[0]*10*scale,3) if i%3 else seed['t0']
        g=round(64*g0*(1+.45*delta[1]*scale))/64
        r=round(128*g*max(.02,ratio+.105*delta[2]*scale))/128
        p=round(128*(seed['p0']+.32*delta[3]*scale))/128
        b=round(128*(seed['vr']+.21*delta[4]*scale))/128
        L=round(64*max(.1,seed['L']+(1.0+seed['L']*.22)*delta[5]*scale))/64
        yield (t,g,r,p,b,L/r)

def go(arg,idx,u,H,source):
    baseU=source['U'];seeds=source['high'][:3]
    if not seeds:return None
    rounds=[]
    for gen in range(arg.rounds):
        work=set()
        for j,q in enumerate(seeds):
            work.update(nearby(q,u,baseU,arg.power,idx*3+j,gen))
        data=sorted(work);stats=[]
        for it,(T,h,eg) in enumerate([(160,.125,-.001),(1024,.0625,-.002),(8192,.0625,-.002)]):
            rows=scan.evaluate(arg.binary,u,H,T,h,data)
            keep=[q for q in rows if q['inFlag']==q['outFlag']==0 and q['inP']<-.12 and q['inGap']>10 and q['inE']>.004 and q['outE']<eg and q['outGap']<400 and scan.angle(q)>2.75]
            for q in keep:q['angle']=scan.angle(q);q['L']=q['rho']*q['vt']
            stats.append(dict(T=T,attempted=len(rows),both_simple=sum(q['inFlag']==q['outFlag']==0 for q in rows),selected=len(keep),above_five=sum(q['angle']>=5 for q in keep)))
            if it==2:
                with (arg.out/f'neighborhood-{idx}-{gen}.json').open('x') as f:json.dump(keep,f)
            data=[scan.serialize(q) for q in keep]
        best=sorted(keep,key=scan.angle,reverse=True)
        rounds.append(dict(stages=stats,best=best[:4]))
        print(u,H,'generation',gen,'cases',stats[0]['attempted'],'surviving',len(best),'best',best[0]['angle'] if best else 0,flush=True)
        if not best:break
        # Retain the most inclined three; neighboring shoots share ancestry.
        if best[0]['angle']>5.35:break
        seeds=best[:3];baseU=u
    return dict(U=u,H=H,rounds=rounds)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path);p.add_argument('--source',type=Path);p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=5);p.add_argument('--rounds',type=int,default=3);p.add_argument('--power',type=int,default=11);a=p.parse_args()
    if a.controls:
        scan.controls(a)
        seed=dict(t0=0,g0=6,rho=2.625,p0=.6875,vr=.25,L=2.25)
        generated=list(nearby(seed,2.2,2.2,4,1,0))
        assert len(generated)==16 and all(3<x[1]<9 and 0<x[2]<x[1] for x in generated)
        print('Deterministic local neighborhood lies inside the prescribed seed box.')
    else:
        src=json.loads(a.source.read_text())
        settings=[(q['U'],q['H'],q) for q in src if q['high'] and q['high'][0]['angle']>=3.2]
        settings += [(1.6,13,src[9]),(1.5,18,src[9]),(1.45,24,src[9]),(1.4,30,src[9]),(1.35,42,src[9])]
        with ThreadPoolExecutor(a.workers) as pool:out=list(pool.map(lambda z:go(a,z[0],*z[1]),enumerate(settings)))
        with (a.out/'summary.json').open('x') as f:json.dump(out,f,indent=2)
