"""Independent exact Bernstein root counts and outward-rounded rows on represented superwake trajectories."""
import argparse
import concurrent.futures
import gzip
import json
import numpy as np
from flint import arb as A,ctx
from prepare import DATA
from staged_census import Segment,q,approximate,controls as root_controls

ctx.prec=112


def enclosure(segment,bracket,receiver,t):
    s=A(bracket[0]).union(A(bracket[1]));u=(s-A(segment.start))/A(segment.h);d=A(t)-s
    r=[];v=[]
    for x,c in zip(receiver,segment.c):
        c=list(map(A,c))
        past=c[0]+u*(c[1]+u*(c[2]+u*c[3]))
        r.append(A(x)-past)
        v.append((c[1]+u*(2*c[2]+3*u*c[3]))/A(segment.h))
    J=1-sum(z*w for z,w in zip(r,v))/d
    if J.contains(0):raise ValueError('unresolved Jacobian')
    factor=1/((1+d*d)**A('1.5')*abs(J))
    return abs(J),[z*factor for z in r]


def controls():
    root_controls()
    src=Segment(dict(start='-8',end='0',coefficients=[['-16','2','0','0'],['0']*4,['0']*4]))
    target=[q(-3),q(0),q(0)]
    rt=src.roots(target,q(0),q('1e-10'))
    vals=[enclosure(src,b,target,q(0))for b in rt]
    assert vals[0][0].contains(1)and vals[1][0].contains(3)
    assert vals[0][1][0].overlaps(3/(A(10)**A('1.5')))and vals[1][1][0].overlaps(-1/(3*A(2)**A('1.5')))
    print('Both strictly past affine roots, Jacobians, and individual signed acceleration components enclosed.')


def census_one(path):
    dest=path.with_name(path.name.replace('-paths.json.gz','-census.json'))
    if dest.exists():return
    with gzip.open(path,'rt')as f:raw=json.load(f)
    cfg=json.loads(path.with_name(path.name.replace('-paths.json.gz','.json')).read_text())
    ex=raw['extensions'];r=cfg['r'];n=len(ex[0]['segments'])
    traces=[[Segment(a)for a in p['history']['segments']+e['segments']]for p,e in zip(raw['preparation'],ex)]
    times=['0']+[a['end'] for a in ex[0]['segments']]
    ts=np.array(times,float)
    first=np.searchsorted(ts,cfg['exit1'])if cfg['exit1']is not None else n//5
    kk=sorted(set([0,first,n//2,n-1,n]))
    counts=[]
    for k in kk:
        t=q(times[k]);target=[next(piece.target()for piece in p if piece.end==t)for p in traces]
        nh=np.zeros((6,6),int);min_j=1e20;max_aerr=0.;ancient=0
        for i in range(6):
            acc=[A(0),A(0),A(0)]
            for j,p in enumerate(traces):
                for seg in p:
                    if seg.end>t:break
                    for bracket in seg.roots(target[i],t,q('2e-11')*q(r)):
                        J,v=enclosure(seg,bracket,target[i],t)
                        min_j=min(min_j,float(J.lower()))
                        nh[i,j]+=1;ancient+=int(bracket[1]<=0)
                        sign=1 if (i-j)%2==0 else -1
                        acc=[a+sign*b for a,b in zip(acc,v)]
            if not cfg['surface'] and k<n:
                chart=np.array(ex[i]['segments'][k]['coefficients'],float)[:,2]*2
                max_aerr=max(max_aerr,max(float(abs(b-float(v)).upper())for b,v in zip(acc,chart)))
        counts.append(dict(t=float(ts[k]),counts=nh.tolist(),total=int(np.sum(nh)),self=int(np.trace(nh)),
                           ancient=ancient,min_j_lower=min_j,free_stage_acc_error=max_aerr if not cfg['surface'] and k<n else None))
    dest.write_text(json.dumps(counts,indent=1))
    print(path.name,[(z['total'],round(z['min_j_lower'],5))for z in counts],flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--refine',action='store_true');a=p.parse_args()
    if a.controls:return controls()
    folder=DATA/'superwake';files=sorted(folder.glob('*-h0.0125-p0.1-paths.json.gz'))
    if a.refine:files=sorted(folder.glob('R2-U2.6-*-h0.003125-p0.025-paths.json.gz'))
    with concurrent.futures.ProcessPoolExecutor(3)as pool:list(pool.map(census_one,files))
if __name__=='__main__':main()
