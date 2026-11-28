"""Bracket the two young rays born during a spatial miss of the stationary quartet."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from fractions import Fraction as F
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq, root

shared = runpy.run_path(str(Path(__file__).with_name('smooth-four-causal-ledger.py')))


def contact(spline, i, j, tlo, thi):
    def difference(t):
        state = spline(t)
        return state[i] - state[j]
    crossing = brentq(lambda t: difference(t)[0],tlo,thi,xtol=2e-15)
    b = np.linalg.norm(difference(crossing))
    v = spline(crossing,1)
    u, w = abs(v[i,0]), abs(v[j,0])
    if min(u,w)<=1 or b<=0:
        raise ValueError('opposing superwake miss required')
    seed = [np.sqrt(w*w-1)/(u+w),w/np.sqrt(w*w-1)]
    def residual(pair):
        tau,delta=pair
        t=crossing+b*tau
        s=t-b*delta
        chord=(spline(t)[i]-spline(s)[j])/b
        return [np.dot(chord,chord)-delta*delta,np.dot(chord,spline(s,1)[j])-delta]
    result = root(residual,seed)
    tau,delta=result.x
    if np.max(np.abs(residual(result.x))) > 5e-8 or min(tau,delta)<=0:
        raise ValueError(f'no resolved young fold: {result.message}, {residual(result.x)}')
    t=crossing+b*tau;s=t-b*delta;d=t-s
    chord=spline(t)[i]-spline(s)[j];vel=spline(s,1)[j]
    gss=2*(1-np.dot(vel,vel)+np.dot(chord,spline(s,2)[j]))
    gt=2*(d-np.dot(chord,spline(t,1)[i]))
    return dict(crossing=crossing,impact=float(b),t=t,s=s,age=d,Gss=gss,Gt=gt)


def knots(trace,tag,scale):
    angle={'a':'.001','b':'.0001'}.get(tag,tag)
    eta=F(angle)
    sites=shared['initial'](['2','.25',angle,'4.25',str(float(-3*eta/10)),str(float(7*eta/10))])
    history=[(F(0),sites,(F(0),)*12)]
    with trace.open() as fh:
        for row in csv.DictReader(fh):
            t=F(row['t']); densish=F(157,64)<=t<=F(79,32) or F(103,32)<=t<=F(13,4)
            divisor=scale if densish else 64
            if (t*divisor).denominator!=1:
                continue
            pos=tuple(F(row[dim+str(i)]) for i in range(4) for dim in 'xyz')
            vel=tuple(F(row['v'+dim+str(i)]) for i in range(4) for dim in 'xyz')
            history.append((t,pos,vel))
    arrays=[np.array([list(map(float,h[k])) for h in history]).reshape(-1,4,3) for k in (1,2)]
    return history,CubicHermiteSpline([float(h[0]) for h in history],*arrays)


def cut(history,T):
    keep=[row for row in history if row[0]<=T]
    if keep[-1][0]==T:return keep
    t0,x0,v0=keep[-1];t1,x1,v1=history[len(keep)]
    h=t1-t0;z=T-t0
    sec=[(b-a)/h for a,b in zip(x0,x1)]
    c=[(3*m-2*a-b)/h for m,a,b in zip(sec,v0,v1)]
    d=[(a+b-2*m)/(h*h) for m,a,b in zip(sec,v0,v1)]
    x=tuple(a+z*(v+z*(w+z*e)) for a,v,w,e in zip(x0,v0,c,d))
    v=tuple(a+z*(2*w+3*z*e) for a,w,e in zip(v0,c,d))
    return keep+[(T,x,v)]


def controls():
    u,w,b=1.5,1.25,3./256
    t=np.arange(-1.,1.001,.25);pos=np.zeros((len(t),2,3));vel=np.zeros_like(pos)
    pos[:,0,0]=u*t;pos[:,0,1]=b;pos[:,1,0]=-w*t
    vel[:,0,0]=u;vel[:,1,0]=-w
    g=contact(CubicHermiteSpline(t,pos,vel),0,1,-.25,.25)
    assert abs(g['t']-9/2816)<2e-14 and abs(g['age']-5/256)<2e-14
    assert abs(g['Gss']+1.125)<1e-12 and g['Gt']>0
    data=[(F(t),(F(t**3),),(F(3*t*t),)) for t in (0,1,2)]
    assert cut(data,F(3,8))[-1]==(F(3,8),(F(27,512),),(F(27,64),))
    print('Exact oblique affine fold, emission curvature and truncated cubic passed')


def probe(spec):
    binary,scratch,folder,mesh,tag,scale,i,j,window=spec
    history,spline=knots(folder/f'quartet-near-{mesh}-{tag}.csv',tag,scale)
    geom=contact(spline,i,j,*window)
    result=dict(mesh=mesh,tag=tag,emitter_grid=scale,receiver=i,transmitter=j,geometry=geom)
    quant=F(1,2**32);center=round(geom['t']/float(quant))*quant
    offset=F(1,2**24)
    observations=[]
    for label,T in [('before',center-offset),('after',center+offset)]:
        path=scratch/f'miss-{mesh}-{tag}-{scale}-{i}-{j}-{label}.dat'
        rows=shared['eom'](binary,path,cut(history,T),'+--+')
        wanted=next(row for row in rows if row['target']==i and row['source']==j)
        observations.append(dict(time=float(T),total=sum(r['count'] for r in rows),directed=wanted))
    result['observations']=observations
    result['change']=observations[1]['directed']['count']-observations[0]['directed']['count']
    return result


def report_probe(spec):
    try:
        return probe(spec)
    except (ArithmeticError, RuntimeError, ValueError) as error:
        _,_,_,mesh,tag,scale,i,j,_=spec
        return dict(mesh=mesh,tag=tag,emitter_grid=scale,receiver=i,transmitter=j,failure=str(error))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--binary',type=Path);parser.add_argument('--folder',type=Path)
    parser.add_argument('--scratch',type=Path);parser.add_argument('--output',type=Path)
    parser.add_argument('--workers',type=int,default=4);parser.add_argument('--late',action='store_true')
    opts=parser.parse_args()
    if opts.controls:controls()
    else:
        opts.scratch.mkdir(parents=True,exist_ok=True)
        jobs=[]
        for mesh,grid in [(32768,4096),(65536,8192)]:
            for tag in ('a','b'):
                # A large miss may cause the two neighboring young/old folds
                # to merge. The opposed outer encounter remains well away
                # from the adjacent fold and is the comparison for both sizes.
                cases=[(0,3,(3.22,3.24)),(3,0,(3.22,3.24))] if opts.late else [(2,3,(2.46,2.468)),(3,2,(2.46,2.468))]
                for i,j,window in cases:jobs.append((opts.binary,opts.scratch,opts.folder,mesh,tag,grid,i,j,window))
        with ProcessPoolExecutor(opts.workers) as pool,opts.output.open('x') as out:
            for job,result in zip(jobs,pool.map(report_probe,jobs)):
                print(json.dumps(result),file=out,flush=True)
                print(result['mesh'],result['tag'],result['receiver'],result['transmitter'],result.get('change',result.get('failure')),flush=True)
