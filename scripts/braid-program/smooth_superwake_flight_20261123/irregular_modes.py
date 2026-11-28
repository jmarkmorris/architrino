"""All-member perturbations and freely centered surface fits for irregular subwake rotors."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'smooth_surface_flight_20261123'))
from modes import controls as mode_controls, roots_for


def fits(c):
    rho,_,z=np.asarray(c).T
    scale=max(rho.max(),np.ptp(z))
    z=z-np.mean(z)
    q=rho*rho+z*z
    tol=2e-7*scale**2
    out={}
    if np.ptp(z)<1e-7*scale and np.ptp(rho)<1e-7*scale:
        out['sphere']=[float(np.mean(rho)),0.]
    def solve(b,y):
        s,_,rank,_=np.linalg.lstsq(b,y,rcond=1e-10)
        return s if rank==len(s) and max(abs(b@s-y))<tol else None
    s=solve(np.c_[2*z,np.ones(len(z))],q)
    if s is not None and s[1]+s[0]**2>0:
        out['sphere']=[float(np.sqrt(s[1]+s[0]**2)),float(s[0])]
    t=solve(np.c_[2*rho,2*z,np.ones(len(z))],q)
    if t is None and np.ptp(z)<1e-7*scale:
        ss=solve(np.c_[2*rho,np.ones(len(z))],q)
        if ss is not None:t=[ss[0],0.,ss[1]]
    if t is not None:
        r,zc,b=t;v=b+r*r+zc*zc
        if r>0 and 1e-12*scale**2<v<r*r:
            out['torus']=[float(r),float(np.sqrt(v)),float(zc)]
    o=solve(np.c_[np.ones(len(z)),-z*z,z],rho*rho)
    if o is not None:
        s,k,w=o
        if k>1+1e-7:
            zc=w/(2*k);a2=s+k*zc**2
            if a2>0:
                out['oblate']=[float(np.sqrt(a2)),float(np.sqrt(a2/k)),float(zc)]
    return out


def key(v):
    c=np.asarray(v['cyl']);q=np.asarray(v['signs'])
    p=np.c_[c[:,0]*np.cos(c[:,1]),c[:,0]*np.sin(c[:,1]),c[:,2]]
    dist=np.linalg.norm(p[:,None]-p[None,:],axis=2)
    return round(v['w'],5),tuple(sorted(np.round((q[:,None]*q[None,:]*dist)[np.triu_indices(len(q),1)],4)))


def compare(v):
    # A cyclic group of size one leaves every Cartesian perturbation independent.
    rec=roots_for(('ring',1),dict(cyl=v['cyl'],signs=v['signs'],w=v['w'],pars=v['family']))
    rec['shapes']=fits(v['cyl'])
    rec['config']=v
    return rec


def controls():
    mode_controls()
    c=np.array([[3+np.cos(a),0,7+np.sin(a)] for a in [0.,.7,2.,3.,4.8]])
    s=fits(c)
    assert 'torus' in s and np.max(abs(np.asarray(s['torus'][:2])-[3,1]))<1e-12
    c=np.array([[4*np.cos(a),0,7+2*np.sin(a)] for a in [-1.,-.4,.2,.7,1.]])
    assert np.max(abs(np.asarray(fits(c)['oblate'][:2])-[4.,2.]))<1e-11
    print('Known translated ring torus and oblate spheroid passed',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--source',type=Path,nargs='+');p.add_argument('--out',type=Path)
    p.add_argument('--skip',type=Path,nargs='*',default=[]);p.add_argument('--workers',type=int,default=5)
    a=p.parse_args()
    if a.controls:
        controls()
    else:
        done={key(r['config']) for f in a.skip for r in map(json.loads,f.read_text().splitlines())}
        cases={key(v):v for f in a.source for ln in f.read_text().splitlines() for v in json.loads(ln)['roots'] if key(v) not in done}
        with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
            for i,row in enumerate(pool.map(compare,cases.values()),1):
                print(json.dumps(row),file=out,flush=True)
                print(i,len(cases),row['mode_records'][0]['count_fine'],flush=True)
