"""Estimate the detection frequency for six independently drawn spherical sites and tangents."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.stats import beta

sphere = runpy.run_path(str(Path(__file__).with_name('smooth-random-spherical-pairs.py')))


def binomial_bounds(k, n, alpha):
    return (0 if k == 0 else beta.ppf(alpha/2, k, n-k+1),
            1 if k == n else beta.ppf(1-alpha/2, k+1, n-k))


def estimate(pair_hits, pair_trials, triple_hits, triple_trials):
    # The two marginal intervals have simultaneous coverage of at least 95%.
    ps = binomial_bounds(pair_hits, pair_trials, .025)
    qs = binomial_bounds(triple_hits, triple_trials, .025)
    p, q = pair_hits/pair_trials, triple_hits/triple_trials
    # A successful assignment excludes every interpair row. A second distinct
    # perfect matching would require two such excluded rows, hence is disjoint.
    return dict(pair_conditions=p, three_given_pair_conditions=q,
                detected_six_member_probability=6*p**3*q,
                simultaneous_interval=[6*u**3*v for u,v in zip(ps,qs)])


def controls():
    assert binomial_bounds(0,1,.05)[0] == 0
    assert abs(binomial_bounds(1,1,.05)[0]-.025) < 1e-14
    assert estimate(1,2,1,2)['detected_six_member_probability'] == 3/8
    sphere['controls']()
    print('Known independent product, six disjoint matchings and exact binomial boundary passed.', flush=True)


def batch(task):
    index, seed, n, conditional = task
    pool=sorted(sphere['pair_pool'](np.random.default_rng(seed),24,n),key=lambda r:r['draw'])
    assert len({r['draw'] for r in pool})==len(pool)
    triples=hits=0
    if conditional:
        # Conditioning on the number accepted preserves their joint iid conditional
        # law. Use disjoint triples in draw order, discarding up to two per batch.
        for j in range(0,len(pool)-2,3):
            triples+=1
            if sphere['groups'](pool,(j,j+1,j+2),24) is not None:
                hits+=1
    return dict(index=index, conditional=conditional, trials=n, accepted=len(pool), triples=triples, hits=hits)


def main(a):
    tasks=[]
    seeds=np.random.SeedSequence(a.seed).spawn(a.pair_batches+a.triple_batches)
    for i, seed in enumerate(seeds):
        tasks.append((i,seed,a.draws,i>=a.pair_batches))
    rows=[]
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        for row in pool.map(batch,tasks,chunksize=1):
            rows.append(row)
            if len(rows)%8==0:
                print('Batches',len(rows),'conditional hits',sum(x['hits'] for x in rows),flush=True)
                a.out.write_text(json.dumps(dict(seed=a.seed,complete=False,rows=rows))+'\n')
    calibration=[r for r in rows if not r['conditional']]
    counts=[sum(r['accepted'] for r in calibration),sum(r['trials'] for r in calibration),
            sum(r['hits'] for r in rows),sum(r['triples'] for r in rows)]
    assert counts[3]>0
    result=dict(seed=a.seed,complete=True,counts=counts,estimate=estimate(*counts),rows=rows)
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(counts,result['estimate'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--seed',type=int,default=31306771)
    parser.add_argument('--draws',type=int,default=524288)
    parser.add_argument('--pair-batches',type=int,default=32)
    parser.add_argument('--triple-batches',type=int,default=320)
    parser.add_argument('--workers',type=int,default=6)
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.controls:controls()
    else:main(args)
