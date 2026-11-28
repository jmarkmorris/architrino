"""Outward-rounded first-birth and overtaking enclosures for the .995 / gap-six release.

Uses Arb balls. The first section uses monotone quadrature and a trapping chart,
then scalar quadrature. The receiver's emission-clock ODE is enclosed by a
second-order interval Taylor step with an independently checked Picard box.
"""
import argparse
import json
import math
from pathlib import Path

from flint import arb, ctx


ctx.prec = 112
A = arb
ZERO, ONE = A(0), A(1)
D = A(6)
J = A(1)/200
U = 1-J
K = 1+U


def preparation(gap_width, drift_width, gap_center='6', drift_center='0.995'):
    global D, J, U, K
    dg, du = A(gap_width), A(drift_width)
    if dg < 0 or du < 0:
        raise ValueError('Preparation half widths must be nonnegative')
    D = A(gap_center) + dg.union(-dg)
    U = A(drift_center) + du.union(-du)
    J, K = 1-U, 1+U
    if not (J > 0 and U > 0 and D > 0):
        raise ValueError('A positive gap and positive subwake drift are required')
    return {'initial_gap': bounds(D), 'initial_drift': bounds(U),
            'gap_center_exact': gap_center, 'drift_center_exact': drift_center,
            'gap_half_width_exact': gap_width, 'drift_half_width_exact': drift_width}


def hull(x, y):
    return x.union(y)


def low(x): return math.nextafter(float(x.lower()), -math.inf)
def high(x): return math.nextafter(float(x.upper()), math.inf)
def bounds(x): return [low(x), high(x)]


def f(x):
    s = 1+x*x
    return x/(s*s.sqrt())


def fp(x):
    s = 1+x*x
    return (1-2*x*x)/(s*s*s.sqrt())


def fpp(x):
    s = 1+x*x
    return 3*x*(2*x*x-3)/(s*s*s*s.sqrt())


def g(x):return 1/(1+x*x).sqrt()

def midpoint_cell(width, value, second):
    return width*value+width**3*second/24


def ordered_integral(fun, lo, hi, bins, decreasing=True):
    # Endpoint monotonicity is established by the calling proof.
    h=(hi-lo)/bins
    first=fun(lo); last=fun(hi)
    inner=sum((fun(lo+h*i) for i in range(1,bins)), ZERO)
    return hull(h*(inner+first), h*(inner+last))


def taylor_step(y,h,field,field_derivative,apriori):
    # apriori gives an initial box; the interval Picard inclusion is checked.
    window=hull(ZERO,h)
    box=[v+hull(-pad,pad) for v,pad in zip(y,apriori)]
    F=field(box)
    if not all(b.contains_interior(v+window*d) for b,v,d in zip(box,y,F)):
        raise ValueError('Picard box fails, decrease the step or enlarge the stated box')
    F0=field(y); dF=field_derivative(box)
    result=[v+h*d+h*h*dd/2 for v,d,dd in zip(y,F0,dF)]
    return result,box


def invariant_birth(time,wstar,amin,amax,star_u,steps,db):
    # h=u/t², w=u'/t; s is on the subwake pre-release-age-[0,b] path
    # until the self root reaches the affine preparation at u=star_u.
    H=hull(A('10.7'),A('11.2')); W=hull(A('21.5'),A('22.3'))
    tmax=A('0.0051')
    # Bound the fourth derivative of the incoming displacement on [0,b].
    # Dividing its Taylor expansions by y or y² is well conditioned at birth.
    dwhole=hull(db,D/K); awhole=hull(amin,amax)
    g3=fp(db)*J/(K*K)
    dprime=hull(ZERO,J/K)
    g4=fpp(dwhole)*dprime*dprime/K-fp(dwhole)*awhole/(K*K)
    def forcing(t,h):
        # Curvature extrema held over the entire incoming segment are
        # sufficient here. The inverse slope can be sharpened locally.
        aminus=amin.lower(); aplus=amax.upper()
        z=hull((2*h.lower()/aplus).sqrt(),(2*h.upper()/aminus).sqrt())
        for _ in range(2):
            y=t*z
            curvature=amax/2+g3*y/6+g4*y*y/24
            z=(h/curvature).sqrt()
        y=t*z; slope=amax+g3*y/2+g4*y*y/6
        dmax=t.upper()*(1+z.upper()); dmin=max(ZERO,t.lower())*(1+z.lower())
        # Correlated ratio (t+y)/G'(y), expressed in y/t. Monotone factors.
        Slo=(1+1/z.upper())/(slope.upper()*(1+dmax*dmax)**A('1.5'))
        Shi=(1+1/z.lower())/(slope.lower()*(1+dmin*dmin)**A('1.5'))
        recoil_coordinate=J*(time+t)+wstar+t*t*h
        partner=(D-recoil_coordinate)/K
        return hull(Slo,Shi)+f(partner)/K
    exterior=forcing(hull(ZERO,tmax),H)
    assert W.contains_interior(exterior)
    assert W.lower() > 2*H.lower() and W.upper() < 2*H.upper()
    assert tmax*tmax*H.lower() > star_u.upper()
    # Exact integral factors of (t² h)'=t w and (t w)'=F. The h weight
    # is one half the difference of the squares after integrating t dt.
    hbox=H; wbox=W; final=[]
    for i in range(steps):
        t0=tmax*i/steps; t1=tmax*(i+1)/steps
        # A local box may be tighter than the global invariant rectangle.
        # For the first substep, the limiting trace is known exactly.
        if i==0:
            rin=(1+(1+4/(amax*amax)).sqrt())/2
            wbox=amax*rin*rin; hbox=wbox/2
        hlocal=hbox; wlocal=wbox; slab=hull(t0,t1)
        # First use the global trapping rectangles, then contract the local
        # range using the exact variation-of-constants formulas.
        hlocal=H; wlocal=W
        ratio=t0/t1
        for _ in range(4):
            force=forcing(slab,hlocal)
            # Convex combination range, avoiding dependency of weights.
            def blend(a,b,k):
                return hull(a,k*a+(1-k)*b)
            wlocal=blend(wbox,force,ratio)
            hlocal=blend(hbox,wlocal/2,ratio*ratio)
        force=forcing(slab,hlocal)
        hnext=ratio*ratio*hbox+(1-ratio*ratio)*wlocal/2
        wnext=ratio*wbox+(1-ratio)*force
        # All preceding enclosures apply until first crossing, including a
        # partial last slab if the hypothetical incoming root leaves [0,b].
        if (slab*slab*hlocal).overlaps(star_u):
            isolated=(star_u/hlocal).sqrt()
            if slab.overlaps(isolated):final.append((slab.intersection(isolated),wlocal))
        if t1*t1*hnext.lower()>star_u.upper():break
        hbox,wbox=hnext,wnext
    if not final:raise ValueError('Self source joining time not bracketed')
    elapsed=final[0][0]; excess=final[0][0]*final[0][1]
    for slab,wlog in final[1:]:
        elapsed=hull(elapsed,slab); excess=hull(excess,slab*wlog)
    event_time=time+elapsed
    return event_time,J*event_time,J+excess


def make_birth_emission_fields(history):
    def values(y):
        q,tau,Y=y
        jac,jprime,external,partial_q,partial_tau=history(q,tau)
        speed=Y.sqrt()
        tauprime=jac/speed
        yprime=2*f(q+tau)+2*jac*external
        taunext=(jprime-jac*yprime/(2*Y))/speed
        ynext=2*fp(q+tau)*(1+tauprime)+2*jprime*external+2*jac*(partial_q+partial_tau*tauprime)
        return [ONE,tauprime,yprime],[ZERO,taunext,ynext]
    return lambda y:values(y)[0],lambda y:values(y)[1]


def emitter_first_birth(time,wstar,amin,amax,steps,db):
    # q=tb-s, tau=t-tb and Y=(v_A-1)^2. The known incoming arc gives
    # its front displacement G(q), Jacobian G'(q) and curvature G''(q).
    dwhole=hull(db,D/K); awhole=hull(amin,amax)
    g3=fp(db)*J/(K*K)
    dprime=hull(ZERO,J/K)
    g4=fpp(dwhole)*dprime*dprime/K-fp(dwhole)*awhole/(K*K)
    def history(q,tau):
        G=q*q*(amax/2+q*(g3/6+q*g4/24))
        jac=q*(amax+q*(g3/2+q*g4/6))
        jprime=amax+q*(g3+q*g4/2)
        d=(D-J*(time+tau)-wstar-G)/K
        factor=-fp(d)/(K*K)
        return jac,jprime,f(d)/K,factor*jac,factor*J
    field,second=make_birth_emission_fields(history)
    q0=ONE/1024
    qa=hull(ZERO,q0)
    trace=(amax+(amax**2+4).sqrt())/2
    H=trace+hull(A('-.0002'),A('.0002'))
    zeta=amax/trace+hull(A('-.000022'),A('.000022'))
    abar=amax+qa*(g3/2+qa*g4/6)
    ext=history(qa,qa*zeta)[2]
    factor=(1+(qa*(1+zeta))**2)**A('1.5')
    numerator=(1+zeta)/factor+abar*ext
    assert abar/H-zeta.lower()>0 and abar/H-zeta.upper()<0
    assert numerator/H.lower()-H.lower()>0 and numerator/H.upper()-H.upper()<0
    y=[q0,q0*zeta,(q0*H)**2]
    h=ONE/steps
    while y[0].upper()<time.lower():
        local=min(h,y[0].lower()/128)
        terminal=y[0].upper()+local.upper()>=time.lower()
        dt=time-y[0] if terminal else local
        q=y[0]
        pad=[2*dt.upper(),A('.25')*dt.upper(),4*dt.upper()*(q+dt.upper()+q0)]
        try:
            y,_=taylor_step(y,dt,field,second,pad)
        except ValueError as exc:
            raise ValueError(f'First upward emission-clock Picard box at q={bounds(q)}, dt={bounds(dt)}, state={[bounds(z) for z in y]}') from exc
        if terminal:break
    tj=time+y[1]
    return tj,J*tj,J+y[2].sqrt()


def first_and_stale(bins,steps,qbins,chart):
    d0=D/K
    def d_of_p(p):return (1/(g(d0)+p*p/2)**2-1).sqrt()
    db=d_of_p(J); time=ordered_integral(lambda p:K/f(d_of_p(p)),ZERO,J,bins)
    # K(d0-db) rationalized before interval evaluation, retaining its
    # second-order vanishing in J uniformly over a range of preparations.
    g0=g(d0); gb=g0+J*J/2
    Ab=K*J*J*(gb+g0)/(2*g0*g0*gb*gb*(d0+db))
    assert db > 1 and K*time+Ab < D
    a=f(db)/K; Wb=Ab-J*time
    first_radius0= -Wb
    if chart=='emitter':
        tj,aj,pj=emitter_first_birth(time,Wb,f(d0)/K,a,steps,db)
    else:
        tj,aj,pj=invariant_birth(time,Wb,f(d0)/K,a,first_radius0,steps,db)
    assert aj<ONE and K*tj+aj<D
    # Choose X_rel=1 as an intermediate integration checkpoint.
    e=pj*pj/2+g(aj/J)-g((D-aj)/K)
    def inv_speed(x):
        p2=2*(e-g(x/J)+g((D-x)/K))
        if not p2>0:raise ValueError('Autonomous edge speed is not bounded positive')
        return 1/p2.sqrt()
    def elapsed(lo,hi):
        # The midpoint Taylor remainder encloses each whole integration cell.
        h=(hi-lo)/qbins
        total=ZERO
        for i in range(qbins):
            left=lo+h*i; cell=hull(left,left+h); mid=left+h/2
            inv=inv_speed(cell); rate=f(cell/J)/J+f((D-cell)/K)/K
            slope=fp(cell/J)/(J*J)-fp((D-cell)/K)/(K*K)
            second=3*rate*rate*inv**5-slope*inv**3
            total+=midpoint_cell(h,inv_speed(mid),second)
        return total
    # Concentrate quadrature points near the stiff change at x~J.
    checkpoint=tj
    edge=aj
    for marker in ('0.001','0.002','0.004','0.008','0.016','0.032','0.064','0.128','0.256','0.512','1'):
        nxt=A(marker)
        if nxt<=edge.upper():continue
        checkpoint+=elapsed(edge,nxt);edge=nxt
    assert K*checkpoint+1 < D
    # t at first receipt of source B's release obeys a=6-K*t.
    def time_at(a):return checkpoint+elapsed(ONE,a)
    # Bound each edge of the root even when the time quadrature has width.
    def half(choose_upper):
        l=ONE;r=D.upper()
        for _ in range(40):
            m=(l+r)/2
            val=K*time_at(m)+m-D
            if (val.upper() if choose_upper else val.lower())>0:r=m
            else:l=m
        return l if choose_upper else r
    apos=hull(half(True),half(False)); tb=(D-apos)/K
    recv_speed=U+1/inv_speed(apos)
    return {'first_time':bounds(time),'first_rate':bounds(a),'first_radius':bounds(db),
            'first_trace':bounds(a*((1+(1+4/(a*a)).sqrt())/2)**2),
            'self_old_time':bounds(tj),'self_old_relative_position':bounds(aj),
            'self_old_relative_speed':bounds(pj),'autonomous_energy':bounds(e),
            'relative_1_time':bounds(checkpoint),'first_B_emission_at_release_reception':bounds(tb),
            'A_speed_at_first_B_emission':bounds(recv_speed)},tb,recv_speed


def emitter_system(normal):
    def parts(y):
        b,p,d,P=y
        q=U+p-normal; root=(2*P).sqrt()
        z=(b+(normal-U)*d)/J
        S=f(z)/J; accelB=-f(b/J)/J
        dd=q/root-1; dP=q*S+f(d)
        return q,root,z,S,accelB,dd,dP
    def field(y):
        b,p,d,P=y; q,root,z,S,accelB,dd,dP=parts(y)
        return p,accelB,dd,dP
    def second(y):
        b,p,d,P=y; q,root,z,S,accelB,dd,dP=parts(y)
        return (accelB,-fp(b/J)*p/(J*J),accelB/root-q*dP/(root**3),
                accelB*S+q*fp(z)*(p+(normal-U)*dd)/(J*J)+fp(d)*dd)
    return field,second


def admissible(y,n):
    b,p,d,P=y
    assert (2*P).sqrt()+n>1 and -1<U+p and U+p<1
    assert b+(n-U)*d>0
    assert D+A(1)>b and b>D-A(1)


def emitter_clock(tb,speed,bins,envelope_step):
    h=ONE/bins
    rates=(A('.003'),A('.0003'),A('1.2'),A('.55')) if J < A('.01') else (A('.025'),A('.003'),A('1.3'),A('.75'))
    pads=[h*v for v in rates]
    s=ZERO;y=[D,ZERO,tb,(speed+1)**2/2];fminus,dminus=emitter_system(-1)
    envelope=[]
    def add_envelope(n,ss,box):
        b,p,d,P=box
        envelope.append([n,*bounds(ss+d),*bounds(b-J*ss+(n-1)*d),*bounds(b+K*ss+(n+1)*d),
                         *bounds(n+(2*P).sqrt())])
    # A derivative-bounded terminal step is used only after a sign bracket.
    for i in range(5*bins):
        nxt,box=taylor_step(y,h,fminus,dminus,pads);admissible(box,-1)
        assert fminus(box)[2]<0
        if envelope_step and s+h>A('3'):
            add_envelope(-1,hull(s,s+h),box)
        if nxt[2].lower()<=0:
            # A wider tube around the current time covers every possible
            # crossing if the input state enclosure straddles several steps.
            slope=fminus(box)[2]
            horizon=2*(y[2].upper()/(-slope.upper())+h)
            broadpads=[horizon*v for v in rates]
            _,broad=taylor_step(y,horizon,fminus,dminus,broadpads)
            dh=fminus(broad)[2]; dc=-y[2]/dh
            assert dc>0 and dc<horizon
            ev,_=taylor_step(y,dc,fminus,dminus,broadpads)
            sc=s+dc;break
        y=nxt;s+=h
    else:raise ValueError('No first overtaking')
    b,p,d,P=ev; V=(2*P).sqrt()-1; assert V>1
    if envelope_step:add_envelope(-1,hull(s,sc),broad)
    result={'overtake_time':bounds(sc),'overtake_x':bounds(U*sc+b),'left_speed':bounds(V),
            'right_speed':bounds(U+p),'right_relative_x':bounds(b),'A_W_contact':bounds(b-J*sc)}
    fplus,dplus=emitter_system(1);y=[b,p,ZERO,(V-1)**2/2]
    # Keep the exact contact correlation s_c-b_d when integrating back to
    # the fixed output s=0: only the length of the final step is uncertain.
    r=ZERO
    while (r+h).upper()<sc.lower():
        nxt,box=taylor_step(y,-h,fplus,dplus,pads);admissible(box,1)
        if envelope_step:add_envelope(1,hull(sc-r,sc-r-h),box)
        y=nxt;r+=h
    remaining=sc-r
    finalpads=[remaining.upper()*v for v in rates]
    y,box=taylor_step(y,-remaining,fplus,dplus,finalpads);admissible(box,1)
    if envelope_step:add_envelope(1,hull(ZERO,remaining),box)
    b,p,d,P=y;V=1+(2*P).sqrt()
    # s=0 => B source is exactly at its release position; derive directly.
    result.update({'A_two_ancient_time':bounds(d),'A_two_ancient_x':bounds(D+d),
                   'A_two_ancient_speed':bounds(V),'returned_B_position_check':bounds(b),
                   'returned_B_velocity_check':bounds(p)})
    assert b.contains(D) and p.contains(ZERO)
    if envelope_step:
        elapsed=d-sc
        contact=hull(A(result['A_W_contact'][0]),A(result['A_W_contact'][1]))
        vb=hull(A(result['right_speed'][0]),A(result['right_speed'][1]))
        guard=A('.98') if J<A('.01') else U.lower()-A('.1')
        front_band=contact-hull(ZERO,elapsed.upper()*(1-guard))
        prior=[row for row in envelope if row[0]==-1]
        assert A(prior[0][4]) < front_band.lower()
        candidates=[A(row[7]) for row in prior if A(row[4]) >= front_band.lower()
                    and A(row[3]) <= front_band.upper()]
        assert candidates
        minimum=min(candidates)
        peak=2/(3*A(3).sqrt())
        assert minimum > 1 and vb.upper()+peak*elapsed.upper()/2 < 1
        lower=vb.lower()-elapsed.upper()*(peak/(minimum-1)+J/front_band.lower()**2)
        assert lower > guard
        result['postcontact_guard']={'time_elapsed':bounds(elapsed),'B_forward_source_clock':bounds(front_band),
            'minimum_A_speed_for_negative_young_row':low(minimum),'lower_B_speed':low(lower),
            'upper_B_speed':high(vb.upper()+peak*elapsed.upper()/2)}
    return result,envelope


def known():
    h=ONE/128
    val=ordered_integral(lambda x:1/(1+x),ZERO,ONE,128)
    assert val.contains(A(2).log())
    y=[ZERO,ONE]
    for i in range(128):
        y,_=taylor_step(y,h,lambda v:[v[1],-v[0]],lambda v:[-v[0],-v[1]],[2*h,2*h])
    assert y[0].contains(A(1).sin()) and y[1].contains(A(1).cos())
    cubic=midpoint_cell(ONE,A(1)/4,A(2))
    assert cubic.contains(ONE/3)
    assert fpp(ONE).overlaps(-3/(A(8)*A(2).sqrt()))
    params=preparation('0.00001','0.00000001')
    assert D.contains(A('5.99999')) and D.contains(A('6.00001'))
    assert U.contains(A('0.99499999')) and U.contains(A('0.99500001'))
    assert J.contains(A('0.00499999')) and J.contains(A('0.00500001'))
    shifted=preparation('0.01','0.0001','5.99','0.9949')
    assert D.contains(A('5.98')) and D.contains(A(6))
    assert U.contains(A('0.9948')) and U.contains(A('0.995'))
    preparation('0','0')
    # Analytic manufactured emission-clock branch tau=q/2 and Y=4q^2.
    def reference(q,tau):
        alpha=ONE*3/2
        return q,ONE,4-f(alpha*q)/q,f(alpha*q)/(q*q)-alpha*fp(alpha*q)/q,ZERO
    emitted,curvature=make_birth_emission_fields(reference)
    for q in (ONE/8,ONE/2,ONE):
        solution=[q,q/2,4*q*q]
        slope=emitted(solution);bend=curvature(solution)
        assert slope[1].contains(ONE/2) and slope[2].contains(8*q)
        assert bend[1].contains(ZERO) and bend[2].contains(8)
    return {'control':'passed','log2':bounds(val),'sin1':bounds(y[0]),'cos1':bounds(y[1]),
            'quadratic_integral':bounds(cubic),'parameter_enclosure_control':params,
            'shifted_center_control':shifted,'emission_clock_known_curvature':bounds(bend[2])}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('action',choices=('known','prefix'))
    parser.add_argument('--output',type=Path,required=True);parser.add_argument('--control',type=Path)
    parser.add_argument('--bins',type=int,default=512);parser.add_argument('--refine',type=int,default=1);parser.add_argument('--envelope',type=Path)
    parser.add_argument('--gap-half-width',default='0')
    parser.add_argument('--drift-half-width',default='0')
    parser.add_argument('--gap-center',default='6')
    parser.add_argument('--drift-center',default='0.995')
    parser.add_argument('--birth-coordinate',choices=('receiver','emitter'),default='receiver')
    args=parser.parse_args()
    if args.action=='known':data=known()
    else:
        if not args.control or 'parameter_enclosure_control' not in json.loads(args.control.read_text()):raise SystemExit('Run known first')
        params=preparation(args.gap_half_width,args.drift_half_width,args.gap_center,args.drift_center)
        data,tb,speed=first_and_stale(4096*args.refine,2048*args.refine,512*args.refine,args.birth_coordinate)
        later,rows=emitter_clock(tb,speed,args.bins,args.envelope is not None);data.update(later)
        if args.envelope:args.envelope.write_text(json.dumps({**params,'columns':['normal','t_min','t_max','W_min','W_max','H_min','H_max','v_min','v_max'],'rows':rows},separators=(',',':'))+'\n')
        data.update({**params,'clock_step':1/args.bins,'arb_bits':ctx.prec,'birth_coordinate':args.birth_coordinate})
    args.output.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n');print(data)


if __name__=='__main__':main()
