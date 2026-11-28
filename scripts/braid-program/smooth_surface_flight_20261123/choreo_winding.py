"""Seek free meridian loops that surround a proper torus's equatorial tube centre."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
from scipy.optimize import least_squares

from choreo import OUT, Problem, analyse, controls as field_controls, lim
from choreo_refine import profile_geometry, refine


def chart(coordinates):
    """Use mean height divided by the radial first-harmonic amplitude as an unknown."""
    p = coordinates.copy()
    amplitude = np.exp(p[2])
    p[1] *= amplitude
    derivative = np.eye(len(p))
    derivative[1, 1] = amplitude
    derivative[1, 2] = p[1]
    return p, derivative


def controls():
    field_controls()
    point = np.array([2., .25, np.log(.4), np.log(1.1), 0., 1.])
    p, derivative = chart(point)
    assert abs(p[1] - .1) < 1e-14
    h = 1e-6
    measured = np.column_stack([
        (chart(point + h * e)[0] - chart(point - h * e)[0]) / (2*h)
        for e in np.eye(len(point))
    ])
    assert max(abs(derivative - measured).flat) < 2e-10
    # An analytic circle with centre height 0.1 and radius 0.4 encloses
    # (2,0), including when the fitted torus center is obtained independently.
    test = profile_geometry(1, p)
    assert test['meridional_windings'] == test['local_windings'] == 1
    print(json.dumps(dict(control='passed', scaled_height=p[1],
                          winding=test['meridional_windings'])), flush=True)


def search(m, twist, degree, seed, starts):
    rng = np.random.default_rng(seed)
    problem = Problem(m, twist, degree)
    lo, hi = lim(degree)
    lo[:4] = [.38, -1.4, np.log(.004), np.log(.6)]
    hi[:4] = [30., 1.4, np.log(.65), np.log(2.1)]
    best = []
    for _ in range(starts):
        u = rng.normal(0., .018, len(lo))
        u[:4] = [np.exp(rng.uniform(np.log(.6), np.log(15.))), rng.uniform(-.6, .6),
                 rng.uniform(np.log(.008), np.log(.28)), np.log(rng.uniform(1.05,1.7))]
        u[2*degree+2] = rng.uniform(-.35,.35)
        u[2*degree+3] = rng.uniform(.45,1.45)

        def residual(v):
            p, _ = chart(v)
            return problem.evaluate(p)[0]

        def jacobian(v):
            p, derivative = chart(v)
            return problem.evaluate(p)[1] @ derivative

        fit = least_squares(residual, u, jac=jacobian, bounds=(lo,hi),
                            ftol=2e-11, xtol=2e-11, gtol=2e-11,
                            x_scale='jac', max_nfev=110)
        peak = float(np.max(abs(fit.fun)))
        if peak > .05:
            continue
        p, _ = chart(fit.x)
        a = analyse(m, twist, degree, p)
        if a is None or a['speed_bound'] >= .995 or a['minimum_r'] < .025:
            continue
        a['geometry'] = profile_geometry(degree, p)
        a['projected_max'] = peak
        a['boundary_distance'] = float(min(np.r_[fit.x-lo, hi-fit.x]))
        if a['area_ratio'] < .07 or a['min_gap'] < .08*np.exp(p[2]):
            continue
        if any(np.linalg.norm(np.asarray(x['pars']) - p) < .003 for x in best):
            continue
        best.append(a)
    best.sort(key=lambda x: (not x['geometry']['meridional_windings'],x['projected_max']))
    return dict(m=m, twist=twist, degree=degree, starts=starts, seed=seed, best=best[:15])


def candidates(filename):
    result = {}
    for line in filename.open():
        for s in json.loads(line)['best']:
            if not s['geometry']['meridional_windings'] or s['projected_max'] > 2e-6:
                continue
            key = (s['m'],s['twist'],round(s['pars'][0],3),round(abs(s['pars'][1]),3),round(s['pars'][2],3))
            if key not in result or s['rms_relative'] < result[key]['rms_relative']:
                result[key] = s
    return [result[key] for key in sorted(result)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode',choices=['controls','search','refine'])
    parser.add_argument('--degree',type=int,default=2)
    parser.add_argument('--starts',type=int,default=22)
    parser.add_argument('--workers',type=int,default=5)
    args = parser.parse_args()
    controls()
    if args.mode == 'controls':
        return
    source = OUT / f'choreo-winding-search-{args.degree}-{args.starts}.jsonl'
    target = source if args.mode == 'search' else OUT / f'choreo-winding-refine-{args.degree}-{args.starts}.jsonl'
    with ProcessPoolExecutor(max_workers=args.workers) as pool, target.open('w', buffering=1) as dest:
        if args.mode == 'search':
            jobs = [pool.submit(search,m,twist,args.degree,7622+31*m+j*93+twist,args.starts)
                    for m in [2,4,6,8,10,12,16] for twist in [-1,1] for j in range(4)]
        else:
            jobs = [pool.submit(refine,idx,s,[3,5,8,12,24,48,72,96]) for idx,s in enumerate(candidates(source))]
        for i, f in enumerate(as_completed(jobs)):
            result=f.result()
            dest.write(json.dumps(result)+'\n')
            print(i+1,len(jobs),result.get('m',result.get('index')),flush=True)


if __name__ == '__main__':
    main()
