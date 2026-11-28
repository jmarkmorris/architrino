"""Exact-rational Bernstein isolation of every strictly past nominal cubic root at selected times."""
import argparse
from fractions import Fraction
from math import comb
import gzip
import json
import numpy as np
from flint import fmpq as Q
from prepare import DATA
from eom_runs import run_paths
from staged import make_paths,offsets

def q(s):
    f=Fraction(str(s))
    return Q(f.numerator,f.denominator)


def approximate(x):
    return int(x.p)/int(x.q)


def bernstein(a,n):
    return [sum(a[j]*comb(k,j)/comb(n,j) for j in range(k+1)) for k in range(n+1)]


def variations(b):
    signs=[1 if x>0 else -1 for x in b if x]
    return sum(x!=y for x,y in zip(signs,signs[1:]))


def bisect(b):
    rows=[b]
    while len(rows[-1])>1:rows.append([(x+y)/2 for x,y in zip(rows[-1],rows[-1][1:])])
    return [r[0]for r in rows],[r[-1]for r in rows[::-1]]


def isolate(b,lo,hi,tol):
    result=[]
    if not any(b):
        raise ValueError('whole segment on cone')
    if not b[-1]:result.append((hi,hi))
    def inside(v,a,c,depth):
        n=variations(v)
        if not n:return
        if n==1 and c-a<=tol:
            result.append((a,c));return
        if depth==90:raise ValueError('unresolved non-simple cluster')
        left,right=bisect(v);mid=(a+c)/2
        if not left[-1]:result.append((mid,mid))
        inside(left,a,mid,depth+1);inside(right,mid,c,depth+1)
    inside(b,lo,hi,0)
    return result


class Segment:
    def __init__(self,row):
        self.start=q(row['start']);self.end=q(row['end']);self.h=self.end-self.start
        self.c=[[q(z)*self.h**k for k,z in enumerate(axis)]for axis in row['coefficients']]
        self.bounds=[(min(t),max(t))for t in (bernstein(axis,3) for axis in self.c)]
    def target(self):
        return [sum(axis)for axis in self.c]
    def polynomial(self,x,t):
        a=[Q(0)for j in range(7)]
        for i in range(3):
            v=[self.c[i][0]-x[i],*self.c[i][1:]]
            for k in range(4):
                for j in range(4):a[k+j]+=v[k]*v[j]
        age=t-self.start
        a[0]-=age**2;a[1]+=2*self.h*age;a[2]-=self.h**2
        return a
    def roots(self,x,t,tol):
        low=Q(0);high=Q(0)
        for xi,(a,b) in zip(x,self.bounds):
            low+=max(a-xi,xi-b,Q(0))**2
            high+=max(abs(xi-a),abs(xi-b))**2
        if low>(t-self.start)**2 or high<(t-self.end)**2:return []
        return [(a,b)for a,b in isolate(bernstein(self.polynomial(x,t),6),self.start,self.end,tol) if a<t]


def controls():
    # Analytic superwake affine source at x=2s and receiver at x=-3, time 0. Ages 1 and 3.
    zero=['0']*4
    seg=Segment(dict(start='-8',end='0',coefficients=[['-16','2','0','0'],zero,zero]))
    rt=seg.roots([Q(-3),Q(0),Q(0)],Q(0),q('1e-10'))
    assert len(rt)==2 and all(any(a<=z<=b for a,b in rt)for z in [-3,-1]),rt
    assert seg.roots([Q(0),Q(0),Q(0)],Q(0),q('1e-10'))==[]
    fixed=Segment(dict(start='-8',end='0',coefficients=[['2','0','0','0'],zero,zero]))
    assert fixed.roots([Q(-3),Q(0),Q(0)],Q(0),q('1e-10'))==[(Q(-5),Q(-5))]
    print('Exact two affine hits, excluded coeval self, and one stationary age passed.',flush=True)


def run(r,noise,seed,h,t,frac):
    paths=make_paths(r,t,.5,offsets(seed,noise),tail_fraction=frac)
    tag=f'root-census-R{r:g}-j{noise:g}-s{seed}-h{h:g}-tail{frac:g}'
    archive=DATA/'staged'/(tag+'-nominals.json.gz')
    if archive.exists():
        with gzip.open(archive,'rt') as f: prepared=json.load(f)
    else:
        out,x,v,a,sec=run_paths(tag,r,paths,False,t,h)
        prepared=dict(preparation=paths,extensions=out['publishedExtensions'],resolvedModel=out['resolvedModel'],
                      acceptedCoverage=out['acceptedCoverage'],evidence=out['evidence'])
        with gzip.open(archive,'wt') as f:json.dump(prepared,f,separators=(',',':'))
    paths=[[Segment(piece)for piece in p['history']['segments']+ex['segments']]
           for p,ex in zip(prepared['preparation'],prepared['extensions'])]
    results=[]
    for time in [0,.5,2,4,8,20,50,t]:
        t0=q(time)
        node=[next(seg.target()for seg in p if seg.end==t0)for p in paths]
        hits=[];counts=np.zeros((6,6),int)
        for i in range(6):
            for j,p in enumerate(paths):
                for l,seg in enumerate(p):
                    if seg.end>t0:break
                    for a,b in seg.roots(node[i],t0,q('1e-9')):
                        kind='old' if l==0 else ('join' if seg.end<=-10 else ('recent-past' if seg.end<=0 else 'evolved'))
                        hits.append(dict(receiver=i,source=j,kind=kind,age=[approximate(t0-b),approximate(t0-a)]))
                        counts[i,j]+=1
        expected=np.ones((6,6),int)
        expected[[1,3,5],[0,2,4]]+=2
        if not np.array_equal(counts,expected):raise ValueError((time,counts))
        if sum(a['kind']=='old'for a in hits)!=36 or any(a['kind']=='join' for a in hits):
            raise ValueError((time,hits))
        results.append(dict(t=time,counts=counts.tolist(),hits=hits))
        print(tag,time,sum(map(sum,counts)),flush=True)
    (DATA/'staged'/(tag+'.json')).write_text(json.dumps(results,indent=1))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--radius',type=float,default=160.)
    p.add_argument('--noise',type=float,default=.012);p.add_argument('--seed',type=int,default=6719);p.add_argument('--step',type=float,default=.1);p.add_argument('--T',type=float,default=85.);p.add_argument('--fraction',type=float,default=1)
    a=p.parse_args()
    if a.controls:controls()
    else:run(a.radius,a.noise,a.seed,a.step,a.T,a.fraction)
