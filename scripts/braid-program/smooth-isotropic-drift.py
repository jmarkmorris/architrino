"""Sufficient isotropic two-member winding fraction across common launch speeds."""
import argparse
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar


def deepest(speed):
    left = (speed-1)**(2/3)
    right = (speed+1)**(2/3)
    depth = (right-left)/math.sqrt(left*left+left*right+right*right)
    distance = math.sqrt(left*right*(left+right))
    return depth, distance


def density(k, distance, speed):
    """Potential depth at discriminant coordinate k, rationalized at a double ray."""
    a = (speed-1)*(speed+1)
    b = math.sqrt(a+k*k)
    short = distance/(b+k)
    long = distance*(b+k)/a
    ss, sl = math.hypot(1,short), math.hypot(1,long)
    return (4*(distance/a)**2*b*k)/(ss*sl*(ss+sl))


def fraction(distance, speed):
    a = (speed-1)*(speed+1)
    depth, _ = deepest(speed)
    threshold = max(0.,depth-(speed-1)**2/2)
    maximum = density(1,distance,speed)
    if maximum <= threshold:
        return 0.
    k0 = brentq(lambda k: density(k,distance,speed)-threshold,0,1) if threshold else 0.
    def integrand(k):
        return (density(k,distance,speed)-threshold)*k/(2*speed**3*math.sqrt(a+k*k))
    return quad(integrand,k0,1,epsabs=0,epsrel=5e-10)[0]


def optimum(speed):
    _, center = deepest(speed)
    # The clipped band can be narrow. The axial optimum is certainly inside
    # it; bracket the numerical maximum by halving strides about that point.
    def loss(logratio):
        return -fraction(center*math.exp(logratio),speed)
    step=.1
    while not (loss(-step)>loss(0) and loss(step)>loss(0)):
        step*=1.5
        if step>8:
            raise ArithmeticError('Could not bracket optimum')
    ans=minimize_scalar(loss,bracket=(-step,0,step),method='brent',options={'xtol':1e-10})
    return center*math.exp(ans.x),-ans.fun


def classify(mu, angle_cosine, speed, distance):
    depth, _ = deepest(speed)
    ceiling = min(0., (speed-1)**2/2-depth)
    a = speed**2-1
    active = (mu>0) & (speed*speed*mu*mu>a)
    projection = speed*mu[active]
    h = np.sqrt(projection*projection-a)
    long = distance*(projection+h)/a
    short = distance/(projection+h)
    energy = speed**2*(1-angle_cosine[active])+1/np.hypot(1,long)-1/np.hypot(1,short)
    result = np.zeros(len(mu),dtype=bool)
    result[active] = energy<ceiling
    return result


def sample(count, seed):
    speeds=[1.5,1.8,brentq(lambda u: deepest(u)[0]-(u-1)**2/2,1.1,2.5),2.,3.]
    peaks=[optimum(speed) for speed in speeds]
    rng=np.random.default_rng(seed)
    totals=np.zeros(len(speeds),dtype=int)
    examples={}
    for i in range(0,count,131072):
        n=min(131072,count-i)
        axes=rng.normal(size=(2,n,3))
        axes/=np.linalg.norm(axes,axis=2,keepdims=True)
        cosine=np.einsum('ij,ij->i',axes[0],axes[1])
        for j,(speed,(r,_)) in enumerate(zip(speeds,peaks)):
            first=classify(axes[0,:,0],cosine,speed,r)
            second=classify(-axes[1,:,0],cosine,speed,r)
            assert not np.any(first & second)
            totals[j]+=np.count_nonzero(first|second)
            if j==2 and not examples:
                wide=np.flatnonzero((first|second) & (cosine<math.cos(math.radians(26.5))))
                if len(wide):
                    k=int(wide[0])
                    leader=0 if first[k] else 1
                    q=[-r if first[k] else r,0,0]
                    examples['wide']=dict(index=i+k,q=q,leader=(speed*axes[leader,k]).tolist(),
                        trailer=(speed*axes[1-leader,k]).tolist(),angle=math.degrees(math.acos(cosine[k])))
    return dict(seed=seed,count=count,examples=examples,rows=[
        dict(speed=u,gap=r,analytic_probability=p,measured_count=int(n))
        for u,(r,p),n in zip(speeds,peaks,totals)])


def controls():
    assert abs(density(1,4,3)-(1/math.sqrt(2)-1/math.sqrt(5)))<2e-15
    # At three the speed guard is automatic. This is the independently integrated
    # closed form of the unclipped solid angle, not the present quadrature.
    for r in (.0625,1.,4.,32.):
        def primitive(d):
            return -r*r*math.hypot(1,d)/d-8*math.asinh(d)
        reference=(primitive(r/2)-primitive(r/4))/(108*r)
        assert abs(fraction(r,3)-reference)<1.4e-14
    gap,p=optimum(3)
    assert abs(gap-4.03163000722)<5e-7 and abs(p-.00055737856004943)<5e-16
    assert classify(np.array([1.,1.,-1.]),np.array([1.,0.,1.]),3.,4.).tolist()==[True,False,False]
    print('Analytic axial depth, four closed-form solid angles and independent speed-three optimum passed.')


def survey():
    threshold=brentq(lambda u: deepest(u)[0]-(u-1)**2/2,1.1,2.5)
    speeds=[1.005,1.01,1.02,1.05,1.1,1.25,1.5,1.65,1.75,1.8,threshold,2,2.5,3,4,8,16,32]
    opt=minimize_scalar(lambda u:-optimum(u)[1],bounds=(1.25,threshold),method='bounded',
                        options={'xatol':1e-9})
    speeds=sorted(set([*speeds,opt.x]))
    rows=[]
    for u in speeds:
        r,p=optimum(u)
        rows.append(dict(speed=u,peak_gap=r,peak_fraction=p,inverse=1/p))
    return dict(automatic_speed=threshold,estimated_best_clipped_speed=opt.x,rows=rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--out',type=Path)
    parser.add_argument('--sample',type=int)
    parser.add_argument('--seed',type=int,default=1927561)
    parser.add_argument('--trace',type=Path)
    parser.add_argument('--end',type=float,default=4096)
    parser.add_argument('--samples',type=Path)
    args=parser.parse_args()
    if args.controls:
        controls()
    else:
        if args.trace:
            example=json.loads(args.trace.read_text())['examples']['wide']
            reader=runpy.run_path(str(Path(__file__).with_name('smooth-isotropic-fast-pair.py')))
            data=reader['path'](example,args.end,measure_extrema=True,samples=args.samples)
        else:
            data=sample(args.sample,args.seed) if args.sample else survey()
        args.out.write_text(json.dumps(data,indent=2)+'\n')
        print(json.dumps(data))
