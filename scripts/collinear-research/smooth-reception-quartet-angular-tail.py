"""Integrated angular torque of the two linear quartet shape modes."""
import argparse
import json
import math
from pathlib import Path
import re

from flint import arb as A, ctx

ctx.prec = 128
SITES = (A(17) / 8, A(1) / 8)
SPEED = A('1.793')
MAX_SPEED = A('1.796')
MAX_GAP = A('2.95')
MAX_RELATIVE_SPEED = A('.174')


def integral(power, start, offset, speed):
    return 1 / ((power - 1) * speed * (start - offset) ** (power - 1))


def upper(value):
    return math.nextafter(float(value.upper()), math.inf)


def extract(receipt, prefix):
    line = next(line for line in receipt.splitlines() if line.startswith(prefix))
    pairs = []
    for low, high in re.findall(r'\[([^,]+),([^\]]+)\]', line):
        lo, hi = A(low), A(high)
        pad = A('1e-14')*(1+max(abs(lo).upper(),abs(hi).upper()))
        pairs.append((lo-pad,hi+pad))
    return pairs


def absolute(interval):
    return max(abs(interval[0]).upper(), abs(interval[1]).upper())


def control():
    # Integral of 1/(4+2t)^3 is 1/64. The two-site indexed parsing checks
    # which of the terminal positions and velocities the torque uses.
    assert integral(3, A(5), A(1), A(2)).contains(A(1)/64)
    parsed = extract('mode tail m [-2,-1] [4,5]', 'mode tail')
    assert parsed[0][0] < -2 and parsed[0][1] > -1 and parsed[1][0] < 4 and parsed[1][1] > 5
    assert absolute((A(-2),A(1))) == 2
    a, b = SITES
    assert (12*(a*a-b*b)).contains(54)
    assert 6*(a*a+b*b) < A('27.2')
    assert 6*b == A('.75')
    print('Analytic tail primitive, signed coefficient bounds and indexed rectangle control passed')


def run(receipt):
    buffer = extract(receipt, 'mode buffer 10.5..13')
    final = extract(receipt, 'mode tail m ')
    determinant = extract(receipt, 'transverse t 13 ')[1]
    lead = A('19.94')
    source_lead = A('15.46')
    earliest_rate = 1 - MAX_RELATIVE_SPEED/(SPEED-1)
    assert A('1.905')/(SPEED-1) < A('2.5')
    peak = 2/(3*A(3).sqrt())
    projected_recent = MAX_SPEED*peak*(1/(SPEED-1)+1/(SPEED+1))/2
    prop = A('4.2')
    out = []
    bound = []
    for index, mode in enumerate(('even', 'odd')):
        tilt = A('.55') if index == 0 else A('.8')
        intercept = A(2) if index == 0 else A(9)
        assert absolute(buffer[index]) < tilt and absolute(buffer[index+2]) < intercept
        amplitude = 2 if index == 0 else A('.75')
        power = 3 if index == 0 else 4
        terms = ((54*intercept, 5, SITES[0]), (A('27.2')*tilt, 4, SITES[0]), (amplitude, power, SITES[1]))

        def cost(start, rate):
            return sum(coef*integral(k, start, a, rate) for coef, k, a in terms)

        dm = cost(lead, SPEED)/SPEED
        db = sum(coef*(integral(k-1,lead,a,SPEED)+a*integral(k,lead,a,SPEED)) for coef,k,a in terms)/SPEED
        assert absolute(final[index]) + dm < tilt
        assert absolute(final[index+2]) + db < intercept
        delayed = projected_recent*cost(source_lead, SPEED*earliest_rate)/SPEED
        drive_p = cost(lead-MAX_GAP, SPEED) + (MAX_SPEED+MAX_RELATIVE_SPEED)*dm + delayed
        drive = drive_p + MAX_GAP*dm
        radius = (absolute(final[index+4])**2 + absolute(final[index+6])**2).sqrt()
        state = prop*(radius + drive)
        bound.append((drive,state))
        out.append(dict(mode=mode,tilt_variation=upper(dm),intercept_variation=upper(db),
                        recent_drive=upper(delayed),velocity_drive=upper(drive_p),
                        combined_drive=upper(drive),state_norm=upper(state)))
    oscillation = bound[0][0]*bound[1][1] + bound[1][0]*bound[0][1]
    lo, hi = determinant[0]-oscillation, determinant[1]+oscillation
    assert lo > A('9.5') and hi < A('19')
    return dict(metric_propagator=4.2,modes=out,angular_drift=upper(oscillation),
                angular_limit_lower=math.nextafter(float(lo.lower()),-math.inf),angular_limit_upper=upper(hi))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--controls',action='store_true')
    group.add_argument('--receipt',type=Path)
    opts = parser.parse_args()
    if opts.controls:
        control()
    else:
        print(json.dumps(run(opts.receipt.read_text()),indent=2))
