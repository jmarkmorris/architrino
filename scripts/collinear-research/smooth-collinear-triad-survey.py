"""Scan contact positions and velocities for an ordinary all-superwake capture."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import csv
import subprocess
import numpy as np


def inputs():
    designs=[]
    for U,D in product([2,2.5,3,4,6],[.5,1,2,3,4,6,8,12,20,32]):
        depth=(1+(D/(U+1))**2)**-.5-(1+(D/(U-1))**2)**-.5
        for frac,C in product([-.9,-.5,0,.3,.6,.85,.97,.995],np.arange(-1,1.01,.125)):
            B=float(frac*np.sqrt(2*depth))
            if abs(B)<U-1.02 and C<B-.015 and U+C>1.04:
                designs.append((U,D,B,C))
    return designs


def batch(params):
    runs,binary,end,step=params
    lines=''.join(f'{U} {D} {B} {C} {end} {step}\n' for U,D,B,C in runs)
    result=subprocess.run([binary],input=lines,text=True,capture_output=True,check=True)
    return list(csv.reader(result.stdout.splitlines()))


def candidates(rows):
    for r in rows:
        U,D,B,C,passed1,t1,midD,midp,backD,backp,passed2,t2,BD,Bp,CD,Cp=map(float,r)
        if passed1 and passed2 and midp>.03 and backp>midp+.015 and Cp>.035 and min(midD,backD-midD,CD-BD)>15:
            yield r


def control():
    assert len(list(candidates([[3,2,.2,0,1,256,34,.18,80,.42,1,256,2,.1,88,.3]])))==1
    assert not list(candidates([[3,2,.2,0,1,256,34,.18,80,.1,1,256,2,.1,88,.3]]))
    print("Two constructed ordering/velocity outcomes pass and fail as prescribed.")


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path)
    p.add_argument('--end',type=float,default=192);p.add_argument('--step',type=float,default=.125)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:control()
    else:
        targets=inputs();chunks=[targets[i:i+100] for i in range(0,len(targets),100)]
        with ThreadPoolExecutor(a.workers) as ex,a.out.open('x') as f:
            for i,records in enumerate(ex.map(batch,[(c,a.binary.resolve(),a.end,a.step) for c in chunks])):
                csv.writer(f).writerows(records);f.flush()
                print((i+1)*100,'/',len(targets),'hits',len(list(candidates(records))),flush=True)
