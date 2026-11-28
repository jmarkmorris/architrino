"""Uniform outgoing impulse for an oblique encounter in reciprocal longitudinal lag."""
import argparse
import json
from pathlib import Path
import runpy

from flint import arb as A, ctx

tail=runpy.run_path(str(Path(__file__).with_name('smooth-oblique-capture-tails.py')))
core=tail['core'];axial=core['axial'];W,V=core['W'],core['V'];bounds=core['bounds'];sq=core['sq']
Z=A(0);ONE=A(1);alpha=W*W-1


def cells(a,b,n):
    return [a+(b-a)*A(i).union(A(i+1))/n for i in range(n)]


def potential(D,Y):
    delta=sq(D)-alpha*sq(Y)
    if delta.upper()<0:return None
    # Taking a square root of the hull [0,M] can include a rounded negative
    # lower endpoint. Enclose the nonnegative mathematical root directly.
    h=delta.sqrt() if delta>0 else Z.union(delta.upper().sqrt())
    top=W*D+h
    ds=(sq(D)+sq(Y))/top;dl=top/alpha
    value=1/(1+sq(dl)).sqrt()-1/(1+sq(ds)).sqrt()
    assert value.is_finite()
    return value


def pair_shell(E):
    c=(W-1)**(A(2)/3);e=(W+1)**(A(2)/3);eq=(c*e*(c+e)).sqrt()
    minimum=axial['potential'](W,eq);v=(2*(E-minimum)).sqrt()
    cap=-2/E
    # Potential is increasing with |Y| at fixed D. Prune the cone and
    # energy cell by cell; boundary cells remain in the enclosing union.
    result=[]
    for D in cells(Z,A(14),28):
        if D.upper()<2 or D.lower()>cap:continue
        for Y in cells(A(-4),A(4),32):
            P=potential(D,Y)
            if P is None or P.lower()>E.upper():continue
            maxv=min(v.upper(),max(Z,2*(E.upper()-P.lower())).sqrt().upper())
            result.append((D,Y,maxv))
    # |D|<2 excluded by axial monotonicity on the left of the minimum.
    assert E<0 and eq>2 and axial['potential'](W,A(2))>E and cap<14 and cap/alpha.sqrt()<4
    return result


def rows(x,r,Q,Y,v):
    # Q and Y are the source lag and transverse position at this ray's
    # emission. Distinct rays can use independently different source boxes.
    a=1-Q*x;b=r-Y*x;h=(sq(a)-alpha*sq(b)).sqrt()
    assert h>0 and a>0 and W*abs(b)<a # negative x normal on the short ray
    top=W*a+h
    result=[]
    for lam in ((sq(a)+sq(b))/top,top/alpha):
        nx=W-a/lam;ny=b/lam;den=h/lam+A(0,v)
        assert den>0
        rr=sq(x)+sq(lam);k=lam/(rr*rr.sqrt()*den)
        result.append([nx*k,-ny*k])
    return result


def union(a,b):
    return [[q.union(v) for q,v in zip(i,j)] for i,j in zip(a,b)]


def field(x,r,shell):
    leader=rows(x,r,Z,Z,Z)
    other=None
    for Q,Y,v in shell:
        box=rows(x,r,Q,Y,v)
        other=box if other is None else union(other,box)
    return [sum(leader[j][k]-other[j][k] for j in range(2))for k in range(2)]


def controls():
    x=A(1)/4
    a=rows(x,Z,Z,Z,Z)
    assert (a[0][0]+a[1][0]).overlaps(axial['F'](W,A(4))/sq(x))
    assert (a[0][1]+a[1][1]).contains(0)
    u=A(1)/9
    b=rows(u,Z,A(3),Z,Z)
    assert (b[0][0]+b[1][0]).overlaps(axial['F'](W,A(6))/sq(u))
    boundary=alpha.sqrt()
    assert potential(boundary+A(0,A('.001')),ONE).contains(0)
    print('Normalized two branches match two exact translated axial acceleration controls.')


def run(args):
    info,z=tail['read'](args.future)
    Dcontact,_=axial['contact'](args)
    E=axial['potential'](W,Dcontact)+(sq(W-V)+sq(A(info['transverse'])))/2
    shell=pair_shell(E)
    _,D,p,Y,w=z[:5]
    lo,hi=A(args.pmin),A(args.pmax)
    neg,pos=A(args.wmin),A(args.wmax)
    assert lo>0 and W-hi>1 and neg<pos<0
    pbox=lo.union(hi);slopes=neg.union(pos)/pbox
    r0=Y/D;x0=1/D; dx=x0/args.cells
    pc=p;wc=w;pwhole=p;wwhole=w
    for i in range(args.cells-1,-1,-1):
        u=A(i).union(A(i+1))/args.cells;x=u*x0;span=u*r0+(1-u)*slopes
        total=None
        for r in cells(span.lower(),span.upper(),args.slices):
            q=field(x,r,shell)
            total=q if total is None else [v.union(s) for v,s in zip(total,q)]
        dp,dw=[v*dx/pbox for v in total]
        pwhole=pwhole.union(pc+Z.union(dp)); wwhole=wwhole.union(wc+Z.union(dw))
        pc+=dp;wc+=dw
    result=dict(energy=bounds(E),shell_cells=len(shell),all_recession=bounds(pwhole),all_transverse_velocity=bounds(wwhole),
               limiting_lag_speed=bounds(pc),limiting_transverse_speed=bounds(wc),
               accepted=bool(pwhole>lo and pwhole<hi and wwhole>neg and wwhole<pos))
    print(result,flush=True)
    if args.out:args.out.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--controls',action='store_true')
    parser.add_argument('--future',type=Path);parser.add_argument('--order',type=int,default=16)
    parser.add_argument('--cells',type=int,default=64);parser.add_argument('--slices',type=int,default=32)
    parser.add_argument('--pmin',default='1.10');parser.add_argument('--pmax',default='1.36')
    parser.add_argument('--wmin',default='-.265');parser.add_argument('--wmax',default='-.15')
    parser.add_argument('--out',type=Path);args=parser.parse_args();ctx.prec=128;ctx.cap=args.order+2
    if args.controls:controls()
    else:run(args)
