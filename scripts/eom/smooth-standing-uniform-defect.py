"""Uniform defect bound for the represented periodic five-member line waveform."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from math import pi
from pathlib import Path

from flint import arb,ctx
import numpy as np

ctx.prec=144


def load(path):
    r=json.loads(path.read_text())
    c=[[arb(float(v)) for v in row] for row in r['c']]
    return c,arb(float(r['w']))


def basis(c,angle):
    sn,cs=angle.sin_cos();s,co=arb(0),arb(1);out=[co]
    for k in range((len(c[0])-1)//2):
        s,co=s*cs+co*sn,co*cs-s*sn
        out.extend([co,s])
    return out


def transform(coeff,bb):return sum((a*b for a,b in zip(coeff,bb)),arb(0))


def deriv(row,w):
    out=[arb(0)]
    for n in range(1,len(row)//2+1):out.extend([n*w*row[2*n],-n*w*row[2*n-1]])
    return out


def envelope(c,k,strip=arb(0)):
    return max((abs(row[0]) if k==0 else arb(0))+sum(
        (abs(row[2*j-1])+abs(row[2*j]))*j**k*(j*strip).exp() for j in range(1,len(row)//2+1)) for row in c)


def geometry(path,N):
    c,w=load(path);sigma=arb(1)/16;disk=arb(2)/25
    strip=arb(3)/20
    P=envelope(c,1,strip);q=w*P
    assert sigma+w*disk<strip and 2*P*sigma+q*disk<disk and q<1
    dmax=2*envelope(c,0)+disk
    M=w**2*envelope(c,2,strip)+4*dmax/((1-disk)**3*(1-q))
    trunc=8*M*(-sigma*(N//4+1)).exp()/(1-(-sigma).exp())
    return dict(strip_width=float(sigma),source_strip=float(strip),root_disk=float(disk),
                strip_slope_upper=float(q.upper()),strip_defect_upper=float(M.upper()),
                reconstruction_tail_error=float(trunc.upper()))


def sample(arg):
    path,N,j0,j1=arg;c,w=load(path)
    dc=[deriv(a,w) for a in c];ddc=[deriv(a,w) for a in dc]
    q=w*envelope(c,1);acc=w*w*envelope(c,2)
    ns=np.arange(1,len(c[0])//2+1)
    f=np.array([[float(z) for z in a] for a in c])
    wf=float(w);m=len(ns)
    # Root locators below supply only trial values. Their residuals are
    # recomputed with Arb and the true roots follow by the strict speed bound.
    js=np.arange(j0,j1);angles=2*np.pi*js/N;arc=np.outer(angles,ns)
    values=f[:,0]+np.einsum('ij,kj->ik',np.cos(arc),f[:,1::2])+np.einsum('ij,kj->ik',np.sin(arc),f[:,2::2])
    roots={}
    members=[(1,-1),(0,-1),(0,0),(0,1),(1,1)]
    for i in [3,4]:
        for j,(row,sign) in enumerate(members):
            if i==j:continue
            direc=1 if i>j else -1
            x=values[:,i-3]
            d=abs(x-sign*values[:,row]);h0=f[row,0]
            for _ in range(9):
                phase=(angles-wf*d)[:,None]*ns[None,:]
                C=np.cos(phase);S=np.sin(phase)
                src=sign*(h0+np.einsum('ij,j->i',C,f[row,1::2])+np.einsum('ij,j->i',S,f[row,2::2]))
                v=sign*wf*(np.einsum('ij,j->i',C,f[row,2::2]*ns)-np.einsum('ij,j->i',S,f[row,1::2]*ns))
                d-=(d-direc*(x-src))/(1-direc*v)
            roots[i,j]=d
    worst=[arb(0),arb(0)]
    lower_gap=arb(5)
    for idx,jj in enumerate(js):
        theta=2*arb.pi()*int(jj)/N
        bb=basis(c,theta)
        xpos=[transform(a,bb) for a in c]
        lower_gap=min(lower_gap,xpos[0],xpos[1]-xpos[0])
        for i in [3,4]:
            expected=transform(ddc[i-3],bb);total=arb(0)
            for j,(row,sign) in enumerate(members):
                if i==j:continue
                n=1 if i>j else -1
                guess=arb(float(roots[i,j][idx]));bs=basis(c,theta-w*guess)
                src=sign*transform(c[row],bs);vel=sign*transform(dc[row],bs)
                residual=guess-n*(xpos[i-3]-src)
                radius=abs(residual)/(1-q)
                if not (radius<arb('1e-11') and guess-radius>0):raise ArithmeticError('trial root not isolated')
                d=(guess-radius).union(guess+radius)
                v=(vel-acc*radius).union(vel+acc*radius)
                den=1+d*d
                total+=((-1)**(i+j))*n*d/(den*den.sqrt()*(1-n*v))
            worst[i-3]=max(worst[i-3],abs(expected-total).upper())
    return dict(begin=j0,end=j1,worst=[float(a.upper()) for a in worst],
                gap_lower=float((lower_gap-2*envelope(c,1)*arb.pi()/N).lower()))


def controls():
    c=[[arb(2),arb(1),arb(0)],[arb(0),arb(0),arb(1)]]
    theta=arb.pi()/3
    assert transform(c[0],basis(c,theta)).contains(arb(5)/2)
    assert transform(deriv(c[0],arb(2)),basis(c,theta)).overlaps(-arb(3).sqrt())
    # Degree-one Fejer pair reproduces the sinusoid from a grid of length 8.
    t=.713;j=np.arange(8)*np.pi/4
    def Fejer(degree):return np.abs(np.sum(np.exp(1j*np.outer(t-j,np.arange(degree))),axis=1))**2/degree
    Q=2*Fejer(2)-Fejer(1)
    assert abs(np.sum(np.cos(j)*Q)/8-np.cos(t))<3e-15
    print('Exact first harmonic, its physical derivative, and discrete Fejer reconstruction passed')


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--record',type=Path);p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=4)
    p.add_argument('--N',type=int,default=4096);p.add_argument('--block',type=int,default=64)
    a=p.parse_args()
    if a.controls:controls();return
    if a.N%4:raise ValueError('oversampling requires a multiple of four')
    cfg=geometry(a.record,a.N)
    jobs=[(a.record,a.N,i,min(i+a.block,a.N)) for i in range(0,a.N,a.block)]
    with ProcessPoolExecutor(a.workers) as pool:
        samples=list(pool.map(sample,jobs))
    bounds=[3*max(r['worst'][i] for r in samples)+cfg['reconstruction_tail_error'] for i in range(2)]
    # Round the reported decimal upper bounds up beyond conversion error.
    cfg.update(N=a.N,per_positive_member_max=[float(np.nextafter(x*(1+1e-12),np.inf)) for x in bounds],
               all_phase_adjacent_gap_lower=min(r['gap_lower'] for r in samples)-1e-12,
               samples=samples)
    if cfg['all_phase_adjacent_gap_lower']<=0:raise ArithmeticError('ordering unresolved')
    a.out.write_text(json.dumps(cfg,indent=2)+'\n');print({k:v for k,v in cfg.items() if k!='samples'})


if __name__=='__main__':main()
