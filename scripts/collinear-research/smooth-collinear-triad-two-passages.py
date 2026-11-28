"""Shooting a fold-free axial capture through two transversal zero-age coincidences."""
import argparse
import importlib.util
import json
from pathlib import Path

path=Path(__file__).with_name("smooth-skew-winding-enclosure.py")
spec=importlib.util.spec_from_file_location("quadrature",path)
quadrature=importlib.util.module_from_spec(spec)
spec.loader.exec_module(quadrature)
iv=quadrature.integration
from flint import arb as A,arb_series as Series,ctx

U=A(5)/2
W=A(15)/4
S=W-U
V=A(29)/8
TC=A(3)
NORMALS=(-1,1)
ROWS=[(j,n) for j in (0,1) for n in NORMALS]


def inverse(x):
    if isinstance(x,Series):return x.inv()
    return 1/x


def f(x):
    d=1+x*x
    return x*inverse(d*d.sqrt())


def F(u,x):
    l=inverse(u-1);s=inverse(u+1)
    return l*f(x*l)-s*f(x*s)


def potential(u,x):
    g=lambda a:inverse((1+a*a).sqrt())
    return g(x*inverse(u-1))-g(x*inverse(u+1))


def scaled(z,a):return [v*a for v in z]


def incoming(s,clocks):
    t,R,p=s[:3]
    extra=[]
    acc=0
    for k,(j,n) in enumerate(ROWS):
        d,Q,P=s[3+3*k:6+3*k]
        ee=t-d
        den=inverse(W-n-P)
        rate=1+(P-p)*den
        # After the first passage A trails B. Before it B trails A.
        src=F(W,Q) if j==0 and clocks[n] else (F(U,Q-S*ee) if j==1 and not clocks[n] else 0)
        extra.extend([(p-P)*den,P*rate,src*rate])
        acc+=(1 if j==1 else -1)*n*f(d)*den
    return [A(1),p,acc,*extra]


def outgoing(s):
    t,R,p=s[:3];result=[];acc=F(W,R)
    for k,n in enumerate(NORMALS):
        d,Q,P=s[3+3*k:6+3*k];den=inverse(W-n-P);rate=1+(P-p)*den
        result.extend([(p-P)*den,P*rate,F(W,Q)*rate])
        acc-=n*f(d)*den
    return [A(1),p,acc,*result]


def stepwise(rhs,state,length,nsteps,degree,observe=None):
    t=A(0);h=length*(A(1)/nsteps)
    for i in range(nsteps):
        previous=state
        state,box,_,_=iv.validated_step(rhs,t,state,h,degree,pad_floor=A(".0001"))
        if observe:observe(box,previous)
        t+=h
    return state


def contact(args):
    state=stepwise(lambda t,y:[y[1],F(W,y[0])],[A(0),S],TC,192,args.order)
    D,P=state
    assert D>0 and W-P>1 and V>W-P
    return D,P


def birth(D,P):
    x=[TC,D,W-V]
    for j,n in ROWS:
        x.extend([A(0),D,P] if j==0 else [D/(W-n),A(0),A(0)])
    return x


def physical_bounds(box,rate,rows,orientation,previous):
    t,D,p=box[:3]
    assert W-p>1
    for k,(_,n) in enumerate(rows):
        d,Q,P=box[3+3*k:6+3*k]
        if not (W-P>1 and (d>0 or (previous[3+3*k]>=0 and orientation*rate[3+3*k]>0))):
            raise ArithmeticError("source projection or age lost "+str((k,t,d)))


def incoming_bridge(D,P,args):
    state=birth(D,P)
    clocks={-1:True,1:True}
    for n in (1,-1):
        initial=(W-n)*state[0]-state[1]
        assert initial>0
        def rhs(t,z):
            return scaled(incoming(z,clocks),-initial*inverse(W-n-z[2]))
        def inspect(box,previous):
            physical_bounds(box,incoming(box,clocks),ROWS,-1,previous)
        state=stepwise(rhs,state,A(1),128,args.order,inspect)
        for k,(j,normal) in enumerate(ROWS):
            if normal!=n:continue
            d,Q,srcp=state[3+3*k:6+3*k]
            assert (state[0]-d).contains(0) and Q.contains(0) and srcp.contains(S if j==0 else 0)
            state[3+3*k:6+3*k]=[state[0],A(0),S if j==0 else A(0)]
        clocks[n]=False
    return state


def old_vars(state):
    t,D,p=state[:3]
    # Change to the A frame, and advance elapsed time backwards.
    vals=[D-S*t,S-p]
    for k,n in enumerate(NORMALS):
        j=2+k;d,Q,P=state[3+3*j:6+3*j]
        vals += [d,Q-S*(t-d),S-P]
    return vals


def earlier(s):
    D,p=s[:2];out=[];acc=-F(U,D)
    for k,n in enumerate(NORMALS):
        d,Q,P=s[2+3*k:5+3*k]
        den=inverse(U+P-n);rate=1+(p-P)*den
        out.extend([(p-P)*den,P*rate,F(U,Q)*rate])
        acc+=n*f(d)*den
    return [p,acc,*out]


def controls():
    z=[A(v) for v in (3,8,1,1,4,0,2,4,0)]
    # The complete signed affine pair at U=3, D=4 has ages 1,2.
    target=1/(5*A(5).sqrt())-1/(4*A(2)**A("1.5"))
    assert F(A(3),A(4)).overlaps(target)
    # Test rate of each emission clock with arbitrary exact A/B velocities:
    # derivative of (W-n)d + Q(t-d) - R vanishes identically.
    a=outgoing(z)
    for k,n in enumerate(NORMALS):
        d,Q,P=z[3+3*k:6+3*k];dd,dQ,dP=a[3+3*k:6+3*k]
        assert ((W-n)*dd+dQ-z[2]).contains(0)
    iv.known()
    a=(W-1)**(A(2)/3);b=(W+1)**(A(2)/3)
    eq=(a*b*(a+b)).sqrt()
    freq=((f(eq/(W+1))+f(eq/(W-1)))/eq).sqrt()
    known=stepwise(transverse_field,[eq,A(0),A(1),A(0),A(0),A(1)],A(1),32,8)
    assert (known[2]+known[5]).overlaps(2*freq.cos())
    assert (2+4*known[3]*known[4]).overlaps(2*(2*freq).cos())
    print("Full and half-period transverse trace formulas both match the exact harmonic equilibrium.")
    assert row_bound(A(3),A(3)).contains(6)
    assert turning(potential(W,A(4)),"3.8","4.7",False).contains(4)
    assert turning(potential(W,A(8)),"7","9",True).contains(8)
    print("Independent analytic age-specific inverse-square bound and both sides of the well passed.")
    print("Exact signed U=3 two-ray response, independent derivatives of both emitter fronts, and harmonic enclosure passed.")


def inspect_old(box,first):
    D,p=box[:2]
    assert U+p>1 and D>0
    for k,n in enumerate(NORMALS):
        d,Q,P=box[2+3*k:5+3*k]
        assert d>0 and U+P>1


def row_bound(vmin,vmax):
    return (vmax-1)**2/(vmin-1)+(vmax+1)**2/(vmin+1)


def ancient_tail(state,t,join):
    D,p=state[:2]
    # At the receiver and all older times the middle source lags U by
    # at least S(t-join); its exact positive-energy branch bounds its speed.
    minimum_lag=S*(t-join)
    excursion=(S*S+4/minimum_lag).sqrt()
    delta=A(1)/8
    sep=max(state[2+3*k]*(U+S-n) for k,n in enumerate(NORMALS))
    impulse=2*U/((excursion+delta)*D)+row_bound(U+S,U+excursion)/(delta*sep)
    assert p>excursion+delta+impulse and U+p-impulse>1 and minimum_lag>0
    return dict(middle_relative_speed_upper=iv.bounds(excursion),separation_lower=iv.bounds(sep),
                differential_speed_floor=iv.bounds(delta),impulse=iv.bounds(impulse),
                ancient_trailer_relative_speed=iv.bounds((p-impulse).union(p+impulse)))


def future_tail(state,E):
    t,D,p=state[:3]
    x=(W-1)**(A(2)/3);y=(W+1)**(A(2)/3)
    minimum=(x*y*(x+y)).sqrt()
    breadth=(2*(E-potential(W,minimum))).sqrt()
    cap=-2/E
    lower=A(".75")
    impulse=2*W/(lower*D)+row_bound(W-breadth,W+breadth)/(lower*(D-cap))
    assert D>cap and p-impulse>lower and W-p-impulse>1 and W-breadth>1
    return dict(maximum_pair_lag=iv.bounds(cap),pair_speed_excursion=iv.bounds(breadth),
                recession_floor=iv.bounds(lower),impulse=iv.bounds(impulse),third_speed_floor=iv.bounds(W-p-impulse))


def turning(E,lo,hi,rising):
    lo=A(lo);hi=A(hi)
    for _ in range(130):
        mid=(lo+hi)/2
        value=potential(W,mid)-E
        if value.contains(0):break
        if (value>0)==rising:hi=mid
        else:lo=mid
    assert (potential(W,lo)-E>0)!=rising and (potential(W,hi)-E>0)==rising
    return lo.union(hi)


def periodic(D,E,args):
    dmin=turning(E,1,5,False);dmax=turning(E,6,12,True)
    def rhs(t,s):return [s[1],F(W,s[0])]
    t=A(0);state=[D,W-V];h=A(1)/64
    seen_negative=False;cross=[]
    for i in range(4800):
        previous=state
        state,box,coeff,_=iv.validated_step(rhs,t,state,h,args.order,pad_floor=A(".0001"))
        if state[1]<0:seen_negative=True
        if seen_negative and box[1]>0 and previous[0]<D and state[0]>D:
            lo=A(0);hi=h
            for _ in range(70):
                m=(lo+hi)/2;diff=iv.polynomial(coeff[0],m)-D
                if diff>0:hi=m
                elif diff<0:lo=m
                else:break
            cross.append(t+lo.union(hi));break
        t+=h
    assert cross and dmin<D and D<dmax and E<0
    return dict(minimum=iv.bounds(dmin),maximum=iv.bounds(dmax),period=iv.bounds(cross[0]))


def transverse_field(t,s):
    D,p,y,v,z,w=s
    coefficient=(f(D*inverse(W+1))+f(D*inverse(W-1)))*inverse(D)
    return [p,F(W,D),v,-coefficient*y,w,-coefficient*z]


def transverse_cycle(D,T,args):
    state=stepwise(transverse_field,[D,W-V,A(1),A(0),A(0),A(1)],T,3072,args.order)
    trace=state[2]+state[5]
    determinant=state[2]*state[5]-state[3]*state[4]
    assert determinant.contains(1)
    return dict(trace=iv.bounds(trace),determinant=iv.bounds(determinant))


def run(args):
    D,P=contact(args);bridge=incoming_bridge(D,P,args);old=old_vars(bridge)
    future=[TC,D,P,A(0),D,W-V,A(0),D,W-V]
    print("second passage lag",iv.bounds(D),"E",iv.bounds(potential(W,D)+(W-V)**2/2),
          "prior root join t",iv.bounds(bridge[0]),flush=True)
    record=dict(second_lag=iv.bounds(D),second_lag_speed=iv.bounds(P),E=iv.bounds(potential(W,D)+(W-V)**2/2))
    if args.branch=="past":
        t=A(0)
        for end,step in [(8,1/32),(24,1/16),(64,1/8),(200,1/4),(512,1.),(2048,2.),(8192,8.)]:
            n=round((end-float(t.mid()))/step);old=stepwise(lambda t,v:earlier(v),old,A(end)-t,n,args.order,inspect_old);t=A(end)
            print("earlier",end,*[iv.bounds(v) for v in old[:2]],"source",*[iv.bounds(v) for v in old[3:5]],flush=True)
        record.update(t=iv.bounds(t),state=[iv.bounds(v) for v in old],tail=ancient_tail(old,t,bridge[0]))
    elif args.branch=="future":
        t=A(0)
        for end,step in [(8,1/64),(24,1/64),(50,1/32),(100,1/32)]:
            def inspect(box,previous):
                physical_bounds(box,outgoing(box),[(2,-1),(2,1)],1,previous)
            n=round((end-float(t.mid()))/step);future=stepwise(lambda t,v:outgoing(v),future,A(end)-t,n,args.order,inspect);t=A(end)
            print("future",end,*[iv.bounds(v) for v in future[1:3]],flush=True)
        record.update(t=iv.bounds(t),state=[iv.bounds(v) for v in future],tail=future_tail(future,potential(W,D)+(W-V)**2/2))
    elif args.branch=="period":record.update(orbit=periodic(D,potential(W,D)+(W-V)**2/2,args))
    elif args.branch=="transverse":
        raw=json.loads(args.period.read_text())["orbit"]["period"]
        T=A(str(raw[0])).union(A(str(raw[1])))
        orbit=json.loads(args.period.read_text())["orbit"];d0=A(str(orbit["minimum"][0])).union(A(str(orbit["minimum"][1])))
        half=stepwise(transverse_field,[d0,A(0),A(1),A(0),A(0),A(1)],T/2,2048,args.order)
        assert half[1].contains(0) and (half[2]*half[5]-half[3]*half[4]).contains(1)
        trace=2+4*half[3]*half[4]
        record.update(transverse_half_return=iv.bounds(trace),transverse=transverse_cycle(D,T,args))
    with args.out.open('x') as f_:json.dump(record,f_,indent=2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--branch',choices=['past','future','bridge','period','transverse'])
    p.add_argument('--period',type=Path);p.add_argument('--order',type=int,default=12);p.add_argument('--out',type=Path)
    a=p.parse_args();ctx.prec=192;ctx.cap=a.order+2
    if a.controls:controls()
    else:run(a)
