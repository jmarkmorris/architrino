"""Independent ascending-wake, overtaking and second-wake audit from two affine subwake pasts."""
import argparse
import json
from math import exp, log, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq


U0 = .995
J = 1-U0
K = 1+U0
D = 6.


def f(d):
    return d/(1+d*d)**1.5


def g(d):
    return 1/sqrt(1+d*d)


def solve(function, times, initial, tol, event=None, max_step=np.inf):
    out=solve_ivp(function, times, initial, method='DOP853', rtol=tol,
                  atol=tol*1e-3, dense_output=True, events=event, max_step=max_step)
    if not out.success:
        raise RuntimeError(out.message)
    return out


def inverse(fun, target, lo, hi):
    return brentq(lambda s: fun(s)-target, lo, hi, xtol=2e-14, rtol=1e-15)


def logbirth(a, selfvalue, external, start, end, tol):
    ratio=(1+sqrt(1+4/a**2))/2
    B=a*ratio**2
    def ode(log_age, hw):
        tau=exp(log_age); h,w=hw
        u=tau*tau*h
        return w-2*h, external(tau,u)+selfvalue(tau,h)-w
    result=solve(ode,(log(start),log(end)),[B/2,B],tol)
    def sample(dt):
        if dt==0:
            return 0.,0.
        if dt<start:
            return B*dt*dt/2,B*dt
        h,w=result.sol(log(dt))
        return dt*dt*h,dt*w
    return B,sample


def known():
    # The same two monotone null-coordinate inversions used at overtaking
    # have exact affine roots for a source whose path is X=2s.
    s_plus=inverse(lambda s:s,9.,0.,11.);s_minus=inverse(lambda s:3*s,29.,0.,11.)
    assert abs(s_plus-9)<1e-14 and abs(s_minus-29/3)<1e-14
    a=1/sqrt(2); B=4*a; r=2.
    def control_self(dt,h):
        z=sqrt(2*h/a)
        return (1+1/z)/(a*(1+(dt*(1+z))**2)**1.5)
    def control_ext(dt,u):
        return B-(1+1/r)/(a*(1+(dt*(1+r))**2)**1.5)
    out,profile=logbirth(a,control_self,control_ext,1e-7,.02,1e-12)
    u,w=profile(.02)
    assert abs(out-B)<1e-14 and abs(w-B*.02)<2e-13 and abs(u-B*.02**2/2)<2e-13
    return {'control':'passed','linear_two_emissions':[s_plus,s_minus],
            'known_quadratic_excess_at_0.02':[u,w],'trace':B}


def audit(tol, start, max_step):
    horizon=35.; switch=.015
    def pre_left(t, ap):
        return ap[1],f((D-ap[0])/K)/K
    def first(t,ap): return ap[1]-J
    first.terminal=True;first.direction=1
    left_pre=solve(pre_left,(0,.5),(0,0),tol,first)
    b,=left_pre.t_events[0];Ab=left_pre.y_events[0][0][0];Wb=Ab-J*b
    db=(D-Ab)/K; acceleration=f(db)/K
    # Backward coordinate from the event avoids subtracting two nearly
    # coincident absolute positions to invert the newborn self root.
    def old_g_rhs(y,G):return G[1],f(db+(J*y-G[0])/K)/K
    old_g=solve(old_g_rhs,(0,b),(0.,0.),tol,max_step=b/16)
    # The old right worldline through overtaking has exactly one affine source.
    right_pre=solve(lambda t,av:(av[1],-f(av[0]/J)/J),(0,horizon),(D,0.),tol,max_step=.25)
    def right(s):return (D,0.) if s<0 else right_pre.sol(s)
    def partner_into_left(t,A):
        R=right(t)[0]; W=A-J*t
        if A < R:
            label=K*t+A
            s=(label-D)/K if label<=D else inverse(lambda z:K*z+right(z)[0],label,0,t)
            return s,1+U0+right(s)[1],1
        if W >= D:
            s=(D-W)/J
        else:
            s=inverse(lambda z:right(z)[0]-J*z,W,0,t)
        return s,J-right(s)[1],-1
    def self_source(tau,h):
        u=tau*tau*h
        if u>=-Wb:
            s=-(u+Wb)/J
            return s,J
        # Scale y by tau to retain near-endpoint accuracy.
        z0=sqrt(2*h/acceleration)
        bound=min(b/tau,2*z0)
        while old_g.sol(tau*bound)[0]/tau**2 < h and bound < b/tau:
            bound=min(b/tau,2*bound)
        z=inverse(lambda z:old_g.sol(tau*z)[0]/tau**2,h,0,bound)
        y=tau*z
        return b-y,old_g.sol(y)[1]
    def self_row(tau,h):
        s,den=self_source(tau,h)
        return f(tau+(b-s))/den
    def known_ext(tau,u):
        t=b+tau;A=J*t+Wb+u;s,den,sign=partner_into_left(t,A)
        return sign*f(t-s)/den
    B,initial_post=logbirth(acceleration,self_row,known_ext,start,switch,tol)
    ub,up=initial_post(switch)
    def history_rhs(t,uv):
        tau=t-b;u,w=uv
        return w,known_ext(tau,u)+self_row(tau,u/tau**2)
    def crossing(t,uv): return J*t+Wb+uv[0]-right(t)[0]
    crossing.direction=1
    left_post=solve(history_rhs,(b+switch,horizon),(ub,up),tol,crossing,max_step=max_step)
    if len(left_post.t_events[0])!=1:raise ValueError('Wrong number of first overtakes')
    c,=left_post.t_events[0]
    def left(t):
        if t<0:return 0.,0.
        if t<=b:return left_pre.sol(t)
        tau=t-b
        u,w=initial_post(tau) if tau<switch else left_post.sol(t)
        return J*t+Wb+u,J+w
    def WA(s):return left(s)[0]-J*s
    def HA(s):return K*s+left(s)[0]
    def right_rows(t,R):
        W=R-J*t
        if W<=0:raise RuntimeError('Ancient forward source did not stay in affine left past')
        old=-W/J
        rows=[(old,J,-1)]
        A=left(t)[0]
        if R<A:
            younger=inverse(WA,W,b,t)
            recent=inverse(HA,K*t+R,0,t)
            rows.extend(((younger,left(younger)[1]-J,-1),(recent,K+left(recent)[1],1)))
        return rows
    def second(t,rv):return rv[1]-J
    second.terminal=True;second.direction=1
    def right_rhs(t,rv):
        return rv[1],sum(sign*f(t-s)/den for s,den,sign in right_rows(t,rv[0]))
    right_post=solve(right_rhs,(c,horizon),right(c),tol,second,max_step=max_step)
    if len(right_post.t_events[0])!=1:raise ValueError('Second upward event not found')
    b2,=right_post.t_events[0]; Rb2=right_post.y_events[0][0][0]
    a2=right_rhs(b2,(Rb2,J))[1];B2=a2*((1+sqrt(1+4/a2**2))/2)**2
    ledger=[{'s':float(s),'d':float(b2-s),'den':float(den),'a':float(sign*f(b2-s)/den)}
            for s,den,sign in right_rows(b2,Rb2)]
    # Explicit independent first-integral references for the first event.
    end_radius=sqrt(1/(g(D/K)+J*J/2)**2-1)
    # Use the left velocity increment as the integration coordinate, avoiding
    # the square-root turning singularity of position quadrature at release.
    exact_time=quad(lambda w: K/f(sqrt(1/(g(D/K)+w*w/2)**2-1)),0,J,epsabs=1e-14)[0]
    first_ref=abs(b-exact_time)
    if first_ref>1e-11 or abs(db-end_radius)>1e-12:
        raise ValueError('First exact release integral disagrees')
    # Check sign and root-count margins throughout each required segment.
    before=np.linspace(0,b,61);after=np.linspace(b+1e-4,b2,1501)
    bs=np.linspace(c,b2,1001)[1:]
    min_excess=min(left(s)[1]-J for s in after)
    min_branch=min(r[1] for t in bs for r in right_rows(t,right_post.sol(t)[0]))
    min_Ain=max(-1.0,min(U0+left(t)[1] for t in after))
    return {'tol':tol,'birth_start':start,'max_step':max_step,'initial_ledger':{
                'left_partner_source':-D/K,'right_partner_source':-D/J},
            'first_time':float(b),'first_x':float(U0*b+Ab),'first_radius':float(db),
            'first_incoming':float(acceleration),'first_outgoing':float(B),
            'first_exact_time':exact_time,'overtake_time':float(c),'overtake_x':float(U0*c+right(c)[0]),
            'overtake_left_v':float(U0+left(c)[1]),'overtake_right_v':float(U0+right(c)[1]),
            'second_time':float(b2),'second_x':float(U0*b2+Rb2),'second_incoming':float(a2),
            'second_outgoing':float(B2),'second_ledger':ledger,'left_x_at_second':float(U0*b2+left(b2)[0]),
            'min_sampled_left_excess_after_first':float(min_excess),
            'min_sampled_postcontact_right_partner_jac':float(min_branch),
            'min_sampled_left_speed':float(min_Ain),'prescribed_left_pre_samples':len(before)}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('action',choices=('known','audit'))
    parser.add_argument('--output',required=True,type=Path);parser.add_argument('--control',type=Path)
    parser.add_argument('--tol',type=float,default=2e-12);parser.add_argument('--birth-start',type=float,default=1e-7)
    parser.add_argument('--max-step',type=float,default=.08);args=parser.parse_args()
    if args.action=='known': data=known()
    else:
        if not args.control or json.loads(args.control.read_text()).get('control')!='passed':raise SystemExit('Run known first')
        data=audit(args.tol,args.birth_start,args.max_step)
    args.output.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n');print(args.output)


if __name__=='__main__':main()
