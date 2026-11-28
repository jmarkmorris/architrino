"""Cross-check every directed root for four fully spatial histories with the EOM solver."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from fractions import Fraction as F
import json
from pathlib import Path
import runpy
import subprocess
import numpy as np
from flint import arb as A,ctx

ctx.prec=112
segments=runpy.run_path(str(Path(__file__).with_name('smooth-reception-exact-trace.py')))['segments']
DEN=2**48


def initial(pars):
    gap,sep,angle,x,y,z=map(A,pars[:6]);si,co=angle.sin_cos()
    vals=[0,0,0,gap,0,0,gap+sep*co,sep*si,0,x,y,z]
    result=[]
    for v in map(A,vals):
        num=round(float(v.mid())*DEN)
        if not abs(v-A(num)/DEN)<A(1)/DEN:raise ArithmeticError('site enclosure')
        result.append(F(num,DEN))
    return tuple(result)


def eom(binary,path,knots,signs):
    with path.open('x') as o:
        for row in segments(knots,3):print(' '.join(row),file=o)
    rsp=subprocess.run([str(binary.resolve()),'--ensemble-trace',str(path),'5e-9',signs,'3'],capture_output=True,text=True)
    if rsp.returncode:raise RuntimeError(rsp.stderr)
    rows=[]
    for r in csv.reader(rsp.stdout.splitlines()):
        rows.append(dict(target=int(r[0]),source=int(r[1]),count=int(r[2]),
                         acceleration=list(zip(map(float,r[3:9:2]),map(float,r[4:9:2]))),
                         ages=list(zip(map(float,r[9::2]),map(float,r[10::2])))))
    if len(rows)!=len(signs)**2:raise ValueError('incomplete directed census')
    return rows


def controls(binary,scratch):
    # Four stationary vertices of a right tetrahedron; at vertex 0 all three
    # axes are independent. The only source is the other stationary site in
    # that direction, at exact age one.
    x=tuple(map(F,[0,0,0,1,0,0,0,1,0,0,0,1]));v=(F(0),)*12
    r=eom(binary,scratch/'right-tetrahedron.dat',[(F(0),x,v),(F(1),x,v)],'+-+-')
    for a in r:
        assert a['count']==int(a['target']!=a['source'])
        if a['target']==0 and a['source']:
            j=a['source'];expected=np.eye(3)[j-1]*[1,-1,1][j-1]/2**1.5
            for actual,(lo,hi) in zip(expected,a['acceleration']):
                assert lo-2e-15<=actual<=hi+2e-15
            assert a['ages'][0][0]<=1<=a['ages'][0][1]
    print('Four stationary sites, twelve directed hits and three signed orthogonal components passed',flush=True)


def check(job):
    record,trace,binary,scratch,time,stride=job
    rec=json.loads(record.read_text());signs=rec['preparation'][-1]
    x=initial(rec['preparation']);knots=[(F(0),x,(F(0),)*12)]
    ts=[];vs=[];T=F(str(time))
    with trace.open() as src:
        for k,r in enumerate(csv.DictReader(src),1):
            t=F(r['t']);ts.append(float(t))
            v=tuple(F(r['v'+c+str(i)]) for i in range(4) for c in 'xyz')
            vs.append([float(z) for z in v])
            if t<=T and (k%stride==0 or t==T):
                vals=tuple(F(r[c+str(i)]) for i in range(4) for c in 'xyz')
                knots.append((t,vals,v))
            if len(ts)>2 and ts[-2]>=time:break
    if knots[-1][0]!=T:raise ValueError('reception was not a supplied knot')
    rows=eom(binary,scratch/f'{trace.stem}-{time}-{stride}.dat',knots,signs)
    acc=np.zeros((4,3,2))
    for row in rows:acc[row['target']]+=np.array(row['acceleration'])
    center=ts.index(time);defect=None
    if center>0 and center<len(ts)-1:
        est=(np.array(vs[center+1])-vs[center-1])/(ts[center+1]-ts[center-1])
        defect=float(np.max(np.abs(acc-est.reshape(4,3,1))))
    return dict(t=time,stride=stride,total=sum(a['count'] for a in rows),rows=rows,velocity_difference_defect=defect)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--record',type=Path);p.add_argument('--trace',type=Path);p.add_argument('--binary',type=Path,required=True)
    p.add_argument('--scratch',type=Path,required=True);p.add_argument('--out',type=Path)
    p.add_argument('--times',nargs='+',type=float);p.add_argument('--strides',nargs='+',type=int,default=[1,2])
    p.add_argument('--workers',type=int,default=3);a=p.parse_args();a.scratch.mkdir(parents=True,exist_ok=True)
    if a.controls:controls(a.binary,a.scratch)
    else:
        with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
            for r in pool.map(check,[(a.record,a.trace,a.binary,a.scratch,t,s) for t in a.times for s in a.strides]):
                print(json.dumps(r),file=out,flush=True);print(r['t'],r['stride'],r['total'],flush=True)
