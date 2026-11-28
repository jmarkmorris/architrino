"""Compare ordinary EOM steps across the final capture encounter with the weak limit."""
import argparse
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np

ROOT=Path(__file__).resolve().parents[2]
driver=runpy.run_path(str(ROOT/'scripts/braid-program/smooth-collection-eom.py'))
geo=runpy.run_path(str(Path(__file__).with_name('smooth-third-member-path.py')))


def pair_energy(x,v):
    r,d,_=geo['geometry'](0,x,0)
    return v@v/2+geo['scaled_rows'](r,0,np.sqrt(d))[1]


def measure(a):
    case=json.loads(a.release.read_text())
    seven=np.mean(np.array(case['release']),axis=1)
    t0=seven[0];x=np.array([[0,0,0],[0,44/15+(7/3)*t0,.25],seven[1:4]])
    W=geo['W'];v=np.vstack((W[0],W[1],W[0]+seven[4:]))
    rows=[]
    for h in a.steps:
        request=driver['make_request'](x,v,[1,1,-1],16,.0625,h,1e-11)
        raw=subprocess.run([a.binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=request)),check=True,text=True,capture_output=True)
        out=json.loads(raw.stdout);assert out.get('status') in ['completed','halted'],out.get('error',out.get('code'))
        t,xx,vv=driver['read_states'](out,x,v)
        energy=pair_energy(xx[-1,2]-xx[-1,0],vv[-1,2]-vv[-1,0])
        rows.append(dict(step=h,end=t[-1],status=out['status'],energy=energy,energy_at='outgoing' if out['status']=='completed' else 'last accepted state',
                         error_from_analytic=energy+.002 if out['status']=='completed' else None,
                         halt=out.get('halt'),model=out['modelDigest']))
    a.out.write_text(json.dumps(rows,indent=2)+'\n')
    for r in rows:print(r['step'],r['end'],r['status'],r['energy'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--release',type=Path);p.add_argument('--binary',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--steps',nargs='+',type=float,default=[2.**-n for n in range(7,15)])
    a=p.parse_args()
    if a.controls:
        assert abs(pair_energy(np.array([-4.,0,0]),np.zeros(3))-(1/np.sqrt(5)-1/np.sqrt(2)))<3e-16
        assert abs(pair_energy(np.array([-4.,0,0]),np.array([0.,.5,0]))-(1/np.sqrt(5)-1/np.sqrt(2)+.125))<3e-16
        print('Exact stationary and moving analytic energy controls passed.')
    else:measure(a)
