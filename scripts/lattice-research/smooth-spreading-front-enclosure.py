"""Validated expanding coordinates for a free midpoint member behind diverging affine sites."""
import argparse
import json
import math
from pathlib import Path
import runpy

from flint import arb as A, arb_series as Series, ctx

ROOT=Path(__file__).resolve().parents[2]
iv=runpy.run_path(str(ROOT/'reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-skew-prefix.py'))
U=A(2);ONE=A(1);ZERO=A(0)
sq=iv['square'];bounds=iv['bounds']


def inv(x):return x.inv() if isinstance(x,Series) else 1/x


def age_rows(Q,Y,l,w,side):
    v=side*w
    lat=side-Y
    alpha=3+w*w
    b=U*Q+v*lat
    # The coefficient of Q² is 1−w². This form avoids cancellation at large lag.
    h=((1-w*w)*sq(Q)+2*U*v*Q*lat-3*sq(lat)).sqrt()
    short=(sq(Q)+sq(lat))*inv(b+h);long=(b+h)/alpha
    ax=ay=ZERO
    for d in (short,long):
        T=sq(l)+sq(d)
        weight=d*inv(h)*inv(T)*inv(T.sqrt())
        ax+=weight*(U*d-Q)
        ay+=weight*(lat-v*d)
    return ax,ay,b,h,short,long


def acceleration(Q,Y,l,w,center=False):
    a,b,*_=age_rows(Q,Y,l,w,1)
    if center:return 2*a,ZERO
    c,d,*_=age_rows(Q,Y,l,w,-1)
    return a+c,b+d


def field(w,center):
    def rhs(t,z):
        l=(-t).exp()/2
        if center:
            Q,P=z;ax,_=acceleration(Q,ZERO,l,w,True)
            return [P-Q,l*ax/(w*w)]
        Q,Y,P,V=z
        ax,ay=acceleration(Q,Y,l,w)
        return [P-Q,V-Y,l*ax/(w*w),l*ay/(w*w)]
    return rhs


def equilibrium(bits):
    low=A('5.72');high=A('5.73')
    def acc(d):return acceleration(d/2,ZERO,ONE/2,ZERO,True)[0]
    assert acc(low)>0 and acc(high)<0
    for _ in range(bits-15):
        mid=(low+high)/2;value=acc(mid)
        if value>0:low=mid
        elif value<0:high=mid
        else:break
    return low.union(high)


def jacobian(Q,Y,l,w,center=False):
    """Spatial derivative of normalized acceleration, from the two-age potential."""
    size=1 if center else 2
    K=[[ZERO for j in range(size)] for i in range(size)]
    for side in ((1,) if center else (-1,1)):
        v=side*w;lat=side-Y;alpha=3+w*w
        _,_,_,h,ds,dl=age_rows(Q,Y,l,w,side)
        # u=grad(h), and grad²(h)=(A-u uᵀ)/h for the quadratic cone.
        u=(((1-w*w)*Q+2*v*lat)/h,(3*lat-2*v*Q)/h)
        second=((1-w*w,-2*v),(-2*v,-3))
        linear=(U,-v)
        for sign,age in ((-1,ds),(1,dl)):
            T=sq(l)+sq(age);B=1/(T*T.sqrt())
            g1=-age*B;g2=(2*sq(age)-sq(l))*B/T
            direction=[(linear[i]+sign*u[i])/alpha for i in range(size)]
            for i in range(size):
                for j in range(size):
                    K[i][j]-=(sign*g2*direction[i]*direction[j]
                               +g1*(second[i][j]-u[i]*u[j])/(alpha*h))
    return [[k*(2 if center else 1)*l/(w*w) for k in row] for row in K]


def weighted_growth(K,scales):
    # The symmetric part of the Jacobian in (q_i,p_i/c_i) has diagonal
    # blocks -I,0. Frobenius bounds the norm of its off-diagonal block.
    n=len(scales)
    norm2=ZERO
    for i in range(n):
        for j in range(n):
            item=(K[j][i]/scales[j]+(scales[i] if i==j else ZERO))/2
            norm2+=sq(item)
    return ((1+4*norm2).sqrt()-1)/2


def envelope(rhs,t,seed,h):
    span=ZERO.union(h);first=rhs(t,seed);floor=A('.00001')
    pads=[h*(abs(a).upper()*1.1+floor) for a in first]
    for _ in range(12):
        box=[a+A(0,r.upper()) for a,r in zip(seed,pads)]
        flow=rhs(t+span,box)
        if not all(a.is_finite() for a in flow):raise ArithmeticError('nonfinite Picard image')
        if all(b.contains_interior(a+span*d) for b,a,d in zip(box,seed,flow)):return box
        pads=[max(r,h*(abs(d).upper()*1.2+floor)) for r,d in zip(pads,flow)]
    raise ArithmeticError('unclosed Picard tube')


def weighted_step(rhs,t,point,radius,previous,h,order,w,center):
    n=len(point)//2;l=(-t).exp()/2;Y=ZERO if center else point[1]
    K=jacobian(point[0],Y,l,w,center)
    # Weights are arbitrary positive constants held fixed on this slab.
    scales=[A(max(.125,math.sqrt(max(.015625,float(-K[i][i].mid()))))) for i in range(n)]
    if previous is not None:
        radius*=max([ONE]+[a/b for a,b in zip(previous,scales)])
    weights=[ONE]*n+scales
    seed=[u+A(0,(radius*c).upper()) for u,c in zip(point,weights)]
    tube=envelope(rhs,t,seed,h)
    span=t+ZERO.union(h);lbox=(-span).exp()/2;Yb=ZERO if center else tube[1]
    Kbox=jacobian(tube[0],Yb,lbox,w,center)
    growth=weighted_growth(Kbox,scales)
    # Compare the exact solution from the midpoint with every incoming point
    # in the convex weighted ball using the one-sided spatial Lipschitz bound.
    coeffs=iv['coefficients'](rhs,t,point,order-1)
    remainder=iv['coefficients'](rhs,span,tube,order)
    local=[iv['polynomial'](a+[b[-1]],h) for a,b in zip(coeffs,remainder)]
    if not all(u.is_finite() for u in local):raise ArithmeticError('nonfinite Taylor enclosure')
    newpoint=[u.mid() for u in local]
    defect=sum((sq((u-v)/c) for u,v,c in zip(local,newpoint,weights)),ZERO).upper().sqrt()
    newradius=(radius*(growth*h).exp()+defect).upper()
    return newpoint,newradius,scales,tube,growth


def tail(record):
    w=A(record['spread']);center=A(record['offset'])==0;u=A(record['u']);l0=(-u).exp()/2
    state=[A(x) for x in record['section']]
    if center:Q,P=state;Y=V=ZERO
    else:Q,Y,P,V=state
    # q'=p-q puts q in the convex hull of its initial value and prior p's.
    pad=A('.00002');P_trial=P+A(0,pad);V_trial=ZERO if center else V+A(0,pad)
    Qbox=Q.union(P_trial);Ybox=Y.union(V_trial);lbox=ZERO.union(l0)
    ax,ay=acceleration(Qbox,Ybox,lbox,w,center)
    def integrated(v,g):
        # Enclose every finite or limiting impulse, including zero at the section.
        return v+ZERO.union(g*l0/(w*w))
    P_all=integrated(P,ax);V_all=integrated(V,ay)
    assert P_trial.contains_interior(P_all) and (center or V_trial.contains_interior(V_all))
    P_limit=P+ax*l0/(w*w);V_limit=V+ay*l0/(w*w)
    assert Qbox>0 and U-w*P_all>1
    if not center:assert V_limit<0
    min_delta=ONE
    for side in ((1,) if center else (-1,1)):
        _,_,b,h,ds,dl=age_rows(Qbox,Ybox,lbox,w,side)
        assert b>0 and h>0 and ds>0 and dl>ds
        min_delta=min(min_delta,(h/b).lower())
    return dict(Q_future=bounds(Qbox),Y_future=bounds(Ybox),lag_speed=bounds(w*P_all),
                lateral_speed=bounds(w*V_all),limit_lag_velocity=bounds(w*P_limit),
                limit_lateral_velocity=bounds(w*V_limit),limit_lag_per_half_width=bounds(P_limit),
                limit_lateral_per_half_width=bounds(V_limit),min_cone_h_over_b=bounds(min_delta))


def controls():
    iv['known']()
    # At zero spread specialize to a physical gap of 5, transverse gap 2.
    # The actual ages are (10 +/- sqrt(13))/3, with |J|=sqrt(13)/age.
    ax,ay,b,h,short,long=age_rows(A(5)/2,ZERO,ONE/2,ZERO,1)
    hh=A(13).sqrt();assert (2*h).overlaps(hh)
    refx=refy=ZERO
    for age in ((10-hh)/3,(10+hh)/3):
        fac=age/(hh*(1+age*age)**A('1.5'))
        refx+=(U*age-5)*fac;refy+=2*fac
    assert ax.overlaps(4*refx) and ay.overlaps(4*refy)
    q=equilibrium(100);assert q> A('5.72333492232155') and q<A('5.72333492232157')
    # With K=-diag(4,9) the weighted oscillator dissipates energy and the
    # logarithmic growth bound vanishes exactly.
    assert weighted_growth([[-A(4),ZERO],[ZERO,-A(9)]],[A(2),A(3)]).contains(0)
    # Independently differentiate the signed vector sum in an arbitrary direction.
    w=A('.01');Q=A('2.8');Y=A('.04');l=A('.31')
    K=jacobian(Q,Y,l,w)
    for j in (0,1):
        ax,ay=acceleration(Series([Q,int(j==0)],prec=2),Series([Y,int(j==1)],prec=2),l,w)
        assert (ax[1]*l/(w*w)).overlaps(K[0][j]) and (ay[1]*l/(w*w)).overlaps(K[1][j])
    # The constant normalized field p'= e^{-u}/2 sends p(0)=0 to p(∞)=1/2.
    assert (ONE/2*(ONE-(-A(3)).exp())+(-A(3)).exp()/2).contains(ONE/2)
    print('Exact two-age ray and scaled vector, harmonic Taylor flow, static midpoint root passed.')


def run(args):
    w=A(args.spread);offs=A(args.offset);center=offs==0
    q=equilibrium(args.bits)/2
    u0=ZERO;entry=None
    if args.kick:
        kick=runpy.run_path(str(Path(__file__).with_name('smooth-spreading-front-kick.py')))
        # Both complete preparations coincide with freely evolving rear histories
        # before the two front velocities are changed at release.
        old=kick['static_past'](2*q,offs)
        z,entry=kick['solve'](w,offs,2*q,globals())
        entry['prior']=old;u0=ONE/16
    else:z=[q,ZERO] if center else [q,offs/2,ZERO,ZERO]
    point=[u.mid() for u in z];radius=sum((sq(u-v) for u,v in zip(z,point)),ZERO).upper().sqrt()
    scales=[ONE]*(len(point)//2);t=u0;rhs=field(w,center);report=[];steps=0;minmargin=ONE;minvx=A(2)
    for target in range(1,args.end+1):
        n=max(args.divisor//2**((target-1)//2),16)
        nominal=ONE/n;h=nominal
        while t<target:
            h=min(h,A(target)-t)
            try:
                point,newradius,newscales,box,growth=weighted_step(rhs,t,point,radius,scales,h,args.order,w,center)
            except ArithmeticError:
                h=h/2
                if h<nominal/1024:raise
                continue
            radius=newradius;scales=newscales
            if center:Q,P=box;Y=V=ZERO
            else:Q,Y,P,V=box
            assert Q>0 and U-w*P>1
            minvx=min(minvx,(U-w*P).lower())
            for side in ((1,) if center else (-1,1)):
                _,_,b,delta,ds,dl=age_rows(Q,Y,(-t).exp()/2,w,side)
                assert b>0 and delta>0 and ds>0 and dl>ds
                minmargin=min(minmargin,(delta/b).lower())
            t+=h;steps+=1
            if steps%4==0 and h<nominal:h=min(2*h,nominal)
        weights=[ONE]*(len(point)//2)+scales
        z=[u+A(0,(radius*c).upper()) for u,c in zip(point,weights)]
        report.append(dict(u=target,state=[bounds(x) for x in z],radius=bounds(radius)))
        print('u',target,'state',report[-1]['state'],'steps',steps,flush=True)
    out=dict(offset=args.offset,spread=args.spread,order=args.order,divisor=args.divisor,
             u=args.end,steps=steps,min_normalized_cone=bounds(minmargin),min_vx=bounds(minvx),
             section=[x.str(90) for x in z],sections=report,preparation="kick" if args.kick else "affine",kick_entry=entry)
    if args.out:args.out.write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--spread',default='.01');p.add_argument('--offset',default='0')
    p.add_argument('--end',type=int,default=10);p.add_argument('--order',type=int,default=16)
    p.add_argument('--divisor',type=int,default=256);p.add_argument('--bits',type=int,default=512)
    p.add_argument('--kick',action='store_true');p.add_argument('--tail',type=Path);p.add_argument('--out',type=Path);args=p.parse_args();ctx.prec=args.bits;ctx.cap=args.order+3
    if args.controls:controls()
    elif args.tail:
        result=tail(json.loads(args.tail.read_text()))
        print(json.dumps(result,indent=2))
        if args.out:args.out.write_text(json.dumps(result,indent=2)+'\n')
    else:run(args)
