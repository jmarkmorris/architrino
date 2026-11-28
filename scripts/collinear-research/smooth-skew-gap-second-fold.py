"""Bound the finite-age loss of two forward A signals after B's release-site reception."""
import argparse
import json
from pathlib import Path
import runpy
from flint import arb as A,ctx

base=runpy.run_path(str(Path(__file__).with_name('smooth-skew-gap-outgoing.py')))
first,pre,fold=base['first'],base['pre'],base['fold'];core=first.core
I=fold.interval;bounds=fold.bounds;O=[A(0)]*3
ONE=A(1);ZERO=A(0)
dot,minus,plus=pre.dot,pre.minus,pre.plus


def curvature(b,x,v,a):return 2*(1-dot(v,v)+dot(minus(b,x),a))


def controls():
    # Stationary B=(4,0,0), A=(s+s²,0,0). At t=4 the cone is
    # 2(4-s)s²-s⁴, whose second derivative at the repeated root is 16.
    assert curvature([A(4),ZERO,ZERO],O,[ONE,ZERO,ZERO],[A(2),ZERO,ZERO])==16
    print('Exact positive-curvature double-root control passed.')


def run(a):
    data=json.loads(a.atlas.read_text());chart=base['build_chart'](data)
    join=json.loads(a.join.read_text());receipt=json.loads(a.release.read_text())
    o=list(map(I,receipt['position']));v0=list(map(I,receipt['velocity']));t0=I(receipt['reception'])
    cap=A('.6');elapsed=A('.008');cut=A('.09');rad=cap*elapsed
    b=[x+A(0,rad.upper()) for x in o];T=t0+ZERO.union(elapsed)
    floor=o[0]-rad-A('.10');perp=(pre.square(b[1])+pre.square(b[2])).sqrt()+A('.001')
    max_sin=(perp/floor).upper();min_cos=(1-pre.square(max_sin)).sqrt().lower()
    early=[];sample=lambda x,v,acc:early.append((x,v,acc))
    core['initial'](A(3)/16);t,y,c,high=pre.first_birth(4096,10)
    incoming=pre.SITES[0]+first.wA+pre.SITES[1]+first.wB;u=ZERO
    while u<t.upper():
        h=min(ONE/2048,t.upper()-u);incoming,box,_,_=pre.validated_step(pre.regular_pair,u,incoming,h,9)
        sample(box[:3],box[3:6],pre.regular_pair(u+ZERO.union(h),box)[3:6]);u+=h
    frame=pre.EventFrame(t,y,c,high);core['join'](frame,4096,18,observe=sample)
    for cell in chart.atlas:
        if cell.s.lower()>cut:break
        x,v,acc=cell.eval(cell.s);sample(base['unshift'](x),v,acc)
    K=None
    for x,v,acc in early:
        assert x[0]<A('.10') and fold.norm(x[1:])<A('.001') and v[0]>A('.98')
        cb=curvature(b,x,v,acc);assert cb>0,('curvature',bounds(cb))
        K=cb if K is None else K.union(cb)
    # On every chord from B to a point of the early A trace, also on
    # the segment from the origin to that point, n_x and |n_perp| obey
    # these uniform bounds. Thus even the latest early spherical wave
    # reaches a subwake receiver within the fixed time window.
    deficit=A('.02')*cut+(1-min_cos)*A('.10')+max_sin*A('.001')
    assert elapsed*(1-cap)>deficit and floor>A(5)
    assert frame.e[1]<A('.003') and (b[1]-A('.001'))/(T.upper()+A('.1'))>A('.02')
    vj=list(map(I,join['velocity_join']));assert min_cos*vj[0]-max_sin*fold.norm(vj[1:])>1
    # The two long roots cannot leave the early region. At its right
    # endpoint the wave already contains B at T0; it continues growing
    # faster than B. At its left endpoint T0 is its unique arrival.
    xc=base['unshift'](chart.source(cut)[0]);rr=minus(o,xc)
    corr0=(pre.square(o[1])+pre.square(o[2]))/(fold.norm(o)+o[0])
    corr1=(pre.square(rr[1])+pre.square(rr[2]))/(fold.norm(rr)+rr[0])
    L=xc[0]-cut+corr0-corr1;assert L>0
    short=None;short_J=None
    for cell in chart.atlas:
        if cell.s.upper()<cut:continue
        if cell.s.lower()>T.upper():break
        x,v,acc=cell.x,cell.v,cell.a;r=minus(b,base['unshift'](x));d=T-cell.s
        if not (fold.sq(d)-fold.norm2(r)).contains(0):continue
        D=fold.norm(r);assert D>0
        n=pre.scale(r,1/D);J=1-dot(n,v)
        if J<0:
            # G_s>0 and the first such wave is strictly inside at cut.
            # A new root in this region could only arise at a double root.
            continue
        assert J>1,('unresolved additional fold',bounds(cell.s),bounds(J))
        short=cell.s if short is None else short.union(cell.s)
        short_J=J if short_J is None else short_J.union(J)
    assert short is not None and short_J>1 and base['unshift'](chart.source(T)[0])[0]>b[0]
    # Each long clock is monotone up to the double root. Integration
    # against its emission time removes the unbounded explicit density.
    young=I(receipt['young_emissions'][0]);assert young.upper()<cut
    impulse=((cut+young.upper())/(pre.square(floor)*(1-cap))+elapsed*2/(3*A(3).sqrt()*short_J.lower())).upper()
    assert fold.norm(v0)+impulse<cap
    vp=[v+A(0,impulse) for v in v0];xp=[x+elapsed*u for x,u in zip(o,vp)]
    xr=base['unshift'](chart.source(T)[0]);gap=fold.norm(minus(xr,b))
    result=dict(status='two strict-past rays annihilate before the end interval',reception=bounds(T),
                emission=[bounds(t)[0],join['first_join'][1]],Gss_full_early=bounds(K),max_ray_arrival_deficit=bounds(deficit),
                short_J=bounds(short_J),short_emission=bounds(short),max_velocity_change=bounds(impulse),gap=bounds(gap),
                common_end_time=bounds(t0+elapsed),common_end_position=[bounds(z) for z in xp],common_end_velocity=[bounds(z) for z in vp])
    print(json.dumps(result,indent=2));a.out.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    for key in ('atlas','join','release','out'):p.add_argument('--'+key,type=Path)
    a=p.parse_args();ctx.prec=192;ctx.cap=22
    if a.controls:controls()
    else:run(a)
