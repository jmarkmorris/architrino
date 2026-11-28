"""Free Cartesian releases of the standing quartet with its bending Floquet mode."""
import argparse
import ctypes
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.linalg import det, svd
from scipy.optimize import root

HERE=Path(__file__).parent
spec=importlib.util.spec_from_file_location("profile",HERE/"crossing-quartet-independent-profile.py")
profile=importlib.util.module_from_spec(spec);spec.loader.exec_module(profile)


def select_binary(binary):
    lib=ctypes.CDLL(str(binary.resolve()))
    index,real=ctypes.c_int,ctypes.c_double
    ptr=np.ctypeslib.ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
    lib.chain_wave_release.argtypes=[index,index,ptr,ptr,real,real,ptr,real,index,real,real,real,ptr,ptr,real,index,index,real,ptr,ptr,ptr,ptr]
    lib.chain_wave_release.restype=ctypes.c_int
    return lib


def motion(lib,c,signs,w,mode,lam,eps,step,stop):
    n=len(c);steps=math.ceil(stop/step);stride=max(1,round(.025/step))
    samples=steps//stride+4
    y=np.zeros((samples,n,6));t=np.zeros(samples);a=np.zeros((n,3));diag=np.zeros(11)
    arr=lambda v:np.ascontiguousarray(v,dtype=np.float64)
    status=lib.chain_wave_release(n,(len(c[0])-1)//2,arr(c),arr(signs),w,.15,np.zeros((n,3)),0.,
        (mode.shape[1]-1)//2,lam.real,lam.imag,eps,arr(mode.real),arr(mode.imag),step,steps,stride,0.,y,t,a,diag)
    count=int(diag[1]);assert count>0
    return status,t[:count],y[:count],a,diag


def make_mode(columns):
    rows=json.loads(columns.read_text())
    read=lambda z:complex(float(profile_float(z[0])),float(profile_float(z[1])))
    coeff=[]
    for m in range(4):
        a=np.array([[read(v["rows"][m]["low"][i]) for v in rows] for i in range(len(rows))])
        for j,v in enumerate(rows):a[j,j]+=read(v["diagonal"][m])
        coeff.append(a)
    def mat(z):
        return ((coeff[3]*z+coeff[2])*z+coeff[1])*z+coeff[0]
    def signed(z):
        d=det(mat(complex(*z)));return [d.real,d.imag]
    result=root(signed,[0.,0.],tol=1e-10)
    z=complex(*result.x);lam=.05418+.09166j+.032*z
    if abs(z)>=1 or abs(det(mat(z)))>1e-10:raise ValueError('Mode root outside certified disk')
    _,_,vh=svd(mat(z));k=np.array([v["k"] for v in rows])
    y=vh[-1].conj()/np.where(k==0,1,-np.maximum(1,k*k))
    # Choose a real phase with appreciable shape content at the release.
    phase=np.pi/2;delta=np.sum(y*(1-(-1.)**k)*np.exp(1j*k*phase))
    y*=np.exp(-1j*np.angle(delta))*np.exp(1j*k*phase)
    # A spatial sup bound on the entire past is eps under this normalization.
    y/=sum(abs(y))
    data=np.zeros((4,len(k),3),complex)
    for i,sign in enumerate([1,0,1,0]):
        data[i,:,0]=y*(1 if sign else (-1.)**k)
    return lam,data


def profile_float(s):
    return s.split("+/-")[0].strip("[] ")


def axial_shape(packed,H):
    T,pos,_,_,_=profile.profile(json.loads(packed.read_text()))
    values=np.array(pos,float)
    n=len(values);N=8*n
    t=(np.arange(N)/N+.25)%1;cell=np.floor(n*t).astype(int);u=n*t-cell
    xx=sum(math.comb(5,j)*u**j*(1-u)**(5-j)*values[cell,j] for j in range(6))
    cf=np.fft.rfft(xx)/N
    out=np.empty((4,2*H+1));k=np.arange(1,H+1)
    for j,(sgn,half) in enumerate([(1,0),(1,1),(-1,0),(-1,1)]):
        shift=(-1.)**(k*half);out[j,0]=sgn*cf[0].real
        out[j,1::2]=2*sgn*shift*cf[1:H+1].real;out[j,2::2]=-2*sgn*shift*cf[1:H+1].imag
    return float(T),out,float(np.ptp(xx))


def shape(x):
    # RMS distance from the best instantaneous line by centered SVD.
    sv=np.linalg.svd(x-x.mean(axis=1,keepdims=True),compute_uv=False)
    return np.hypot(sv[:,1],sv[:,2])/np.sqrt(x.shape[1])


def control(lib):
    # One axial cosine and one complex transverse harmonic have an exact
    # affine future once the only member is released.
    c=np.array([[.4,.05,.025]]);mode=np.zeros((1,3,3),complex);mode[0,2,0]=.4+.2j
    w=.8;lam=.12+.21j;eps=.01
    status,t,y,_,_=motion(lib,c,[1],w,mode,lam,eps,.01,2.)
    initial=np.array([eps*.4,0,.45]);speed=np.array([eps*((lam+1j*w)*(.4+.2j)).real,0,w*.025])
    assert status==0 and np.max(abs(y[:,0,:3]-initial-t[:,None]*speed))<2e-13
    d=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    status,_,y,_,_=motion(lib,np.array([[-d],[0.],[d]]),[1,-1,1],1.,np.zeros((3,1,3),complex),0j,0.,.02,2.)
    assert status==0 and np.max(abs(y[:,:,2]-[-d,0,d]))<2e-13
    sites=np.array([-.75,-.5,.75,.5]);sign=np.array([1,-1,-1,1])
    status,_,_,acc,_=motion(lib,sites[:,None],sign,1.,np.zeros((4,1,3),complex),0j,0.,.01,.1)
    r=sites[:,None]-sites[None,:]
    expected=np.sum(sign[:,None]*sign[None,:]*r/(1+r*r)**1.5,axis=1)
    assert status==0 and np.max(abs(acc[:,2]-expected))<2e-14
    # The two equal-sized, pairwise-symmetric lateral offsets in this
    # rectangle have RMS distance 0.25 from their best (horizontal) line.
    x=np.array([[[-2.,-.25,0.],[2.,-.25,0.],[-2.,.25,0.],[2.,.25,0.]]])
    assert abs(shape(x)[0]-.25)<1e-14
    print("Exact free transverse tangent, static triple, four-site release rows and projected rectangle bending passed.")


def run(args,lib):
    T,c,osc=axial_shape(args.source,args.harmonics);w=2*np.pi/T
    lam,mode=make_mode(args.columns)
    status,t,y,_,diag=motion(lib,c,[1,-1,-1,1],w,mode,lam,args.epsilon,T/args.mesh,T*args.periods)
    bend=shape(y[:,:,:3]);hits={}
    for frac in [.00001,.0001,.001,.01,.1]:
        ids=np.flatnonzero(bend>frac*osc)
        hits[str(frac)]=None if not len(ids) else float(t[ids[0]]/T)
    sample=[]
    for per in range(0,int(t[-1]/T)+1):
        j=int(np.argmin(abs(t-per*T)));sample.append([float(t[j]/T),float(bend[j])])
    result=dict(mesh=args.mesh,seed_displacement_upper=args.epsilon,period=T,axial_excursion=osc,axial_fourier_order=args.harmonics,
                prepared_rate=[lam.real,lam.imag],periods_completed=float(t[-1]/T),solver_status=status,
                first_sample_above_fraction=hits,initial_bending=float(bend[0]),peak_bending=float(max(bend)),samples=sample)
    args.out.write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--controls",action="store_true");p.add_argument("--binary",type=Path,required=True)
    p.add_argument("--source",type=Path);p.add_argument("--columns",type=Path);p.add_argument("--harmonics",type=int,default=96)
    p.add_argument("--mesh",type=int,default=512);p.add_argument("--periods",type=float,default=32)
    p.add_argument("--epsilon",type=float,default=1e-5);p.add_argument("--out",type=Path)
    a=p.parse_args();lib=select_binary(a.binary)
    if a.controls:control(lib)
    else:run(a,lib)
