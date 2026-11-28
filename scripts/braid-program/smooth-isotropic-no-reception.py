"""Solid angle for two free affine releases that never receive from one another."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad


def hit_probability(s, speed):
    """s=sin(theta/2) for two distinct equal-speed velocities."""
    sine=1/speed
    cosine=math.sqrt(1-sine*sine)
    if s>=cosine:
        return 1.
    a=math.sqrt(1-s*s)
    extent=math.asin(sine/a)
    def meridian(phi):
        side=a*math.cos(phi)
        k=math.hypot(s,side)
        start=math.atan2(side,s)-math.acos(min(1.,cosine/k))
        return (1+math.cos(start))/2
    return 2/math.pi*quad(meridian,0,extent,epsabs=1e-12)[0]


def silent_fraction(speed):
    limit=math.sqrt(1-1/speed**2)
    return quad(lambda s: 2*s*(1-hit_probability(s,speed)),0,limit,epsabs=3e-12)[0]


def affine_hit(source,direction,q,speed):
    """Independently maximize the Cartesian cone quadratic over its forward half-line."""
    w=speed*(direction-source)
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    k2=1-1/speed**2
    lag=-dot(q,source)
    slope=-dot(w,source)
    coeff=slope*slope-k2*dot(w,w)
    result=coeff>0
    same=dot(w,w)==0
    result[same]=(lag[same]>0)&(lag[same]**2>=k2*dot(q[same],q[same]))
    linear=np.flatnonzero((coeff==0)&~same)
    if len(linear):
        l=lag[linear];v=slope[linear]
        t=np.maximum(0,-l/v)
        x=q[linear]+t[:,None]*w[linear]
        result[linear]=((l+t*v)**2>=k2*dot(x,x))|(l*v-k2*dot(q[linear],w[linear])>0)
    active=np.flatnonzero(coeff<0)
    if len(active):
        w=w[active];d=lag[active];b=slope[active];q=q[active]
        t=np.maximum(0,-d/b)
        vertex=-(d*b-k2*dot(q,w))/coeff[active]
        t=np.maximum(t,vertex)
        x=q+t[:,None]*w
        result[active]=(d+t*b)**2>=k2*dot(x,x)
    return result


def controls():
    # Equal-speed axes whose relative velocity is along z.
    a=math.sqrt(.75)
    first=np.array([[-a,0.,-.5]]*3);second=np.array([[-a,0.,.5]]*3)
    q=np.array([[0.,1.,0.],[a,0,.5],[1.,0.,-5.]])
    found=affine_hit(first,second,q,3)|affine_hit(second,first,-q,3)
    assert found.tolist()==[False,True,True]
    assert np.array_equal(found,affine_hit(first,second,7*q,3)|affine_hit(second,first,-7*q,3))
    common=np.array([[1.,0.,0.]]*2)
    assert affine_hit(common,common,np.array([[-1.,0.,0.],[0.,1.,0.]]),3).tolist()==[True,False]
    # For U=sqrt(2), direct ray geometry in the xy/meridian plane at phi=0
    # gives entrance alpha-beta. Check the general cutoff against that value.
    u=math.sqrt(2);s=.5;sa=math.sqrt(1-s*s)
    entrance=math.atan2(sa,s)-math.acos(math.sqrt(1-1/u**2))
    assert abs(entrance-(math.pi/3-math.pi/4))<1e-14
    assert hit_probability(.9,2)==1
    print('Known absent, present-at-launch and later arrivals, scale invariance and angular threshold passed.')


def run(count,seed):
    speeds=[1.5,1.9125225620027486,2.,3.,4.]
    totals=np.zeros(len(speeds),dtype=int)
    rng=np.random.default_rng(seed)
    for start in range(0,count,131072):
        n=min(131072,count-start)
        v=rng.normal(size=(2,n,3))
        v/=np.linalg.norm(v,axis=2,keepdims=True)
        q=np.zeros((n,3));q[:,0]=1
        for i,u in enumerate(speeds):
            both=affine_hit(v[0],v[1],q,u)|affine_hit(v[1],v[0],-q,u)
            totals[i]+=np.count_nonzero(~both)
    return dict(count=count,seed=seed,rows=[dict(speed=u,probability=silent_fraction(u),silent=int(n))
                                          for u,n in zip(speeds,totals)])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--count',type=int,default=4194304);p.add_argument('--seed',type=int,default=6921341)
    p.add_argument('--out',type=Path);args=p.parse_args()
    if args.controls:controls()
    else:
        result=run(args.count,args.seed);args.out.write_text(json.dumps(result,indent=2)+'\n');print(result)
