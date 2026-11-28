"""Finite-time neighbor and trajectory statistics for the periodic random-cube ladder."""

import argparse
import hashlib
import json
import math
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np


SAMPLE_TIMES = (0.0625, 0.125, 0.25, 0.5, 1, 2, 4, 8, 16)
CONTACT = 0.5
MIN_DURATION = 1.0


def read_history(path):
    data = np.genfromtxt(path, delimiter=",", names=True, ndmin=1)
    required = set("t site p x y z vx vy vz".split())
    if not required.issubset(data.dtype.names):
        raise ValueError(f"Missing history columns in {path}")
    n = len(np.unique(data['site']))
    if n < 2 or len(data) % n:
        raise ValueError(f"Incomplete member frame in {path}")
    frames = data.reshape(-1, n)
    if not np.array_equal(frames['site'], np.broadcast_to(np.arange(n), frames.shape)):
        raise ValueError('Expected persistent consecutive site identifiers')
    if not np.all(frames['p'] == frames['p'][0]) or not np.isin(frames['p'], [-1, 1]).all():
        raise ValueError('Changing or invalid polarity')
    time = frames['t'][:, 0]
    if time[0] != 0 or not np.all(np.diff(time) > 0) or not np.all(frames['t'] == time[:, None]):
        raise ValueError('Invalid saved sample times')
    def vector(axes):
        result = np.stack([frames[k] for k in axes], axis=-1)
        if not np.isfinite(result).all():
            raise ValueError('Nonfinite member state')
        return result
    return time, frames['p'][0], vector(('x','y','z')), vector(('vx','vy','vz'))


def vector_norm(x):
    return np.linalg.norm(x, axis=-1)


def rms(x):
    return np.sqrt(np.mean(np.sum(x*x, axis=-1)))


def uniform_nn_probability(n, length, radius):
    if radius > length/2:
        return None
    volume_fraction = (4*math.pi/3)*(radius/length)**3
    return -math.expm1((n-1)*math.log1p(-volume_fraction))


def quantiles(values):
    return [float(x) for x in np.quantile(values, [0.05, 0.5, 0.95])]


def periods(times, active):
    """Maximal runs of saved samples with the same edge present at each sample."""
    changes = np.diff(active.astype(np.int8), axis=0, prepend=0, append=0)
    edge, start = np.where(changes.T == 1)
    end = np.where(changes.T == -1)[1] - 1
    return start, end, edge, times[end] - times[start]


class Geometry:
    def __init__(self, paths, pol, length):
        self.length = length
        self.n = len(pol)
        self.left, self.right = np.triu_indices(self.n, 1)
        self.opposite = pol[self.left] != pol[self.right]
        self.relative = paths[:, self.right] - paths[:, self.left]

    def distances(self, offsets=None):
        x = self.relative if offsets is None else self.relative + (offsets[self.right]-offsets[self.left])
        x = x - self.length * np.rint(x/self.length)
        return vector_norm(x)

    def graph(self, distance):
        matrix = np.full((len(distance), self.n, self.n), np.inf)
        matrix[:, self.left, self.right] = distance
        matrix[:, self.right, self.left] = distance
        neighbor = np.argmin(matrix, axis=-1)
        nearest = np.min(matrix, axis=-1)
        if self.n > 2:
            second = np.partition(matrix, 1, axis=-1)[:, :, 1]
            neighbor[second-nearest <= 32*np.finfo(float).eps*self.length] = -1
        mutual = (neighbor[:, self.left] == self.right) & (neighbor[:, self.right] == self.left)
        return nearest, neighbor, mutual


def snapshot(geo, d, nearest, nn, mutual, pol):
    valid = nn >= 0
    unique = np.flatnonzero(valid)
    result = {
        'median_nearest': float(np.median(nearest)), 'mean_nearest': float(np.mean(nearest)),
        'fraction_nearest_within_half': float(np.mean(nearest <= CONTACT)),
        'nearest_opposite_fraction': float(np.mean(pol[unique] != pol[nn[unique]])) if len(unique) else None,
        'mutual_count': int(mutual.sum()), 'opposite_mutual_count': int(np.sum(mutual & geo.opposite)),
        'ambiguous_nearest_count': int((~valid).sum()),
    }
    for code, r in [('half', CONTACT), ('one', 1.0)]:
        edges = d <= r
        result[f'pairs_within_{code}'] = int(edges.sum())
        result[f'opposite_pairs_within_{code}'] = int(np.sum(edges & geo.opposite))
    return result


def time_indices(time):
    indices = {'launch': 0, 'last': len(time)-1}
    for t in SAMPLE_TIMES:
        ii = np.flatnonzero(np.abs(time-t) <= 1e-10)
        if len(ii):
            indices[f'{t:g}'] = int(ii[0])
    return indices


def geometry_stats(geo, time, pol, d, ix):
    nearest, nn, mutual = geo.graph(d)
    close = mutual & (d <= CONTACT) & geo.opposite
    start, end, edge, duration = periods(time, close)
    sustained = duration >= MIN_DURATION-1e-10
    new = start > 0
    spacing_cut = min(CONTACT, 0.5*geo.length/geo.n**(1/3))
    compact = mutual & (d<=spacing_cut) & geo.opposite
    cs, ce, _, cd = periods(time, compact)
    nmember = np.any((nn[1:] != nn[:-1]) & (nn[1:] >= 0) & (nn[:-1] >= 0), axis=0)
    initial = mutual[0]
    always = np.all(mutual, axis=0)
    result = {
        'changed_nearest_fraction': float(nmember.mean()),
        'initial_mutual_count': int(initial.sum()), 'mutual_all_samples': int(always.sum()),
        'retained_initial_mutual_fraction': float(always.sum()/initial.sum()) if initial.any() else None,
        'opposite_close_mutual_launch': int(close[0].sum()), 'opposite_close_mutual_last': int(close[-1].sum()),
        'sustained_opposite_mutual_episodes': int(sustained.sum()),
        'new_sustained_opposite_mutual_episodes': int(np.sum(sustained & new)),
        'new_sustained_from_distant_launch': int(np.sum(sustained & new & (d[0,edge]>CONTACT))),
        'spacing_adjusted_cut': spacing_cut,
        'new_sustained_spacing_adjusted': int(np.sum((cs>0)&(cd>=MIN_DURATION-1e-10))),
        'new_sustained_still_close_at_last': int(np.sum(sustained & new & (end == len(time)-1))),
        'new_longest_duration': float(np.max(duration[new], initial=0)),
        'longest_duration': float(np.max(duration, initial=0)),
        'snapshots': {k: snapshot(geo, d[i], nearest[i], nn[i], mutual[i], pol) for k,i in ix.items()},
    }
    return result, (start, end, edge, duration), (nn, mutual)


def motion(time, pos, vel, length, ix):
    n = len(pos[0])
    step = vector_norm(np.diff(pos, axis=0))
    walked = np.vstack((np.zeros(n), np.cumsum(step, axis=0)))
    winding = np.floor(pos/length).astype(np.int64)
    faces = np.abs(np.diff(winding, axis=0)).sum(axis=-1)
    total = np.vstack((np.zeros(n, dtype=int), np.cumsum(faces, axis=0)))
    out = {}
    for k,i in ix.items():
        out[k] = {
            'rms_speed': float(rms(vel[i])), 'max_speed': float(vector_norm(vel[i]).max()),
            'mean_path': float(walked[i].mean()), 'max_path': float(walked[i].max()),
            'median_path_over_spacing': float(np.median(walked[i])/(length/n**(1/3))),
            'median_net_displacement': float(np.median(vector_norm(pos[i]-pos[0]))),
            'face_crossings': int(total[i].sum()), 'members_crossed': int(np.sum(total[i] > 0)),
            'max_net_axis_winding': int(np.abs(winding[i]-winding[0]).max()),
            'members_path_at_least_L': int(np.sum(walked[i] >= length)),
        }
    return out


def examples(geo, time, pos, vel, d, episodes):
    start, end, edge, duration = episodes
    if not len(start):
        return {}
    best = {}
    for name, select in [('overall', np.ones(len(start), dtype=bool)), ('new', start>0)]:
        idx = np.flatnonzero(select)
        if not len(idx):
            continue
        k = idx[np.argmax(duration[idx])]
        a, b, e = start[k], end[k], edge[k]
        i,j = geo.left[e],geo.right[e]
        relv = vel[a:b+1, j] - vel[a:b+1, i]
        center = (pos[a:b+1,i]+pos[a:b+1,j])/2
        best[name] = {
            'sites': [int(i),int(j)], 'time': [float(time[a]),float(time[b])],
            'duration': float(duration[k]), 'launch_gap': float(d[0,e]),
            'gap_min': float(d[a:b+1,e].min()), 'gap_max': float(d[a:b+1,e].max()),
            'last_gap_in_episode': float(d[b,e]), 'last_run_gap': float(d[-1,e]),
            'max_relative_speed': float(vector_norm(relv).max()), 'last_relative_speed': float(vector_norm(relv[-1])),
            'center_path': float(vector_norm(np.diff(center,axis=0)).sum()),
            'sampled_through_last': bool(b==len(time)-1),
        }
    return best


def sign_randomization(geo, pol, d, graph, ix, rng, draws):
    labels = np.array([rng.permutation(pol) for _ in range(draws)])
    signs = labels[:,geo.left] != labels[:,geo.right]
    out = {}
    nn, mutual = graph
    for k,i in ix.items():
        valid = np.flatnonzero(nn[i]>=0)
        shuffled_nn = np.sum(labels[:,valid] != labels[:,nn[i,valid]], axis=1)
        edges = d[i] <= CONTACT
        out[k] = {
            'close_opposite_count_q05_q50_q95': quantiles(signs[:,edges].sum(axis=1)),
            'mutual_opposite_count_q05_q50_q95': quantiles(signs[:,mutual[i]].sum(axis=1)),
            'nearest_opposite_fraction_q05_q50_q95': quantiles(shuffled_nn/len(valid)) if len(valid) else None,
        }
    return out


def analyze(time, pol, pos, vel, length, draws, seed):
    if length <= 0 or draws < 1:
        raise ValueError('Positive cell length and control draw count required')
    ix = time_indices(time)
    geo = Geometry(pos, pol, length)
    d = geo.distances()
    observed, intervals, graph = geometry_stats(geo,time,pol,d,ix)
    rng = np.random.default_rng(seed)
    out = {
        'n': len(pol), 'plus': int(np.sum(pol>0)), 'length': length,
        'frames': len(time), 'end_time': float(time[-1]), 'control_draws': draws, 'control_seed': seed,
        'sample_dt_min': float(np.diff(time).min()) if len(time)>1 else None,
        'sample_dt_max': float(np.diff(time).max()) if len(time)>1 else None,
        'uniform_expected_nn_within_half': uniform_nn_probability(len(pol),length,CONTACT),
        'random_sign_opposite_probability': float(np.mean(geo.opposite)),
        'observed': observed, 'motion': motion(time,pos,vel,length,ix),
        'example': examples(geo,time,pos,vel,d,intervals),
        'shuffled_signs': sign_randomization(geo,pol,d,graph,ix,rng,draws),
    }
    keys = ['changed_nearest_fraction','mutual_all_samples','sustained_opposite_mutual_episodes',
            'new_sustained_from_distant_launch','new_sustained_spacing_adjusted',
            'new_sustained_opposite_mutual_episodes','new_longest_duration','new_sustained_still_close_at_last','longest_duration']
    snapshot_keys = ['median_nearest','mean_nearest','fraction_nearest_within_half','pairs_within_half',
                     'opposite_pairs_within_half','pairs_within_one','opposite_pairs_within_one']
    controls = {k:[] for k in keys}
    controls_by_time = {name:{k:[] for k in snapshot_keys} for name in ix}
    for _ in range(draws):
        offsets = rng.uniform(0,length,(len(pol),3))
        stats,_,_ = geometry_stats(geo,time,pol,geo.distances(offsets),ix)
        for k in controls:
            controls[k].append(stats[k])
        for name in ix:
            for k in snapshot_keys:
                controls_by_time[name][k].append(stats['snapshots'][name][k])
    out['translated_paths'] = {k:quantiles(a) for k,a in controls.items()}
    out['translated_path_trials'] = {k: controls[k] for k in ['new_sustained_opposite_mutual_episodes',
        'new_sustained_spacing_adjusted','new_sustained_from_distant_launch','changed_nearest_fraction']}
    out['translated_paths']['snapshots'] = {n:{k:quantiles(a) for k,a in stats.items()}
                                            for n,stats in controls_by_time.items()}
    return out


def controls():
    from scipy.spatial import cKDTree
    from tempfile import TemporaryDirectory
    time = np.arange(5, dtype=float)
    pol = np.array([1,-1,1,-1])
    x0 = np.array([[9.9,1,1], [0.1,1,1], [4,1,1], [4.4,1,1]])
    v = np.zeros((5,4,3))
    v[:,:,0] = 0.2
    x = x0[None] + time[:,None,None]*v
    r = analyze(time,pol,x,v,10,7,3158)
    assert r['observed']['mutual_all_samples'] == 2
    assert r['observed']['sustained_opposite_mutual_episodes'] == 2
    assert r['observed']['new_sustained_opposite_mutual_episodes'] == 0
    np.testing.assert_allclose(r['observed']['snapshots']['last']['mean_nearest'],0.3)
    assert r['motion']['last']['face_crossings'] == 1
    np.testing.assert_allclose(r['motion']['last']['mean_path'],0.8)
    np.testing.assert_allclose(r['example']['overall']['max_relative_speed'],0)
    # One sampled pair enters the fixed distance threshold at t=1 and
    # leaves after t=3. In a two-member cell nearest identity cannot change.
    two = np.zeros((5,2,3)); two[:,1,0] = [1,0.4,0.3,0.2,0.6]
    a = analyze(time,pol[:2],two,np.zeros_like(two),10,3,9)
    assert a['observed']['new_sustained_opposite_mutual_episodes'] == 1
    assert a['observed']['new_sustained_still_close_at_last'] == 0
    np.testing.assert_allclose(a['example']['new']['duration'],2)
    np.testing.assert_allclose(uniform_nn_probability(2,2,0.5),math.pi/48)
    with TemporaryDirectory() as folder:
        directory=Path(folder)
        a['launch_position_sha256']='fixture'
        (directory/'run.json').write_text(json.dumps(a))
        manifest=directory/'manifest.json'
        manifest.write_text(json.dumps({'runs':[{'status':'run.json'},{'status':'run.json'}]}))
        totals=episode_totals(manifest,directory,2)
        assert totals['unique_runs']==1 and totals['new_sustained_opposite_mutual_episodes']['observed']==1
    # Independently implemented periodic tree across wrap points and
    # multiple tracked windings, with genuinely unaligned 3-D sites.
    rng = np.random.default_rng(81)
    pos = rng.normal(size=(6,10,3))*11
    geo = Geometry(pos, np.tile([1,-1],5), 3.5)
    nearest, nn, _ = geo.graph(geo.distances())
    for i, frame in enumerate(pos):
        wrapped = np.mod(frame, 3.5)
        distance, ids = cKDTree(wrapped, boxsize=3.5).query(wrapped, k=2)
        np.testing.assert_allclose(nearest[i], distance[:,1], atol=1e-13)
        np.testing.assert_array_equal(nn[i], ids[:,1])
    print('Two coasting opposite pairs, one periodic face crossing, one temporary two-member encounter, analytic uniform-neighbor probability and an independent periodic KD-tree all passed.')


def reduce_run(status_path, directory, draws, seed, overwrite):
    path = status_path.with_suffix('.csv')
    if not path.exists():
        return False
    status = json.loads(status_path.read_text())
    if not {'status','N','L','last'}.issubset(status):
        return False
    dest = directory / status_path.name
    if dest.exists() and not overwrite:
        previous = json.loads(dest.read_text())
        if ('translated_path_trials' in previous and previous['control_draws']==draws
                and previous['analysis_seed']==seed and previous['solver_status']==status):
            return True
    time, pol, pos, vel = read_history(path)
    if len(pol) != status['N'] or not np.isclose(time[-1], status['last'],atol=1e-10,rtol=0):
        raise ValueError(f'History and status mismatch for {path}')
    fingerprint = hashlib.sha256(pos[0].astype('<f8').tobytes()).hexdigest()
    control_seed = seed+int(fingerprint[:12],16)
    record = analyze(time,pol,pos,vel,float(status['L']),draws,control_seed)
    record['launch_position_sha256'] = fingerprint
    record['analysis_seed'] = seed
    record['solver_status'] = status
    record['source_stem'] = path.stem
    # The measured starts are uniformly static. The exact coasting comparison
    # keeps the launch geometry at all times for this condition.
    if np.all(vel[0]==0):
        record['static_replay'] = {'new_sustained_opposite_mutual_episodes':0,
            'changed_nearest_fraction':0, 'snapshots':record['observed']['snapshots']['launch']}
    directory.mkdir(parents=True,exist_ok=True)
    temp = dest.with_suffix('.tmp')
    temp.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n')
    temp.replace(dest)
    print(f"{path.stem}  N={len(pol)}  t={time[-1]:g}  {status['status']}",flush=True)
    return True


def episode_totals(manifest, directory, min_n):
    rows=[]
    seen=set()
    for entry in json.loads(manifest.read_text())['runs']:
        row=json.loads((directory/entry['status']).read_text())
        key=(row['launch_position_sha256'],row['n'],row['length'])
        if key in seen or row['n']<min_n:
            continue
        seen.add(key)
        rows.append(row)
    result={'unique_runs':len(rows),'duration_at_least_one':sum(v['end_time']>=MIN_DURATION for v in rows)}
    for key in ('new_sustained_opposite_mutual_episodes','new_sustained_from_distant_launch','new_sustained_spacing_adjusted'):
        shuffled=np.sum([v['translated_path_trials'][key] for v in rows],axis=0)
        result[key]={'observed':sum(v['observed'][key] for v in rows),
                     'translation_mean':float(shuffled.mean()),'translation_q05_q50_q95':quantiles(shuffled)}
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--input',type=Path)
    parser.add_argument('--out',type=Path)
    parser.add_argument('--draws',type=int,default=63)
    parser.add_argument('--seed',type=int,default=20261124)
    parser.add_argument('--overwrite',action='store_true')
    parser.add_argument('--pattern',default='*.json')
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--totals',type=Path,help='Write deduplicated episode totals from completed --out records for --input manifest.')
    args = parser.parse_args()
    if args.controls:
        controls()
    else:
        if args.input is None or args.out is None:
            parser.error('--input and --out are required')
        if args.totals:
            result={f'N_at_least_{n}':episode_totals(args.input,args.out,n) for n in (2,4)}
            args.totals.write_text(json.dumps(result,indent=2)+'\n')
            raise SystemExit(0)
        if args.input.is_file() and args.input.name.startswith('manifest-'):
            entries = json.loads(args.input.read_text())['runs']
            paths = [args.input.parent/row['status'] for row in entries]
        else:
            paths = [args.input] if args.input.is_file() else sorted(args.input.glob(args.pattern))
        paths = [p for p in paths if p.exists() and not p.name.startswith('control-')]
        if args.workers==1:
            for path in paths:
                reduce_run(path,args.out,args.draws,args.seed,args.overwrite)
        else:
            with ProcessPoolExecutor(max_workers=args.workers) as pool:
                jobs = [pool.submit(reduce_run,p,args.out,args.draws,args.seed,args.overwrite) for p in paths]
                for job in jobs:
                    job.result()
