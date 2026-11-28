"""Independent finite witnesses for separating free spherical pairs and nested trailers."""
import argparse
import json
from itertools import permutations
from pathlib import Path

from flint import arb as A, arb_series as Series, ctx


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), A(0))


def cross(x, y):
    return [x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2],
            x[0] * y[1] - x[1] * y[0]]


def difference(x, y):
    return [a - b for a, b in zip(x, y)]


def multiply(k, x):
    return [k * a for a in x]


def unit(x):
    return multiply(1 / dot(x, x).sqrt(), x)


def potential(gap, radius, speed=2):
    a = speed**2 - 1
    root = (gap**2 - a * radius**2).sqrt()
    ages = [(speed * gap + sign * root) / a for sign in (-1, 1)]
    return 1 / (1 + ages[1]**2).sqrt() - 1 / (1 + ages[0]**2).sqrt()


def bounds(x):
    return x.str(25)


def spherical(record):
    positions = []
    velocities = []
    radius = A(record["sphere"]["radius"])
    for row in record["sphere"]["sites"]:
        normal = list(map(A, row["normal"]))
        axis = list(map(A, row["axis"]))
        tangent = unit(cross(normal, axis))
        positions.append(multiply(radius, unit(normal)))
        velocities.append(multiply(A(row["speed"]), tangent))
    centers = positions.copy()
    movements = velocities.copy()
    radii = [A(0) for _ in positions]
    groups = list(range(len(positions)))
    pair_bounds = []
    for pair in record["pairs"]:
        i, j = pair["leader"], pair["trailer"]
        assert record["polarities"][i] * record["polarities"][j] == -1
        e = unit(velocities[i])
        U = dot(e, velocities[i])
        q = difference(positions[i], positions[j])
        gap = dot(q, e)
        trans = difference(q, multiply(gap, e))
        r = dot(trans, trans).sqrt()
        rel = difference(velocities[i], velocities[j])
        area = dot(e, cross(trans, rel))
        E = potential(gap, r, U) + dot(rel, rel) / 2
        left, right = A(pair["lower"]), A(pair["upper"])
        assert gap > 0 and gap**2 - (U**2 - 1) * r**2 > 0 and E < 0
        assert left < gap < right and abs(area) > 0
        g = lambda x: 1 / (1 + x*x).sqrt()
        barrier = min(g(right/(U-1)) - g(right/(U+1)) - E,
                      g(left/(U-1)) - g(left/(U+1)) - E)
        assert barrier > 0
        forward = min(dot(e, velocities[j]), U-(2*(1+E)).sqrt()) - 1
        assert forward > 0
        midpoint = A(pair["mid"])
        radii[j] = A(pair["radius"])
        assert radii[j]**2 > max(abs(left-midpoint), abs(right-midpoint))**2 + right**2/(U*U-1)
        centers[j] = difference(positions[i], multiply(midpoint, e))
        movements[j] = velocities[i]
        groups[j] = i
        pair_bounds.append(dict(gap=bounds(gap), energy=bounds(E), area=bounds(area),
                                barrier=bounds(barrier), forward_margin=bounds(forward)))
    targets = set(permutations(range(len(groups)), 2))
    targets = {(i,j) for i,j in targets if groups[i]!=groups[j]}
    margins = []
    for witness in record["separators"]:
        i, j = witness["receiver"], witness["source"]
        targets.remove((i, j))
        n, b = (list(map(A, witness[key])) for key in ("future", "past"))
        assert dot(n,n)<1 and dot(b,b)<1
        margins.append([dot(n,difference(centers[i],centers[j]))-radii[i]-radii[j],
                        dot(n,movements[i])-1, dot(n,difference(movements[i],movements[j])),
                        dot(b,difference(centers[i],positions[j]))-radii[i],
                        dot(b,movements[i])-1, dot(b,velocities[j])-1])
    assert not targets and len(margins)==24
    minimums = [min(v) for v in zip(*margins)]
    assert all(v>0 for v in minimums)
    return dict(pairs=pair_bounds, directed=len(margins), minimum_chord_coefficients=list(map(bounds,minimums)))


def circular(ratio):
    k = A(ratio)
    factor = (k * (5*k-3)/(3*k-5))**(A(2)/3)
    age = ((factor-1)/(k*k-factor)).sqrt()
    gap = 3*age*(k+1)/4
    r = (3*k*age*age-gap*gap).sqrt()
    h = 3*age*(k-1)/2
    f = lambda d: d/(1+d*d)**A("1.5")
    w2 = (f(age)+f(k*age))/h
    assert ((2*age-gap)*f(age)+(2*k*age-gap)*f(k*age)).contains(0)
    return gap,r,w2.sqrt()


def directional_hessian(fun, x, y):
    a = 2*fun(Series([x,1]),Series([y,0]))[2]
    c = 2*fun(Series([x,0]),Series([y,1]))[2]
    b = (fun(Series([x,1]),Series([y,1]))[2] - fun(Series([x,1]),Series([y,-1]))[2])/2
    return a,b,c


def rings():
    delta = A(".002")
    kick = A(".00002")
    rows = []
    for k in ("2.998","2.99","2.97","2.94"):
        gap,r,w = circular(k)
        ang = r*(w*r+(-kick).union(kick))
        m = A(1)
        for i in range(16):
            for j in range(16):
                x = gap+delta*(A(i-8).union(A(i-7)))/8
                y = r+delta*(A(j-8).union(A(j-7)))/8
                a,b,c = directional_hessian(potential,x,y)
                c += 3*ang**2 / y**4
                assert a>0 and a*c-b*b>0
                # Direct smaller eigenvalue with stable determinant quotient.
                bound = 2*(a*c-b*b)/(a+c+((a-c)**2+4*b**2).sqrt())
                m=min(m,bound.lower())
        grad = 2*w*kick+kick**2/r
        barrier=m*delta**2/2-grad*delta
        vmax=(kick**2+2*grad*delta).sqrt()
        assert barrier>kick**2/2 and vmax<1 and gap-delta>A(3).sqrt()*(r+delta)
        rows.append((gap,r,w,m,barrier,vmax))
    margins=[]
    for i,j in permutations(range(len(rows)),2):
        g,r,w,*_=rows[i]
        s,q,v,*_=rows[j]
        # The source emission before launch can radially drift at its complete
        # incoming transverse speed. A future emitter stays in its ring.
        age=(abs(g-s)+2*delta)/(1-kick)
        margins.append(abs(r-q)-2*delta-age*(1+q*v+kick))
    assert all(z>0 for z in margins)
    return dict(stiffness_lower=bounds(min(r[3] for r in rows)),barrier_lower=bounds(min(r[4] for r in rows)),
                speed_upper=bounds(max(r[5] for r in rows)),past_and_future_aged_chord_margin=bounds(min(margins)))


def controls():
    q = lambda x,y: 2*x*x+3*x*y+5*y*y
    assert all(v.contains(k) for v,k in zip(directional_hessian(q,A(1),A(2)),(4,3,10)))
    assert all(q.overlaps(v) for q,v in zip(unit([A(3),A(4),A(0)]),(A(3)/5,A(4)/5,A(0))))
    g = potential(A(3),A(0))
    assert g.overlaps(1/A(10).sqrt()-1/A(2).sqrt())
    assert dot([A(2),A(-1),A(5)], [A(1),A(7),A(1)]) == 0
    print("Known Hessian including mixed derivative, normalized 3-4-5 vector, signed U=2 two-ray potential, and orthogonal projection passed.")


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--controls",action="store_true")
    parser.add_argument("--sphere",type=Path)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    ctx.prec=192
    ctx.cap=4
    if args.controls:
        controls()
    else:
        results=dict(spherical=spherical(json.loads(args.sphere.read_text())["witness"]),nested=rings())
        with args.out.open("x") as f:
            json.dump(results,f,indent=2)
        print(json.dumps(results))
