"""Two-member smooth-reception launch, stopped at its first decelerating wake event."""
import argparse
import json
from math import sqrt
from pathlib import Path

from scipy.integrate import quad, solve_ivp


THRESHOLD_DENOM = 1/(4*sqrt(2))
THRESHOLD_SPEED_EXCESS = .001
THRESHOLD_G0 = 1/sqrt(2) + ((THRESHOLD_DENOM + THRESHOLD_SPEED_EXCESS)**2-THRESHOLD_DENOM**2)/2
THRESHOLD_GAP = THRESHOLD_DENOM*sqrt(1/THRESHOLD_G0**2-1)
PREPARATIONS = {'weak': (0.,1.01,-1.,0.), 'strong': (0.,1.01,-.07,.9),
                'threshold': (0.,1+THRESHOLD_SPEED_EXCESS,-THRESHOLD_GAP,1-THRESHOLD_DENOM)}


def radial(d):
    return d / (1+d*d)**1.5


def roots_into(t, x, x0, speed):
    result = []
    for normal in (-1,1):
        if normal == speed:
            raise ValueError('A characteristic affine source requires separate treatment')
        source = (normal*t-x+x0)/(normal-speed)
        if source <= 0 and source < t:
            distance = t-source
            result.append((source, distance, normal, normal*radial(distance)/abs(1-normal*speed)))
    return result


def staged_rhs(t, state, initial):
    # The accompanying proof shows no evolved emission can arrive on this
    # short interval before the first wake event. Each affine past is entire.
    rhs = []
    for i in (0,1):
        value = 0.
        for j,(x0, speed) in enumerate((initial[:2],initial[2:])):
            sign = 1 if i == j else -1
            value += sign*sum(r[3] for r in roots_into(t,state[2*i],x0,speed))
        rhs.extend((state[2*i+1],value))
    return rhs


def stationary_event(t, state):
    return state[1]-1


stationary_event.terminal = True
stationary_event.direction = -1


def analytic(initial, exact_threshold=False):
    g = lambda distance: 1/sqrt(1+distance**2)
    _, initial_speed, source_x, source_speed = initial
    denom = 1-source_speed
    initial_radius = -source_x/denom
    relative_speed = initial_speed-source_speed
    g_end = g(initial_radius) - (relative_speed**2-denom**2)/2
    radius = sqrt(1/g_end**2-1)
    time = quad(lambda r: denom/sqrt(relative_speed**2+2*(g(r)-g(initial_radius))),
                initial_radius,radius,epsabs=1e-14)[0]
    acceleration = radial(radius)/denom
    traces = []
    if exact_threshold:
        traces = [.5]
    elif acceleration>2:
        for branch in (-1,1):
            ratio = (1+branch*sqrt(1-4/acceleration**2))/2
            traces.append(acceleration*ratio**2)
    return {'radius':radius, 'leader_displacement':denom*radius+source_x+source_speed*time,
            'time':time, 'a':acceleration, 'outgoing_negative_acceleration_magnitudes':traces, 'threshold_fixed_algebraically':exact_threshold}


def calculate(initial,tol,step):
    result = solve_ivp(lambda t,y: staged_rhs(t,y,initial),(0,.04),initial,
                       events=stationary_event,method='DOP853',
                       rtol=tol, atol=tol*1e-2, max_step=step)
    if len(result.t_events[0]) != 1:
        raise ValueError('Missing terminal downward wake event')
    end = float(result.t_events[0][0]); state = result.y_events[0][0]
    ledger = [[roots_into(end,float(state[2*i]),*p) for p in (initial[:2],initial[2:])] for i in (0,1)]
    return {'time':end,'leader_displacement':float(state[0]),'trailer_x':float(state[2]),
            'trailer_v':float(state[3]),'a':float(-staged_rhs(end,state,initial)[1]),'ledger':ledger,
            'steps': len(result.t)-1,'tolerance':tol,'max_step':step}


def known():
    # Into a receiver at the origin from a stationary source at -1, the
    # positive ray is unique and its emission time is t-1.
    rows = roots_into(.125,0,-1,0)
    assert len(rows)==1 and rows[0][:3]==(-.875,1.,1)
    assert abs(rows[0][3]-1/(2*sqrt(2)))<1e-14
    # An affine source at 2s was left and right of a fixed trailer at -1
    # at its two causal emissions: s=-1 and -1/3 at reception t=0.
    rays = sorted(roots_into(0.,-1.,0.,2.))
    assert [r[0] for r in rays] == [-1.,-1/3]
    assert [r[2] for r in rays] == [1,-1]
    assert roots_into(0.,1.,0.,2.) == []
    # An independent known ODE event checks the event sign, state ordering
    # and the numerical event localizer. It has no input from the target.
    constant = solve_ivp(lambda t,y:[y[1],-.25], (0,.1),[0,1.01],events=stationary_event,
                         rtol=1e-12,atol=1e-14)
    assert abs(constant.t_events[0][0]-.04)<2e-14
    return {'control':'passed','stationary_row':rows[0], 'affine_rays':rays,
            'constant_deceleration_event':float(constant.t_events[0][0])}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('known','event'))
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--control',type=Path)
    parser.add_argument('--preset',choices=PREPARATIONS,default='weak')
    args=parser.parse_args()
    if args.action=='known':
        data=known()
    else:
        if not args.control or json.loads(args.control.read_text()).get('control')!='passed':
            raise SystemExit('First run known and supply its passing receipt')
        initial=PREPARATIONS[args.preset]
        exact=analytic(initial, args.preset=='threshold')
        results=[calculate(initial,1e-9,min(.005,exact['time']/4)),
                 calculate(initial,1e-12,min(.0005,exact['time']/40))]
        for row in results:
            for field in ('time','leader_displacement','a'):
                assert abs(row[field]-exact[field])<1e-10
        data={'initial':initial,'analytic':exact,'integrations':results}
    args.output.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    print(data)


if __name__=='__main__':
    main()
