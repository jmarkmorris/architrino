"""Free three-coordinate relative-periodic continuation with a traveling azimuthal phase."""
import argparse
import ctypes
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from scipy.optimize import least_squares
from choreo import OUT,PTR,PI,basis,compute,unpack
LIB=ctypes.CDLL(str(OUT/'twisted-meridian.dylib'))
LIB.twisted_field.argtypes=[ctypes.c_int]*5+[PTR,ctypes.c_double,ctypes.c_double,ctypes.c_int,PTR,ctypes.c_int,PTR,PTR,PTR]
def field(family,H,c,w,spin,phi,jac=True):
    m,tw,flip,h=family;phi=np.ascontiguousarray(phi,float);c=np.ascontiguousarray(c,float);n=2*H+1
    F=np.zeros((len(phi),3));J=np.zeros((len(phi),3,3*n+2));D=np.zeros(3)
    st=LIB.twisted_field(m,tw,flip,h,H,c,w,spin,len(phi),phi,int(jac),F,J,D)
    return st,F,J,D
def pack(c,w,s,flip):
    a=c[0,1];return np.r_[c[0,0],([c[2,0]] if flip<0 else []),np.log(a),np.log(w),s,c[0,3:]/a,c[1,1:]/a,c[2,1:]/a]
def chart(H,v,flip):
    n=2*H+1;pos=1+(flip<0);a,w,spin=np.exp(v[pos]),np.exp(v[pos+1]),v[pos+2]
    c=np.zeros((3,n));d=np.zeros((3*n+2,len(v)));c[0,0]=v[0];d[0,0]=1
    if flip<0:c[2,0]=v[1];d[2*n,1]=1
    c[0,1]=a;ci=np.r_[np.arange(3,n),np.arange(1,n)+n,np.arange(1,n)+2*n]
    c.ravel()[ci]=a*v[pos+3:];d[ci,np.arange(pos+3,len(v))]=a;d[:3*n,pos]=c.ravel()
    d[::n,pos][:3]=0
    d[-2,pos+1]=w;d[-1,pos+2]=1
    return c,w,spin,d
def vbound(c,w,s):
    f=np.arange(1,(c.shape[1]-1)//2+1);a=np.hypot(c[:,1::2],c[:,2::2]);r=np.linalg.norm(abs(c[:2,0])+a[:2].sum(1))
    return w*np.linalg.norm((a*f).sum(1))+abs(s)*r
class Problem:
    def __init__(self,f,H,Q):
        self.f,self.H,self.Q=f,H,Q;self.t=2*PI*np.arange(Q)/Q
        self.pro=basis(H,self.t)[0].T/Q;self.pro[1:]*=2;self.cache=None
    def evaluate(self,p):
        if self.cache is not None and np.array_equal(p,self.cache[0]):return self.cache[1:]
        n=2*self.H+1;c,w,s,d=chart(self.H,p,self.f[2]);a=c[0,1];vb=vbound(c,w,s);pos=1+(self.f[2]<0)
        if vb>.95:st=1
        else:st,F,J,_=field(self.f,self.H,c,w,s,self.t)
        if st:
            out=np.full(3*n,20+vb);jac=np.zeros((3*n,len(p)));jac[:,pos:pos+2]=vb
        else:
            scale=np.full(n,a*w*w);scale[0]*=a
            out=(self.pro@F).T/scale;jac=np.einsum('kt,tdh,hp->dkp',self.pro,J,d,optimize=True)/scale[None,:,None]
            jac[:,:,pos]-=out;jac[:,0,pos]-=out[:,0];jac[:,:,pos+1]-=2*out
            out=out.ravel();jac=jac.reshape(3*n,-1)
        self.cache=p.copy(),out,jac;return out,jac
def diagnose(f,H,p):
    c,w,s,_=chart(H,p,f[2]);phi=2*PI*(np.arange(8*H+157)+.316)/(8*H+157);B,V,A=basis(H,phi)
    st,F,J,diag=field(f,H,c,w,s,phi,False)
    if st:return None
    x=B@c.T;v=V@c.T;aa=A@c.T
    cart=np.stack([w*w*aa[:,0]-2*w*s*v[:,1]-s*s*x[:,0],w*w*aa[:,1]+2*w*s*v[:,0]-s*s*x[:,1],w*w*aa[:,2]],axis=1)
    den=np.sqrt(np.mean(np.sum(cart*cart,axis=1)));rho=np.hypot(x[:,0],x[:,1]);z=x[:,2]
    lhs=np.column_stack((2*rho,np.ones(len(rho))));major,inter=np.linalg.lstsq(lhs,rho*rho+z*z,rcond=None)[0]
    tube=np.sqrt(max(0,major*major+inter));proper=bool(0<tube<major)
    maxoff=max(abs(np.hypot(rho-major,z)-tube));a=c[0,1];area=np.abs(np.sum(rho*np.roll(z,-1)-z*np.roll(rho,-1)))/2
    sphere=np.hypot(rho,z);rs=(max(sphere)+min(sphere))/2
    return dict(family=f,H=H,pars=p.tolist(),omega=w,spin=s,amplitude=a,mean_radius=c[0,0],mean_height=c[2,0],speed_upper=vbound(c,w,s),min_gap=diag[0],min_D=diag[1],root_gap=diag[2],rms_relative=float(np.sqrt(np.mean(np.sum(F*F,axis=1)))/den),major=major,tube=tube,proper=proper,max_tube_fraction=maxoff/tube if proper else None,max_tube_over_local_scale=maxoff/a,area_ratio=area/(PI*a*a),sphere_radius=rs,max_sphere_fraction=max(abs(sphere/rs-1)),pairwise_phase_distance=max(np.linalg.norm(x-(np.roll(x,len(x)//2,axis=0)),axis=1)),vertical_excursion=float(np.ptp(z)),azimuth_excursion=float(np.ptp(np.unwrap(np.arctan2(x[:,1],x[:,0])))))
def limits(H,flip):
    pos=1+(flip<0);n=pos+3+6*H-2;lo=np.full(n,-3.5);hi=-lo
    lo[0]=.35;hi[0]=65.;
    if flip<0:lo[1],hi[1]=-20,20
    lo[pos:pos+3]=[np.log(.00015),np.log(.80),-.13];hi[pos:pos+3]=[np.log(.5),np.log(2.20),.13];return lo,hi
def controls():
    a=.3;w=.7;s=.03;H=2;c=np.array([[2.,a,0,.03,.02],[0.,0.,0.,0.,0.],[.4,.03,.23,.01,.02]])
    ph=np.array([.13,1.71]);st,ref,_,_=compute(6,-1,H,c[[0,2]].copy(),w,ph)
    st,r,j,d=field((6,-1,-1,0),H,c,w,0.,ph);err=np.max(abs(r[:,[0,2]]-ref));assert err<1e-13 and np.max(abs(r[:,1]))<1e-14
    f=(6,-1,-1,1);v=pack(c,w,s,-1);pr=Problem(f,H,25);F,J=pr.evaluate(v);step=1e-6
    fd=np.column_stack([(pr.evaluate(v+step*z)[0]-pr.evaluate(v-step*z)[0])/(2*step) for z in np.eye(len(v))])
    jerr=np.max(abs(fd-J));assert jerr<2e-7
    print(json.dumps(dict(controls='pass',independent_reflected_free_field_error=err,all_traveling_derivatives_error=jerr)),flush=True)
def initial(H,f):
    rec=next(json.loads(l) for l in (OUT/'choreo-final.jsonl').open() if json.loads(l)['index']==19)['refinements'][-1]
    base,w,_=unpack(rec['H'],np.array(rec['pars']));c=np.zeros((3,2*H+1));c[[0,2]]=base[:,:2*H+1]
    if f[2]>0:c[2,0]=0
    return c,w,0.
def solve(f,seed=None):
    H=3 if seed is None else {3:6,6:12,12:24,24:48}[seed['H']]
    if seed is None:c,w,s=initial(H,f)
    else:
        c0,w,s,_=chart(seed['H'],np.array(seed['pars']),f[2]);c=np.zeros((3,2*H+1));c[:,:c0.shape[1]]=c0
    pro=Problem(f,H,4*H+15);lo,hi=limits(H,f[2]);ans=[]
    for sc,amp,sp in ([(1.,1,0.),(np.sin(PI/8)/np.sin(PI/f[0]),1.,.0002),(1.,3.,-.0003),(1.15,1.,.001)] if seed is None else [(1.,1.,0.)]):
        cc=c.copy();cc[:,0]*=sc;cc[:,1:]*=amp;p=pack(cc,w,s+sp,f[2]);p=np.clip(p,lo+1e-8,hi-1e-8)
        sol=least_squares(lambda x:pro.evaluate(x)[0],p,jac=lambda x:pro.evaluate(x)[1],bounds=(lo,hi),x_scale='jac',ftol=2e-12,gtol=2e-12,xtol=2e-12,max_nfev=95)
        z=diagnose(f,H,sol.x);peak=float(max(abs(sol.fun)))
        if z is None:continue
        z.update(projected_max=peak,interior=float(min(np.r_[sol.x-lo,hi-sol.x])))
        if z['area_ratio']<.03 or z['min_gap']<.035*z['amplitude'] or z['interior']<1e-5:continue
        if not any(np.linalg.norm(np.array(b['pars'])-sol.x)<.005 for b in ans):ans.append(z)
    ans.sort(key=lambda z:z['projected_max'])
    return dict(family=f,H=H,best=ans)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['controls','screen','extend']);ap.add_argument('--H',type=int,default=3);ap.add_argument('--workers',type=int,default=4);a=ap.parse_args();controls()
    if a.mode=='controls':return
    if a.mode=='screen':
        jobs=[((m,tw,flip,h),None) for m in [4,6,8,10,12,16,20,24] for h in range(1,m//4+1) for flip in [-1,1] for tw in [-1,1]]
        out=OUT/'meridian-twisted-3.jsonl'
    else:
        jobs=[(tuple(z['family']),z) for l in (OUT/f'meridian-twisted-{a.H}.jsonl').open() for z in json.loads(l)['best'] if z['projected_max']<1e-5]
        out=OUT/f'meridian-twisted-{2*a.H}.jsonl'
    with ProcessPoolExecutor(max_workers=a.workers) as ex,out.open('w',buffering=1) as f:
        fs=[ex.submit(solve,*j) for j in jobs]
        for i,ft in enumerate(as_completed(fs)):
            z=ft.result();f.write(json.dumps(z)+'\n');print(i+1,len(fs),z['family'],[b['projected_max'] for b in z['best']],flush=True)
if __name__=='__main__':main()
