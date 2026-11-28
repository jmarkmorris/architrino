"""Matched nonlinear Cartesian release of the faster unconstrained Floquet modes."""
import argparse,ctypes,json
from pathlib import Path
import numpy as np
from choreo import OUT,PI
from choreo_free import all_curve,complex_coefficients,embedding
from choreo_floquet import Floquet,retarded_table,polish
from choreo_mode_release import mode_vectors,LIB
from population_growth import controls as prior

def release(c,E,q,w,vb,Y,k,lam,scale,h,steps,stride):
    f=ctypes.CDLL(str(OUT/'population-matched.dylib')).population_dense_mode
    f.argtypes=LIB.choreo_mode_release.argtypes;f.restype=ctypes.c_int
    n=len(q);ns=steps//stride+3;y=np.zeros((ns,n,6));t=np.zeros(ns);aa=np.zeros((n,3));d=np.zeros(11)
    status=f(n,c.shape[1]//2,np.ascontiguousarray(c),E,q,w,vb,Y.shape[1]//2,k,lam.real,lam.imag,scale,np.ascontiguousarray(Y.real),np.ascontiguousarray(Y.imag),h,steps,stride,max(60.,5*np.linalg.norm(c[:,0])),y,t,aa,d)
    size=int(d[1]);return status,t[:size],y[:size],d

def controls():
    prior();c=np.array([[2.,.14,0.],[0.,0.,.14]]);E,q=embedding(1,1);E=E[:1];q=q[:1];w=.48
    v=np.array([[[.3+.2j,.2j,-.1],[.1,.2-.03j,.09],[.27j,.09,.04]],[[0.,0.,0.]]*3]);lam=.14+.23j;sc=.007
    st,t,y,d=release(c,E,q,w,.3,v,0,lam,sc,.02,100,1)
    C=complex_coefficients(c);x=all_curve(C,E,0.)+sc*mode_vectors(v,0,E,w,np.array([0.]),lam)[0].real
    dv=v*(lam+1j*w*np.arange(-1,2))[None,:,None]
    vel=w*all_curve(C,E,0.,1)+sc*mode_vectors(dv,0,E,w,np.array([0.]),lam)[0].real
    assert st==0 and np.max(abs(y[:,:,:3]-(x+t[:,None,None]*vel)))<1e-13
    print('Independent inertial member with analytic Floquet-prepared data passed.',flush=True)

def run(n,lev,eps):
    rec=json.loads(Path(__file__).with_name(f'population_{n}_waveform.json').read_text())
    c=np.array(rec['c'],float)[:,:251];w=float(rec['w']);a=c[0,1];H=c.shape[1]//2
    param=np.r_[c[:,0],np.log(a),np.log(w),c[0,3:]/a,c[1,1:]/a]
    row=dict(H=H,pars=param,m=n//2,twist=rec['twist']);k,z=(0,.018248578+.014153297j) if n==32 else (12,.021448644+.002290335j)
    engine=Floquet(retarded_table(row,127),11,k);root=polish(engine,z);assert root is not None;lam,res,v=root
    E,q=embedding(n//2,1);P=2*PI/w;phase=np.linspace(0,P,257);v/=np.max(np.linalg.norm(mode_vectors(v,k,E,w,phase,0.),axis=2));vb=.002+eps*a*np.max(np.sum(np.linalg.norm(v,axis=2)*abs(lam+1j*w*np.arange(-11,12))[None,:],axis=1))
    h=P/(160*lev);turns=int(np.ceil(np.log(.015/eps)/(lam.real*P)))
    st,t,y,d=release(c,E,q,w,vb,v,k,lam,eps*a,h,turns*160*lev,4*lev)
    C=complex_coefficients(c);base=all_curve(C,E,w*t);dv=eps*a*mode_vectors(v,k,E,w,t,lam).real
    env=eps*np.exp(lam.real*t);z=np.max(np.linalg.norm(y[:,:,:3]-base-dv,axis=2),axis=1)/(a*env)
    b=t>2*np.linalg.norm(abs(c[:,0])+np.hypot(c[:,1::2],c[:,2::2]).sum(1))
    b&=(env>.0002)&(env<.005)
    assert b.any() and st==0
    return dict(n=n,level=lev,epsilon=eps,rate=lam.real,imag=lam.imag,sector=k,degree=11,nominal_char_residual=res,precision_window=[.0002,.005],matched_max=z[b].max(),matched_median=np.median(z[b]),full_turns=t[-1]/P,roots=int(d[6]),short_roots=int(d[8]))
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','release']);p.add_argument('--n',type=int);p.add_argument('--level',type=int,default=1);p.add_argument('--epsilon',type=float,default=1e-5);a=p.parse_args();controls()
    if a.mode=='release':
        z=run(a.n,a.level,a.epsilon);print(z,flush=True);(OUT/f'population-matched-{a.n}-{a.level}-{a.epsilon}.json').write_text(json.dumps(z,indent=2)+'\n')
if __name__=='__main__':main()
