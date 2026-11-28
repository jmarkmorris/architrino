"""Validated smooth three-body flyby between both transverse folds of the passing emitter."""
import argparse
import json
from pathlib import Path
import runpy

from flint import arb, arb_series, ctx

ROOT=Path(__file__).resolve().parents[2]
base=runpy.run_path(str(Path(__file__).with_name('smooth-third-member-capture.py')))
ode=runpy.run_path(str(ROOT/'reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-skew-prefix.py'))
ctx.prec=192
A,C,C0,N,Q0=[base[k] for k in ['A','C','C0','N','Q0']]
dot,plus,minus,scale,rat=[base[k] for k in ['dot','plus','minus','scale','rat']]
drift=minus(C,A)


def inv(x):return x.inv() if isinstance(x,arb_series) else 1/x


def rows(q,w,h):
    den=dot(w,w)-1
    age0=-dot(w,q)*inv(den)
    ages=[age0-h*inv(den),age0+h*inv(den)]
    scales=[(1+u*u).sqrt() for u in ages]
    f=[rat(0)]*3
    for age,d in zip(ages,scales):
        f=plus(f,scale(plus(q,scale(w,age)),-age*inv(d*d*d)))
    return f,inv(scales[1])-inv(scales[0]),ages


def dynamics(state, wc=C, c0=C0):
    t=state[0];q=state[1:4];p=state[4:7];k=state[7]
    relative=minus(wc,A)
    r=minus(q,plus(c0,scale(relative,t)))
    g=2*dot(minus(scale(wc,dot(wc,r)),scale(r,dot(wc,wc)-1)),minus(p,relative))
    d=(q[0]*q[0]-8*(q[1]*q[1]+q[2]*q[2])).sqrt()
    Fa,V,ages=rows(q,A,d)
    Fc,_,other=rows(r,wc,k)
    return [-k,*scale(p,-k),*scale(plus(scale(Fa,k*inv(d)),Fc),-1),-g*rat(1,2)],(d,g,V,ages+other)


def field(s,y):return dynamics(y)[0]


def controls():
    base['controls']()
    ode['known']()
    y=base['initial'](rat(1,500))+[rat(0)]
    f,(d,g,V,ages)=dynamics(y)
    assert f[0]==0 and dot(y[4:7],y[4:7])/2+V < 0 and f[-1]>0
    assert ages[-1].contains(1) and (dot(N,minus(A,C))-rat(7,5)).contains(0)
    print('Backward regular clock starts on the departing unit-age fold; incoming clock derivative positive.',flush=True)


def certify(a):
    exit_state=base['initial'](-rat(1,25) if a.disruption else rat(1,500))
    wc,c0=C,C0
    if a.disruption:
        exit_state[4:]=scale(exit_state[4:],-1)
    if a.compact:
        eta,age=rat(29,64),rat(13,16)
        n=[(1-eta**2)/(1+eta**2),-2*eta/(1+eta**2),rat(0)]
        wc=[rat(3),(1-3*n[0])/n[1],rat(0)]
        q=[age*(n[0]-3),rat(3,32),-rat(3,32)]
        c0=minus(q,scale(minus(n,wc),age))
        V=rows(q,A,base['geometry'](q,A).sqrt())[1]
        angle=-rat(13,48)
        p=scale([angle.cos(),angle.sin(),rat(0)],(-2*(V+rat(1,20))).sqrt())
        exit_state=[rat(0),*q,*p]
        assert 3*n[0]-1>(1-rat(1,10)).sqrt()
    relative=minus(wc,A)
    def field(s,y):return dynamics(y,wc,c0)[0]
    y=exit_state+[rat(0)]
    s=rat(0);h=rat(1,a.divisor);minimum=rat(10);maxlag=rat(0)
    declared_lambda=None
    for step_index in range(3000):
        end,box,polys,_=ode['validated_step'](field,s,y,h,a.order,pad_floor=arb('.01'))
        d,g,_,ages=dynamics(box,wc,c0)[1]
        assert all(v>0 for v in ages) and box[1]<0 and box[4]+3>1 and d>0
        minimum=min(minimum,(box[4]+3).lower())
        maxlag=max(maxlag,(-box[1]).upper())
        if end[-1]<0:
            assert y[-1]>0 and g>0
            lo,hi=rat(0),h
            for _ in range(140):
                m=(lo+hi)/2
                k=ode['polynomial'](polys[-1],m)
                if k>0:lo=m
                elif k<0:hi=m
                else:break
            width=lo.union(hi)
            event=[ode['polynomial'](p,width) for p in polys]
            assert event[-1].contains(0)
            declared_lambda=s+width
            break
        assert end[-1]>0
        if not box[-1]>0:
            assert (g<0 and step_index==0) or (g>0 and end[-1]>0) or (g<0 and y[-1]>0)
        s+=h;y=end
    assert declared_lambda is not None
    q=event[1:4];p=event[4:7]
    _,(d,g,V,ages)=dynamics(event,wc,c0)
    E=dot(p,p)/2+V
    normal=plus(wc,scale(minus(q,plus(c0,scale(relative,event[0]))),1/ages[-1]))
    projection=dot(normal,minus(A,wc))
    assert g>0
    if a.disruption:
        angular=q[1]*p[2]-q[2]*p[1]
        assert E<0 and abs(angular)>0 and projection < -1
    else:
        assert E>0 and projection<-(1+2*E).sqrt()
    fmt=lambda a:a.str(42)
    return dict(regular_clock=fmt(declared_lambda),time=fmt(event[0]),state=list(map(fmt,event[:7])),
                earlier_fold_rate=fmt(g),incoming_A_energy=fmt(E),normal=list(map(fmt,normal)),
                incoming_plane_drift=fmt(projection),min_vx=fmt(minimum),max_lag=fmt(maxlag),steps=step_index+1,
                release_ball=list(map(fmt,exit_state)),passing_velocity=list(map(fmt,wc)),passing_origin=list(map(fmt,c0)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--disruption',action='store_true');mode.add_argument('--compact',action='store_true')
    p.add_argument('--divisor',type=int,default=256);p.add_argument('--order',type=int,default=9);a=p.parse_args()
    ctx.cap=a.order+2
    if a.controls:controls()
    else:
        result=certify(a);a.out.write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)
