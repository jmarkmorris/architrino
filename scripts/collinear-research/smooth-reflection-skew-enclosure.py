"""Interval evolution of a separated three-member capture with cylindrical angular momentum."""
import argparse
import importlib.util
import json
import math
from fractions import Fraction
from pathlib import Path
from flint import arb as A, arb_series as Series, ctx

root=Path(__file__).resolve().parents[2]
path=root/'reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-skew-prefix.py'
spec=importlib.util.spec_from_file_location('prefix',path)
iv=importlib.util.module_from_spec(spec);spec.loader.exec_module(iv)
ctx.prec=512
U=A(11)/5;L=A(9)/8
H0=A(15)/4;D0=A(7);R0=H0+D0;rho0=A(9)/4;p0=-A(1)/10;b0=A(0)

def rational(x):
    value=Fraction(x)
    return A(value.numerator)/value.denominator

def inv(x):return x.inv() if isinstance(x,Series) else 1/x

def g(d):return inv((1+d*d).sqrt())

def base(d):
    v=1+d*d
    return inv(v*v.sqrt())

def F(U,D):
    a=inv(U-1);b=inv(U+1)
    return D*(a*a*base(a*D)-b*b*base(b*D))

def prefix_state(norder=28,initial_time=A(0)):
    # Both source roots lie on the even leading-pair reflection before time zero.
    def pair(t,z):return [z[1],-F(U,z[0])]
    assert initial_time<=0
    state=[H0,A(0)];t=A(0);prior=-initial_time
    while t<prior:
        hh=min(A(1)/8 if t<16 else A(1)/2,prior-t)
        state,_,_,_=iv.validated_step(pair,t,state,hh,norder,pad_floor=A('.001'))
        t+=hh
    Hnow,forward_h=state;R=Hnow+D0
    step=A(1)/32 if prior<16 else A(1)/4
    ans=[];t=A(0)
    def phi(t,H):return (U*t+H-R)**2+rho0*rho0-t*t
    max_age=D0/(U-1)
    for _ in range(math.ceil(float(max_age/step))+2):
        end,b,coeff,_=iv.validated_step(pair,t,state,step,norder,pad_floor=A('.001'))
        left=phi(t,state[0]);right=phi(t+step,end[0])
        if (left>0 and right<0) or (left<0 and right>0):
            age=t.union(t+step)
            def values(d):return [iv.polynomial(z,d-t) for z in coeff]
            for _ in range(16):
                dm=age.mid();qm=values(dm)[0];q,h=values(age)
                deriv=2*(U*age+q-R)*(U+h)-2*age
                assert not deriv.contains(0)
                age=age.intersection(dm-phi(dm,qm)/deriv)
            q,h=values(age);ans.extend([U*age+q-R,-h])
            assert phi(age,q).contains(0) and age>0
            if len(ans)==4:break
        state=end;t+=step
    assert len(ans)==4
    return [Hnow,-forward_h,D0,p0,rho0,b0,*ans]

def details(s):
    H,h,D,p,r,b=s[:6]
    R=H+D
    discr=(R*R-(U*U-1)*r*r).sqrt()
    da=((R*R+r*r)*inv(U*R+discr),(U*R+discr)*inv(U*U-1))
    aw=[d*inv(discr)*base(d) for d in da]
    ax=sum(w*(U*d-R) for w,d in zip(aw,da));rad=sum(aw)
    extra=[];geo=[]
    for j,orient in enumerate((1,-1)):
        x,P=s[6+2*j:8+2*j];v=U-P
        d=(x*x+r*r).sqrt()
        J=d-v*x
        ageDen=inv(J)
        w=orient*d*ageDen*base(d)
        ax+=w*x;rad+=w
        xp=(d*(P-h-p)+v*r*b)*ageDen
        clock=(d-(U-h-p)*x-r*b)*ageDen
        Q=R+x-U*d
        extra.extend([xp,-F(U,Q)*clock])
        geo.append((d,orient*J*inv(d),Q,P))
    aH=-F(U,H)
    out=[h,aH,p,ax-aH,b,L*L*inv(r*r*r)-r*rad,*extra]
    return out,geo,da,discr

def field(t,s):return details(s)[0]

def bounds(v):return [math.nextafter(float(v.lower()),-math.inf),math.nextafter(float(v.upper()),math.inf)]

def diagnostic(s):
    H,h,D,p,r,b=s[:6];_,geo,da,delta=details(s)
    E=(p*p+b*b+L*L/(r*r))/2+g(geo[1][0])-g(geo[0][0])
    return dict(state=[bounds(v) for v in s],ages_B=[bounds(z[0]) for z in geo],
                transmitter_B=[bounds(z[1]) for z in geo],energy=bounds(E),ages_A=[bounds(z) for z in da],
                vx_C=bounds(U-h-p),vx_B=bounds(U-h),radial_speed=bounds(b),
                transverse_speed=bounds((b*b+L*L/(r*r)).sqrt()))

def controls():
    # Against two Cartesian affine source ages at U=2, lag 3 and radius 1.
    u=A(2);R=A(3);r=A(1);disc=A(6).sqrt()
    short=(R*R+r*r)/(u*R+disc);long=(u*R+disc)/(u*u-1)
    for d,sign in [(short,1),(long,-1)]:
        x=u*d-R
        assert (x*x+r*r-d*d).contains(0) and (d-u*x).overlaps(sign*disc)
    # First variations of both exact Cartesian clock invariants in the
    # independent rotating spatial trajectory, without fixing source ages.
    s=[A(x) for x in (5,0,4,0,1,0,-1,0,4,0)]
    s[1],s[3],s[5],s[7],s[9]=[A(1)/i for i in (12,6,5,8,7)]
    d,fields,_,_=details(s)
    jets=[Series([v,p],prec=2) for v,p in zip(s,d)]
    for j in range(2):
        x,P=jets[6+2*j:8+2*j];age=(x*x+jets[4]**2).sqrt()
        old=jets[0]+jets[2]+x-U*age
        assert (old[1]-P[0]*(1-age[1])).contains(0)
    iv.known()
    print('Affine Cartesian spherical arrivals, both curved-source clock derivatives, and prior Taylor/Picard analytic controls passed.')

def run(args):
    ctx.prec=args.bits;ctx.cap=max(70,args.order+3)
    s=prefix_state(max(32,args.order+8),rational(args.initial_time));direction=1 if args.branch=='future' else -1
    t=A(0);records={'0':diagnostic(s)};mins=[1e20]*6
    times=sorted(set([1,2,4,8,12,16,24,32,48,64,80,96,100,128,160,192,256,300,384,512,640,768,1024,1536,2048,4096,8192,16384,32768,65536,131072,args.end]))
    times=[x for x in times if x<=args.end]
    i=0
    for goal in times:
        while float(abs(t))<goal:
            factor=1
            if args.adaptive and abs(t)>=64:
                factor=2**(int(math.log2(float(abs(t))/64))+1)
            width=min(A(factor)/args.divisor,A(goal)-abs(t))
            if args.near_divisor and abs(t)<args.near_start:
                width=min(width,A(args.near_start)-abs(t))
            elif args.near_divisor and abs(t)<args.near_span:
                width=min(width,A(1)/args.near_divisor,A(args.near_span)-abs(t))
            for trial in range(14):
                h=direction*width
                try:
                    end,box,_,_=iv.validated_step(field,t,s,h,args.order,pad_floor=A('.001'))
                    break
                except (ArithmeticError,ValueError):
                    if trial==13:raise
                    width/=2
            s=end
            _,geo,da,discr=details(box);H,hb,D,p,r,b=box[:6]
            tests=[H,D,r,U-hb-p-1,discr,*[v[1] for v in geo]]
            if not all(x>0 for x in tests):raise ArithmeticError(('departure',i,[bounds(x) for x in tests]))
            assert all(v[2]>0 and U-v[3]>1 for v in geo)
            if i==0:mins=[1e20]*len(tests)
            mins=[min(m,float(v.lower())) for m,v in zip(mins,tests)]
            t+=h;i+=1
        rec=diagnostic(s);records[str(goal*direction)]=rec
        with args.out.open('w') as f:json.dump(dict(launch=dict(U=args.U,H=args.turn,initial_time=args.initial_time,D=args.gap,r=args.rho,p=args.lag_speed,b=args.radial_speed,L=args.angular),branch=args.branch,base_step=str(A(1)/args.divisor),adaptive=args.adaptive,degree=args.order,records=records,slab_lower=mins),f)
        print('t',goal*direction,'gap',bounds(s[2]),'E',rec['energy'],flush=True)
    return records

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--adaptive',action='store_true');p.add_argument('--branch',choices=['past','future']);p.add_argument('--end',type=int,default=64);p.add_argument('--divisor',type=int,default=16);p.add_argument('--bits',type=int,default=256);p.add_argument('--order',type=int,default=20);p.add_argument('--out',type=Path);p.add_argument('--initial-time',default='0');p.add_argument('--near-divisor',type=int,default=0);p.add_argument('--near-span',type=int,default=4);p.add_argument('--near-start',type=int,default=0);p.add_argument('--U',default='11/5');p.add_argument('--turn',default='15/4');p.add_argument('--gap',default='7')
    p.add_argument('--rho',default='9/4');p.add_argument('--lag-speed',default='-1/10');p.add_argument('--radial-speed',default='0');p.add_argument('--angular',default='9/8')
    a=p.parse_args()
    U,H0,D0,rho0,p0,b0,L=map(rational,(a.U,a.turn,a.gap,a.rho,a.lag_speed,a.radial_speed,a.angular));R0=H0+D0
    if a.controls:controls()
    else:
        if a.out.exists():raise FileExistsError(a.out)
        run(a)
