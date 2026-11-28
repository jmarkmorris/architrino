"""Paired sign permutations at common physical times and wake transits of a periodic cube."""

import argparse
import csv
import json
import math
from pathlib import Path
import runpy

import numpy as np
from scipy.special import beta, betainc

obs = runpy.run_path(str(Path(__file__).with_name('smooth-periodic-cube-observables.py')))


def expected_nearest(n, length):
    # Integrate the exact nearest-neighbor survival probability through L/2,
    # then majorize the remaining tail by its value at L/2 times its length.
    volume = 4*math.pi/3
    lower = length*beta(1/3,n)*betainc(1/3,n,math.pi/6)/(3*volume**(1/3))
    return lower, lower+length*(math.sqrt(3)-1)/2*(1-math.pi/6)**(n-1)


def selectors(time, length):
    desired = {f't={x:g}':x for x in (.25,.5,1,1.125,1.25,2,4)}
    desired.update({f't/L={x:g}':x*length for x in (.5,1,1.5,2,2.5,2.7,3)})
    desired['last'] = time[-1]
    matches = {}
    for label,t in desired.items():
        where=np.flatnonzero(np.abs(time-t)<=1e-9)
        if len(where):matches[label]=int(where[0])
    return matches


def one_run(meta, root, draws):
    t,p,x,_=obs['read_history'](root/meta['trajectory'])
    n,L,seed=meta['N'],meta['L'],meta['seed']
    geo=obs['Geometry'](x,p,L);d=geo.distances(); nearest,nn,_=geo.graph(d)
    assert (nn>=0).all(), 'Tied nearest neighbor requires tie-aware statistic'
    rng=np.random.default_rng(np.random.SeedSequence([19117,n,seed,round(10000*L)]))
    labels=np.stack([rng.permutation(p) for _ in range(draws)])
    baseline=(p!=p[nn[0]]).sum()
    zero=(labels!=labels[:,nn[0]]).sum(axis=1)
    radius=min(.5,.5*L/n**(1/3))
    out={}
    for label,i in selectors(t,L).items():
        observed=(p!=p[nn[i]]).sum()
        random=(labels!=labels[:,nn[i]]).sum(axis=1)
        close=d[i]<=radius
        out[label]=(baseline,observed,zero,random,np.mean(nearest[0]),np.mean(nearest[i]),
                    np.sum(close & geo.opposite),np.sum(close))
    return out


def aggregate(groups, draws):
    rows=[]
    for (cohort,n,L),records in sorted(groups.items()):
        for label in sorted(set.union(*(set(r.keys()) for _,r in records))):
            selected=[(seed,result[label]) for seed,result in records if label in result]
            vals=[v for _,v in selected];nr=len(selected); total=n*nr
            before=sum(v[0] for v in vals);after=sum(v[1] for v in vals)
            null=sum(v[3] for v in vals)/total
            diff=sum(v[3]-v[2] for v in vals)
            low,mid,high=np.quantile(null,[.05,.5,.95]);change=after-before
            q0,q1=np.quantile(diff/total,[.05,.95]);base,end=np.mean([[v[4],v[5]] for v in vals],axis=0)
            elig=sum(v[7] for v in vals);opposite=sum(v[6] for v in vals)
            lower,upper=expected_nearest(n,L)
            rows.append(dict(cohort=cohort,N=n,L=L,at=label,seeds=nr,launches=len(records),
                seed_ids=' '.join(str(s) for s,_ in selected),opposite_by_seed=' '.join(f'{v[1]/n:.4f}' for v in vals),
                initial_opposite=before/total,opposite=after/total,delta=change/total,
                shuffle_q05=low,shuffle_median=mid,shuffle_q95=high,delta_null_q05=q0,delta_null_q95=q1,
                paired_shuffle_tail_lower=(1+np.sum(diff<=change))/(draws+1),
                paired_shuffle_tail_upper=(1+np.sum(diff>=change))/(draws+1),
                mean_nearest=end,nearest_vs_launch=end/base,iid_mean_lower=lower,iid_mean_upper=upper,
                nearest_vs_iid_lower=end/upper,nearest_vs_iid_upper=end/lower,
                all_close=elig,opposite_close=opposite,opposite_close_fraction=opposite/elig if elig else None))
    return rows


def controls():
    # Four sites in two reciprocal dyads, with one of the three perfect
    # matchings chosen before and another after. Exactly two of six balanced
    # assignments put like signs within either fixed matching.
    from itertools import combinations
    p=np.ones((6,4),dtype=int)
    for m,inds in enumerate(combinations(range(4),2)):p[m,list(inds)]=-1
    first=np.array([1,0,3,2]);second=np.array([2,3,0,1]);a=(p!=p[:,first]).sum(axis=1);b=(p!=p[:,second]).sum(axis=1)
    vals=(a[0],b[0],a,b,1.,.5,2,2)
    result=aggregate({('control',4,2):[(1,{'last':vals})]},6)[0]
    assert result['initial_opposite']==0 and result['opposite']==1 and result['paired_shuffle_tail_upper']==3/7
    lo,hi=expected_nearest(2,1)
    assert abs(lo-(.5-math.pi/48))<1e-14 and hi>=lo
    print('Enumerated six balanced sign permutations and analytic two-site survival integral passed.')


if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__);q.add_argument('--controls',action='store_true')
    q.add_argument('--manifest',type=Path,nargs='+');q.add_argument('--out',type=Path);q.add_argument('--draws',type=int,default=4095)
    a=q.parse_args()
    if a.controls:controls()
    else:
        groups={}
        for manifest in a.manifest:
            for m in json.loads(manifest.read_text())['runs']:
                if not (manifest.parent/m['status']).exists():continue
                values=one_run(m,manifest.parent,a.draws)
                groups.setdefault((m['cohort'],m['N'],m['L']),[]).append((m['seed'],values))
        rows=aggregate(groups,a.draws);a.out.parent.mkdir(parents=True,exist_ok=True)
        with a.out.open('w') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
        print(f'{len(rows)} matched groups written to {a.out}')
