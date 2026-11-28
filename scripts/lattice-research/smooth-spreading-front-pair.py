"""Release of an edge-midpoint lattice member between two freely diverging affine leaders."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

U = 2.0
D0 = 5.723334922321559
HALF_EDGE = 2.0


def rays(t, z, spread, side):
    D, y = z[:2]
    lateral = side * (HALF_EDGE + spread*t) - y
    v = side * spread
    alpha = U*U + v*v - 1
    B = U*D + v*lateral
    delta = B*B - alpha*(D*D + lateral*lateral)
    if B <= 0:
        raise ValueError("Receiver left the downstream sector")
    # The accepted trajectory stops at a strictly positive relative cone margin.
    # Values outside can occur only at rejected numerical stages or beyond a stop.
    h = math.sqrt(max(delta, (B*1e-7)**2))
    short = (D*D + lateral*lateral)/(B+h)
    long = (B+h)/alpha
    return lateral, v, alpha, B, delta, h, short, long


def acceleration(t,z,spread,mode,kick=False):
    D,y=z[:2];ax=ay=0.0
    for side in (-1,1):
        # Once x_rear(t)>t, no signal from s<=0 can reach the receiver.
        pieces=[(spread,None)]
        if kick and t<=D:
            pieces=[(0.,True),(spread,False)]
        count=0
        for speed,old in pieces:
            gap,v,alpha,B,delta,h,short,long=rays(t,z,speed,side)
            for sign,d in ((-1,short),(1,long)):
                if old is True and d<=t or old is False and d>t:continue
                count+=1
                if mode=='vector':
                    weight=d/(h*(1+d*d)**1.5)
                    ax-=(U*d-D)*weight
                    ay-=(v*d-gap)*weight
                else:
                    # Gradient of G(long)-G(short) with respect to source−receiver.
                    weight=-sign*d/(alpha*(1+d*d)**1.5)
                    ax+=weight*(U+sign*(B*U-alpha*D)/h)
                    ay+=weight*(v+sign*(B*v-alpha*gap)/h)
        if kick and count!=2:raise ArithmeticError('Unresolved source-history join')
    return -ax,ay


def control():
    # Moving neither front changes the established edge-midpoint equilibrium.
    for mode in ('vector','potential'):
        a=acceleration(0,[D0,0],0,mode)
        assert math.hypot(*a)<2e-15
    # Closed form ages for the off-axis 5−12−13 cone chord under tilted velocity.
    side=1; v=.125; d=13.; D=U*d-5; y=HALF_EDGE-(v*d-12)
    got=rays(0,[D,y],v,side)
    assert min(abs(q-d) for q in got[-2:])<1e-12
    for age in got[-2:]:
        assert abs(math.hypot(U*age-D,v*age-(HALF_EDGE-y))-age)<1e-12
    for t,z in [(0,[D0+.11,.03]),(27,[6.82,-.14]),(110,[10.,.26])]:
        assert np.max(np.abs(np.subtract(acceleration(t,z,.011,'vector'),acceleration(t,z,.011,'potential'))))<9e-16
    for t in (0,2,3.2,5,6,15):
        steady=acceleration(t,[D0,.04],0.,'vector')
        prepared=acceleration(t,[D0,.04],0.,'vector',True)
        assert np.max(np.abs(np.subtract(steady,prepared)))<1e-15
    first,admitted=static_energy(0.,0.)
    assert admitted and abs(first+0.4298348425881469)<1e-12
    assert not static_energy(0.,.5)[1]
    # An old-source fold just before its signal from t=0 could arrive remains
    # physical even while the tilted extrapolation still has distinct roots.
    d=5.75;y=d/math.sqrt(3)-2;old=cone_checks(1.8,[d,y],.01,True)
    item=min(old,key=lambda row:row['margin'])
    assert item['piece']=='pre' and item['eligible'] and abs(item['margin'])<1e-14
    print('Static edge-midpoint equilibrium, tilted integer cone chord, and independently differentiated potential passed.')


def cone_checks(t,z,spread,kick):
    # Before x_rear(t)>t, both affine extensions can supply emissions. Monitor
    # both, even if a particular quadratic vertex falls outside its physical
    # history portion. Label such a stop as preparation-boundary uncertainty.
    pieces=[('post',spread)]
    if kick and t<=z[0]:pieces.append(('pre',0.))
    checks=[]
    for side in (-1,1):
        for piece,v in pieces:
            row=rays(t,z,v,side)
            vertex=row[3]/row[2]
            active=not kick or (vertex>=t if piece=='pre' else vertex<=t)
            checks.append(dict(side=side,piece=piece,margin=float(row[4]/row[3]**2),age=float(vertex),eligible=bool(active)))
    return checks


def run(spread,offset,duration,mode,tol,kick=False,lateral=0.,cone_guard=1e-6):
    def field(t,z):
        return (z[2],z[3],*acceleration(t,z,spread,mode,kick))

    def margin(t,z):
        return min(row['margin'] for row in cone_checks(t,z,spread,kick))-cone_guard

    def isolation(t,z):
        return min(z[0],(U-z[2])-1)-1.e-5

    for event in (margin,isolation):
        event.terminal=True
        event.direction=-1
    result=solve_ivp(field,(0,duration),[D0,offset,0.,lateral],method='DOP853',rtol=tol,
                     atol=tol*1e-3,events=[margin,isolation],dense_output=True)
    if len(result.t)<2:raise ArithmeticError(result.message)
    end=result.t[-1]
    times=np.unique(np.r_[0.,result.t,np.geomspace(.01,end,2000)])
    samples=result.sol(times).T
    marginmin=min(margin(t,z)+cone_guard for t,z in zip(times,samples))
    isolationmin=min(isolation(t,z)+1e-5 for t,z in zip(times,samples))
    cols=[]
    for t in list(np.geomspace(1.,duration,int(math.log2(duration))+1))+[end]:
        if t>end:break
        D,y,p,w=map(float,result.sol(t))
        a=HALF_EDGE+spread*t
        cols.append(dict(t=t,D=D,y=y,p=p,w=w,half=a,distances=[math.hypot(D,y-s*a) for s in (-1,1)],
                         cones=[rays(t,[D,y],spread,s)[4]/rays(t,[D,y],spread,s)[3]**2 for s in (-1,1)]))
    if not cols or cols[-1]['t']!=end:
        D,y,p,w=map(float,result.y[:,-1]);a=HALF_EDGE+spread*end
        cols.append(dict(t=end,D=D,y=y,p=p,w=w,half=a,distances=[math.hypot(D,y-s*a) for s in (-1,1)],
                         cones=[rays(end,[D,y],spread,s)[4]/rays(end,[D,y],spread,s)[3]**2 for s in (-1,1)]))
    if result.status==0:status='finished'
    elif result.status<0:status='numerical stop'
    else:status='cone guard' if len(result.t_events[0]) else 'isolation guard'
    closest=min(cone_checks(end,result.y[:,-1],spread,kick),key=lambda row:row['margin'])
    if status=='cone guard' and not closest['eligible']:status='inactive-extension guard'
    return dict(terminal_cone=closest,spread=spread,offset=offset,lateral_velocity=lateral,mode=mode,preparation="kick" if kick else "affine",tol=tol,end=end,
                status=status,detail=result.message,
                nsteps=len(result.t)-1,minimum_sampled_cone=marginmin,minimum_sampled_isolation=isolationmin,sample=cols)


def static_energy(offset,lateral):
    from flint import arb as A
    # The stored central lag is within 1e-14 of the isolated static minimum.
    D=A(str(D0))+A(0,A('1e-14'));y=A(str(offset));v=A(str(lateral))
    E=v*v/2
    for side in (-1,1):
        r=y-side*2;h=(D*D-3*r*r).sqrt()
        E+=1/(1+((2*D+h)/3)**2).sqrt()-1/(1+((2*D-h)/3)**2).sqrt()
    e=A(3)**(A(2)/3);d=(e*(1+e)).sqrt()
    single=1/(1+d*d).sqrt()-1/(1+d*d/9).sqrt()
    return float(E.mid()),bool(E<single)


def screen(args):
    offsets=(0.,.50,1.) if args.stress else (0.,.04,.15,.30,.50,.75,1.)
    velocities=(-1.,-.75,-.5,.5,.75,1.) if args.stress else (-.35,-.25,-.18,-.10,0.,.10,.18,.25,.35)
    cases=[]
    for y in offsets:
        for v in velocities:
            if y==0 and v<0:continue
            E,qualified=static_energy(y,v)
            try:
                r=run(args.spread,y,args.end,args.mode,args.tol,True,v,args.cone_guard)
                q=r['sample'][-1]
                item=dict(status=r['status'],t=r['end'],D=q['D'],Y=q['y']/q['half'],P=q['p']/args.spread,
                          V=q['w']/args.spread,nearest=min(q['distances']),cone=r['minimum_sampled_cone'],terminal_cone=r['terminal_cone'])
            except (ArithmeticError,ValueError) as exc:
                item=dict(status='numerical stop',detail=str(exc))
            cases.append(dict(y=y,v=v,E=E,original_well_certified=qualified,**item))
        print('offset completed',y,'cases',len(cases),flush=True)
    rec=dict(spread=args.spread,end=args.end,tol=args.tol,mode=args.mode,cone_guard=args.cone_guard,cases=cases)
    if args.out:args.out.write_text(json.dumps(rec,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--spread',type=float,default=.01);p.add_argument('--offset',type=float,default=0.)
    p.add_argument('--grid',action='store_true');p.add_argument('--stress',action='store_true');p.add_argument('--lateral',type=float,default=0.);p.add_argument('--cone-guard',type=float,default=1e-6);p.add_argument('--kick',action='store_true');p.add_argument('--end',type=float,default=2**22);p.add_argument('--tol',type=float,default=2e-10)
    p.add_argument('--mode',choices=['vector','potential'],default='vector');p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:control()
    elif a.grid:screen(a)
    else:
        rec=run(a.spread,a.offset,a.end,a.mode,a.tol,a.kick,a.lateral,a.cone_guard)
        print(json.dumps({k:v for k,v in rec.items() if k!='sample'}),rec['sample'][-1],flush=True)
        if a.out:a.out.write_text(json.dumps(rec,indent=2)+'\n')
