"""Count growing exponents of the actual crossing quartet inside a complex disk.

Columns of a cubic matrix polynomial enclose the projected delayed variational
operator on the boundary. The complement and analytic truncation are bounded
separately. Eigenfunctions have no imposed reflection or time-phase restriction
beyond the named invariant member-exchange sector.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path

import numpy as np
from flint import arb as R, acb as C, acb_mat, ctx
from crossing_quartet_enclosure import Periodic,ZERO,ONE,up

ctx.prec=88
DEG=3


def compress_table(source,old,out,channel,N):
    curve=Periodic(json.loads(source.read_text()))
    src=np.load(old,mmap_mode='r');step=len(src)//N
    assert len(src)==step*N
    result=[]
    for i in range(N):
        block=src[step*i:step*(i+1)]
        box=(R(i)/N).union(R(i+1)/N);signs=curve.signs(box)
        row=[]
        for j,(geom,shift) in enumerate(((1,ONE/2),(-1,ZERO),(-1,ONE/2))):
            vals=[]
            for off in (0,2,4):
                vv=block[:,6*j+off];rr=block[:,6*j+off+1]
                lo=math.nextafter(float((vv-rr).min()),-math.inf)
                hi=math.nextafter(float((vv+rr).max()),math.inf)
                vals.append(R(lo).union(R(hi)))
            s,H,W=vals
            d=curve.T*(box+shift-s)
            if channel=='transverse':
                v=geom*curve.at(s,1)/curve.T
                H=(-1 if j<2 else 1)*(1+d**2)**R('-1.5')/(1-signs[j]*v)
                W=ZERO
            for val in (s,d,H,W):
                c=float(val.mid())
                row.extend((c,up(val-R(c))))
        result.append(row)
    np.save(out,np.array(result))


def packed(c):
    return [str(c.real),str(c.imag)]


def column(job):
    path,K,k,ctext,diag,rtext,wtext,hp,parity=job
    c=C(R(ctext),R(diag));r=R(rtext);w=R(wtext);T=2*R.pi()/w
    lmax=abs(c)+r
    data=np.load(path,mmap_mode='r');N=len(data);dtheta=R.pi()/N
    I=ONE if k==0 else -ONE/(k*k)
    vals=[[] for _ in range(DEG+1)]
    err2=ZERO;trunc2=ZERO
    for i,row in enumerate(data):
        th=R.pi()*(2*i+1)/N
        present=C(0,k*th).exp()
        total=[C(0)]*(DEG+1);err=ZERO;trunc=ZERO
        for j,scalar in enumerate((hp,parity,hp*parity)):
            s,ds,d,dd,H,dH,W,dW=map(lambda x:R(float(x)),row[j*8:j*8+8])
            phase=C(0,2*R.pi()*k*s).exp()
            Hm=H.abs_upper();Wm=W.abs_upper()
            total[0]-=H*present
            maxden=(Hm+(lmax+abs(k)*w)*Wm)
            assert d-dd>R('-.01') and d+dd<R('2.74')
            # Real part of lambda is positive; slightly negative upper-bound
            # signed trial lags near the fixed seam are covered by 1.005.
            gain=R('1.005')
            err+=dH+Hm*abs(k)*dtheta+gain*(dH+(lmax+abs(k)*w)*dW+
                  maxden*(abs(k)*2*R.pi()*ds+lmax*dd))
            factor=scalar*(-c*d).exp()*phase
            g=H-(c+C(0,k*w))*W
            p=ONE;last=ZERO
            for m in range(DEG+1):
                total[m]+=factor*(g*p-r*W*last)
                last=p;p=p*(-r*d)/(m+1)
            z=r*abs(d)
            tail=(z.exp()*z**(DEG+1)/math.factorial(DEG+1))
            trunc+=gain*((Hm+(abs(c)+abs(k)*w)*Wm)*tail+
                         r*Wm*z.exp()*z**DEG/math.factorial(DEG))
        for m in range(DEG+1):vals[m].append(total[m]*I/w**2)
        err2+=err**2;trunc2+=trunc**2
    rows=[]
    for f in vals:
        fft=C.dft(f)
        energy=sum(abs(z)**2 for z in f)/N
        low=[]
        for ell in range(-K,K+1):
            a=R.pi()*ell/N
            cf=fft[ell%N]/N*(a.sin()/a if ell else ONE)*C(0,-a).exp()
            energy-=abs(cf)**2
            low.append(packed(cf))
        rows.append(dict(low=low,high=up(max(ZERO,energy.upper()).sqrt())))
    diag_terms=[(c+C(0,k*w))**2*I/w**2,2*r*(c+C(0,k*w))*I/w**2,r*r*I/w**2,ZERO]
    return dict(k=k,rows=rows,diagonal=[packed(C(v)) for v in diag_terms],
                step=up((err2/N).sqrt()*abs(I)/w**2),trunc=up((trunc2/N).sqrt()*abs(I)/w**2))


def frob(m):
    return sum(abs(m[i,j])**2 for i in range(m.nrows()) for j in range(m.ncols())).sqrt()


def unpack(v):
    return C(R(v[0]),R(v[1]))


def poly(m,z):
    v=m[-1]
    for M in reversed(m[:-1]):v=M+v*z
    return v


def certify(args,results):
    K=args.degree;n=2*K+1
    m=[acb_mat(n,n) for _ in range(DEG+1)]
    s=ZERO
    for degree,M in enumerate(m):
        e=ZERO
        for j,row in enumerate(results):
            v=row['rows'][degree]
            for i,cf in enumerate(v['low']):M[i,j]=unpack(cf)
            M[j,j]+=unpack(row['diagonal'][degree])
            e+=R(v['high'])**2
        s+=e.sqrt()
    step=sum(R(v['step'])**2 for v in results).sqrt()
    trunc=sum(R(v['trunc'])**2 for v in results).sqrt()
    orbit=R('.00006') # 20,000 times the proved phase-acceleration and frequency error.
    e=step+trunc+orbit
    s+=e
    mat=np.load(args.table,mmap_mode='r')
    H=sum(R(float((abs(mat[:,8*i+4])+mat[:,8*i+5]).max()))+R('1e-14') for i in range(3))
    W=sum(R(float((abs(mat[:,8*i+6])+mat[:,8*i+7]).max()))+R('1e-14') for i in range(3))
    u=abs(C(R(args.real),R(args.imag)))+R(args.radius);w=R('1.51')
    pull=R('1.58');gain=R('1.005')
    top=H*(1+pull*gain)/(w*(K+1))**2+W*pull*gain*(1/(w*(K+1))+u/(w*(K+1))**2)+orbit
    tail=top+2*u/(w*(K+1))+(u/(w*(K+1)))**2
    assert tail<1
    # For the Schur complement, high diagonal contributions live only on
    # the high block; the enclosed cross terms are pure field differences.
    diff=e+top*s/(1-tail)
    dp=sum(i*frob(M) for i,M in enumerate(m) if i)
    return m,dp,diff,dict(step=up(step),truncation=up(trunc),orbit=up(orbit),high_from_low=up(s),
                           low_from_high=up(top),high_defect=up(tail),schur_error=up(diff))


def contour_chunk(job):
    source,start,end,N=job
    matrices=[acb_mat([[unpack(v) for v in line] for line in M]) for M in source]
    dets=[];maxi=ZERO
    for j in range(start,end):
        z=C(0,2*R.pi()*j/N).exp()
        p=poly(matrices,z)
        dets.append(packed(p.det()))
        maxi=max(maxi,frob(p.inv()).abs_upper())
    return dets,up(maxi)


def circle(m,dp,diff,N,workers):
    n=m[0].nrows()
    serial=[[[packed(M[i,j]) for j in range(n)] for i in range(n)] for M in m]
    blocks=workers*4
    with ProcessPoolExecutor(workers) as pool:
        out=list(pool.map(contour_chunk,[(serial,i*N//blocks,(i+1)*N//blocks,N) for i in range(blocks)]))
    det=[unpack(v) for chunk,_ in out for v in chunk]
    inv=max(R(x) for _,x in out)
    variation=inv*dp*2*R.pi()/N
    # A segment's determinant differs in angle from its left endpoint by at
    # most n*asin(variation): all eigenvalues of I+E stay in the corresponding disk.
    if not (variation<1 and n*variation.asin()<R.pi()):
        raise ValueError(('contour too coarse',variation,dp,inv))
    exp_range=inv/(1-variation)
    if not exp_range*diff<1:raise ValueError(('Schur comparison',exp_range,diff))
    total=sum((det[(j+1)%N]/d).arg() for j,d in enumerate(det))/(2*R.pi())
    if not total.contains(1) or not total.rad()<R('.01'):raise ValueError(('winding',total))
    return dict(polynomial_count=1,samples=N,grid_inverse=up(inv),analytic_schur_comparison=up(exp_range*diff),
                max_segment_relative_change=up(variation),arg_sum_turns=str(total))


def controls():
    # For the one-mode pencil z-a the disk counts one interior root.
    m=[acb_mat([[C('-.25')]]),acb_mat([[1]])]
    ans=circle(m,ONE,R('.01'),128,1)
    assert ans['polynomial_count']==1
    print('Known scalar polynomial argument count and strict perturbation test passed',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['controls','table','columns','contour'])
    p.add_argument('--source',type=Path);p.add_argument('--base',type=Path);p.add_argument('--table',type=Path)
    p.add_argument('--columns',type=Path);p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=8)
    p.add_argument('--degree',type=int,default=16);p.add_argument('--count',type=int,default=8192)
    p.add_argument('--arcs',type=int,default=1024);p.add_argument('--channel',choices=['axial','transverse'],default='axial')
    p.add_argument('--real',default='.14765');p.add_argument('--imag',default='.20926');p.add_argument('--radius',default='.05')
    p.add_argument('--half',type=int,default=1);p.add_argument('--parity',type=int,default=1)
    a=p.parse_args()
    if a.mode=='controls':controls()
    elif a.mode=='table':compress_table(a.source,a.base,a.table,a.channel,a.count)
    elif a.mode=='columns':
        curve=Periodic(json.loads(a.source.read_text()));w=str(2*R.pi()/curve.T)
        jobs=[(a.table,a.degree,k,a.real,a.imag,a.radius,w,a.half,a.parity) for k in range(-a.degree,a.degree+1)]
        with ProcessPoolExecutor(a.workers) as pool:
            rows=list(pool.map(column,jobs))
        a.columns.write_text(json.dumps(rows)+'\n')
    else:
        m,dp,diff,rec=certify(a,json.loads(a.columns.read_text()))
        rec.update(circle(m,dp,diff,a.arcs,a.workers))
        rec.update(real=a.real,imag=a.imag,radius=a.radius,channel=a.channel)
        print(rec,flush=True);a.out.write_text(json.dumps(rec)+'\n')
