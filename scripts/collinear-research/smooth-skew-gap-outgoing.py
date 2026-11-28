"""Continue the certified near-unit first fold using the existing two-ray chart."""
import argparse
import bisect
import importlib.util
import json
from pathlib import Path
from flint import arb as A,arb_series as Series,ctx


def load(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result

here=Path(__file__).resolve().parent
first=load(here/'smooth-skew-gap-fold-enclosure.py');pre=first.pre
old=here.parents[1]/'reference/priorities/master-equation-closure/collinear-research/evidence'
trailer=load(old/'smooth-reception-skew-trailer.py');fold=trailer.fold
ZERO,ONE=A(0),A(1);shift=A('3.05')
bounds,interval=fold.bounds,fold.interval


def cell_positions(cell):
    if cell.coeff is not None:
        coords=[list(c) for c in cell.coeff[:3]]
        for c,w in zip(coords,first.wA):
            c[0]+=w*cell.t;c[1]+=w
    else:
        # The two emissions across a prepared/actual B-source switch have
        # identical source velocity. Acceleration of A is continuous, and
        # its bounded one-sided jerk supplies the cubic Lagrange remainder.
        x,v,acc=cell.values(cell.t);rates=[]
        for mode in cell.modes:
            rhs=first.state(cell.span,cell.box,mode)[0]
            jet=[Series([a,b],prec=2) for a,b in zip(cell.box,rhs)]
            row=first.state(Series([cell.span,1],prec=2),jet,mode)[3]
            rates.append([c[1] for c in row])
        jerk=[a.union(b) for a,b in zip(*rates)]
        coords=[[a,b,c/2,d/6] for a,b,c,d in zip(x,v,acc,jerk)]
    coords[0][0]+=shift
    return coords


def early_old_cells(rec,bins):
    """Cartesian Hermite enclosures of the self-join to the old-source cutoff."""
    (t,),x,v,q=[list(map(A,vec)) for vec in rec['joint_balls']]
    p=pre.minus(v,first.wA);rel=pre.minus(pre.plus(q,pre.scale(first.dw,t)),pre.SITES[1])
    db=pre.old_row(rel,ZERO,first.O,first.wB)[1]
    e=pre.dot(p,p)/2+pre.kernel_g(t)-pre.kernel_g(db)
    law=pre.LeaderEnergy();Q=q[0];value=[t,*q[1:],*p[1:],e];cells=[]
    while Q.upper()<A('.08'):
        h=min(ONE/bins,Q.lower()/128,A('.08')-Q)
        nxt,box,_,_=pre.validated_step(law.field,Q,value,h,8)
        xx,vv,_,acc,_=law.components(Q,value)
        X,V,_,_,_=law.components(Q+ZERO.union(h),box)
        tt=Series([box[0],ONE],prec=2)
        jets=[Series([a,b],prec=2) for a,b in zip(X,V)]
        own,_=pre.old_row(jets,tt,first.O,first.wA)
        other,_=pre.old_row(jets,tt,pre.SITES[1],first.wB)
        jerk=[(u-v)[1] for u,v in zip(own,other)]
        cs=[[a,b,c/2,d/6] for a,b,c,d in zip(xx,vv,acc,jerk)]
        cs[0][0]+=shift
        t=value[0];dt=nxt[0]-t;assert dt>0
        cells.append([bounds(t),bounds(dt),[[bounds(a) for a in c] for c in cs]])
        Q+=h;value=nxt
    return cells


def chart_data(rec,end,bins):
    first.core['initial'](A(3)/16);first.SOURCE=first.BSource()
    cells,_,maxemit=first.A_atlas(rec,bins,end,None,None)
    assert maxemit<A('.74')
    for c in cells:
        if c.span.upper()<A('.8662'):continue
        assert c.modes==(False,) and c.box[0]+(first.wA[0]-1)*c.span>pre.SITES[1][0]
    result=early_old_cells(rec,bins)
    for c in cells:
        cs=cell_positions(c)
        assert all(a.is_finite() for row in cs for a in row)
        result.append([bounds(c.t),bounds(c.h),[[bounds(a) for a in row] for row in cs]])
    # Incoming B as a single Taylor expansion from release for the regular
    # half-width driver's initial deviations. Its polynomial is only sampled
    # within the certified incoming-event range below .867.
    n=16;z=pre.SITES[1]+first.wB;coeff=pre.coefficients(pre.B_old_field,ZERO,z,n-1)
    t=ZERO;h=ONE/64;top=None
    for _ in range(56):
        z,_,_,block=pre.validated_step(pre.B_old_field,t,z,h,n);t+=h
        tail=[line[-1] for line in block[:3]]
        top=tail if top is None else [a.union(b) for a,b in zip(top,tail)]
    B=[c+[r] for c,r in zip(coeff[:3],top)];B[0][0]+=shift
    return dict(cells=result,B=[[bounds(a) for a in c] for c in B],future_source_end=bounds(end),shift=3.05,includes_early_old=True)


def unshift(x):return [x[0]-shift,*x[1:]]


def build_chart(data):
    assert data['includes_early_old'] and data['shift']==3.05
    cells=[]
    for tt,hh,cs in data['cells']:
        t,h=interval(tt),interval(hh)
        cells.append(fold.Cell(t,h,[[interval(a) for a in c] for c in cs],t+ZERO.union(h)))
    B=[[interval(a) for a in c] for c in data['B']]
    chart=fold.Fold(cells,B,A('.865').union(A('.867')),shift+A('.25'))
    return chart


def run(args):
    ctx.prec=192;ctx.cap=22
    rec=json.loads(args.join.read_text())
    if args.build:
        data=chart_data(rec,A(args.until),args.bins);args.atlas.write_text(json.dumps(data,separators=(',',':')))
        print('Validated translated A cells',len(data['cells']));return
    data=json.loads(args.atlas.read_text());chart=build_chart(data)
    if args.closest:
        result=fold.incoming_radial(chart,A('.78'),A('.805'),64)
        print(json.dumps(result,indent=2));args.out.write_text(json.dumps(result,indent=2)+'\n')
        return
    ff=json.loads(args.fold.read_text());E=dict(reception=ff['time'],emission=ff['emission'])
    first.core['initial'](A(3)/16)
    ancient=lambda t,x:fold.ancient_weak(t,unshift(x))
    derivative=lambda t,x,dt,dx:fold.ancient_rate(t,unshift(x),dt,dx)
    if args.entry:
        out=json.loads(args.entry.read_text())
    else:
        out=fold.advance_fold(chart,E,args.half_bins,args.steps,ancient,ONE,derivative)
        print('Fold advanced',out,flush=True)
        if args.out:args.out.write_text(json.dumps(out,indent=2)+'\n')
    if not args.entry:return
    shifted_site=[pre.SITES[1][0]+shift,*pre.SITES[1][1:]]
    trailer.pre.SITES[0][:]=[shift,ZERO,ZERO]
    law=trailer.Trailer(chart,shifted_site,first.wB)
    original_guard=law.guard
    def check_guard(t,x,v,check_speed=True):
        # Every point from release to the leader's first self-source join is
        # inside its own expanding release sphere. Before wake this follows
        # from speed; after wake it follows from its verified self ray to
        # the incoming part. A receiver outside that sphere sees no such ray.
        if not fold.norm(unshift(x))>t:
            raise ValueError(('receiver reaches leader release sphere',bounds(t)))
        original_guard(t,x,v,check_speed)
    law.guard=check_guard
    q=interval(out['halfwidth']);m=interval(out['source_center']);t=interval(out['reception'])
    z=list(map(interval,out['initial_line_position_defect']+out['initial_line_velocity_defect']))+[m-q,m+q]
    if args.regular_entry:
        previous=json.loads(args.regular_entry.read_text());assert previous['status']=='regular'
        t=interval(previous['time']);z=list(map(interval,previous['state']))
    result=law.run(t,z,A(args.until),args.bins)
    assert result['status'] in ('regular','strict vector birth')
    result['position_physical']=[bounds(interval(result['position'][0])-shift),*result['position'][1:]]
    print(json.dumps(result,indent=2))
    if args.out:args.out.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--build',action='store_true');p.add_argument('--closest',action='store_true')
    for name in ('atlas','join','fold','entry','regular-entry','out'):p.add_argument('--'+name,type=Path)
    p.add_argument('--bins',type=int,default=2048);p.add_argument('--steps',type=int,default=32)
    p.add_argument('--half-bins',type=int,default=8192);p.add_argument('--until',default='6');a=p.parse_args()
    if a.controls:
        ctx.prec=192
        assert fold.known()['control']=='passed' and trailer.known()['control']=='passed'
        for x in ([A(3),A(2),A(1)],[A(-4),A(1),A(3)]):
            direct,_=pre.old_row(x,ZERO,[ZERO]*3,first.wA)
            physical=unshift([x[0]+shift,*x[1:]])
            assert all(a.overlaps(-b) for a,b in zip(direct,fold.ancient_weak(ZERO,physical)))
        print('Affine fold with two exact clocks, two-ray trailer, and translated ancient rows passed.')
    else:run(a)
