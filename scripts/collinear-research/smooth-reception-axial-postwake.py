"""Research-only post-wake mirror continuation for the smooth sharp-root equation.

A strictly subwake prefix ends at first wake speed. This instrument uses that path
and the finite, positive newborn acceleration trace. It evolves in signed distance
to contact, square root of the partner-fold gap, then ordinary reception time.
All runs use c_f=K=ell=1; no terminal, same-time, or nonpositive-delay hit is assigned.
"""
from __future__ import annotations
import argparse
import csv
import json
import math
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq


def radial(d):
    return d / (1.0+d*d)**1.5


def potential(d):
    return 1/math.hypot(1,d)


def positive_trace(a):
    return brentq(lambda b:b-a-(1+math.sqrt(a/b))/a, a, a+2.01/a, xtol=1e-14)


class Prehistory:
    """Complete subwake path, reflected so the incoming branch has v=-1."""
    def __init__(self, data, start_v):
        self.t, self.x, self.v = data.T
        self.sign = -math.copysign(1, self.v[-1])
        self.x = self.x * self.sign
        self.v = self.v * self.sign
        self.x0 = self.x[0]
        self.v0 = start_v*self.sign
        self.prepare()

    def prepare(self):
        self.spline = CubicHermiteSpline(self.t,self.x,self.v)
        self.speed = self.spline.derivative()
        self.clocks = {n:self.t+n*self.x for n in (-1,1)}
        if min(np.min(np.diff(w)) for w in self.clocks.values()) < -1e-12:
            raise RuntimeError("prefix source clock reversed")

    def at(self,s):
        if s <= 0:
            return self.x0+self.v0*s,self.v0
        return float(self.spline(s)),float(self.speed(s))

    def inverse(self,sign,level):
        """Invert s+sign*x(s) on its entire increasing prebirth branch."""
        w=self.clocks[sign]
        if level <= w[0]:
            return (level-sign*self.x0)/(1+sign*self.v0)
        if level > w[-1]+2e-13:
            raise ValueError(f"clock level {level} exceeds prefix {w[-1]}")
        k=int(np.searchsorted(w,level,side="left"))
        if k>=len(w): return float(self.t[-1])
        a,b=self.t[k-1],self.t[k]
        return brentq(lambda s:s+sign*float(self.spline(s))-level,a,b,xtol=1e-14,rtol=1e-15)

    def finish(self,h):
        t0=float(self.t[-1]); x0=float(self.x[-1]); v0=float(self.v[-1])
        if x0<=0 or not -1<v0<0: raise ValueError("prefix did not approach an inward wake")
        def rhs(t,y):
            x,v=y
            s=self.inverse(1,t-x)
            if s >= t0: raise ValueError("prefix final method-of-steps source enters unfinished interval")
            _,vs=self.at(s)
            return [v,-radial(t-s)/(1+vs)]
        def wake(t,y): return y[1]+1
        wake.terminal=True
        wake.direction=-1
        end=solve_ivp(rhs,(t0,t0+4*h),(x0,v0),method="DOP853",events=wake,
                      rtol=2e-13,atol=2e-15,dense_output=True,max_step=h/4)
        if len(end.t_events[0])!=1: raise ValueError("prefix did not reach exact inward wake")
        self.tb=float(end.t_events[0][0]); self.xb=float(end.y_events[0][0,0])
        self.a=-rhs(self.tb,[self.xb,-1])[1]
        old_s=self.inverse(1,self.tb-self.xb)
        xs,vs=self.at(old_s)
        emitter_a=float(self.speed.derivative()(old_s)) if old_s>0 else 0
        d=self.tb-old_s; jac=1+vs
        gp=(1-2*d*d)/(1+d*d)**2.5
        self.jerk=-gp*(-1+vs)/(jac*jac)+radial(d)*emitter_a*2/(jac**3)
        # The final dense-output interval is confined to known emissions.
        if self.tb <= t0: raise ValueError("degenerate final prefix interval")
        self.t=np.r_[self.t,self.tb]; self.x=np.r_[self.x,self.xb]; self.v=np.r_[self.v,-1.0]
        self.prepare()
        self.peak=self.tb+self.xb
        self.cut=min(.2*h,max(2e-6,.01*h),.25*self.xb)
        self.b=positive_trace(self.a)

    def gap_jac(self,q):
        # W_b - W(t_b-q) and W'(t_b-q). Only the final local germ uses
        # the incoming acceleration and jerk to avoid subtractive cancellation.
        if q<self.cut:
            return q*q*(self.a/2+self.jerk*q/6),q*(self.a+self.jerk*q/2)
        x,v=self.at(self.tb-q)
        return q+self.xb-x,1+v

    def inverse_gap(self,gap):
        if gap<0: raise ValueError(f"negative W-fold gap {gap}")
        if gap==0: return 0.
        if gap<self.gap_jac(self.cut*.99)[0]:
            root=math.sqrt(gap)
            return root*brentq(lambda u:u*u*(self.a/2+self.jerk*root*u/6)-1,
                               0,2*math.sqrt(2/self.a),xtol=5e-15)
        # Clock inversion on a separated branch, with direct q-space correction
        # whenever subtraction of the absolute peak would lose relative precision.
        if gap<1e-6*max(1,abs(self.peak)):
            qhi=max(self.cut,2*math.sqrt(2*gap/self.a))
            while self.gap_jac(qhi)[0] < gap: qhi*=2
            return brentq(lambda q:self.gap_jac(q)[0]-gap,0,qhi,xtol=3e-14)
        return self.tb-self.inverse(1,self.peak-gap)


class Continuation:
    def __init__(self,prefix,rtol):
        self.pre=prefix; self.rtol=rtol
        self.b=prefix.b; self.a=prefix.a; self.tb=prefix.tb; self.xb=prefix.xb; self.peak=prefix.peak

    def birth_to_contact(self):
        p=self.pre; a,b=self.a,self.b
        # l=x_b-x, q=t_b-s_self, z=-1-v, t=t_b+l-gap(q).
        # This chart fixes the contact at l=x_b and avoids a crossing event rule.
        def rhs(l,y):
            q,z=y
            if l==0: return [math.sqrt(b/a),b]
            if q<=0 or z<=0: raise ValueError("newborn branch lost positive q or z")
            gap,j=p.gap_jac(q)
            x=self.xb-l
            qp=p.inverse_gap(gap+2*x)
            _,jp=p.gap_jac(qp)
            dself=l-gap+q
            dpartner=l-gap+qp
            return [z/(j*(1+z)),(radial(dself)/j+radial(dpartner)/jp)/(1+z)]
        self.born=solve_ivp(rhs,(0.,self.xb),[0.,0.],method="DOP853",
                            rtol=self.rtol,atol=[self.rtol*1e-3,self.rtol*1e-3],
                            max_step=self.xb/32,dense_output=True)
        if not self.born.success: raise RuntimeError(self.born.message)
        self.qc,self.zc=map(float,self.born.y[:,-1])
        self.gc=p.gap_jac(self.qc)[0]
        self.tc=self.peak-self.gc
        self.vc=-1-self.zc

    def l_for_q(self,q):
        if q==0: return 0.
        if q>=self.qc*(1-1e-13): return self.xb
        if q<1e-5*self.qc:
            # Near the fold, absolute tolerance in l would round an actual
            # positive retarded root to the singular endpoint.
            hi=min(self.xb/q,2*math.sqrt(self.a/self.b))
            while self.born.sol(q*hi)[0]<q:
                hi=min(self.xb/q,2*hi)
            return q*brentq(lambda ratio:float(self.born.sol(q*ratio)[0])/q-1,
                            0,hi,xtol=1e-14)
        return brentq(lambda l:float(self.born.sol(l)[0])-q,0,self.xb,xtol=1e-14)

    def negative_partner(self,t,gp):
        # Source clock U(s)=s-x(s)=P(t)=W_b-gp.
        if gp==self.gc:
            # At coincidence this is exactly the excluded zero-delay endpoint.
            # The caller uses the same cached clock gap at both sides.
            return 0.,self.tc
        if gp>=2*self.xb:
            s=self.pre.inverse(-1,self.peak-gp)
            _,v=self.pre.at(s)
        else:
            # On the postbirth, precontact segment U=W_b-gap(q)-2x.
            def gap_equation(u):
                if u==self.xb: return self.gc-gp
                return self.pre.gap_jac(float(self.born.sol(u)[0]))[0]+2*(self.xb-u)-gp
            l=brentq(gap_equation,0,self.xb,xtol=2e-14)
            q,z=self.born.sol(l)
            s=self.tb+l-self.pre.gap_jac(q)[0];v=-1-z
        d=t-s
        if d < -2e-10: raise ValueError(f"future negative partner {d}")
        return radial(max(0.,d))/(1-v),s

    def regular_rows(self,t,gp):
        q=self.pre.inverse_gap(gp)
        _,js=self.pre.gap_jac(q)
        ss=self.tb-q
        partner,sp=self.negative_partner(t,gp)
        return -radial(t-ss)/js,partner,ss,sp

    def fold_weight(self,r,t):
        # Positive old/new sources at W=U=W_b-r². Both signs reinforce.
        if r==0:
            return radial(t-self.tb)*(1/math.sqrt(2*self.a)+1/math.sqrt(2*self.b))
        q=self.pre.inverse_gap(r*r);_,j=self.pre.gap_jac(q)
        l=self.l_for_q(q);_,z=self.born.sol(l)
        left=t-self.tb+q
        right=t-self.tb-l+r*r
        if right < -1e-9: raise ValueError(f"future positive partner {right}")
        return r*(radial(left)/j+radial(max(0.,right))/z)

    def contact_to_fold(self):
        rc=math.sqrt(self.gc)
        def rhs(theta,y):
            gap_growth,v=y
            r=(1-theta)*rc
            delta=(theta*(2-theta)*self.gc-gap_growth)/2
            t=self.tc+delta
            gp=self.gc+gap_growth
            selfrow,neg,_,_=self.regular_rows(t,gp)
            singular=self.fold_weight(r,t)
            return [-2*rc*r*(1+v)/(1-v),2*rc*(r*(selfrow+neg)-singular)/(1-v)]
        raw=solve_ivp(rhs,(0,1),[0.,self.vc],method="DOP853",
                            rtol=self.rtol,atol=[self.rtol*1e-4,self.rtol*1e-3],
                            max_step=1/24,dense_output=True)
        if not raw.success: raise RuntimeError(raw.message)
        gc=self.gc
        class PhysicalFold:
            nfev=raw.nfev
            @staticmethod
            def sol(theta):
                excess,v=raw.sol(theta)
                return np.array([(theta*(2-theta)*gc-excess)/2,v])
        self.fold=PhysicalFold()
        delta,self.vf=map(float,self.fold.sol(1))
        self.tf=self.tc+delta;self.xf=delta-self.gc
        self.gpf=2*(self.gc-delta)
        self.fold_C=self.fold_weight(0,self.tf)/math.sqrt(1-self.vf)
        self.fold_ratio=[]
        for eta in [1e-2,1e-3,1e-4]:
            delta,v=self.fold.sol(1-eta)
            t=self.tc+delta
            r=eta*rc;gp=2*self.gc-2*delta-r*r
            aself,aneg,_,_=self.regular_rows(t,gp)
            coef=(self.fold_weight(r,t)/r-aself-aneg)*r/math.sqrt(1-self.vf)
            self.fold_ratio.append([eta,float(coef/self.fold_C)])

    def postfold(self,horizon):
        # While v<-1, P decreases. All sources postfold come from fixed history
        # at or before the first contact. Track the first tail entrance or recross.
        def rhs(T,y):
            gp,v=y
            a_self,a_partner,_,_=self.regular_rows(T,gp)
            return [-1-v,a_self+a_partner]
        tail_level=-abs(float(self.pre.x0))
        def tail(T,y): return self.peak-y[0]-tail_level
        tail.terminal=True;tail.direction=-1
        def recross(T,y): return y[1]+1
        recross.terminal=True;recross.direction=1
        horizon=max(horizon,8*(self.tb+abs(self.pre.x0)+1))
        # The near-coincidence case can leave a positive clock gap around
        # 1e-10. Evolve that gap directly, starting within its variation time.
        first_step=min(0.01,.01*self.gpf/(-1-self.vf))
        result=solve_ivp(rhs,(self.tf,self.tf+horizon),[self.gpf,self.vf],method="DOP853",
                             rtol=self.rtol,atol=self.rtol*1e-2,
                             events=[tail,recross],dense_output=True,first_step=first_step,
                             max_step=max(1,horizon/150))
        if not result.success: raise RuntimeError(result.message)
        class PhysicalAfter:
            t=result.t
            nfev=result.nfev
            def sol(_,when):
                gap,velocity=result.sol(when)
                return np.array([self.peak-when-gap,velocity])
        self.after=PhysicalAfter()
        self.after_t=float(result.t[-1])
        self.after_x,self.after_v=map(float,self.after.sol(self.after_t))
        self.tail_energy=None;self.asymptotic_speed=None;self.escape_lower=None
        self.recross_acceleration=None
        if len(result.t_events[1]):
            self.end="downward_wake";self.recross_acceleration=rhs(self.after_t,result.y[:,-1])[1]
        elif len(result.t_events[0]):
            self.end="prior_tail"
            if self.pre.v0==0:
                # Reflection may reverse the ordering of the initially stationary
                # labels. Preserve their signed coordinate in the exact energy.
                z=-self.after_x; A=float(self.pre.x0)
                self.tail_energy=self.after_v**2/2+potential(z+A)-potential(z-A)
                if self.tail_energy>0.5 and A>=0:
                    self.end="stationary_tail_escape"
                    self.asymptotic_speed=math.sqrt(2*self.tail_energy)
                elif A<0:
                    # U(z)>0 decreases once z>|A|+1, so z' then grows.
                    if z>abs(A)+1 and self.after_v < -1:
                        self.end="stationary_tail_escape";self.asymptotic_speed=math.sqrt(2*self.tail_energy)
                elif self.tail_energy<0.5 and z>A+1:
                    def V(radius): return potential(radius+A)-potential(radius-A)
                    hi=z*2
                    while self.tail_energy-V(hi)>.5: hi*=2
                    end_z=brentq(lambda radius:self.tail_energy-V(radius)-.5,z,hi)
                    elapsed=quad(lambda radius:1/math.sqrt(2*(self.tail_energy-V(radius))),z,end_z)[0]
                    self.after_t+=elapsed;self.after_x=-end_z;self.after_v=-1
                    self.recross_acceleration=radial(end_z-A)-radial(end_z+A)
                    self.end="downward_wake"
            else:
                # For P<0 both affine source times are nonpositive, so d>=T.
                # The only decelerating row is <=1/[(1-v0)T²].
                self.escape_lower=-self.after_v-1/((1-self.pre.v0)*self.after_t)
                if self.escape_lower>1: self.end="affine_tail_escape"
                else:
                    oldv=self.pre.v0;offset=self.pre.x0
                    def uniform(t,y):
                        x,v=y; P=t+x
                        self_s=(P-offset)/(1+oldv);partner_s=(P+offset)/(1-oldv)
                        return [v,-radial(t-self_s)/(1+oldv)+radial(t-partner_s)/(1-oldv)]
                    def escape(t,y): return -y[1]-1/((1-oldv)*t)-1.00001
                    escape.terminal=True;escape.direction=1
                    tail=solve_ivp(uniform,(self.after_t,self.after_t+max(100*horizon,1e5)),
                                   [self.after_x,self.after_v],method="DOP853",rtol=self.rtol,atol=self.rtol*1e-2,
                                   events=[escape,recross])
                    if not tail.success: raise RuntimeError(tail.message)
                    self.after_t=float(tail.t[-1]);self.after_x,self.after_v=map(float,tail.y[:,-1])
                    self.escape_lower=-self.after_v-1/((1-oldv)*self.after_t)
                    if len(tail.t_events[0]): self.end="affine_tail_escape"
                    elif len(tail.t_events[1]):
                        self.end="downward_wake"
                        self.recross_acceleration=uniform(self.after_t,[self.after_x,self.after_v])[1]
        else: self.end="postfold_horizon"

    def evidence(self):
        return dict(birth_t=self.tb,birth_x=self.xb,left_acceleration=-self.a,right_acceleration=-self.b,
                    contact_t=self.tc,contact_v=self.vc,fold_t=self.tf,fold_x=self.xf,fold_v=self.vf,
                    fold_C=self.fold_C,fold_ratio=self.fold_ratio,terminal=self.end,t=self.after_t,
                    x=self.after_x,v=self.after_v,tail_energy=self.tail_energy,terminal_speed=self.asymptotic_speed,
                    terminal_speed_lower=self.escape_lower,recross_acceleration=self.recross_acceleration,
                    stages=[self.born.nfev,self.fold.nfev,self.after.nfev],
                    prefix_reflection=self.pre.sign)

    def save_path(self,file):
        p=self.pre
        l=self.xb*np.linspace(0,1,1201)[1:]**1.3
        q,z=self.born.sol(l)
        ts=p.tb+l-np.array([p.gap_jac(float(v))[0] for v in q])
        early=np.column_stack((ts,self.xb-l,-1-z))
        theta=np.linspace(0,1,1201)[1:]
        delta,velocity=self.fold.sol(theta)
        r=(1-theta)*math.sqrt(self.gc)
        middle=np.column_stack((self.tc+delta,delta-self.gc+r*r,velocity))
        span=min(self.after.t[-1]-self.tf,2*(self.tf-self.tc))
        late_t=self.tf+np.linspace(0,span,801)[1:]
        tail=np.column_stack((late_t,self.after.sol(late_t).T))
        records=np.vstack((np.column_stack((p.t,p.x,p.v)),early,middle,tail))
        distinct=np.r_[True,np.diff(records[:,0])>0]
        records=records[distinct]
        np.savez_compressed(file,t=records[:,0],x=records[:,1],v=records[:,2],v0=p.v0,
                            birth=self.tb,contact=self.tc,fold=self.tf)


def check(label,measured,expected,tolerance):
    error=abs(measured-expected)
    if error>tolerance or not math.isfinite(error):
        raise AssertionError(f"{label}: {measured} vs {expected}")
    return {"case":label,"error":float(error),"tolerance":tolerance}


def controls():
    rows=[]
    q=positive_trace(1.5)
    rows.append(check("positive birth trace residual",q,1.5+(1+math.sqrt(1.5/q))/1.5,1e-13))
    # A smooth-law frozen affine crossing has all three partner rows and the
    # known slope of its two newly admitted directions. Their delays are analytic.
    speed=1.8
    for eps in [1e-5,1e-6]:
        dpos=2*speed*eps/(speed-1);dneg=2*speed*eps/(speed+1)
        res=(-radial(dpos)/(speed-1)+radial(dneg)/(speed+1))/eps
        rows.append(check("affine newborn contact rows",res,-8*speed**2/(speed**2-1)**2,1e-7))
    # Invert a complete affine subwake history, then an exact synthetic
    # parabolic incoming wake with a quadratic clock maximum.
    t=np.linspace(0,1,9)
    dat=np.array([t,.3-.25*t,np.full(len(t),-.25)]).T
    pre=Prehistory(dat,-.25)
    for sign in [-1,1]:
        for source in [-.3,.2,.83]:
            w=source+sign*(.3-.25*source)
            rows.append(check("affine source clock",pre.inverse(sign,w),source,2e-14))
    tb=1.;xb=.4;a=.6;b=positive_trace(a)
    x=xb-(t-tb)-a*(t-tb)**2/2
    v=-1-a*(t-tb)
    par=Prehistory(np.array([t,x,v]).T,v[0])
    par.tb=tb;par.xb=xb;par.peak=tb+xb;par.cut=.001;par.a=a;par.jerk=0.;par.b=b
    for qq in [1e-6,2e-4,.04,.5]:
        gap,j=par.gap_jac(qq)
        rows.append(check("parabolic clock inverse",par.inverse_gap(a*qq*qq/2),qq,2e-13))
        rows.append(check("parabolic source Jacobian",j,a*qq,2e-14))
    # Manufacture the unequal-curvature fold. The pre- and postbirth
    # trajectories are parabolas with accelerations -a and -b.
    e=Continuation(par,1e-11)
    def exact(l):
        dt=2*l/(1+math.sqrt(1+2*b*l))
        return np.array([dt*math.sqrt(b/a),b*dt])
    class Curve:
        def sol(self,l): return exact(l)
    e.born=Curve();e.qc,e.zc=exact(xb);e.gc=a*e.qc*e.qc/2;e.tc=e.peak-e.gc
    r=.013;tf=e.tc+.001
    ss1=tb-r*math.sqrt(2/a);ss2=tb+r*math.sqrt(2/b)
    expected=radial(tf-ss1)/math.sqrt(2*a)+radial(tf-ss2)/math.sqrt(2*b)
    rows.append(check("two-source smooth fold",e.fold_weight(r,tf),expected,5e-12))
    rows.append(check("limiting fold weight",e.fold_weight(0,tf),
                      radial(tf-tb)*(1/math.sqrt(2*a)+1/math.sqrt(2*b)),1e-14))
    # Whole finite-interval recovery for the stationary-tail ordinary evolution.
    A=1.25; z0=4.;u0=1.8
    sol=solve_ivp(lambda tt,y:[y[1],radial(y[0]+A)-radial(y[0]-A)],(0,11),[z0,u0],
                  method="DOP853",rtol=1e-12,atol=1e-14)
    def energy(z,u): return u*u/2+potential(z+A)-potential(z-A)
    rows.append(check("stationary exterior energy",energy(*sol.y[:,-1]),energy(z0,u0),1e-11))
    print(json.dumps(rows,indent=2))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--controls",action="store_true")
    ap.add_argument("--mode",choices=["contact","release"])
    ap.add_argument("--seed",type=float)
    ap.add_argument("--probe",type=Path)
    ap.add_argument("--step",type=float,default=1/1024)
    ap.add_argument("--rtol",type=float,default=2e-10)
    ap.add_argument("--horizon",type=float,default=300)
    ap.add_argument("--out",type=Path)
    ap.add_argument("--path-out",type=Path)
    args=ap.parse_args()
    if args.controls: controls(); return
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as scratch:
        raw=Path(scratch)/"path.bin"
        seed=["--contact",str(args.seed)] if args.mode=="contact" else [str(args.seed),"0","0"]
        prefix_cmd=[args.probe,*seed,str(args.step),"20000","/dev/null","--path",raw]
        status=next(csv.reader([subprocess.check_output(prefix_cmd,text=True).strip()]))
        if status[5]!="subwake_boundary": raise ValueError("prefix ended at "+repr(status))
        data=np.fromfile(raw,dtype=np.float64).reshape(-1,3)
        p=Prehistory(data,args.seed if args.mode=="contact" else 0)
        p.finish(args.step)
        cont=Continuation(p,args.rtol)
        cont.birth_to_contact();cont.contact_to_fold();cont.postfold(args.horizon)
        if args.path_out: cont.save_path(args.path_out)
        record={"mode":args.mode,"seed":args.seed,"h":args.step,"rtol":args.rtol,
                "c_f":1,"K":1,"ell":1,"prefix_rows":len(data),**cont.evidence()}
        args.out.write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps(record),flush=True)

if __name__=="__main__": main()
