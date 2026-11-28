"""A local existence certificate for a transverse fold with an accelerating emitter."""
import argparse
import json
from pathlib import Path
import runpy

from flint import arb as A, arb_series as Series, ctx

arc=runpy.run_path(str(Path(__file__).with_name('smooth-oblique-curved-fold.py')))
c=arc['c'];W=c['W'];sq=c['sq'];bounds=c['bounds'];Z=A(0)


def minimum_bracket(width,curvature,rate):
    # Two zeros of a strictly convex C² function distance w apart enclose
    # a minimum of depth between min(F'')*w²/8 and max(F'')*w²/8.
    depth=curvature*sq(width)/8
    return depth,depth/rate


def controls():
    # F(t,s)=(s-3)^2+4(t-7): at t=6 the roots 1,5 enclose a depth 4.
    d,h=minimum_bracket(A(4),A(2),A(4))
    assert d.contains(4) and h.contains(1)
    # At a double affine cone with r=(3,4), v_e=(5/3,0), v_r=(2,0)
    # the independent derivatives of |r|²-d² are dF/ds=0, F_t=2, F_ss=32/9.
    assert (A(5)-3*A(5)/3).contains(0)
    assert (2*(3*A(2)-5)).contains(2)
    assert (9*2*(sq(A(5)/3)-1)).contains(32)
    # Add a genuinely curved source, a_e=(1/2,-1/4), keeping the same event.
    s=Series([0,1],prec=3)
    residual=(3-5*s/3-s*s/4)**2+(4+s*s/8)**2-(5-s)**2
    assert residual[0].contains(0) and residual[1].contains(0) and (18*residual[2]).contains(23)
    print('Exact convex minimum, elapsed-time bracket, and both affine and accelerated cone-curvature controls passed.')


def verify(record):
    z=[A(x) for x in record['state_balls']]
    acc=A(str(record['global_source_acceleration'][1]));speed=A(str(record['global_source_speed_excursion'][1]))
    t,D,p,Y,w=z[:5]
    short,Q,P,Zs,ws=z[5:10];long=z[10];gap=long-short
    assert gap>0
    # Local first-exit boxes scale with the actually enclosed separation.
    dsmax=3*gap.upper();dtmax=2*sq(gap.upper());vpad=gap.upper()/2
    ds=A(0,dsmax);dt=Z.union(dtmax)
    vr=(W-p+A(0,vpad),w+A(0,vpad))
    vs0=(W-P,ws); vs=tuple(v+A(0,acc*dsmax) for v in vs0)
    r0=(W*short-D+Q,Y-Zs)
    r=tuple(q+u*dt-v*ds+A(0,acc*sq(dsmax)/2) for q,u,v in zip(r0,vr,vs0))
    d=short+dt-ds
    qbox=Q+P*ds+A(0,acc*sq(dsmax)/2); ybox=Zs+ws*ds+A(0,acc*sq(dsmax)/2)
    aq,ay,_=c['coast'](W,qbox,ybox)
    curvature=2*(sq(vs[0])+sq(vs[1])-1+r[0]*aq-r[1]*ay)
    rate=2*(r[0]*vr[0]+r[1]*vr[1]-d)
    assert d>0 and curvature>0 and rate>0
    t_sigma=2*(vr[0]*vs[0]+vr[1]*vs[1]-1)/curvature
    depth,window=minimum_bracket(gap,curvature,rate)
    domain=gap.upper()+abs(t_sigma).upper()*window.upper()+(2*depth.upper()/curvature.lower()).sqrt()
    assert domain<dsmax and window.upper()<dtmax and t-short-dsmax>3
    coeff=4*sq(d)/(1+sq(d))**A('1.5')*(curvature.upper()/2).sqrt()/curvature.lower()
    # The independent coasting B pair retains its ordinary two roots.
    bb,by,_=c['coast'](W,D+(W-vr[0])*dt,Y+vr[1]*dt)
    total=(sq(bb)+sq(by)).sqrt()*window.upper()+2*coeff.upper()*depth.upper().sqrt()/rate.lower()
    assert total<vpad
    # The local minimum remains the only possible coalescence: any pair of
    # roots bounds |r_x| by the maximum possible age on that intervening arc.
    Dbox=D+(W-vr[0])*dt;Ybox=Y+vr[1]*dt;dmax=(Dbox-3)/(W-1)
    assert sq(W-speed)-1-(sq(dmax)+sq(abs(Ybox)+1)).sqrt()*acc>0
    # Certify the emitter's actual acceleration at the fold, in both axes.
    # The transition occurs between the roots. Equal depths on its two
    # sides bound the ratio of their distances by sqrt(max(Fss)/min(Fss)).
    ratio=(curvature.upper()/curvature.lower()).sqrt()
    fraction=1/(1+ratio)
    event_ds=-gap*fraction.union(1-fraction)+t_sigma*window
    emitter_q=Q+P*event_ds+A(0,acc*sq(abs(event_ds).upper())/2)
    emitter_y=Zs+ws*event_ds+A(0,acc*sq(abs(event_ds).upper())/2)
    eq,ey,_=c['coast'](W,emitter_q,emitter_y)
    assert not (eq.contains(0) and ey.contains(0))
    return dict(reception_time=bounds(t+window),emission_time=bounds(t-short+event_ds),
                age=bounds(short+window-event_ds),F_ss=bounds(curvature),F_t=bounds(rate),
                F_minimum_initial_depth=bounds(depth),last_ordinary_reception=bounds(t),
                velocity_change_upper=bounds(total),allowed_velocity_change=bounds(vpad),
                source_acceleration=[bounds(-eq),bounds(ey)])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--section',type=Path)
    p.add_argument('--out',type=Path);args=p.parse_args();ctx.prec=240
    if args.controls:controls()
    else:
        out=verify(json.loads(args.section.read_text()));print(json.dumps(out,indent=2))
        if args.out:args.out.write_text(json.dumps(out,indent=2)+'\n')
