"""Reconstruct the per-hit radial response from the freely moving pair."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'braid-program' / 'smooth_superwake_flight_20261123'))
from satellites import cone_rows


def position(U, gap, y=0.0):
    return cone_rows(U, np.array([-gap, y, 0.0]))[0][:2]


def measured_frequency(rhs, initial, coordinate, frequency_guess):
    # Evolve four-dimensional relative state in a clock scaled by a trial
    # frequency. Only successive directed zero-crossings determine the result.
    def zero(t, state):
        return state[coordinate]

    zero.direction = -1
    run = solve_ivp(rhs, (0, 9*np.pi), initial, events=zero, method='DOP853',
                    rtol=4e-11, atol=4e-12, max_step=.3)
    if not run.success or len(run.t_events[0]) < 4:
        raise ArithmeticError('insufficient full crossings')
    return 2*np.pi*frequency_guess / np.mean(np.diff(run.t_events[0]))


def event_orbit(U, gap, axis, amplitude):
    displacement = amplitude * gap / (U if axis == 1 else 1)
    unit = np.eye(2)[axis]
    shifted = np.array([-gap, 0.0]) + unit * displacement
    raw = position(U, -shifted[0], shifted[1])
    trial = np.sqrt(-raw[axis]/displacement)
    if not np.isfinite(trial):
        raise ArithmeticError('unresolved small oscillation')

    def rhs(t, state):
        x, y = np.array([-gap, 0.0]) + displacement*state[:2]
        acc = position(U, -x, y)
        return np.r_[state[2:], acc/(displacement*trial*trial)]

    return measured_frequency(rhs, np.r_[unit, 0., 0.], axis, trial)


def measured_gap(U):
    def acceleration(gap):
        return position(U, gap)[0]
    return brentq(acceleration, (U-1)*.01, (U+1)*16., xtol=2e-14)


def eom_response(binary, U, gap, offset):
    command = [str(binary), '--translating',str(U),str(gap),str(offset),'1e-13']
    result = subprocess.run(command, text=True, capture_output=True, check=True)
    row = next(csv.DictReader(StringIO(result.stdout)))
    if [int(row[k]) for k in ['self_leader','self_trailer','into_leader','into_trailer']] != [0,0,0,2]:
        raise ArithmeticError('unexpected causal rows')
    return [-float(row['ay_hi'])/offset, -float(row['ay_lo'])/offset]


def study(job):
    U, eps, binary = job
    gap = measured_gap(U)
    axial, sideways = [event_orbit(U,gap,axis,eps) for axis in (0,1)]
    height = gap*gap*sideways*sideways/(2*U)
    short, long = gap/(U+1), gap/(U-1)
    response = [height/r for r in [short,long]]
    exact = [r/(1+r*r)**1.5 for r in [short,long]]
    # The longitudinal frequency provides a third observable. Estimate dD/dU
    # and dP/dU from two further independently located equilibria.
    h = min(U-1, 1.)*2e-4
    sides = []
    for u in (U-h,U+h):
        d = measured_gap(u)
        w = event_orbit(u,d,1,eps)
        sides.append((d,d*d*w*w/(2*u)))
    slope, height_slope = (np.array(sides[1])-sides[0])/(2*h)
    axial_prediction = -height_slope*(long-short)/(gap*(slope-long)*(slope-short))
    r = dict(U=U, fractional_amplitude=eps, equilibrium_gap=gap, axial_frequency=axial,
             transverse_frequency=sideways, radii=[short,long], recovered_magnitudes=response,
             relative_errors=[v/a-1 for v,a in zip(response,exact)],
             axial_squared_consistency_error=axial_prediction/(axial*axial)-1)
    if binary:
        offset=eps*gap/U
        r['independent_eom_transverse_stiffness_at_offset']=eom_response(binary,U,gap,offset)
    return r


def controls():
    def harmonic(t,v):
        return [v[1],-v[0]]
    assert abs(measured_frequency(harmonic,[1,0],0,2.5)-2.5)<1e-10
    # Manufactured normal response f(r)=2/r at the two ages 1 and 3.
    # At U=2, D=3, summing the two transverse rows gives 8/9.
    height=3**2*(8/9)/(2*2)
    assert height==2 and height/1==2 and height/3==2/3
    assert abs(position(2.,3.)[0]-(-3/10**1.5+1/(3*8**.5)))<1e-14
    print('Known oscillator frequency, two equal-height inverse-distance rows, and signed two-root control passed')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--eom',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--workers',type=int,default=4)
    a=p.parse_args()
    if a.controls:
        controls()
        return
    speeds=[1.015625,1.0625,1.25,1.5,2.,3.,5.,8.,12.]
    jobs=[(u,amp,a.eom) for u in speeds for amp in (1e-3,1e-4,2e-5)]
    with ProcessPoolExecutor(a.workers) as pool, a.out.open('x') as out:
        for r in pool.map(study,jobs):
            print(json.dumps(r),file=out,flush=True)


if __name__=='__main__':
    main()
