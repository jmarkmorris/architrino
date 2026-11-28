"""Manual ordinary EOM check for a finite-age transverse arrival fold on a proposed free step."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import runpy
import statistics
import subprocess
import time


def request(positions, velocities, charges, depth, end, step):
    paths = []
    for i, (position, velocity, charge) in enumerate(zip(positions, velocities, charges)):
        coefficients = [[str(float(x - depth * v)), str(float(v)), '0', '0']
                        for x, v in zip(position, velocity)]
        segment = dict(start=str(-depth), end='0', coefficients=coefficients,
                       positionErrors=['0'] * 3, velocityErrors=['0'] * 3)
        paths.append(dict(pathId=str(i), charge=str(charge), history=dict(kind='cubic', segments=[segment])))
    return dict(schema='eom_evolution_request/v2', runId='display-affine-fold',
                model=dict(compositionId='smooth-short-range/v1', fieldSpeed='1', coupling='1'),
                interval=dict(start='0', end=str(end)), paths=paths,
                numerics=dict(errorBoundChecking='none', initialStep=str(step), maximumStep=str(step),
                              minimumStep=str(step), maxStepAttempts=10000, rootTolerance='1e-11', threadCount=1))


def pair(x=-2.25, y=4, z=0, vy=-2, vz=0, depth=16, end=1, step=1):
    return request([(0, 0, 0), (x, y, z)], [(1.25, 0, 0), (1.25, vy, vz)], [1, -1],
                   depth, end, step)


def split_source(curved=False, displaced=False):
    case = pair()
    pieces = case['paths'][0]['history']['segments']
    old = pieces[0]
    old['end'] = '-4.5'
    if curved:
        # Add (s+4.5)^2/256 before the join. Position and velocity still agree at the join.
        old['coefficients'][0] = [str(-20+11.5**2/256), str(1.25-23/256), str(1/256), '0']
    elif displaced:
        # The allowed join tolerance admits this old offset. Its extrapolated
        # fold lies after the old piece; the new line's fold is at its left edge.
        old['coefficients'][0][0] = '-20.03125'
        old['positionErrors'][0] = '0.03125'
    pieces.append(dict(start='-4.5', end='0', coefficients=[['-5.625', '1.25', '0', '0'],
                       ['0']*4, ['0']*4], positionErrors=['0']*3, velocityErrors=['0']*3))
    return case


def translated():
    case = pair()
    epoch = 100000000
    case['interval'] = dict(start=str(epoch), end=str(epoch+1))
    for path in case['paths']:
        piece = path['history']['segments'][0]
        piece['start'], piece['end'] = str(epoch-16), str(epoch)
        for axis in piece['coefficients']:
            axis[0] = str(1000000+float(axis[0]))
    return case


def self_fold():
    case=pair()
    leader = case['paths'][0]
    case['paths'] = [leader]
    case['model']['coupling'] = '0.00001'
    pieces = leader['history']['segments']
    pieces[0]['end'] = '-1'
    # A smooth Hermite turn connects the old coasting path to the new receiver state.
    pieces.append(dict(start='-1', end='0', coefficients=[['-1.25','1.25','-6.75','4.5'],
                       ['0','0','14','-10'], ['0']*4], positionErrors=['0']*3, velocityErrors=['0']*3))
    return case


def execute(binary, case, with_digest=False):
    start = time.perf_counter()
    raw = subprocess.run([binary, 'eom-v2'], input=json.dumps(dict(operation='evolve', request=case)),
                         capture_output=True, text=True, check=True, timeout=180)
    elapsed = time.perf_counter() - start
    result = json.loads(raw.stdout)
    assert result.get('status') in ('completed', 'halted'), result.get('error', result.get('code'))
    ends = [[s['end'] for s in p['segments']] for p in result['publishedExtensions']]
    assert all(row == ends[0] for row in ends), ends
    row = dict(status=result['status'], halt=(result.get('halt') or {}).get('code'),
               accepted=len(ends[0]), end=float(ends[0][-1]) if ends[0] else float(case['interval']['start']))
    if with_digest:
        encoded = json.dumps(result['publishedExtensions'], sort_keys=True).encode()
        row.update(extension_sha256=hashlib.sha256(encoded).hexdigest(), wall_seconds=elapsed)
    return row


def geometry_controls():
    # With V=5/4 e_x and g_x=-9/4 the double causal root has age 5.
    # D=g_x^2-(9/16)(y^2+z^2). Its two ordinary roots exist for y^2+z^2<9.
    discriminant = lambda y, z: F(81, 16) - F(9, 16) * (y*y + z*z)
    fold = F(1, 2)
    assert discriminant(4-2*fold, 0) == 0
    assert (F(5, 4) * F(9, 4)) / F(9, 16) == 5 and fold - 5 == F(-9, 2)
    assert discriminant(4, 0) < 0 < discriminant(2, 0)
    assert discriminant(4, 0) < 0 and discriminant(-4, 0) < 0 < discriminant(0, 0)
    assert discriminant(3, 0) == 0 and discriminant(3, 1) == discriminant(3, -1) < 0
    print('Exact rational cone, age, source-time coverage, two-crossing and grazing controls passed.', flush=True)


def capture(step):
    # Binary64 midpoint of the independently bounded k=1 Taylor release.
    t = -.018774223503015247
    x = [(0, 0, 0), (0, 44/15+(7/3)*t, .25), (-2.2095635537323366, .0071618794191605035, .2499850025508269)]
    v = [(3, 0, 0), (3, 7/3, 0), (3+.5170038951191829, -.38659635931570615, .0015961424546005493)]
    return request(x, v, [1, 1, -1], 16, .0625, step)


def run(args):
    geometry_controls()
    cases = dict(
        separated=pair(y=6, vy=-1), grazing=pair(y=3, z=1, vy=0, vz=-2),
        future_only=pair(x=2.25), no_source_coverage=pair(depth=4),
        source_endpoint=pair(depth=4.5), right_endpoint=pair(end=.5),
        interior=pair(), two_crossings=pair(vy=-8),
        identical_source_join=split_source(), curved_source_join=split_source(curved=True),
        offset_source_join=split_source(displaced=True), translated=translated(),
        same_step_emitter=pair(x=-9/64, y=11/16, vy=-1), delayed_self=self_fold(),
        rotated=request([(0,0,0),(-1.35,-1.8,4)],[(.75,1,0),(.75,1,-2)],[1,-1],16,1,1),
        left_endpoint=pair(y=3), comoving_on_cone=pair(y=3,vy=0),
    )
    wanted = {'interior', 'two_crossings', 'identical_source_join', 'same_step_emitter', 'delayed_self', 'rotated', 'translated'}
    for variant in ('canonical/v1', 'logarithmic/v1', 'radial-three-halves/v1', 'weber-instantaneous/v1'):
        cases[variant] = pair()
        cases[variant]['model']['compositionId'] = variant
        if variant != 'weber-instantaneous/v1':
            wanted.add(variant)
    rows = {}
    for name, case in cases.items():
        rows[name] = execute(args.binary, case)
        crossed = (name in wanted and not args.baseline) or name in {'left_endpoint','comoving_on_cone'}
        want = ('halted', 'display_singular_chart') if crossed else ('completed', '')
        assert (rows[name]['status'], rows[name]['halt']) == want, (name, rows[name], want)
        assert rows[name]['accepted'] == (0 if crossed else 1), (name, rows[name])
        print(name, rows[name], flush=True)
    for n in range(7, 15):
        step=2.**-n
        start=time.perf_counter()
        row=execute(args.binary, capture(step))
        row['wall_seconds']=time.perf_counter()-start
        rows[f'capture_2^-{n}']=row
        if args.baseline:
            assert row['status']=='completed' and row['end']==.0625, row
        else:
            assert row['halt']=='display_singular_chart' and 0 < row['end'] < .025, row
        print(f'capture_2^-{n}', row, flush=True)
    if args.out:
        args.out.write_text(json.dumps(rows, indent=2)+'\n')


def compare_regular(args):
    geometry_controls()
    lattice = runpy.run_path(str(Path(__file__).resolve().parents[2]/'lattice-research/smooth-moving-four-layers.py'))
    p, q, _, edges = lattice['finite_patch']([0, 11.222450841626074, 12.898278341668902, 15.229041777149327], 1.5, True)
    assert len(q)==136 and edges==1110
    plane = [(0,i,j) for i in range(9) for j in range(9)]
    cases = dict(
        subwake=request(plane[:24], [(0,0,0)]*24, [1,-1]*12, 32, .25, 1/64),
        no_arrivals=request(plane, [(2,0,0)]*81, [1]*81, 32, .5, 1/16),
        active_layers=request(p, [(2,0,0)]*136, q, 48, .5, 1/16),
    )
    results = {}
    for name, case in cases.items():
        case['numerics']['threadCount'] = args.comparison_threads
        trials = {'old':[], 'new':[]}
        for order in [('old','new'),('new','old'),('old','new')]:
            for version in order:
                binary = args.compare if version=='old' else args.binary
                row = execute(binary, case, with_digest=True)
                assert row['status']=='completed' and row['end']==float(case['interval']['end']), (name,row)
                trials[version].append(row)
        assert len({row['extension_sha256'] for group in trials.values() for row in group})==1, (name,trials)
        results[name] = {k:[row['wall_seconds'] for row in group] for k,group in trials.items()}
        results[name]['sha256'] = trials['new'][0]['extension_sha256']
        results[name]['median_ratio'] = statistics.median(results[name]['new'])/statistics.median(results[name]['old'])
        print(name, results[name], flush=True)
    if args.out:
        args.out.write_text(json.dumps(results, indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--controls', action='store_true')
    parser.add_argument('--binary', type=Path)
    parser.add_argument('--baseline', action='store_true', help='Expect the old endpoint-only behavior.')
    parser.add_argument('--out', type=Path)
    parser.add_argument('--compare', type=Path, help='Compare regular trajectories and wall-clock cost to this earlier binary.')
    parser.add_argument('--comparison-threads', type=int, default=1)
    args=parser.parse_args()
    if args.controls:
        geometry_controls()
    elif args.compare:
        compare_regular(args)
    else:
        run(args)
