"""Enclose the infinite-dimensional periodic inverse with a step-function projection.

The Fourier coefficients of each midpoint step function are integrated exactly.
A separate uniform interval bound controls its error within every phase cell.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path

import numpy as np
from flint import arb as R, acb as C, acb_mat, ctx
from crossing_quartet_enclosure import Periodic,ZERO,ONE,up

ctx.prec=92


def sample_chunk(args):
    source,N,lo,hi=args
    curve=Periodic(json.loads(source.read_text()))
    out=[];w=2*R.pi()/curve.T
    for i in range(lo,hi):
        box=(R(i)/N).union(R(i+1)/N)
        row=[]
        freq=ZERO
        for s,H,W,A,U,geom in curve.rows(box):
            # Store point centers and uniform radii in outward doubles.
            for val in (s,H,W):
                center=float(val.mid())
                row.extend((center,up(val-R(center))))
            freq+=(2*A-U)/w**3
        mid=float(freq.mid())
        row.extend((mid,up(freq-R(mid))))
        out.append(row)
    return lo,np.asarray(out)


def column(args):
    path,N,K,k,wtext=args
    data=np.load(path,mmap_mode='r')
    w=R(wtext);twopi=2*R.pi()
    if k is None:
        f=[C(R(float(v))) for v in data[:,-2]]
        error=R(float(data[:,-1].max()))
    else:
        I=ONE if k==0 else -ONE/(k*k)
        f=[];errorsq=ZERO
        angle_rad=R.pi()/N
        for j,row in enumerate(data):
            z=C(0,R.pi()*k*(2*j+1)/N).exp()
            val=C(0);err=ZERO
            for a,geom in enumerate((1,-1,-1)):
                s,rs,H,rh,W,rw=(R(float(t)) for t in row[6*a:6*a+6])
                ez=C(0,twopi*k*s).exp()
                val-=H*z
                val+=geom*(H-C(0,k*w*W))*ez
                err+=2*rh+H.abs_upper()*abs(k)*angle_rad+abs(k)*w*rw+(
                    H.abs_upper()+abs(k)*w*W.abs_upper())*abs(k)*twopi*rs
            errorsq+=err**2
            f.append(val*(I/w**2))
        error=(errorsq/N).sqrt()*abs(I)/w**2
    F=C.dft(f)
    energy=sum(abs(z)**2 for z in f)/N
    low=[]
    for m in range(-K,K+1):
        a=R.pi()*m/N
        factor=(a.sin()/a if m else ONE)*C(0,-a).exp()
        c=F[m%N]*factor/N
        energy-=abs(c)**2
        low.append((str(c.real),str(c.imag)))
    high=max(ZERO,energy.upper()).sqrt()
    return dict(k=k,low=low,high=up(high),error=up(error))


def certify(results,K,curve,data):
    M=acb_mat(2*K+2,2*K+2);hs=ZERO;delta=ZERO
    for j,rec in enumerate(results):
        k=rec['k']
        for i,(a,b) in enumerate(rec['low']):
            M[i,j]=C(R(a),R(b))+(1 if k is not None and k!=0 and i==j else 0)
        if k:
            M[2*K+1,j]=-(1-(-1 if k%2 else 1))*ONE/(k*k)
        hs+=R(rec['high'])**2
        delta+=R(rec['error'])**2
    delta=delta.sqrt()
    A=M.inv()
    b0=sum(abs(A[i,j])**2 for i in range(A.nrows()) for j in range(A.ncols())).sqrt()
    if not b0*delta<1:raise ValueError(('finite inverse',b0,delta))
    b=b0/(1-b0*delta)
    s=hs.sqrt()+delta
    w=2*R.pi()/curve.T
    speed=curve.maxima[1]/curve.T
    pull=((1+speed)/(1-speed)).sqrt()
    # Across the nominal seam the lag may have a tiny jump due to the phase
    # residual. A two-arc pullback bound remains valid even with overlap.
    pull*=R(2).sqrt()
    H=sum(R(float((abs(data[:,6*i+2])+data[:,6*i+3]).max()))+R('1e-14') for i in range(3))
    W=sum(R(float((abs(data[:,6*i+4])+data[:,6*i+5]).max()))+R('1e-14') for i in range(3))
    t=H*(1+pull)/(w*(K+1))**2+W*pull/(w*(K+1))
    tphase=(R(8)/(3*K**3)).sqrt()
    top=(t*t+tphase*tphase).sqrt()
    schur=t+s*b*top
    if not schur<1:raise ValueError(('Schur',schur,b,s,t,top))
    full=b+(1+b*top)*(1+s*b)/(1-schur)
    return {k:up(v) for k,v in dict(finite_step_inverse=b0,step_error=delta,finite_inverse=b,
            high_from_low=s,high_from_high=t,low_from_high=top,schur=schur,full_inverse=full,
            sum_H=H,sum_W=W).items()}


def controls():
    # The zeroth Fourier coefficient of a half-period square pulse is exactly
    # 1/2. The first is -i/pi. Total L² energy is exactly 1/2.
    N=16;f=[C(1)]*(N//2)+[C(0)]*(N//2);v=C.dft(f)
    a=R.pi()/N
    first=v[1]/N*(a.sin()/a)*C(0,-a).exp()
    assert first.contains(C(0,-1/R.pi())) and (v[0]/N).contains(R('.5'))
    assert sum(abs(x)**2 for x in f)/N==R('.5')
    # Check the overlap estimate supplied to the Schur test on an exact matrix.
    m=acb_mat(2,2,[2,1,0,3]).inv()
    assert m[0,1].contains(-ONE/6)
    print('Exact continuous Fourier coefficients of a square pulse and interval inverse passed',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','table','inverse'])
    p.add_argument('--source',type=Path);p.add_argument('--table',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--count',type=int,default=65536);p.add_argument('--degree',type=int,default=32)
    p.add_argument('--workers',type=int,default=8);a=p.parse_args()
    if a.mode=='controls':controls()
    elif a.mode=='table':
        N=a.count;parts=a.workers*4
        jobs=[(a.source,N,N*i//parts,N*(i+1)//parts) for i in range(parts)]
        table=np.empty((N,20))
        with ProcessPoolExecutor(a.workers) as pool:
            for s,b in pool.map(sample_chunk,jobs):
                table[s:s+len(b)]=b
        np.save(a.table,table)
    else:
        table=np.load(a.table,mmap_mode='r');N=len(table)
        curve=Periodic(json.loads(a.source.read_text()));K=a.degree
        jobs=[(a.table,N,K,k,str(2*R.pi()/curve.T)) for k in list(range(-K,K+1))+[None]]
        with ProcessPoolExecutor(a.workers) as pool:
            rows=list(pool.map(column,jobs))
        result=certify(rows,K,curve,table)
        print(result,flush=True)
        a.out.write_text(json.dumps(result)+'\n')
