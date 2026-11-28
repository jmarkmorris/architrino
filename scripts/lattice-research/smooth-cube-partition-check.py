"""Remove exterior histories and compare one selected group with fixed partitions."""
import argparse
import itertools
import csv
import os
import runpy
import tempfile
import json
import math
from pathlib import Path
import subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np


def rows(file,ids=None):
    d=np.genfromtxt(file,delimiter=',',names=True)
    if ids is None:ids=sorted(set(d['site'].astype(int)))
    sd=[d[d['site']==i] for i in ids];t=sd[0]['t'];assert all(np.array_equal(q['t'],t) for q in sd)
    def field(names):return np.stack([np.stack([q[s] for s in names],axis=1) for q in sd],axis=1)
    return t,field('xyz'),field(('vx','vy','vz')),field(('ax','ay','az'))


def metrics(x,side):
    gaps=[]
    for j,k in itertools.combinations(range(x.shape[1]),2):
        diff=x[:,j]-x[:,k]
        if side is not None:diff=diff-side*np.rint(diff/side)
        gaps.append(np.linalg.norm(diff,axis=1))
    return np.stack(gaps,axis=1) if gaps else np.zeros((len(x),0))


def rms(z):return np.sqrt(np.mean(z*z))
def differential(z):return z-np.mean(z,axis=-2,keepdims=True)

def analyze(a):
    ids=a.ids;allsets=[tuple(ids)]
    pi=[tuple(map(int,s.split(','))) for s in a.blocks] if a.blocks else []
    if pi:
        assert sorted(sum((list(b) for b in pi),[]))==sorted(ids);allsets+=pi
    raw={};
    def branch(arg):
        geo,b=arg;stem=f"{a.label}-{geo}-{'_'.join(map(str,b))}";out=a.out/(stem+'.csv')
        cmd=[str(a.binary),str(a.trajectory),str(a.L),str(a.coast),str(a.h),str(a.cut),str(a.end),str(a.sample),','.join(map(str,b)),geo,str(out)]
        if out.exists():raise FileExistsError(out)
        env=dict(os.environ)
        if a.L>8 and geo=='periodic':
            # The installed cube host's sparse option samples the same truncated
            # periodic static sum, including the stated zero mode for odd sets.
            table=runpy.run_path(str(Path(__file__).with_name('smooth-periodic-static-grid.py')))
            init={}
            with a.trajectory.open() as f:
                for v in csv.DictReader(f):
                    if float(v['t'])!=0:break
                    j=int(v['site'])
                    if j in b:init[j]=v
            signs=np.array([int(init[j]['p']) for j in b]);anc=np.array([[float(init[j][c])-a.coast*float(init[j]['v'+c]) for c in 'xyz'] for j in b])
            with tempfile.TemporaryDirectory(dir=Path('.tmp/smooth-six-hour/partition')) as tmp:
                raw=Path(tmp)/'field.bin';g=table['field_grid'](anc,signs,a.L,a.K,.15);table['save_grid'](raw,anc,signs,a.L,a.K,g);del g
                env.update(ARCHITRINO_PERIODIC_STATIC_GRID=str(raw),ARCHITRINO_SUBSYSTEM_CUTOFF=str(a.K));c=subprocess.run(cmd,text=True,capture_output=True,check=True,env=env)
        else:c=subprocess.run(cmd,text=True,capture_output=True,check=True,env=env)
        return (geo,b),(str(out),c.stdout.strip(),rows(out,b))
    tasks=[(g,b) for g in a.geometry for b in allsets]
    with ThreadPoolExecutor(a.workers) as exe:raw=dict(exe.map(branch,tasks))
    orig=rows(a.trajectory,ids);ot,ox,ov,oa=orig;start=np.argmin(abs(ot-a.cut));assert abs(ot[start]-a.cut)<1e-9
    results=[]
    def record(name,geo,t,x,v,ac,status,b):
        if len(t)==0:raise ArithmeticError('no accepted frames')
        R=metrics(x,side=a.L if geo=='periodic' else None)
        ref=[i for i,u in enumerate(t) if min(abs(ot-u))<1e-9];it=[np.argmin(abs(ot-u)) for u in t[ref]]
        sub=[ids.index(j) for j in b];rg=metrics(ox[it][:,sub],side=a.L)
        dat=dict(name=name,geometry=geo,ids=b,status=status,last=float(t[-1]),frames=len(t),overlap=len(it),R0=R[0].tolist(),Rlast=R[-1].tolist(),Rmax=np.max(R,axis=0).tolist(),Rmin=np.min(R,axis=0).tolist())
        if len(b)>1:
            v1=differential(ac[0]);v2=differential(oa[start,sub]);scale=rms(v2)
            dat.update(observed_gap_rmse=float(rms(R[ref]-rg)),observed_gap_maxerr=float(np.max(abs(R[ref]-rg))),observed_ref_diameter=float(np.max(rg)),intrinsic_differential_a0=float(np.linalg.norm(v1)/math.sqrt(len(b))),ambient_relative_a_error=float(rms(v1-v2)/scale) if scale else None,outer_diameter=float(np.max(R)))
        return dat
    for geo in a.geometry:
        for b in allsets:
            file,status,(t,x,v,ac)=raw[(geo,b)];results.append(record('group',geo,t,x,v,ac,status,b))
        if not pi:continue
        stop=min(raw[(geo,b)][2][0][-1] for b in pi);full=raw[(geo,tuple(ids))][2];t=full[0][full[0]<=stop];count=len(t)
        n=len(ids);x,v,ac=[np.zeros((count,n,3)) for _ in range(3)];target=full[1][0]
        for b in pi:
            _,_,(tt,bx,bv,ba)=raw[(geo,b)];idx=[ids.index(j) for j in b];assert np.allclose(tt[:count],t)
            x[:,idx]=bx[:count]+(target[idx]-bx[0]);v[:,idx]=bv[:count];ac[:,idx]=ba[:count]
        rg=metrics(full[1][:count],a.L if geo=='periodic' else None);pg=metrics(x,a.L if geo=='periodic' else None)
        z=record('partition',geo,t,x,v,ac,'comparison',ids);diffa=differential(ac[0]-full[3][0]);fulla=differential(full[3][0]);z.update(lost_differential_fraction=float(rms(diffa)/rms(fulla)) if rms(fulla) else None,partition_vs_group_gap_rmse=float(rms(rg-pg)),partition_vs_group_maxerr=float(np.max(abs(rg-pg))))
        results.append(z)
    receipt=dict(trajectory=str(a.trajectory),L=a.L,cut=a.cut,end=a.end,h=a.h,blocks=pi,results=results)
    with (a.out/(a.label+'.json')).open('x') as f:json.dump(receipt,f,indent=2)
    return receipt

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--known',action='store_true');p.add_argument('--binary',type=Path);p.add_argument('--trajectory',type=Path);p.add_argument('--out',type=Path);p.add_argument('--label');p.add_argument('--ids',nargs='+',type=int);p.add_argument('--blocks',nargs='*');p.add_argument('--geometry',nargs='+',default=['periodic','open']);p.add_argument('--L',type=float);p.add_argument('--K',type=float,default=16);p.add_argument('--coast',type=float,default=.75);p.add_argument('--h',type=float,default=1/64);p.add_argument('--cut',type=float);p.add_argument('--end',type=float);p.add_argument('--sample',type=float,default=1/16);p.add_argument('--workers',type=int,default=2);a=p.parse_args()
    if a.known:
        x=np.array([[[.1,0,0],[1.9,0,0]]]);assert np.allclose(metrics(x,2),.2) and np.allclose(metrics(x,None),1.8)
        assert np.allclose(differential(x+4),differential(x));print('Known torus and unwrapped gaps and translation-invariant difference passed.')
    else:analyze(a)
