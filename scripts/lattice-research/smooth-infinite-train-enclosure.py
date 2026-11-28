"""Validated infinite equilibrium sum and longitudinal/transverse characteristic roots."""
import argparse
import json
import math
from pathlib import Path
from flint import arb as A, acb as C, ctx

N=32
J=8
M=640
def bounds(x):return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def error(x):return (-x).union(x)

def tail(p):
    # N is even. Separate odd and even n after N.
    return (A(p).zeta(A(N+2)/2)-A(p).zeta(A(N+1)/2))*2**(-p)

def local(kind,d):
    v=1+d*d
    w=1/(v*v.sqrt())
    if kind=='f':return d*w
    if kind=='df':return (1-2*d*d)*w/v
    return w

def alt(kind,a,b,derivative=False):
    # Each row is a timescale power series in x^{-2} beyond n=N.
    exponent={'f':2,'df':3,'w':3}[kind]
    c=A(1);S=A(0)
    for n in range(1,N+1):
        d=a*n/b
        if derivative: S+=(-1)**n*(n/b)*local('df',d)
        else:S+=(-1)**n*local(kind,d)
    for j in range(J+1):
        m=exponent+2*j
        k=c*(-(2+2*j) if kind=='df' else 1)
        if derivative:k*=-m/a
        S+=k*(b/a)**m*tail(m)
        c*=-A(3+2*j)/(2+2*j)
    m=exponent+2*(J+1)
    k=abs(c)*(2+2*(J+1) if kind=='df' else 1)
    if derivative:k*=m/a
    # Bound the absolute remainder before the alternating summation over sites.
    # The omitted term bounds the converging alternating binomial tail at every n.
    R=k*(b/a)**m*A(N)**(1-m)/(m-1)
    return S+error(R)


def balance(a,derivative=False):
    return alt('f',a,1,derivative)-alt('f',a,3,derivative)/3


def field(s,a,phase,axis,degree):
    # The source-independent part is enclosed over the entire infinite train.
    H=s*s if degree==0 else 2*s
    sigma_min=s.real.lower()
    assert sigma_min>0 and abs(s)<1 and a>2.9 and a<3
    for sign in (-1,1):
        b=2-sign
        exponent=-a*s/b+C(0,phase+A.pi())
        if degree==0:
            H+=sign*alt('df',a,b)/b**2 if axis=='x' else -alt('w',a,b)/b
        for n in range(1,M+1):
            d=a*n/b
            power=(n*exponent).exp()
            if axis=='x':
                f,df=local('f',d),local('df',d)
                T=(df-s*f) if degree==0 else -f-d*(df-s*f)
                H-=sign*power*T/b**2
            else:
                T=local('w',d)/b
                H+=power*T*(1 if degree==0 else -d)
        # |f|<1, |f'|<2, d<3n, b>=1; uncomputed exponentially delayed rows.
        r=(-sigma_min*a.lower()/b).exp()
        mass=r**(M+1)/(1-r)
        radius=3*mass if degree==0 else mass*(1+9*(M+1+r/(1-r)))
        H+=C(error(radius),error(radius))
    return H


def certify(a,k,axis,guess):
    center=C(A(str(guess[0])),A(str(guess[1])))
    radius=A('0.00002')
    box=center+C(error(radius),error(radius))
    H=field(center,a,k,axis,0)
    inv=1/field(center,a,k,axis,1).mid()
    quotient=abs(1-inv*field(box,a,k,axis,1))
    image=abs(inv*H)+quotient*radius
    assert image<radius and quotient<1,(axis,k,image,quotient)
    return dict(axis=axis,phase_over_pi=float(k/A.pi()),real=bounds(center.real+error(radius)),
                imag=bounds(center.imag+error(radius)),derivative_norm=bounds(quotient),image_radius=bounds(image))


def controls():
    assert tail(2).overlaps(-A.pi()**2/12-sum(A((-1)**j)/j**2 for j in range(1,N+1)))
    # Explicit nonalternating omitted tails are small on these regular charts.
    a=A('2.95')
    for kind in ('df','w','f'):
        total=sum((-1)**j*local(kind,a*j/3) for j in range(1,8193))
        assert abs(alt(kind,a,3)-total)<abs(local(kind,a*8193/3))
    def known(z):return z*z+1
    center=C(A('.000001'),A(1));radius=A('.00001')
    box=center+C(error(radius),error(radius));inv=1/(2*center)
    assert abs(inv*known(center))+abs(1-2*inv*box)*radius<radius
    print('Exact alternating zeta tail, bounded alternating controls, and isolated analytic complex root passed.')


def solve():
    base=A('2.94627148')
    h=A('.0001');lo,hi=base-h,base+h
    assert balance(lo)<0<balance(hi) and balance(lo.union(hi),True)>0
    for _ in range(90):
        m=(lo+hi)/2;v=balance(m)
        if v<0:lo=m
        elif v>0:hi=m
        else:break
    a=lo.union(hi)
    items=[('x',A.pi(),(.05019,.23354)),('y',A.pi(),(.10818,.49648)),
           ('x',A.pi()/2,(.07898,.18880)),('y',A.pi()/2,(.157454,.303823))]
    return dict(spacing=bounds(a),spacing_interval=a.str(45),roots=[certify(a,k,axis,z) for axis,k,z in items])

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--controls',action='store_true');parser.add_argument('--out',type=Path)
    args=parser.parse_args();ctx.prec=160
    if args.controls:controls()
    else:
        out=solve();args.out.write_text(json.dumps(out,indent=2)+'\n');print(out)
