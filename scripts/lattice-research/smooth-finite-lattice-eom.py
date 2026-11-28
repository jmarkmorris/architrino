"""Cartesian finite-block snapshots under the official smooth-short-range/v1 EOM."""
import argparse
import itertools
import json
import math
import subprocess
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

BINARY = Path(".tmp/smooth-six-hour/eom/eom_borg_shadow_cli")


def build_sites(n, d, a, lattice="simple"):
    if lattice=="body":
        if d!=3:raise ValueError("The body-centered comparison is three-dimensional.")
        return [(a*(np.array(k)-(n-1)/2+offset),sign) for k in itertools.product(range(n),repeat=3)
                for offset,sign in ((-.25,1),(.25,-1))]
    return [(np.pad(a * (np.array(k) - (n - 1) / 2), (0, 3-d)),
             (-1)**sum(k)) for k in itertools.product(range(n), repeat=d)]


def segment(start, stop, position, v=None, c=None, q=None):
    zeros = np.zeros(3)
    coefficients = np.array([position, zeros if v is None else v, zeros if c is None else c,
                             zeros if q is None else q]).T
    return dict(start=str(start), end=str(stop), coefficients=[[str(float(x)) for x in row] for row in coefficients],
                positionErrors=["0"] * 3, velocityErrors=["0"] * 3)


def paths_for(sites, pulse, age, width, prep="bump", speed=0.):
    positions = np.array([x for x, _ in sites])
    length = max(4, math.ceil(np.linalg.norm(np.ptp(positions, axis=0)) + age + 2 * width + 2))
    center = np.argmin(np.linalg.norm(positions, axis=1))
    paths = []
    for i, (x, sign) in enumerate(sites):
        segments = [segment(-length, 0, x)]
        if i == center and pulse:
            delta = np.array([pulse, 0., 0.])
            start, mid, end = -(age + width), -age, -(age - width)
            if end > 0:
                raise ValueError("The prepared pulse must end at/before release.")
            segments = [segment(-length, start, x),
                        segment(start, mid, x, c=3*delta/width**2, q=-2*delta/width**3),
                        segment(mid, end, x+delta, c=-3*delta/width**2, q=2*delta/width**3)]
            if end < 0:
                segments.append(segment(end, 0, x))
        if prep in {"affine", "uniform", "compact"} and (i==center or prep=="uniform"):
            # Exact decimal coefficients preserve the input contract's C1 joins.
            with localcontext() as ctx:
                ctx.prec=160
                vel=[Decimal.from_float(float(speed*d/np.sqrt(14))) for d in (1,2,3)]
                origin=[Decimal.from_float(float(z)) for z in x]
                if prep=="compact":
                    w=Decimal(str(width))
                    seg=segment(-width,0,x)
                    seg["coefficients"]=[[str(q),"0",str(-v/w),str(v/(w*w))] for q,v in zip(origin,vel)]
                    segments=[segment(-length,-width,x),seg]
                else:
                    seg=segment(-length,0,x)
                    seg["coefficients"]=[[str(q-length*v),str(v),"0","0"] for q,v in zip(origin,vel)]
                    segments=[seg]
        paths.append(dict(pathId=f"s{i}", charge=str(sign), history=dict(kind="cubic", segments=segments)))
    return paths


def history(path, s):
    for step in path["history"]["segments"]:
        if float(step["start"]) <= s <= float(step["end"]):
            u = s-float(step["start"])
            a,b,c,d = np.array(step["coefficients"], dtype=float).T
            return a + u*(b+u*(c+u*d)), b+u*(2*c+3*u*d)
    raise ValueError(s)


def independent(sites, paths):
    result = np.zeros((len(sites), 3))
    for i, (target, sign) in enumerate(sites):
        for j, path in enumerate(paths):
            if i == j:
                continue
            start = float(path["history"]["segments"][0]["start"])
            t = brentq(lambda s: -s-np.linalg.norm(target-history(path,s)[0]), start, 0, xtol=1e-14)
            x,v = history(path,t)
            r = target-x
            denom = 1-r@v/np.linalg.norm(r)
            result[i] += sign*sites[j][1]*r/((1+r@r)**1.5 * denom)
    return result


def engine(paths, end, step):
    req = dict(schema="eom_evolution_request/v2", runId="smooth-lattice",
               model=dict(compositionId="smooth-short-range/v1", constraint="none", speedDomain="unrestricted",
                          boundaryPolicy="none", fieldSpeed="1", coupling="1"),
               interval=dict(start="0", end=str(end)),
               numerics=dict(errorBoundChecking="none", initialStep=str(step), maximumStep=str(step),
                             maxStepAttempts=min(10000, max(1000, math.ceil(end/step)+4))), paths=paths)
    proc = subprocess.run([str(BINARY), "eom-v2"], input=json.dumps(dict(operation="evolve", request=req)),
                          capture_output=True, text=True, check=True)
    resp = json.loads(proc.stdout)
    if resp.get("status") != "completed":
        raise RuntimeError(str(resp.get("halt",resp))[:1500])
    rows = sorted(resp["publishedExtensions"], key=lambda p: int(p["pathId"][1:]))
    final = []
    for path in rows:
        segment = path["segments"][-1]
        h = float(segment["end"]) - float(segment["start"])
        a,b,c,d = np.array(segment["coefficients"],dtype=float).T
        final.append(dict(position=(a+h*(b+h*(c+h*d))).tolist(),velocity=(b+h*(2*c+3*h*d)).tolist()))
    return np.array([2*np.array(p["segments"][0]["coefficients"],dtype=float)[:,2] for p in rows]), resp, final


def case(n,d,a,pulse,age,width,end,step,prep="bump",speed=0.,lattice="simple"):
    sites=build_sites(n,d,a,lattice)
    paths=paths_for(sites,pulse,age,width,prep,speed)
    oracle = independent(sites,paths)
    measured, resp, final=engine(paths,end,step)
    return dict(n=n,d=d,a=a,lattice=lattice,pulse=pulse,age=age,width=width,end=end,step=step,prep=prep,speed=speed,
                error=float(np.max(np.abs(measured-oracle))), acceleration=measured.tolist(),
                oracle=oracle.tolist(), final=final, binding=resp["resolvedModel"]["modelBindingId"],
                acceptance=resp["evidence"]["numericalAcceptance"])


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--control",action="store_true")
    p.add_argument("--lattice",choices=["simple","body"],default="simple")
    p.add_argument("--points",type=int,default=3)
    p.add_argument("--dim",type=int,default=3)
    p.add_argument("--spacing",type=float,default=1)
    p.add_argument("--pulse",type=float,default=0)
    p.add_argument("--prep",choices=["bump","affine","uniform","compact"],default="bump")
    p.add_argument("--speed",type=float,default=0.)
    p.add_argument("--age",type=float,default=1)
    p.add_argument("--width",type=float,default=.3)
    p.add_argument("--end",type=float,default=.0001)
    p.add_argument("--step",type=float,default=.0001)
    p.add_argument("--output",type=Path,required=True)
    opt=p.parse_args()
    if opt.control:
        row=case(2,1,2,0,1,.3,opt.end,opt.step)
        for dataset in ("oracle","acceleration"):
            np.testing.assert_allclose(row[dataset],[[2/5**1.5,0,0],[-2/5**1.5,0,0]],atol=3e-5,rtol=0)
        if opt.lattice=="body":
            c=case(1,3,2,0,1,.3,opt.end,opt.step,lattice="body")
            # Opposite sites displaced by (1,1,1): acceleration components 1/8.
            for key in ("oracle","acceleration"):
                np.testing.assert_allclose(c[key],[[.125]*3,[-.125]*3],atol=1e-13,rtol=0)
            row=c
        row["control"]="independent analytic opposite pair"
    else:
        row=case(opt.points,opt.dim,opt.spacing,opt.pulse,opt.age,opt.width,opt.end,opt.step,opt.prep,opt.speed,opt.lattice)
    opt.output.write_text(json.dumps(row,indent=1))
    print(f"n={row['n']} dimension={row['d']} match={row['error']:.3g} first={row['acceleration'][0]}",flush=True)


if __name__=="__main__":
    main()
