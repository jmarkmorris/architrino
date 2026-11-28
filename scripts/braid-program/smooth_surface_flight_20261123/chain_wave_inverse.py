"""Finite Fourier derivative and complement estimates in periodic acceleration coordinates."""
import argparse
import json
import numpy as np
from scipy.linalg import svdvals
from chain_wave_floquet import selected,weights,Floquet
from chain_wave_free import shape,path_values
from search import OUT


def omega_column(c,w,rows,Q):
    phase=2*np.pi*np.arange(Q)/Q;m=len(c)//2
    A=np.zeros((m,Q));Aw=np.zeros_like(A)
    for i,j,tau,*_ in rows:
        if not i:continue
        ph=phase-w*tau;u=path_values(c[j+m:j+m+1],ph,1.,1)[:,0]
        a=path_values(c[j+m:j+m+1],ph,1.,2)[:,0]
        n=np.sign(i-j);D=1-n*w*u;rho=(-1.)**(i+j)/(1+tau*tau)**1.5;G=1-3*tau*tau/(1+tau*tau)
        A[i-1]+=rho*n*tau/D
        Aw[i-1]+=rho*((G*tau*u+tau*u)/D**2-tau*w*a*tau/D**3)
    return 2*A/w**3-Aw/w**2


def hilbert(rec,K,Q):
    c=shape(np.array(rec['c']));w=rec['w'];m=len(c)//2;rows=weights(c,w,Q)
    e=Floquet(rows,w,m,K,'axial','odd');n=e.n;hs=e.F;dim=e.dim+1
    D=np.ones(n);D[hs!=0]=-1./hs[hs!=0]**2
    M=np.zeros((dim,dim),complex)
    M[:-1,:-1]=e.matrix(0.)*np.tile(D,m)[None,:]/w**2
    fc=omega_column(c,w,rows,Q)
    M[:-1,-1]=(np.fft.fft(fc,axis=1)[:,hs%Q]/Q).flatten()
    M[-1,K+1]=1j/np.sqrt(2);M[-1,K-1]=-1j/np.sqrt(2)
    # Numerically evaluate the squared high-frequency images of fixed unit
    # basis vectors using Parseval. No stability claim uses this float screen.
    theta=2*np.pi*np.arange(Q)/Q
    loc=np.exp(1j*theta[:,None]*hs)
    high=np.zeros((m,dim))
    for i in range(1,m+1):
        columns=np.zeros((Q,dim),complex);columns[:,-1]=fc[i-1]
        for a,j,tau,H,W,T in rows:
            if a!=i:continue
            sl=slice((i-1)*n,i*n);columns[:,sl]-=H[:,None]*loc*D/w**2
            if j:
                sl=slice((abs(j)-1)*n,abs(j)*n)
                E=np.exp(1j*(theta-w*tau)[:,None]*hs)*np.sign(j)*D
                columns[:,sl]+=(H[:,None]-1j*w*hs*W[:,None])*E/w**2
        fft=np.fft.fft(columns,axis=0)/Q;fft[hs%Q]=0
        high[i-1]=np.sum(abs(fft)**2,axis=0)
    Hbound=[];Wbound=[]
    for i in range(1,m+1):
        Hbound.append(sum(np.max(abs(H)) for a,j,tau,H,W,T in rows if a==i))
        Wbound.append(sum(np.max(abs(W)) for a,j,tau,H,W,T in rows if a==i and j))
    return M,float(np.sqrt(high.sum())),Hbound,Wbound


def report(K,Q):
    rec=selected();M,hi,H,W=hilbert(rec,K,Q)
    s=svdvals(M);B=np.linalg.inv(M);fro=float(np.linalg.norm(B));op=1/s[-1];v=rec['speed_bound'];w=rec['w']
    comp=np.sqrt((1+v)/(1-v));tail=np.hypot(*H)*(1+comp)/(w*(K+1))**2+np.hypot(*W)*comp/(w*(K+1))
    print(json.dumps(dict(K=K,Q=Q,min_s=float(s[-1]),inverse=float(op),inverse_Frob=fro,
          high_image_HS=hi,tail=tail,contraction_product_plus_tail=hi*tail*op+tail,H=H,W=W)),flush=True)


def controls():
    # The normalized acceleration derivative at a static triple agrees with
    # direct differentiation of the static balance and an independent phase column.
    c=np.array([[.5,.05,.013],[1.2,-.02,.033]])
    cc=shape(c);w=.9;Q=27;rows=weights(cc,w,Q)
    def rhs(w0):
        rr=weights(cc,w0,Q);out=np.zeros((2,Q))
        phase=np.arange(Q)*2*np.pi/Q
        for i,j,t,*_ in rr:
            if i:
                ph=phase-w0*t;n=np.sign(i-j)
                v=path_values(cc[j+2:j+3],ph,w0,1)[:,0]
                out[i-1]+=(-1.)**(i+j)*n*t/((1+t*t)**1.5*(1-n*v))
        return -out/w0**2
    d=2e-5;err=np.max(abs((rhs(w+d)-rhs(w-d))/(2*d)-omega_column(cc,w,rows,Q)))
    assert err<3e-9
    print(json.dumps(dict(controls='pass',frequency_column_error=err)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','screen']);p.add_argument('--degree',nargs='*',type=int,default=[12,24,40,64]);p.add_argument('--q',type=int,default=1024);a=p.parse_args();controls()
    if a.mode=='screen':
        for K in a.degree:report(K,a.q)
