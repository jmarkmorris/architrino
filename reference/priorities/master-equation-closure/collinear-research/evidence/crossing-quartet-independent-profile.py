"""Exact rational Bernstein bounds for a packed periodic acceleration profile."""
import argparse
import json
from fractions import Fraction as Q
from itertools import accumulate
from pathlib import Path


def average(rows):
    return sum(sum(row) for row in rows) / (len(rows) * len(rows[0]))


def primitive(rows, target_mean):
    """Per-panel Bernstein antiderivative, with its periodic constant fixed."""
    pieces = []
    start = Q(0)
    for row in rows:
        den = len(row) * len(rows)
        result = list(accumulate((v / den for v in row), initial=start))
        pieces.append(result)
        start = result[-1]
    assert start == 0
    shift = target_mean - average(pieces)
    return [[v + shift for v in row] for row in pieces]


def absolute_bound(pieces):
    return max(abs(value) for row in pieces for value in row)


def profile(rec):
    data = rec["bernstein"]
    scale = rec["scale"]
    period = Q(rec["period"], scale)
    rows = [[Q(k, scale) for k in row + [data[(i+1) % len(data)][0]]]
            for i, row in enumerate(data)]
    mean = average(rows)
    acc = [[a - mean for a in row] for row in rows]
    vel = primitive(acc, Q(0))
    pos = primitive(vel, Q(rec["mean"], scale))
    jerk = [[(b - a) * 3 * len(rows) for a, b in zip(row, row[1:])] for row in acc]
    return period, pos, vel, acc, jerk


def controls():
    # Four equal panels of a triangular acceleration. Its slope is ±4,
    # and the exact acceleration primitive on the first panel is -t+2t².
    a = [[-3, -2, -1], [0, 1, 2], [3, 2, 1], [0, -1, -2]]
    rec = dict(scale=3, period=6, mean=0, bernstein=a)
    T, pos, vel, acc, jerk = profile(rec)
    assert T == 2 and absolute_bound(acc) == 1
    assert jerk == [[4]*3]*2 + [[-4]*3]*2
    assert vel[0][0] == 0 and vel[0][-1] == -Q(1, 8)
    assert all(pos[i][-1] == pos[(i+1) % 4][0] for i in range(4))
    print("Exact triangular-acceleration antiderivative, slope and periodicity passed.")


def outward(value, upper=True):
    scale = 10**10
    integer = -((-value * scale) // 1) if upper else (value * scale) // 1
    return f"{'-' if integer < 0 else ''}{abs(integer)//scale}.{abs(integer)%scale:010d}"


def audit(rec):
    T, pos, vel, acc, jerk = profile(rec)
    n = len(pos)
    assert n % 8 == 0
    maxima = [absolute_bound(rows) / T**i for i, rows in enumerate([pos, vel, acc, jerk])]
    # Convex hulls for the signed separation and slope. Work on the first
    # half only; the phase difference changes sign after half a period.
    d = [[a-b for a, b in zip(row, pos[(i+n//2) % n])] for i, row in enumerate(pos)]
    dp = [[a-b for a, b in zip(row, vel[(i+n//2) % n])] for i, row in enumerate(vel)]
    sgn = 1 if d[n//4][0] > 0 else -1
    flank = min([sgn*v for row in dp[:n//8] for v in row] +
                [-sgn*v for row in dp[3*n//8:n//2] for v in row]) / T
    interior = min(sgn*v for row in d[n//8:3*n//8] for v in row)
    opposite = min(abs(v) for row in pos for v in row)
    assert opposite > 1 and all(v < 0 for row in pos for v in row)
    assert flank > 0 and interior > 0
    return dict(physical_maxima_upper=[outward(v) for v in maxima],
                abs_position_lower=outward(opposite, False), sign_first_half=sgn,
                inside_gap_lower=outward(interior, False),
                near_endpoint_physical_slope_lower=outward(flank, False),
                period_lower=outward(T, False), period_upper=outward(T))


if __name__ == "__main__":
    arguments = argparse.ArgumentParser()
    arguments.add_argument("--controls", action="store_true")
    arguments.add_argument("--source", type=Path)
    args = arguments.parse_args()
    if args.controls:
        controls()
    else:
        print(json.dumps(audit(json.loads(args.source.read_text())), indent=2))
