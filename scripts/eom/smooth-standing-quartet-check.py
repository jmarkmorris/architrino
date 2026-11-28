"""Independent EOM root and acceleration census on a represented standing quartet."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
import csv
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

from flint import arb as R
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'braid-program/smooth_superwake_flight_20261123'))
from crossing_quartet_enclosure import Periodic

decimal=runpy.run_path(str(Path(__file__).with_name('smooth-reception-exact-trace.py')))['decimal']


def as_arb(fr):
    return R(fr.numerator)/fr.denominator


def snap(value):
    n=2**44
    return F(round(float(value.mid())*n),n)


def invoke(binary,file,tol,prefix=False):
    mode='--prefix-ensemble-trace' if prefix else '--ensemble-trace'
    ret=subprocess.run([str(binary.resolve()),mode,str(file),tol,'+--+','1'],capture_output=True,text=True)
    rows=list(csv.reader(ret.stdout.splitlines()))
    return ret.returncode,rows,ret.stderr.strip()


def controls(binary,scratch):
    with TemporaryDirectory(dir=scratch) as td:
        path=Path(td)/'rest'
        coords=' 0 0 0 0 1 0 0 0 3 0 0 0 4 0 0 0\n'
        path.write_text('-8 -0.25'+coords+'-0.25 0'+coords)
        code,rows,msg=invoke(binary,path,'1e-9')
        assert code==0 and len(rows)==16,msg
        x=[0,1,3,4];q=[1,-1,-1,1]
        for record in rows:
            i,j,n=map(int,record[:3]);assert n==(i!=j)
            d=x[i]-x[j];value=q[i]*q[j]*d/(1+R(d)**2)**R('1.5')
            assert R(float(record[3])).union(R(float(record[4]))).overlaps(value)
        code,cut,msg=invoke(binary,path,'1e-9',True)
        assert code==0 and cut==rows,msg
    print('All sixteen stationary directed channels, signed values and diagonal exclusions passed.')


def inspect(job):
    source,binary,scratch,phase,mesh,allow_prefix=job
    curve=Periodic(json.loads(source.read_text()));phase=F(phase)
    with TemporaryDirectory(dir=scratch) as td:
        path=Path(td)/'wave';h=F(1,mesh)
        prev=None
        with path.open('w') as out:
            for k in range(-4*mesh,1):
                s=as_arb(phase)+R(k)/(curve.T*mesh)
                x,y=[snap(curve.at(z,0)) for z in (s,s+R(1)/2)]
                v,w=[snap(curve.at(z,1)/curve.T) for z in (s,s+R(1)/2)]
                if k==0 and (2*phase).denominator==1:y=x
                points=[x,y,-x,-y];speeds=[v,w,-v,-w]
                if prev:
                    line=[(k-1)*h,k*h]
                    derivative_hull=[]
                    for x0,x1,v0,v1 in zip(prev[0],points,prev[1],speeds):
                        slope=(x1-x0)/h
                        derivative_hull.extend((v0,3*slope-v0-v1,v1))
                        line.extend((x0,v0,(3*slope-2*v0-v1)/h,(v0+v1-2*slope)/h**2))
                    out.write(' '.join(map(decimal,line))+'\n')
                prev=points,speeds
        prefix=allow_prefix and (2*phase).denominator==1
        if prefix:
            # Derivative Bernstein coefficients bound each last cubic's speed.
            ceiling=max(map(abs,derivative_hull))
            assert ceiling<1
            # Coincident endpoints have strictly subwake source chords. The
            # other endpoints stay farther than the largest possible wake.
            assert all(a==b or abs(a-b)>(1+ceiling)*h for a in points for b in points)
        status,rows,msg=invoke(binary,path,'1e-10',prefix)
        expected=[int(i!=j and points[i]!=points[j]) for i in range(4) for j in range(4)]
        sums=[R(0) for _ in range(4)];counts=[]
        for record in rows:
            i,j,n=map(int,record[:3]);counts.append(n)
            sums[i]+=R(float(record[3])).union(R(float(record[4])))
        assert counts==expected[:len(counts)]
        diff=None
        if status==0:
            assert len(rows)==16
            a,b=[curve.at(z,2)/curve.T**2 for z in (as_arb(phase),as_arb(phase)+R(1)/2)]
            diff=max(float((v-w).abs_upper()) for v,w in zip([a,b,-a,-b],sums))
        return dict(phase=str(phase),mesh=mesh,status=status,counts=counts,expected=expected,prefix=prefix,
                    peak_acceleration_difference=diff,diagnostic=msg[:480])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('source','binary','scratch','out'):
        p.add_argument('--'+key,type=Path,required=key in ('binary','scratch'))
    p.add_argument('--controls',action='store_true');p.add_argument('--prefix',action='store_true');a=p.parse_args()
    if a.controls:controls(a.binary,a.scratch)
    else:
        phases=['0','1/1048576','1/1024','1/8','1/4','3/8','511/1024','1/2','513/1024','3/4','1023/1024','1048575/1048576']
        jobs=[(a.source,a.binary,a.scratch,ph,n,a.prefix) for ph in phases for n in (64,256)]
        with ProcessPoolExecutor(8) as pool,a.out.open('x') as out:
            for r in pool.map(inspect,jobs):print(json.dumps(r),file=out,flush=True)
