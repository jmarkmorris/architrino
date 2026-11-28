"""Independent release-field audit on the smooth-short-range/v1 periodic coast.

Let r = Xi(0) - Xj(0) - L*k, U=|v|>1, e=v/U, h=r·e and
b=|r-h*e|. For strictly positive age d, the unsquared cone residual is
f(d)=sqrt((h+U*d)^2+b^2)-d. Its convex minimum on [0,D] is at
clamp((b/sqrt(U²-1)-h)/U,0,D), including the axial cusp at b=0. Each
strict sign change on either side yields one regular hit. At a hit,
f'(d)=n·v-1; a Dirac mass composed with this scalar residual contributes
1/|f'(d)|. A negative signed J=1-n·v therefore adds the same polarity-
selected vector kernel /|J| as any other reception, with its own direction.

An eligible image lies within D of a point on the source segment, so its
three coordinate indices lie in the segment's axis bounds expanded by D.
The exact stationary periodic field at the rest anchors includes all old
rays. Subtract those with |r+D*v|<D, add all affine hits in (0,D),
and keep the stationary source at an exact matched boundary d=D. Central
self is excluded only at d=0. Returning self windings and the old central
strict-past self reception remain available. The root census is a floating-
point measurement on the represented inputs. Singular double roots would
require a separate treatment; a near-zero interior residual stops the audit.
"""
import argparse
import csv
import hashlib
import itertools
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.special import k1

BASE=Path('.local-data/smooth-fast-cube/verification')
CPP=Path(__file__).with_suffix('.cpp')


def prepare(path,seed,n,L):
    pos=L*np.random.Generator(np.random.PCG64(seed)).random((n,3))
    u,v,w=np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed,0x56454c]))).random((n,3)).T
    z=2*u-1;theta=2*np.pi*v;speed=1+4*w;radial=speed*np.sqrt(1-z*z)
    vel=np.stack((radial*np.cos(theta),radial*np.sin(theta),speed*z),axis=1)
    sign=1-2*(np.arange(n)%2)
    with path.open('w') as out:
        writer=csv.writer(out,lineterminator='\n');writer.writerow(['p','x','y','z','vx','vy','vz'])
        for q,row in zip(sign,np.column_stack((pos,vel))):
            writer.writerow([q,*[format(h,'.17g') for h in row]])
    return sign,pos,vel


def static_field(q,anchors,point,L,extent=3):
    # The zero-frequency acceleration vanishes. Include the full ±k cube.
    wave=np.array([q for q in itertools.product(range(-extent,extent+1),repeat=3) if any(q)])*2*np.pi/L
    k=np.linalg.norm(wave,axis=1);factor=(4*np.pi/L**3)*k1(k)/k
    phase=(point-anchors)@wave.T
    saved=np.sum(factor[:,None]*wave*(q@np.sin(phase))[:,None],axis=0)
    # A reciprocal shell with max |n_i|=s comprises 24s²+2 terms, each
    # of magnitude <=4π N K1(2πs/L)/L³. The successive majorants shrink
    # by at most exp(-2π/L)*((s+1)/s)^2.
    s=extent+1;freq=2*np.pi/L;kk=s*freq
    first=(24*s*s+2)*np.exp(-kk+1/(2*kk))*np.sqrt(np.pi/(2*kk))
    remain=4*np.pi*len(q)/L**3*first/(1-np.exp(-freq)*((s+1)/s)**2)
    return saved,remain


def controls():
    BASE.mkdir(parents=True,exist_ok=True)
    subprocess.run(['c++','-std=c++20','-O3',CPP,'-o',BASE/'verify'],check=True)
    test=subprocess.check_output([BASE/'verify','--control'],text=True)
    q=np.array([1,1]);r=np.array([[.032,.017,-.041],[-.032,-.017,.041]])
    f,_=static_field(q,r,np.zeros(3),.15)
    assert np.max(np.abs(f))<1e-28
    (BASE/'controls.txt').write_text(test+'Frozen mirror-pair reciprocal-space cancellation passed.\n')


def target(seed,labels):
    if not (BASE/'controls.txt').exists():raise RuntimeError('Run controls first')
    L=.15;D=.75;n=1024;file=BASE/f'start-{seed}.csv'
    q,x,v=prepare(file,seed,n,L)
    def run(i):
        path=BASE/f'seed{seed}-receiver{i}-rays.json'
        subprocess.run([BASE/'verify',file,str(L),str(D),str(i),path],check=True)
        d=json.loads(path.read_text());f,tail=static_field(q,x-D*v,x[i],L)
        d['frozen_all_source_field']=(q[i]*f).tolist()
        d['central_self_old_age']=float(D*np.linalg.norm(v[i]))
        d['central_self_old_retained']=bool(d['central_self_old_age']>=D)
        d['frozen_truncation_absolute_bound']=float(tail)
        d['acceleration']=(q[i]*f-np.array(d['subtracted_old'])+d['moving']).tolist()
        return d
    with ThreadPoolExecutor(len(labels)) as pool:rows=list(pool.map(run,labels))
    bundle=dict(seed=seed,N=n,L=L,D=D,sha256=hashlib.sha256(file.read_bytes()).hexdigest(),receivers=rows)
    (BASE/f'seed{seed}-verification.json').write_text(json.dumps(bundle,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--control',action='store_true')
    p.add_argument('--seed',type=int,default=201);p.add_argument('--receivers',type=int,nargs='+',default=[0,1,2]);args=p.parse_args()
    if args.control:controls()
    else:target(args.seed,args.receivers)
