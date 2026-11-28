"""Free aligned translating collections under sharp smooth short-range reception.

K = c_f = ell = 1. X_i(t) = (Ut - z_i, 0, 0), with z strictly increasing.
Each source ahead has two roots, every other directed row has none.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq


def axial(d, u):
    return d * ((u-1) / ((u-1)**2+d*d)**1.5 - (u+1) / ((u+1)**2+d*d)**1.5)


def axial_slope(d, u):
    def partial(b):
        return b * (b*b-2*d*d)/(b*b+d*d)**2.5
    return partial(u-1) - partial(u+1)


def transverse(d, u):
    def row(b):
        return b*b/(b*b+d*d)**1.5
    return row(u-1) + row(u+1)


def stages(z, q, u):
    for i in range(1,len(q)):
        d = z[i] - z[:i]
        signs = q[i]*q[:i]
        yield dict(i=i, gap=float(d[-1]), lag=float(z[i]),
                   acceleration=float(signs@axial(d,u)),
                   axial_stiffness=float(signs@axial_slope(d,u)),
                   transverse_stiffness=float(-signs@transverse(d,u)))


def last_balance(z, q, d, u):
    return np.dot(q, axial((z[-1]-z)+d, u))


def next_gaps(z, q, u):
    """Sample a wide grid, polish sign-changing branches. This is a search, not root completeness."""
    # Broadcasting over all sample gaps makes repeated prefix scans inexpensive.
    mesh = np.geomspace((u-1)*1e-7, max(u*80,4*z[-1]), 1000)
    values = np.sum(axial((z[-1]-z)[:,None]+mesh[None,:],u)*q[:,None],axis=0)
    brackets = np.flatnonzero(np.signbit(values[:-1]) != np.signbit(values[1:]))
    return [brentq(lambda d:last_balance(z,q,d,u),mesh[k],mesh[k+1],
                   xtol=5e-15,rtol=1e-15) for k in brackets]


def aligned(u=2., size=8):
    z, q = np.array([0.]), np.array([1])
    for i in range(1,size):
        gaps = next_gaps(z,q,u)
        if not gaps:
            break
        z=np.append(z,z[-1]+gaps[-1])
        q=np.append(q,-q[-1])
    return z,q


def controls():
    b=3**(2/3)
    expected=np.sqrt(b*(1+b))
    z,q=aligned(2,2)
    assert abs(z[1]-expected)<1e-13
    state=list(stages(z,q,2))[0]
    assert abs(state['axial_stiffness']**.5-.2585413243)<1e-10
    assert abs(state['transverse_stiffness']**.5-.4454568088)<1e-10
    assert abs(axial_slope(1.2,2)-(axial(1.200001,2)-axial(1.199999,2))/2e-6)<1e-9
    print('Known two-member equilibrium and both independently derived frequencies passed.',flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls', action='store_true')
    p.add_argument('--size',type=int,default=12)
    p.add_argument('--speeds',nargs='+',type=float,default=[1.05,1.2,1.5,2,3,5,10])
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:
        controls()
        return
    results=[]
    for u in a.speeds:
        z,q=aligned(u,a.size)
        results.append(dict(speed=u,lags=z.tolist(),charges=q.tolist(),stages=list(stages(z,q,u))))
        print(u,len(z),z[-1],list(stages(z,q,u))[-1],flush=True)
    if a.out:
        a.out.write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    main()
