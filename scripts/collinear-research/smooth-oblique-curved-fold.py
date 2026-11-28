"""Ordinary approach and local minimum of the squared cone residual for the 1/16 encounter."""
import argparse
import json
from pathlib import Path
import runpy

from flint import arb as A, ctx

far=runpy.run_path(str(Path(__file__).with_name('smooth-oblique-capture-far-cone.py')))
c=far['core'];W,V,T=c['W'],c['V'],c['T'];Z=A(0);ONE=A(1);sq=c['sq'];inv=c['inv'];bounds=c['bounds']
alpha=W*W-1


def shell(eps,args):
    D0,_=c['axial']['contact'](args)
    E=c['axial']['potential'](W,D0)+(sq(W-V)+sq(eps))/2
    assert c['axial']['potential'](W,A(3))>E and c['axial']['potential'](W,A(9))>E
    for Q in far['cells'](A(3),A(9),384):
        P=far['potential'](Q,ONE)
        assert P is None or P>E
    # E<0 and monotonicity in |Y| confine 3<Q<9, |Y|<1.
    acc=Z;speed=Z
    for Q in far['cells'](A(3),A(9),128):
        for Y in far['cells'](-ONE,ONE,64):
            P=far['potential'](Q,Y)
            if P is None or P.lower()>E.upper():continue
            aq,ay,_=c['coast'](W,Q,Y)
            acc=max(acc,(sq(aq)+sq(ay)).sqrt().upper())
            speed=max(speed,max(Z,2*(E.upper()-P.lower())).sqrt().upper())
    assert acc<A('.2') and speed<A('.3')
    return E,acc,speed


def rays(z):
    t,D,p,Y,w=z[:5]
    for k,sign in enumerate(c['SIGNS']):
        d,Q,P,Zs,ws=z[5+5*k:10+5*k]
        nx=W+(Q-D)*inv(d);ny=(Y-Zs)*inv(d)
        J=1-nx*(W-P)-ny*ws
        R=1-nx*(W-p)-ny*w
        yield sign,d,Q,P,Zs,ws,nx,ny,J,R


def field(z):
    _,D,p,Y,w=z[:5];adt,ay,_=c['coast'](W,D,Y);extra=[]
    for sign,d,Q,P,Zs,ws,nx,ny,J,R in rays(z):
        dd=(nx*(P-p)+ny*(w-ws))*inv(J)
        ds=1-dd;aq,az,_=c['coast'](W,Q,Zs)
        mag=-sign*c['f'](d)*inv(J)
        adt-=nx*mag;ay+=ny*mag
        extra.extend([dd,P*ds,aq*ds,ws*ds,az*ds])
    return [ONE,p,adt,w,ay,*extra]


def inspect(z,acc,speed):
    t,D,p,Y,w=z[:5]
    assert W-p>1 and D>0 and sq(D)-alpha*sq(Y)>0
    dmax=(D-3)/(W-1)
    # Any two potential roots delimit an interval with |r_x|<=dmax:
    # emitter x increases strictly, and both endpoint chords have age <=dmax.
    chord=(sq(dmax)+sq(abs(Y)+1)).sqrt()
    assert sq(W-speed)-1-chord*acc>0
    for sign,d,Q,P,Zs,ws,nx,ny,J,R in rays(z):
        assert d>0 and -sign*J>0 and t-d>T and (sq(nx)+sq(ny)).contains(1)


def controls():
    # An inclined Pythagorean ray with exact squared-cone and clock derivatives.
    # r = (3,4), d=5, v_e=(3,1/4), v_r=(2,-1/8).
    z=[A(7),A(6),W-2,A(4),-A(1)/8,A(5),A(9)-5*W,W-3,Z,A(1)/4]*1
    z+=z[5:]
    for _,d,Q,P,Zs,ws,nx,ny,J,R in rays(z):
        assert (5*nx).contains(3) and (5*ny).contains(4) and J.contains(-1) and (10*R).contains(-1)
    print('Cartesian cone chord and independent source/receiver derivative controls passed.')


def run(args):
    eps=A(args.transverse)
    E,acc,speed=shell(eps,args)
    print('global source acceleration and speed',bounds(acc),bounds(speed),flush=True)
    if args.resume_section:
        previous=json.loads(args.resume_section.read_text())
        assert previous['transverse']==args.transverse
        z=[A(v) for v in previous['state_balls']]
        inspect(z,acc,speed)
    else:
        z=c['near'](args,1)
        z=c['advance'](c['after'],z,A(20)-z[0],2048,args.order,c['check_after'])
    for end,h in [(22,1/64),(26,1/64),(29,1/128),(30.5,1/128),
                  (31,1/256),(31.15,1/512),(31.18,1/1024),(31.1875,1/4096),
                  (31.189,1/16384),(31.1895,1/32768),(31.1899,1/131072),
                  (31.18997,1/524288),(31.189982,1/4194304),
                  (31.1899832,1/33554432),(31.1899834,1/268435456)]:
        if end>args.end:break
        if end<=float(z[0].mid())+1e-11:continue
        size=(A(str(end))-z[0])
        n=__import__('math').ceil(float(size.mid())/h)
        z=c['advance'](field,z,size,n,args.order,lambda zz:inspect(zz,acc,speed))
        print('arc',end,[bounds(v) for v in z[:5]],'ages',[bounds(z[j])for j in (5,10)],flush=True)
    rec=dict(energy=bounds(E),global_source_acceleration=bounds(acc),global_source_speed_excursion=bounds(speed),
             state=[bounds(v) for v in z],state_balls=[v.str(80)for v in z],transverse=args.transverse)
    if args.out:args.out.write_text(json.dumps(rec,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--controls',action='store_true')
    parser.add_argument('--transverse',default='0.0625');parser.add_argument('--end',type=float,default=31.1899)
    parser.add_argument('--order',type=int,default=16);parser.add_argument('--birth-bits',type=int,default=54)
    parser.add_argument('--local-steps',type=int,default=12);parser.add_argument('--out',type=Path)
    parser.add_argument('--resume-section',type=Path)
    args=parser.parse_args();ctx.prec=240;ctx.cap=args.order+3
    if args.controls:controls()
    else:run(args)
