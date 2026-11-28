"""Interval integral of each source's contribution to the squared-speed change."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import partial
import json
from pathlib import Path

from crossing_quartet_enclosure import Periodic, R


def box(i, count):
    return (R(i)/count).union(R(i+1)/count)


def controls():
    # dx/ds=2*pi*cos(2*pi*s), A=cos(2*pi*s): exact integral equals pi.
    n=1024
    integral=sum(2*R.pi()*(2*R.pi()*box(i,n)).cos()**2/n for i in range(n))
    assert integral.contains(R.pi()) and integral.rad()<R('.02')
    obj=Periodic(dict(scale=1,period=5,mean=-2,bernstein=[[3,3,3]]*4))
    t=box(1,16)
    assert all((row[3]*obj.at(t,1)).is_zero() for row in obj.rows(t))
    print('Analytic sinusoidal integral and identically zero stationary contributions passed.')


def partial_exchange(rec,n,workers,block):
    obj=Periodic(rec)
    total=[R(0) for _ in range(3)]
    for i in range(block*n//workers,(block+1)*n//workers):
        t=box(i,n)
        v=obj.at(t,1)
        for j,row in enumerate(obj.rows(t)):
            total[j]+=v*row[3]/n
    return [str(z) for z in total]


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--source',type=Path)
    p.add_argument('--out',type=Path);p.add_argument('--count',type=int,default=65536)
    p.add_argument('--workers',type=int,default=7)
    a=p.parse_args()
    if a.controls:
        controls()
    else:
        rec=json.loads(a.source.read_text())
        with ProcessPoolExecutor(a.workers) as pool:
            blocks=list(pool.map(partial(partial_exchange,rec,a.count,a.workers),range(a.workers)))
        # Uniform angular-velocity and per-row acceleration differences to the true orbit.
        transfer=2*R.pi()*(R('1.82')*R('.435')+R('.068')*R('6.62'))*R('2.94e-9')
        actual=[sum(R(block[j]) for block in blocks)+R(0,transfer.abs_upper()) for j in range(3)]
        with a.out.open('x') as f:
            json.dump(dict(count=a.count,transfer=str(transfer),actual=[str(v) for v in actual]),f)
        print(actual)
