"""Conditional sharp-root tail enclosure for the dyadic noncoplanar release.

The interval result applies to every exact prefix satisfying the stated history
inequalities and terminal boxes. Sampled prefix diagnostics are separate.
"""

import argparse
import csv
import json
import math
from pathlib import Path

from flint import arb
from flint import arb_series
from flint import ctx


ctx.prec = 128
A = arb
ZERO, ONE = A(0), A(1)
PEAK = 2 / (3 * A(3).sqrt())
SITES = [[A(0), A(0), A(0)], [A('5.3125'), A('.4375'), A(0)]]
DRIFTS = [[A('.98828125'), A(0), A(0)],
          [A('.98046875'), A('-.0546875'), A('-.046875')]]


def bounds(x):
    return [math.nextafter(float(x.lower()), -math.inf),
            math.nextafter(float(x.upper()), math.inf)]


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), ZERO)


def norm(a):
    return sum((x**2 for x in a), ZERO).nonnegative_part().sqrt()


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


def minus(a, b):
    return [x-y for x, y in zip(a, b)]


def kernel_primitive(d):
    return 1/(1+d*d).sqrt()


def potential(speed, gap, radius_squared):
    a = speed**2-1
    root = (gap**2-a*radius_squared).sqrt()
    if not (gap > 0 and root > 0):
        raise ValueError('State leaves the rear two-root cone')
    young = (speed*gap-root)/a
    old = (speed*gap+root)/a
    return kernel_primitive(old)-kernel_primitive(young), young, old


def state(x0, u, x1, v):
    q, p = minus(x1, x0), minus(v, u)
    speed = norm(u)
    axis = [z/speed for z in u]
    gap = -dot(q, axis)
    radius_squared = sum((z**2 for z in cross(q, axis)), ZERO)
    V, young, old = potential(speed, gap, radius_squared)
    energy = sum((z**2 for z in p), ZERO)/2+V
    angular = dot(cross(q, p), axis)
    return energy, angular, speed, young, old


def cubic_bezier_controls(start, start_derivative, end, end_derivative, duration):
    return [start,start+duration*start_derivative/3,end-duration*end_derivative/3,end]


def axial_crossings(speed,m):
    a,b=speed-1,speed+1
    ap,bp=a**(A(2)/3),b**(A(2)/3)
    lo=(ap*bp*(ap+bp)).sqrt().upper();hi=(speed+1)*(1/m**2-1).sqrt()
    def height(r):return a/(a*a+r*r).sqrt()-b/(b*b+r*r).sqrt()+m
    if not (height(lo)<0 and height(hi)>0):raise ValueError('Axial outer radius lacks a strict bracket')
    for _ in range(65):
        mid=(lo+hi)/2;f=height(mid)
        if f>0:hi=mid
        elif f<0:lo=mid
        else:break
    outer=hi.upper()
    lo=ZERO;hi=(ap*bp*(ap+bp)).sqrt().lower()
    if not (height(lo)>0 and height(hi)<0):raise ValueError('Axial inner radius lacks a strict bracket')
    for _ in range(65):
        mid=(lo+hi)/2;f=height(mid)
        if f>0:lo=mid
        elif f<0:hi=mid
        else:break
    return lo.lower(),outer


def scaled_ancient_pair(t,x,u,M,Iu,eps,sites=SITES,drifts=DRIFTS):
    # Set a=T/r. Normalized leader positions are a X(T)/T+(1-a) Uavg.
    # The exact future and buffer speed enclosures constrain Uavg separately.
    def row(z,w,invtime):
        ww=dot(z,w);one=1-dot(w,w);delta=(ww**2+one*dot(z,z)).sqrt()
        age=(delta+ww)/one;n=[w[i]+z[i]/age for i in range(3)]
        factor=age**2/(delta*(invtime**2+age**2)**A('1.5'))
        return [factor*v for v in n]
    cf=ZERO;cb=ZERO
    for start,stop,du,n in ((ZERO,ONE,Iu,96),(ONE,t/(t-M),eps,64)):
        ub=[v+(-du).union(du) for v in u]
        for i in range(n):
            a=(start+(stop-start)*i/n).union(start+(stop-start)*(i+1)/n);inv=a/t
            contributions=[]
            for pos,w in zip(sites,drifts):
                z=[ub[k]-w[k]+a*((x[k]-pos[k])/t-ub[k]) for k in range(3)]
                contributions.append(row(z,w,inv))
            size=norm(minus(*contributions)).upper()
            if start==0:cf=max(cf,size)
            cb=max(cb,size)
    return cf,cb


def known():
    axis = [A(2), ZERO, ZERO]
    origin = [ZERO, ZERO, ZERO]
    e, j, u, ds, dl = state(origin, axis, [A(-2), ZERO, ZERO], [A(2), ONE/4, ZERO])
    exact_e = 1/A(5).sqrt()-3/A(13).sqrt()+ONE/32
    assert e.overlaps(exact_e) and j.contains(0) and ds.contains(ONE*2/3) and dl.contains(2)
    e3, j3, _, ds3, dl3 = state(origin, axis, [A(-3), ONE, ZERO], [A(2), ZERO, ONE/2])
    assert j3.contains(ONE/2) and ds3.overlaps((6-A(6).sqrt())/3)
    assert dl3.overlaps((6+A(6).sqrt())/3)
    # Constant affine roots with g(d)=d^2-4d+3 have transmitter factors
    # equal to half the root separation divided by d in normalized units.
    assert ((dl3-ds3)*(u**2-1)/(2*dl3)).overlaps(A(6).sqrt()/dl3)
    q=[A(-3),ONE,ZERO]
    curved_chord=[q[0]+2*ds3,q[1],ONE/8]
    assert cross(q,curved_chord)[0].contains(ONE/8)
    assert cubic_bezier_controls(ZERO,ZERO,ONE,ZERO,A(1))==[ZERO,ZERO,ONE,ONE]
    reference=3/A(45).sqrt()-1/A(37).sqrt();_,upper=axial_crossings(A(2),reference)
    assert upper>=6 and upper<6+A('1e-15')
    inner_ref=3/A(10).sqrt()-1/A(2).sqrt();lower,_=axial_crossings(A(2),inner_ref)
    assert lower<=1 and lower>1-A('1e-15')
    # Coincident affine histories yield exactly equal geometrical rows. The
    # normalized pair bound tends to zero with a fixed direction/radius ratio.
    w=[[ZERO]*3]*2;p=[[ZERO]*3]*2
    cf,cb=scaled_ancient_pair(A(20),[A(40),ZERO,ZERO],[A(2),ZERO,ZERO],A(2),ZERO,ZERO,p,w)
    assert cf<A('.03') and cb<A('.03')
    p=[[ZERO]*3,[-ONE,ZERO,ZERO]]
    cf,cb=scaled_ancient_pair(A(20),[A(40),ZERO,ZERO],[A(2),ZERO,ZERO],A(2),ZERO,ZERO,p,w)
    ff=lambda d:d/(1+d*d)**A('1.5')
    assert cf<A('.03') and cb<A('.03')
    for r in (A(18),A(20),A(40),A(100)):
        assert r*r*abs(ff(2*r)-ff(2*r+1))<(cf if r>=20 else cb)
    # Curved emitter X_A(s)=.2s²+2.4s-4.6, receiver X_B(3)=0.
    # The actual roots at T=3 are 1 and 2. Differentiate the independent
    # quadratic root formulas to check the causal potential balance.
    t=arb_series([3,1],prec=2);delta=t-3;oldB=ONE/8
    al=-ff(A(2))/A('1.8');ash=ff(ONE)/A('4.2');v=A('.5')+(al+ash+oldB)*delta
    xb=A('.5')*delta;u=A('2.4')+A('.4')*t
    sl=(-A('1.4')+(A('1.96')+A('.8')*(A('4.6')+xb-t)).sqrt())/A('.4')
    ss=(-A('3.4')+(A('11.56')+A('.8')*(A('4.6')+xb+t)).sqrt())/A('.4')
    rate=((v-u)**2/2+kernel_primitive(t-sl)-kernel_primitive(t-ss))[1]
    direct=A('-3.1')*(oldB-A('.4'))+al*A('-.8')+ash*A('-.4')
    assert sl[0].contains(ONE) and ss[0].contains(2) and rate.overlaps(direct)
    # Prescribe a stationary old emitter and receiver x=2t. Its only
    # source is s=-t. Integration from T to infinity gives g(2T)/2.
    T=A(8);exact_old_impulse=kernel_primitive(2*T)/2
    assert ff(2*T)<1/T**2 and exact_old_impulse<1/T
    return {'control': 'passed', 'axial_energy': bounds(e), 'nonzero_angular': bounds(j3),
            'first_affine_ages': [bounds(ds), bounds(dl)], 'second_energy': bounds(e3),
            'curved_chord_angular_numerator':bounds(cross(q,curved_chord)[0]),'known_axial_outer_6':bounds(upper),
            'two_curved_ages_energy_rate':bounds(rate)}


def enclosing_ball(value, width):
    return A(value)+width.union(-width)


def read_terminal(rows, dr, dv):
    row = rows[-1]
    def vector(prefix, i, width):
        return [enclosing_ball(row[f'{prefix}{coord}{i}'], width) for coord in 'xyz']
    return A(row['t']), vector('', 0, dr), vector('v', 0, dv), vector('', 1, dr), vector('v', 1, dv)


def prepared(args):
    # Exact decimal positions and velocities, independent of numerical
    # formation. The bound is also tested on their full permitted boxes.
    positions=[['136.037','13.105','-6.3535'],['127.311','11.31865','-4.46529']]
    velocities=[['2.10440','.21417','-.10482'],['2.20446','.23687','-.07894']]
    row={'t':'64'}
    for i in range(2):
        for c,x,u in zip('xyz',positions[i],velocities[i]):
            row[f'{c}{i}']=x;row[f'v{c}{i}']=u
    result=tail([row],args,check_samples=False)
    if not (args.early_end==16 and args.position_radius=='0.01' and args.velocity_radius=='0.0005'):
        raise ValueError('The prepared example specifies its own join and terminal boxes')
    early=A(16);late=A(64)
    u=[[enclosing_ball(z,A(args.velocity_radius)) for z in vv] for vv in velocities]
    x=[[enclosing_ball(z,A(args.position_radius)) for z in xx] for xx in positions]
    xearly=[[z-(late-early)*v for z,v in zip(xx,vv)] for xx,vv in zip(x,u)]
    fronts=[cubic_bezier_controls(SITES[i][0],DRIFTS[i][0]-1,xearly[i][0]-early,u[i][0]-1,early)
            for i in range(2)]
    highfront=max(z.upper() for c in fronts for z in c)
    minimum_gap=min((xearly[0][0]-xearly[1][0]).lower(),(x[0][0]-x[1][0]).lower())
    if not (highfront<A(result['assumptions']['early_front_upper_required']) and minimum_gap>0
            and all(v[0]>1 for v in u) and u[0][0]>A(args.minimum_leader_vx)
            and norm(u[0])<A(args.maximum_leader_speed)):
        raise ValueError('The prepared cubic or affine prefix fails its exact bounds')
    result['grade']='derived all-time free evolution for the entire stated terminal box with prescribed remote-to-coast history through 64'
    result['exact_preparation']={'terminal_positions':positions,'terminal_velocities':velocities,
        'early_cubic_front_upper':bounds(highfront)[1],'minimum_affine_coast_gap':bounds(minimum_gap)[0],
        'old_to_cubic_time':0,'cubic_to_affine_time':16,'free_release_time':64,
        'buffer_leader_curvature':0}
    return result


def sampled_prefix(rows, T, M, early_end):
    early = [row for row in rows if float(row['t']) <= early_end]
    forward = [row for row in rows if float(row['t']) >= early_end]
    buffer = [row for row in rows if float(row['t']) >= T-M]
    early_max = max(5.3125, max(float(row[f'x{i}'])-float(row['t']) for row in early for i in range(2)))
    return {'max_early_front_samples': early_max,
            'minimum_both_velocity_x_samples_after_early_end':
                min(float(row[f'vx{i}']) for row in forward for i in range(2)),
            'minimum_forward_gap_samples_after_early_end':
                min(float(row['x0'])-float(row['x1']) for row in forward),
            'minimum_buffer_leader_vx_samples': min(float(row['vx0']) for row in buffer),
            'maximum_buffer_leader_speed_samples':
                max(math.sqrt(sum(float(row[f'v{coord}0'])**2 for coord in 'xyz')) for row in buffer)}


def remote(args):
    # The nominal all-time interval bounds every future state at T, although
    # its exact coordinates then need never be integrated.
    nominal=json.loads(args.prefix.read_text())
    if 'computer-assisted all-time consequence' not in nominal['grade']:
        raise ValueError('A verified complete nominal launch is required')
    def box(name):
        lo,hi=nominal[name];return A(lo).union(A(hi))
    T=A(10)**7;H=A(10)**10;nu=A('.995');m=A('.14');umin=A('2.08');umax=A('2.15')
    if not (H*(1-nu)>100000+3*T and nominal['terminal_time'][1]<24):
        raise ValueError('Old emissions would not be excluded throughout the matching interval')
    E0=box('terminal_energy')+(-box('integrated_energy_error')).union(box('integrated_energy_error'))
    J0=box('terminal_angular')+(-box('integrated_angular_error')).union(box('integrated_angular_error'))
    inner,Q=axial_crossings(umin,m);M=Q/(umin-1)
    a,b=(umin-1)**(A(2)/3),(umin+1)**(A(2)/3);dstar=(a*b*(a+b)).sqrt()
    minimum=potential(umin,dstar,ZERO)[0];P=(2*(-m-minimum)).sqrt()
    C=2/(1-nu);Iu=C/T;Ib=C/(T-M);Io=2*C/T;L=C/(T-M)**2
    j0=(umin**2-1)*(1-(-m/PEAK).exp())/2;j=j0*A('.875');eps=M*L
    if not (umin-P>1 and j0-eps*(1+umax*(1+umax/j)/2)>j
            and umin**2-1-(Q+umax*M)*L>0):
        raise ValueError('Remote continuation loses a recent root or projection')
    IE=2*L/j+P*Io+2*PEAK*Ib/j
    IJ=Q*(PEAK*Ib/j+Io+P*Iu/umin)
    E=E0+(-IE).union(IE);J=J0+(-IJ).union(IJ)
    inlet=nominal['assumptions']
    if not (E.upper() < -m and J.upper()<0 and A(inlet['buffer_leader_vx_min_required'])-Iu>umin
            and A(inlet['buffer_leader_speed_max_required'])+Iu<umax):
        raise ValueError('Remote tail margins do not close')
    uu=umin.union(umax);D=A(3);rho=A('.375')
    # The apparent speed interval across both ages is safe for this single trial.
    trial=potential(uu,D,rho**2)[0]+J**2/(2*rho**2)
    margin=E.lower()-trial.upper()
    if not margin>0:raise ValueError('Could not exclude a constant-radius limiting orbit')
    return {'grade':'computer-assisted bounds for arbitrary smooth uniformly subwake replacement of both sufficiently remote histories',
            'nominal_input':str(args.prefix),'matching_old_time':-10**10,'common_future_time':10**7,
            'maximum_remote_speed_exact':'.995','limiting_energy':bounds(E),'limiting_angular':bounds(J),
            'q_min':bounds(inner),'q_max':bounds(Q),'energy_change_after_T':bounds(IE),
            'angular_change_after_T':bounds(IJ),'constant_radius_exclusion_margin':bounds(margin)}


def tail(rows, args, check_samples=True, terminal=None):
    dr, dv = A(args.position_radius), A(args.velocity_radius)
    t, x0, u, x1, v = read_terminal(rows, dr, dv) if terminal is None else terminal[:5]
    e, j, speed, ds, dl = state(x0, u, x1, v)
    if terminal is not None and terminal[5] is not None:
        e=e.intersection(terminal[5]);j=j.intersection(terminal[6])
    m = A(args.energy_barrier)
    umax, umin = A(args.maximum_leader_speed), A(args.minimum_leader_vx)
    if not (0 < m < 1 and umin > 1 and umax > umin):
        raise ValueError('Invalid bootstrap thresholds')

    # For frozen affine states V<=-m, d_short<=sqrt(m^-2-1).
    Q = (umax+1)*(1/m**2-1).sqrt()
    inner=ZERO
    if args.sharp_geometry:inner,Q=axial_crossings(umin,m)
    M = Q/(umin-1)
    jac0 = (umin**2-1)*(1-(-m/PEAK).exp())/2
    jac = jac0*A('.875')
    nfactor = 1+umax/jac
    a, b = (umin-1)**(A(2)/3), (umin+1)**(A(2)/3)
    dstar = (a*b*(a+b)).sqrt()
    minimum, _, _ = potential(umin, dstar, ZERO)
    relspeed = (2*(-m-minimum)).sqrt()
    if not umin-relspeed > 1:
        raise ValueError('Energy sublevel does not enforce forward trailer speed')

    old_sum = sum(((1-w[0])**2/(1-norm(w)) for w in DRIFTS), ZERO)
    wx_min = min(w[0] for w in DRIFTS)
    wx_max = max(w[0] for w in DRIFTS)
    Z = min((x0[0]-p[0]-w[0]*t).lower() for p,w in zip(SITES,DRIFTS))
    growth = umin-wx_max
    Zbuffer = Z-(umax-wx_min)*M
    if not (Zbuffer > 0 and Z > Q):
        raise ValueError('Insufficient forward offset from ancient emitters')
    Lmax = old_sum/Zbuffer**2
    # Bounds on integrals from T to infinity including the recent buffer.
    Ibuffer_individual = old_sum/(growth*Zbuffer)
    Iu_individual = old_sum/(growth*Z)
    Ibuffer,Iu=Ibuffer_individual,Iu_individual
    eps = Lmax*M
    scaled_pair=None
    if args.sharp_geometry:
        cf,cb=scaled_ancient_pair(t,x0,u,M,Iu,eps)
        Iu=min(Iu,cf/t);Ibuffer=min(Ibuffer,cb/(t-M));Lmax=min(Lmax,cb/(t-M)**2);eps=Lmax*M
        scaled_pair=[bounds(cf),bounds(cb)]
    Iold = Iu+old_sum/(growth*(Z-Q))
    # Homotope the recent leader curve to its instantaneous tangent line.
    # The simple root, derivative and convexity margins stay strict.
    delta_jac = eps*(1+umax*nfactor/2)
    convexity = umin**2-1-(Q+umax*M)*Lmax
    if not (jac0-delta_jac > jac and convexity > 0):
        raise ValueError('Insufficient recent-root separation or curvature')
    # One row. Use d|f'|<=2f and d f<=PEAK before bounding d, avoiding
    # a spurious large multiple of M in the integrated acceleration error.
    row_factor = PEAK*(ONE/jac**2+nfactor/(2*jac)
                       +(1+umax*nfactor/2+eps/(2*jac))/jac**2)
    Iacc = 2*row_factor*Ibuffer+Iold
    IE = relspeed*Iacc+2*PEAK*Iu/jac0
    if args.sharp_geometry:
        IE=2*Lmax/jac+relspeed*Iold+2*PEAK*Ibuffer/jac
    # q cross (q+U*d) has zero projection on U exactly. Only the curved
    # leader displacement remainder, at most L*d^2/2, gives recent torque.
    IJ = Q*(PEAK*Ibuffer/jac+Iold+relspeed*Iu/umin)
    tilt=ONE
    if args.sharp_geometry:
        # Every buffer acceleration is either zero or a sum of the two
        # real ancient rows. Their normals have n_x >= w_x since Z_b>0.
        tilt=min(ONE,max((1-w[0]**2).sqrt().upper() for w in DRIFTS)+(1-(umin/umax)**2).sqrt())
        Ibuffer_perp=min(Ibuffer,tilt*Ibuffer_individual);Iu_perp=min(Iu,tilt*Iu_individual)
        Iold_perp=Iu_perp+tilt*old_sum/(growth*(Z-Q))
        # The open rear cone implies rho=|q cross Uhat|<|q|/|U|.
        # Only the torque projections carry rho. Axis rotation still carries Q.
        IJ=(Q/umin)*(PEAK*Ibuffer_perp/jac+Iold_perp)+Q*relspeed*Iu_perp/umin
    speed_gap = min((u[0]-umin).lower(), (umax-speed).lower())-Iu
    Efinal=e+IE.union(-IE)
    energy_margin = -m-Efinal.upper()
    if terminal is not None and args.sharp_geometry:
        ec=terminal[7];drift=relspeed*Iold+2*PEAK*Ibuffer/jac
        Efinal=Efinal.intersection(ec+(-drift).union(drift))
        energy_margin=max(energy_margin,min(-m-e.upper(),-m-ec.upper()-drift-Lmax/jac))
    if not (speed_gap > 0 and energy_margin > 0):
        raise ValueError(f'Open tail bootstrap did not close: energy margin {bounds(energy_margin)}')
    Jfinal = j+IJ.union(-IJ)
    Ufinal = speed+Iu.union(-Iu)
    # Length of the axis path bounds the chord to its fixed limiting axis.
    fixed_margin=max(ZERO,max(Jfinal.lower(),(-Jfinal).lower())-Q*relspeed*Iu/umin)
    max_radius=min(Q,Q*(1+Iu)/umin)
    angular_speed_min=fixed_margin/max_radius**2

    # An upper bound to the circular minimum at the limiting speed and J.
    # Any interior trial point bounds the minimum from above.
    best = None
    for D in (2, 2.5, 3, 3.5, 4, 4.5, 5):
        for radius in (.125, .25, .375, .5, .625, .75, 1, 1.25, 1.5):
            if not A(D)**2-(Ufinal**2-1)*A(radius)**2 > 0:
                continue
            vv, _, _ = potential(Ufinal, A(D), A(radius)**2)
            trial = (vv+Jfinal**2/(2*A(radius)**2)).upper()
            if best is None or trial < best[0]:
                best = (trial, D, radius)
    if best is None:
        raise ValueError('No trial point inside complete speed cone')
    radial_margin = Efinal.lower()-best[0]
    early_front = min((x0[0]-t-(umax-1)*M).lower(), (x1[0]-t).lower())
    samples = sampled_prefix(rows,float(t),float(M),args.early_end) if check_samples else None
    static_margin = dict(early_front_upper_required=bounds(early_front)[0],
                         minimum_projected_speed_required=1,
                         positive_projected_gap_required=True,
                         buffer_leader_vx_min_required=float(umin),
                         buffer_leader_speed_max_required=float(umax),
                         early_end=args.early_end, buffer_start=bounds(t-M))
    if not (args.early_end < (t-M).lower() and early_front > max(p[0] for p in SITES)):
        raise ValueError('History exclusion does not cover the recent buffer')
    return {'grade': 'conditional outward-rounded future from the stated terminal and finite-prefix assumptions',
            'terminal_time': bounds(t),'position_coordinate_radius_exact': args.position_radius,
            'velocity_coordinate_radius_exact': args.velocity_radius,'energy_barrier_exact': args.energy_barrier,
            'assumptions': static_margin, 'sampled_prefix_only': samples,
            'terminal_energy': bounds(e),'terminal_angular': bounds(j),'terminal_leader_speed': bounds(speed),
            'terminal_affine_ages': [bounds(ds),bounds(dl)],'q_min':bounds(inner),'q_max': bounds(Q),'age_max': bounds(M),
            'fixed_axis_angular_magnitude_min':bounds(fixed_margin),'fixed_axis_azimuthal_speed_min':bounds(angular_speed_min),
            'relative_speed_max': bounds(relspeed),'ancient_coefficient': bounds(old_sum),
            'frozen_minimum_jacobian': bounds(jac0),'continued_minimum_jacobian': bounds(jac),
            'leader_acceleration_max': bounds(Lmax),'integrated_leader_speed_error': bounds(Iu),
            'integrated_recent_and_old_acceleration_error': bounds(Iacc),
            'integrated_energy_error': bounds(IE),'integrated_angular_error': bounds(IJ),
            'buffer_ancient_direction_required':args.sharp_geometry,'angular_projection_factor':bounds(tilt),
            'rescaled_ancient_pair_coefficients':scaled_pair,
            'limiting_energy': bounds(Efinal),'limiting_angular': bounds(Jfinal),
            'limiting_speed': bounds(Ufinal),'constant_radius_exclusion_margin': bounds(radial_margin),
            'circular_trial': {'D': best[1], 'rho': best[2], 'energy_upper': bounds(best[0])[1]},
            'circulation_certified_conditionally': bool(Jfinal < 0 or Jfinal > 0),
            'nonconstant_gap_certified_conditionally': bool(radial_margin > 0)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('known','trace','prepared','prefix','remote'))
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--control',type=Path)
    p.add_argument('--trace',type=Path)
    p.add_argument('--position-radius',default='0.01')
    p.add_argument('--velocity-radius',default='0.0005')
    p.add_argument('--energy-barrier',default='0.15')
    p.add_argument('--maximum-leader-speed',default='2.25')
    p.add_argument('--minimum-leader-vx',default='2')
    p.add_argument('--early-end',type=float,default=16.)
    p.add_argument('--sharp-geometry',action='store_true');p.add_argument('--through',type=float,default=math.inf)
    p.add_argument('--prefix',type=Path)
    args=p.parse_args()
    if args.mode=='known':
        result=known()
    else:
        if not args.control or json.loads(args.control.read_text()).get('control')!='passed':
            raise SystemExit('Run known control before reading a target trace')
        if args.mode=='remote':
            result=remote(args)
        elif args.mode=='prepared':
            result=prepared(args)
        elif args.mode=='prefix':
            def box(z):return A(z[0]).union(A(z[1]))
            def vector(z):return [box(a) for a in z]
            data=json.loads(args.prefix.read_text());row=next(r for r in data['targets'] if box(r['time']).contains(A(args.through)))
            t=A(args.through);x0=vector(row['leader_position']);u=vector(row['leader_velocity']);x1=vector(row['position']);v=vector(row['velocity'])
            if 'causal_energy' in row:ef,j,ec=[box(row[k]) for k in ('frozen_energy','angular','causal_energy')]
            else:
                ef=j=None;l,s=vector(row['source_times']);p_rel=minus(v,u)
                ec=dot(p_rel,p_rel)/2+kernel_primitive(t-l)-kernel_primitive(t-s)
            separate='leader_early_end' in row
            args.early_end=row['leader_early_end'] if separate else row['early_end']
            result=tail([],args,False,(t,x0,u,x1,v,ef,j,ec))
            a=result['assumptions']
            front=row['leader_early_front_upper'] if separate else row['early_front_upper']
            vx=row['leader_vx_lower_after_5'] if separate else row['leader_vx_lower_after_early_end']
            upper=row['leader_speed_upper_after_5'] if separate else row['leader_speed_upper_after_early_end']
            if not (A(front)<A(a['early_front_upper_required']) and A(vx)>A(args.minimum_leader_vx) and A(upper)<A(args.maximum_leader_speed)):
                raise ValueError('Entire verified prefix does not meet the geometric tail inputs')
            if separate:
                if not (A(row['early_end'])<=t and A(row['early_front_upper'])<x1[0]-t):
                    raise ValueError('Historic trailer emissions reach the terminal front')
                a['trailer_early_end']=row['early_end'];a['trailer_early_front_upper']=row['early_front_upper']
                a['trailer_terminal_front_lower']=bounds(x1[0]-t)[0]
            result['grade']='computer-assisted all-time consequence for free evolution from the two dyadic subwake skew lines';result['prefix']=str(args.prefix)
            result['terminal_causal_energy']=bounds(ec);result['position_coordinate_radius_exact']=None;result['velocity_coordinate_radius_exact']=None
        else:
            with args.trace.open() as f:
                result=tail([r for r in csv.DictReader(f) if float(r['t'])<=args.through],args)
            result['trace']=str(args.trace)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
