"""Arb enclosure for the oblique two-passage preparation. Time and ray ages are physical."""
import argparse
import json
from pathlib import Path
import runpy

from flint import arb as A, arb_series as Series, ctx

axial=runpy.run_path(str(Path(__file__).with_name('smooth-collinear-triad-two-passages.py')))
iv=axial['iv']; inv=axial['inverse']; f=axial['f']; F=axial['F']; bounds=iv.bounds
U,W,V,T=A(5)/2,A(15)/4,A(29)/8,A(3)
S=W-U
ONE,ZERO=A(1),A(0)
SIGNS=(-1,1)


def ball(x):return A(0,x)
def mul(a,z):return [a*v for v in z]
def small(a,b):return max(abs(a).upper(),abs(b).upper())
def sq(x):return iv.square(x)
def sqrt(x):return x.sqrt()


def coast(u,D,Y):
    """Lag and transverse acceleration for an opposite coasting emitter."""
    alpha=u*u-1
    h=sqrt(sq(D)-alpha*sq(Y))
    z=u*D+h
    ds=(sq(D)+sq(Y))*inv(z);dl=z*inv(alpha)
    k=inv(h)
    ws=f(ds)*k;wl=f(dl)*k
    return (u*ds-D)*ws+(u*dl-D)*wl,-Y*(ws+wl),(ds,dl)


def ray(frame,p,w,d,P,delta_y,ws,sign,charge):
    ny=delta_y*inv(d);nx=sign*sqrt(1-sq(ny))
    den=1-nx*(frame-P)-ny*ws
    invden=inv(den)
    dd=(nx*(P-p)+ny*(w-ws))*invden
    factor=-sign*charge*f(d)*invden
    return dd,1-dd,-nx*factor,ny*factor


def before(z,clocks):
    t,D,p,Y,w=z[:5];extra=[];a=0;b=0
    for k,(j,sign) in enumerate(axial['ROWS']):
        d,Q,P=z[5+3*k:8+3*k]
        dd,rate,aa,bb=ray(W,p,w,d,P,Y,0,sign,1 if j==0 else -1)
        ee=t-d
        src=F(W,Q) if j==0 and clocks[sign] else (F(U,Q-S*ee) if j==1 and not clocks[sign] else 0)
        extra.extend([dd,P*rate,src*rate])
        a+=aa;b+=bb
    return [ONE,p,a,w,b,*extra]


def old(z):
    t,D,p,Y,w=z[:5];a,b,_=coast(U,D,Y);a=-a;b=-b;extra=[]
    for k,sign in enumerate(SIGNS):
        d,Q,P=z[5+3*k:8+3*k]
        dd,rate,aa,bb=ray(U,p,w,d,P,Y,0,sign,-1)
        extra.extend([dd,P*rate,F(U,Q)*rate]);a+=aa;b+=bb
    return [ONE,p,a,w,b,*extra]


def after(z):
    t,D,p,Y,w=z[:5];a,b,_=coast(W,D,Y);extra=[]
    for k,sign in enumerate(SIGNS):
        d,Q,P,Z,ws=z[5+5*k:10+5*k]
        dd,rate,aa,bb=ray(W,p,w,d,P,Y-Z,ws,sign,1)
        aq,az,_=coast(W,Q,Z)
        extra.extend([dd,P*rate,aq*rate,ws*rate,az*rate]);a+=aa;b+=bb
    return [ONE,p,a,w,b,*extra]


def chart(D,P,eps,orientation,h):
    # Secant velocities remain in these boxes if accelerations have magnitude
    # below 8 out to h on the receiver and 4h on the young emitter.
    pr,wr,ps,ws=(W-V,eps,P,ZERO) if orientation<0 else (P,ZERO,W-V,eps)
    vr=(W-pr+ball(4*h),wr+ball(4*h))
    vs=(W-ps+ball(16*h),ws+ball(16*h) if orientation>0 else ZERO)
    dx,dy=vr[0]-vs[0],vr[1]-vs[1]
    alpha=sq(vs[0])+sq(vs[1])-1
    beta=orientation*(vs[0]*dx+vs[1]*dy)
    gamma=sq(dx)+sq(dy)
    discr=sq(beta)-alpha*gamma
    assert alpha>0 and beta<0 and discr>0
    top=-beta+sqrt(discr)
    lambdas=[gamma/top,top/alpha]
    assert lambdas[0]>0 and lambdas[0]<lambdas[1] and lambdas[1]<(3 if orientation<0 else 1)
    u=ZERO.union(h)*orientation
    dr=D+pr*u+ball(4*h*h);yr=wr*u+ball(4*h*h)
    aa,bb,ages=coast(W,dr,yr)
    assert T-h-ages[1]>0
    source=[]
    for sign,lam in zip(SIGNS,lambdas):
        nx=orientation*dx/lam+vs[0];ny=orientation*dy/lam+vs[1]
        den=1-nx*(W-ps+ball(32*h))-ny*(ws+ball(32*h))
        assert sign*nx>0 and -sign*den>1 and abs(ny)<A('.25')
        fac=-sign*f(lam*ZERO.union(h))/den # same-polarity young source
        aa-=nx*fac;bb+=ny*fac
        segh=orientation*h-lam*h
        us=ZERO.union(segh)
        field=coast(W,D+ps*us+ball(64*h*h),ws*us+ball(64*h*h))
        aq,az=field[:2]
        assert small(aq,az)<8 and T-4*h-field[2][1]>0
        Q=D+ps*segh+aq*sq(segh)/2; pp=ps+aq*segh
        Z=ws*segh+az*sq(segh)/2; ww=ws+az*segh
        if orientation<0: Z=ZERO; ww=ZERO
        source.append([lam*h,Q,pp,Z,ww])
    assert small(aa,bb)<8
    signed=orientation*h
    r=D+pr*signed+aa*sq(h)/2;y=wr*signed+bb*sq(h)/2
    state=[T+signed,r,pr+aa*signed,y,wr+bb*signed]
    if orientation<0:
        state.extend(v for row in source for v in row[:3])
        ages=coast(W,r,y)[2]
        for d in ages:state.extend([d,ZERO,ZERO])
    else:state.extend(v for row in source for v in row)
    return state,lambdas


def advance(field,state,duration,steps,order,check=None):
    h=duration/steps
    for i in range(steps):
        state,box,_,_=iv.validated_step(lambda t,z:field(z),ZERO,state,h,order,pad_floor=A('.00001'))
        if check:check(box)
    return state


def clocks_forward(frame,p,w,d,P,Y,ws,sign):
    ny=Y/d;nx=sign*sqrt(1-sq(ny))
    assert -sign*(1-nx*(frame-p)-ny*w)>0 and -sign*(1-nx*(frame-P)-ny*ws)>0


def check_before(z):
    assert W-z[2]>2 and abs(z[4])<1
    for k in range(4):
        d,Q,P=z[5+3*k:8+3*k]
        assert d>0 and W-P>2 and abs(z[3]/d)<A('.65')
        clocks_forward(W,z[2],z[4],d,P,z[3],ZERO,SIGNS[k%2])


def check_after(z):
    t,D,p,Y,w=z[:5]
    assert W-p>2 and abs(w)<1
    for k in range(2):
        d,Q,P,Z,ws=z[5+5*k:10+5*k]
        assert d>0 and W-P>2 and abs(ws)<1 and abs((Y-Z)/d)<A('.86')
        clocks_forward(W,p,w,d,P,Y-Z,ws,SIGNS[k])
    assert D>0 and sq(D)-(W*W-1)*sq(Y)>0


def check_old(z,angle_limit):
    assert U-z[2]>2 and abs(z[4])<1 and z[1]>0 and sq(z[1])-(U*U-1)*sq(z[3])>0
    for k in range(2):
        d,Q,P=z[5+3*k:8+3*k]
        # On the ancient positive-energy A,B branch the axial emitter B
        # has speed at least W, including earlier emission times.
        assert d>0 and U-P>2 and abs(z[3]/d)<angle_limit, (z[0],z[3]/d)
        clocks_forward(U,z[2],z[4],d,P,z[3],ZERO,SIGNS[k])


def start(args,orientation):
    D,P=axial['contact'](args)
    return D,P,*chart(D,P,A(args.transverse),orientation,A(1)/2**args.birth_bits)


def near(args,orientation):
    D,P,z,lambdas=start(args,orientation)
    h=A(1)/2**args.birth_bits
    checker=check_before if orientation<0 else check_after
    rhs=(lambda z:before(z,{1:True,-1:True})) if orientation<0 else after
    for _ in range(args.birth_bits-3):
        z=advance(rhs,z,orientation*h,args.local_steps,args.order,checker);h*=2
    print('near',orientation,[bounds(v) for v in z[:5]],flush=True)
    return z


def bridge(args):
    state=near(args,-1)
    clocks={-1:True,1:True}
    for sign in (1,-1):
        idx=5+3*(sign==1)
        initial=state[0]-state[idx]
        assert initial>0
        def field(z):
            rate=before(z,clocks)
            return mul(-initial*inv(1-rate[idx]),rate)
        state=advance(field,state,ONE,args.bridge_steps,args.order,check_before)
        for k,(j,ss) in enumerate(axial['ROWS']):
            if ss!=sign:continue
            ix=5+3*k
            assert (state[0]-state[ix]).contains(0) and state[ix+1].contains(0)
            assert state[ix+2].contains(S if j==0 else 0)
            state[ix:ix+3]=[state[0],ZERO,S if j==0 else ZERO]
        clocks[sign]=False
        print('emission join',sign,[bounds(v) for v in state[:5]],flush=True)
    t,D,p,Y,w=state[:5]
    z=[t,D-S*t,p-S,Y,w]
    for k in (2,3):
        d,Q,P=state[5+3*k:8+3*k];z.extend([d,Q-S*(t-d),P-S])
    return z


def controls(args):
    # Rotation-free cone R=4 and constant emission at U=3.
    a,b,ages=coast(A(3),A(4),ZERO)
    assert a.overlaps(F(A(3),A(4))) and b.contains(0) and ages[0].contains(1) and ages[1].contains(2)
    # A general integer Pythagorean ray, n=(3/5,4/5), v_e=(3,1/4), v_r=(2,-1/8).
    dd,rate,aa,bb=ray(A(3),A(1),-A(1)/8,A(5),ZERO,A(4),A(1)/4,1,1)
    assert dd.contains(A(9)/10) and rate.contains(A(1)/10)
    assert aa.overlaps(-3/(26*A(26).sqrt())) and bb.overlaps(4/(26*A(26).sqrt()))
    iv.known()
    D,P=axial['contact'](args)
    for side in (-1,1):
        state,lam=chart(D,P,ZERO,side,A(1)/2**args.birth_bits)
        sourcevel=W-P if side<0 else V
        rel=V-W+P
        assert lam[0].contains(rel/(sourcevel+1)) and lam[1].contains(rel/(sourcevel-1))
        assert state[3].contains(0) and state[4].contains(0)
    print('Exact axial ages/acceleration, independent inclined-vector cone derivative and both coincidence limits passed.')


def run(args):
    if args.branch=='bridge':z=bridge(args)
    elif args.branch=='past':
        z=bridge(args)
        wider=A(args.transverse)>A(1)/32
        angle_limit=A('.9625') if wider else A('.65')
        for end,step in [(8,1/64),(24,1/32),(64,1/16),(200,1/8),(512,1/2),(2048,1),(8192,4),(32768,16),(131072,64)]:
            if end>args.end:break
            if wider and end==8:step=1/512
            n=int(np_ceil((float(z[0].mid())+end)/step))
            z=advance(old,z,-A(end)-z[0],n,args.order,lambda box:check_old(box,angle_limit))
            print('past',end,[bounds(v) for v in z[:5]],flush=True)
    else:
        z=near(args,1)
        for end,step in [(8,1/64),(24,1/64),(50,1/32),(64,1/32),(72,1/32),(80,1/32),(90,1/32),(100,1/32),(200,1/16)]:
            if end>args.end:break
            n=int(np_ceil((end+3-float(z[0].mid()))/step))
            z=advance(after,z,A(end)+T-z[0],n,args.order,check_after)
            print('future',end,[bounds(v) for v in z[:5]],flush=True)
    record=dict(transverse=args.transverse,branch=args.branch,order=args.order,state=[bounds(v) for v in z],
                state_balls=[v.str(70)for v in z])
    if args.out:args.out.write_text(json.dumps(record,indent=2)+'\n')


if __name__=='__main__':
    from math import ceil as np_ceil
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--transverse',default='0.015625');p.add_argument('--branch',choices=['bridge','past','future'])
    p.add_argument('--end',type=float,default=8192);p.add_argument('--order',type=int,default=12)
    p.add_argument('--birth-bits',type=int,default=36);p.add_argument('--local-steps',type=int,default=12)
    p.add_argument('--bridge-steps',type=int,default=160);p.add_argument('--out',type=Path)
    args=p.parse_args();ctx.prec=256;ctx.cap=args.order+3
    if args.controls:controls(args)
    else:run(args)
