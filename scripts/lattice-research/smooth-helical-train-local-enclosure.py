"""Outward enclosures of the rotating-frame eigenvalues for one freely moving receiver."""
import argparse
import json
from math import comb
from pathlib import Path

import numpy as np
from flint import arb as A, acb, ctx

ctx.prec=144
DATA=Path('.local-data/smooth-six-hour/lattice')
I=np.array([[A(int(i==j)) for j in range(3)] for i in range(3)],dtype=object)


def hull(x):
    return (-x).union(x)


def curvature(n,r,a,k,w,sign):
    L=n*a
    e=hull(4*r*r/L)
    d0=L/(2-sign)
    for _ in range(8):
        thick=2*r*r*(1-(n*k-w*(d0+e)).cos())
        e=e.intersection(-sign*thick/(L+(L*L-3*thick).sqrt()))
    d=d0+e
    s,c=(n*k-w*d).sin_cos()
    D=np.array([2*d-L,r*(1-c),-r*s],dtype=object)
    v=np.array([A(2),-r*w*s,r*w*c],dtype=object)
    # D·acc = r² w²(1-c).  Transverse ages solve a scalar implicit equation.
    h=1-(D@v)/d
    assert h*(-sign)>0
    grad=D/(d*h)
    gg=np.outer(grad,grad)
    mixed=np.outer(grad,v)
    dd=(I+mixed+mixed.T+(3+r*r*w*w*c)*gg)/(d*h)
    b=1+d*d
    f=d/(b*b.sqrt());fp=(1-2*d*d)/(b*b*b.sqrt())
    return (-sign)*(fp*gg+f*dd)


def far(N,r,a,w):
    # At all roots d>=n a/3 by the axial projection.  At distant roots
    # the signed axial projection has its nominal sign, since |e|<=4r²/L.
    L=(N+1)*a
    assert (L/3)>8*r*r/L
    d=L/3
    m=1-2*(2*r/d)**2-2*r*r*abs(w)/d
    assert m>0
    speed=(4+r*r*w*w).sqrt()
    cap=2/m**2+(1+2*speed/m+(3+r*r*w*w)/m**2)/m
    # Both roots for each shell, sum_{n>N} n^-3 <=1/(2N²).
    return 27*cap/(a**3*N**2)


def coefficients(L,w):
    K=L.copy()
    K[1,1]+=w*w;K[2,2]+=w*w
    a,b,c=K[0,0],K[1,1],K[2,2];d,e,f=K[0,1],K[0,2],K[1,2]
    det=a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d
    return [-det,a*b+a*c+b*c-d*d-e*e-f*f-4*w*w*a,4*w*w-a-b-c,A(1)]


def disk_test(P,z,r):
    # Exact Taylor coefficients of the sixth-degree polynomial P(s²).
    terms=[sum(P[k]*comb(2*k,i)*z**(2*k-i) for k in range((i+1)//2,4)) for i in range(7)]
    return abs(terms[1])*r-sum(abs(c)*r**i for i,c in enumerate(terms) if i!=1)


def controls():
    for sign,d,b in [(1,A(3),A(1)),(-1,A(1),A(3))]:
        H=curvature(1,A(0),A(3),A(0),A(0),sign)
        den=1+d*d
        assert H[1,1].overlaps(1/(b*den*den.sqrt()))
    L=I.copy();L[1,1]=A(4);L[2,2]=A(9)
    P=coefficients(L,A(0))
    assert all(x==y for x,y in zip(P,[-36,49,-14,1]))
    assert disk_test(P,acb('1.001'),A('.01'))>0 and disk_test(P,acb('1.1'),A('.01'))<0
    print("Implicit affine Hessian, known gyroscopic-free sextic, and positive/negative root disks passed.")


def run(r,N,guess):
    data=json.loads((DATA/f'helical-train-{r}.json').read_text())
    # Every existence-proof fixed point lies in its bounded image. Decimal
    # padding covers serialization of the center and the image widths.
    assert all(0<x<y for x,y in zip(data['image_upper'],data['half_width']))
    a,k,w=[A(str(x))+hull(A(str(width))+A('1e-14')) for x,width in zip(data['center'],data['image_upper'])]
    rad=A(str(r))
    L=np.array([[A(0) for _ in range(3)] for _ in range(3)],dtype=object)
    for n in range(1,N+1):
        for sign in (-1,1):
            L+=(-1)**n*curvature(n,rad,a,k,w,sign)
    tail=far(N,rad,a,w)
    P=coefficients(L+hull(tail),w)
    center=acb(A(str(guess[0])),A(str(guess[1])))
    for radius in ['.0001','.0002','.0005','.001','.002','.004','.008','.012','.02']:
        delta=A(radius);margin=disk_test(P,center,delta)
        if margin>0:break
    assert margin>0 and center.real>delta,(r,P)
    return dict(center=guess,root_disk=radius,radius=r,terms=N,remote_hessian_norm=str(tail),polynomial=list(map(str,P)),rouche_margin=str(margin),growth_lower=str(center.real-delta))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--terms',type=int,default=512);p.add_argument('--out',type=Path)
    arg=p.parse_args()
    if arg.controls:controls()
    else:
        results=[run(r,arg.terms,root) for r,root in [(0.8,[.07369,.11576]),(.5,[.08126,.15601]),(.3,[.06467,.18187]),(.1,[.024205,.19887])]]
        with arg.out.open('x') as f:json.dump(results,f,indent=2)
        print(json.dumps(results))
