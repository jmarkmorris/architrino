"""Propagate a six-parameter box of whole-past skew lines through every chart."""
import argparse
import contextlib
import importlib.util
import itertools
import json
import sys
from pathlib import Path

from flint import arb as A


def load(name):
    path = Path(__file__).with_name('smooth-reception-' + name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


coast = load('skew-coast-enclosure')
wake, trailer, prefix, fold = coast.nw, coast.tr, coast.pre, coast.fo
tail = load('spatial-tail-enclosure')
modules = dict(prefix=prefix, fold=fold, trailer=trailer, wake=wake, coast=coast, tail=tail)
CENTERS = [A('5.3125'), A('.4375'), A('.98828125'), A('.98046875'), A('-.0546875'), A('-.046875')]


def install_box(bits):
    radius = A(1) / (2 ** bits) if bits else A(0)
    values = [v + (-radius).union(radius) for v in CENTERS]
    gap, offset, lead, wx, wy, wz = values
    sites = [[A(0), A(0), A(0)], [gap, offset, A(0)]]
    drifts = [[lead, A(0), A(0)], [wx, wy, wz]]
    # Both geometry modules bind their default source lists when loaded.
    # Slice assignment also updates those defaults. All nested prefix
    # instruments are the same instances, loaded by the coasting chart.
    for module in (prefix, tail):
        module.SITES[:] = [list(site) for site in sites]
        module.DRIFTS[:] = [list(w) for w in drifts]
    fold.LEADER_DRIFT = lead
    return values, radius


def run(module, args, directory):
    saved = sys.argv
    sys.argv = [module.__file__, *map(str, args)]
    try:
        with (directory / 'stages.log').open('a') as stream, contextlib.redirect_stdout(stream):
            module.main()
    finally:
        sys.argv = saved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('known', 'run', 'turns'))
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--control-directory', type=Path)
    parser.add_argument('--bits', type=int, default=32)
    parser.add_argument('--germ-bits', type=int, default=20)
    parser.add_argument('--prefix-bins', type=int, default=8192)
    parser.add_argument('--reuse-through-fold',type=Path)
    parser.add_argument('--reuse-through-self',type=Path)
    parser.add_argument('--transport-prebirth',action='store_true')
    parser.add_argument('--entrance-times',type=int,nargs='+',default=[23])
    parser.add_argument('--barriers',nargs='+',default=['.155'])
    args = parser.parse_args()
    directory = args.directory
    directory.mkdir(parents=True, exist_ok=True)
    if args.mode == 'known':
        for name, module in modules.items():
            run(module, ['known', '--output', directory / (name + '-known.json')], directory)
        box, radius = install_box(20)
        for signs in itertools.product((-1, 1), repeat=6):
            corner = [v + sign*radius for v, sign in zip(CENTERS, signs)]
            assert all(b.contains(v) for b, v in zip(box, corner))
        # At t=1,x=2 the positive ray from the affine A has age
        # (2-w)/(1-w), denominator 1-w. Test both box endpoints.
        elapsed = A(1)
        old = fold.ancient_weak(elapsed, [A(2), A(0), A(0)])[0]
        for w in (CENTERS[2]-radius, CENTERS[2]+radius):
            d = (2-w)/(1-w)
            assert old.contains(-d/((1+d*d)**A('1.5')*(1-w)))
        marker = {'control': 'passed', 'covered_analytic_corners': 64, 'old_forward_row': fold.bounds(old)}
        (directory/'box-known.json').write_text(json.dumps(marker)+'\n')
        print(json.dumps(marker))
        return
    if args.bits <= 0:
        raise ValueError('Choose a positive binary exponent for the six widths')
    controls = args.control_directory
    if not controls or json.loads((controls/'box-known.json').read_text())['control'] != 'passed':
        raise ValueError('Run the common known cases before the parameter box')
    box, radius = install_box(args.bits)
    manifest = {'coordinates': ['B_x','B_y','A_vx','B_vx','B_vy','B_vz'],
                'centers': [str(float(x)) for x in CENTERS], 'radius_exact': '2^(-'+str(args.bits)+')',
                'coordinate_intervals': [fold.bounds(z) for z in box], 'stages': []}
    json_path = directory/'result.json'
    def stage(name, mode, extra, output):
        print(name, flush=True)
        args_local = [mode, '--control', controls/(name+'-known.json'), '--output', directory/output, *extra]
        run(modules[name], args_local, directory)
        manifest['stages'].append({'instrument':name, 'arguments':list(map(str,args_local))})
        json_path.write_text(json.dumps(manifest,indent=2)+'\n')
    if args.mode=='turns':
        previous=args.reuse_through_self
        if previous is None or previous.resolve()==directory.resolve():
            raise ValueError('Supply the previous box receipt and a distinct radial output directory')
        certificate=json.loads((previous/'result.json').read_text())
        labels=[s['instrument'] for s in certificate['stages']]
        if (certificate['coordinate_intervals']!=manifest['coordinate_intervals'] or
                not all(k in labels for k in ('prefix','fold','wake','coast','tail'))):
            raise ValueError('These turning intervals require the matching complete launch box')
        manifest['original_launch']=str(previous/'result.json')
        atlas=previous/'leader.json';first=previous/'fold.json'
        stage('fold','incoming-radial',['--atlas',atlas,'--bins',512],'minimum.json')
        stage('wake','run',['--atlas',atlas,'--first',first,'--event',previous/'birth.json',
              '--fold-history',previous/'fold-history.json','--regular-history',previous/'regular-history.json',
              '--germ-bits',18,'--bins',2048,'--until',10,'--radial-turn'],'maximum.json')
        stage('coast','run',['--atlas',atlas,'--entry',previous/'self-join.json',
              '--bins',1024,'--targets',23],'coast.json')
        manifest['minimum']=json.loads((directory/'minimum.json').read_text())['radial_minimum']
        manifest['maximum']=json.loads((directory/'maximum.json').read_text())['radial_maximum']
        last=json.loads((directory/'coast.json').read_text())['targets'][-1]
        manifest['gap_at_23']=last['gap'];manifest['gap_rate_at_23']=last['gap_rate']
        json_path.write_text(json.dumps(manifest,indent=2)+'\n')
        return
    atlas=directory/'leader.json'; first=directory/'fold.json'; event=directory/'birth.json'
    fold_cells=directory/'fold-history.json'; regular_cells=directory/'regular-history.json'
    other=args.reuse_through_self or args.reuse_through_fold
    if other:
        previous=json.loads((other/'result.json').read_text())
        if (previous['radius_exact']!=manifest['radius_exact'] or previous['centers']!=manifest['centers']
                or previous['coordinate_intervals']!=manifest['coordinate_intervals'] or
                [stage['instrument'] for stage in previous['stages'][:2]]!=['prefix','fold']):
            raise ValueError('Reused source arcs must cover the identical parameter box')
        atlas=other/'leader.json';first=other/'fold.json';fold_cells=other/'fold-history.json'
        manifest['reused_prefix_and_fold']=str(other/'result.json')
    else:
        stage('prefix','return',['--bins',args.prefix_bins,'--order',10,'--germ-bits',args.germ_bits,'--through',25,
                                 '--late-bins',256,'--atlas',atlas],'first.json')
        stage('fold','outgoing',['--atlas',atlas,'--bins',65536,'--steps',2048,'--history',fold_cells],'fold.json')
    if args.reuse_through_self:
        if 'wake' not in [s['instrument'] for s in previous['stages']]:
            raise ValueError('Previous run did not verify its second self join')
        join=other/'self-join.json'
        manifest['reused_through_second_self']=str(other/'result.json')
    else:
        if args.transport_prebirth:
            stage('coast','prebirth',['--atlas',atlas,'--entry',first,'--history',regular_cells,'--bins',2048],'birth.json')
        else:
            stage('trailer','run',['--atlas',atlas,'--entry',first,'--history',regular_cells,'--bins',2048],'birth.json')
        stage('wake','run',['--atlas',atlas,'--first',first,'--event',event,'--fold-history',fold_cells,
                            '--regular-history',regular_cells,'--germ-bits',16,'--bins',1024,'--until',10],'self-join.json')
        join=directory/'self-join.json'
    stage('coast','run',['--atlas',atlas,'--entry',join,'--bins',1024,'--targets',*args.entrance_times],'coast.json')
    for time in args.entrance_times:
        for barrier in args.barriers:
            try:
                stage('tail','prefix',['--prefix',directory/'coast.json','--through',time,'--sharp-geometry','--energy-barrier',barrier,
                                       '--minimum-leader-vx','2.098','--maximum-leader-speed','2.13'],'tail.json')
            except ValueError as error:
                print('Unresolved tail',time,barrier,error,flush=True);continue
            check=json.loads((directory/'tail.json').read_text())
            if check['circulation_certified_conditionally'] and check['nonconstant_gap_certified_conditionally']:break
        else:continue
        break
    else:raise ValueError('No chosen time and barrier encloses both targeted diagnostics')
    result=json.loads((directory/'tail.json').read_text())
    if not (result['circulation_certified_conditionally'] and result['nonconstant_gap_certified_conditionally']):
        raise ValueError('Tail bound does not establish both targeted diagnostics')
    manifest['grade']='computer-assisted all-time trapping, breathing and circulation for the six-dimensional normalized launch box'
    result['grade']=manifest['grade'];result['initial_radius_exact']=manifest['radius_exact']
    (directory/'tail.json').write_text(json.dumps(result,indent=2)+'\n')
    manifest['limiting_angular']=result['limiting_angular'];manifest['limiting_energy']=result['limiting_energy']
    json_path.write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(manifest,indent=2))


if __name__ == '__main__':
    main()
