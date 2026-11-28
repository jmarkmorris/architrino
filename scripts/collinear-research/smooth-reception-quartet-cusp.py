"""Fold-pair mergers on smooth short-range spatial path histories."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from decimal import Decimal
from pathlib import Path
from fractions import Fraction as F
import json
import os
import runpy
import subprocess
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq, minimize_scalar

root=Path(__file__).resolve().parents[2]
ledger=runpy.run_path(str(root/'scripts/eom/smooth-quartet-miss-ledger.py'))


def sampled_trace(job):
    panel,out,mesh,eta,until=job
    angle=Decimal(eta)
    h=str(Decimal(1)/mesh)
    env=dict(os.environ,ARCHITRINO_SPATIAL_TRACE_CADENCE=h)
    cmd=[str(panel.resolve()),'--rest-four','2','.25',str(angle),'4.25',
         str(-3*angle/10),str(7*angle/10),'+--+',h,until,'10']
    with subprocess.Popen(cmd,env=env,stdout=subprocess.PIPE,text=True) as process,out.open('x') as fh:
        for index,line in enumerate(process.stdout):
            if index==0 or index%(mesh//256)==0 or 157*mesh//64<=index<=79*mesh//32 or 103*mesh//32<=index<=13*mesh//4:
                fh.write(line)
        if process.wait():raise RuntimeError(f'panel integration failed {out}')
    return str(out)


def emission_fold(spline,i,j,s,limit):
    tx=spline(s)[j]
    def chord(t):return spline(t)[i]-tx
    if chord(s)[0]*chord(limit)[0]>=0:return None
    cross=brentq(lambda t:chord(t)[0],s,limit,xtol=1e-15)
    def residual(t):return t-s-np.linalg.norm(chord(t))
    covered = min(cross, spline.x[-1])
    if residual(covered)<=0 or residual(cross)<=0:return None
    t=brentq(residual,s,cross,xtol=1e-15)
    if not s<t<=covered:
        raise ValueError('fitted causal reception outside the supplied history')
    n=chord(t)/(t-s);v=spline(s,1)[j];a=spline(s,2)[j]
    return t,np.dot(n,v)-1,2*(1-np.dot(v,v)+np.dot(chord(t),a)),2*(t-s)*(1-np.dot(n,spline(t,1)[i]))


def maximum(spline,i,j,sl,sr,limit):
    def rate(s):
        r=emission_fold(spline,i,j,s,limit)
        return r[1] if r is not None else -1
    search=minimize_scalar(lambda s:-rate(s),bounds=(sl,sr),method='bounded',options={'xatol':4e-15})
    s=search.x;t,val,gss,gt=emission_fold(spline,i,j,s,limit)
    folds=[]
    if val>1e-10:
        for x,y in ((sl,s),(s,sr)):
            if rate(x)*rate(y)>0:continue
            e=brentq(rate,x,y,xtol=1e-15);z=emission_fold(spline,i,j,e,limit)
            folds.append(dict(s=e,t=z[0],Gss=z[2],Gt=z[3]))
    chord=spline(t)[i]-spline(s)[j];vel=spline(s,1)[j];acc=spline(s,2)[j];jerk=spline(s,3)[j]
    gsss=2*(-3*np.dot(vel,acc)+np.dot(chord,jerk))
    return dict(max_source_jacobian=val,source_peak=s,receiver_peak=t,Gss=gss,Gsss=gsss,Gt=gt,folds=folds)


def cusp_control():
    # Exact triple root at s=0,t=1. The transmitter moves toward the
    # increasingly negative x receiver in the same convention as the quartet.
    w,a=5/4,45/64
    times=np.arange(-1.,2.1,.25)
    pos=np.zeros((len(times),2,3));v=np.zeros_like(pos)
    pos[:,1,0]=-w*times-a*times**2/2;v[:,1,0]=-w-a*times
    pos[:,0,0]=-.8+1.5*(times-1);pos[:,0,1]=.6;v[:,0,0]=1.5
    spline=CubicHermiteSpline(times,pos,v)
    t,j,gss,gt=emission_fold(spline,0,1,0,1.8)
    assert abs(t-1)<5e-15 and abs(j)<2e-14 and abs(gss)<2e-14 and abs(gt-4.4)<2e-14
    z=maximum(spline,0,1,-.1,.1,1.8)
    assert abs(z['source_peak'])<5e-7 and abs(z['max_source_jacobian'])<2e-13
    for offset,expected in ((-.01,1),(.01,-1)):
        new=pos.copy();new[:,0,1]+=offset
        a=maximum(CubicHermiteSpline(times,new,v),0,1,-.5,.3,1.8)
        assert np.sign(a['max_source_jacobian'])==expected
    print('Exact quadratic emitter triple root, receiver transversality and both caustic sides passed')


def survey(job):
    file,mesh,eta=job
    _,spline=ledger['knots'](file,eta,mesh//8)
    result=maximum(spline,2,3,2.4531,2.46395,2.475)
    return dict(mesh=mesh,eta=eta,**result)


def exact_rows(binary,scratch,division=0,powers=(12,18,24,30)):
    w,a=F(5,4),F(45,64)
    def state(s):
        return ((F(-4,5),F(3,5),F(0),-w*s-a*s*s/2,F(0),F(0)),
                (F(0),F(0),F(0),-w-a*s,F(0),F(0)))
    out=[]
    for sign,exp in [(sign,p) for p in powers for sign in (-1,1)]+[(0,0)]:
        dt=F(sign,2**exp);t=1+dt
        T=t+F(1,2)
        times=[F(k,division) for k in range(1,int(T*division)+1) if F(k,division)<T] if division else []
        knots=[(time,*state(time-F(1,2))) for time in [F(0),*times,T]]
        path=scratch/f'cubic-{sign}-{exp}.dat'
        if binary is None:
            with path.open('x') as data:
                for seg in ledger['shared']['segments'](knots,3):
                    print(' '.join(seg),file=data)
            continue
        try:
            rows=ledger['shared']['eom'](binary,path,knots,'+-')
            chosen=next(r for r in rows if r['target']==0 and r['source']==1)
            normal=np.array([.8,-.6,0.])
            center=np.mean(np.array(chosen['acceleration']),axis=1)
            scaled=np.dot(center,normal)*abs(float(dt))**(2/3)
            out.append(dict(delta=str(dt),row=chosen,scaled_coefficient=scaled))
        except RuntimeError as error:
            out.append(dict(delta=str(dt),failure=str(error)))
    return dict(exact_scaled_coefficient=float((2/float(a*w))**(1/3)/(3*2*np.sqrt(2))),records=out)


def exact_fold_files(scratch):
    # This complete history has an affine superwake emitter at the fold.
    # Its quadratic launch from rest also produces one older ordinary ray.
    w = F(5, 4)
    def state(s):
        if s <= -1:
            x, v = 3*w/4, 0
        elif s < -F(1, 2):
            x, v = 3*w/4-w*(s+1)**2, -2*w*(s+1)
        else:
            x, v = -w*s, -w
        return ((F(-4,5),F(3,5),F(0),x,F(0),F(0)),(F(0),F(0),F(0),v,F(0),F(0)))
    for sign in (-1,0,1):
        t = 1+F(sign,2**24)
        knots = [(s+1,*state(s)) for s in (-F(1),-F(1,2),t)]
        path = scratch/f'exact-fold-{sign}.dat'
        with path.open('x') as handle:
            for segment in ledger['shared']['segments'](knots,3):
                print(' '.join(segment),file=handle)


def fitted_rows(job):
    path,mesh,eta,binary,scratch=job
    history,spline=ledger['knots'](path,eta,mesh//8)
    geom=maximum(spline,2,3,2.4531,2.46395,2.475)
    centers=sorted(f['t'] for f in geom['folds'])
    if len(centers)==2:
        first,last=centers;step=last-first
        points=[first-step/3,(first+last)/2,last+step/3]
    elif not centers:
        first=geom['receiver_peak'];points=[first-1e-7,first,first+1e-7]
    else:
        raise RuntimeError('incomplete fold-pair geometry')
    checks=[]
    for k,time in enumerate(points):
        T=F(round(time*2**44),2**44)
        try:
            rows=ledger['shared']['eom'](binary,scratch/f'mesh-{mesh}-{eta}-{k}.dat',ledger['cut'](history,T),'+--+')
            target=next(x for x in rows if x['target']==2 and x['source']==3)
            checks.append(dict(time=float(T),directed=target,total=sum(x['count'] for x in rows)))
        except RuntimeError as e:
            checks.append(dict(time=float(T),failure=str(e)))
    return dict(mesh=mesh,eta=eta,geometry=geom,checks=checks)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--fold-files',action='store_true')
    p.add_argument('--prepare',action='store_true');p.add_argument('--panel',type=Path)
    p.add_argument('--prescribed-files',action='store_true');p.add_argument('--powers',nargs='+',type=int,default=[12,18,24,30])
    p.add_argument('--folder',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--mesh',type=int,default=32768);p.add_argument('--etas',nargs='+')
    p.add_argument('--fitted-eom',type=Path);p.add_argument('--cusp-eom',type=Path);p.add_argument('--division',type=int,default=0);p.add_argument('--scratch',type=Path);
    p.add_argument('--workers',type=int,default=4);p.add_argument('--until',default='2.46875')
    a=p.parse_args()
    if a.controls:cusp_control()
    elif a.fold_files:
        a.scratch.mkdir(parents=True,exist_ok=True);exact_fold_files(a.scratch)
    elif a.cusp_eom or a.prescribed_files:
        a.scratch.mkdir(parents=True,exist_ok=True)
        result=exact_rows(a.cusp_eom,a.scratch,a.division,a.powers)
        if a.out:
            with a.out.open('x') as out:print(json.dumps(result,indent=2),file=out)
    else:
        jobs=[(a.folder/f'quartet-cusp-{a.mesh}-{eta}.csv',a.mesh,eta) for eta in a.etas]
        if a.fitted_eom:
            a.scratch.mkdir(parents=True,exist_ok=True)
            with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
                for rec in pool.map(fitted_rows,[(*job,a.fitted_eom,a.scratch) for job in jobs]):
                    print(json.dumps(rec),file=out,flush=True)
        elif a.prepare:
            with ProcessPoolExecutor(a.workers) as pool:
                for f in pool.map(sampled_trace,[(a.panel,*job,a.until) for job in jobs]):print(f,flush=True)
        else:
            with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
                for rec in pool.map(survey,jobs):
                    print(json.dumps(rec),file=out,flush=True)
                    print(rec['eta'],rec['max_source_jacobian'],len(rec['folds']),flush=True)
