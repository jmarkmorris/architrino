"""Free planar releases from affine prepared pasts. Track actual Euclidean separation."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import subprocess
import time

import numpy as np


def metrics(data):
    t,x,y,vx,vy,xx,yy,vxx,vyy,d,dp,it=data.T
    turns=np.flatnonzero(dp[:-1]*dp[1:]<0)
    late=t>=max(15.,t[-1]/2)
    if not np.any(late):late=np.ones(len(t),bool)
    minima=[float(d[k]) for k in turns if dp[k]<0 and late[k]]
    maxima=[float(d[k]) for k in turns if dp[k]>0 and late[k]]
    return dict(t=float(t[-1]),v0=[float(vx[-1]),float(vy[-1])],v1=[float(vxx[-1]),float(vyy[-1])],
                end_gap=float(d[-1]),end_rate=float(dp[-1]),turns=len(turns),late_minima=minima[-4:],
                late_maxima=maxima[-4:],late_min=float(min(d[late])),late_max=float(max(d[late])),
                lateral_span=float(np.ptp((y-yy)[late])),largest_iteration=int(max(it)))


def controls():
    t=np.linspace(0,40,401)+.013;d=3+np.sin(t);dp=np.cos(t);zeros=t*0
    a=np.c_[t,d,zeros,dp,zeros,zeros,zeros,zeros,zeros,d,dp,zeros]
    r=metrics(a)
    assert r['turns']==13 and 1.99<r['late_min']<2.01 and 3.99<r['late_max']<4.01
    print('Known oscillation duration, extrema and turning count passed')


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path);p.add_argument('--binary',type=Path)
    p.add_argument('--controls',action='store_true');p.add_argument('--workers',type=int,default=4)
    p.add_argument('--impacts',nargs='+',type=float);p.add_argument('--transverse-speeds',nargs='+',type=float,default=[0.])
    p.add_argument('--mesh',nargs='+',type=int);p.add_argument('--horizon',type=float,default=320)
    p.add_argument('--gap',type=float,default=6);p.add_argument('--drift',type=float,default=.995)
    p.add_argument('--quadrature',type=int,default=8)
    a=p.parse_args()
    if a.controls:controls();return
    jobs=[(b,s,n) for n in a.mesh for b in a.impacts for s in a.transverse_speeds]
    def run(job):
        b,s,n=job
        path=a.out.parent/(a.out.stem+f'-b{b:g}-s{s:g}-h{n}.csv')
        with path.open('x') as f:
            proc=subprocess.run([str(a.binary),str(a.gap),str(a.drift),str(b),'0',str(s),
                                 str(1/n),str(a.horizon),str(a.quadrature)],stdout=f,stderr=subprocess.PIPE,text=True)
        data=np.loadtxt(path,delimiter=',',skiprows=1,ndmin=2)
        result=metrics(data) if len(data) else {}
        return dict(impact=b,transverse_speed=s,mesh=n,horizon=a.horizon,gap=a.gap,drift=a.drift,
                    status=proc.returncode,message=proc.stderr.strip(),**result)
    start=time.monotonic()
    with ThreadPoolExecutor(a.workers) as pool,a.out.open('x') as out:
        for i,r in enumerate(pool.map(run,jobs),1):
            print(json.dumps(r),file=out,flush=True)
            print(i,len(jobs),r['status'],round(time.monotonic()-start,1),flush=True)


if __name__=='__main__':main()
