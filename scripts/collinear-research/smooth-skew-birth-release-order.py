"""First partner-release vs first self birth on the scaled full-affine skew family."""
import argparse
import json
import math
import runpy
from pathlib import Path
from flint import arb as A,arb_series as Series,ctx

here=Path(__file__).resolve().parent
pre=runpy.run_path(str(here/'smooth-skew-gap-continuation.py'))['pre']
ONE,ZERO=A(1),A(0);dot=pre.dot;sq=pre.square
w0,w=pre.DRIFTS;speed2=dot(w,w);beta=ONE-speed2
unit=pre.scale([A(85),A(7),ZERO],1/A(7274).sqrt())


def inv(x):return x.inv() if isinstance(x,Series) else 1/x


def derivatives(R,t,z,variations,amplitude):
    pos=z[:3];v=z[3:6]
    q=[s-n-a*t for s,n,a in zip(pos,unit,w)];qw=dot(q,w);q2=sum((sq(a) for a in q),ZERO)
    h=(sq(qw)+beta*q2).sqrt();d=q2*inv(h-qw);r=pre.plus(q,pre.scale(w,d))
    T=1+R*R*sq(d);M=-amplitude*R*R*d*inv(h*T*T.sqrt())
    acc=pre.scale(r,M)
    if not variations:return [*v,*acc]
    b=z[6:9];bv=z[9:12];dq=dot(q,b);dw=dot(b,w)
    dh=(qw*dw+beta*dq)*inv(h)
    dd=(2*dq-d*(dh-dw))*inv(h-qw);dr=pre.plus(b,pre.scale(w,dd))
    dm=M*(2*inv(R)+dd*inv(d)-dh*inv(h)-3*(R*sq(d)+R*R*d*dd)*inv(T))
    da=pre.plus(pre.scale(r,dm),pre.scale(dr,M))
    return [*v,*acc,*bv,*da]


def metric(t,z):
    r=pre.minus(z[:3],unit);v=z[3:6]
    return sq(t)-sum((sq(x) for x in r),ZERO),2*(t-dot(r,v))


def section(R,bins=48,order=8,variations=False,amplitude=ONE):
    z=[ZERO]*3+list(w0)+([ZERO]*6 if variations else [])
    t=ZERO;h=ONE/bins
    field=lambda u,s:derivatives(R,u,s,variations,amplitude)
    while t<A('.56'):
        nxt,box,c,_=pre.validated_step(field,t,z,h,order)
        u=t+ZERO.union(h)
        G,Gu=metric(u,box);ev=2*dot(box[3:6],field(u,box)[3:6])
        assert Gu>0 and (amplitude==0 or ev>0)
        if metric(t+h,nxt)[0]>0:
            dt=ZERO.union(h)
            for _ in range(5):
                m=dt.mid();zm=[pre.polynomial(line,m) for line in c]
                dt=dt.intersection(m-metric(t+m,zm)[0]/Gu)
            root=t+dt;assert root<A('.52')
            central=[pre.polynomial(line,dt) for line in c]
            E=dot(central[3:6],central[3:6])-1
            if not variations:return root,E
            rr=pre.minus(central[:3],unit);V=central[3:6]
            uR=2*dot(rr,central[6:9])/metric(root,central)[1]
            return root,E,2*dot(V,central[9:12])+2*dot(V,field(root,central)[3:6])*uR
        assert metric(t+h,nxt)[0]<0,('split section step',t,R)
        z=nxt;t+=h
    raise ValueError('release sphere not reached')


def analytic_quarter():
    # τ=t/R. Through τ=.52 bound deviation of v_A from its release drift
    # by .012, and v_B from its own drift by .32 in the first-exit test.
    t=A('.52');VA=A('.012');VB=A('.32');wbperp=(sq(w[1])+sq(w[2])).sqrt()
    qw0=unit[0];qy=unit[1]
    gap_x=qw0-(abs(w0[0]-w[0])+VA)*t
    gxmax=qw0+(abs(w0[0]-w[0])+VA)*t
    gy=abs(qy)+(wbperp+VA)*t
    minusdot=gap_x*w[0]-gy*wbperp
    dcap=(sq(gxmax)+sq(gy))/(2*minusdot)
    deltaA=t*sq(A(1)/4)*sq(dcap)/minusdot
    assert deltaA<VA and w0[0]+deltaA<1
    bq=qw0-(abs(w0[0]-w[0])+VB)*t
    deltaB=t*(2/(3*A(3).sqrt()))/bq
    assert deltaB<VB
    # For the old A emitter n_x>=w0_x, so B's speed is decreasing.
    assert (w[0]-VB)*w0[0]-(wbperp+VB)*(1-sq(w0[0])).sqrt()>0
    assert qw0+(w[0]-VB)*t>t and w[0]-VB>0
    reached=(sq(qw0-(w0[0]-VA)*t)+sq(qy+VA*t)).sqrt()
    assert reached<t and qw0>(w0[0]+VA)*t
    return dict(max_A_velocity_change=pre.bounds(deltaA),max_B_velocity_change=pre.bounds(deltaB),
                release_sphere_distance_at_52=pre.bounds(reached))


def controls():
    # No coupling leaves the two normalized affine histories exact, with
    # arrival from the fixed release site at the positive root of a quadratic.
    u,E=section(A('.31'),amplitude=ZERO)
    a=1-dot(w0,w0);b=dot(unit,w0);ref=1/(b+(b*b+a).sqrt())
    assert u.overlaps(ref) and E.overlaps(dot(w0,w0)-1)
    z=[ZERO]*3+list(w0)+[A(1)/7,A(1)/11,-A(1)/13]+[A(1)/17]*3
    t=A('.15');R=A('.31')
    jets=[Series([x,b],prec=2) for x,b in zip(z[:6],z[6:])]
    j=derivatives(Series([R,1],prec=2),t,jets,False,ONE)[3:6]
    direct=derivatives(R,t,z,True,ONE)[9:]
    assert all(a[1].overlaps(b) for a,b in zip(j,direct))
    print('Exact affine sphere-entry age and an independent jet check of the radius variation passed.')


def run(a):
    summary=dict(analytic_quarter=analytic_quarter());lo=A('.25');hi=A('.34')
    u0,E0=section(lo);u1,E1=section(hi);assert E0<0<E1
    slope=None;cells=0;stack=[(lo,hi)]
    while stack:
        x,y=stack.pop()
        try:u,E,dE=section(x.union(y),variations=True)
        except (AssertionError,ArithmeticError,ValueError):dE=None
        if dE is not None and dE>0:
            slope=dE if slope is None else slope.union(dE);cells+=1
        else:
            assert y-x>A('1e-5'),(x,y)
            m=(x+y)/2;stack.extend([(x,m),(m,y)])
    for _ in range(47):
        m=(lo+hi)/2;u,E=section(m,96,10)
        if E<0:lo=m
        elif E>0:hi=m
        else:break
    summary.update(critical_R=pre.bounds(lo.union(hi)),d_energy_dR=pre.bounds(slope),monotonic_cells=cells,
                   critical_physical_time=pre.bounds(lo.union(hi)*section(lo.union(hi),96,10)[0]))
    print(json.dumps(summary,indent=2))
    if a.out:a.out.write_text(json.dumps(summary,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    a=p.parse_args();ctx.prec=192;ctx.cap=16
    if a.controls:controls()
    else:run(a)
