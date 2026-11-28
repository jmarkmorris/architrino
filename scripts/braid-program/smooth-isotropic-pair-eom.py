"""EOM point evolution against the exact two-ray reduction for actual random-direction releases."""
import argparse
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np
from scipy.integrate import solve_ivp

base=Path(__file__).resolve().parent
driver=runpy.run_path(str(base/'smooth-collection-eom.py'))

def direct(W,q):
    B=W@W-1;v=-W@q;k=np.sqrt(v*v-B*(q@q))
    acc=np.zeros(3);ds=(q@q)/(v+k);dl=(v+k)/B
    for d in (ds,dl):
        chord=q+d*W
        acc-=chord/((1+d*d)**1.5*abs(1-W@chord/d))
    return acc,1/np.hypot(1,dl)-1/np.hypot(1,ds)

def control():
    a,V=direct(np.array([3,0,0]),np.array([-4,0,0]))
    true_axial=1/(4*2**1.5)-1/(5*np.sqrt(5))
    assert np.max(np.abs(a-[true_axial,0,0]))<2e-15
    assert abs(V-(1/np.sqrt(5)-1/np.sqrt(2)))<3e-16
    driver['controls']()
    print('Known retarded ages, Cartesian axial acceleration, potential and trajectory-reader controls passed.')

def run(draw,gap,binary,end,h,example=None):
    ex=draw['examples'][example or str(gap)];W=np.array(ex['leader']);q=np.array(ex['q']);w=np.array(ex['trailer'])
    x=np.array([[0,0,0],q]);v=np.array([W,w])
    gap=float(np.linalg.norm(q))
    initial_energy=direct(W,q)[1]+np.dot(w-W,w-W)/2
    if 'energy' in ex:
        assert abs(initial_energy-ex['energy'])<2e-13
    # In these two certified launches |w-W| stays below one. At time t the lag
    # is at most gap+t and either age is at most (gap+t)/(|W|-1).
    B=W@W-1;proj=-W@q;depth=max(64.,2*(proj+np.sqrt(proj**2-B*(q@q)))/B)
    req=driver['make_request'](x,v,[1,-1],depth,end,h,1e-11)
    proc=subprocess.run([binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=req)),capture_output=True,text=True,check=True)
    out=json.loads(proc.stdout);assert out.get('status') in ('completed','halted'),out
    t,pos,vel=driver['read_states'](out,x,v)
    def f(t,z):return np.r_[z[3:],direct(W,z[:3])[0]]
    sol=solve_ivp(f,(0,t[-1]),np.r_[q,w-W],t_eval=t,rtol=4e-13,atol=1e-14,method='DOP853')
    assert sol.success
    rel=pos[:,1]-pos[:,0];vv=vel[:,1]-vel[:,0];energy=direct(W,rel[-1])[1]+vv[-1]@vv[-1]/2
    return dict(gap=gap,step=h,end=t[-1],status=out['status'],halt=out.get('halt'),max_coordinate_error=float(abs(rel-sol.y[:3].T).max()),
                final_reference_energy=initial_energy,final_point_energy=energy,final_gap=float(np.linalg.norm(rel[-1])),model=out['modelDigest'])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--draw',type=Path);p.add_argument('--binary',type=Path)
    p.add_argument('--gap',type=float);p.add_argument('--end',type=float,default=32);p.add_argument('--step',type=float);p.add_argument('--out',type=Path)
    p.add_argument('--example',help='Named entry in the draw record, for example wide')
    a=p.parse_args()
    if a.controls:control()
    else:
        result=run(json.loads(a.draw.read_text()),a.gap,a.binary,a.end,a.step,a.example)
        a.out.write_text(json.dumps(result,indent=2)+'\n');print(result)
