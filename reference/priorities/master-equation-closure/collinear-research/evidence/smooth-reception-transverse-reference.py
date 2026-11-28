"""Full absolute-time transverse-period matrix from the two affine leader emissions."""
import argparse
import json
from math import cos, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def g(radius):
    return 1/sqrt(1+radius**2)


def f(radius):
    return radius/(1+radius**2)**1.5


def coefficients(speed, gap):
    alpha, beta = speed-1, speed+1
    long, short = gap/alpha, gap/beta
    # Derivatives of the underlying geometry evaluated directly on-axis.
    return f(long)/alpha-f(short)/beta, (f(long)+f(short))/gap


def radial_v(speed, d):
    return g(d/(speed-1))-g(d/(speed+1))


def gaps(speed, fraction):
    a,b=(speed-1)**(2/3),(speed+1)**(2/3)
    center = sqrt(a*b*(a+b)); vmin=radial_v(speed,center)
    energy=vmin+fraction*min(-vmin, (speed-1)**2/2)
    upper=2*center
    while radial_v(speed,upper)<energy:
        upper*=2
    inner=brentq(lambda z: radial_v(speed,z)-energy,0,center,xtol=2e-14)
    outer=brentq(lambda z: radial_v(speed,z)-energy,center,upper,xtol=2e-14)
    return center,inner,outer,energy-vmin


def minimum(t, state):
    return state[1]


def maximum(t, state):
    return state[1]


minimum.terminal=True
minimum.direction=1
maximum.terminal=True
maximum.direction=-1


def monodromy(calculate, outer, deadline, rtol):
    def ode(t, state):
        d, v, y, z, yp, zp=state
        a, k=calculate(d)
        return v, a, yp, zp, -k*y, -k*z
    initial=(outer,0.,1.,0.,0.,1.)
    first=solve_ivp(ode, (0,deadline), initial, method='DOP853', rtol=rtol,
                    atol=rtol*.02, events=minimum)
    if len(first.t_events[0])!=1:
        raise ValueError('No inner turning event')
    half=float(first.t_events[0][0]); state=first.y_events[0][0]
    if half<=0 or state[0]>=outer:
        raise ValueError('Incorrect first turning event')
    second=solve_ivp(ode, (half,deadline), state, method='DOP853',rtol=rtol,
                     atol=rtol*.02, events=maximum)
    if len(second.t_events[0])!=1:
        raise ValueError('No outer return')
    end=float(second.t_events[0][0]); final=second.y_events[0][0]
    matrix=np.reshape(final[2:],(2,2))
    return {'period':end,'inner_time':half,'inner_gap':float(state[0]),'returned_outer':float(final[0]),
            'matrix':matrix.tolist(),'trace':float(np.trace(matrix)), 'det':float(np.linalg.det(matrix)),
            'steps':len(first.t)+len(second.t)-2,'rtol':rtol}


def known():
    omega=1.7; transverse=.31
    row=monodromy(lambda d: (-omega**2*(d-2),transverse**2),2.3,10,1e-12)
    assert abs(row['period']-2*pi/omega)<3e-11
    assert abs(row['trace']-2*cos(2*pi*transverse/omega))<1e-11
    assert abs(row['det']-1)<3e-11
    assert abs(row['inner_gap']-1.7)<3e-11
    return {'control':'passed','harmonic':row}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('known','orbits'))
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--control',type=Path)
    args=parser.parse_args()
    if args.action=='known':
        data=known()
    else:
        if not args.control or json.loads(args.control.read_text()).get('control')!='passed':
            raise SystemExit('First run known and supply the receipt')
        data=[]
        for speed, fraction in ((2.,.1),(1.885,.9875),(1.2,.5),(1.1,.01),(2.,.01),(4.,.1)):
            center,inner,outer,excess = gaps(speed,fraction)
            for tolerance in (2e-10,2e-12,1e-13):
                row=monodromy(lambda d: coefficients(speed,d),outer,1e4,tolerance)
                row.update({'U':speed,'beta':fraction,'center':center,'outer':outer,'inner_reference':inner,
                            'max_relative_speed':sqrt(2*excess)})
                data.append(row)
    args.output.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    print(args.output)


if __name__=='__main__':
    main()
