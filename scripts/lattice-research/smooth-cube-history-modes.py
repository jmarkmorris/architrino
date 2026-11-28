"""Spatial field Fourier coefficients from the source spherical-emission history."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import k1,spherical_jn

MODES=np.array([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,2),(2,1,-1)])

def transform(path,L,T,degree):
    z=np.genfromtxt(path,delimiter=',',names=True);N=int(z['site'].max())+1
    t=np.unique(z['t']);k=np.where(abs(t-T)<1e-10)[0][0];t=t[:k+1]
    x=np.stack([z[c].reshape(-1,N)[:k+1] for c in 'xyz'],axis=2)
    v=np.stack([z['v'+c].reshape(-1,N)[:k+1] for c in 'xyz'],axis=2)
    q=z['p'][:N];xi,weight=leggauss(degree);h=np.diff(t);a=(1+xi)/2
    pos=(1+2*a[None,:,None,None])*(1-a[None,:,None,None])**2*x[:-1,None]
    pos+=a[None,:,None,None]*(1-a[None,:,None,None])**2*h[:,None,None,None]*v[:-1,None]
    pos+=a[None,:,None,None]**2*(3-2*a[None,:,None,None])*x[1:,None]
    pos+=a[None,:,None,None]**2*(a[None,:,None,None]-1)*h[:,None,None,None]*v[1:,None]
    age=T-(t[:-1,None]+h[:,None]*a);weights=h[:,None]*weight/2;out=[]
    for n in MODES:
        kvec=2*np.pi/L*n;m=np.linalg.norm(kvec)
        if m==0:out.append(np.zeros(3,dtype=complex));continue
        ph0=np.exp(-1j*np.einsum('jd,d->j',x[0],kvec));ph=np.exp(-1j*np.einsum('tnjd,d->tnj',pos,kvec))
        rho0=np.dot(q,ph0);delta=np.einsum('j,tnj->tn',q,ph-ph0)
        kernel=age**3/(1+age**2)**1.5*spherical_jn(1,m*age)
        amp=-4j*np.pi/L**3*(k1(m)*rho0+np.sum(weights*kernel*delta));out.append(amp*kvec/m)
    return np.array(out)


def controls():
    x,w=leggauss(32)
    for k in (.2,1.4,9):
        moment=2*np.pi*np.sum(w*x*np.exp(-1j*k*x))
        assert abs(moment+4j*np.pi*spherical_jn(1,k))<2e-14
    print('Three spherical-emission angular integrals recover the signed j1 kernel.')


def compare(traj,L,T,probes,degree):
    truth=transform(traj,L,T,degree);fine=transform(traj,L,T,degree+3)
    out={'L':L,'T':T,'quadrature_delta':float(np.max(abs(truth-fine))),'modes':MODES.tolist(),'real':truth.real.tolist(),'imag':truth.imag.tolist(),'probes':[]}
    for path in probes:
        with path.open() as f:rows=list(csv.DictReader(f))
        arr=np.array([[complex(float(r['real_'+c]),float(r['imag_'+c])) for c in 'xyz'] for r in rows]);assert arr.shape==truth.shape
        n=MODES[1:];u=n/np.linalg.norm(n,axis=1)[:,None];trans=arr[1:]-u*np.sum(arr[1:]*u,axis=1)[:,None]
        out['probes'].append(dict(path=path.name,max_complex_error=float(np.max(abs(arr-truth))),max_transverse=float(np.max(abs(trans))),mean_field=abs(arr[0]).tolist()))
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--trajectory',type=Path);p.add_argument('--side',type=float);p.add_argument('--time',type=float);p.add_argument('--degree',type=int,default=4);p.add_argument('--probes',type=Path,nargs='+');p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:controls()
    else:
        z=compare(a.trajectory,a.side,a.time,a.probes,a.degree);print(z['quadrature_delta'],z['probes'],flush=True)
        with a.out.open('x') as f:json.dump(z,f,indent=2)
