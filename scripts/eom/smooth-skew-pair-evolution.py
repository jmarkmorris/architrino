"""Replay a free two-member release with the official smooth-short-range/v1 EOM service."""
import argparse
import json
import math
from decimal import Decimal, localcontext
from pathlib import Path
import subprocess
import time

import numpy as np


def dec(value):
    return Decimal(str(value))


def preparation(X, V, depth, last_span=None):
    # Prescribe the full affine law. The finite service input retains enough
    # of it for the specific requested time window, checked separately.
    with localcontext() as ctx:
        ctx.prec=160
        paths=[]
        for i,(point,speed) in enumerate(zip(X,V)):
            knots=[-dec(depth),Decimal(0)]
            if last_span is not None:
                assert 0 < dec(last_span) < dec(depth)
                knots.insert(1,-dec(last_span))
            segments=[]
            for start,end in zip(knots,knots[1:]):
                coef=[[str(dec(x)+start*dec(v)),str(dec(v)),'0','0'] for x,v in zip(point,speed)]
                segments.append(dict(start=str(start),end=str(end),coefficients=coef,
                                     positionErrors=['0']*3,velocityErrors=['0']*3))
            paths.append(dict(pathId=str(i),charge=['1','-1'][i],history=dict(kind='cubic',segments=segments)))
        return paths


def run(binary,X,V,depth,h,T,name,last_span=None):
    request=dict(schema='eom_evolution_request/v2',runId=name,
                 model=dict(compositionId='smooth-short-range/v1',constraint='none',speedDomain='unrestricted',
                            boundaryPolicy='none',fieldSpeed='1',coupling='1'),
                 interval=dict(start='0',end=str(T)),numerics=dict(errorBoundChecking='none',initialStep=str(h),
                            maximumStep=str(h),minimumStep=str(h),maxStepAttempts=10000),
                 paths=preparation(X,V,depth,last_span))
    began=time.perf_counter()
    proc=subprocess.run([binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=request)),
                        capture_output=True,text=True)
    if proc.returncode:
        raise RuntimeError(proc.stderr)
    answer=json.loads(proc.stdout)
    return request,answer,time.perf_counter()-began


def trajectory(answer,X,V):
    if 'publishedExtensions' not in answer:
        raise ValueError(str(answer)[:1000])
    paths=sorted(answer['publishedExtensions'],key=lambda p:p['pathId'])
    if not paths or not paths[0]['segments']:
        return np.zeros((0,13))
    pts=[[0.,*np.ravel(X[0]),*np.ravel(V[0]),*np.ravel(X[1]),*np.ravel(V[1])]]
    count=len(paths[0]['segments'])
    for k in range(count):
        row=[]
        for path in paths:
            seg=path['segments'][k];a,b=map(Decimal,[seg['start'],seg['end']]);dt=float(b-a)
            coeff=np.array(seg['coefficients'],dtype=float)
            pos=coeff[:,0]+dt*(coeff[:,1]+dt*(coeff[:,2]+dt*coeff[:,3]))
            vel=coeff[:,1]+dt*(2*coeff[:,2]+dt*3*coeff[:,3])
            row.extend([*pos,*vel])
        pts.append([float(b),*row])
    return np.array(pts,dtype=float)


def exact_affine_roots(q,v):
    # Positive ages of |q+v*d|=d for zero-error globally affine paths.
    roots=np.roots([np.dot(v,v)-1,2*np.dot(q,v),np.dot(q,q)])
    return sorted(float(d.real) for d in roots if abs(d.imag)<1e-11 and d.real>1e-14)


def exact_start(X,V):
    X,V=np.array(X),np.array(V)
    result=np.zeros((2,3));counts=np.zeros((2,2),dtype=int)
    for i in range(2):
        for j in range(2):
            if j==i:continue
            q=X[i]-X[j]
            for d in exact_affine_roots(q,V[j]):
                r=q+d*V[j];J=abs(1-np.dot(r,V[j])/d)
                result[i]-=r/(1+d*d)**1.5/J;counts[i,j]+=1
    return result,counts


def controls(binary):
    X=[[-1,0,0],[1,0,0]];V=[[0,0,0],[0,0,0]]
    a,C=exact_start(X,V);signed=2/(5*math.sqrt(5))
    assert np.max(abs(a-[[signed,0,0],[-signed,0,0]]))<1e-14 and C.sum()==2
    X2=[[0,0,0],[-3,0,0]];V2=[[2,0,0],[2,0,0]]
    b,C=exact_start(X2,V2)
    assert np.array_equal(C,[[0,0],[2,0]]) and abs(b[1,0]-(1/(3*2**1.5)-3/10**1.5))<1e-14
    split=preparation(X2,V2,8192,'0.0625')
    for i,path in enumerate(split):
        first,last=path['history']['segments']
        for a,b,x in zip(first['coefficients'],last['coefficients'],X2[i]):
            assert dec(a[0])+(dec(first['end'])-dec(first['start']))*dec(a[1])==dec(b[0])
            assert dec(b[0])-dec(last['start'])*dec(b[1])==dec(x)
    for X,V in [(X,V),(X2,V2)]:
        req,ans,_=run(binary,X,V,16,'.0009765625','.001953125','skew-known')
        if ans.get('status')!='completed': raise ValueError(str(ans)[:900])
        expected,_=exact_start(X,V)
        measured=np.array([[2*float(c[2]) for c in p['segments'][0]['coefficients']] for p in sorted(ans['publishedExtensions'],key=lambda p:p['pathId'])])
        assert np.max(abs(measured-expected))<1e-8
        states=trajectory(ans,X,V)
        assert len(states)==3 and states[-1,0]==1/512
    print('Stationary signed roots/accelerations, exact superwake two-ray row, complete empty reverse and parsed two-step trajectories passed')


def persist(binary,case,depth,h,T,out,last_span=None):
    X=case['X'] if 'X' in case else [[0,0,0],[case['D'],0,0]];V=[case['v0'],case['v1']]
    request,answer,elapsed=run(binary,X,V,depth,h,T,case['id'],last_span)
    data=trajectory(answer,X,V) if 'publishedExtensions' in answer else np.empty((0,13))
    out.mkdir(parents=True,exist_ok=True)
    key=case['id'];meta=dict(name=key,request=request,status=answer.get('status','rejected'),halt=answer.get('halt'),error=answer.get('error'),code=answer.get('code'),
                               evidence=answer.get('evidence'),acceptedCoverage=answer.get('acceptedCoverage'),
                               elapsed=elapsed,steps=max(len(data)-1,0),resolution='ordinary point, error bound checking None')
    if len(data)>1:
        expected,C=exact_start(X,V);meta['exact_initial_root_counts']=C.tolist()
        initial=np.array([[2*float(c[2]) for c in p['segments'][0]['coefficients']] for p in sorted(answer['publishedExtensions'],key=lambda p:p['pathId'])])
        meta['initial_acceleration_max_error']=float(np.max(abs(initial-expected)))
        np.savetxt(out/(key+'.csv'),data,delimiter=',',header='t,x0,y0,z0,vx0,vy0,vz0,x1,y1,z1,vx1,vy1,vz1',comments='',fmt='%.17g')
    with (out/(key+'.json')).open('x') as file:json.dump(meta,file,indent=2)
    print(key,meta['status'],meta['acceptedCoverage'],len(data),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--binary',type=Path,required=True)
    p.add_argument('--controls',action='store_true');p.add_argument('--cases',type=Path)
    p.add_argument('--depth',default='64');p.add_argument('--h',default='0.015625');p.add_argument('--T',default='8')
    p.add_argument('--last-span');p.add_argument('--out',type=Path);args=p.parse_args()
    if args.controls:controls(args.binary)
    else:
        for item in map(json.loads,args.cases.read_text().splitlines()):persist(args.binary,item,args.depth,args.h,args.T,args.out,args.last_span)
