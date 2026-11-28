"""Test the independent cyclic linearization on the six fitted two-equator rotors."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'smooth_surface_flight_20261123'))
from modes import ledger, roots_for


def coordinates(row):
    n = row['n']
    phase = 2*np.pi*np.arange(n)/n
    radii = np.repeat([row['outer'],row['inner']],n)
    angles = np.r_[phase,phase+row['phase']]
    signs = (-1.)**np.arange(n) if row['alternating'] else np.ones(n)
    return np.c_[radii,angles,np.zeros(2*n)], np.r_[signs,row['cross']*signs]


def analyze(row):
    cyl, signs = coordinates(row)
    record = roots_for(('rims',row['n']),dict(cyl=cyl,signs=signs,w=row['omega'],pars=row))
    return record


def controls():
    w = .5962640899779436
    c, q = coordinates(dict(n=2,outer=.6854051159198988,inner=.6854051159198988,
                            phase=np.pi/2,alternating=0,cross=-1))
    for i in range(4):
        a, rows = ledger(c,q,w,i)
        assert len(rows)==3 and np.linalg.norm(a-[-w*w*c[i,0],0,0])<2e-14
    print('Two-rim indexing reproduces all four independent square accelerations.')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--source',type=Path)
    p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=3)
    a=p.parse_args()
    if a.controls:
        controls()
        return
    families={}
    for line in a.source.read_text().splitlines():
        for row in json.loads(line)['candidates']:
            # Mirror orientation and cyclic relabeling of an alternating rim
            # can change relative polarity. Each entry must still balance independently.
            key=(row['n'],round(row['fast'],5),round(row['slow'],5),round(row['outer'],5))
            families.setdefault(key,row)
    with ProcessPoolExecutor(max_workers=a.workers) as pool,a.out.open('x') as out:
        for record in pool.map(analyze,families.values()):
            print(json.dumps(record),file=out,flush=True)
            print(record['pars']['n'],record['independent_relative_balance'],flush=True)


if __name__=='__main__':main()
