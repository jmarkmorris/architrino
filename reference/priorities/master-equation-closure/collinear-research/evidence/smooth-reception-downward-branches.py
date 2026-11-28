"""Numerical one-sided histories for the two traces of the strongly decelerating prepared pair."""
import argparse
import json
from math import sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp, solve_ivp


J = .1


def f(x):
    return x/(1+x*x)**1.5


def fp(x):
    return (1-2*x*x)/(1+x*x)**2.5


def g(x):
    return 1/sqrt(1+x*x)


def solve_branch(branch, start, end, known):
    if known:
        a = 4/sqrt(3)
        exact_incoming = lambda y: (a*y*y/2, a*y)
    else:
        db = sqrt(1/(g(.7)-(.11**2-.1**2)/2)**2-1)
        a = f(db)/J
        # G(y)=X_b-y-X(t_b-y), sourced by the affine trailer past.
        # Starting at the event avoids subtracting nearly equal coordinates.
        inc = solve_ivp(lambda y,u: (u[1],f(db-y-u[0]/J)/J),
                        (0.,2*end), (0.,0.), method='DOP853',rtol=1e-13,
                        atol=(1e-28,1e-22),dense_output=True,max_step=end/30)
        if not inc.success:
            raise ValueError(inc.message)
        exact_incoming = inc.sol

    r = (1+branch*sqrt(1-4/a**2))/2
    trace = a*r*r
    equilibrium = np.array([trace/2,trace])
    jacobian = np.array([[-2.,1.],[1/(a*a*r**3),-1.]])
    eigs, left = np.linalg.eig(jacobian.T)
    stable = np.real(left[:,np.real(eigs)<0]).T
    unstable = np.real(left[:,np.real(eigs)>0]).T
    if not len(unstable):
        # The stable two-dimensional case can have a complex eigenpair.
        # Both initial coordinates pin its two real stable components.
        stable = np.eye(2)

    def scaled_incoming(t, h):
        # Safeguarded monotone inversion of G(t*z)/t²=h over all mesh points.
        if np.any(h<=0):
            raise ValueError('Trial BVP left the positive chart')
        z = np.sqrt(2*h/a)
        for _ in range(6):
            value,derivative = exact_incoming(t*z)
            z -= (value/t**2-h)/(derivative/t)
        return z, exact_incoming(t*z)[1]

    def field(tau,state):
        t=np.exp(tau); h,w=state
        z, derivative = scaled_incoming(t,h)
        if known:
            exterior = trace+(1+1/r)/(a*(1+((1+r)*t)**2)**1.5)
        else:
            exterior = f(db+t-t*t*h/J)/J
        acceleration = exterior-f(t*(1+z))/derivative
        return np.vstack([w-2*h, acceleration-w])

    def boundary(left_state,right_state):
        return np.r_[stable@(left_state-equilibrium),unstable@(right_state-equilibrium)]

    mesh=np.linspace(np.log(start),np.log(end),75)
    initial=np.tile(equilibrium[:,None],(1,len(mesh)))
    sol=solve_bvp(field,boundary,mesh,initial,tol=1e-10,bc_tol=4e-14,max_nodes=1000)
    if not sol.success:
        raise ValueError(sol.message)
    probe=np.geomspace(start*10,end,90); states=sol.sol(np.log(probe))
    roots, derivative=scaled_incoming(probe, states[0]); y=probe*roots
    root_residual=float(np.max(abs(exact_incoming(y)[0]/probe**2-states[0])))
    min_speed_defect=float(np.min(probe*states[1]))
    if min_speed_defect<=0 or np.any(y<=0):
        raise ValueError('Lost outgoing subwake or incoming emission')
    t_show=1e-4
    hs,ws=sol.sol(np.log(t_show)); ac=field(np.array([np.log(t_show)]),
                                                   np.array([[hs],[ws]]))[1,0]+ws
    end_h,end_w=sol.sol(np.log(end))
    if known:
        c3=0.
    else:
        exterior_slope=fp(db)/J
        incoming_cubic=-exterior_slope/6
        c3=(exterior_slope+incoming_cubic*(2+3*r)/a**2)/(6-1/(a*a*r**3))
    return {'branch': branch, 'start':start, 'end':end, 'trace':trace,'incoming_rate':a,
            'ratio':r,'probe_time':t_show, 'probe_deceleration':float(ac),
            'expected_cubic':c3, 'cubic_from_probe_h':float((hs-trace/2)/t_show),
            'end_displacement_defect':float(end**2*end_h), 'end_velocity_defect':float(end*end_w),
            'root_residual_scaled':root_residual,'bvp_max_rms':float(max(sol.rms_residuals)),
            'minimum_probe_velocity_defect':min_speed_defect,'nodes':len(sol.x)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('known','branches'))
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--control',type=Path)
    args=parser.parse_args()
    if args.action=='known':
        rows=[solve_branch(b,1e-8,1e-3,True) for b in (-1,1)]
        for row,r in zip(rows,(.25,.75)):
            assert abs(row['ratio']-r)<1e-14
            assert abs(row['probe_deceleration']-4*r*r/sqrt(3))<2e-10
            assert abs(row['end_velocity_defect']-.001*4*r*r/sqrt(3))<2e-12
        data={'control':'passed','quadratic':rows}
    else:
        if not args.control or json.loads(args.control.read_text()).get('control')!='passed':
            raise SystemExit('First run known and supply the receipt')
        data=[solve_branch(b,start,1e-3,False) for b in (-1,1) for start in (1e-6,1e-8,1e-9)]
    args.output.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    print(args.output)


if __name__=='__main__':
    main()
