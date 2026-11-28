"""Search for a separated oscillating pair formed by a freely released stationary triple."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from io import StringIO
import itertools
import json
import os
from pathlib import Path
import subprocess
import time

import numpy as np
from scipy.stats import qmc


def candidates(data,signs):
    t=data[:,0]
    x=[data[:,cols] for cols in ([1,2],[5,6],[12,13])]
    v=[data[:,cols] for cols in ([3,4],[7,8],[14,15])]
    ilate=t>=t[-1]/2
    maxwidth=max(np.max(np.linalg.norm(a-b,axis=1)[ilate]) for a,b in itertools.combinations(x,2))
    pair=[]
    for i,j in itertools.combinations(range(3),2):
        if signs[i]==signs[j]:continue
        k=3-i-j
        r=x[j]-x[i];dv=v[j]-v[i];length=np.linalg.norm(r,axis=1)
        product=np.sum(r*dv,axis=1)
        turns=int(np.sum((product[1:]*product[:-1]<0)&ilate[1:]))
        stats=[]
        for leader,trailer in [(i,j),(j,i)]:
            u=v[leader][-1];U=np.linalg.norm(u)
            if U<=1.001:continue
            e=u/U
            loc=x[trailer][-1]-x[leader][-1];speed=v[trailer][-1]-u
            D=-loc@e;A=U*U-1
            if D<=0:continue
            h2=D*D-A*np.sum((loc+D*e)**2)
            if h2<=0:continue
            h=np.sqrt(h2);ds=loc@loc/(U*D+h);dl=(U*D+h)/A
            potential=1/np.hypot(1,dl)-1/np.hypot(1,ds)
            energy=speed@speed/2+potential
            margin=min(v[i][-1]@e,v[j][-1]@e)-1
            stats.append(dict(leader=leader,U=float(U),energy=float(energy),margin=float(margin)))
        third=np.minimum(np.linalg.norm(x[k]-x[i],axis=1),np.linalg.norm(x[k]-x[j],axis=1))
        pair.append(dict(i=i,j=j,late_gap=[float(min(length[ilate])),float(max(length[ilate]))],turns=turns,
              other_distance=float(third[-1]),initial_other_distance=float(third[0]),outgoing=stats))
    return dict(t=float(t[-1]),max_late_diameter=float(maxwidth),pair=pair)


def run(job,args):
    a,b,angle,signs=job
    p=subprocess.run([str(args.binary),'--rest-three',str(a),str(b),str(angle),signs,str(1/args.mesh),
          str(args.horizon),'8'],capture_output=True,text=True,
          env=dict(os.environ,ARCHITRINO_SPATIAL_TRACE_CADENCE=str(min(.125,args.horizon/128))))
    if getattr(args,'save',False):
        stem='-'.join([f'{float(a):.8g}',f'{float(b):.8g}',f'{float(angle):.6g}',signs])
        dest=args.out.parent/(args.out.stem+'-'+stem+'.csv')
        with dest.open('x') as out:out.write(p.stdout)
    r=dict(pars=job,status=p.returncode,message=p.stderr.strip(),mesh=args.mesh,horizon=args.horizon)
    if p.stdout.count('\n')>1:
        d=np.loadtxt(StringIO(p.stdout),delimiter=',',skiprows=1,ndmin=2)
        r.update(candidates(d,signs))
    return r


def controls(binary):
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    class Settings:
        mesh=128;horizon=2
    args=Settings();args.binary=binary
    a=run([r,r,0.,'+-+'],args)
    assert a['status']==0 and abs(a['max_late_diameter']-2*r)<3e-11
    for row in a['pair']:assert max(abs(np.array(row['late_gap'])-r))<3e-11 and not row['outgoing']
    # Same all-rest equilateral triangle of like signs: field goes outwards at each vertex.
    a=run([1.,1.,2*np.pi/3,'+++'],args);assert a['max_late_diameter']>1.5
    print('Exact stationary mirror triple and freely expanding like-sign triangle passed')


def bent_cases(path):
    selected = {(3/16, 23/4, '++-'), (.09195780128646161, 3.4460109396822873, '+-+')}
    for line in path.read_text().splitlines():
        r = json.loads(line)
        a,b,angle,signs = r['pars']
        if r['status'] or angle != 0:
            continue
        for pair in r['pair']:
            if pair['turns'] >= 3 and any(t['energy'] < 0 and t['margin'] > .01 for t in pair['outgoing']):
                selected.add((a,b,signs))
    return [[a,b,angle,signs] for a,b,signs in sorted(selected)
            for angle in [0., *(2.**-j for j in range(14,0,-1))]]


def main():
    p=argparse.ArgumentParser();p.add_argument('--binary',required=True,type=Path);p.add_argument('--controls',action='store_true')
    p.add_argument('--out',type=Path);p.add_argument('--mesh',type=int,default=96);p.add_argument('--horizon',type=float,default=128)
    p.add_argument('--workers',type=int,default=6);p.add_argument('--log-samples',type=int,default=10)
    p.add_argument('--cases',type=Path);p.add_argument('--save',action='store_true');p.add_argument('--repeat',type=Path);p.add_argument('--top',type=int,default=60)
    p.add_argument('--bend',type=Path,help='Bend each of the initially collinear captures in a completed survey.')
    a=p.parse_args()
    if a.controls:controls(a.binary);return
    if a.cases:
        jobs=json.loads(a.cases.read_text())
    elif a.bend:
        jobs=bent_cases(a.bend)
    elif a.repeat:
        old=list(map(json.loads,a.repeat.read_text().splitlines()))
        ranked=[]
        for r in old:
            if r['status']:continue
            for pair in r.get('pair',[]):
                for tail in pair['outgoing']:
                    if tail['energy']<0 and tail['margin']>.01:
                        ranked.append((pair['turns'],pair['other_distance']/pair['late_gap'][1],r['pars']))
        jobs=[];seen=set()
        for _,_,pars in sorted(ranked,reverse=True):
            if tuple(pars) not in seen:jobs.append(pars);seen.add(tuple(pars))
            if len(jobs)>=a.top:break
    else:
        unit=qmc.Sobol(3,scramble=True,seed=911120).random_base2(a.log_samples)
        jobs=[[.08*400**x,.08*400**y,angle,signs] for x,y,ang in unit
              for angle in [0.,np.pi*ang] for signs in ['+-+','++-']]
    start=time.monotonic()
    with ThreadPoolExecutor(a.workers) as pool,a.out.open('x') as out:
        for i,r in enumerate(pool.map(lambda j:run(j,a),jobs),1):
            print(json.dumps(r),file=out,flush=True)
            if i%40==0 or i==len(jobs):print(i,len(jobs),round(time.monotonic()-start,1),flush=True)


if __name__=='__main__':main()
