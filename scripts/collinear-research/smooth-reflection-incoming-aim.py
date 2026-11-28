"""Shoot in the incoming scattering coordinates about measured high-angle approaches."""
import argparse
import importlib.util
import json
import math
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from scipy.stats import qmc

spec=importlib.util.spec_from_file_location('scan',Path(__file__).with_name('smooth-reflection-wide-angle.py'))
scan=importlib.util.module_from_spec(spec);spec.loader.exec_module(scan)

def earlier(binary,u,H,c,T=96):
    q=scan.evaluate(binary,u,H,T,1/64,[scan.serialize(c)])[0]
    assert q['inFlag']==0
    return q['inT'],q['inGap'],q['inR'],q['inP'],q['inRadialVelocity'],c['L']

def aim(base,n,idx,gen):
    t,g,r,p,v,L=base
    vals=qmc.Sobol(d=6,scramble=True,seed=9387+idx+762*gen).random_base2(n)
    for a,b,c,d,e,f in vals:
        size=.75**gen
        dp=(.10-.34*a)*size
        dv=(.03-.115*b)*size
        lead=(-t)*(1.15-.55*f)
        gnew=g-dp*lead+(2*c-1)*5*size
        rnew=r-dv*lead+(2*d-1)*2.1*size
        Lnew=max(.1,L+(2*e-1)*1.5*size)
        yield t,round(gnew*512)/512,round(rnew*512)/512,round((p+dp)*2048)/2048,round((v+dv)*2048)/2048,Lnew/(round(rnew*512)/512)

def run(args,idx,group):
    u,H=group['U'],group['H']
    eligible=sorted((q for k in group['rounds'] for q in k['best']),key=scan.angle,reverse=True)
    if not eligible:return None
    seeds=eligible[:3];records=[]
    for gen in range(args.rounds):
        one=set()
        for j,seed in enumerate(seeds):
            base=earlier(args.binary,u,H,seed)
            one.update(aim(base,args.power,idx*3+j,gen))
        rows=sorted(one);stats=[]
        for j,(T,h) in enumerate([(192,.125),(1536,.125),(8192,.0625)]):
            data=scan.evaluate(args.binary,u,H,T,h,rows)
            ok=[q for q in data if q['inFlag']==q['outFlag']==0 and q['inP']<-.25 and q['inE']>.06 and q['outE']<-.0004 and q['outGap']<900 and scan.angle(q)>3.8]
            for q in ok:q['angle']=scan.angle(q);q['L']=q['rho']*q['vt']
            stats.append(dict(time=T,attempted=len(data),both_simple=sum(q['inFlag']==q['outFlag']==0 for q in data),selected=len(ok),over_five=sum(q['angle']>=5 for q in ok)))
            rows=list(map(scan.serialize,ok))
        keep=sorted(ok,key=scan.angle,reverse=True)
        with (args.out/f'aim-{idx}-{gen}.json').open('x') as f:json.dump(keep,f)
        records.append(dict(stages=stats,best=keep[:8]))
        print(u,H,gen,stats[-1],keep[0]['angle'] if keep else None,flush=True)
        if not keep or keep[0]['angle']>=5.35:break
        seeds=keep[:3]
    return dict(U=u,H=H,rounds=records)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path);p.add_argument('--source',type=Path);p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=4);p.add_argument('--power',type=int,default=11);p.add_argument('--rounds',type=int,default=3);args=p.parse_args()
    if args.controls:
        scan.controls(args)
        c=dict(t0=0,g0=7,rho=2.25,p0=-.1,vr=0,vt=.5,L=1.125)
        t,D,r,p,b,L=earlier(args.binary,2.2,3.75,c,32)
        s=scan.evaluate(args.binary,2.2,3.75,0,1/64,[(t,D,r,p,b,L/r)])[0]
        assert abs(s['outGap']-7)<1e-6 and abs(s['outP']+.1)<1e-6 and abs(s['outRadialVelocity'])<1e-6
        print('The known launch was recovered from its earlier section after removing a common rotation.')
    else:
        stuff=json.loads(args.source.read_text())
        groups=[q for q in stuff if q and any(k['best'] for k in q['rounds'])]
        with ThreadPoolExecutor(args.workers) as pool:out=list(pool.map(lambda z:run(args,*z),enumerate(groups)))
        with (args.out/'summary.json').open('x') as f:json.dump(out,f,indent=2)
