"""Mixed-precision Floquet eigenfunction proposals for reflected-meridian motions."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import lu_factor,lu_solve,svd
from flint import acb_poly
from meridian_certificate import R,Z,ctx,tables,controls,OUT
from meridian_real_modes import EvenMode
from choreo_floquet import retarded_table

def embed_rec(r):
    c=np.array(r['c'],float);a=c[0,1];H=(c.shape[1]-1)//2
    pars=np.r_[c[:,0],np.log(a),np.log(float(r['w'])),c[0,3:]/a,c[1,1:]/a]
    return dict(m=r['m'],twist=r['twist'],H=H,pars=pars)
def zu(z):return Z(R(float(z.real)),R(float(z.imag)))
def vjet(p,der):
    H=len(p[0])//2
    return [acb_poly([v*Z(0,k-H)**der for k,v in enumerate(row)]) for row in p]
def evalvec(poly,z,H):return [f(z)/(z**H) for f in poly]
def prelow(rec,K,lam):
    Q=max(4*K+31,255);eng=EvenMode(retarded_table(embed_rec(rec),Q),K,1,1)
    for _ in range(5):
        A=eng.M(lam);u,sv,h=svd(A,full_matrices=False);v=h[-1].conj();v/=v[abs(v).argmax()]
        step=1e-6;D=(eng.M(lam+step)-eng.M(lam-step))/(2*step)
        nom=np.vdot(u[:,-1],A@v);slope=np.vdot(u[:,-1],D@v);lam-=(nom/slope).real
    A=eng.M(lam);u,sv,h=svd(A,full_matrices=False);v=h[-1].conj();pivot=int(np.argmax(abs(v)));v/=v[pivot]
    D=(eng.M(lam+1e-6)-eng.M(lam-1e-6))/(2e-6);B=np.zeros((len(v)+1,len(v)+1),complex)
    B[:-1,:-1]=A;B[:-1,-1]=D@v;B[-1,pivot]=1
    return lam,pivot,v,lu_factor(B)
def residual(data,p,w,lam):
    P,_,edges,*_=data;K=len(p[0])//2;Q=len(P)
    yy,uu,vv=[vjet(p,j) for j in range(3)];vals=[];der=[]
    for z in P:
        a,b,c=[evalvec(poly,z,K) for poly in [yy,uu,vv]]
        vals.append([(lam*lam*a[k]+2*w*lam*b[k]+w*w*c[k])/(w*w) for k in range(2)])
        der.append([2*(lam*a[k]+w*b[k])/(w*w) for k in range(2)])
    for E,seq in edges:
        for j,r in enumerate(seq):
            hr,he,we,A,Aw,d=r;pp=evalvec(yy,P[j],K);ep=evalvec(yy,E[j],K);ve=evalvec(uu,E[j],K)
            expo=(-lam*d).exp();vel=[lam*ep[k]+w*ve[k] for k in range(2)]
            for i in range(2):
                v=sum(he[i][k]*ep[k]-we[i][k]*vel[k] for k in range(2))
                vals[j][i]+=(expo*v-sum(hr[i][k]*pp[k] for k in range(2)))/(w*w)
                der[j][i]-=expo*(d*v+sum(we[i][k]*ep[k] for k in range(2)))/(w*w)
    return vals,der
def write(p,lam,pivot,path):
    from meridian_certificate import top
    D=lambda r:r.mid().str(35,radius=False)
    out=dict(lambda_real=D(lam.real),lambda_imag=D(lam.imag),pivot=pivot,real=[[D(z.real) for z in v] for v in p],imag=[[D(z.imag) for z in v] for v in p])
    path.write_text(json.dumps(out,separators=(',',':'))+'\n')
def run(rec,K,H,Q,lam,iterations,out):
    lam,pivot,v,lu=prelow(rec,K,lam);w=R(rec['w']);p=[[Z(0)]*(2*H+1) for _ in range(2)]
    part,k0=pivot%2,pivot//2-K
    freq=range(-H,H+1);fac=[R(1) if k==0 else -R(1)/(k*k) for k in freq]
    for kk in range(-K,K+1):
        for d in range(2):p[d][H+kk]=zu(v[2*(K+kk)+d])*fac[H+kk]
    L=Z(R(lam));data=tables(rec,5,Q,R('.012'));print('enclosed derivative rows',flush=True)
    for it in range(iterations):
        vals,_=residual(data,p,w,L);fs=[Z.dft(list(col)) for col in zip(*vals)]
        arr=np.array([[complex(ft[k%Q]/Q) for ft in fs] for k in freq])
        f=np.r_[arr[H-K:H+K+1].flatten(),complex(p[part][H+k0]/fac[H+k0]-1)]
        corr=lu_solve(lu,f)
        print(json.dumps(dict(step=it,rate=float(L.real),res=float(np.linalg.norm(arr)),edge=float(np.linalg.norm(arr[[0,-1]])),low_corr=float(np.linalg.norm(corr)))),flush=True)
        arr[H-K:H+K+1]=corr[:-1].reshape(2*K+1,2)
        for j,k in enumerate(freq):
            for d in range(2):p[d][j]-=zu(arr[j,d])*fac[j]
        L-=zu(corr[-1]);write(p,L,[part,k0],out)
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','polish']);p.add_argument('--input',type=Path);p.add_argument('--out',type=Path);p.add_argument('--K',type=int,default=30);p.add_argument('--degree',type=int,default=224);p.add_argument('--Q',type=int,default=1024);p.add_argument('--rate',type=float);p.add_argument('--iterations',type=int,default=10);a=p.parse_args();ctx.prec=256;controls()
    data=[[Z(1),Z(0),Z(2)]];z=Z(0,1);assert evalvec(vjet(data,1),z,1)[0].contains(-3)
    print('Known differentiated Laurent series passed.',flush=True)
    if a.mode=='polish':run(json.loads(a.input.read_text(),parse_float=str),a.K,a.degree,a.Q,a.rate,a.iterations,a.out)
if __name__=='__main__':main()
