"""Exact Bernstein coefficient bounds for the represented C1 collinear formation history."""
import argparse
import csv
from fractions import Fraction as F
import json
from pathlib import Path


def extrema(rows,start,end,form):
    """Bounds for a cubic observable or its velocity on intervals that overlap [start,end]."""
    lower=upper=None
    for (a,x,v),(b,y,w) in zip(rows,rows[1:]):
        if b<start or a>end:continue
        h=b-a
        m,j=form
        if m=='speed':
            cs=[v[j],3*(y[j]-x[j])/h-v[j]-w[j],w[j]]
        else:
            if m=='gap':p=x[0]-x[1];q=y[0]-y[1];vp=v[0]-v[1];vq=w[0]-w[1]
            elif m=='front':p=x[j]-a;q=y[j]-b;vp=v[j]-1;vq=w[j]-1
            else:raise ValueError(form)
            cs=[p,p+h*vp/3,q-h*vq/3,q]
        low,hi=min(cs),max(cs)
        lower=low if lower is None else min(lower,low)
        upper=hi if upper is None else max(upper,hi)
    if lower is None:raise ValueError('empty interval')
    return [float(lower),float(upper)]


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--trace',type=Path)
    p.add_argument('--dt',type=float);p.add_argument('--stride',type=int,default=1)
    a=p.parse_args()
    if a.controls:
        rows=[(F(t),(F(2*t+3),F(t+1)),(F(2),F(1))) for t in range(4)]
        assert extrema(rows,0,3,('speed',0))==[2.,2.] and extrema(rows,0,3,('gap',0))==[2.,5.]
        # Whole-interval Bernstein coefficients for x(t)=t^3 are exact.
        rows=[(F(0),(F(0),F(0)),(F(0),F(0))),(F(1),(F(1),F(0)),(F(3),F(0)))]
        assert extrema(rows,0,1,('speed',0))==[0.,3.]
        print('Affine gap and speed bounds and exact cubic derivative control passed');return
    rows=[(F(0),(F(0),F(6)),(F('.995'),F('.995')))]
    with a.trace.open() as f:
        for k,r in enumerate(csv.DictReader(f),1):
            t=F(r['t'])
            if t>F('15.1'):break
            if k%a.stride==0 or t==15:rows.append((t,tuple(F(r['x'+j]) for j in ('left','right')),
                                                      tuple(F(r['v'+j]) for j in ('left','right'))))
    t,x,v=next(r for r in rows if r[0]==15)
    d=float(x[0]-x[1]);u=float(v[0]);p=float(v[0]-v[1])
    energy=p*p/2+1/(1+(d/(u-1))**2)**.5-1/(1+(d/(u+1))**2)**.5
    for j in [0,1]:
        print('early front through 9.375',j,extrema(rows,F(0),F('9.375'),('front',j)))
        print('speed after 9.375',j,extrema(rows,F('9.375'),F(15),('speed',j)))
    print('leader front through 4',extrema(rows,F(0),F(4),('front',0)))
    print('leader speed after 4',extrema(rows,F(4),F(15),('speed',0)))
    print('leader speed after 7',extrema(rows,F(7),F(15),('speed',0)))
    print('gap after 9.375',extrema(rows,F('9.375'),F(15),('gap',0)))
    bounds=extrema(rows,F(7),F(7),('front',0))
    print('lower bound z(7)',bounds[0]+.005*7-6)
    print('T=15',dict(z=float(x[0]-F('.995')*t-6),v=u,D=d,Ddot=p,E=energy,
                       trailer_front=float(x[1]-t)))


if __name__=='__main__':main()
