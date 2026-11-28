"""Transverse return map of the captured axial breather, checked against full vector receptions."""
import argparse
import json
from pathlib import Path
import runpy
from flint import arb,arb_series,ctx
import numpy as np
from scipy.integrate import solve_ivp

ROOT=Path(__file__).resolve().parents[2]
iv=runpy.run_path(str(ROOT/'reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-skew-prefix.py'))
W=arb(15)/4

def inv(v):return v.inv() if isinstance(v,arb_series) else 1/v

def f(d):return d*inv((1+d*d)*(1+d*d).sqrt())

def ode(time,z):
    D,P,y1,v1,y2,v2=z
    older=D*inv(W-1);young=D*inv(W+1)
    g1,g2=f(older),f(young);stiff=(g1+g2)*inv(D)
    return [P,g1*inv(W-1)-g2*inv(W+1),v1,-stiff*y1,v2,-stiff*y2]


def reference(t,z):
    q,p=z[:3],z[3:];w=np.array([3.75,0.,0.]);a=3.75**2-1
    h=np.sqrt(q[0]**2-a*(q[1]**2+q[2]**2))
    vec=np.zeros(3)
    for d in [(-q@w-h)/a,(-q@w+h)/a]:
        chord=q+d*w
        vec-=chord/(np.hypot(1,d)**3*abs(1-w@chord/d))
    return np.r_[p,vec]


def controls():
    iv['known']()
    # Compare the signed vector law at W=15/4 on and just off the axis.
    d=4.;rhs=ode(0,[arb(d),arb(0),arb(1),arb(0),arb(0),arb(1)])
    assert abs(float(rhs[1])+reference(0,np.array([-d,0,0,0,0,0]))[3])<1e-14
    e=1e-5
    ay=reference(0,np.array([-d,e,0,0,0,0]))[4]
    assert abs(float(rhs[3])-ay/e)<3e-11
    print('Exact harmonic flow and signed-vector axial and transverse derivatives passed.',flush=True)


def solve():
    # Exact decimal intervals chosen outside the independently bounded turning
    # point. Check them again using the validated second-passage energy.
    W=arb(15)/4
    def V(d):return 1/(1+(d/(W-1))**2).sqrt()-1/(1+(d/(W+1))**2).sqrt()
    energy=arb('-.1902972853060844').union(arb('-.19029728530608434'))
    lower,upper=map(arb,['3.61440241262158','3.61440241262161'])
    assert V(lower)>energy and V(upper)<energy
    y=[lower.union(upper),arb(0),arb(1),arb(0),arb(0),arb(1)]
    h=arb(1)/64;t=arb(0)
    for i in range(2400):
        end,box,polys,_=iv['validated_step'](ode,t,y,h,12)
        if end[1]<0:
            assert y[1]>0 and ode(t,box)[1]<0
            lo,hi=arb(0),h
            for j in range(92):
                mid=(lo+hi)/2;val=iv['polynomial'](polys[1],mid)
                if val>0:lo=mid
                elif val<0:hi=mid
                else:break
            time=t+lo.union(hi);target=[iv['polynomial'](r,lo.union(hi)) for r in polys]
            break
        assert end[1]>0 and (box[1]>0 or ode(t,box)[1]>0 or (y[1]>0 and ode(t,box)[1]<0))
        t+=h;y=end
    else:raise ValueError('outer return missed')
    _,_,a,c,b,d=target
    assert (a*d-b*c).contains(1)
    trace=2+4*b*c
    assert abs(trace)<2
    # Time reflection gives J M_half^{-1} J M_half. Wronskian is exactly one.
    M=np.array([[float(a*d+b*c),float(2*b*d)],[float(2*a*c),float(b*c+a*d)]])
    duration=float(2*time);epsilon=1e-6
    checks=[]
    for pos,vel in [[epsilon,0],[0,epsilon]]:
        z=[-float(lower.union(upper)),pos,0,0,vel,0]
        sol=solve_ivp(reference,(0,5*duration),z,t_eval=np.arange(1,6)*duration,method='DOP853',rtol=7e-13,atol=1e-15)
        assert sol.success
        for j in range(5):
            expect=np.linalg.matrix_power(M,j+1)@np.array([pos,vel])
            checks.append(float(np.max(abs(expect-sol.y[[1,4],j]))/epsilon))
    return dict(period=str(2*time),trace=str(trace),half_map=[str(z) for z in target[2:]],full_return=M.tolist(),
                maximum_scaled_direct_discrepancy=max(checks))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--controls',action='store_true');parser.add_argument('--out',type=Path)
    args=parser.parse_args();ctx.prec=192;ctx.cap=14
    if args.controls:controls()
    else:
        result=solve();args.out.write_text(json.dumps(result,indent=2)+'\n');print(result)
