"""Bounded static free-space search and delayed instability diagnostics, K=ell=c_f=1."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import brentq, least_squares
from scipy.spatial.distance import pdist


def geometry(points, charges):
    displacement = points[:, None] - points[None, :]
    square = np.einsum('ijk,ijk->ij', displacement, displacement)
    sign = np.outer(charges, charges)
    np.fill_diagonal(sign, 0)
    weight = sign / (1 + square) ** 1.5
    acceleration = np.einsum('ij,ijk->ik', weight, displacement)
    outer = displacement[:, :, :, None] * displacement[:, :, None, :]
    tangent = weight[:, :, None, None] * (
        np.eye(points.shape[1]) - 3 * outer / (1 + square)[:, :, None, None])
    return acceleration, tangent, outer, weight, np.sqrt(square)


def characteristic(points, charges, exponent):
    """Characteristic matrix on all Cartesian coordinates, without pinning any member."""
    _, tangent, outer, weight, distance = geometry(points, charges)
    count, dimension = points.shape
    projection = outer / np.where(distance > 0, distance, 1)[:, :, None, None]
    off = np.exp(-exponent * distance)[:, :, None, None] * (
        tangent - exponent * weight[:, :, None, None] * projection)
    off[np.arange(count), np.arange(count)] = (
        exponent ** 2 * np.eye(dimension) - tangent.sum(axis=1))
    return off.transpose(0, 2, 1, 3).reshape(count * dimension, -1)


def stationary_check():
    # Exact three-member balance by cancelling the center and opposite-end rows.
    radius = np.sqrt((2 ** (2/3) - 1) / (4 - 2 ** (2/3)))
    points = np.array([[-radius, 0., 0.], [0., 0., 0.], [radius, 0., 0.]])
    charges = np.array([1., -1., 1.])
    a = geometry(points, charges)[0]
    assert np.max(abs(a)) < 3e-15
    # Independent direct summation on exponential paths at time zero. The
    # displaced causal times are solved from unsquared Euclidean separation.
    exponent = .37
    direction = np.array([[.3, .2, -.4], [-.7, .8, .1], [.1, -.6, .2]])
    def actual(epsilon):
        result = np.zeros_like(points)
        for i in range(len(points)):
            for j in range(len(points)):
                if i == j:
                    continue  # Perturbed past is strictly subwake.
                def chord(s):
                    return points[i] + epsilon*direction[i] - points[j] - epsilon*np.exp(exponent*s)*direction[j]
                root = brentq(lambda s: np.linalg.norm(chord(s)) + s, -3, 0)
                r = chord(root)
                R = np.linalg.norm(r)
                velocity = epsilon*exponent*np.exp(exponent*root)*direction[j]
                result[i] += charges[i]*charges[j]*r / ((1+R*R)**1.5 * abs(1-r@velocity/R))
        return result
    numerical = (actual(1e-6) - actual(-1e-6))/2e-6
    expected = exponent**2 * direction - (characteristic(points, charges, exponent) @ direction.ravel()).reshape(-1,3)
    assert np.max(abs(numerical - expected)) < 2e-9
    print('Known analytic triple and independent directional derivative passed:', radius,
          np.max(abs(a)), np.max(abs(numerical-expected)), flush=True)


def survey_start(seed, count, dimension, shape):
    rng = np.random.default_rng(seed)
    negatives = rng.integers(1, count // 2 + 1)
    charges = np.ones(count)
    charges[rng.choice(count, negatives, replace=False)] = -1
    base = rng.normal(size=(count, dimension))
    if dimension > 1 and shape:
        base /= np.linalg.norm(base, axis=1)[:, None]
        if dimension == 2 and shape == 2:
            angles = np.linspace(0, 2*np.pi, count, endpoint=False)
            base = np.column_stack((np.cos(angles),np.sin(angles))) + .05*rng.normal(size=base.shape)
    base *= np.exp(rng.uniform(np.log(.2), np.log(3.)))
    base -= base[0].copy()
    if dimension > 1:
        base = base @ np.linalg.qr(base[1:dimension+1].T)[0]
    mask = np.ones_like(base, dtype=bool)
    for index in range(dimension):
        mask[index, index:] = False
    indices = np.flatnonzero(mask)
    def unpack(x):
        points = np.zeros_like(base)
        points[mask] = x
        return points
    def residual(x):
        return geometry(unpack(x), charges)[0][mask]
    def jacobian(x):
        matrix = -characteristic(unpack(x), charges, 0.)
        return matrix[np.ix_(indices, indices)]
    solution = least_squares(residual, np.clip(base[mask], -7.99, 7.99), jac=jacobian,
                             bounds=(-8., 8.), max_nfev=120, ftol=None, xtol=3e-13, gtol=2e-14)
    points = unpack(solution.x)
    min_distance = np.min(pdist(points))
    if min_distance < .025:
        return 'near-coincidence', None
    error = np.max(np.linalg.norm(geometry(points, charges)[0],axis=1))
    if error > 2e-9:
        return 'residual', None
    points -= np.mean(points,axis=0)
    points = np.pad(points, ((0,0),(0,3-dimension)))
    eigenvalues = np.linalg.eigvalsh(-characteristic(points,charges,0))
    positive = eigenvalues[-1]
    rate = None
    if positive > 1e-7:
        def lowest(lam):
            return np.linalg.eigvalsh(characteristic(points,charges,lam))[0]
        right = max(1, 2*np.sqrt(positive))
        while lowest(right) < 0:
            right *= 2
        rate = brentq(lowest,0,right)
    # Rotation/permutation/sign-inversion invariant fingerprint for counting
    # distinct distance spectra; collisions do not establish congruence.
    distance_square = np.sum((points[:,None]-points[None,:])**2,axis=2)
    fingerprint = [count, int(negatives)]
    for product in (1,-1):
        sel=np.triu(np.outer(charges,charges)==product,1)
        fingerprint += np.round(np.sort(distance_square[sel]),5).tolist()
    return 'accepted', dict(seed=int(seed), points=points.tolist(), charges=charges.tolist(),
                            rank=int(np.linalg.matrix_rank(points, tol=2e-5)), residual=float(error),
                            minimum=float(min_distance), static_eigenmax=float(positive),
                            real_rate=rate, fingerprint=fingerprint)


def block(item):
    start, count, dimensions, length = item
    tally=Counter()
    hits={}
    for offset in range(length):
        seed=start+offset
        status, result=survey_start(seed,count,dimensions,seed%3)
        tally[status]+=1
        if result is not None:
            label=json.dumps(result['fingerprint'])
            hits.setdefault(label,result)
    return dict(start=start, count=count, dimension=dimensions, tally=dict(tally), hits=list(hits.values()))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--out',type=Path)
    p.add_argument('--blocks',type=int,default=50)
    p.add_argument('--block-size',type=int,default=12)
    p.add_argument('--workers',type=int,default=4)
    p.add_argument('--start',type=int,default=0)
    p.add_argument('--max-members',type=int,default=10)
    args=p.parse_args()
    if args.controls:
        stationary_check()
        return
    args.out.parent.mkdir(parents=True,exist_ok=True)
    jobs=[]
    for i in range(args.blocks):
        base=args.start+i
        n=3+(base//3)%(args.max_members-2)
        dim=min(1+base%3,n-1)
        jobs.append((100_000+base*args.block_size,n,dim,args.block_size))
    t=time.monotonic()
    with args.out.open('x') as stream, ProcessPoolExecutor(max_workers=args.workers) as pool:
        for index,result in enumerate(pool.map(block,jobs),1):
            print(json.dumps(result,separators=(',',':')),file=stream,flush=True)
            if index==1 or index%20==0 or index==len(jobs):
                print(f'{index}/{len(jobs)} blocks after {time.monotonic()-t:.1f}s',flush=True)


if __name__ == '__main__':
    main()
