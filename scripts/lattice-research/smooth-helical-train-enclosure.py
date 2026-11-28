"""Existence in the infinite nonlinear train by an interval block and a uniform remote tail."""
import argparse
import json
import math
from pathlib import Path
import runpy

from flint import arb as A, ctx
import numpy as np

train=runpy.run_path(str(Path(__file__).with_name('smooth-infinite-train-enclosure.py')))
balance=train['balance']
def error(x):return (-x).union(x)

class Jet:
    def __init__(self,v,g=()):
        self.v=v if isinstance(v,A) else A(v);self.g=tuple(g) if len(g) else (A(0),)*3
    def __add__(self,b):
        if not isinstance(b,Jet):return Jet(self.v+b,self.g)
        return Jet(self.v+b.v,[v+w for v,w in zip(self.g,b.g)])
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,[-v for v in self.g])
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet):return Jet(self.v*b,[v*b for v in self.g])
        return Jet(self.v*b.v,[v*b.v+self.v*w for v,w in zip(self.g,b.g)])
    __rmul__=__mul__
    def __truediv__(self,b):
        if not isinstance(b,Jet):return self*(1/A(b))
        val=self.v/b.v
        return Jet(val,[(v-val*w)/b.v for v,w in zip(self.g,b.g)])
    def sqrt(self):
        val=self.v.sqrt();return Jet(val,[v/(2*val) for v in self.g])
    def trig(self):
        s,c=self.v.sin_cos()
        return Jet(s,[v*c for v in self.g]),Jet(c,[-v*s for v in self.g])


def ages(L,k,w,n,sign,r):
    b=2-sign
    d0=L/b
    e=error(4*r*r/L.v)
    disc=L.v**2-12*r*r
    assert disc>0 and disc.sqrt()>r*r*abs(w.v)
    for _ in range(7):
        phase=n*k.v-w.v*(d0.v+e)
        G=2*r*r*(1-phase.cos())
        e=e.intersection(-sign*G/(L.v+(L.v**2-3*G).sqrt()))
    phase=n*k-w*(d0+e)
    si,co=phase.trig()
    # F=-2 sign L e - 3 e² - 2 r²(1-cos(phase)).
    F=-2*sign*L*e-3*e*e-2*r*r*(1-co)
    Fe=-2*sign*L.v-6*e+2*r*r*w.v*si.v
    assert not Fe.contains(0)
    return d0+Jet(e,[-v/Fe for v in F.g])


def field(z,r,N):
    a,k,w=[Jet(v,[int(i==j) for j in range(3)]) for i,v in enumerate(z)]
    affine=Jet(balance(a.v),[balance(a.v,True),A(0),A(0)])
    res=[affine,w*w,Jet(0)]
    for n in range(1,N+1):
        L=n*a
        for sign in (-1,1):
            b=2-sign
            d=ages(L,k,w,n,sign,r)
            si,co=(n*k-w*d).trig()
            dx=2*d-L;J=1-(2*dx-w*si*(r*r))/d
            assert (-sign*J.v)>0
            m=1+d*d
            coef=Jet((-1)**n)/((-sign)*J*m*m.sqrt())
            d0=L/b;m0=1+d0*d0
            res[0]+=coef*dx-(A((-1)**n*sign)/b)*d0/(m0*m0.sqrt())
            res[1]+=coef*(1-co)
            res[2]-=coef*si
    return np.array([v.v for v in res],dtype=object),np.array([v.g for v in res],dtype=object)


def remote(a,w,r,N):
    # Set L=n a and scale every bound so its L-power can be summed explicitly.
    L=(N+1)*a
    caps=[A(0) for _ in range(3)]
    for sign in (-1,1):
        b=2-sign
        e=4*r*r                  # |delta d| <= e/L
        h=A(1)/b-e/L**2         # d >= h L
        # |J-J0| <= j/L; J0 = 1-2 sign has magnitude b.
        j=(2*b*e/L+r*r*abs(w))/h
        m=b-j/L
        assert h>0 and m>0
        scaled=h**-3/m
        caps[1]+=2*scaled;caps[2]+=scaled
        # |dx-dx0| <= 2e/L; |G'(d)|<=3/(hL)^4, and
        # |1/|J|-1/b| <= j/(m*b*L), where G=(1+d²)^(-3/2).
        caps[0]+=2*e*scaled/L+(3*e/(b*m*h**4))/L + b*j/m
    return np.array([c/(2*a**3*N**2) for c in caps],dtype=object)


def controls():
    ctx.prec=128
    z=[A('3.3445'),A('2.455'),A('-.504')]
    L=Jet(3*z[0],[3,0,0])
    for sign in (-1,1):
        d=ages(L,Jet(z[1]),Jet(z[2]),3,sign,A(0))
        assert (d.v-L.v/(2-sign)).contains(0)
        assert (d.g[0]-A(3)/(2-sign)).contains(0)
    v,J=field(z,A(0),4)
    assert (v[0]-balance(z[0])).contains(0) and (J[0,0]-balance(z[0],True)).contains(0)
    # Check a nonzero-radius implicit derivative by two independent scalar bisections.
    from scipy.optimize import brentq
    a,k,w=map(float,z)
    def scalar(a):
        fun=lambda d:d*d-(2*d-3*a)**2-2*.3**2*(1-np.cos(3*k-w*d))
        return brentq(fun,3*a/3,3*a*2/3,xtol=1e-14)
    eps=.00001
    d=ages(L,Jet(z[1]),Jet(z[2]),3,-1,A('.3'))
    assert abs(float(d.g[0])-(scalar(a+eps)-scalar(a-eps))/(2*eps))<1e-9
    assert abs(float(d.v)-scalar(a))<1e-12
    print('Exact straight ages and derivatives, full static balance and independent nonlinear ray passed.')


def solve(row,N,widths):
    ctx.prec=128;r=A(str(row['r']))
    center=np.array([A(str(row[v])) for v in ('a','k','w')],dtype=object)
    scale=np.array([A(str(v)) for v in widths],dtype=object)
    box=[v+error(s) for v,s in zip(center,scale)]
    val,mid=field(center,r,N)
    inv=np.vectorize(A,otypes=[object])(np.linalg.inv(mid.astype(float)))
    _,jac=field(box,r,N)
    tail=remote(box[0],box[2],r,N)
    J=np.eye(3,dtype=int)-inv@jac
    image=np.abs(inv@val)+np.abs(inv)@tail+np.abs(J)@scale
    assert all(v<s for v,s in zip(image,scale)),([str(v) for v in image],[str(v) for v in scale])
    return dict(radius=str(r),sources=N,center=list(map(float,center)),half_width=list(map(float,scale)),
                image_upper=[math.nextafter(float(v.upper()),math.inf) for v in image],far_residual_upper=[math.nextafter(float(t.upper()),math.inf) for t in tail])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--source',type=Path)
    p.add_argument('--radius',type=float,default=.3);p.add_argument('--terms',type=int,default=512)
    p.add_argument('--out',type=Path);p.add_argument('--widths',type=float,nargs=3,default=[.00015,.0001,.00005]);args=p.parse_args()
    if args.controls:controls()
    else:
        rows=json.loads(args.source.read_text());row=next(v for v in rows if v['n']==4096 and v['r']==args.radius)
        out=solve(row,args.terms,args.widths);args.out.write_text(json.dumps(out,indent=2)+'\n');print(out)
