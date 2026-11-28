"""Run disjoint axial reflection scattering shoots and classify finite sample endpoints."""
import argparse
import csv
import io
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def classes(rows):
    count=ancient=0;channels=[];reverse=[];best=None
    for row in rows:
        v={k:float(x) for k,x in row.items()}
        count+=1
        past=v['inFlag']==0 and v['inE']>.002 and v['inGap']>12 and v['inP']<-.06
        bound=v['outFlag']==0 and v['outE']<-.002
        if past:
            ancient+=1
            if bound:channels.append(v)
            if v['outFlag']==0 and (best is None or v['outE']<best['outE']):best=v
        if v['inFlag']==0 and v['inE']<-.002 and v['outFlag']==0 and v['outE']>.002 and v['outP']>.06:reverse.append(v)
    return dict(shots=count,scattering_inputs=ancient,candidates=len(channels),reverse_candidates=len(reverse),best=best,
                samples=sorted(channels,key=lambda x:x['outE'])[:9],reverse_sample=reverse[:1])

def extend_survivors(args):
    selected=[]
    for path in sorted(args.extend.glob('reflection-*.csv')):
        with path.open() as f:
            for row in csv.DictReader(f):
                if row['inFlag']==row['outFlag']=='0' and float(row['inE'])>.002 and float(row['inGap'])>12 and float(row['inP'])<-.06:
                    selected.append(row)
    def shoot(row):
        cmd=[str(args.binary),row['u'],row['H'],str(args.h),str(args.T),'1','1',row['gap0'],row['p0']]
        return next(csv.DictReader(io.StringIO(subprocess.check_output(cmd,text=True))))
    with ThreadPoolExecutor(args.workers) as pool:rows=list(pool.map(shoot,selected))
    with args.out.open('x') as f:json.dump(rows,f)
    print(len(rows),'extended and',sum(a['outFlag']=='1' for a in rows),'reached a rear-pair contact.')


def main(args):
    cases=[(1.9,4.5),(2.2,3.75),(3,4.4),(3,6),(3,12),(5,8),(5,14),(8,14)]
    def one(q):
        u,H=q
        f=args.out/f'reflection-{u}-{H}.csv'
        with f.open('x') as w:subprocess.run([str(args.binary),str(u),str(H),str(args.h),str(args.T),str(args.ng),str(args.np)],stdout=w,check=True)
        with f.open() as r:result=classes(csv.DictReader(r))
        return (str(q),result)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        out={}
        for q,result in pool.map(one,cases):
            out[q]=result
            print(q,result['scattering_inputs'],result['candidates'],result['reverse_candidates'],flush=True)
    with (args.out/'summary.json').open('x') as f:json.dump(out,f,indent=2)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--extend',type=Path);p.add_argument('--binary',type=Path);p.add_argument('--out',type=Path);p.add_argument('--h',type=float,default=.125);p.add_argument('--T',type=float,default=160);p.add_argument('--ng',type=int,default=37);p.add_argument('--np',type=int,default=39);p.add_argument('--workers',type=int,default=4);a=p.parse_args()
    if a.controls:
        base=dict(inFlag=0,inE=.1,inGap=60,inP=-.1,outFlag=0,outE=-.1,outP=0)
        got=classes([base,dict(base,outFlag=1),dict(base,inP=.1)])
        assert got['shots']==3 and got['scattering_inputs']==2 and got['candidates']==1
        print('Known captured, contact-rejected and wrong-incoming-sign examples classified.')
    elif a.extend:extend_survivors(a)
    else:main(a)
