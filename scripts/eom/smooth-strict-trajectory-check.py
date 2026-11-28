"""Check the smooth EOM Strict trajectory against a separate validated initial-value calculation."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import runpy
import subprocess

from flint import arb, ctx, fmpq

ctx.prec = 192
ROOT = Path(__file__).resolve().parents[2]
make_request = runpy.run_path(str(ROOT / 'scripts/braid-program/smooth-collection-eom.py'))['make_request']


def ball(value):
    rational = Fraction(value)
    return arb(fmpq(rational.numerator, rational.denominator))


def nominal_and_radius(segment, time, velocity):
    delay = Fraction(time) - Fraction(segment['start'])
    result = []
    for row, radius in zip(segment['coefficients'], segment['velocityErrors' if velocity else 'positionErrors']):
        coefficients = list(map(Fraction, row))
        if velocity:
            coefficients = [i * c for i, c in enumerate(coefficients) if i]
        nominal = sum(c * delay ** i for i, c in enumerate(coefficients))
        result.append((ball(nominal), ball(radius)))
    return result


def controls():
    segment = dict(start='0.125',coefficients=[['1','2','3','4']],positionErrors=['.001'],velocityErrors=['.01'])
    for velocity, expected in [(False,Fraction(7,4)),(True,Fraction(17,4))]:
        center, width = nominal_and_radius(segment, '.375', velocity)[0]
        assert center == ball(expected) and width > 0
    # A separate interval with a larger uncertainty must never count as contained.
    assert abs(arb('1 +/- .2')-ball(1)) < ball('.21')
    assert not abs(arb('1 +/- .2')-ball(1)) < ball('.19')
    print('Exact cubic position and velocity at interior time, and both interval comparisons passed.', flush=True)


def execute(binary, operation, request, **extra):
    completed = subprocess.run([binary,'eom-v2'],input=json.dumps(dict(operation=operation,request=request,**extra)),
                               check=True,capture_output=True,text=True)
    return json.loads(completed.stdout)


def strict_request(positions, velocities, end, step, coupling=1):
    request = make_request(positions,velocities,[1,-1],32,end,step,1e-9)
    request['model']['coupling'] = str(coupling)
    request['numerics'].update(errorBoundChecking='strict',maxStepAttempts=64,minimumStep=str(step/16),
                              accelerationTolerance='.01',positionTolerance='.00001',velocityTolerance='.0001')
    request['resources'] = dict(memoryBytes=1073741824)
    return request


def compare(binary, reference):
    data = json.loads(reference.read_text())
    request = strict_request(data['positions'],data['velocities'],data['end'],1/512)
    output = execute(binary,'evolve',request)
    assert output.get('status') == 'completed', output.get('halt',output.get('error'))
    assert output['checkpoint']['data']['providerState']['schema'] == 'smooth-short-range-revalidate-publication/v1'
    checks = []
    for record in data['bounds']:
        t = Fraction(record['t'])
        for path in output['publishedExtensions']:
            index = int(path['pathId'])
            segment = next(s for s in path['segments'] if Fraction(s['start']) < t <= Fraction(s['end']))
            for velocity in (False,True):
                values = record['v' if velocity else 'x'][index]
                for axis, ((center,width), token) in enumerate(zip(nominal_and_radius(segment,t,velocity),values)):
                    error = abs(arb(token)-center)
                    assert error < width, (t,index,velocity,axis,error,width)
                    checks.append(dict(t=float(t),path=index,axis=axis,quantity='v' if velocity else 'x',
                                       error_to_width_ratio_upper=(error/width).upper().str(8)))
    return dict(model=output['modelDigest'],reference=reference.name,comparisons=checks,
                certified_slabs=len(output['ledgers']['ordinarySolutions']))


def weak_pair(binary,coupling):
    request = strict_request([[-.1,0,0],[.1,0,0]],[[0,0,0]]*2,.25,1/32,coupling)
    output = execute(binary,'evolve',request)
    assert output.get('status') == 'completed',output.get('halt',output.get('error'))
    rows = output['ledgers']['partnerRoots']
    assert any(not row['analyticSourceAcceleration'] for row in rows)
    assert all(row['certified'] for row in output['ledgers']['ordinarySolutions'])
    for snapshot in output['ledgers']['pointRoots']:
        for pair in snapshot['pairs']:
            assert pair['rootFreeComplement']
            assert len(pair['roots']) == (pair['transmitterPathId']!=pair['receiverPathId'])
    # Each first slab acceleration interval must include the independent exact t=0 limit.
    distance=ball('.2'); k=ball(str(coupling)); expected=k*distance/(distance**2+k**2)**arb('1.5')
    for path in output['publishedExtensions']:
        row=next(x for x in output['ledgers']['ordinarySolutions'] if x['pathId']==path['pathId'])
        lo,hi=map(ball,row['accelerationBound'][0])
        value=expected if path['pathId']=='0' else -expected
        assert lo < value < hi
    resumed = execute(binary,'resume',request,checkpoint=output['checkpoint']['data'],endTime='.28125')
    assert resumed.get('status')=='completed',resumed.get('halt',resumed.get('error'))
    longer={**request,'interval':{'start':'0','end':'.28125'}}
    full=execute(binary,'evolve',longer)
    assert resumed['checkpoint']['data']['histories']==full['checkpoint']['data']['histories']
    return dict(model=output['modelDigest'],coupling=coupling,end=.25,rows=len(rows),
                evolved_source_rows=sum(not row['analyticSourceAcceleration'] for row in rows),
                validated_path_slabs=len(output['ledgers']['ordinarySolutions']),restart_end=.28125)


if __name__ == '__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path)
    p.add_argument('--reference',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls: controls()
    else:
        result=dict(skew=compare(a.binary,a.reference),weak_pair=weak_pair(a.binary,.000001))
        a.out.write_text(json.dumps(result,indent=2)+'\n')
        print(len(result['skew']['comparisons']),'independent coordinate checks;',result['weak_pair'])
