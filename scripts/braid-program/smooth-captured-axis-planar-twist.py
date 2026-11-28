"""Nonlinear fixed-energy transverse return of the captured rectilinear pair in a plane."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import importlib.util
import json
from pathlib import Path

from flint import arb as A, ctx

module_path = Path(__file__).resolve().parents[1] / "collinear-research/smooth-skew-winding-twist.py"
spec = importlib.util.spec_from_file_location("winding", module_path)
winding = importlib.util.module_from_spec(spec)
spec.loader.exec_module(winding)
Jet, pack, unpack = winding.Jet, winding.flatten, winding.unpack
integrator = winding.integrator


class PlanarChart(winding.Chart):
    """Signed transverse displacement stays regular at zero angular momentum."""
    def __init__(self, maximum, half_period, control):
        super().__init__([A(15)/4, A(0), half_period], control)
        self.D0 = maximum
        self.r0 = A(0)

    def energy(self, D, r, z):
        if self.control:
            return super().energy(D, r, z)
        _, ds, dl = self.ages(D, r)
        return z*z/2 + (1+dl*dl).sqrt().inv() - (1+ds*ds).sqrt().inv()

    def rhs(self, t, values):
        if self.control:
            return super().rhs(t, values)
        D, y, p, v = unpack(values)
        h, ds, dl = self.ages(D, y)
        def weight(d):
            denom = 1+d*d
            return d/(denom*denom.sqrt()*h)
        ws, wl = weight(ds), weight(dl)
        return pack([p, v, (ds*self.U-D)*ws+(dl*self.U-D)*wl, -y*(ws+wl)])


def arm(inputs):
    direction, maximum_bounds, period_bounds, control, divisor, order = inputs
    ctx.prec = 192
    ctx.cap = order+2
    maximum = A(maximum_bounds[0]).union(A(maximum_bounds[1]))
    end = A.pi() if control else A(period_bounds[0]).union(A(period_bounds[1]))/2
    chart = PlanarChart(maximum, end, control)
    values = chart.initial(direction)
    t = A(0)
    h = A(1)/divisor
    regular_steps = int(float(end.lower())*divisor)
    for step in range(regular_steps+1):
        length = h if step < regular_steps else end-t
        assert length >= 0
        if length > 0:
            values, _, _, _ = integrator.validated_step(chart.rhs, t, values, length, order, pad_floor=A('.01'))
            t += length
    # Reflection symmetry puts the unperturbed orbit on the axis.
    for j in (4, 8, 12):
        assert values[j].contains(0)
        values[j] = A(0)
    coefficients = integrator.coefficients(chart.rhs, t, values, 3)
    flow = [unpack([row[k] for row in coefficients]) for k in range(4)]
    offset = Jet(A(0))
    def at_return(index):
        value = flow[3][index]
        for k in (2,1,0):
            value = value*offset + flow[k][index]
        return value
    slope = flow[1][2].c[0]
    assert slope > 0
    for k in range(1, 4):
        offset.c[k] = -at_return(2).c[k]/slope
    return [[c.str(60) for c in at_return(j).c] for j in (1,3)]


def run(args):
    if args.controls:
        maximum, period = [1,1], [0,0]
    else:
        shot = json.loads(args.capture.read_text())['orbit']
        maximum, period = shot['maximum'], shot['period']
    jobs = [(direction, maximum, period, args.controls, args.divisor, args.order)
            for direction in winding.DIRECTIONS]
    with ProcessPoolExecutor(len(jobs)) as pool:
        parts = list(pool.map(arm, jobs))
    F = [winding.extract([part[j] for part in parts]) for j in (0,1)]
    trace, twist = winding.calculate(F)
    if args.controls:
        assert trace.contains(2*(2*A.pi()*A('.37')).cos()) and twist.contains(A.pi()/4)
        print('Analytic oscillator trace and twist pi/4 enclosed on the turning section.', flush=True)
    result = dict(trace=integrator.bounds(trace), twist=integrator.bounds(twist), arms=parts, divisor=args.divisor, order=args.order)
    if args.out:
        args.out.write_text(json.dumps(result,indent=2)+'\n')
    print(result['trace'], result['twist'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--controls', action='store_true')
    parser.add_argument('--capture', type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--order', type=int, default=12)
    parser.add_argument('--divisor', type=int, default=32)
    ctx.prec = 192
    run(parser.parse_args())
