"""Compare central reflection shoots with incoming positive-energy skew launches."""
import argparse
import csv
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def summarize(rows):
    acc=dict(rows=0,past=0,contact_free=0,candidates=0);best=[];recent=[]
    for row in rows:
        a={k:float(v) for k,v in row.items()}
        acc['rows']+=1
        past=a['inFlag']==0 and a['inGap']>8 and a['inP']<-.025 and a['inE']>.0001
        acc['past']+=past
        if a['inFlag']==0 and a['outFlag']==0:acc['contact_free']+=1
        if past and a['outFlag']==0 and a['outE']<-.002:
            acc['candidates']+=1;best.append(a)
        if a['outFlag']==0 and a['outE']<-.005 and a['inFlag']==0 and a['inP']<0:recent.append(a)
    return dict(**acc,best=sorted(best,key=lambda v:v['outE'])[:8],near=sorted(recent,key=lambda v:-v['inE'])[:2])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path);p.add_argument('--out',type=Path);p.add_argument('--n',type=int,default=1000);p.add_argument('--workers',type=int,default=4);p.add_argument('--T',type=float,default=100);p.add_argument('--dt',type=float,default=.0625);a=p.parse_args()
    if a.controls:
        z=dict(inFlag=0,inGap=12,inP=-.2,inE=.04,outFlag=0,outE=-.01)
        q=summarize([z,dict(z,outFlag=2),dict(z,inE=-.1)])
        assert (q['rows'],q['past'],q['contact_free'],q['candidates'])==(3,2,2,1)
        print('Known incoming, bound and rejected classifications passed.')
    else:
        settings=[(u,H,m) for u,H in [(1.9,4.5),(2.2,3.75),(3,4.4),(3,8),(5,14)] for m in (0,1)]
        def one(key):
            u,H,m=key
            path=a.out/f'skew-{u}-{H}-{m}.csv'
            with path.open('x') as f:
                subprocess.run([str(a.binary),str(u),str(H),str(a.dt),str(a.T),str(a.n),str(m),str(346+int(37*u+11*H)+m)],stdout=f,check=True)
            with path.open() as f:result=summarize(csv.DictReader(f))
            print(str(key),result['candidates'],result['past'],flush=True)
            return str(key),result
        with ThreadPoolExecutor(a.workers) as pool:results=dict(pool.map(one,settings))
        with (a.out/'summary.json').open('x') as f:json.dump(results,f,indent=2)
