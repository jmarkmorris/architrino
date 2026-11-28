"""Measure both forward-frame angular projections in released spatial quartets."""
import argparse
import json
from pathlib import Path
import numpy as np


def projection(state, leader, trailer):
    lead = state[:, leader]
    trail = state[:, trailer]
    separation = trail[:, :3] - lead[:, :3]
    relative_velocity = trail[:, 3:] - lead[:, 3:]
    directions = lead[:, 3:] / np.linalg.norm(lead[:, 3:], axis=1)[:, None]
    angular = np.einsum('ij,ij->i', np.cross(separation, relative_velocity), directions)
    axis = directions[-1]
    first = np.array([0.,1.,0.]) - axis*axis[1]
    first /= np.linalg.norm(first)
    second = np.cross(axis,first)
    v1 = np.einsum('ij,j->i',separation,first)
    v2 = np.einsum('ij,j->i',separation,second)
    azimuth = np.unwrap(np.arctan2(v2,v1))
    if not np.isfinite(azimuth).all():
        raise ValueError('invalid projected azimuth')
    return angular, azimuth, np.linalg.norm(separation, axis=1)


def record(time, state, cutoff, shape):
    later = np.nonzero(time >= cutoff)[0]
    result = []
    for leader, trailer in ((2,0),(1,3)):
        angular, phase, gap = projection(state, leader, trailer)
        selected = phase[later]
        result.append(dict(leader=leader,trailer=trailer,
                           normalized_final=float(angular[-1]/shape),
                           late_normalized_range=[float(angular[later].min()/shape),float(angular[later].max()/shape)],
                           late_gap=[float(gap[later].min()),float(gap[later].max())],
                           sampled_turns=float((selected[-1]-selected[0])/(2*np.pi)),
                           max_sample_phase_change=float(np.max(np.abs(np.diff(selected))))))
    return result


def controls():
    time = np.arange(0,8.0001,.03125)
    state = np.zeros((len(time),4,6))
    for leader,trailer,sign in ((2,0,1),(1,3,-1)):
        state[:,leader,0] = sign*2*time
        state[:,leader,3] = sign*2
        state[:,trailer] = state[:,leader]
        state[:,trailer,0] -= 2*sign
        state[:,trailer,1] = 2*np.cos(np.pi*time)
        state[:,trailer,2] = sign*3*np.sin(np.pi*time)
        state[:,trailer,4] = -2*np.pi*np.sin(np.pi*time)
        state[:,trailer,5] = sign*3*np.pi*np.cos(np.pi*time)
    for arm in record(time,state,2,1):
        assert abs(arm['normalized_final']-6*np.pi) < 1e-13
        assert abs(arm['sampled_turns']-3) < 1e-12
        np.testing.assert_allclose(arm['late_gap'],[np.sqrt(8),np.sqrt(13)],rtol=1e-13)
    print('Two opposite forward axes, an exact signed elliptical helix, its turns and gap extrema passed')


def survey(folder):
    measured = []
    for mesh in (1024,2048):
        for tag,eta in (('a',.001),('b',.0001)):
            raw = np.loadtxt(folder/f'quartet-winding-{mesh}-{tag}.csv',delimiter=',',skiprows=1)
            time = raw[:,0]
            if time[-1]!=256 or raw.shape[1]!=25 or np.max(np.diff(time))>.251:
                raise ValueError('incomplete quartet spatial trajectory')
            state = raw[:,1:].reshape((-1,4,6))
            measured.append(dict(mesh=mesh,eta=eta,from_time=32,to_time=256,
                                 arms=record(time,state,32,eta*eta*7/170)))
    return measured


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--controls',action='store_true')
    group.add_argument('--traces',type=Path)
    args = parser.parse_args()
    if args.controls:
        controls()
    else:
        print(json.dumps(survey(args.traces),indent=2))
