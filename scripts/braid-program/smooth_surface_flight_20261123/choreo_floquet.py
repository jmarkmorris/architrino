"""Delayed Floquet characteristic matrices on the symmetry sectors of periodic meridional motion."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import warnings
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import solve,svd
from choreo import OUT,PI,unpack
from choreo_free import embedding,complex_coefficients,curve,controls as free_controls


def retarded_table(rec,Q):
    c,w,_=unpack(rec['H'],np.array(rec['pars']));C=complex_coefficients(c);m=rec['m']
    E,q=embedding(m,rec['twist']);phase=2*PI*np.arange(Q)/Q
    size=2*np.linalg.norm(np.sum(abs(C),axis=1))+1e-7
    rows=[];Hsum=np.zeros((2,Q,3,3));I=np.eye(3)
    for i in [0,1]:
        x=curve(C,E[i],phase)
        for j,e in enumerate(E):
            if i==j:continue
            lo=np.zeros(Q);hi=np.full(Q,size)
            for _ in range(52):
                mid=(lo+hi)/2
                gap=mid-np.linalg.norm(x-curve(C,e,phase-w*mid),axis=1)
                lo=np.where(gap<0,mid,lo);hi=np.where(gap>=0,mid,hi)
            tau=(lo+hi)/2;ph=phase-w*tau
            r=x-curve(C,e,ph);v=w*curve(C,e,ph,1);acc=w*w*curve(C,e,ph,2)
            n=r/tau[:,None];nv=np.sum(n*v,axis=1);D=1-nv
            f=q[i]*q[j]/((1+tau*tau)**1.5*D)
            d2=1+tau*tau;perp=v-nv[:,None]*n;pv=v-(3*tau*nv/d2)[:,None]*r
            outer=lambda a,b:np.einsum('qi,qj->qij',a,b)
            h=I[None,:,:]-3*outer(r,r)/d2[:,None,None]+outer(pv,n)/D[:,None,None]
            vr=perp/tau[:,None]+(np.sum(perp*v,axis=1)/tau-np.sum(n*acc,axis=1))[:,None]*n/D[:,None]
            h=f[:,None,None]*(h+outer(r,vr)/D[:,None,None]);ww=f[:,None,None]*outer(r,n)/D[:,None,None]
            Hsum[i]+=h
            cp,sp=np.cos(e[0]),np.sin(e[0])
            T=np.array([[cp,-sp,0],[sp,cp,0],[0,0,e[1]]])
            rows.append((i,j%2,j//2,tau,np.einsum('qij,jk->qik',h,T),np.einsum('qij,jk->qik',ww,T)))
    return w,m,Hsum,rows


class Floquet:
    def __init__(self,table,degree,k):
        self.w,m,Hsum,rows=table
        self.F=np.arange(-degree,degree+1);self.n=len(self.F);self.dim=6*self.n
        self.Q=Hsum.shape[1]
        self.idx=(self.F[:,None]-self.F[None,:])%self.Q
        idx=self.idx
        self.base=np.zeros((2,self.n,3,2,self.n,3),complex)
        for i in [0,1]:
            hj=np.fft.fft(Hsum[i],axis=0)/self.Q
            self.base[i,:,:,i,:,:]=-hj[idx].transpose(0,2,1,3)
        self.base=self.base.reshape(self.dim,self.dim)
        self.harm=np.tile(np.repeat(self.F,3),2)
        self.rows=[]
        for i in [0,1]:
            for j in [0,1]:
                sel=[r for r in rows if r[0]==i and r[1]==j]
                if not sel:continue
                tau=np.stack([r[3] for r in sel])
                phase=np.array([np.exp(2j*PI*k*r[2]/m) for r in sel])
                H=np.stack([r[4] for r in sel])*phase[:,None,None,None]
                W=np.stack([r[5] for r in sel])*phase[:,None,None,None]
                # Precompute the Fourier basis at each physical emission time, leaving
                # only a common scalar exponential at each new candidate growth rate.
                harmonics=np.exp(-1j*self.w*tau[:,:,None]*self.F[None,None,:])
                T=harmonics[:,:,:,None,None]
                b=(H[:,:,None,:,:]-1j*self.w*self.F[None,None,:,None,None]*W[:,:,None,:,:])*T
                cw=W[:,:,None,:,:]*T
                self.rows.append((i,j,tau,b,cw))

    def matrix(self,lam,der=False):
        out=self.base.copy() if not der else np.zeros_like(self.base)
        z=lam+1j*self.w*self.harm
        out.flat[::self.dim+1]+=2*z if der else z*z
        out=out.reshape(2,self.n,3,2,self.n,3)
        for i,j,tau,B,W in self.rows:
            expo=np.exp(-lam*tau)
            if der:
                coefficient=np.einsum('rq,rqlij->qlij',-tau*expo,B-lam*W)-np.einsum('rq,rqlij->qlij',expo,W)
            else:
                coefficient=np.einsum('rq,rqlij->qlij',expo,B-lam*W)
            ft=np.fft.fft(coefficient,axis=0)/self.Q
            selected=ft[self.idx,np.arange(self.n)[None,:]]
            out[i,:,:,j,:,:]+=selected.transpose(0,2,1,3)
        return out.reshape(self.dim,self.dim)


def polish(engine,z,iterations=12):
    for _ in range(iterations):
        if not (-.1<z.real<1.5 and abs(z.imag)<engine.w):return None
        M=engine.matrix(z);u,s,vh=svd(M,full_matrices=False,check_finite=False)
        v=vh[-1].conj();left=u[:,-1].conj();d=engine.matrix(z,True)
        divisor=np.einsum('i,ij,j->',left,d,v)
        if abs(divisor)<1e-12:return None
        delta=np.einsum('i,ij,j->',left,M,v)/divisor
        if abs(delta)>.4:delta=delta*.4/abs(delta)
        z-=delta
        if abs(delta)<1e-10:
            M=engine.matrix(z);u,s,vh=svd(M,full_matrices=False,check_finite=False)
            if s[-1]>1e-7:return None
            return z,float(s[-1]),vh[-1].conj().reshape(2,engine.n,3)
    return None


def initial_roots(engine):
    # Beyn contour moments propose roots; every output must subsequently pass
    # direct characteristic residual and higher-harmonic/phase refinement.
    rng=np.random.default_rng(771);nr=12
    probe=rng.standard_normal((engine.dim,nr))+1j*rng.standard_normal((engine.dim,nr))
    m0=np.zeros_like(probe);m1=np.zeros_like(probe)
    w=engine.w
    corners=[.002-.505j*w,.6-.505j*w,.6+.505j*w,.002+.505j*w,.002-.505j*w]
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        for a,b in zip(corners,corners[1:]):
            nseg=13 if a.real!=b.real else 28
            dz=(b-a)/nseg
            for j in range(nseg):
                z=a+dz*(j+.5)
                val=solve(engine.matrix(z),probe,check_finite=False)*dz/(2j*PI)
                m0+=val;m1+=val*z
    u,s,vh=svd(m0,full_matrices=False,check_finite=False)
    rank=min(nr,int(np.sum(s>s[0]*3e-5)))
    small=np.einsum('in,ij,mj->nm',u[:,:rank].conj(),m1,vh[:rank].conj())/s[:rank][None,:]
    seeds=list(np.linalg.eigvals(small))
    seeds.extend(complex(re,im*w) for re in [.015,.12,.26] for im in [0.,.17,-.21,.42,-.46])
    out={}
    for z in seeds:
        r=polish(engine,z)
        if r is not None and .001<r[0].real<.6 and abs(r[0].imag)<=.505*w:
            out[(round(r[0].real,6),round(r[0].imag,6))]=r
    return sorted(out.values(),key=lambda t:t[0].real,reverse=True)


def sector(index,rec,k,wide=False):
    low=3;Q=49 if not wide else 97
    e=Floquet(retarded_table(rec,Q),low,k)
    roots=initial_roots(e)
    records=[dict(values=[[low,Q,z.real,z.imag,res]],vector=v) for z,res,v in roots[:4]]
    for H,Q in [(5,65),(8,97),(12,127)]:
        if not records:break
        e=Floquet(retarded_table(rec,Q),H,k)
        for record in records:
            last=record['values'][-1];r=polish(e,complex(last[2],last[3]))
            if r is None:continue
            z,s,v=r;record['values'].append([H,Q,z.real,z.imag,s]);record['vector']=v
    for r in records:
        v=r.pop('vector');r['coeff_real']=v.real.tolist();r['coeff_imag']=v.imag.tolist()
    return dict(index=index,k=k,roots=records)


def controls():
    free_controls()
    # Constant vertical opposite displacements of a stationary like pair give
    # lambda² = g(1+exp(-lambda*d)) in the antisymmetric vertical coordinate.
    Q=17;d=1.4;g=(1+d*d)**-1.5;A=np.zeros((2,Q,3,3));A[:,:,2,2]=g
    W=np.zeros((Q,3,3));H=np.zeros_like(W);H[:,2,2]=g
    e=Floquet((.61,1,A,[(0,1,0,np.full(Q,d),H,W),(1,0,0,np.full(Q,d),H,W)]),2,0)
    l=brentq(lambda l:l*l-g*(1+np.exp(-d*l)),0,1,xtol=1e-15)
    v=np.zeros((2,5,3));v[0,2,2]=1;v[1,2,2]=-1;v=v.flatten()
    err=np.linalg.norm(np.einsum('ij,j->i',e.matrix(l),v));expect=(2*l+d*g*np.exp(-d*l))*v
    derivative=np.linalg.norm(np.einsum('ij,j->i',e.matrix(l,True),v)-expect)
    ans=polish(e,l+.004+.002j)
    assert err<1e-13 and derivative<1e-13 and ans is not None and abs(ans[0]-l)<1e-10
    print(json.dumps(dict(controls='pass',known_delayed_mode=l,matrix_residual=err,
                     known_derivative_error=derivative,polished_error=abs(ans[0]-l))),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','scan','more'])
    p.add_argument('--workers',type=int,default=5);args=p.parse_args();controls()
    if args.mode=='controls':return
    rows=[json.loads(l) for l in (OUT/'choreo-final.jsonl').open()]
    jobs=[]
    for r in rows:
        z=r['refinements'][-1];m=z['m']
        ks=[0,m//2] if args.mode=='scan' else list(range(1,m//2))
        jobs.extend((r['index'],z,k) for k in ks)
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'choreo-floquet-{args.mode}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(sector,*j) for j in jobs]
        for i,f in enumerate(as_completed(fs)):
            r=f.result();dest.write(json.dumps(r)+'\n')
            print(i+1,len(fs),r['index'],r['k'],[z['values'][-1][2:4] for z in r['roots']],flush=True)


if __name__=='__main__':main()
