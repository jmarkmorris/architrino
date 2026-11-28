"""Compare two root classifiers on reproducible 3-D cubic histories and shared knots.

Costs include CLI startup and all four directed rows. Histories have dyadic knots and
coefficients. Rational isolation and independent Arb acceleration enclosures are the oracle.
"""
import argparse
from decimal import Decimal
from fractions import Fraction as F
import json
from pathlib import Path
import random
import runpy
import statistics
import subprocess
import time

HERE=Path(__file__).parent
algebra=runpy.run_path(str(HERE/'smooth-cusp-polynomial-reference.py'))
audit=runpy.run_path(str(HERE/'smooth-cusp-centered-audit.py'))


def cubic(a,b,v,w):
    return [a,v,3*(b-a)-2*v-w,2*(a-b)+v+w]


def text(x):
    return str(Decimal(x.numerator)/Decimal(x.denominator))


def panels(seed,kind):
    rng=random.Random(seed)
    def sample(m):return F(rng.randint(-m,m),8)
    points=[[[sample(24) for _ in range(3)] for j in range(2)] for k in range(5)]
    m=2 if kind=='slow' else 24
    velocities=[[[sample(m) for _ in range(3)] for j in range(2)] for k in range(5)]
    velocities[0]=[[F(0)]*3 for _ in range(2)]
    if kind=='slow':
        for k in range(1,5):
            points[k]=[[x+sample(1) for x in member] for member in points[k-1]]
    if kind.startswith('join'):
        # Right derivative of a unit-age hit is transverse, ordinary or tangent.
        points[-2][1]=[points[-1][0][0]-1,*points[-1][0][1:]]
        velocities[-2][1][0]=dict(join=F(0),join_tangent=F(1),join_near=1-F(1,1024))[kind]
    zero=F(0)
    output=[(-F(32),-F(4),[[[x,zero,zero,zero] for x in p] for p in points[0]])]
    for k in range(4):
        paths=[list(map(cubic,points[k][j],points[k+1][j],velocities[k][j],velocities[k+1][j])) for j in range(2)]
        output.append((F(k-4),F(k-3),paths))
    return output


def save(p,path):
    with path.open('w') as f:
        for a,b,paths in p:
            data=[a,b]+[v for member in paths for axis in member for v in axis]
            print(*map(text,data),file=f)


def controls():
    algebra['controls']();audit['known']()
    p=panels(7,'join')
    for (_,b,old),(a,_,new) in zip(p,p[1:]):
        assert a==b
        for left,right in zip(old,new):
            for l,r in zip(left,right):
                w=28 if a==-4 else 1
                assert algebra['evaluate'](l,w)==r[0]
                assert l[1]+2*w*l[2]+3*w*w*l[3]==r[1]
    for k,mul in [('join',1),('join_near',1),('join_tangent',2)]:
        roots=algebra['census'](panels(7,k),0,1)
        assert any(z['age']==['1','1'] and z['multiplicity']==mul for z in roots)
    print('C1 knots and independent known unit-age ordinary, near-tangent and double hits passed.')


def run(args):
    args.out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for k in range(args.seeds):
        for kind in ['slow','random','join','join_near','join_tangent']:
            p=panels(k,kind)
            path=args.out/f'{kind}-{k}.dat'
            save(p,path)
            assert algebra['load'](path)==p
            ref=[dict(target=i,source=j,roots=algebra['census'](p,i,j)) for i in range(2) for j in range(2)]
            singular=any(z['multiplicity']>1 for row in ref for z in row['roots'])
            truth={} if singular else {(r['target'],r['source']):audit['reference'](p,r,'+-') for r in ref}
            for label,binary in [('baseline',args.baseline),('centered',args.centered)][::(-1 if k%2 else 1)]:
                before=time.perf_counter()
                s=subprocess.run([binary,'--ensemble-trace',path,'5e-9','+-','3'],capture_output=True,text=True)
                wall=time.perf_counter()-before
                if s.returncode==0:
                    assert not singular,(kind,k)
                    audit['audit'](s.stdout,ref,truth)
                rows.append(dict(seed=k,kind=kind,build=label,singular=singular,
                            status='verified' if s.returncode==0 else s.stderr.splitlines()[-1][-500:],wall_s=wall,
                            rational_counts=[len(r['roots']) for r in ref]))
        (args.out/'results.json').write_text(json.dumps(rows,indent=2)+'\n')
        print('completed seed',k,flush=True)
    for build in ['baseline','centered']:
        for kind in sorted(set(x['kind'] for x in rows)):
            group=[x for x in rows if x['kind']==kind and x['build']==build]
            print(build,kind,sum(x['status']=='verified' for x in group),'/',len(group),statistics.median(x['wall_s'] for x in group))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--baseline',type=Path);p.add_argument('--centered',type=Path)
    p.add_argument('--seeds',type=int,default=24);p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:run(a)
