"""Finite free releases with the official EOM point provider. Each output records its preparation.

Lengths and times use K = c_f = 1. Every prefix is affine in absolute time.
Paths store accepted grid states (including release) without interpolating a halt.
"""
import argparse
import concurrent.futures
import itertools
import json
import math
from pathlib import Path
import subprocess
import time

import numpy as np
from scipy.optimize import linear_sum_assignment

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'.local-data/smooth-six-hour/collections'
BIN=ROOT/'.tmp/eom-native-dev/eom_borg_shadow_cli'
TRAIN=OUT/'trains.json'


def make_request(p,v,q,depth,end,step,tolerance):
    paths=[]
    for i,(x,w,sign) in enumerate(zip(p,v,q)):
        paths.append(dict(pathId=str(i),charge=str(int(sign)),history=dict(kind='cubic',segments=[
            dict(start=str(-depth),end='0',positionErrors=['0']*3,velocityErrors=['0']*3,
                 coefficients=[[str(float(a-depth*b)),str(float(b)),'0','0'] for a,b in zip(x,w)])])))
    return dict(schema='eom_evolution_request/v2',runId='smooth-six-hour-collections',
                model=dict(compositionId='smooth-short-range/v1',fieldSpeed='1',coupling='1'),
                interval=dict(start='0',end=str(end)),paths=paths,
                numerics=dict(errorBoundChecking='none',initialStep=str(step),maximumStep=str(step),
                              minimumStep=str(step),maxStepAttempts=10000,rootTolerance=str(tolerance),threadCount=1))


def read_states(result,p,v):
    rows={r['pathId']:r['segments'] for r in result['publishedExtensions']}
    t=np.array([0.]+[float(s['end']) for s in rows['0']])
    y=np.empty((len(t),len(p),3));w=np.empty_like(y)
    y[0]=p;w[0]=v
    for j in range(len(p)):
        for k,s in enumerate(rows[str(j)],1):
            c=np.array(s['coefficients'],dtype=float); h=t[k]-t[k-1]
            assert float(s['end'])==t[k] and float(s['start'])==t[k-1]
            y[k,j]=c[:,0]+h*(c[:,1]+h*(c[:,2]+h*c[:,3]))
            w[k,j]=c[:,1]+h*(2*c[:,2]+h*3*c[:,3])
    return t,y,w


def metrics(t,y,w,q):
    n=len(q)
    length=np.linalg.norm(y[:,:,None,:]-y[:,None,:,:],axis=-1)
    diameter=length.max(axis=(1,2))
    stats=dict(reached=float(t[-1]),initial_diameter=float(diameter[0]),final_diameter=float(diameter[-1]),
               max_diameter=float(diameter.max()),max_speed=float(np.linalg.norm(w,axis=-1).max()),
               final_mean_position=y[-1].mean(axis=0).tolist())
    if sum(q)!=0:return stats
    pos=np.flatnonzero(q>0); neg=np.flatnonzero(q<0)
    # Match opposite polarities at every sampled instant. Check the best constant
    # matching separately and compare internal distances with between-pair distances.
    matches=[]
    for block in length[:,pos][:,:,neg]:
        _,c=linear_sum_assignment(block);matches.append(tuple(c))
    late=matches[len(matches)//2:]
    mode=max(set(late),key=late.count)
    pairs=np.array([[p,neg[j]] for p,j in zip(pos,mode)])
    own=length[:,pairs[:,0],pairs[:,1]].max(axis=1)
    other=[length[:,i,j] for k,pair in enumerate(pairs) for i in pair for group in pairs[k+1:] for j in group]
    if other:
        external=np.min(other,axis=0)
        stats.update(final_pair_to_external=float(own[-1]/max(1e-15,external[-1])),
                     late_fraction_disjoint=float(np.mean(own[len(t)//2:] < external[len(t)//2:])))
    stats.update(pairs=pairs.tolist(),late_matching_fraction=late.count(mode)/len(late),final_max_partner_gap=float(own[-1]))
    return stats


def controls():
    c=[['2','3','4','5'],['0']*4,['0']*4]
    t,y,w=read_states({'publishedExtensions':[{'pathId':'0','segments':[dict(start='0',end='2',coefficients=c)]}]},[[2,0,0]],[[3,0,0]])
    assert y[-1,0,0]==64 and w[-1,0,0]==79
    sites=np.array([[0.,0,0],[.1,0,0],[10,0,0],[10.2,0,0]])
    result=metrics(np.arange(3),np.tile(sites,(3,1,1)),np.zeros((3,4,3)),np.array([1,-1,1,-1]))
    assert result['pairs']==[[0,1],[2,3]] and result['late_matching_fraction']==1
    p=np.array([[0.,0.,0.],[1,0,0]]);v=np.zeros_like(p);q=np.array([1,-1])
    r=execute(make_request(p,v,q,8,.001,.001,1e-11))
    _,_,w=read_states(r,p,v)
    assert abs(w[-1,0,0]/.001-1/(2*math.sqrt(2)))<1e-12
    print('Cubic endpoint x=64 and v=79, exact two-pair matching, and EOM stationary R=1 acceleration passed.',flush=True)


def execute(request,binary=BIN):
    proc=subprocess.run([binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=request)),
                        text=True,capture_output=True,timeout=360)
    proc.check_returncode()
    result=json.loads(proc.stdout)
    if result.get('status') not in ('completed','halted'):raise RuntimeError(str(result)[:300])
    assert result['evidence']['numericalAcceptance'] in ('display-only','failed')
    return result


def prepare(spec):
    n=spec['n'];rng=np.random.default_rng(spec['seed'])
    q=np.where(np.arange(n)%2==0,1,-1)
    if spec['family']=='train':
        # Use the fixed independently solved branch, not a best-fit line through evolved data.
        row=next(r for r in json.loads(TRAIN.read_text()) if r['speed']==2)
        p=np.zeros((n,3));p[:,0]=-np.array(row['lags'][:n]);v=np.zeros_like(p);v[:,0]=2.
        eps=spec['amplitude']
        if spec['direction']=='last':
            p[-1,1]+=eps
        elif spec['direction']=='head':
            p[1,1]+=eps
        elif spec['direction']=='random':
            p[1:]+=eps*rng.normal(size=(n-1,3));v[1:]+=eps*rng.normal(size=(n-1,3))
    else:
        scale=spec['radius']
        p=scale*rng.normal(size=(n,3))/np.sqrt(3)
        v=rng.normal(size=p.shape);v*=spec['speed']/np.linalg.norm(v,axis=1)[:,None]
        if spec['family']=='clustered':
            for j in range(1,n,2):p[j]=p[j-1]+.15*scale*rng.normal(size=3)
        v[:,0]+=spec.get('drift',0.)
    return p,v,q


def key(s):
    return '_'.join(str(s[k]) for k in sorted(s))


def run(spec,binary=BIN,directory=OUT):
    out=directory/('run-'+key(spec))
    summary=Path(str(out)+'.json')
    if summary.exists():return json.loads(summary.read_text())
    p,v,q=prepare(spec)
    depth=spec.get('depth',math.ceil(max(16,4*np.ptp(p,axis=0).sum()+4*spec['end'])))
    req=make_request(p,v,q,depth,spec['end'],spec['step'],1e-10)
    start=time.perf_counter()
    try:
        result=execute(req,binary)
        t,y,w=read_states(result,p,v)
        record=dict(spec=spec,depth=depth,initial_positions=p.tolist(),initial_velocities=v.tolist(),polarities=q.tolist(),
                    status=result['status'],halt=result.get('halt'),digest=result['modelDigest'],build=result['resolvedModel']['build'],
                    wall_s=time.perf_counter()-start,**metrics(t,y,w,q))
        if spec['family']=='train':
            delta=y-(p[0]+t[:,None,None]*v[0]);initial_lag=-delta[0,:,0]
            record.update(max_axial_drift=float(np.abs(delta[:,:,0]+initial_lag).max()),
                          transverse_max_by_member=np.linalg.norm(delta[:,:,1:],axis=-1).max(axis=0).tolist())
        np.savez_compressed(str(out)+'.npz',t=t,x=y,v=w)
    except (subprocess.TimeoutExpired,RuntimeError,ValueError) as e:
        record={'spec':spec,'status':'error','reason':str(e)[:600],'wall_s':time.perf_counter()-start}
    summary.write_text(json.dumps(record,indent=2)+'\n')
    return record


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    select=p.add_mutually_exclusive_group()
    select.add_argument('--specs',type=Path)
    select.add_argument('--cohort',choices=['base','refinement','common-drift','long-common-drift'])
    p.add_argument('--workers',type=int,default=3)
    p.add_argument('--out-directory',type=Path,default=OUT)
    p.add_argument('--binary',type=Path,default=BIN)
    a=p.parse_args();a.out_directory.mkdir(parents=True,exist_ok=True)
    if a.controls:controls();return
    if a.cohort:
        groups=json.loads(Path(__file__).with_name('smooth-six-hour-cohorts.json').read_text())[a.cohort]
        specs=[dict(zip(group,values)) for group in groups for values in itertools.product(*group.values())]
    elif a.specs:
        specs=json.loads(a.specs.read_text())
    else:
        p.error('select --cohort or --specs')
    with concurrent.futures.ProcessPoolExecutor(max_workers=a.workers) as pool:
        futures={pool.submit(run,s,a.binary,a.out_directory):s for s in specs}
        pending=set(futures);done=0
        while pending:
            finished,pending=concurrent.futures.wait(pending,timeout=15,return_when=concurrent.futures.FIRST_COMPLETED)
            for f in finished:
                r=f.result();done+=1
                print(done,len(specs),key(r['spec']),r['status'],r.get('reached'),r.get('wall_s'),flush=True)
            if not finished:print('heartbeat',done,len(specs),len(pending),'pending',flush=True)


if __name__=='__main__': main()
