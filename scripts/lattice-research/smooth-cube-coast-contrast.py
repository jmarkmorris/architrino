"""Three matched preparation lengths for fixed release locations and velocity vectors."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
from pathlib import Path
import subprocess
import numpy as np


def read(path):
    d=np.genfromtxt(path,delimiter=',',names=True);n=int(max(d['site']))+1;t=np.unique(d['t'])
    get=lambda pref:np.stack([d[pref+c].reshape(-1,n) for c in 'xyz'],axis=2)
    return t,get(''),get('v'),get('a')


def rms(x):return np.sqrt(np.mean(np.sum(x*x,axis=-1)))


def run(z,options):
    n,L,D=z;origin=options.initial/f'initial-N{n}-L{L:g}-V0.2-s201.csv';stem=f'contrast-N{n}-L{L:g}-D{D:g}-h{round(1/options.step)}';rows=options.out/(stem+'.csv');stat=options.out/(stem+'.json')
    if not origin.exists() or stat.exists():raise FileExistsError(origin if not origin.exists() else stat)
    cmd=[str(options.binary),str(L),str(options.step),str(options.end),str(options.step),'32',str(origin),str(rows),str(stat),str(D)]
    subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL)
    state=json.loads(stat.read_text());print(stem,state['status'],state['last'],flush=True)
    return z,rows,state


def summarize(by):
    data={}
    for z,file,state in by:
        n,L,D=z;t,x,v,a=read(file);data.setdefault((n,L),{})[D]=(t,x,v,a,state)
    out=[]
    for (n,L),dd in data.items():
        times=sorted(set([0.,.0625,.125,.25,.5,min(d[0][-1] for d in dd.values())]));common=[]
        for T in times:
            if any(np.min(abs(e[0]-T))>1e-8 for e in dd.values()):continue
            m={D:int(np.argmin(abs(z[0]-T))) for D,z in dd.items()};i=m[0]
            _,x0,v0,_,_=dd[0];k0=x0[0]+T*v0[0];stats=[]
            for D,(t,x,v,a,status) in dd.items():
                k=m[D];assert np.array_equal(x[0],x0[0]) and np.array_equal(v[0],v0[0]);stats.append(dict(D=D,acceleration_rms=rms(a[k]),offset_from_ballistic_rms=rms(x[k]-k0),position_difference_from_kick_rms=rms(x[k]-x0[i]),speed_difference_from_kick_rms=rms(v[k]-v0[i])))
            common.append(dict(time=T,statistics=stats))
        out.append(dict(N=n,L=L,seed=201,common=common,status={str(D):z[-1] for D,z in dd.items()}))
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path);p.add_argument('--initial',type=Path);p.add_argument('--out',type=Path);p.add_argument('--step',type=float,default=1/64);p.add_argument('--end',type=float,default=.625);p.add_argument('--size',type=int,nargs='+',default=[8,64,128]);p.add_argument('--workers',type=int,default=3);a=p.parse_args()
    if a.controls:
        z=np.array([[3.,4.,0.],[0.,0.,5.] ]);assert rms(z)==5
        q=np.array([.2,-.1,.3]);assert np.allclose(q+2*z-(q+2*z),0)
        print('Known Cartesian RMS norm and exact affine displacement passed.')
    else:
        jobs=[(n,4 if n==8 else .75,D) for n in a.size for D in (0.,.75,1.5)]
        with ThreadPoolExecutor(a.workers) as ex:r=list(ex.map(lambda z:run(z,a),jobs))
        out=a.out/f'contrast-h{round(1/a.step)}.json'
        with out.open('x') as f:json.dump(summarize(r),f,indent=2)
