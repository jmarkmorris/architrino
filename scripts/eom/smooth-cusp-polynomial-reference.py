"""Exact rational directed-root census on a supplied cubic history, for cusp comparisons."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

from sympy import Poly, Rational, Symbol

X = Symbol('X')


def evaluate(coefficients, x):
    value = 0
    for factor in reversed(coefficients):
        value = value * x + factor
    return value


def interval_value(coefficients, left, right):
    lo = hi = F(0)
    for factor in reversed(coefficients):
        products = [a*b for a in (lo, hi) for b in (left, right)]
        lo, hi = min(products) + factor, max(products) + factor
    return lo, hi


def geometry(receiver, source, start):
    # Local variable x = emission time minus the left endpoint. Reception time is zero.
    coefficients = [start*start, 2*start, F(1), F(0), F(0), F(0), F(0)]
    for target, component in zip(receiver, source):
        diff = [component[0] - target, *component[1:]]
        for i, a in enumerate(diff):
            for j, b in enumerate(diff):
                coefficients[i+j] -= a*b
    return coefficients


def isolate(coefficients, width):
    if not any(coefficients):
        raise ValueError('nonisolated roots on a full segment')
    lo, hi = interval_value(coefficients, 0, width)
    if lo > 0 or hi < 0:
        return []
    polynomial = Poly.from_list(list(reversed(coefficients)), X)
    return [(F(l), F(r), multiplicity) for (l, r), multiplicity in
            polynomial.intervals(eps=Rational(1, 2**95), inf=0, sup=width)]


def census(panels, target, emitter):
    start, end, members = panels[-1]
    if end != 0:
        raise ValueError('expected reception at zero')
    receiver = [evaluate(component, end-start) for component in members[target]]
    recent = None
    roots = []
    for i, (start, end, members) in enumerate(panels):
        if end <= start or (recent is not None and start != recent):
            raise ValueError('noncontiguous history')
        recent = end
        g = geometry(receiver, members[emitter], start)
        if i == 0:
            coeffs = members[emitter]
            if (any(any(component[2:]) for component in coeffs) or
                sum(component[1]**2 for component in coeffs) >= 1 or g[0] <= 0):
                raise ValueError('affine subwake past not cleared before the first panel')
        derivative = [j*a for j, a in enumerate(g) if j]
        for l, r, order in isolate(g, end-start):
            # Use [start,end) on every panel, including strict-past reception.
            if l == r == end-start:
                continue
            dlo, dhi = -(start+r), -(start+l)
            if dlo <= 0:
                raise ValueError('uncertified positive root age')
            jl, jh = interval_value(derivative, l, r)
            ratios = [v/(2*d) for v in (jl, jh) for d in (dlo, dhi)]
            if order == 1 and min(ratios) <= 0 <= max(ratios):
                raise ValueError('simple root has unresolved transmitter sign')
            roots.append(dict(multiplicity=order, age=[str(dlo), str(dhi)],
                              n_dot_v_minus_one=[str(min(ratios)), str(max(ratios))]))
    return roots


def load(path):
    panels = []
    for line in path.read_text().splitlines():
        start, end, *coeff = map(F, line.split())
        if len(coeff) % 12:
            raise ValueError('incomplete spatial segment')
        members = [[coeff[c:c+4] for c in range(i,i+12,4)] for i in range(0,len(coeff),12)]
        panels.append((start, end, members))
    return panels


def controls():
    zero = [F(0)]*4
    receiver = [[F(1),*zero[1:]],zero,zero]
    emitter = [zero,zero,zero]
    exact = census([(-F(2),-F(1),[receiver,emitter]),(-F(1),F(0),[receiver,emitter])],0,1)
    assert len(exact) == 1 and exact[0]['age'] == ['1','1']
    assert exact[0]['n_dot_v_minus_one'] == ['-1','-1']
    assert not census([(-F(2),F(0),[emitter])],0,0)
    assert isolate([F(-1),F(3),-F(3),F(1)],F(2)) == [(1,1,3)]
    assert isolate([F(1),F(-2),F(1)],F(2)) == [(1,1,2)]
    print('Exact stationary root at a shared panel endpoint, strict self exclusion, double and triple algebraic roots passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--controls', action='store_true')
    parser.add_argument('--files', nargs='+', type=Path)
    parser.add_argument('--all-pairs', action='store_true')
    parser.add_argument('--target', type=int, default=0)
    parser.add_argument('--source', type=int, default=1)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    if args.controls:
        controls()
    else:
        with args.out.open('x') as out:
            for path in args.files:
                panels = load(path)
                if args.all_pairs:
                    count = len(panels[-1][2])
                    directed = [dict(target=i, source=j, roots=census(panels, i, j))
                                for i in range(count) for j in range(count)]
                    total = sum(len(row['roots']) for row in directed)
                    rec = dict(input=path.name, segments=len(panels), directed=directed, total=total)
                    print(path.name, 'all directed roots', total, flush=True)
                else:
                    roots = census(panels, args.target, args.source)
                    rec = dict(input=path.name, segments=len(panels), target=args.target, source=args.source, roots=roots)
                    print(path.name, 'orders', [r['multiplicity'] for r in roots], flush=True)
                print(json.dumps(rec), file=out, flush=True)
