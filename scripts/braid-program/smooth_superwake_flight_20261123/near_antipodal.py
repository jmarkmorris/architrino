"""Check geometric exclusion constants for two free members on a fixed ellipsoid."""
import argparse
import json
from flint import arb as R,ctx

ctx.prec=144


def bounds(k,eps,amin,amax):
    # All axes of the physical ellipsoid lie between a/k and a.
    g=((4*(1+k*k)-k*k*eps*eps).sqrt()-eps)/(1+k*k)
    d0=amin*g/k;d1=2*amax
    def P(r):
        return r*r/((1+r*r)*(1+r*r).sqrt())
    slow=(min(P(d0),P(d1))/4).sqrt()
    lo=2*slow/k;hi=4*k/g
    if not (lo>0 and hi<R.pi()):
        raise ValueError('endpoint tangent can turn too far for this comparison')
    proj=g*min(lo.sin(),hi.sin())/2
    wake_time=2*(1/slow-1/k)/(proj-eps)
    if not proj>eps:
        raise ValueError('antipodal error exceeds the positive chord projection')
    return g,slow,proj,wake_time


def controls():
    # A unit circle traversed at unit speed has endpoint tangent projection
    # sin(L) on the chord of arclength L. It attains the curvature-only bound.
    t=R.pi()/3
    tangent=(-t.sin(),t.cos());chord=(t.cos()-1,t.sin())
    assert (sum(a*b for a,b in zip(tangent,chord))-t.sin()).contains(0)
    g,*_=bounds(R(1),R(0),R(1),R(1))
    assert g.overlaps(R(2).sqrt())
    print('Exact constant-curvature chord and antipodal distance bound passed')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    a=p.parse_args()
    if a.controls:
        controls()
    else:
        for k,eps in [('1','.1'),('1.025','.05')]:
            result=bounds(R(k),R(eps),R('.5'),R(2))
            print(json.dumps(dict(aspect=k,defect=eps,values=[str(y) for y in result])))
