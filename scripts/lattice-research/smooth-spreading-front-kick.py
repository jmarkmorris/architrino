"""Initial arrival of the prepared front velocity changes at the free rear site."""
from pathlib import Path
import runpy

from flint import arb as A

ROOT=Path(__file__).resolve().parents[2]
iv=runpy.run_path(str(ROOT/'reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-skew-prefix.py'))
sq=iv['square'];ONE=A(1);ZERO=A(0)


def source(t,D,Y,w,side,old):
    v=ZERO if old else side*w
    lat=2*side+v*t-Y
    b=2*D+v*lat;alpha=3+v*v
    h=((1-v*v)*sq(D)+4*v*D*lat-3*sq(lat)).sqrt()
    return (v,lat,h,(sq(D)+sq(lat))/(b+h),(b+h)/alpha)


def contribution(D,src,which):
    v,lat,h=src[:3];d=src[3+which]
    T=1+sq(d);mag=d/(h*T*T.sqrt())
    return (2*d-D)*mag,(lat-v*d)*mag


def incoming_potential(D,Y):
    result=ZERO
    for side in (-1,1):
        _,_,_,d1,d2=source(ZERO,D,Y,ZERO,side,True)
        result+=1/(1+sq(d2)).sqrt()-1/(1+sq(d1)).sqrt()
    return result


def static_past(q,offset):
    # A strict barrier around the released point gives compatible, freely
    # oscillating prehistory with the two unsheared coasting source sites.
    energy=incoming_potential(q,offset);a=A('.20');b=A('.16')
    faces=[(q-a,q-a,-b,b),(q+a,q+a,-b,b),(q-a,q+a,-b,-b),(q-a,q+a,b,b)]
    smallest=None;cells=0
    while faces:
        x1,x2,y1,y2=faces.pop()
        value=incoming_potential(x1.union(x2),y1.union(y2))-energy
        if value>0:
            smallest=value.lower() if smallest is None else min(smallest,value.lower());cells+=1;continue
        assert max(x2-x1,y2-y1)>A('1e-8')
        if x2-x1>y2-y1:
            m=(x1+x2)/2;faces.extend([(x1,m,y1,y2),(m,x2,y1,y2)])
        else:
            m=(y1+y2)/2;faces.extend([(x1,x2,y1,m),(x1,x2,m,y2)])
    full=incoming_potential((q-a).union(q+a),(-b).union(b))
    speed=(2*(energy.upper()-full.lower())).sqrt()
    assert speed<1 and q-a>0 and (q-a)**2>3*(2+b)**2
    return dict(energy=iv['bounds'](energy),boundary_energy_margin=iv['bounds'](smallest),
                speed_upper=iv['bounds'](speed),boundary_cells=cells)


def active_sheets(t,D,Y,w,center):
    sources=[];uncertain=[]
    for side in ((1,) if center else (-1,1)):
        old=source(t,D,Y,w,side,True);new=source(t,D,Y,w,side,False)
        # Both quadratics have the same value at age t. Their shorter roots
        # lie below 4, their longer ones above 4. They therefore agree on
        # whether their short (or their long) root precedes the front kink.
        assert old[2]>0 and new[2]>0 and old[3]>0 and new[3]>0
        assert old[3]<4 and new[3]<4 and old[4]>4 and new[4]>4
        for which in (0,1):
            remaining=old[3+which]-t
            if remaining>0:use=(True,)
            elif remaining<0:use=(False,)
            else:
                use=(False,True);uncertain.append((side,which))
            sources.append((side,which,use))
    return sources,uncertain


def field(t,z,w,center,modes=None):
    from flint import arb_series
    if center:D,p=z;Y=V=ZERO
    else:D,Y,p,V=z
    if modes is None:modes,_=active_sheets(t,D,Y,w,center)
    ax=ay=ZERO
    for side,which,uses in modes:
        offered=[contribution(D,source(t,D,Y,w,side,old),which) for old in uses]
        xx,yy=offered[0]
        if len(offered)==2:
            assert not isinstance(t,arb_series)
            xx=xx.union(offered[1][0]);yy=yy.union(offered[1][1])
        ax+=xx;ay+=yy
    return [p,2*ax] if center else [p,V,ax,ay]


def solve(w,offs,q,core,finite_end=None):
    center=offs==0
    state=[q,ZERO] if center else [q,offs,ZERO,ZERO]
    t=ZERO;cut=(A(1)/16).exp();end=2*(cut-1)/w if finite_end is None else finite_end
    assert end<16
    n=int(float(end.mid())*16)
    pieces=[ONE/16 for _ in range(n)]
    remainder=end-A(n)/16
    if remainder>0:pieces.append(remainder)
    pieces.reverse()
    transitions={};count=0;min_vx=A(2);min_hb=ONE
    while pieces:
        h=pieces.pop()
        # A uniform Picard tube admits both side accelerations if an old
        # emission crosses zero here. No derivative across a kink is assumed.
        incl=lambda u,z:field(u,z,w,center)
        tube=core['envelope'](incl,t,state,h)
        span=t+ZERO.union(h);Q=tube[0];Y=ZERO if center else tube[1]
        p=tube[1] if center else tube[2];vy=ZERO if center else tube[3]
        assert Q>0 and (2-p)>1
        min_vx=min(min_vx,(2-p).lower())
        for side in ((1,) if center else (-1,1)):
            for old in (True,False):
                v,lat,hg,ds,dl=source(span,Q,Y,w,side,old)
                min_hb=min(min_hb,(hg/(2*Q+v*lat)).lower())
        modes,unknown=active_sheets(span,Q,Y,w,center)
        if unknown and h>ONE/2**39:
            pieces.extend([h/2,h/2]);continue
        if unknown:
            ob=incl(span,tube)
            state=[a+h*d for a,d in zip(state,ob)]
            for k in unknown:
                side,which=k
                knot_derivative=2*((2*span-Q)*(2-p)+(Y-2*side)*vy-span)
                assert (-1 if which==0 else 1)*knot_derivative>0
                transitions[k]=span if k not in transitions else transitions[k].union(span)
        else:
            rhs=lambda u,z:field(u,z,w,center,modes)
            state,_,_,_=iv['validated_step'](rhs,t,state,h,12)
        t+=h;count+=1
    assert len(transitions)==(2 if center else 4)
    assert end>state[0]  # x_rear(end)>end excludes pre-kick emissions thereafter if v_x>1.
    a=2*cut
    if finite_end is not None:normalized=state
    elif center:D,p=state;normalized=[D/a,p/w]
    else:D,Y,p,V=state;normalized=[D/a,Y/a,p/w,V/w]
    return normalized,dict(cells=count,min_vx=iv['bounds'](min_vx),min_cone_h_over_b=iv['bounds'](min_hb),reception_windows={str(k):iv['bounds'](v) for k,v in transitions.items()},
                           entrance=[iv['bounds'](u) for u in normalized])


def controls():
    # Two emitter lines sharing a point at zero give equal squared residual
    # at age t, including for opposite sheet choices. A static equilibrium
    # stays unchanged through a nominal zero-amplitude source velocity kink.
    t=A(3);D=A('5.75');Y=A('.04');w=A('.01')
    for side in (-1,1):
        old=source(t,D,Y,w,side,True);new=source(t,D,Y,w,side,False)
        first=(2*t-D)**2+(old[0]*t-old[1])**2-t*t
        second=(2*t-D)**2+(new[0]*t-new[1])**2-t*t
        assert first.overlaps(second)
        for row in (old,new):
            for d in row[-2:]:
                assert ((2*d-D)**2+(row[0]*d-row[1])**2-d*d).contains(0)
    core=runpy.run_path(str(Path(__file__).with_name('smooth-spreading-front-enclosure.py')))
    from flint import ctx
    ctx.prec=160;ctx.cap=20
    q=core['equilibrium'](145)
    end,rec=solve(ZERO,ZERO,q,core,A(6))
    assert end[0].overlaps(q) and end[1].contains(0)
    for j,sgn in enumerate((-1,1)):
        age=(2*q+sgn*(q*q-12).sqrt())/3
        a,b=rec['reception_windows'][str((1,j))]
        assert A(a).union(A(b)).contains(age)
    print('Knot coincidence, ordinary equation roots, and zero-kick static trajectory across both exact emission-time joins passed.')


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true',required=True)
    parser.parse_args();controls()
