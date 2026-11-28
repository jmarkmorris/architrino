"""Independent frozen-history impulse audit, integrated over emissions at a fold."""
from argparse import ArgumentParser
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq


def g(d):
    return d/(1+d*d)**1.5


class PathHistory:
    def __init__(self,t,x,v,oldv,birth,contact,fold):
        self.t=np.asarray(t);self.x0=float(x[0]);self.v0=oldv
        self.pos=CubicHermiteSpline(t,x,v)
        self.vel=self.pos.derivative()
        self.birth,self.contact,self.fold=birth,contact,fold
    def at(self,s):
        if s<=0: return self.x0+self.v0*s,self.v0
        return float(self.pos(s)),float(self.vel(s))
    def clock(self,s,n):
        x,_=self.at(s)
        return s-n*x
    def inverse(self,n,level,lo,hi):
        c0=self.clock(lo,n);c1=self.clock(hi,n)
        if abs(level-c0)<3e-14*max(1,abs(level)): return lo
        if abs(level-c1)<3e-14*max(1,abs(level)): return hi
        return brentq(lambda s:self.clock(s,n)-level,lo,hi,xtol=2e-14,rtol=1e-15)
    def audit(self,lo,hi):
        # The interval is deliberately after first wake speed. W(t) strictly
        # decreases and U(t) strictly increases across both partner events.
        if not self.birth<lo<hi<=self.t[-1]: raise ValueError("invalid receive interval")
        old=-(hi+abs(self.x0)+np.max(abs(self.pos(self.t)))+2)/(1-abs(self.v0))
        results={}
        for xi in [1,-1]:
            for n in [-1,1]:
                cn0=self.clock(lo,n);cn1=self.clock(hi,n)
                lower,upper=sorted((cn0,cn1))
                total=0; sectors=0
                for l,r in zip([old,0,self.birth],[0,self.birth,hi]):
                    if r<=l: continue
                    # On one monotone self-clock branch the only preimage of its
                    # receiver level is the excluded diagonal.
                    if xi==1 and (n==1 or l>=self.birth): continue
                    ns=n*xi;c0=self.clock(l,ns);c1=self.clock(r,ns)
                    low=max(lower,min(c0,c1));high=min(upper,max(c0,c1))
                    if high<=low: continue
                    begin=self.inverse(ns,low,l,r); end=self.inverse(ns,high,l,r)
                    a,b=sorted((begin,end))
                    # At coincidence a partner intersection can change from a
                    # future to a strictly past emission. Split explicitly.
                    cuts=sorted({a,b,*[s for s in (self.contact,lo,hi) if a<s<b]})
                    for i,j in zip(cuts[:-1],cuts[1:]):
                        mid=(i+j)/2
                        receive=self.inverse(n,self.clock(mid,ns),lo,hi)
                        if receive<=mid: continue
                        def f(s):
                            t=self.inverse(n,self.clock(s,ns),lo,hi)
                            _,v=self.at(t)
                            if t<s-2e-12: raise ValueError("admissibility changed inside integration sector")
                            return xi*n*g(max(0,t-s))/abs(1-n*v)
                        value,_=quad(f,i,j,epsabs=3e-12,epsrel=2e-9,limit=200)
                        total+=value;sectors+=1
                results[f"{'self' if xi==1 else 'partner'}_{'plus' if n==1 else 'minus'}"]=[total,sectors]
        summed=sum(v[0] for v in results.values());dv=self.at(hi)[1]-self.at(lo)[1]
        return dict(t0=lo,t1=hi,velocity_change=dv,source_integral=summed,residual=summed-dv,channels=results)


def controls():
    # Manufacture v=-1 at t=1 with different inward accelerations left/right;
    # clocks are exact parabolas. Check the INTEGRATED two-positive-partner
    # channel independently against receiver-time quadrature, using analytic roots.
    tb=1.;xb=.4;a=.6;b=2.4
    x=lambda t: xb-(t-tb)-np.where(t<tb,a,b)*(t-tb)**2/2
    v=lambda t: -1-np.where(t<tb,a,b)*(t-tb)
    t=np.r_[np.linspace(0,1,21),np.linspace(1,1.5,31)[1:]]
    peak=tb+xb
    tc=tb+2*xb/(1+math.sqrt(1+2*b*xb))
    tf=brentq(lambda t:t-float(x(t))-peak,tc,1.5)
    history=PathHistory(t,x(t),v(t),float(v(0)),tb,tc,tf)
    lo=tc+.25*(tf-tc);hi=tf+.6*(tf-tc)
    # Receiver coordinate r=sqrt(maxW-U_receiver) removes both divergences.
    r0=math.sqrt(peak-(lo-float(x(lo))))
    def independent(r):
        # U=t-x=2t-tb-xb + b(t-tb)^2/2 on the outgoing branch.
        dt=2*(2*xb-r*r)/(2+math.sqrt(4+2*b*(2*xb-r*r)))
        recv=tb+dt; rv=-1-b*dt
        age_old=dt+r*math.sqrt(2/a);age_new=dt-r*math.sqrt(2/b)
        return -2*(g(age_old)/math.sqrt(2*a)+g(age_new)/math.sqrt(2*b))/(1-rv)
    oracle=quad(independent,0,r0,epsabs=2e-14)[0]
    measure=history.audit(lo,hi)["channels"]["partner_plus"][0]
    err=abs(measure-oracle)
    if err>5e-12: raise AssertionError((measure,oracle,err))
    print(json.dumps(dict(known_fold_integral=oracle,independent_source_integral=measure,error=err)))


def main():
    ap=ArgumentParser();ap.add_argument("--controls",action="store_true")
    ap.add_argument("--path",type=Path);ap.add_argument("--out",type=Path)
    args=ap.parse_args()
    if args.controls: controls(); return
    data=np.load(args.path)
    h=PathHistory(data["t"],data["x"],data["v"],float(data["v0"]),float(data["birth"]),
                  float(data["contact"]),float(data["fold"]))
    b,c,f=h.birth,h.contact,h.fold
    ranges=dict(born=(b+.08*(c-b),b+.85*(c-b)),coincidence=(c-.20*(f-c),c+.45*(f-c)),
                fold=(c+.3*(f-c),f+.6*(f-c)),combined=(b+.08*(c-b),f+.6*(f-c)))
    report={label:h.audit(lo,hi) for label,(lo,hi) in ranges.items()}
    args.out.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({k:v["residual"] for k,v in report.items()}))
if __name__=="__main__": main()
