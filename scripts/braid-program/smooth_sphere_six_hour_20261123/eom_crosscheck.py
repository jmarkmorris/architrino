"""Matched independent integration, launch acceleration, radial curvature and refinement."""
import argparse
import concurrent.futures
import itertools
import json
import numpy as np
from prepare import DATA,draw
from research import integrate
from eom_runs import run


def compare(job):
    k,r,w,seed,m,t,h=job
    x0,v0,q=draw(k,r,w,seed)
    dt=h/8
    ta,xa,va,net,sup,info=integrate(x0,v0,q,r,m,dt,t,stride=8)
    e,x,v,aa,cost=run(k,r,w,seed,m,t,h,phase_step=.04)
    diag=e['surfaceDiagnostics']
    if m:
        # A cubic produced by the constrained EOM step interpolates the projected endpoint, so
        # its initial second derivative need not equal the previous direct reception calculation.
        initial=np.array([p['netInteraction'] for p in diag[:6]],float).mean(axis=-1)
        support=np.array([p['support'] for p in diag[:6]],float).mean(axis=-1)
    else:
        initial=aa[0]
        support=np.zeros_like(initial)
    n=min(len(x),len(xa))
    return dict(kind=k,radius=r,speed=w,seed=seed,surface=m,T=t,h=h,eom_status=e['status'],eom_halt=e['halt']['code'],
                analytic_stop=info['status'],matched_until=float(ta[n-1]),
                initial_field=float(np.max(abs(initial-net[0]))),initial_support=float(np.max(abs(support-sup[0]))),
                max_position_per_radius=float(np.max(np.linalg.norm(x[:n]-xa[:n],axis=-1))/r),
                max_velocity=float(np.max(np.linalg.norm(v[:n]-va[:n],axis=-1))),
                max_analytic_root_error=info['max_root_residual'])


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',default='eom-crosschecks.json')
    out=DATA/parser.parse_args().output
    cases=[(k,r,w,17002,m,t,h) for k,r,w,t,m,h in itertools.product(
        ['random','close','octa'],[.1,1.2,12.],[.08,.6],[1.],[False,True],[.04,.02,.01,.005])]
    with concurrent.futures.ProcessPoolExecutor(2) as pool:
        rows=[]
        for i,r in enumerate(pool.map(compare,cases),1):
            rows.append(r)
            if i%30==0:print(i,len(cases),flush=True)
    out.write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
