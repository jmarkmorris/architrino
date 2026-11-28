"""Screen widely separated, forward-superwake releases for persistent axial pair binding."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from io import StringIO
from pathlib import Path
import json
import numpy as np
import subprocess


def launched(seed,count):
    rng=np.random.default_rng(seed)
    for k in range(count):
        U=rng.choice([2.5,3.,4.,5.])
        a=rng.uniform(.2,1.45)
        b=a+rng.uniform(.2,1.55)
        T=rng.uniform(48,112)
        difference=rng.uniform(-32,32)
        V=[U,U+a,U+b]
        X=[0,-a*T,-b*(T+difference)]
        if X[2]>X[1]-6:continue
        signs=([1,1,-1],[1,-1,1],[-1,1,1])[k%3]
        yield dict(id=k,X=X,V=V,signs=signs)


def analyze(data,q):
    chunks=data[-7:];x=chunks[:,1:4];v=chunks[:,4:]
    order=list(np.argsort(-x[-1]));last=order[-1]
    options=[]
    for i,j in zip(order,order[1:]):
        if q[i]*q[j]>=0:continue
        D=x[:,i]-x[:,j];U=v[:,i];p=v[:,i]-v[:,j]
        E=p**2/2+1/np.hypot(1,D/(U-1))-1/np.hypot(1,D/(U+1))
        third=3-i-j
        separate=abs(x[-1,third]-x[-1,i])
        if np.max(E)<-.025 and separate>max(25,3*D[-1]):
            options.append(dict(leader=int(i),trailer=int(j),E=float(E[-1]),gap=float(D[-1]),thirdgap=float(separate),
                                thirdspeed=float(v[-1,third]-U[-1]),order=list(map(int,order))))
    return options


def run(item,a):
    fmt=lambda x:','.join(format(y,'.17g') for y in x)
    z=subprocess.run([a.binary,fmt(item['signs']),fmt(item['X']),fmt(item['V']),str(a.step),str(a.end),
                      str(round(2/a.step))],text=True,capture_output=True)
    if z.returncode:return item|dict(error=z.stderr.strip())
    data=np.loadtxt(StringIO(z.stdout),delimiter=',',skiprows=1)
    return item|dict(results=analyze(data,item['signs']))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--binary',type=Path);p.add_argument('--n',type=int,default=1200)
    p.add_argument('--seed',type=int,default=8843);p.add_argument('--step',type=float,default=.125)
    p.add_argument('--end',type=float,default=320);p.add_argument('--workers',type=int,default=4)
    p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:
        d=np.tile([0,-200,0,-3,2,3,3],(7,1));x=analyze(d,[1,1,-1])
        assert len(x)==1 and (x[0]['leader'],x[0]['trailer'])==(1,2)
        assert not analyze(d,[1,1,1]);print('Known translating pair and same-polarity null screening passed.')
    else:
        with ThreadPoolExecutor(a.workers) as ex,a.out.open('x') as f:
            hits=0
            for i,obj in enumerate(ex.map(lambda z:run(z,a),launched(a.seed,a.n))):
                print(json.dumps(obj),file=f,flush=True);hits+=bool(obj.get('results'))
                if i%100==0:print('screened',i,'finite candidates',hits,flush=True)
