"""Independent EOM reception and acceleration test of the five-member standing periodic waveform."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
import csv
import json
import math
from pathlib import Path
import runpy
import subprocess

from flint import arb,ctx

ctx.prec=144
decimal=runpy.run_path(str(Path(__file__).with_name('smooth-reception-exact-trace.py')))['decimal']
DEN=2**48


def snap(v):
    dy=round(float(v.mid())*DEN)
    chosen=arb(dy)/DEN
    if not abs(v-chosen)<arb(1)/DEN:raise ArithmeticError('phase sample rounding uncertainty')
    return F(dy,DEN)


def harmonics(c,w,theta):
    sn,cs=theta.sin_cos()
    sin,cos=arb(0),arb(1)
    position=[row[0] for row in c];velocity=[arb(0) for row in c];acc=[arb(0) for row in c]
    for k in range(1,len(c[0])//2+1):
        sin,cos=sin*cs+cos*sn,cos*cs-sin*sn
        for i,row in enumerate(c):
            kv=k*w
            part=row[2*k-1]*cos+row[2*k]*sin
            position[i]+=part;velocity[i]+=kv*(-row[2*k-1]*sin+row[2*k]*cos)
            acc[i]-=kv**2*part
    def allfive(a):return [-a[1],-a[0],arb(0),a[0],a[1]]
    return allfive(position),allfive(velocity),allfive(acc)


def load(path):
    raw=path.read_text()
    if path.suffix=='.json':
        selected=json.loads(raw)
    else:
        rows=[json.loads(s) for s in raw.splitlines()]
        records=[s for r in rows if r['start']['n']==5 for s in r['refinements']]
        selected=min(records,key=lambda s:s['relative_rms'])
    return [[arb(float(x)) for x in v] for v in selected['c']],arb(float(selected['w']))


def inspect(job):
    record,binary,folder,mesh,phase,phases=job
    c,w=load(record)
    step=F(1,mesh);h=arb(1)/mesh
    def bound(k):
        return max(sum((abs(row[2*n-1])+abs(row[2*n]))*(w*n)**k for n in range(1,len(row)//2+1))
                   +(abs(row[0]) if k==0 else 0) for row in c)
    radius=bound(0);speed=bound(1);M2=bound(2);M4=bound(4)
    if not speed<.5:raise ArithmeticError('missing subwake speed margin')
    depth=math.ceil(float(2*radius.upper())+1)
    angle=2*arb.pi()*phase/phases
    file=folder/f'chain-h{mesh}-p{phase}of{phases}.dat'
    with file.open('x') as out:
        prev=None
        for k in range(-depth*mesh,1):
            x,v,second=harmonics(c,w,angle+w*k/mesh)
            x=list(map(snap,x));v=list(map(snap,v))
            if prev:
                old,dv=prev
                line=[F(k-1,mesh),F(k,mesh)]
                for a,b,va,vb in zip(old,x,dv,v):
                    sec=(b-a)/step
                    line.extend([a,va,(3*sec-2*va-vb)/step,(va+vb-2*sec)/step**2])
                out.write(' '.join(map(decimal,line))+'\n')
            prev=(x,v)
    proc=subprocess.run([str(binary),'--ensemble-trace',str(file),'2e-9','+-+-+','1'],capture_output=True,text=True)
    if proc.returncode:raise ArithmeticError(proc.stderr.strip())
    # Taylor's cubic about the left endpoint gives a global derivative error
    # <=(1/6+1/6+1.5/24) h^3 M4 plus rounded endpoint perturbations.
    eps_x=M4*h**4/384+(3+h)/DEN
    eps_v=M4*h**3*.4+(4/h+3)/DEN
    root_shift=2*eps_x/(1-speed)
    row_error=root_shift/(1-speed)+arb('.385')*(eps_v+M2*root_shift)/((1-speed)*(1-speed-eps_v))
    received=[arb(0) for i in range(5)];counts=[];brackets=[]
    for values in csv.reader(proc.stdout.splitlines()):
        i,j,n=map(int,values[:3]);counts.append(n)
        if n!=(i!=j):raise ArithmeticError('wrong positive-delay root census')
        val=arb(float(values[3])).union(arb(float(values[4])))
        received[i]+=val
        if n:brackets.append([i,j,float(values[5]),float(values[6])])
    if len(counts)!=25:raise ArithmeticError('incomplete ordered rows')
    envelope=[float((abs(second[j]-received[j])+4*row_error).upper()) for j in range(5)]
    return dict(mesh=mesh,phase=phase,phase_count=phases,depth=depth,counts=counts,
                cubic_acceleration=[[float(v.lower()),float(v.upper())] for v in received],
                waveform_acceleration=[float(v.mid()) for v in second],uniform_speed_upper=float(speed.upper()),
                node_position_error_upper=float(eps_x.upper()),node_velocity_error_upper=float(eps_v.upper()),
                waveform_phase_residual_upper=envelope,ages=brackets)


def controls(binary,folder):
    # Three held points, two like polarities on either end. The stationary-symmetry
    # center and the signed outer accelerations follow directly by symmetry.
    source=folder/'five-flight-ensemble-control.dat'
    source.write_text('-8 0 0 0 0 0 1 0 0 0 2 0 0 0\n')
    proc=subprocess.run([str(binary),'--ensemble-trace',str(source),'1e-9','+-+','1'],
                        capture_output=True,text=True,check=True)
    rx=[arb(0) for k in range(3)]
    counts=0
    for s in csv.reader(proc.stdout.splitlines()):
        i,j,n=map(int,s[:3]);assert n==(i!=j);counts+=n
        rx[i]+=arb(float(s[3])).union(arb(float(s[4])))
    a=1/arb(2)**arb('1.5')-2/arb(5)**arb('1.5')
    assert counts==6 and rx[0].overlaps(a) and rx[1].contains(0) and rx[2].overlaps(-a)
    c=[[arb(1),arb(2),arb(0)],[arb(3),arb(0),arb(1)]]
    x,v,a=harmonics(c,arb(2),arb(0))
    assert x[3].contains(3) and v[4].contains(2) and a[3].contains(-8)
    print('Six independent ordered hits, outer signed analytic acceleration and mirrored harmonic derivatives passed')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--binary',type=Path,required=True);p.add_argument('--folder',type=Path,required=True)
    p.add_argument('--controls',action='store_true');p.add_argument('--record',type=Path)
    p.add_argument('--mesh',type=int,nargs='+',default=[64,256]);p.add_argument('--phases',type=int,default=12)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--out',type=Path)
    a=p.parse_args();a.folder.mkdir(parents=True,exist_ok=True)
    if a.controls:controls(a.binary,a.folder);return
    jobs=[(a.record,a.binary,a.folder,m,j,a.phases) for j in range(a.phases) for m in a.mesh]
    with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
        for r in pool.map(inspect,jobs):
            print(json.dumps(r),file=out,flush=True)
            print(r['mesh'],r['phase'],max(r['waveform_phase_residual_upper']),flush=True)


if __name__=='__main__':main()
