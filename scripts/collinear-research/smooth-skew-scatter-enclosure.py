"""Enclose a spatial two-reception scattering orbit and its outgoing cone."""
import argparse
import importlib.util
import json
from pathlib import Path

from flint import arb, ctx

source = Path(__file__).with_name("smooth-skew-winding-enclosure.py")
spec = importlib.util.spec_from_file_location("winding", source)
winding = importlib.util.module_from_spec(spec)
spec.loader.exec_module(winding)
integrator = winding.integration


def geometry(state):
    gap, y, z = state[:3]
    radius2 = integrator.square(y) + integrator.square(z)
    discriminant = integrator.square(gap) - 3 * radius2
    height = discriminant.sqrt()
    short = (integrator.square(gap) + radius2) / (2 * gap + height)
    long = (2 * gap + height) / 3
    return height, short, long


def acceleration(time, state):
    gap, y, z = state[:3]
    height, short, long = geometry(state)

    def weight(age):
        length2 = 1 + age * age
        return age / (height * length2 * length2.sqrt())

    a, b = weight(short), weight(long)
    return [*state[3:], (2 * short - gap) * a + (2 * long - gap) * b,
            -y * (a + b), -z * (a + b)]


def tail_conditions(state):
    gap, y, z, speed, vy, vz = state
    slope = arb(1) / 4
    minimum = arb(7) / 20
    coefficient = 4 / (1 - 3 * slope**2).sqrt()
    impulse = coefficient / (minimum * gap)
    radius = integrator.norm([y, z])
    transverse = integrator.norm([vy, vz])
    return (impulse, slope * gap - radius, speed - impulse - minimum,
            slope * minimum - transverse - impulse, 1 - speed - impulse)


def controls():
    integrator.known()
    state = list(map(arb, [3, 0, 0, 0, 0, 0]))
    height, short, long = geometry(state)
    assert height.contains(3) and short.contains(1) and long.contains(3)
    expected = -1 / (6 * arb(2).sqrt()) + 3 / (10 * arb(10).sqrt())
    assert acceleration(0, state)[3].overlaps(expected)
    assert all(a == 0 for a in acceleration(0, state)[4:])
    positive = list(map(arb, [400, 3, 4, ".5", 0, 0]))
    assert all(x > 0 for x in tail_conditions(positive)[1:])
    positive[4] = arb(".1")
    assert tail_conditions(positive)[3] < 0
    print("Known harmonic flow, axial ages 1 and 3, signed axial response, 3-4-5 gap and passing/failing scattering comparisons verified.")


def run(args):
    state = list(map(arb, [3, "0.0625", 0, "0.99", 0, "0.0625"]))
    t = arb(0)
    margin = arb(1)
    step = arb(1) / args.divisor
    for index in range(args.end * args.divisor):
        state, box, _, _ = integrator.validated_step(
            acceleration, t, state, step, args.order, pad_floor=arb(".00001"))
        margin = min(margin, (1 - box[3]).lower())
        if not (box[0] > 0 and margin > 0 and geometry(box)[0] > 0):
            raise ArithmeticError("ordinary reception bounds failed")
        t += step
        if (index + 1) % (32 * args.divisor) == 0:
            print("enclosed through", float(t.mid()), "gap", integrator.bounds(state[0]), flush=True)
    bounds = tail_conditions(state)
    if not all(value > 0 for value in bounds[1:]):
        raise ArithmeticError("future scattering bootstrap is insufficient")
    result = dict(end=args.end, order=args.order, divisor=args.divisor, bits=args.bits,
                  state=[integrator.bounds(value) for value in state],
                  forward_speed_margin=integrator.bounds(margin),
                  tail_impulse=integrator.bounds(bounds[0]),
                  tail_margins=[integrator.bounds(value) for value in bounds[1:]])
    with args.out.open("x") as target:
        json.dump(result, target, indent=2)
    print(json.dumps(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--controls", action="store_true")
    parser.add_argument("--end", type=int, default=384)
    parser.add_argument("--order", type=int, default=10)
    parser.add_argument("--divisor", type=int, default=16)
    parser.add_argument("--bits", type=int, default=160)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    ctx.prec = args.bits
    ctx.cap = args.order + 2
    if args.controls:
        controls()
    else:
        run(args)
