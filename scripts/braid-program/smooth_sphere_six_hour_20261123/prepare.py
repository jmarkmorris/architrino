"""Analytic great-circle preparations with stable reproducible seed labels."""
from pathlib import Path
import itertools
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / '.local-data/smooth-six-hour/spheres'
CHARGES = np.array([1, -1, 1, -1, 1, -1])
MATCH = np.array(list(itertools.permutations([1,3,5])))


def unit(a):
    return a/np.linalg.norm(a, axis=-1, keepdims=True)


def tangent(a, b):
    return unit(b - np.sum(a*b, axis=-1, keepdims=True)*a)


def draw(kind, radius, speed, seed, velocity='independent'):
    rng = np.random.default_rng(seed)
    n = 6
    if kind in ('one', 'antipodes'):
        p = np.array([[1.,0,0],[-1.,0,0]])[:1 if kind=='one' else 2]
        return radius*p, np.array([[0.,1.,0],[0.,0.,1.]])[:len(p)]*speed, CHARGES[:len(p)]
    if kind == 'random':
        p = unit(rng.normal(size=(n,3)))
    elif kind in ('close','parallel','distant','octa','close-random'):
        a = np.arange(3)*2*np.pi/3
        centers = np.column_stack((np.cos(a),np.sin(a),np.zeros(3)))
        if kind == 'close-random':
            centers = unit(rng.normal(size=(3,3)))
        if kind == 'octa':
            centers = np.eye(3)
        direction = tangent(centers,rng.normal(size=(3,3)))
        delta = {'close':.08,'parallel':.4,'distant':2.7,'octa':np.pi,'close-random':.08}[kind]
        p = np.stack((centers, np.cos(delta)*centers + np.sin(delta)*direction),axis=1).reshape(n,3)
    elif kind in ('hex','staggered'):
        a = np.arange(n)*np.pi/3
        z = np.zeros(6) if kind=='hex' else (.45*CHARGES)
        p = np.column_stack((np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z))
    else:
        raise ValueError(kind)
    direction = tangent(p, rng.normal(size=(n,3)))
    if velocity == 'matched':
        direction[1::2] = tangent(p[1::2],direction[::2])
    elif velocity == 'counter':
        direction[1::2] = -tangent(p[1::2],direction[::2])
    elif velocity == 'rotation':
        direction = unit(np.cross([0.,0.,1.],p))
    elif velocity != 'independent':
        raise ValueError(velocity)
    return radius*p, speed*direction, CHARGES


def history(t, x, v, radius):
    t = np.asarray(t)[...,None,None]
    speeds = np.linalg.norm(v,axis=1,keepdims=True)
    a = t*speeds/radius
    basis = v/np.where(speeds>0,speeds,1)
    return np.cos(a)*x+radius*np.sin(a)*basis, np.cos(a)*v-speeds*np.sin(a)*x/radius


def history_segments(x,v,radius, phase_step=.18):
    speed = np.max(np.linalg.norm(v,axis=-1))
    depth = max(2.1*radius,2*radius+.1)
    count = max(1,int(np.ceil(depth*speed/radius/phase_step)))
    times = np.linspace(-depth,0,count+1)
    pos, vel = history(times,x,v,radius)
    rows = [[] for _ in x]
    fourth = radius*(speed/radius)**4
    for k,dt in enumerate(np.diff(times)):
        d = pos[k+1]-pos[k]
        coef = np.stack((pos[k],vel[k],3*d/dt**2-(2*vel[k]+vel[k+1])/dt,
                         -2*d/dt**3+(vel[k]+vel[k+1])/dt**2),axis=-1)
        # Wide bounds cover coordinate interpolation and decimal joins. Ordinary None uses nominal cubics.
        ep = max(1e-12,radius*2e-13) + fourth*dt**4/384
        ev = max(1e-12,speed*2e-13) + fourth*dt**3
        for i,c in enumerate(coef):
            rows[i].append(dict(start=str(times[k]),end=str(times[k+1]),coefficients=c.astype(str).tolist(),
                          positionErrors=[str(ep)]*3,velocityErrors=[str(ev)]*3))
    return rows
