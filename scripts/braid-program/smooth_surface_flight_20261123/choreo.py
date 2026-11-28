"""Unconstrained, state-dependent periodic-orbit collocation for reflected meridian choreographies."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from scipy.optimize import least_squares
from search import OUT,PTR
PI=np.pi
LIB=ctypes.CDLL(str(OUT/'choreo.dylib'))
LIB.choreo.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_int,PTR,ctypes.c_double,ctypes.c_int,
                    PTR,ctypes.c_int,PTR,PTR,PTR]
LIB.choreo.restype=ctypes.c_int


def basis(H,t):
    freq=np.arange(1,H+1)
    x=np.outer(t,freq)
    B=np.ones((len(t),2*H+1));Bp=np.zeros_like(B);Bpp=np.zeros_like(B)
    B[:,1::2]=np.cos(x);B[:,2::2]=np.sin(x)
    Bp[:,1::2]=-np.sin(x)*freq;Bp[:,2::2]=np.cos(x)*freq
    Bpp[:,1::2]=-np.cos(x)*freq**2;Bpp[:,2::2]=-np.sin(x)*freq**2
    return B,Bp,Bpp


def unpack(H,p):
    width=2*H+1;c=np.zeros((2,width));a,w=np.exp(p[2:4])
    c[:,0]=p[:2];c[0,1]=a;c[0,3:]=a*p[4:2*H+2];c[1,1:]=a*p[2*H+2:]
    d=np.zeros((2*width+1,len(p)));d[0,0]=1;d[width,1]=1
    d[1:width,2]=c[0,1:];d[width+1:2*width,2]=c[1,1:];d[-1,3]=w
    for i in range(4,2*H+2):d[i-1,i]=a
    for i in range(2*H+2,len(p)):d[i,i]=a
    return c,w,d


def convert(v,Hnew):
    H=(len(v)-2)//4;c,w,_=unpack(H,v)
    new=np.zeros((2,2*Hnew+1));new[:,:2*H+1]=c
    a=c[0,1]
    return np.r_[new[:,0],np.log(a),np.log(w),new[0,3:]/a,new[1,1:]/a]


def compute(m,twist,H,c,w,t,jac=True):
    t=np.ascontiguousarray(t,float);c=np.ascontiguousarray(c,float)
    residual=np.zeros((len(t),2));der=np.zeros((len(t),2,c.size+1));d=np.zeros(4)
    ret=LIB.choreo(m,twist,H,c,w,len(t),t,int(jac),residual,der,d)
    return ret,residual,der,d


class Problem:
    def __init__(self,m,twist,H,points=None,shift=0.):
        self.m,self.twist,self.H=m,twist,H
        self.t=2*PI*(np.arange(points or (4*H+9))+shift)/(points or (4*H+9))
        self.B,self.Bp,self.Bpp=basis(H,self.t)
        self.P=self.B.T/len(self.t);self.P[1:]*=2
        self.cover=128
        test=2*PI*np.arange(self.cover)/self.cover
        _,self.derivative,_=basis(H,test)
        self.freq=np.arange(1,H+1)
        self.cache=None

    def speed(self,c,w):
        v=self.derivative@c.T
        bound=np.sqrt(np.sum(np.sum(self.freq**2*np.hypot(c[:,1::2],c[:,2::2]),axis=1)**2))
        return w*(np.max(np.linalg.norm(v,axis=1))+PI/self.cover*bound)

    def evaluate(self,p):
        if self.cache is not None and np.array_equal(p,self.cache[0]):return self.cache[1:]
        c,w,D=unpack(self.H,p);a=c[0,1];speed=self.speed(c,w)
        if speed>=.995:
            st=1
        else:
            st,raw,K,diag=compute(self.m,self.twist,self.H,c,w,self.t)
        if st:
            val=50*(1+speed**2)
            F=np.full(len(p),val)
            jac=np.zeros((len(p),len(p)));jac[:,2:4]=100*speed**2
        else:
            spectra=(self.P@raw).T
            projected=np.einsum('kt,tdb,bp->dkp',self.P,K,D,optimize=True)
            scale=np.full(2*self.H+1,a*w*w)
            # Constant acceleration of a neutral pair is a small difference of
            # opposite received rows. Scale both mean balances by an extra a.
            scale[0]*=a
            res=spectra/scale[None,:]
            jac=projected/scale[None,:,None]
            jac[:,:,2]-=res;jac[:,0,2]-=res[:,0];jac[:,:,3]-=2*res
            jac=jac.reshape((-1,len(p)));F=res.flatten()
        self.cache=(p.copy(),F,jac)
        return F,jac


def analyse(m,twist,H,p,points=129):
    c,w,_=unpack(H,p);a=c[0,1]
    t=2*PI*(np.arange(points)+.3721)/points
    st,raw,_,diag=compute(m,twist,H,c,w,t,False)
    if st:return None
    b,dp,dd=basis(H,t);curve=b@c.T;u=dp@c.T;acc=dd@c.T
    area=.5*np.mean(curve[:,0]*u[:,1]-curve[:,1]*u[:,0])*2*PI
    area_ratio=abs(area)/(PI*a*a)
    rms_required=w*w*np.sqrt(np.mean(np.sum(acc*acc,axis=1)))
    B=np.column_stack([2*curve[:,0],np.ones(len(t))])
    major,inter=np.linalg.lstsq(B,np.sum(curve*curve,axis=1),rcond=None)[0]
    tube2=major**2+inter
    tube=np.sqrt(tube2) if tube2>0 else 0.
    torus_error=float(np.max(abs(np.hypot(curve[:,0]-major,curve[:,1])/tube-1))) if 0<tube<major else None
    speed=Problem(m,twist,H).speed(c,w)
    return dict(m=m,twist=twist,H=H,pars=p.tolist(),omega=w,minimum_r=float(min(curve[:,0])),
                area_ratio=float(area_ratio),min_gap=diag[1],Dmin=diag[0],root_defect=diag[2],out_of_plane=diag[3],
                speed_bound=speed,rms_relative=float(np.sqrt(np.mean(np.sum(raw*raw,axis=1)))/rms_required),
                maximum_relative=float(np.max(np.linalg.norm(raw,axis=1))/rms_required),
                torus_fit=dict(major=major,tube=tube,max_fraction=torus_error),
                lowest_radius_amplitude=a,even_harmonic_drift=float(np.max(abs(c[:,3:5]))/a))


def lim(H):
    n=4*H+2
    lo=np.full(n,-2.2);hi=-lo
    lo[:4]=[.35,-4.,np.log(.008),np.log(.55)]
    hi[:4]=[14.,4.,np.log(.72),np.log(2.15)]
    return lo,hi


def search(m,twist,H,starts,seed):
    rng=np.random.default_rng(seed);lo,hi=lim(H);best=[];near=0
    problem=Problem(m,twist,H)
    for j in range(starts):
        p=rng.normal(0,.025,len(lo));p[0]=np.exp(rng.uniform(np.log(.65),np.log(9.)))
        p[1]=rng.uniform(-.4,.4)*p[0];p[2]=rng.uniform(np.log(.018),np.log(.36))
        p[3]=np.log(rng.uniform(1.15,1.62));p[2*H+2]=rng.uniform(-.28,.28);p[2*H+3]=rng.uniform(.43,1.35)
        p[1]=np.clip(p[1],-3.9,3.9)
        sol=least_squares(lambda pp:problem.evaluate(pp)[0],p,jac=lambda pp:problem.evaluate(pp)[1],
                bounds=(lo,hi),ftol=2e-11,xtol=2e-11,gtol=2e-11,max_nfev=105,x_scale='jac')
        if np.max(abs(sol.fun))>.15:continue
        a=analyse(m,twist,H,sol.x)
        if a is None or a['area_ratio']<.12 or a['min_gap']<.05*np.exp(sol.x[2]) or a['minimum_r']<.03 or a['speed_bound']>=.995:continue
        near+=1
        a.update(projected_max=float(max(abs(sol.fun))),jac_min=float(np.linalg.svd(sol.jac,compute_uv=False)[-1]),
                 boundary_distance=float(min(np.r_[sol.x-lo,hi-sol.x])))
        if not any(np.linalg.norm(np.array(v['pars'])-sol.x)<2e-3 for v in best):
            best.append(a)
    best.sort(key=lambda v:v['rms_relative'])
    return dict(m=m,twist=twist,H=H,starts=starts,seed=seed,near=near,best=best[:12])


def controls():
    a=.31;alpha=.7;R=2.2;tau=2*a*np.cos(alpha/2);w=alpha/tau
    c=np.array([[R,a,0.],[0.,0.,a]])
    ret,raw,K,_=compute(1,1,1,c,w,[0.])
    D=1+w*a*a*np.sin(alpha)/tau
    actual=-np.array([a*(1+np.cos(alpha)),-a*np.sin(alpha)])/((1+tau*tau)**1.5*D)
    expected=actual+[a*w*w,0.]
    err=np.max(abs(raw[0]-expected));assert ret==0 and err<1e-13
    pc=np.array([[1.5,.29,0.,.022,-.012],[.4,.03,.26,.008,.016]])
    w=.83;ph=[.32,1.23,3.111]
    ret,rv,K,_=compute(4,-1,2,pc,w,ph);fd=np.empty_like(K);h=2e-6
    for i in range(pc.size+1):
        v=np.r_[pc.flatten(),w];v[i]+=h
        pos=compute(4,-1,2,v[:-1].reshape(pc.shape),v[-1],ph)[1]
        v[i]-=2*h
        neg=compute(4,-1,2,v[:-1].reshape(pc.shape),v[-1],ph)[1]
        fd[:,:,i]=(pos-neg)/(2*h)
    je=np.max(abs(K-fd));assert je<1e-7
    H=2;p=np.r_[1.5,.4,np.log(.29),np.log(w),pc[0,3:]/.29,pc[1,1:]/.29]
    g=Problem(4,-1,H);f,jac=g.evaluate(p);fd=np.empty_like(jac)
    for i in range(len(p)):
        u=p.copy();u[i]+=h;v=p.copy();v[i]-=h
        fd[:,i]=(g.evaluate(u)[0]-g.evaluate(v)[0])/(2*h)
    normalized=np.max(abs(fd-jac));assert normalized<1e-7
    print(json.dumps(dict(controls='pass',analytic_single_pair_error=err,
        raw_derivative_error=je,projected_derivative_error=normalized)),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','search'])
    p.add_argument('--starts',type=int,default=24);p.add_argument('--workers',type=int,default=6);p.add_argument('--H',type=int,default=2)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    jobs=[(m,twist,args.H,args.starts,4871+97*j+17*m+3*twist) for m in [2,4,6,8] for twist in [-1,1] for j in range(5)]
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'choreo-search-{args.H}-{args.starts}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(search,*j) for j in jobs]
        for i,f in enumerate(as_completed(fs)):
            rec=f.result();dest.write(json.dumps(rec)+'\n')
            print(i+1,len(fs),rec['m'],rec['twist'],rec['near'],flush=True)


if __name__=='__main__':main()
