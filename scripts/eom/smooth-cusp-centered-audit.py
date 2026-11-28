"""Compare baseline and research EOM censuses against independent algebraic root brackets."""
import argparse
import csv
from fractions import Fraction as F
import json
from pathlib import Path
import random
import resource
import runpy
import statistics
import subprocess
import time

from flint import arb, ctx, fmpq

ctx.prec = 160
algebra = runpy.run_path(str(Path(__file__).with_name('smooth-cusp-polynomial-reference.py')))


def ball(x):
    v = F(x)
    return arb(fmpq(v.numerator,v.denominator))


def reference(panels, row, signs):
    total = [arb(0) for _ in range(3)]
    target, source = row['target'], row['source']
    a,b,paths = panels[-1]
    point = [algebra['evaluate'](component,b-a) for component in paths[target]]
    for root in row['roots']:
        older, younger = -F(root['age'][1]), -F(root['age'][0])
        a,b,paths = next(p for p in panels if p[0] <= older and younger <= p[1] and older < p[1])
        time_ = ball(older-a).union(ball(younger-a))
        diff = []
        for index,component in enumerate(paths[source]):
            value = arb(0)
            for k in reversed(component):
                value = value*time_+ball(k)
            diff.append(ball(point[index])-value)
        J = abs(ball(root['n_dot_v_minus_one'][0]).union(ball(root['n_dot_v_minus_one'][1])))
        base = 1+sum(r*r for r in diff)
        weight = (1 if signs[target]==signs[source] else -1)/(base*base.sqrt()*J)
        total = [x+r*weight for x,r in zip(total,diff)]
    return total


def audit(stdout, expected, truth):
    seen = set()
    rows = {(r['target'],r['source']):r for r in expected}
    for parts in csv.reader(stdout.splitlines()):
        i,j,count = map(int,parts[:3])
        if (i,j) in seen or (i,j) not in rows:
            raise ValueError('duplicate or unexpected directed row')
        seen.add((i,j))
        roots = sorted(rows[i,j]['roots'],key=lambda r:F(r['age'][0]))
        emitted = sorted(zip(map(float,parts[9::2]),map(float,parts[10::2])))
        if count != len(roots) or count != len(emitted):
            raise ValueError(f'root count disagrees on {i,j}')
        for (lo,hi),r in zip(emitted,roots):
            if not (F(lo)<=F(r['age'][0])<=F(r['age'][1])<=F(hi)):
                raise ValueError(f'certified age excludes the independent rational bracket on {i,j}')
        for c in range(3):
            lo,hi = map(float,parts[3+2*c:5+2*c])
            actual = truth[i,j][c]
            if not (ball(lo)<=actual and actual<=ball(hi)):
                raise ValueError(f'acceleration containment fails on {i,j,c}: {actual} vs [{lo},{hi}]')
    if seen != set(rows):
        raise ValueError('incomplete census')


def known():
    rows = [{'target':0,'source':1,'roots':[{'age':['1','1'],'multiplicity':1}]}]
    truth = {(0,1):[arb(2),arb(0),arb(0)]}
    good = '0,1,1,2,2,0,0,0,0,1,1'
    audit(good,rows,truth)
    for bad in (good.replace(',1,1,2',',1,0,2'),good.replace(',2,2,',',3,4,'),good[:-3]+'2,2'):
        try:
            audit(bad,rows,truth)
        except ValueError:
            continue
        raise AssertionError('known bad enclosure passed')
    # Independent known magnitude and sign at unit age.
    raw = [F(0)]*4
    panels = [(-F(2),F(0),[[[F(1),*raw[1:]],raw,raw],[raw,raw,raw]])]
    roots = algebra['census'](panels,0,1)
    val = reference(panels,dict(target=0,source=1,roots=roots),'+-')
    assert abs(val[0]+1/(2*arb(2).sqrt())) < arb('1e-40') and val[1]==0 and val[2]==0
    print('Known row, wrong count, excluded age, wrong acceleration and signed unit-distance response passed')


def run(args):
    paths = {p.name:p for p in args.files}
    cases = {}
    for f in args.truth:
        for r in map(json.loads,f.read_text().splitlines()):
            name = r['input']
            if name not in paths:
                continue
            physical = name.startswith('mesh-')
            signs = '+--+' if physical else '+-'
            panels = algebra['load'](paths[name])
            ordinary = not any(z['multiplicity']>1 for row in r['directed'] for z in row['roots'])
            truth = {(row['target'],row['source']):reference(panels,row,signs) for row in r['directed']} if ordinary else {}
            cases[name] = r['directed'], signs, ordinary, truth
    if set(cases) != set(paths):
        raise ValueError('missing independent truth')
    random_ = random.Random(4089)
    runs = []
    for repeat in range(args.repeats):
        jobs = [(name,variant,binary) for name in sorted(paths) for variant,binary in
                [('baseline',args.baseline),('centered',args.centered)]]
        random_.shuffle(jobs)
        for name,variant,binary in jobs:
            directed, signs, ordinary, truth = cases[name]
            ru = resource.getrusage(resource.RUSAGE_CHILDREN)
            start = time.perf_counter()
            result = subprocess.run([binary,'--ensemble-trace',paths[name],args.tolerance,signs,'3'],
                                    text=True,capture_output=True)
            wall = time.perf_counter()-start
            after = resource.getrusage(resource.RUSAGE_CHILDREN)
            cpu = after.ru_utime-ru.ru_utime+after.ru_stime-ru.ru_stime
            if result.returncode==0:
                if not ordinary:
                    raise ValueError('genuine multiple root accepted as ordinary')
                audit(result.stdout,directed,truth)
                status = 'certified_all_contain'
            elif 'caustic_route_required' in result.stderr:
                status = 'caustic_route_required'
            elif 'root_cell_budget_exhausted' in result.stderr:
                status = 'root_cell_budget_exhausted'
            else:
                raise RuntimeError(result.stderr)
            runs.append(dict(name=name,variant=variant,tolerance=args.tolerance,repeat=repeat,
                             status=status,wall_s=wall,cpu_s=cpu))
    with args.out.open('x') as out:
        for r in runs:
            print(json.dumps(r),file=out)
    for variant in ('baseline','centered'):
        sample = [r for r in runs if r['variant']==variant]
        print(variant,len(sample),sum(r['status']=='certified_all_contain' for r in sample),
              'median wall',statistics.median(r['wall_s'] for r in sample))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--baseline',type=Path)
    parser.add_argument('--centered',type=Path)
    parser.add_argument('--files',nargs='+',type=Path)
    parser.add_argument('--truth',nargs='+',type=Path)
    parser.add_argument('--tolerance',default='5e-9')
    parser.add_argument('--repeats',type=int,default=3)
    parser.add_argument('--out',type=Path)
    args = parser.parse_args()
    if args.controls:
        known()
    else:
        run(args)
