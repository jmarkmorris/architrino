"""Compare the signed shell's direct radial contraction with its Legendre expansion."""
import argparse
import json
from itertools import product

import numpy as np
from scipy.special import eval_legendre

from search import OUT


def contraction(points,signs,radius,degree):
    cos=np.clip(points@points.T,-1.,1.)
    signed=signs[:,None]*signs
    sq=2*radius*radius*(1-cos)
    direct=np.sum(signed*sq/(1+sq)**1.5)/2
    A=np.sqrt(1+4*radius*radius)
    t=(A-1)/(A+1)
    powers=np.array([np.sum(signed*eval_legendre(l,cos)) for l in range(degree+1)])
    l=np.arange(degree+1)
    coeff=.5*(1-t)*t**l*(1-(2*l+1)/A)
    spectral=float(np.sum(coeff*powers))
    return float(direct),spectral,powers


def controls():
    x=np.array([[0.,0.,1.],[0.,0.,-1.]])
    a=.77
    direct,spectral,powers=contraction(x,np.array([1.,-1.]),a,80)
    analytic=-4*a*a/(1+4*a*a)**1.5
    assert abs(direct-analytic)<2e-15 and abs(spectral-analytic)<2e-14
    assert max(abs(powers[::2]))<1e-13 and max(abs(powers[1::2]-4))<1e-13
    print(json.dumps(dict(control='pass',analytic_antipodal_radial_contraction=analytic,
                          spectral_error=abs(spectral-analytic))),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','survey']);args=p.parse_args()
    controls()
    if args.mode=='controls':return
    rng=np.random.default_rng(8519)
    rows=[]
    for kind in ['arbitrary_neutral','alternating_cube','alternating_12gon']:
        for a in [.6,np.sqrt(2),3.0,5.0,7.0]:
            if kind=='arbitrary_neutral':
                x=rng.normal(size=(16,3));x/=np.linalg.norm(x,axis=1)[:,None];q=(-1.)**np.arange(16)
            elif kind=='alternating_cube':
                x=np.array(list(product([-1.,1.],repeat=3)));q=np.prod(x,axis=1);x/=np.sqrt(3.)
            else:
                theta=2*np.pi*np.arange(12)/12
                x=np.column_stack((np.cos(theta),np.sin(theta),np.zeros(12)));q=(-1.)**np.arange(12)
            direct,spectral,power=contraction(x,q,a,330)
            l=int(np.flatnonzero(power>1e-8)[0])
            if a*a<=l*(l+1)+1e-12:assert direct<0
            rows.append(dict(kind=kind,R=a,first_multipole=l,direct=direct,spectral=spectral,error=abs(direct-spectral)))
    (OUT/'shell-multipole-examples.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps(dict(cases=len(rows),maximum_error=max(r['error'] for r in rows))),flush=True)


if __name__=='__main__':main()
