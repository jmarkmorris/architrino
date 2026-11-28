"""Exact Euclidean gap and polar-angle envelopes in the free two-arrival potential."""
import argparse
import json
from pathlib import Path
import runpy
from flint import arb as A,ctx

ctx.prec=128
common=runpy.run_path(str(Path(__file__).resolve().parents[2]/'reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-spatial-tail-enclosure.py'))
potential=common['potential']; bounds=common['bounds']


def axial(r,u):
    a,b=u-1,u+1
    return a/(a*a+r*r).sqrt()-b/(b*b+r*r).sqrt()


def minimum(u):
    a,b=(u-1)**(A(2)/3),(u+1)**(A(2)/3)
    return (a*b*(a+b)).sqrt(),(a-b)/(a*a+a*b+b*b).sqrt()


def envelope(u,m):
    r0,v0=minimum(u)
    if not v0 < -m < 0:raise ValueError('strictly separated energy surface')
    # On the two monotone branches enclosed endpoints remain on opposite sides.
    rs=[]
    for side in [0,1]:
        l,h=(A(0),r0) if side==0 else (r0,2*r0)
        while side and not axial(h,u)>-m:h*=2
        for _ in range(85):
            mid=(l+h)/2;v=axial(mid,u)+m
            if v.contains(0):break
            if (v>0)==(side==0):l=mid
            else:h=mid
        rs.append(l.union(h))
    t=(2+m*m+m*(12-3*m*m).sqrt())/(2*(1-m*m))
    k=t**(A(3)/4)
    cosine=(u*u-1).sqrt()*(k+1/k)/(2*u)
    if not (cosine>0 and cosine<1):raise ValueError('angular extent')
    return rs[0],rs[1],cosine.acos(),(2*(-m-v0)).sqrt()


def known():
    u=A(2);m=3/A(45).sqrt()-1/A(37).sqrt()
    inner,outer,theta,speed=envelope(u,m)
    assert outer.contains(6) and outer.rad()<A('1e-21')
    # Independent oblique example from exact ages 1 and 2. At the extremal
    # scale on that direction the potential reaches its radial minimum.
    t=A(2)**(A(2)/3);s=((t+1)/t**2).sqrt();l=2*s
    d=3*(l+s)/4;r=(3*s*l).sqrt();rho=(r*r-d*d).sqrt()
    v,young,old=potential(u,d,rho*rho)
    assert young.overlaps(s) and old.overlaps(l)
    _,_,angle,_=envelope(u,-v)
    assert angle.overlaps((d/r).acos()) and angle.rad()<A('1e-24')
    print('Exact outer radius six and independent oblique extremal age ratio two passed',flush=True)


def result():
    center,minimum2=minimum(A(2))
    p=(-minimum2/5).sqrt()
    u0,u1=A('1.99'),A('2.01')
    _,lower=minimum(u0)
    emin=(p-A('.02'))**2/2+lower
    emax=None
    # Bound U explicitly. At fixed U,rho the axial potential has one
    # minimum, so only its two D endpoints can maximize the potential.
    rho2=2*A('.1')**2
    for j in range(128):
        u=(u0+(u1-u0)*j/128).union(u0+(u1-u0)*(j+1)/128)
        for d in [center-A('.1'),center+A('.1')]:
            V,_,_=potential(u,d,rho2)
            e=V+(p+A('.02'))**2/2+A('.04')**2
            emax=e.upper() if emax is None else max(emax,e.upper())
    a,b,theta,P=envelope(u0,-emax)
    angular=2*A('.1')*A('.04')
    trial=potential(u0.union(u1),center,A('.20')**2)[0]+angular**2/(2*A('.20')**2)
    if not (emin>trial and u0-P>1):raise ValueError('open constant-gap exclusion')
    exact=envelope(A(2),-minimum2*A('.9'))
    return dict(nominal=dict(gap=bounds(center),section_gap_speed=bounds(p),inner=bounds(exact[0]),outer=bounds(exact[1]),
                             angle_degrees=bounds(exact[2]*180/A.pi())),
                perturbed=dict(energy_lower=bounds(emin),energy_upper=bounds(emax),inner=bounds(a),outer=bounds(b),
                               angle_degrees=bounds(theta*180/A.pi()),relative_speed=bounds(P),
                               circular_exclusion=bounds(emin-trial),angular_bound=bounds(angular)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');a=p.parse_args()
    if a.controls:known()
    else:print(json.dumps(result(),indent=2))
