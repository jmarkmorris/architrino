"""Independent smooth-branch evolution of the common-subwake-drift formation case.

Opposite polarities, c_f=K=ell=1; label 0 starts on the left. This instrument
uses the measured event ORDER as a hypothesis, then checks source-clock domains
and all retained root signs. It never imports the weak two-path panel solver.
"""
from argparse import ArgumentParser
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq


def g(r):return r/(1+r*r)**1.5
def phi(r):return 1/math.hypot(1,r)
def trace(a):
    if a<=0: raise ValueError("incoming wake acceleration must be positive")
    return brentq(lambda b:b-a-(1+math.sqrt(a/b))/a,a,a+2.01/a,xtol=1e-14)


class Track:
    def __init__(self,x0,v0):
        self.x0=x0;self.v0=v0;self.t=np.array([0.]);self.x=np.array([x0]);self.v=np.array([v0])
    def add(self,t,x,v):
        t=np.asarray(t);x=np.asarray(x);v=np.asarray(v)
        keep=t>self.t[-1]
        self.t=np.r_[self.t,t[keep]]; self.x=np.r_[self.x,x[keep]];self.v=np.r_[self.v,v[keep]]
        if not np.all(np.diff(self.t)>0):raise ValueError("nonmonotone track time")
        self.pos=CubicHermiteSpline(self.t,self.x,self.v);self.vel=self.pos.derivative()
    def at(self,t):
        if t<=0:return self.x0+self.v0*t,self.v0
        if t>self.t[-1]+2e-10:raise ValueError(f"future history access {t} after {self.t[-1]}")
        return float(self.pos(t)),float(self.vel(t))
    def clock(self,t,n):
        x,_=self.at(t);return t-n*x
    def inverse(self,n,level,lo,hi):
        a=self.clock(lo,n)-level;b=self.clock(hi,n)-level
        if abs(a)<3e-14*max(1,abs(level)):return lo
        if abs(b)<3e-14*max(1,abs(level)):return hi
        if a*b>0:raise ValueError(f"root level {level} outside [{lo},{hi}] / ({a},{b})")
        return brentq(lambda s:self.clock(s,n)-level,lo,hi,xtol=2e-14,rtol=1e-15)
    def old_or_increasing(self,n,level,hi):
        if level<=-n*self.x0:return (level+n*self.x0)/(1-n*self.v0)
        return self.inverse(n,level,0.,hi)


class Formation:
    def __init__(self,D,W,rtol,samples):
        self.D,self.W,self.j,self.tol,self.samples=D,W,1-W,rtol,samples
        self.left,self.right=Track(0.,W),Track(D,W);self.records={}
    def ivp(self,f,interval,y0,events=None,step=.12):
        result=solve_ivp(f,interval,y0,method="DOP853",rtol=self.tol,atol=self.tol*1e-3,
                         dense_output=True,events=events,max_step=step)
        if not result.success:raise RuntimeError(result.message)
        return result
    def inject(self,track,sol,start,end):
        ts=np.linspace(start,end,max(12,math.ceil((end-start)*self.samples))+1)
        x,v=sol.sol(ts);track.add(ts,x,v)
    def oldage(self,t,x,offset):
        return (x-self.W*t-offset)/self.j
    def preparatory(self):
        # Before overtaking, the right member receives only an ancient
        # positive-direction partner row from the original left member.
        self.aux=Track(self.D,self.W)
        def front(t,y):
            return [y[1],-g(self.oldage(t,y[0],0))/self.j]
        prospective=self.ivp(front,(0,12),[self.D,self.W],step=.08)
        self.inject(self.aux,prospective,0,12)
        def partner(t,x):
            s=self.aux.old_or_increasing(-1,t+x,12)
            _,v=self.aux.at(s)
            return g(t-s)/(1+v)
        def wake(t,y):return y[1]-1
        wake.direction=1;wake.terminal=True
        left=self.ivp(lambda t,y:[y[1],partner(t,y[0])],(0,3),[0,self.W],events=wake,step=.016)
        if not len(left.t_events[0]):raise ValueError("first positive wake missing")
        tb=left.t_events[0][0];xb=left.y_events[0][0,0]
        self.inject(self.left,left,0,tb)
        self.birth0=tb;self.xb0=xb
        def contact(l,t,x):return self.aux.at(t)[0]-x
        self.tc,self.xc,self.vlc=self.born(self.left,tb,xb,partner,contact,"left_birth")
        self.vrc=self.aux.at(self.tc)[1]
        self.inject(self.right,prospective,0,self.tc)
        if not self.vlc>1>self.vrc or self.xc<=0:raise ValueError("not transverse at first overtaking")
        self.records["contact"]={"t":self.tc,"x":self.xc,"v_left":self.vlc,"v_right":self.vrc}
    def born(self,track,tb,xb,other,stop,label):
        a=other(tb,xb);b=trace(a)
        ht=min(1e-4,.03*tb)
        xm,_=track.at(tb-ht)
        jerk=(a-other(tb-ht,xm))/ht
        pmax=tb-xb;cut=min(8e-5,.002*tb)
        def pre(q):
            if q<cut: return q*q*(a/2-jerk*q/6),q*(a-jerk*q/2)
            x,v=track.at(tb-q);return q+x-xb,1-v
        def rhs(l,y):
            q,z=y
            if l==0:return [math.sqrt(b/a),b]
            gap,j=pre(q);t=tb+l-gap
            if min(q,z,j)<=0:raise ValueError("lost incoming or outgoing wake orientation")
            return [z/(j*(1+z)),(g(l-gap+q)/j+other(t,xb+l))/(1+z)]
        def event(l,y):
            gap,_=pre(y[0]);return stop(l,tb+l-gap,xb+l)
        event.terminal=True;event.direction=-1
        raw=self.ivp(rhs,(0,30),[0.,0.],events=event,step=.025)
        if not len(raw.t_events[0]):raise ValueError(f"{label} next event missing")
        end=raw.t_events[0][0];qend,zend=raw.y_events[0][0]
        ls=np.linspace(0,end,max(80,math.ceil(end*self.samples))+1)
        qs,zs=raw.sol(ls)
        ts=tb+ls-np.array([pre(q)[0] for q in qs])
        track.add(ts,xb+ls,1+zs)
        self.records[label]={"t":tb,"x":xb,"incoming_acceleration":a,"outgoing_acceleration":b,
                             "past_source_jacobian_at_end":pre(qend)[1],"wake_peak":pmax}
        return float(ts[-1]),float(xb+end),float(1+zend)
    def leader_after_overtaking(self,horizon):
        tc,xc=self.tc,self.xc;pc=tc-xc
        # Positive old self is already on affine history. Positive partner from
        # the right member runs backward through its precontact branch to time zero.
        if not -self.D<pc<0: raise ValueError("unexpected old-source ordering at contact")
        def derivative(du,y):
            t,z2=y;p=pc-du;x=t-p
            sp=self.right.old_or_increasing(1,p,tc)
            _,vp=self.right.at(sp);v=1+math.sqrt(z2)
            acc=g(self.oldage(t,x,0))/self.j-g(t-sp)/(1-vp)
            return [1/(v-1),2*acc]
        last=pc+self.D
        sol=self.ivp(derivative,(0,last),[tc,(self.vlc-1)**2],step=last/50)
        ss=np.linspace(0,last,max(200,math.ceil(last*self.samples*5))+1)
        ts,z2=sol.sol(ss);xs=ts-(pc-ss);self.left.add(ts,xs,1+np.sqrt(z2))
        tt,x1,v1=float(ts[-1]),float(xs[-1]),float(1+math.sqrt(z2[-1]))
        def exterior(t,y):
            x,v=y
            return [v,(g(self.oldage(t,x,0))-g(self.oldage(t,x,self.D)))/self.j]
        ext=self.ivp(exterior,(tt,horizon+2),[x1,v1],step=.20)
        self.inject(self.left,ext,tt,horizon+2)
        z=x1-self.W*tt
        C=(v1-self.W)**2/2+phi(z/self.j)-phi((z-self.D)/self.j)
        self.records["leader_exterior"]={"t":tt,"x":x1,"v":v1,"energy":C,
                                        "limiting_speed":self.W+math.sqrt(2*C)}
        self.tb0=self.birth0
    def partner_on_trailer(self,t,x):
        # Three partner rows. Both recent inverses use the freely evolved
        # leader path. One old positive hit lies on the subwake affine tail.
        track=self.left; p=t-x
        if p>=0: raise ValueError("remote leader hit left old affine tail")
        older=self.oldage(t,x,0)
        sf=track.inverse(1,p,self.tb0,t) if p>=track.clock(t,1) else t
        sb=track.old_or_increasing(-1,t+x,t) if t+x<=track.clock(t,-1) else t
        _,vf=track.at(sf);_,vb=track.at(sb)
        if vf<=1 or vb<=-1:raise ValueError("incorrect recent source branch")
        return -g(older)/self.j-g(t-sf)/(vf-1)+g(t-sb)/(1+vb)
    def trailer_after_overtaking(self,horizon):
        def wake(t,y):return y[1]-1
        wake.terminal=True;wake.direction=1
        rhs=lambda t,y:[y[1],self.partner_on_trailer(t,y[0])]
        second=self.ivp(rhs,(self.tc,self.tc+12),[self.xc,self.vrc],events=wake,step=.06)
        if not len(second.t_events[0]):raise ValueError("second wake missing")
        tb=float(second.t_events[0][0]);xb=float(second.y_events[0][0,0])
        self.inject(self.right,second,self.tc,tb)
        def old_self(l,t,x):return t-x+self.D
        ts,xs,vs=self.born(self.right,tb,xb,self.partner_on_trailer,old_self,"right_birth")
        self.records["trailer_exterior"]={"t":ts,"x":xs,"v":vs}
        def exterior(t,y):
            x,v=y;d=self.oldage(t,x,self.D)
            return [v,self.partner_on_trailer(t,x)+g(d)/self.j]
        ext=self.ivp(exterior,(ts,horizon),[xs,vs],step=.14)
        self.inject(self.right,ext,ts,horizon)
    def evidence(self,end):
        times=np.linspace(16,end,8001); x0=self.left.pos(times);x1=self.right.pos(times)
        v0=self.left.vel(times);v1=self.right.vel(times)
        U=v0[-1];D=x0[-1]-x1[-1];w,z=U-1,U+1
        energy=.5*(v0[-1]-v1[-1])**2+w/math.hypot(w,D)-z/math.hypot(z,D)
        front=[]
        for track in [self.left,self.right]:
            # Extremes of x-s occur at endpoints or v=1. Both forward wake
            # crossings are minima, so each [0,16] maximum is at an endpoint.
            front.append(max(track.at(0)[0],track.at(16)[0]-16))
        self.records["endpoint"]=dict(t=end,xL=x0[-1],xT=x1[-1],uL=v0[-1],uT=v1[-1],D=D,E=energy,
                old_clearance=min(x0[-1],x1[-1])-end-max(front),early_outer_front=front,
                sampled_min_projected_speed=min(v0.min(),v1.min()),sampled_gap=[(x0-x1).min(),(x0-x1).max()])
        return self.records

def controls():
    W=.995;D=6; t=.7; x=6+.994*t
    f=Formation(D,W,1e-10,200)
    age=f.oldage(t,x,0)
    s=(t-x)/(1-W)
    if abs(age-(t-s))>3e-12:raise AssertionError("affine wake")
    a=.4;b=trace(a)
    if abs(b-a-(1+math.sqrt(a/b))/a)>1e-12:raise AssertionError("birth trace")
    tr=Track(1.,.7);tt=np.linspace(0,1,11)
    tr.add(tt,1+.7*tt+.08*tt**2,.7+.16*tt)
    errors=[abs(tr.inverse(n,tr.clock(.37,n),0,1)-.37) for n in [-1,1]]
    # Forward source-clock maximum in the exact local parabolic germ.
    q=.01;local_x=2-q+.5*a*q*q;gam=q+local_x-2
    err=abs(gam-.5*a*q*q)
    if max([*errors,err])>2e-14:raise AssertionError("cubic null clock")
    print(json.dumps(dict(affine_age_error=age-(t-s),source_clock_error=max(errors),parabolic_gap_error=err)))

def main():
    ap=ArgumentParser();ap.add_argument("--controls",action="store_true")
    ap.add_argument("--gap",type=float,default=6);ap.add_argument("--drift",type=float,default=.995)
    ap.add_argument("--horizon",type=float,default=80);ap.add_argument("--samples",type=int,default=600)
    ap.add_argument("--rtol",type=float,default=2e-10);ap.add_argument("--out",type=Path)
    ap.add_argument("--path-out",type=Path)
    args=ap.parse_args()
    if args.controls:controls();return
    f=Formation(args.gap,args.drift,args.rtol,args.samples)
    f.preparatory();f.leader_after_overtaking(args.horizon);f.trailer_after_overtaking(args.horizon)
    rec=f.evidence(args.horizon)
    args.out.write_text(json.dumps(rec,indent=2)+"\n")
    if args.path_out:
        np.savez_compressed(args.path_out,t0=f.left.t,x0=f.left.x,v0=f.left.v,t1=f.right.t,x1=f.right.x,v1=f.right.v,
                            W=f.W,D=f.D,b0=f.birth0,b1=rec["right_birth"]["t"],contact=f.tc)
    print(json.dumps(rec))
if __name__=="__main__":main()
