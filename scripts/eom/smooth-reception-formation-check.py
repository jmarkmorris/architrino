"""Compare EOM-certified ordinary root rows on reconstructed formation histories at named receptions."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys


def run(job):
    trace,binary,t,stride,scratch,step,tol,spatial,sites,signs=job
    prefix=trace.name.replace('-trace.csv','')
    file=scratch/f'{prefix}_{t}_{stride}.dat'
    builder=Path(__file__).with_name('smooth-reception-exact-trace.py')
    prep=['--rest-sites',*sites] if sites else (['--spatial-dyadic'] if spatial else [])
    out=subprocess.run([sys.executable,str(builder),'--trace',str(trace),'--at',str(t),'--stride',str(stride),'--out',str(file)]+prep,capture_output=True,text=True)
    if out.returncode:return dict(t=t,stride=stride,error=out.stderr.strip(),source=prefix)
    command=['--ensemble-trace',str(file),tol,signs,'1'] if sites else ['--spatial-trace' if spatial else '--exact-trace',str(file),tol]
    check=subprocess.run([str(binary.resolve()),*command],text=True,capture_output=True)
    if check.returncode:return dict(t=t,stride=stride,error=check.stderr.strip(),source=prefix)
    rows=[]
    for line in csv.reader(check.stdout.splitlines()):
        values=[float(v) for v in line];i,j,n=map(int,values[:3])
        k=9 if spatial else 5
        rows.append(dict(i=i,j=j,n=n,a=values[3:k],ages=list(zip(values[k::2],values[k+1::2]))))
    return dict(t=t,stride=stride,source=prefix,temporal_mesh=step,root_tol=tol,rows=rows)


def main():
    p=argparse.ArgumentParser();p.add_argument('--trace',type=Path,required=True)
    p.add_argument('--binary',type=Path,required=True);p.add_argument('--scratch',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--workers',type=int,default=4)
    p.add_argument('--stride',type=int,nargs='+',default=[2,8]);p.add_argument('--tol',default='2e-7')
    p.add_argument('--dt',type=float,required=True)
    p.add_argument('--spatial-dyadic',action='store_true');p.add_argument('--times',type=float,nargs='+',default=[.078125,.1171875,1.25,3.75,3.90625,3.9453125,5,8.75,8.7890625,10,20,40,80,160,320])
    p.add_argument('--rest-sites',nargs='+');p.add_argument('--signs',default='+-')
    a=p.parse_args();a.scratch.mkdir(parents=True,exist_ok=True)
    if a.rest_sites and (len(a.rest_sites)!=len(a.signs) or a.spatial_dyadic):raise ValueError('ambiguous ensemble')
    jobs=[(a.trace,a.binary,t,s,a.scratch,a.dt,a.tol,a.spatial_dyadic,a.rest_sites,a.signs) for t in a.times for s in a.stride]
    with a.out.open('x') as out,ThreadPoolExecutor(max_workers=a.workers) as pool:
        for r in pool.map(run,jobs):
            print(json.dumps(r,separators=(',',':')),file=out,flush=True)
            print(r['t'],r['stride'],'failed' if 'error' in r else [e['n'] for e in r['rows']],flush=True)


if __name__=='__main__':main()
