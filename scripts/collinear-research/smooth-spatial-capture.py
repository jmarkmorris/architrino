"""Free three-dimensional capture and excess energy above the outgoing circular orbit."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
import time

import numpy as np
from scipy.optimize import brentq
from scipy.stats import qmc

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'braid-program'/'smooth_superwake_flight_20261123'))
from satellites import circle


def invariants(pos,vel,leader):
    u=np.linalg.norm(leader)
    if u<=1.001:return None
    axis=leader/u
    D=-pos@axis
    rho=np.linalg.norm(pos+D*axis)
    A=u*u-1
    h2=D*D-A*rho*rho
    if D<=0 or h2<=0:return None
    h=np.sqrt(h2)
    ds=pos@pos/(u*D+h)
    dl=(u*D+h)/A
    V=1/np.hypot(1,dl)-1/np.hypot(1,ds)
    E=vel@vel/2+V
    L=np.cross(pos,vel)@axis
    s0=(u*u+np.sqrt(2*u*u-1))/A;s1=(u+1)/(u-1)
    if abs(L)<1e-8:
        a=u-1;b=u+1
        Dc=(a*b)**(1/3)*np.sqrt(a**(2/3)+b**(2/3))
        rc=0
        minimum=1/np.hypot(1,Dc/a)-1/np.hypot(1,Dc/b)
    else:
        def diff(s):
            if s==s1:return -abs(L)
            if s==s0:return 1e10
            _,r,w=circle(u,s)
            return r*r*w-abs(L)
        loc=brentq(diff,s0,s1,xtol=3e-15)
        if loc==s1:return None
        Dc,rc,w=circle(u,loc)
        hc=np.sqrt(Dc*Dc-A*rc*rc)
        minimum=L*L/(2*rc*rc)+1/np.hypot(1,(u*Dc+hc)/A)-1/np.hypot(1,(Dc*Dc+rc*rc)/(u*Dc+hc))
    return dict(U=float(u),D=float(D),rho=float(rho),L=float(L),E=float(E),minimum=float(minimum),
                relative_excess=float((E-minimum)/abs(minimum)),circular_D=float(Dc),circular_r=float(rc),
                longitudinal_speed=float((vel+leader)@axis),cone_margin=float(h/D))


def controls():
    d,r,w=2.984170192033908,.679596351013901,.400499931289812
    a=invariants(np.array([-d,r,0]),np.array([0,0,r*w]),np.array([2.,0,0]))
    assert abs(a['relative_excess'])<2e-12 and abs(a['circular_r']-r)<1e-9
    matrix=np.array([[0,1,0],[0,0,1],[1,0,0]])
    b=invariants(matrix@np.array([-d,r,0]),matrix@np.array([0,0,r*w]),matrix@np.array([2.,0,0]))
    assert abs(b['L']-a['L'])<2e-15 and abs(b['relative_excess'])<2e-12
    print('Known exact circular orbit returns zero excess before and after a spatial rotation')


def assess(data):
    if data.shape[1]!=16:raise ValueError('unexpected trace shape')
    t=data[:,0]
    x0=data[:,[1,2,12]];x1=data[:,[5,6,14]]
    v0=data[:,[3,4,13]];v1=data[:,[7,8,15]]
    gap=data[:,9];rate=data[:,10]
    out=dict(t=float(t[-1]),late_gap=[float(min(gap[len(t)//2:])),float(max(gap[len(t)//2:]))],
             turns=int(np.sum(rate[1:]*rate[:-1]<0)))
    for i in (0,1):
        leader=[v0,v1][i]
        pos=[x1-x0,x0-x1][i];vel=[v1-v0,v0-v1][i]
        try:
            r=invariants(pos[-1],vel[-1],leader[-1])
            earlier=invariants(pos[len(t)//2],vel[len(t)//2],leader[len(t)//2])
        except (ValueError,ArithmeticError):r=None
        if r is None:continue
        out.update(leader=i,final=r,mid=earlier)
        # Single fixed basis about the terminal direction measures complete
        # azimuthal turns only over the sampled late half of the trajectory.
        e=leader[-1]/np.linalg.norm(leader[-1]);base=np.eye(3)[np.argmin(abs(e))]
        a=np.cross(base,e);a/=np.linalg.norm(a);b=np.cross(e,a)
        late=pos[len(t)//2:]
        ph=np.unwrap(np.arctan2(np.sum(late*b,axis=1),np.sum(late*a,axis=1)))
        out['late_azimuth_turns']=float((ph[-1]-ph[0])/(2*np.pi))
        break
    return out


def prepare(row,binary,mesh,horizon,trace=None):
    d,w,impact,vr,vy,vz=row
    env=dict(os.environ,ARCHITRINO_SPATIAL_TRACE_CADENCE=str(min(.25,horizon/256)))
    p=subprocess.run([str(binary),str(d),str(w),str(impact),'0',str(vy),str(1/mesh),str(horizon),'8',
        '0','0',str(vz),str(vr)],env=env,capture_output=True,text=True)
    if trace:trace.write_text(p.stdout)
    record=dict(pars=list(map(float,row)),mesh=mesh,horizon=horizon,status=p.returncode,message=p.stderr.strip())
    if p.stdout.count('\n')<2:return record
    a=np.loadtxt(StringIO(p.stdout),delimiter=',',skiprows=1,ndmin=2)
    return record|assess(a)


def from_sample(unit):
    d,w,impact,vr,mag,angle=unit
    right=.86+.137*vr
    vt=np.sqrt(1-right*right)*(.003+.98*mag)
    return [2+13*d,.90+.0985*w,.012+1.5*impact,right,vt*np.cos(2*np.pi*angle),vt*np.sin(2*np.pi*angle)]


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--binary',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--mesh',type=int,default=192);p.add_argument('--horizon',type=float,default=48)
    p.add_argument('--log-samples',type=int,default=10);p.add_argument('--workers',type=int,default=6)
    p.add_argument('--seed',type=int,default=21123);p.add_argument('--repeat',type=Path)
    p.add_argument('--top',type=int,default=30);p.add_argument('--trace',action='store_true')
    a=p.parse_args()
    if a.controls:controls();return
    if a.repeat:
        old=list(map(json.loads,a.repeat.read_text().splitlines()))
        cand=[r for r in old if not r['status'] and r.get('final',{}).get('E',1)<0 and abs(r['final']['L'])>.001]
        cand.sort(key=lambda r:r['final']['relative_excess'])
        jobs=[r['pars'] for r in cand[:a.top]]
    else:
        jobs=[from_sample(row) for row in qmc.Sobol(6,scramble=True,seed=a.seed).random_base2(a.log_samples)]
    def one(arg):
        i,row=arg
        path=a.out.parent/(a.out.stem+f'-{i}.csv') if a.trace else None
        return prepare(row,a.binary,a.mesh,a.horizon,path)
    start=time.monotonic()
    with ThreadPoolExecutor(a.workers) as pool,a.out.open('x') as out:
        for i,r in enumerate(pool.map(one,enumerate(jobs)),1):
            print(json.dumps(r),file=out,flush=True)
            if i%40==0 or i==len(jobs):print(i,len(jobs),round(time.monotonic()-start,1),flush=True)


if __name__=='__main__':main()
