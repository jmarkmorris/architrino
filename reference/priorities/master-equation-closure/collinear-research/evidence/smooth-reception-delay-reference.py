"""Independent global polynomial reference for the smooth, sharp-root mirror pair.

Run the known controls and save their passing receipt before using `lobes`.
The positive contact lobe is solved as one polynomial boundary-value problem.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial import Chebyshev
from scipy.integrate import quad
from scipy.optimize import brentq, least_squares


DOMAIN = [0.0, 1.0]
ONE = Chebyshev([1.0], domain=DOMAIN)
X = Chebyshev.identity(domain=DOMAIN)
BASE = X * (ONE - X)
ENVELOPE = X * BASE


def radial(distance):
    return distance / (1.0 + distance * distance) ** 1.5


def emission(phase, p, y):
    """Invert s + x(s) = t - x(t) on the full retained lobe, in phase units."""
    if phase in (0.0, 1.0):
        return phase
    target = phase - p * y(phase)
    return brentq(lambda s: s + p * y(s) - target, 0., phase,
                  xtol=5e-15, rtol=9e-16)


def acceleration_basis(order):
    basis = [ENVELOPE * Chebyshev.basis(k, domain=DOMAIN) for k in range(order)]
    return basis


def solve_lobe(p, order, mode='delayed'):
    # y(theta) satisfies x(t) = p*T*y(t/T). Factorization imposes launch
    # speed p and both contact positions exactly, without a shooting process.
    basis = acceleration_basis(order)
    theta = (1 - np.cos(np.linspace(0, np.pi, order + 1))) / 2
    sample = (np.arange(2 * order) + .5) / (2 * order)
    target = (np.sin(np.pi * sample) / np.pi - BASE(sample)) / ENVELOPE(sample)
    initial = Chebyshev.fit(sample, target, deg=order-1, domain=DOMAIN)
    guess = np.r_[initial.coef, np.pi / np.sqrt(2)]

    def shape(coeff):
        return BASE + ENVELOPE * Chebyshev(coeff, domain=DOMAIN)

    def equation(unknown, derivative=False):
        period = unknown[-1]
        y = shape(unknown[:-1]); vel = y.deriv()
        if mode == 'harmonic':
            if derivative:
                columns = [phi.deriv(2)(theta) + 2*period**2*phi(theta) for phi in basis]
                return np.column_stack([*columns, 4*period*y(theta)])
            return y.deriv(2)(theta) + 2 * period**2 * y(theta)
        # The solver starts close to the harmonic lobe. All accepted curves
        # receive an independent off-grid check of orientation and speed.
        source = np.array([emission(float(t), p, y) for t in theta])
        distance = period * (theta - source)
        denom = 1+p*vel(source)
        f = radial(distance)
        if derivative:
            fp = (1-2*distance**2) / (1+distance**2)**2.5
            acc = y.deriv(2)(source)
            columns = []
            for phi in basis:
                ds = -p*(phi(theta)+phi(source))/denom
                ddenom = p*(phi.deriv()(source)+acc*ds)
                columns.append(phi.deriv(2)(theta) + period/p*(-period*fp*ds/denom-f*ddenom/denom**2))
            return np.column_stack([*columns, (f+distance*fp)/(p*denom)])
        return y.deriv(2)(theta) + period * f / (p * denom)

    result = least_squares(equation, guess, jac=lambda u: equation(u, derivative=True),
                           ftol=2e-13, xtol=2e-13, gtol=2e-13, max_nfev=200)
    y = shape(result.x[:-1]); yp = y.deriv(); ypp = yp.deriv()
    period = float(result.x[-1]); sampled = np.linspace(0, 1, 241)
    if not result.success or period <= 0:
        raise ValueError(f'Polynomial solve failed: {result.message}')
    fit_defect = np.max(np.abs(equation(result.x)))
    if fit_defect > 2e-7:
        raise ValueError(f'Collocation residual {fit_defect} exceeds the reference tolerance')
    ap_phase = brentq(yp, 0, 1)
    report = {'p': p, 'degree': int(y.degree()), 'duration': period,
              'next_contact_speed': float(-p * yp(1)), 'peak_displacement': float(p*period*y(ap_phase)),
              'apex_time': float(period * ap_phase), 'node_defect': float(fit_defect),
              'max_sampled_abs_speed': float(np.max(abs(p*yp(sampled))))}
    if mode == 'harmonic':
        report['off_grid_harmonic_defect'] = float(np.max(abs(ypp(sampled) + 2*period**2*y(sampled))))
        return report

    if report['max_sampled_abs_speed'] >= 1 or min(y(sampled[1:-1])) <= 0:
        raise ValueError('Sampled curve leaves the strictly subwake positive-lobe domain')

    def diagnostics(phase):
        s = emission(phase, p, y); d = period * (phase-s)
        v = p*yp(phase); vs = p*yp(s)
        a = -radial(d)/(1+vs)
        work = .5 * period * (-a) * (vs-v)
        return abs((s+p*y(s))-(phase-p*y(phase))), abs(p/period*ypp(phase)-a), work

    readings = np.array([diagnostics(float(t)) for t in sampled]); q = report['next_contact_speed']
    gain = (q*q-p*p)/2
    work = quad(lambda phase: diagnostics(phase)[2], 0, 1, epsabs=2e-16, epsrel=2e-12)[0]
    report.update({'root_defect_phase': float(max(readings[:, 0])),
                   'off_grid_acceleration_defect': float(max(readings[:, 1])),
                   'gain': gain, 'integral_gain': work,
                   'work_relative_residual': abs(work-gain) / gain,
                   'scaled_speed_gain': (q-p)/(p*p)})
    return report


def known():
    # Positive constant-velocity history gives a closed-form inverse and radius.
    p = .3
    for t in (.01, .17, .53, .94):
        answer = t * (1-p)/(1+p)
        measured = emission(t, p, X)
        assert abs(measured-answer) < 1e-13, (measured, answer)
    # The polynomial collocator, both contacts, launch speed, event timing,
    # turning point, differentiation, and independent off-grid diagnostics
    # have an exact harmonic solution for this separate manufactured equation.
    case = solve_lobe(.2, 13, mode='harmonic')
    assert abs(case['duration'] - math.pi / math.sqrt(2)) < 2e-11
    assert abs(case['next_contact_speed'] - .2) < 2e-11
    assert abs(case['peak_displacement'] - .2 / math.sqrt(2)) < 2e-11
    assert abs(case['apex_time'] - case['duration']/2) < 2e-11
    assert case['off_grid_harmonic_defect'] < 2e-10
    # Independent, exactly integrable sample of the positive-work split.
    # y=p*t*(1-t), 0<=t<=1, prescribed for this calculus check only.
    y = BASE; yp = y.deriv(); p = .6
    def terms(t):
        s = emission(t, p, y); d = t-s
        v = p*yp(t); vs = p*yp(s)
        return -v * radial(d)/(1+vs), .5*radial(d)*(vs-v)/(1+vs)
    w0 = quad(lambda t: terms(t)[0], 0, 1, epsabs=1e-13)[0]
    w1 = quad(lambda t: terms(t)[1], 0, 1, epsabs=1e-13)[0]
    assert w0 > 0 and abs(w0-w1) < 1e-13
    return {'control':'passed', 'affine_root_max_error_bound':1e-13, 'harmonic':case,
            'prescribed_parabola_direct_work': w0,'prescribed_parabola_split_work': w1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('known','lobes'))
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--control', type=Path)
    parser.add_argument('--p', nargs='+', type=float)
    parser.add_argument('--order', type=int, default=13)
    args = parser.parse_args()
    if args.action == 'known':
        data = known()
    else:
        if not args.control or json.loads(args.control.read_text()).get('control') != 'passed':
            parser.error('First run known and supply its passing receipt with --control')
        if not args.p:
            parser.error('Provide --p with one or more positive launch speeds')
        data = [solve_lobe(p, args.order) for p in args.p]
    args.output.write_text(json.dumps(data, indent=2, allow_nan=False) + '\n')
    print(json.dumps(data, allow_nan=False))


if __name__ == '__main__':
    main()
