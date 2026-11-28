"""Interval certificates for axial translating chains and a transverse wave in the infinite chain.

For every affine source ahead the two ranges are d/(u-1) and d/(u+1).
The certificate proves existence on selected finite branches and in the infinite sum.
"""
import argparse
import json
from pathlib import Path
import runpy
import mpmath as mp
from flint import acb, arb, ctx

ctx.prec=600
mp.mp.dps=170
family=runpy.run_path(str(Path(__file__).with_name('smooth-train-flight.py')))
one=arb(1)


def h(d,u):
    p,m=u+1,u-1
    return d*(m/(d*d+m*m)**1.5-p/(d*d+p*p)**1.5)


def slope(d,u):
    def term(b):return b*(b*b-2*d*d)/(d*d+b*b)**2.5
    return term(u-1)-term(u+1)


def kt(d,u):
    return sum(b*b/(d*d+b*b)**1.5 for b in [u-1,u+1])


def cert_chain(u,n):
    Z=[arb(0)];nom=[mp.mpf(0)];rows=[]
    numeric,_=family['aligned'](u,n)
    U=mp.mpf(str(u))
    for i in range(1,n):
        def acceleration(z):
            return sum((-1)**(i+j)*h(z-x,U) for j,x in enumerate(nom))
        mid=mp.findroot(acceleration,(numeric[i]-.0001,numeric[i]+.0001))
        rad=arb('1e-140')*32**i
        center=arb(mp.nstr(mid,165));z=center+arb(0,rad)
        def signed_total(position,fun):
            return sum((-1)**(i+j)*fun(position-x,arb(str(u))) for j,x in enumerate(Z))
        left,right=signed_total(center-rad,h),signed_total(center+rad,h)
        assert left<0 and right>0,(i,left,right,rad)
        kx=signed_total(z,slope);ky=-signed_total(z,kt)
        assert kx>0 and ky>0 and z>Z[-1]
        rows.append(dict(member=i,lag=str(z),gap=str(z-Z[-1]),axial_stiffness=str(kx),
                         transverse_stiffness=str(ky),omega_x=str(kx.sqrt()),omega_y=str(ky.sqrt())))
        Z.append(z);nom.append(mid)
    # Each spatial direction is an independent lower-triangular delayed system.
    # Distinct frequencies within each polarization exclude cascaded linear resonance.
    base=arb(rows[0]['omega_x'])
    for i,r in enumerate(rows):
        for k in (['omega_x','omega_y'] if i else ['omega_y']):
            ratio=2*arb(r[k])/base
            assert not ratio.contains_integer()
        for s in rows[:i]:
            for k in ['omega_x','omega_y']:
                assert not arb(r[k]).overlaps(arb(s[k]))
    return rows


def eta(s):
    return (1-one/2**(s-1))*arb(s).zeta()

def transverse_transmission(rows):
    """Response at the second member's natural frequency, including both clocks."""
    z=[arb(0)]+[arb(r['lag']) for r in rows]
    omega=arb(rows[0]['omega_y']);amplitudes=[acb(0),acb(1)]
    for i in range(2,len(z)):
        incoming=acb(0)
        for j in range(1,i):
            d=z[i]-z[j]
            for b in [1,3]:
                wave=acb(0,-omega*d/b).exp()
                incoming-=(-1)**(i+j)*b*b*wave*amplitudes[j]/(d*d+b*b)**1.5
        difference=arb(rows[i-1]['transverse_stiffness'])-omega*omega
        assert not difference.contains(0)
        amplitudes.append(incoming/difference)
    return [str(abs(v)) for v in amplitudes]


def alternating_power_sum(a,b,p,mmax=80):
    """Sum (-1)^k [ (ka)^2+b^2 ]^-3/2 times (ka)^p, k>=1, p=0 or 1.

    k=1 exact. k>=2 uses binomial expansion with ratio b²/(2a)²<1.
    Tail bound for the absolute sum uses the integral test on k^(-s).
    """
    c=one; z=(b/a)**2
    S=-a**p/(a*a+b*b)**1.5
    for m in range(mmax):
        s=3-p+2*m
        S+=c*z**m*(1-eta(s))/a**(3-p)
        c*=-(arb(m)+arb('1.5'))/(m+1)
    s=3-p+2*mmax
    assert abs(z)/4*(mmax+1.5)/(mmax+1)<1
    # Each individual k has a decreasing alternating binomial tail.
    bound=abs(c)*z**mmax/a**(3-p)*(one/2**s)*(1+arb(2)/(s-1))
    return S+arb(0,bound)


def bulk_force(a):
    return alternating_power_sum(a,1,1)-3*alternating_power_sum(a,3,1)


def bulk():
    a,b=arb('2.94'),arb('2.95')
    assert bulk_force(a)<0 and bulk_force(b)>0
    for _ in range(128):
        middle=(a+b)/2;f=bulk_force(middle)
        if f<0:a=middle
        elif f>0:b=middle
        else:break
    box=a.union(b)
    assert box.rad()<arb('1e-30')
    return box


def wave(box,theta,z,r=arb('1e-6'),terms=1000):
    # theta=pi/2 or pi. Compute F and derivative at an interior point.
    # Rouché vs F'(z)(lambda-z) certifies a simple zero in the disc.
    phases=[1,-1j,-1,1j] if theta=='pi/2' else [1,-1]
    diag=alternating_power_sum(box,1,0)+9*alternating_power_sum(box,3,0)
    f=z*z-diag;df=2*z;M=arb(2);rho=z.real-r
    for k in range(1,terms+1):
        d=k*box
        for b in [1,3]:
            tau=d/b;w=b*b/(d*d+b*b)**1.5
            term=(-1)**k*acb(phases[k%len(phases)])*w*(-z*tau).exp()
            f+=term;df-=tau*term
            M+=w*tau*tau*(-rho*tau).exp()
    ratio=(-rho*box/3).exp()
    def tail(order):
        return 10*box**(order-3)*ratio**(terms+1)/((1-ratio)*(terms+1)**(3-order))
    M+=tail(2)
    lhs=(abs(df)-tail(1))*r
    rhs=abs(f)+tail(0)+M*r*r/2
    assert lhs>rhs and rho>0
    return dict(wave_number=theta,center=str(z),radius=str(r),rouche_lower=str(lhs),remainder_upper=str(rhs),
                tail_value_bound=str(tail(0)),growth_lower=str(rho))


def controls():
    # Both source phases are minus one when omega=pi and separation is 3.
    # The prescribed downstream diagonal has detuning 2.
    synthetic=[dict(lag='1',omega_y=str(arb.pi())),
               dict(lag='4',transverse_stiffness=str(arb.pi()**2+2))]
    gain=arb(transverse_transmission(synthetic)[-1])
    assert gain.overlaps((1/(10*arb(10).sqrt())+9/(18*arb(18).sqrt()))/2)
    two=cert_chain(2,2)
    expected=(arb(3)**(arb(2)/3)*(1+arb(3)**(arb(2)/3))).sqrt()
    assert arb(two[0]['lag']).overlaps(expected)
    assert eta(2).overlaps(arb.pi()**2/12)
    for p in (0,1):
        # b=0 is an exact Dirichlet eta function at s=3-p.
        value=alternating_power_sum(arb(3),0,p)
        assert value.overlaps(-eta(3-p)/3**(3-p))
    print('Two-member radical, delayed pi-phase transmission and eta-series controls passed.',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    args=p.parse_args()
    if args.controls:controls()
    else:
        rows=cert_chain(2,48);a=bulk()
        waves=[wave(a,'pi/2',acb('.15745356','-.30382289')),wave(a,'pi',acb('.10817707','.49647992'))]
        gains=transverse_transmission(rows)
        assert arb(gains[-1])>arb('1.12e16')
        args.out.write_text(json.dumps(dict(chain=rows,bulk_spacing=str(a),waves=waves,transverse_gain=gains),indent=2)+'\n')
        print('Verified',len(rows)+1,'members, bulk spacing',a,'and two growing waves.',flush=True)
