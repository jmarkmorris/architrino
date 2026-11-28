"""Batch free-line sharp-root research runs. Linear affine histories extend through all past time."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from io import StringIO
import json
from pathlib import Path
import subprocess
import time

import numpy as np
from scipy.signal import find_peaks


def obs(t, x, v):
    span=np.ptp(x,axis=1)
    center=np.mean(x,axis=1)
    minimum, maximum=float(span.min()),float(span.max())
    peaks=find_peaks(span,prominence=1e-8)[0]
    late=peaks[peaks>=len(t)//2]
    last=t>=max(t[-1]-12,t[-1]*.75)
    return dict(end=float(t[-1]),mindiameter=minimum,maxdiameter=maximum,finaldiameter=float(span[-1]),
                center_range=float(np.ptp(center)),mean_final_v=float(np.mean(v[-1])),
                peak_speed=float(abs(v).max()),terminal_internal_speed=float(np.max(abs(v[-1]-np.mean(v[-1])))),
                terminal_diameter_range=float(np.ptp(span[last])),npeaks=int(len(peaks)),
                late_peak_span=np.round(span[late[-5:]],10).tolist(),
                late_peak_t=np.round(t[late[-5:]],8).tolist())


def run(job,binary,dt,end,save):
    key,q,x,v=job
    encode=lambda a:','.join(format(u,'.17g') for u in a)
    output=subprocess.run([str(binary.resolve()),encode(q),encode(x),encode(v),str(dt),str(end),
                           str(max(1,round(.05/dt)))],capture_output=True,text=True,check=True)
    data=np.loadtxt(StringIO(output.stdout),delimiter=',',skiprows=1,ndmin=2)
    if key in save[1]:
        (save[0]/(key+'.csv')).write_text(output.stdout)
    record=dict(key=key,q=[int(a) for a in q],x=[float(a) for a in x],v=[float(a) for a in v],
                dt=dt,requested_end=end,stop=output.stderr.strip().split()[0])
    return record|obs(data[:,0],data[:,1::2],data[:,2::2])


def jobs(mode,number,seed):
    rng=np.random.default_rng(seed)
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    for k in range(number):
        if mode=='mirror3':
            e=0 if number==1 else k/(number-1)
            amp=.005*(6000**e) if k%2 else (.025+3.4*e)
            speed=0 if k%3 else .82*np.sin(k)
            yield f'mirror3-{k}',[1,-1,1],np.array([-amp,0,amp]),np.array([-speed,0,speed])
        if mode=='pair':
            separation=rng.uniform(.015,4.)
            drift=rng.uniform(-.8,.8)
            diff=rng.uniform(-.98+abs(drift),.98-abs(drift))
            yield f'pair-{k}',[1,-1],[-separation/2,separation/2],[drift-diff,drift+diff]
        if mode=='triple':
            amp=np.exp(rng.uniform(np.log(1e-5),np.log(2.)))
            x=np.array([-r,0,r])+amp*rng.normal(size=3)
            v=np.clip(amp*rng.normal(size=3)+rng.uniform(-.4,.4),-.97,.97)
            yield f'triple-{k}',[1,-1,1],x,v


def controls():
    t=np.linspace(0,10,101)
    osc=np.sin(2*np.pi*t/2)
    x=np.column_stack((-2-osc,2+osc))
    v=np.column_stack((-np.pi*np.cos(np.pi*t),np.pi*np.cos(np.pi*t)))
    d=obs(t,x,v)
    assert d['npeaks']==5 and abs(d['maxdiameter']-6)<1e-12 and abs(d['mindiameter']-2)<1e-12
    assert d['late_peak_t'][-1]==8.5 and d['center_range']==0
    print('Known five peaks, last maximum time, diameter extrema and fixed midpoint passed')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--controls',action='store_true')
    ap.add_argument('--binary',type=Path)
    ap.add_argument('--out',type=Path)
    ap.add_argument('--n',type=int,default=128)
    ap.add_argument('--dt',type=float,default=1/128)
    ap.add_argument('--end',type=float,default=144)
    ap.add_argument('--workers',type=int,default=4)
    ap.add_argument('--mode',choices=['mirror3','triple','pair'])
    ap.add_argument('--seed',type=int,default=1123)
    ap.add_argument('--save',nargs='*',default=[])
    args=ap.parse_args()
    if args.controls:
        controls()
        return
    args.out.parent.mkdir(parents=True,exist_ok=True)
    start=time.monotonic()
    targets=jobs(args.mode,args.n,args.seed)
    evaluate=partial(run,binary=args.binary,dt=args.dt,end=args.end,save=(args.out.parent,args.save))
    with args.out.open('x') as stream, ThreadPoolExecutor(max_workers=args.workers) as pool:
        for i,record in enumerate(pool.map(evaluate,targets),1):
            print(json.dumps(record,separators=(',',':')),file=stream,flush=True)
            if i%100==0 or i==args.n:
                print(f'{i} / {args.n} after {time.monotonic()-start:.1f} s',flush=True)


if __name__=='__main__':
    main()
