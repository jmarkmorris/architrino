"""Floquet modes and retarded coefficient tables for a free standing collinear waveform."""
import argparse
import json
import warnings
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor,as_completed

import numpy as np
from scipy.linalg import svd,solve

from search import OUT
from chain_wave_free import shape,path_values
from chain_parity import matrix as static_matrix


def selected():
    return json.loads(Path(__file__).with_name('standing_five_waveform.json').read_text())


def weights(c,w,Q):
    m=(len(c)-1)//2;phase=2*np.pi*np.arange(Q)/Q;rows=[]
    for i in range(m,len(c)):
        x=path_values(c[i:i+1],phase,w)[:,0]
        for j in range(len(c)):
            if i==j:continue
            n=np.sign(i-j);lo=np.zeros(Q);hi=np.full(Q,2*np.max(np.sum(abs(c),axis=1))+1e-9)
            for k in range(50):
                tau=(lo+hi)/2;ph=phase-w*tau;u=path_values(c[j:j+1],ph,w)[:,0]
                gap=tau-n*(x-u)
                lo=np.where(gap<0,tau,lo);hi=np.where(gap>=0,tau,hi)
            tau=(lo+hi)/2;ph=phase-w*tau
            v=path_values(c[j:j+1],ph,w,1)[:,0];a=path_values(c[j:j+1],ph,w,2)[:,0]
            d=tau;D=1-n*v;r=n*d;rho=(-1)**(i+j)/(1+d*d)**1.5
            H=rho*((1-3*d*d/(1+d*d))/D**2-r*a/D**3)
            W=rho*d/D**2
            rows.append((i-m,j-m,tau,H,W,rho/D))
    return rows


class Floquet:
    def __init__(self,rows,w,m,K,direction,parity):
        self.parity=parity;self.direction=direction;self.w=w;self.m=m;self.K=K
        self.reps=list(range(int(parity=='odd'),m+1));self.d=len(self.reps)
        self.F=np.arange(-K,K+1);self.n=len(self.F);self.dim=self.n*self.d;self.Q=len(rows[0][2])
        self.idx=(self.F[:,None]-self.F[None,:])%self.Q
        self.base=np.zeros((self.d,self.n,self.d,self.n),complex);self.delays=[]
        for i in self.reps:
            ii=self.reps.index(i);local=0.
            for a,j,tau,H,W,T in rows:
                if a!=i:continue
                if direction=='transverse':H=T;W=np.zeros_like(T)
                local=local+H
                if abs(j) not in self.reps:continue
                s=-1 if j<0 and parity=='odd' else 1
                Z=1j*w*self.F
                e=s*np.exp(-tau[:,None]*Z)
                self.delays.append((ii,self.reps.index(abs(j)),tau,e*(H[:,None]-W[:,None]*Z),e*W[:,None]))
            self.base[ii,:,ii,:]-=(np.fft.fft(local)/self.Q)[self.idx]
        self.base=self.base.reshape(self.dim,self.dim)

    def matrix(self,lam,der=False):
        out=np.zeros_like(self.base) if der else self.base.copy()
        z=lam+1j*self.w*np.tile(self.F,self.d)
        out.flat[::self.dim+1]+=2*z if der else z*z
        blocks=out.reshape(self.d,self.n,self.d,self.n)
        for i,j,tau,B,W in self.delays:
            e=np.exp(-lam*tau)
            C=B-lam*W
            if der:C=-tau[:,None]*C-W
            F=np.fft.fft(e[:,None]*C,axis=0)/self.Q
            blocks[i,:,j,:]+=F[self.idx,np.arange(self.n)[None,:]]
        return out

    def expand(self,v):
        r=np.zeros((2*self.m+1,self.n,3),complex);axis=2 if self.direction=='axial' else 0
        for i,b in zip(self.reps,v.reshape(self.d,self.n)):
            r[self.m+i,:,axis]=b
            if i:r[self.m-i,:,axis]=b*(-1 if self.parity=='odd' else 1)
        pivot=np.argmax(abs(r));r*=np.exp(-1j*np.angle(r.flat[pivot]))
        return r


def polish(engine,z):
    for step in range(30):
        if not(-.05<z.real<3 and abs(z.imag)<1.1*engine.w):return None
        M=engine.matrix(z);u,s,vh=svd(M,full_matrices=False,check_finite=False)
        v=vh[-1].conj();a=u[:,-1].conj()
        divisor=np.einsum('i,ij,j->',a,engine.matrix(z,True),v)
        if abs(divisor)<1e-11:return None
        dz=np.einsum('i,ij,j->',a,M,v)/divisor
        if abs(dz)>.35:dz*=.35/abs(dz)
        z-=dz
        if abs(dz)<8e-12:
            M=engine.matrix(z);u,s,vh=svd(M,full_matrices=False,check_finite=False)
            if s[-1]<1e-8:return z,float(s[-1]),engine.expand(vh[-1].conj())
            return None


def roots(engine):
    rng=np.random.default_rng(290);nr=min(18,engine.dim);P=rng.normal(size=(engine.dim,nr))+1j*rng.normal(size=(engine.dim,nr))
    a0=np.zeros_like(P);a1=np.zeros_like(P);w=engine.w
    c=[.004-.502j*w,1.65-.502j*w,1.65+.502j*w,.004+.502j*w,.004-.502j*w]
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        for a,b in zip(c,c[1:]):
            for t in range(33):
                dz=(b-a)/33;z=a+(t+.5)*dz
                v=solve(engine.matrix(z),P,check_finite=False)*dz/(2j*np.pi)
                a0+=v;a1+=z*v
    u,s,vh=svd(a0,full_matrices=False,check_finite=False);r=max(1,int(np.sum(s>4e-5*s[0])))
    small=np.einsum('in,ij,mj->nm',u[:,:r].conj(),a1,vh[:r].conj())/s[:r]
    seeds=list(np.linalg.eigvals(small))+[complex(x,w*y) for x in [.015,.065,.18,.38,.68,1.15] for y in [0,.12,.28,.46,.5]]
    seen={}
    for seed in seeds:
        val=polish(engine,seed)
        if val is None:continue
        z,s,v=val
        if z.real<=.00008 or abs(z.imag)>.507*w:continue
        if z.imag<-.00001:continue
        seen[(round(z.real,5),round(z.imag,5))]=val
    return sorted(seen.values(),key=lambda t:-t[0].real)


def analyze(direction,parity):
    rec=selected();c=shape(np.array(rec['c']));w=rec['w'];m=len(c)//2
    K=4;Q=83;e=Floquet(weights(c,w,Q),w,m,K,direction,parity)
    proposals=roots(e)
    records=[dict(progress=[[K,Q,z.real,z.imag,sv]],v=v) for z,sv,v in proposals]
    for K,Q in [(7,111),(12,149),(20,211),(32,307)]:
        if not records:break
        e=Floquet(weights(c,w,Q),w,m,K,direction,parity)
        for r in records:
            z=complex(*r['progress'][-1][2:4]);res=polish(e,z)
            if res is None:continue
            z,sv,v=res;r['progress'].append([K,Q,z.real,z.imag,sv]);r['v']=v
    for r in records:
        v=r.pop('v');r.update(root=r['progress'][-1][2:4],real=v.real.tolist(),imag=v.imag.tolist(),residual=r['progress'][-1][-1])
    return dict(direction=direction,parity=parity,modes=records)


def controls():
    # A static configuration separates Fourier harmonics. Its analytical
    # retarded odd-sector matrix is available directly at each shifted rate.
    m=2;c=shape(np.array([[.41,0.,0.],[1.17,0.,0.]]));w=.891;Q=31;K=3
    z=.22+.19j;err=0.;derr=0.
    for direction in ['axial','transverse']:
        e=Floquet(weights(c,w,Q),w,m,K,direction,'odd')
        M=e.matrix(z).reshape(m,e.n,m,e.n);want=np.zeros_like(M)
        for h,k in enumerate(e.F):want[:,h,:,h]=static_matrix([.41,1.17],direction,z+1j*k*w)[0]
        err=max(err,np.max(abs(M-want)))
        delta=1e-5
        derr=max(derr,np.max(abs((e.matrix(z+delta)-e.matrix(z-delta))/(2*delta)-e.matrix(z,True))))
    assert err<9e-14 and derr<4e-10
    print(json.dumps(dict(controls='pass',static_shifted_characteristic_error=err,derivative_difference=derr)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','run']);p.add_argument('--workers',type=int,default=4);args=p.parse_args();controls()
    if args.mode=='run':
        with ProcessPoolExecutor(max_workers=args.workers) as pool,(OUT/'chain-wave-floquet.jsonl').open('w',buffering=1) as dest:
            fs=[pool.submit(analyze,d,p) for d in ['axial','transverse'] for p in ['odd','even']]
            for f in as_completed(fs):
                r=f.result();dest.write(json.dumps(r)+'\n');print(r['direction'],r['parity'],[m['root'] for m in r['modes']],flush=True)
