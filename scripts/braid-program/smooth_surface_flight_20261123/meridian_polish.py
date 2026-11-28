"""Mixed-precision Fourier Newton iteration generating proposals for independent certification."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import lu_factor,lu_solve
from meridian_certificate import R,Z,ctx,fourier,poly,jet,emit,length,dot,controls,OUT
from choreo import compute,basis
def residual(c,w,m,twist,Q):
    C=fourier(c);pol=poly(C);theta=[2*R.pi()*j/Q for j in range(Q)];P=[Z(0,t).exp() for t in theta]
    X=[jet(pol,p,0) for p in P];rr=[[y for y in jet(pol,p,2)] for p in P]
    t=np.arange(Q)*2*np.pi/Q;co=np.array(C,complex)
    x=np.vstack([np.polynomial.polynomial.polyval(np.exp(1j*t),row).real for row in co]).T
    for plane in range(m//2+1):
        ang=2*R.pi()*plane/m;ca,sa=ang.cos(),ang.sin();cf,sf=float(ca),float(sa);flip=(-1)**plane;mult=1 if plane in (0,m//2) else 2
        for sheet in (0,1):
            if plane==0 and sheet==0:continue
            sign=(-1)**sheet;sg=twist**plane*sign*mult
            phase=t+sheet*np.pi;ds=np.zeros(Q)
            for _ in range(16):
                z=np.exp(1j*(phase-float(w)*ds));p0,p1=[np.polynomial.polynomial.polyval(z,row).real for row in co]
                ds=np.sqrt((x[:,0]-cf*p0)**2+(sf*p0)**2+(x[:,1]-flip*p1)**2)
            for j,(p,xx,d0) in enumerate(zip(P,X,ds)):
                d=R(float(d0))
                for _ in range(2):
                    z=p*sign*Z(0,-w*d).exp();v=emit(jet(pol,z,1),ca,sa,flip);y=emit(jet(pol,z,0),ca,sa,flip)
                    r=[xx[0]-y[0],-y[1],xx[1]-y[2]];nr=length(r);D=1-w*dot(r,v)/nr;d=(d-(d-nr)/D).mid()
                sc=sg/(w*w*D*(1+nr*nr)**R('1.5'));rr[j][0]-=sc*r[0];rr[j][1]-=sc*r[2]
    return [[z/Q for z in Z.dft(list(col))] for col in zip(*rr)]
def normcoords(ft,K):
    s=np.sqrt(2)
    return np.array([float(ft[0].real)]+[v for k in range(1,K+1) for v in [s*float(ft[k].real),-s*float(ft[k].imag)]])
def jacobian(rec,K):
    c=np.array(rec['c'],float);w=float(rec['w']);H=min(96,(len(c[0])-1)//2);c=c[:,:2*H+1].copy()
    Q=4*H+7;t=np.arange(Q)*2*np.pi/Q
    status,raw,J,_=compute(rec['m'],rec['twist'],H,c,w,t);assert status==0
    n=2*K+1;idx=np.r_[np.arange(n),np.arange(n)+c.shape[1],J.shape[-1]-1];U=-J[:,:,idx]/w**2;U[:,:,-1]+=2*raw/w**3
    D=np.r_[1.,np.repeat(-np.sqrt(2)/np.arange(1,K+1)**2,2)];U[:,:,:-1]*=np.tile(D,2)
    B=basis(K,t)[0];B[:,1:]*=np.sqrt(2);A=np.vstack((np.einsum('qt,qic->itc',B,U).reshape(-1,len(idx))/Q,np.zeros(len(idx))));A[-1,2]=1
    return lu_factor(A)
def info(c,w,rec):
    return dict(m=rec['m'],twist=rec['twist'],c=[[v.mid().str(35,radius=False) for v in row] for row in c],w=w.mid().str(35,radius=False))
def run(rec,K,H,Q,iterations,dest):
    lu=jacobian(rec,K);c=[[R(v) for v in row]+[R(0)]*(2*H+1-len(row)) for row in rec['c']];w=R(rec['w']);n=2*K+1;root2=np.sqrt(2)
    for step in range(iterations):
        ft=residual(c,w,rec['m'],rec['twist'],Q)
        norms=np.array([normcoords(vals,H) for vals in ft]);f=np.r_[norms[:,:n].flatten(),0.]
        correction=norms.copy();low=lu_solve(lu,f);correction[:,:n]=low[:-1].reshape(2,n);correction[0,2]=0.
        print(json.dumps(dict(iteration=step,defect=np.linalg.norm(norms),low_update=np.linalg.norm(low),edge=np.max(abs(norms[:,-6:])))),flush=True)
        for j in range(2):
            c[j][0]-=R(float(correction[j,0]))
            for k in range(1,H+1):
                for idx in [2*k-1,2*k]:c[j][idx]+=R(float(correction[j,idx]*root2/(k*k)))
        w-=R(float(low[-1]));dest.write_text(json.dumps(info(c,w,rec),indent=2)+'\n')
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','polish']);p.add_argument('--input',type=Path);p.add_argument('--out',type=Path);p.add_argument('--K',type=int,default=36);p.add_argument('--degree',type=int,default=224);p.add_argument('--Q',type=int,default=1024);p.add_argument('--iterations',type=int,default=10);p.add_argument('--bits',type=int,default=128);a=p.parse_args();ctx.prec=a.bits
    controls();s=[Z(0)]*7;s[2]=Z(2,-3);nc=normcoords(s,3);assert np.allclose(nc[[3,4]],[2*np.sqrt(2),3*np.sqrt(2)])
    print('Known orthonormal projection passed before refinement.',flush=True)
    if a.mode=='polish':run(json.loads(a.input.read_text(),parse_float=str),a.K,a.degree,a.Q,a.iterations,a.out)
if __name__=='__main__':main()
