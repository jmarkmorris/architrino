"""All six independent member variations about the two numerical standing profiles."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

HERE=Path(__file__).resolve().parent
def load(name,file):
    spec=importlib.util.spec_from_file_location(name,file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
six=load('six',HERE/'smooth-standing-six.py')
sys.path.insert(0,str(HERE/'smooth_surface_flight_20261123'))
from chain_wave_floquet import Floquet,roots,polish
from chain_wave_free import motion,controls as release_controls
from search import PTR
import ctypes

def release_library(path):
    # Use the rebuilt free Cartesian reference in this job's private directory.
    import chain_wave_free as f
    fn=ctypes.CDLL(str(path.resolve()))
    fn.chain_wave_release.argtypes=f.LIB.chain_wave_release.argtypes
    fn.chain_wave_release.restype=ctypes.c_int
    f.LIB=fn


def tables(m,Q):
    p=np.arange(Q)/Q;ret=[]
    at_release=[m.eval(i,p)[0] for i in range(6)]
    for i,x in enumerate(at_release):
        for j,start in enumerate(at_release):
            if i==j:continue
            sign=np.sign(x-start)
            l=np.zeros(Q);r=np.full(Q,5.)
            for _ in range(49):
                tau=(l+r)/2;src=m.eval(j,p-tau/m.T)[0]
                positive=tau>=abs(x-src)
                r=np.where(positive,tau,r);l=np.where(positive,l,tau)
            tau=(l+r)/2
            d=x-m.eval(j,p-tau/m.T)[0]
            _,vel,acc,*_=m.eval(j,p-tau/m.T);vel/=m.T;acc/=m.T**2
            den=1-sign*vel;base=six.POLARITY[i]*six.POLARITY[j]/(1+d*d)**1.5
            assert min(den)>.5 and max(abs(tau-abs(d)))<1e-13
            H=base*((1-3*d*d/(1+d*d))/den**2-d*acc/den**3)
            W=base*tau/den**2
            ret.append((i,j,tau,H,W,base/den))
    return ret


def matrix_engine(m,Q,K,direction):
    # Nonnegative row/column indices select the unrestricted block: no reflected
    # copy is added. Floquet.expand pads the result; entries [5:] are the six rows.
    return Floquet(tables(m,Q),2*np.pi/m.T,5,K,direction,'even')


def controls():
    release_controls()
    n=16;t=np.arange(n)/n;z=np.r_[-np.ones(n),np.zeros(2*n),4.]
    m=six.Six(z);Q=32
    rows=tables(m,Q)
    for i,j,tau,H,W,B in rows:
        positions=[-1,-1,0,0,1,1]
        d=abs(positions[i]-positions[j]);q=six.POLARITY[i]*six.POLARITY[j]
        assert max(abs(tau-d))<5e-14 and max(abs(B-q/(1+d*d)**1.5))<1e-14
    print('All thirty static delays and transverse weights matched their closed forms.',flush=True)


def spectra(m,channel,grids):
    estimates=[];modes=[]
    for K,Q in grids:
        engine=matrix_engine(m,Q,K,channel)
        if not modes:found=roots(engine)
        else:found=[polish(engine,z) for z,_,_ in modes];found=[v for v in found if v]
        modes=[v for v in found if v[0].real>.003];modes.sort(key=lambda v:-v[0].real)
        estimates.append(dict(K=K,Q=Q,exponents=[[z.real,z.imag,sv] for z,sv,_ in modes]))
        print(channel,K,Q,estimates[-1]['exponents'][:3],flush=True)
    return estimates,modes


def fourier(m,H):
    phase=np.arange(8192)/8192;coeff=[]
    for i in range(6):
        k=np.fft.rfft(m.eval(i,phase)[0])/len(phase);z=np.zeros(2*H+1)
        z[0]=k[0].real;z[1::2]=2*k[1:H+1].real;z[2::2]=-2*k[1:H+1].imag;coeff.append(z)
    return np.asarray(coeff)


def independent_motion(m,mode,step,amplitude):
    c=fourier(m,48);w=2*np.pi/m.T;q=np.array(six.POLARITY,float)
    K=(mode[2].shape[1]-1)//2
    pattern=np.ascontiguousarray(mode[2][5:]);spec=mode[0]+1j*w*np.arange(-K,K+1)
    velocity_bound=w*np.max(np.hypot(c[:,1::2],c[:,2::2])@np.arange(1,49))
    velocity_bound+=amplitude*np.sum(abs(pattern*spec[None,:,None]),axis=1).max()+1e-7
    assert velocity_bound<.5
    obs=[]
    # Symmetric difference suppresses the common defect of the numerical profile.
    for sign in [1,-1]:
        st,t,y,*_=motion(c,q,w,velocity_bound,np.zeros((6,3)),.34,sign*pattern,mode[0],amplitude,step,m.T*3)
        obs.append((st,t,y))
    a,b=obs;assert a[0]==b[0]==0 and len(a[1])==len(b[1]) and a[1][-1]>2.98*m.T
    size=len(a[1]);times=a[1];assert np.array_equal(times,b[1]) and np.isfinite(a[2]).all() and np.isfinite(b[2]).all()
    signal=(a[2][:size,:,:3]-b[2][:size,:,:3])/(2*amplitude)
    phase=np.exp(times[:,None]*spec);expected=np.einsum('tk,nka->tna',phase,pattern).real
    errors=[]
    for horizon in [1,2,3]:
        mask=times<=horizon*m.T
        errors.append(dict(cycles=horizon,maximum_normalized_error=float(np.max(abs(signal[mask]-expected[mask]))/max(1e-12,np.max(abs(expected[mask])))),
                           relative_gain=float(np.max(abs(signal[mask]))/np.max(abs(signal[0])))))
    return dict(step=step,amplitude=amplitude,statuses=[a[0],b[0]],end=float(times[-1]),comparisons=errors)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--library',type=Path,required=True)
    p.add_argument('--profile',type=Path);p.add_argument('--channel',choices=['axial','transverse']);p.add_argument('--out',type=Path)
    a=p.parse_args();release_library(a.library)
    if a.controls:controls()
    else:
        m=six.Six(np.array(json.loads(a.profile.read_text())['vector']))
        history,modes=spectra(m,a.channel,[(3,64),(6,256),(9,1024)])
        results=dict(profile=a.profile.name,channel=a.channel,spectral=history)
        if modes:
            results['releases']=[independent_motion(m,modes[0],m.T/N,amp) for N,amp in [(512,1e-7),(1024,1e-7),(1024,1e-8)]]
        a.out.write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
