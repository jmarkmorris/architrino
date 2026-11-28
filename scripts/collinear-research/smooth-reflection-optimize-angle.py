"""Constrained local maximization of measured incoming inclination, followed by fresh long replay."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

def load(name):
    p=Path(__file__).with_name(name);s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
aim=load('smooth-reflection-incoming-aim.py');scan=aim.scan

def optimize(x,idx,a,guard):
    u0,H0=x['u'],x['H']
    T=a.window
    mode=5 if a.total_speed else 3
    min_speed='outStageNorm' if a.total_speed else 'outStageVx'
    t,g,r,p,b,L=aim.earlier(a.binary,u0,H0,x)
    seen={};direct=[]
    def evaluate(z):
        key=tuple(map(float,z))
        if key in seen:return seen[key]
        du,hfrac=z[5:];u=u0+.09*du;H=H0*math.exp(.15*hfrac)
        dp=.09*z[2];db=.04*z[3]
        d=g+1.8*z[0]+.90*t*dp
        rho=r+.75*z[1]+.90*t*db;newL=L*math.exp(.18*z[4])
        penalty=(-10,[-10]*4,None)
        if u<1.15 or H<1 or d<1 or rho<=.03 or rho>d:return penalty
        G=lambda d:1/math.hypot(1,d)
        f=lambda d:d/(1+d*d)**1.5
        Epair=G(H/(u-1))-G(H/(u+1))
        w=u-math.sqrt(-2*Epair)
        if w<=1.002 or f(H/(u-1))/(u-1)>=f(H/(u+1))/(u+1):return penalty
        q=scan.evaluate(a.binary,u,H,T,a.step,[(t,d,rho,p+dp,b+db,newL/rho)],mode=mode)[0]
        if q['inFlag'] or q['outFlag']:
            score=scan.angle(q) if q['inVx']>0 else 0
            constraints=[-1-0.003*(T-abs(q['inT'])),-1-0.003*(T-q['outT']),-.3,-.3]
        else:
            score=scan.angle(q);q['angle']=score;q['L']=newL
            e=q['outE']
            vmax=math.sqrt(max(0,2*e+1/(w*newL)**2))
            constraints=[(-a.energy_cut-e)*80,
                         (q[min_speed]-1.0005)*30,
                         (min(q['inStageJac'],q['outStageJac'])-.02)*3,
                         ((w-1-vmax-.001)*12 if guard else (.45+q['inE']))]
            if np.isfinite(score) and min(constraints)>=0:direct.append(q)
        if not np.isfinite(score) or not all(np.isfinite(constraints)):return penalty
        result=(score,constraints,q);seen[key]=result;return result
    obj=lambda v:-evaluate(v)[0]
    c=lambda v:np.array(evaluate(v)[1])
    if a.slsqp:
        minimize(obj,np.zeros(7),method='SLSQP',bounds=[(-a.radius,a.radius)]*7,constraints=[dict(type='ineq',fun=c)],options=dict(eps=.0002,ftol=1.e-7,maxiter=a.iters))
    else:
        minimize(obj,np.zeros(7),method='COBYLA',bounds=[(-2.5,2.5)]*7,constraints=[dict(type='ineq',fun=c)],options=dict(rhobeg=a.radius,tol=.00015,maxiter=a.iters,catol=.0002))
    best=sorted(direct,key=lambda v:-v['angle'])
    verified=[]
    for q in best[::max(1,len(best)//10)][:10]:
        long=scan.evaluate(a.binary,q['u'],q['H'],16384,.03125,[scan.serialize(q)],mode=mode)[0]
        long['angle']=scan.angle(long);long['L']=q['L'];verified.append(long)
    record=dict(guard=guard,window=T,speed_mode=mode,attempts=len(seen),feasible=len(direct),first=best[:2],replays=verified)
    with (a.out/f'local-{idx}.json').open('x') as f:json.dump(record,f)
    print(idx,guard,len(seen),len(direct),max([q['angle'] for q in verified if q['outFlag']==q['inFlag']==0] or [0]),flush=True)
    return record

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path);p.add_argument('--source',type=Path);p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=4);p.add_argument('--iters',type=int,default=300);p.add_argument('--window',type=int,default=768);p.add_argument('--total-speed',action='store_true');p.add_argument('--replay-source',action='store_true');p.add_argument('--energy-cut',type=float,default=.0007);p.add_argument('--radius',type=float,default=.3);p.add_argument('--step',type=float,default=.125);p.add_argument('--slsqp',action='store_true');p.add_argument('--min-seed-angle',type=float,default=4.45);a=p.parse_args()
    if a.controls:
        scan.controls(a)
        z=minimize(lambda x:-x[0],[0.,0.],method='COBYLA',constraints=[dict(type='ineq',fun=lambda x:1-x@x)],options=dict(tol=1e-7))
        assert abs(z.x[0]-1)<1e-5 and abs(z.x[1])<.001
        z=minimize(lambda x:-x[0],[0.,0.],method='SLSQP',constraints=[dict(type='ineq',fun=lambda x:1-x@x)],options=dict(ftol=1e-10))
        assert abs(z.x[0]-1)<1e-5 and abs(z.x[1])<.001
        print('Both optimizers recovered the constrained extremum on a unit circle.')
    else:
        src=json.loads(a.source.read_text());targets=[]
        for group in src:
            if not group:continue
            if a.replay_source:
                q=sorted((z for z in group['replays'] if z['inFlag']==z['outFlag']==0 and z['outE']<0),key=scan.angle,reverse=True)
                if q and q[0]['angle']>a.min_seed_angle:targets += [(z,False) for z in q[:3]]
                continue
            ss=[x for gen in group['rounds'] for x in gen['best']]
            if not ss:continue
            top=sorted(ss,key=scan.angle,reverse=True)
            targets += [(top[0],False),(top[0],True),(top[min(3,len(top)-1)],False)]
        with ThreadPoolExecutor(a.workers) as pool:records=list(pool.map(lambda z:optimize(z[1][0],z[0],a,z[1][1]),enumerate(targets)))
        with (a.out/'summary.json').open('x') as f:json.dump(records,f,indent=2)
