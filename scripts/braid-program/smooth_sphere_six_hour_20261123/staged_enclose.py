"""Outward-rounded launch-to-flush validation of the designed, exactly cancelling-tail release."""
import argparse
import json
from flint import arb as A,ctx
from prepare import DATA

ctx.prec=128


def union(lo,hi):return A(lo).union(A(hi))
def box(x):return [float(x.lower()),float(x.upper())]


def chord(time,age,D,B,R):
    if R:
        s=(time-age).min(A(0))
        sn,cs=(2*s/R).sin_cos()
        # Forms valid for both the prepared circle and the subsequent tangent line.
        sm=s.mid()
        eh=2*sm-R*(2*sm/R).sin()+4*(s/R).sin()**2*(s-sm)
        eb=2*R*(s/R).sin()**2
        vh=2*cs;vb=-2*sn
    else:eh=eb=vb=A(0);vh=A(2)
    h=2*age-D+eh; b=-B+eb
    return h,b,vh,vb


def residual(t,s,D,B,R,derivative=False):
    dh,db,vh,vb=chord(t,s,D,B,R)
    return 2*(dh*vh+db*vb-s) if derivative else dh*dh+db*db-s*s


def ages(t,D,B,R):
    # Frozen affine guesses are only centers. Strict endpoint signs and interval Newton
    # preserve every root inside each bracket under the full state and time boxes.
    midD=float(D.mid());midB=float(B.mid())
    disc=(midD**2-3*midB**2)**.5
    gs=((2*midD-disc)/3,(2*midD+disc)/3)
    roots=[]
    for k,g in enumerate(gs):
        width=.003+3*float(D.rad())+3*float(B.rad())
        sign=1 if k==0 else -1
        for attempt in range(15):
            lo=A(max(0,g-width));hi=A(g+width)
            if sign*residual(t,lo,D,B,R)>0 and sign*residual(t,hi,D,B,R)<0:break
            width*=1.7
        else:raise ArithmeticError(('root brackets not separated',box(t),box(D),box(B),g,width))
        age=lo.union(hi)
        for _ in range(4):
            derivative=residual(t,age,D,B,R,True)
            if derivative.contains(0):break
            m=age.mid()
            age=age.intersection(m-residual(t,m,D,B,R)/derivative)
        roots.append(age)
    if not roots[0]<roots[1]:raise ArithmeticError('overlapping ages')
    return roots


def ordinary(t,D,B,R,derivatives=False):
    AH=A(0);AB=A(0);jmin=1.
    jac=[[A(0),A(0)]for _ in range(3)]
    age=ages(t,D,B,R)
    for d in age:
        h,b,vh,vb=chord(t,d,D,B,R)
        rawJ=1-(h*vh+b*vb)/d;J=abs(rawJ)
        if not J>0:raise ArithmeticError('caustic')
        fac=1/((1+d*d)**A('1.5')*J)
        AH+=fac*h;AB+=fac*b
        jmin=min(jmin,float(J.lower()))
        if derivatives:
            nh,nb=h/d,b/d
            if not R or t-d>=0:
                ah=ab=A(0)
            else:
                ah=2*vb/R;ab=-2*vh/R
                if not t-d<0:ah=ah.union(A(0));ab=ab.union(A(0))
            for k,(et,dh,db) in enumerate([(1,2-vh,-vb),(0,-1,0),(0,0,-1)]):
                dd=(nh*dh+nb*db)/rawJ
                drh=dh+vh*dd;drb=db+vb*dd
                dJ=-((drh-nh*dd)*vh+(drb-nb*dd)*vb)/d-(nh*ah+nb*ab)*(et-dd)
                logfac=-3*d*dd/(1+d*d)-dJ/rawJ
                jac[k][0]+=fac*(drh+h*logfac);jac[k][1]+=fac*(drb+b*logfac)
    return AH,AB,jmin,age,jac

def field(t,D,B,R):
    AH,AB,jmin,ag,jac=ordinary(t,D,B,R,True)
    ch,cb,*_=ordinary(t.mid(),D.mid(),B.mid(),R,False)
    for k,y in enumerate((t,D,B)):
        ch+=jac[k][0]*(y-y.mid());cb+=jac[k][1]*(y-y.mid())
    return AH.intersection(ch),AB.intersection(cb),jmin,ag


def energy(D,B,p,v):
    disc=(D*D-3*B*B).sqrt()
    lo=(2*D-disc)/3;hi=(2*D+disc)/3
    return (p*p+v*v)/2+1/(1+hi*hi).sqrt()-1/(1+lo*lo).sqrt()


def controls():
    for d in [1,2,4]:
        v=A(d);z=A(0)
        ah,ab,_,ages_=field(A(0),v,z,None)
        assert ages_[0].contains(v/3) and ages_[1].contains(v)
        known=v/(1+v*v)**A('1.5')-(v/3)/(3*(1+(v/3)**2)**A('1.5'))
        assert ah.overlaps(known) and ah.rad()<A('1e-20') and ab.contains(0)
    # Validated integration of the same autonomous reference must retain its analytic first integral.
    row=advance(None,400,1)
    assert row['H'][0]<=row['H0'][0]<=row['H'][1]
    print('Exact affine young/old roots, two-row accelerations and independent invariant enclosure passed.',flush=True)


def advance(radius,steps_per_unit,T):
    R=A(radius) if radius else None;a=A('1.6431157622')/2
    if R:
        sn,cs=(a/R).sin_cos()
        D=2*R*sn*cs;B=2*R*sn*sn;p=4*sn*sn;v=-4*sn*cs
    else:D=2*a;B=p=v=A(0)
    h=1/A(steps_per_unit);hh=union(0,h);A0=union(-4,4)
    H0=energy(D,B,p,v);minJ=1.;minD=1e40;maxD=0.;maxB=0.;maxP=0.;maxAge=0.
    for i in range(round(T*steps_per_unit)):
        t=i*h
        # A priori position enclosure assuming each acceleration coordinate is within [-4,4].
        # The enclosed field's strict interior inclusion below closes the bootstrap.
        d0=D+hh*p+hh*hh*A0/2;b0=B+hh*v+hh*hh*A0/2
        ah,ab,j,age=field(t+hh,d0,b0,R)
        if not (abs(ah)<4 and abs(ab)<4):raise ArithmeticError(('a priori acceleration',i,box(t),box(d0),box(b0),box(ah),box(ab)))
        minJ=min(minJ,j);minD=min(minD,float(d0.lower()));maxD=max(maxD,float(abs(d0).upper()))
        maxB=max(maxB,float(abs(b0).upper()));maxP=max(maxP,float(((p+hh*ah)**2+(v+hh*ab)**2).sqrt().upper()))
        maxAge=max(maxAge,float(age[-1].upper()))
        D,B,p,v=D+h*p+h*h*ah/2,B+h*v+h*h*ab/2,p+h*ah,v+h*ab
    H=energy(D,B,p,v)
    return dict(radius=radius,steps_per_unit=steps_per_unit,T=T,H0=box(H0),H=box(H),D=box(D),
                B=box(B),p=box(p),v=box(v),min_J_bound=minJ,min_D=minD,max_D=maxD,max_B=maxB,max_relative_speed=maxP,
                max_root_age=maxAge)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--controls',action='store_true')
    parser.add_argument('--radius',type=float,default=160.);parser.add_argument('--steps',type=int,default=400)
    a=parser.parse_args()
    if a.controls:return controls()
    row=advance(a.radius,a.steps,5)
    (DATA/'staged'/f'launch-to-flush-R{a.radius:g}-n{a.steps}.json').write_text(json.dumps(row,indent=2))
    print(json.dumps(row),flush=True)
if __name__=='__main__':main()
