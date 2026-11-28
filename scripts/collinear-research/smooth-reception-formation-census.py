"""Independent positive-age and transmitter-weight census on retained formation paths."""
from argparse import ArgumentParser
import json
import math
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline

class Clock:
    def __init__(self,t,x,v,n):
        self.t=t;self.x=x;self.v=v;self.n=n
        self.spline=CubicHermiteSpline(t,x,v);self.speed=self.spline.derivative()
        self.c=-n*self.spline.c.copy();self.c[2]+=1;self.c[3]+=t[:-1]
        L=t[:-1]-n*x[:-1];R=t[1:]-n*x[1:]
        self.low=np.minimum(L,R);self.high=np.maximum(L,R)
        # Both endpoints and every interior critical point of the cubic clock.
        # Compute in vectorized form; degenerate linear/quadratic cells have
        # no unaccounted interior extremum.
        a=3*self.c[0];b=2*self.c[1];c=self.c[2];h=np.diff(t)
        disc=b*b-4*a*c
        for direction in [-1,1]:
            q=np.zeros_like(a);valid=(a!=0)&(disc>=0)
            q[valid]=(-b[valid]+direction*np.sqrt(disc[valid]))/(2*a[valid])
            limb=(a==0)&(b!=0);q[limb]=-c[limb]/b[limb]
            good=(valid|limb)&(q>0)&(q<h)
            value=((self.c[0]*q+self.c[1])*q+self.c[2])*q+self.c[3]
            self.low[good]=np.minimum(self.low[good],value[good]);self.high[good]=np.maximum(self.high[good],value[good])
    def roots(self,T,X,same):
        n=self.n; level=T-n*X;W=self.v[0];hits=[]
        sm=(level+n*self.x[0])/(1-n*W)
        if sm<0:hits.append((sm,W))
        ids=np.flatnonzero((self.low-2e-13<=level)&(level<=self.high+2e-13)&(self.t[:-1]<=T))
        for i in ids:
            co=self.c[:,i].copy();co[-1]-=level
            if same and self.t[i]<=T<=self.t[i+1]:
                co=np.polydiv(co,[1.,-(T-self.t[i])])[0]
            for z in np.roots(np.trim_zeros(co,"f")):
                if abs(z.imag)>1e-9:continue
                s=self.t[i]+z.real
                # Endpoint and duplicate tolerances are for the reconstructed
                # paths; the scientific samples lie a positive distance from events.
                if s<self.t[i]-3e-11 or s>self.t[i+1]+3e-11 or s>=T-1e-10:continue
                hits.append((float(s),float(self.speed(s))))
        kept=[]
        for s,v in sorted(hits):
            if not kept or abs(s-kept[-1][0])>5e-9:kept.append((s,v))
        return kept

def scan(tracks,W,T):
    out=[]
    for i in [0,1]:
        X=float(tracks[i][1].spline(T))
        for j in [0,1]:
            for n in [-1,1]:
                for s,v in tracks[j][n].roots(T,X,i==j):
                    d=T-s;jac=abs(1-n*v);sigma=1 if i==j else -1
                    out.append(dict(receiver=i,emitter=j,direction=n,source=s,age=d,
                                    source_domain="remote" if s<0 else ("subwake" if abs(v)<1 else "superwake"),
                                    source_jacobian=jac,acceleration=sigma*n*d/((1+d*d)**1.5*jac)))
    return out

def controls():
    ts=np.array([0.,.4,1.,2.])
    # Two affine superwake paths. The trailing path receives exactly ages
    # three and one; all three other source-receiver channels are empty.
    u=2.;gap=3.;t=1.5
    H=[{n:Clock(ts,u*ts+d,np.full(len(ts),u),n)for n in [-1,1]}for d in [0,gap]]
    hits=scan(H,u,t)
    if len(hits)!=2 or any((h["receiver"],h["emitter"])!=(0,1)for h in hits):raise AssertionError(hits)
    err=max(abs(a-b) for a,b in zip(sorted(h["age"] for h in hits),[1,3]))
    if err>1e-13:raise AssertionError(err)
    # Clock reversal strictly inside one cell, with two known past roots.
    s=np.array([0.,2.]);x=s-2+.5*(s-1)**2;v=1+s-1
    ck=Clock(s,x,v,1)
    roots=[a for a,_ in ck.roots(1.98,0,False) if a>0]
    e=max(abs(a-b) for a,b in zip(sorted(roots),[.8,1.2]))
    if len(roots)!=2 or e>2e-12:raise AssertionError(roots)
    print(json.dumps(dict(complete_forward_affine_age_error=err,interior_fold_root_error=e)))

def main():
    ap=ArgumentParser();ap.add_argument("--controls",action="store_true")
    ap.add_argument("--path",type=Path);ap.add_argument("--out",type=Path)
    args=ap.parse_args()
    if args.controls:controls();return
    p=np.load(args.path);tracks=[]
    for i in [0,1]:tracks.append({n:Clock(p[f"t{i}"],p[f"x{i}"],p[f"v{i}"],n)for n in [-1,1]})
    b0,b1,c=map(float,[p["b0"],p["b1"],p["contact"]]);end=float(p["t1"][-1])
    times=[.001,b0-.001,b0+.001,1,c-.001,c+.001,6,b1-.001,b1+.001,9,10,16,32,end]
    result=[]
    for t in times:
        rows=scan(tracks,float(p["W"]),t)
        result.append(dict(t=t,counts=[sum(h["receiver"]==i and h["emitter"]==j for h in rows)
                                      for i in [0,1] for j in [0,1]],rows=rows))
    args.out.write_text(json.dumps(result,indent=2)+"\n")
    print([(round(r["t"],4),r["counts"])for r in result])
if __name__=="__main__":main()
