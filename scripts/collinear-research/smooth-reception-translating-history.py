"""Complete cubic-source root census and finite-history tests of translating pairs.

The target uses arbitrary prescribed histories for t<=0, with a smooth, bounded
perturbation of an affine superwake leader. All subsequent motion is free. Source
segments are solved as degree-six polynomial intersections with the arrival cone.
"""
from __future__ import annotations
from argparse import ArgumentParser
import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial import polynomial as poly


class Segment:
    """Polynomial r(s0+h*z) with z in [0,1]."""
    def __init__(self,t0,t1,x0,v0,x1,v1):
        self.t0,self.t1=t0,t1
        self.h=t1-t0
        d=x1-x0; m0=self.h*v0; m1=self.h*v1
        self.c=np.array([x0,m0,3*d-2*m0-m1,m0+m1-2*d])
        # Exact normalized-polynomial reduction of tiny numerical cubic tails.
        self.c[2:][abs(self.c[2:])<2e-14*max(1.,np.max(abs(self.c)))]=0
    def position(self,q):
        return poly.polyval(q,self.c)
    def velocity(self,q):
        return poly.polyval(q,poly.polyder(self.c))/self.h
    def min_axial_speed(self):
        w=poly.polyder(self.c[:,0])/self.h
        probes=[0.,1.]
        if len(w)>2 and w[2]!=0:
            crit=-w[1]/(2*w[2])
            if 0<crit<1: probes.append(crit)
        return min(float(poly.polyval(q,w)) for q in probes)
    def intersections(self,t,x,same=False):
        high=min(1.,(t-self.t0)/self.h)
        if high<0: return []
        # Projection exclusion uses monotonic x over the entire source segment.
        # Its coarse endpoint interval is enlarged using the largest possible age.
        old=t-self.t0; lower=self.c[0,0]-old; upper=self.position(high)[0]+old
        if x[0]<lower-1e-12 or x[0]>upper+1e-12: return []
        delta=-self.c.copy();delta[0]+=x
        age=np.array([t-self.t0,-self.h])
        if same and self.t0<=t<=self.t1:
            # Divide the exact common endpoint out algebraically. It has at least
            # multiplicity two in the squared cone residual.
            at=(t-self.t0)/self.h
            sec=[poly.polydiv(delta[:,j],[-at,1.])[0] for j in range(3)]
            eq=np.array([self.h*self.h])
            for component in sec: eq=poly.polysub(eq,poly.polymul(component,component))
        else:
            eq=poly.polymul(age,age)
            for component in delta.T: eq=poly.polysub(eq,poly.polymul(component,component))
        eq=poly.polytrim(eq,tol=1e-15*max(1,np.max(np.abs(eq))))
        roots=[]
        for z in poly.polyroots(eq):
            if abs(z.imag)>1e-7 or z.real < -2e-10 or z.real>high+2e-10: continue
            q=float(np.clip(z.real,0.,high)); s=self.t0+self.h*q
            if t-s<=0 or (same and abs(s-t)<1e-9): continue
            if abs(t-s-np.linalg.norm(x-self.position(q)))>1e-8*(1+t-s): continue
            roots.append((s,self.position(q),self.velocity(q)))
        return roots


def affine(t,x,s0,x0,v,lo,hi,same=False):
    # Solve in age, which suppresses late-time cancellation and gives the
    # excluded endpoint exactly at zero for an affine self trajectory.
    r=x-(x0+(t-s0)*v)
    coeff=[np.dot(v,v)-1,2*np.dot(r,v),np.dot(r,r)]
    if same and np.linalg.norm(r)<1e-12: return []
    roots=[]
    for age in np.roots(np.trim_zeros(coeff,"f")):
        if abs(age.imag)>1e-8 or age.real<=0: continue
        s=t-float(age.real)
        if lo-1e-10<=s<=min(t,hi)+1e-10: roots.append((s,x0+(s-s0)*v,v))
    return roots


class History:
    def __init__(self,t,x,v,future=False):
        self.t=np.asarray(t);self.x=np.asarray(x);self.v=np.asarray(v)
        self.segments=[Segment(self.t[i],self.t[i+1],self.x[i],self.v[i],self.x[i+1],self.v[i+1])
                       for i in range(len(self.t)-1)]
        self.future=future
        self.minimum=min(min(s.min_axial_speed() for s in self.segments),self.v[0,0],self.v[-1,0])
        if self.minimum<=1: raise ValueError("history is not everywhere longitudinally superwake")
    def roots(self,t,x,same=False):
        roots=affine(t,x,self.t[0],self.x[0],self.v[0],-np.inf,self.t[0],same)
        for seg in self.segments:
            if seg.t0>t: break
            roots+=seg.intersections(t,x,same)
        if self.future and t>=self.t[-1]:
            roots+=affine(t,x,self.t[-1],self.x[-1],self.v[-1],self.t[-1],t,same)
        ordered=[]
        for hit in sorted(roots,key=lambda h:h[0]):
            if not ordered or abs(hit[0]-ordered[-1][0])>2e-9: ordered.append(hit)
        return ordered

def acceleration(t,x,hits,sign):
    a=np.zeros(3);m=math.inf
    for s,xs,v in hits:
        sep=x-xs; radius=np.linalg.norm(sep)
        if not radius>0 or not t-s>0: raise ValueError("nonpositive wake age")
        j=abs(1-np.dot(sep,v)/radius)
        if j<=1e-9: raise ValueError("source has non-simple wake")
        a+=sign*sep/((1+radius**2)**1.5*j);m=min(m,j)
    return a,m


def past(U,d,eps,trailer=False):
    # Matched finite-duration polynomials with independent endpoint velocities.
    # The entire t<-4 tail is affine. Both members match the same uniform axial
    # velocity at release. Axis ordering is checked on every cubic segment below.
    t=np.array([-4.,-3.,-2.,-1.,0.])
    e=np.array([U,0,0])
    offsets=np.array([[0,0,0],[.3,.5,-.2],[-.6,.2,.4],[.2,-.8,.25],[0,0,0]])
    slopes=np.array([[0,0,0],[.4,.1,.1],[-.2,-.3,.2],[.35,-.15,-.2],[0,0,0]])
    if trailer: offsets=offsets[:,[1,2,0]]*.7;slopes=slopes[:,[1,2,0]]*.7
    x=t[:,None]*e + eps*offsets - np.array([d if trailer else 0,0,0])
    v=np.broadcast_to(e,x.shape)+eps*slopes
    return History(t,x,v,future=not trailer)


def controls():
    t=np.array([-3.,-2.,-1.,0.]); v=np.tile([2.,0,0],(4,1));x=t[:,None]*v
    history=History(t,x,v,True)
    rr=np.array([-2.,1,0]); hits=history.roots(0,rr)
    expected=[-5./3,-1]
    if len(hits)!=2: raise AssertionError(hits)
    age_error=max(abs(h[0]-e) for h,e in zip(hits,expected))
    a,minimum=acceleration(0,rr,hits,-1)
    w=1/(.6*(1+25./9)**1.5)
    reference=np.array([-4*w/3,-1/2**1.5-w,0.])
    force_error=np.max(abs(a-reference))
    if age_error>3e-13 or force_error>5e-13: raise AssertionError((hits,a))
    if history.roots(0,np.zeros(3),True) or history.roots(0,np.array([1,0,0])): raise AssertionError("false self/forward hit")
    # Quadratic curved emitter with a known reception at s=-.5. The observer
    # event is constructed one wake radius forward on the y axis.
    tc=np.array([-1.,0.]); pos=np.array([[-2.,.2,0],[0.,0,0]])
    vel=np.array([[2.,-.4,0],[2.,0,0]])
    curved=History(tc,pos,vel,True)
    recv=np.array([-1.,.55,0.]); hits=curved.roots(0.,recv)
    err=min(abs(h[0]+.5) for h in hits)
    if err>3e-13: raise AssertionError(hits)
    if curved.roots(-.5,np.array([-1.,.05,0.]),True):
        raise AssertionError("spurious self hit on a strictly forward curved path")
    print(json.dumps(dict(affine_age_error=age_error,affine_vector_error=force_error,
                          known_curved_root_error=err,self_and_forward_count=0)))


def run(U,d,eps,end,out):
    lead=past(U,d,eps);trail=past(U,d,eps,True)
    # Positive gap for all prescribed times follows from monotone projection and
    # a gap polynomial minimum on each common segment, plus the affine tail.
    gaps=[]
    for a,b in zip(lead.segments,trail.segments):
        gap=a.c[:,0]-b.c[:,0]
        points=[0.,1.]+[r.real for r in poly.polyroots(poly.polyder(gap)) if abs(r.imag)<1e-10 and 0<r.real<1]
        gaps.extend(poly.polyval(points,gap))
    if min(gaps)<=0: raise ValueError("prescribed histories lose ordering")
    leader_v=np.array([U,0.,0.]);min_j=math.inf;counts=set()
    def rhs(t,y):
        nonlocal min_j
        receiver=y[:3]+t*leader_v
        hit=lead.roots(t,receiver)
        counts.add(len(hit))
        a,j=acceleration(t,receiver,hit,-1);min_j=min(min_j,j)
        if len(hit)!=2: raise ValueError(f"non-two-root trajectory at {t}: {hit}")
        return np.r_[y[3:],a]
    sol=solve_ivp(rhs,(0,end),[-d,0,0,0,0,0],method="DOP853",
                  rtol=5e-10,atol=5e-12,dense_output=True,max_step=.14)
    if not sol.success: raise RuntimeError(sol.message)
    knots=np.linspace(0,end,math.ceil(end/.06)+1)
    y=sol.sol(knots).T
    trail_complete=History(np.r_[trail.t,knots[1:]],np.vstack((trail.x,y[1:,:3]+knots[1:,None]*leader_v)),
                           np.vstack((trail.v,y[1:,3:]+leader_v)))
    min_gap=-np.max(y[:,0]);min_speed=trail_complete.minimum
    census=set()
    for k in np.linspace(0,len(knots)-1,19).round().astype(int):
        t=knots[k];xt=y[k,:3]+t*leader_v;xl=t*leader_v
        counts=(len(lead.roots(t,xl,True)),len(trail_complete.roots(t,xl)),
                len(lead.roots(t,xt)),len(trail_complete.roots(t,xt,True)))
        census.add(counts)
    if census!={(0,0,2,0)}: raise ValueError(f"root census {census}")
    final=y[-1];xf=final[:3]+end*leader_v
    hits=lead.roots(end,xf);ages=sorted(end-z[0] for z in hits)
    if min(z[0] for z in hits)<=0: raise ValueError("past pulse has not left")
    E=np.dot(final[3:],final[3:])/2+1/math.hypot(1,ages[-1])-1/math.hypot(1,ages[0])
    w,z=U-1,U+1; a=w**(2/3);b=z**(2/3);ds=math.sqrt(a*b*(a+b))
    V=lambda dd:w/math.hypot(w,dd)-z/math.hypot(z,dd)
    far=2*ds
    while V(far)<E: far*=2
    dmax=brentq(lambda q:V(q)-E,ds,far)
    margin=(U-1)*end-dmax
    speedbound=U-math.sqrt(2*(E-V(ds)))
    result=dict(U=U,initial_gap=d,past_perturbation=eps,free_time=end,relative_state=final.tolist(),
                E=float(E),minimum_E=V(ds),gap_bound=dmax,flush_margin=margin,
                permanent_lower_projected_speed=speedbound,minimum_cubic_projected_speed=min_speed,
                minimum_grid_gap=min_gap,minimum_past_gap=float(min(gaps)),min_jacobian=min_j,
                complete_census=sorted(census),permanent_capture=(E<0 and margin>0 and speedbound>1),
                ode_evaluations=sol.nfev)
    out.write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result),flush=True)

if __name__=="__main__":
    ap=ArgumentParser();ap.add_argument("--controls",action="store_true")
    ap.add_argument("--U",type=float,default=2);ap.add_argument("--gap",type=float,default=1.64311576215305)
    ap.add_argument("--eps",type=float,default=.01);ap.add_argument("--end",type=float,default=8)
    ap.add_argument("--out",type=Path)
    args=ap.parse_args()
    if args.controls: controls()
    else: run(args.U,args.gap,args.eps,args.end,args.out)
