"""Outward bounds on the isoenergetic twist of a small free axial breather."""
import argparse
import json
from math import comb

from flint import arb,ctx

ctx.prec=184
ZERO=arb(0)


def add(p,q):
    out=dict(p)
    for k,v in q.items():
        out[k]=out.get(k,ZERO)+v
    return out


def scale(p,factor):
    return {k:v*factor for k,v in p.items()}


def multiply(p,q):
    out={}
    for i,a in p.items():
        for j,b in q.items():
            k=tuple(x+y for x,y in zip(i,j))
            if sum(k)<=4:
                out[k]=out.get(k,ZERO)+a*b
    return out


def power(p,e):
    dim=len(next(iter(p)))
    z=(0,)*dim
    base=p[z]
    if not base>0:
        raise ValueError('real branch needs a positive center')
    remainder={k:v/base for k,v in p.items() if k!=z}
    out={z:base**e}
    term=out
    for n in range(1,5):
        term=scale(multiply(term,remainder),(e+1-n)/n)
        out=add(out,term)
    return out


def potential(u):
    a,b=u-1,u+1
    D=(a*b)**(arb(1)/3)*(a**(arb(2)/3)+b**(arb(2)/3)).sqrt()
    x={(0,0):D,(1,0):arb(1)};one={(0,0):arb(1)}
    A=u*u-1
    h=power(add(multiply(x,x),{(0,2):-A}),arb(1)/2)
    ages=[scale(add(scale(x,u),scale(h,sign)),1/A) for sign in (1,-1)]
    def g(age):
        return power(add(one,multiply(age,age)),-arb(1)/2)
    return D,add(g(ages[0]),scale(g(ages[1]),-1))


def complex_harmonics(p,freq,degree):
    # Coordinates z=(sqrt(w)x+i p/sqrt(w))/sqrt(2), so x=(z+zbar)/sqrt(2w).
    H={}
    for (j,k),v in p.items():
        if j+k!=degree:
            continue
        for n in range(j+1):
            for m in range(k+1):
                ind=(n,j-n,m,k-m)
                # Integer binomial factors are evaluated independently of interval rounding.
                mult=comb(j,n)*comb(k,m)
                H[ind]=v*mult/((2*freq[0]).sqrt()**j*(2*freq[1]).sqrt()**k)
    return H


def normalized(p):
    w=(2*p[2,0]).sqrt();v=(2*p[0,2]).sqrt()
    h3=complex_harmonics(p,(w,v),3);h4=complex_harmonics(p,(w,v),4)
    # W3=i*Wreal, with {H2,W3}=-H3. The -i in the canonical bracket
    # cancels this i, leaving real resonant coefficients throughout.
    wr={k:t/((k[0]-k[1])*w+(k[2]-k[3])*v) for k,t in h3.items()}
    for i,a in h3.items():
        for j,b in wr.items():
            for axis in [0,2]:
                weight=i[axis]*j[axis+1]-i[axis+1]*j[axis]
                if not weight:
                    continue
                k=[x+y for x,y in zip(i,j)]
                k[axis]-=1;k[axis+1]-=1;k=tuple(k)
                if k[0]==k[1] and k[2]==k[3]:
                    h4[k]=h4.get(k,ZERO)+a*b*weight/2
    A=h4.get((2,2,0,0),ZERO);B=h4.get((1,1,1,1),ZERO);C=h4.get((0,0,2,2),ZERO)
    ratio=v/w
    twist=2*(C-B*ratio+A*ratio**2)/w
    return w,v,A,B,C,twist


def controls():
    p={(0,0):arb(4),(1,0):arb(4),(2,0):arb(1),(0,2):arb(1)}
    root=power(p,arb(1)/2)
    assert root[0,0].contains(2) and root[1,0].contains(1)
    assert root[0,2].contains(arb(1)/4) and root[1,2].contains(-arb(1)/8)
    assert root[0,4].contains(-arb(1)/64)
    # Two separated Duffing oscillators, with an additional cubic axial term.
    # The 1D cubic correction -15a²/(4w⁴) follows directly by expanding
    # the action integral, and the mean value of cos^4 is 3/8.
    wx=arb(2);wy=arb(3);a=arb(3)/5;b=arb(4)/7;c=arb(2)/9
    pp={(2,0):wx**2/2,(0,2):wy**2/2,(3,0):a,(4,0):b,(0,4):c}
    w,v,A,B,C,_=normalized(pp)
    assert w.contains(2) and v.contains(3) and B.is_zero()
    assert A.overlaps(3*b/(2*wx**2)-15*a**2/(4*wx**4))
    assert C.overlaps(3*c/(2*wy**2))
    print('Square-root mixed and fourth-order coefficients and the separable cubic/quartic oscillator passed')


def calculate(u):
    D,p=potential(u)
    if not p[1,0].contains(0):
        raise ArithmeticError('axial equilibrium is inconsistent')
    w,v,A,B,C,twist=normalized(p)
    ratio=v/w
    small=min(abs(n*ratio-k).abs_lower() for n in range(1,17) for k in range(31))
    if not small>0 or twist.contains(0):
        raise ArithmeticError('resonance or twist interval unresolved')
    return {k:str(x) for k,x in zip(['U','D','axial_frequency','transverse_frequency','quartic_axial',
            'quartic_mixed','quartic_transverse','rotation_number','fixed_energy_twist','nonresonance_through_16'],
            [u,D,w,v,A,B,C,ratio,twist,small])}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--U',default='2');p.add_argument('--radius',default='0')
    a=p.parse_args()
    if a.controls:
        controls()
    else:
        print(json.dumps(calculate(arb(arb(a.U),arb(a.radius))),indent=2))
