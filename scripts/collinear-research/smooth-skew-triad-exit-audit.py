"""Independent interval audit of a third source removing energy at a transverse fold."""
import argparse
import importlib.util
import json
from pathlib import Path
from flint import arb as A, arb_series as S, ctx

path=Path(__file__).with_name("smooth-skew-winding-enclosure.py")
spec=importlib.util.spec_from_file_location("quadrature", path)
base=importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
solver=base.integration
zero=A(0);one=A(1)
WA=[A(3),zero,zero]
WC=[A(3),A(7)/3,zero]
N=[A(4)/5,-A(3)/5,zero]


def dot(a,b):
    return sum((v*w for v,w in zip(a,b)),0)


def plus(a,b):
    return [v+w for v,w in zip(a,b)]


def minus(a,b):
    return [v-w for v,w in zip(a,b)]


def scaled(a,x):
    return [v*x for v in a]


def evaluate(s,k):
    t=s[0];q=s[1:4];p=s[4:]
    qc=minus(q,[0,A(44)/15+(A(7)/3)*t,one/4])
    x=dot(WC,qc);C=dot(WC,WC)-1
    ages=[(-x-k)*(1/C),(-x+k)*(1/C)]
    qdot=minus(plus(WA,p),WC)
    slope=2*(x*dot(WC,qdot)-C*dot(qc,qdot))
    def age_rows(q,v,age):
        b=1+age*age
        return scaled(plus(q,scaled(v,age)),-age/(b*b.sqrt()))
    cscaled=plus(*[age_rows(qc,WC,d) for d in ages])
    xa=dot(q,WA);ha=(xa*xa-8*dot(q,q)).sqrt()
    short=(-xa-ha)*(one/8);long=(-xa+ha)*(one/8)
    a=scaled(plus(*[age_rows(q,WA,d) for d in (short,long)]),1/ha)
    energy=dot(p,p)*(one/2)+1/(1+long*long).sqrt()-1/(1+short*short).sqrt()
    return slope,cscaled,a,energy,[short,long,*ages],x*x-C*dot(qc,qc)-k*k


def initial():
    q=[-A(11)/5,zero,one/4]
    state=[zero,*q,zero,zero,zero]
    V=evaluate(state,zero)[3]
    mag=(2*(-one/500-V)).sqrt()
    return [zero,*q,*scaled(N,mag)]


def rhs(k,s):
    slope,cscaled,a,*_=evaluate(s,k)
    ratio=2*(slope.inv() if isinstance(slope,S) else 1/slope)
    return [k*ratio,*scaled(s[4:],k*ratio),*scaled(plus(cscaled,scaled(a,k)),ratio)]


def controls():
    # Known independent signed age roots for two affine axes and a fold.
    s=[0,-A(4),0,0,0,0,0]
    v=evaluate(s,zero)
    assert v[4][0].contains(1) and v[4][1].contains(2)
    assert all(x.contains(k) for x,k in zip(evaluate(initial(),zero)[1],scaled(N,-1/A(2).sqrt())))
    assert evaluate(initial(),zero)[3].contains(-one/500)
    solver.known()
    print("Exact ages 1,2 for U=3,D=4, finite scaled limiting rows at a unit-age fold, initial energy and harmonic enclosure passed.")


def certify(args):
    st=initial();k=zero;h=one/args.divisor
    range_g=None
    rate_low=A(1)
    for i in range(args.divisor):
        st,box,_,_=solver.validated_step(rhs,k,st,h,args.order,pad_floor=A(".01"))
        slab=k.union(k+h)
        g,c,a,e,ages,identity=evaluate(box,slab)
        assert g<0 and all(d>0 for d in ages) and box[1]<0 and 3+box[4]>1
        rate=2*dot(box[4:],c)/g
        assert rate>0 and identity.contains(0)
        rate_low=min(rate_low,rate.lower())
        range_g=g if range_g is None else range_g.union(g)
        k+=h
    g,c,a,e,ages,identity=evaluate(st,one)
    assert e>0 and identity.contains(0)
    return dict(release=[solver.bounds(s) for s in st],release_ball=[v.str(52) for v in st], initial_E_A=solver.bounds(e),release_ages=[solver.bounds(d) for d in ages],
                speed_projection=solver.bounds(3+st[4]),fold_discriminant_rate=solver.bounds(range_g),energy_gradient_lower=solver.bounds(rate_low),
                final_relative_speed=solver.bounds(dot(initial()[4:],initial()[4:]).sqrt()))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--controls",action="store_true")
    p.add_argument("--divisor",type=int,default=64)
    p.add_argument("--order",type=int,default=9)
    p.add_argument("--out",type=Path)
    args=p.parse_args();ctx.prec=192;ctx.cap=args.order+2
    if args.controls:controls()
    else:
        r=certify(args)
        with args.out.open("x") as f:json.dump(r,f,indent=2)
        print(json.dumps(r))
