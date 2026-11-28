"""Manual regression for ordinary EOM surface stepping. Supply a freshly built EOM CLI."""
import argparse
import json
import math
from pathlib import Path
import subprocess

import numpy as np
from scipy.integrate import solve_ivp


def token(value):
    return str(float(value))


def circle_history(position, velocity, center, radius):
    """Represent an independently prescribed great-circle preparation with cubic Hermite segments."""
    speed = np.linalg.norm(velocity)
    radial = (position - center) / radius
    tangent = velocity / speed if speed else np.zeros(3)
    times = np.linspace(-4, 0, 65)
    phase = times[:, None] * speed / radius
    positions = center + radius * (np.cos(phase) * radial + np.sin(phase) * tangent)
    velocities = speed * (-np.sin(phase) * radial + np.cos(phase) * tangent)
    return cubic_history(times, positions, velocities)


def cubic_history(times, positions, velocities):
    rows = []
    for index, length in enumerate(np.diff(times)):
        displacement = positions[index + 1] - positions[index]
        start_velocity, end_velocity = velocities[index:index + 2]
        coefficients = np.column_stack((
            positions[index], start_velocity,
            3 * displacement / length**2 - (2 * start_velocity + end_velocity) / length,
            -2 * displacement / length**3 + (start_velocity + end_velocity) / length**2,
        ))
        rows.append({
            'start': token(times[index]), 'end': token(times[index + 1]),
            'coefficients': coefficients.astype(str).tolist(),
            'positionErrors': ['1e-10'] * 3, 'velocityErrors': ['1e-9'] * 3,
        })
    return {'kind': 'cubic', 'segments': rows}


def evolve(binary, states, step, end, center, radius, *, geometry=None,
           composition='smooth-short-range-surface/v1', speed_domain='unrestricted', histories=None):
    paths = [
        {'pathId': f'p{index}', 'charge': str(sign), 'history': histories[index] if histories else circle_history(x, v, center, radius)}
        for index, (x, v, sign) in enumerate(states)
    ]
    request = {
        'schema': 'eom_evolution_request/v2', 'runId': 'surface-step-manual',
        'model': {
            'compositionId': composition, 'constraint': 'surface', 'speedDomain': speed_domain,
            'boundaryPolicy': 'none' if speed_domain == 'unrestricted' else 'halt',
            'fieldSpeed': '1', 'coupling': '1',
            'geometry': geometry or {'kind': 'sphere', 'radius': token(radius), 'center': list(map(token, center))},
        },
        'interval': {'start': '0', 'end': token(end)},
        'numerics': {
            'errorBoundChecking': 'none', 'initialStep': token(step), 'maximumStep': token(step),
            'rootTolerance': '1e-11', 'maxStepAttempts': 10000,
        },
        'paths': paths,
    }
    child = subprocess.run(
        [str(binary), 'eom-v2'], input=json.dumps({'operation': 'evolve', 'request': request}),
        text=True, capture_output=True, check=True,
    )
    result = json.loads(child.stdout)
    if 'publishedExtensions' not in result:
        raise RuntimeError(result)
    trajectories = []
    for path in result['publishedExtensions']:
        samples = []
        for segment in path['segments']:
            dt = float(segment['end']) - float(segment['start'])
            c = np.array(segment['coefficients'], float)
            x = c[:, 0] + dt * (c[:, 1] + dt * (c[:, 2] + dt * c[:, 3]))
            v = c[:, 1] + dt * (2 * c[:, 2] + 3 * dt * c[:, 3])
            samples.append([float(segment['end']), *x, *v])
        trajectories.append(samples)
    return result, np.array(trajectories)


def reference_field(state, source):
    position, velocity = state[:3], state[3:]
    chord = position - source
    interaction = chord / (1 + chord @ chord)**1.5
    return np.r_[velocity, interaction - (interaction @ position + velocity @ velocity) * position]


def stationary_source_reference(source, position, velocity, end):
    # Every arrival at this receiver before t=0.4 has emission time below zero.
    state = np.r_[position, velocity]
    dt = end / 2048
    for _ in range(2048):
        a = reference_field(state, source)
        b = reference_field(state + 0.5 * dt * a, source)
        c = reference_field(state + 0.5 * dt * b, source)
        d = reference_field(state + dt * c, source)
        state += dt * (a + 2 * b + 2 * c + d) / 6
    return state


def lone_geodesic(binary, composition, characterize):
    center = np.array([1., -2., 0.5])
    radius = 0.125
    position = center + [radius, 0, 0]
    velocity = np.array([0., 0.45, 0.60])
    result, paths = evolve(binary, [(position, velocity, 1)], 0.025, 2., center, radius,
                           composition=composition, speed_domain='strict')
    samples = paths[0]
    speed = np.linalg.norm(velocity)
    angle = speed * samples[:, :1] / radius
    expected_x = center + np.cos(angle) * (position - center) + radius * np.sin(angle) * velocity / speed
    expected_v = -np.sin(angle) * (position - center) * speed / radius + np.cos(angle) * velocity
    position_error = np.max(np.linalg.norm(expected_x - samples[:, 1:4], axis=1))
    velocity_error = np.max(np.linalg.norm(expected_v - samples[:, 4:7], axis=1))
    print(composition, 'tilted geodesic', result['status'], result['halt']['code'],
          'coverage', samples[-1, 0], 'maximum position/velocity error', position_error, velocity_error)
    if not characterize:
        assert result['status'] == 'completed' and result['evidence']['numericalAcceptance'] == 'display-only'
        assert samples[-1, 0] == 2.0 and position_error < 3e-11 and velocity_error < 2e-10


def tangential_acceleration(binary, characterize):
    center = np.zeros(3)
    position = np.array([1., 0, 0])
    velocity = np.array([0., -0.12, 0.16])
    source = np.array([0., 1., 0])
    reference = stationary_source_reference(source, position, velocity, 0.4)
    assert abs(np.linalg.norm(reference[:3]) - 1) < 5e-13 and abs(reference[:3] @ reference[3:]) < 5e-13
    assert np.linalg.norm(reference[3:]) > np.linalg.norm(velocity) + 0.04
    errors = []
    for h in [0.05, 0.025, 0.0125, 0.00625]:
        result, paths = evolve(binary, [(position, velocity, 1), (source, np.zeros(3), 1)], h, 0.4, center, 1.)
        assert result['status'] == 'completed'
        tangent = np.array(result['surfaceDiagnostics'][0]['tangentInteraction'], float).mean(axis=1)
        assert np.linalg.norm(tangent - [0, -1 / (3 * math.sqrt(3)), 0]) < 2e-10
        final = paths[0, -1, 1:]
        errors.append(float(np.linalg.norm(final - reference)))
        assert abs(np.linalg.norm(final[:3]) - 1) < 2e-12 and abs(final[:3] @ final[3:]) < 2e-12
    print('Tangent-acceleration errors under successive halving', errors)
    if not characterize:
        assert all(b < 0.60 * a for a, b in zip(errors, errors[1:])) and errors[-1] < 0.0002
    result, stationary = evolve(binary, [(position, np.zeros(3), 1)], 0.05, 0.2, center, 1.)
    assert result['status'] == 'completed' and np.max(abs(stationary[0, :, 1:] - np.r_[position, [0, 0, 0]])) < 1e-14


def circular_controls(binary, characterize):
    # Equators of both surfaces and each member of the two-ring geometry are closed geodesics.
    radius = 0.125
    cases = [
        ({'kind': 'oblate', 'radius': '.125', 'flattening': '.6'}, [0., 0., 0.], [1., 0., 0.], [0., 1., 0.]),
        ({'kind': 'ring-torus', 'radius': '.025', 'majorRadius': '.1'}, [0., 0., 0.], [1., 0., 0.], [0., 1., 0.]),
        ({'kind': 'parallel-rings', 'radius': '.125', 'separation': '1'}, [-.5, 0., 0.], [0., 1., 0.], [0., 0., 1.]),
    ]
    for geometry, origin, radial, direction in cases:
        center, e, h = map(np.asarray, [origin, radial, direction])
        speed = 0.75
        states = [(center + radius * e, speed * h, 1)]
        for step in [0.025, 0.5]:
            result, paths = evolve(binary, states, step, 0.5, center, radius, geometry=geometry)
            assert result['status'] == 'completed'
            samples = paths[0]
            angle = speed * samples[:, :1] / radius
            x = center + radius * (np.cos(angle) * e + np.sin(angle) * h)
            v = speed * (-np.sin(angle) * e + np.cos(angle) * h)
            error = np.max(np.abs(samples[:, 1:] - np.column_stack((x, v))))
            print(geometry['kind'], 'circle step', step, 'max state error', error,
                  'final speed', np.linalg.norm(samples[-1, 4:]))
            if not characterize:
                assert error < 2e-11


def chart(kind, u, b):
    """Surface of revolution and its coordinate metric. Works on scalar or array angles."""
    cu, su, cb, sb = np.cos(u), np.sin(u), np.cos(b), np.sin(b)
    if kind == 'oblate':
        rho, drho, z, dz = cb, -sb, 0.65 * sb, 0.65 * cb
        metric_b = sb**2 + (0.65 * cb)**2
        derivative_b = 2 * (1 - 0.65**2) * sb * cb
    else:
        rho, drho, z, dz = 2 + 0.65 * cb, -0.65 * sb, 0.65 * sb, 0.65 * cb
        metric_b, derivative_b = 0.65**2, 0.
    x = np.stack((rho * cu, rho * su, z), axis=-1)
    xu = np.stack((-rho * su, rho * cu, 0 * su), axis=-1)
    xb = np.stack((drho * cu, drho * su, dz + 0 * u), axis=-1)
    return x, xu, xb, rho**2, 2 * rho * drho, metric_b, derivative_b


def skew_launch(kind, state):
    times = np.linspace(-8., 0., 257)
    u, b, ru, rb = state
    x, xu, xb, *_ = chart(kind, u + times * ru, b + times * rb)
    v = ru * xu + rb * xb
    return (x[-1], v[-1], 1), cubic_history(times, x, v)


def skew_reference(kind, state, end, source):
    # The intrinsic equations follow from ds^2 = F(b) du^2 + E(b) db^2.
    def rhs(_, coordinates):
        u, b, ru, rb = coordinates
        x, xu, xb, F, dF, E, dE = chart(kind, u, b)
        au = -dF * ru * rb / F
        ab = (dF * ru**2 - dE * rb**2) / (2 * E)
        if source is not None:
            chord = x - source
            acceleration = chord / (1 + chord @ chord)**1.5
            au += acceleration @ xu / F
            ab += acceleration @ xb / E
        return [ru, rb, au, ab]

    result = solve_ivp(rhs, (0., end), state, method='DOP853', atol=3e-15, rtol=3e-13)
    assert result.success
    u, b, ru, rb = result.y[:, -1]
    x, xu, xb, *_ = chart(kind, u, b)
    return np.r_[x, ru * xu + rb * xb]


def skew_controls(binary, characterize):
    # Test non-equatorial geodesics and nonparallel tangential attraction/repulsion in 3D.
    for kind in ['oblate', 'ring-torus']:
        geometry = {'kind': kind, 'radius': '1', 'flattening': '.65'} if kind == 'oblate' else {
            'kind': kind, 'majorRadius': '2', 'radius': '.65'}
        initial = [0.2, 0.4, 0.38, 0.31] if kind == 'oblate' else [0.2, 0.4, 0.17, 0.43]
        check = skew_reference(kind, [0., 0., 0.25, 0.], 1.6, None)
        expected_x, expected_u, *_ = chart(kind, 0.4, 0.)
        assert np.max(abs(check - np.r_[expected_x, 0.25 * expected_u])) < 2e-13
        launch, history = skew_launch(kind, initial)
        # A source across the body has no post-release emission reaching this receiver by t=0.4.
        stationary, old = skew_launch(kind, [2.7, -0.2, 0., 0.])
        for with_source in [False, True]:
            states = [launch, stationary] if with_source else [launch]
            histories = [history, old] if with_source else [history]
            end = 0.4 if with_source else 1.6
            ref = skew_reference(kind, initial, end, stationary[0] if with_source else None)
            errors = []
            for step in [0.1, 0.05, 0.025, 0.0125]:
                result, paths = evolve(binary, states, step, end, np.zeros(3), 1.,
                                       histories=histories, geometry=geometry)
                assert result['status'] == 'completed'
                x, v = paths[0, :, 1:4], paths[0, :, 4:]
                rho = np.hypot(x[:, 0], x[:, 1])
                if kind == 'oblate':
                    deviation = np.sum(x[:, :2]**2, axis=1) + (x[:, 2] / 0.65)**2 - 1
                    normals = x * [1., 1., 1 / 0.65**2]
                else:
                    deviation = np.hypot(rho - 2., x[:, 2]) - 0.65
                    normals = np.column_stack(((rho - 2) * x[:, 0] / rho, (rho - 2) * x[:, 1] / rho, x[:, 2]))
                assert np.max(abs(deviation)) < 2e-11
                assert np.max(abs(np.sum(normals * v, axis=1))) < 2e-11
                if not with_source and not characterize:
                    assert np.max(abs(np.linalg.norm(v, axis=1) - np.linalg.norm(launch[1]))) < 2e-11
                errors.append(float(np.linalg.norm(paths[0, -1, 1:] - ref)))
            print(kind, 'off-equator', 'with partner' if with_source else 'geodesic', errors)
            if not characterize:
                ratio = 0.62 if with_source else 0.32
                assert all(b < ratio * a for a, b in zip(errors, errors[1:]))


def coarse_torus_constraint(binary, characterize):
    # At the inner saddle choose an asymptotic direction with zero normal
    # curvature. Its very long tangent predictor is deliberately far off the torus.
    b = 2.5
    u_rate = 0.4
    b_rate = u_rate * np.sqrt(-(2 + 0.65 * np.cos(b)) * np.cos(b) / 0.65)
    launch, history = skew_launch('ring-torus', [0.2, b, u_rate, b_rate])
    result, paths = evolve(binary, [launch], 64., 64., np.zeros(3), 1., histories=[history],
                           geometry={'kind': 'ring-torus', 'majorRadius': '2', 'radius': '.65'})
    assert result['status'] == 'completed'
    x = paths[0, -1, 1:4]
    deviation = abs(np.hypot(np.hypot(x[0], x[1]) - 2, x[2]) - 0.65)
    print('Large ordinary torus step, absolute tube error', deviation)
    if not characterize:
        assert deviation < 2e-11


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('binary', type=Path)
    parser.add_argument('--characterize', action='store_true', help='Report errors on an earlier build.')
    args = parser.parse_args()
    for profile in ['canonical-surface/v1', 'smooth-short-range-surface/v1']:
        lone_geodesic(args.binary.resolve(), profile, args.characterize)
    tangential_acceleration(args.binary.resolve(), args.characterize)
    circular_controls(args.binary.resolve(), args.characterize)
    skew_controls(args.binary.resolve(), args.characterize)
    coarse_torus_constraint(args.binary.resolve(), args.characterize)
