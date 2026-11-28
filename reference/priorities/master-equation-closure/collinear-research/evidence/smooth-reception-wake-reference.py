"""Local log-time integration for a quadratic incoming path at a transverse self-wake birth."""
import argparse
import json
import math
from pathlib import Path

from scipy.integrate import solve_ivp


def incoming_ratio(a, direction, branch):
    root = math.sqrt(1 + direction * 4 / a**2)
    return (1 + branch * root)/2


def evolve(a, direction, branch, t_start, t_end, known, rtol=2e-12):
    # direction = +1 for increasing speed and -1 for decreasing speed.
    # X(t) = t + direction*t²*h, X'(t) = 1 + direction*t*w.
    ratio = incoming_ratio(a, direction, branch)
    trace = a*ratio**2
    initial = (trace/2, trace)

    def rhs(log_time, state):
        h, w = state
        t = math.exp(log_time)
        if h <= 0:
            raise ValueError('The iteration left the positive-emission chart')
        z = math.sqrt(2*h/a)
        distance = (1+z)*t
        self_row = (1+1/z) / (a * (1+distance**2)**1.5)
        if known:
            # Manufactured regular external contribution. With the chosen
            # ratio it makes the whole outgoing quadratic an exact solution.
            exact_self = (1+1/ratio) / (a*(1+((1+ratio)*t)**2)**1.5)
            ext = trace - direction*exact_self
        else:
            ext = a
        return w-2*h, ext+direction*self_row-w

    result = solve_ivp(rhs, (math.log(t_start), math.log(t_end)), initial,
                       method='DOP853', rtol=rtol, atol=rtol*1e-2)
    if not result.success:
        raise ValueError(result.message)
    h, w = result.y[:, -1]
    c4 = -direction * 1.5 * (1+ratio)**2 * (1+1/ratio)/(a*(12+direction/(a*a*ratio**3)))
    return {'a': a, 'direction': direction, 'branch': branch, 'ratio': ratio,
            'trace': trace, 't_start': t_start, 't_end': t_end, 'h': float(h), 'w':float(w),
            'h_variation': float(h-trace/2), 'predicted_quartic': c4,
            'measured_quartic': float((h-trace/2)/t_end**2), 'nfev': result.nfev}


def parse():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('known','births'))
    parser.add_argument('--control', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    return parser.parse_args()


def main():
    args = parse()
    if args.action == 'known':
        # These choices make the exact increasing and decreasing ratios
        # respectively 2, 3/4 and 1/4, all known without the numerical solver.
        fixtures = [(1/math.sqrt(2), 1, 1, 2), (4/math.sqrt(3),-1,1,.75),
                    (4/math.sqrt(3),-1,-1,.25)]
        rows = []
        for a, d, b, exact in fixtures:
            row = evolve(a, d, b, 1e-5, 1e-3, True)
            assert abs(row['ratio']-exact) < 1e-14
            assert abs(row['h']-a*exact**2/2) < 2e-8
            assert abs(row['w']-a*exact**2) < 2e-8
            rows.append(row)
        data = {'control':'passed', 'manufactured_quadratic': rows}
    else:
        if not args.control or json.loads(args.control.read_text()).get('control') != 'passed':
            raise SystemExit('First run known and supply its passing receipt')
        data = [evolve(a, 1, 1, 1e-7, t, False, tol) for a in (.25, 1/math.sqrt(2), 1., 2.)
                for t in (.001, .003, .01) for tol in (2e-12,2e-14)]
    args.output.write_text(json.dumps(data, indent=2, allow_nan=False)+'\n')
    print(args.output)


if __name__ == '__main__':
    main()
