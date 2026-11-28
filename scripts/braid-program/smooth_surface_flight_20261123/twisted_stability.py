"""Independent bisection-root Cartesian audit and Floquet screens for traveling phases."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import det
from choreo import OUT,PI
from twisted_meridian import chart,field,controls as base_controls
I=np.eye(3);J=np.array([[0,-1,0],[1,0,0],[0,0,0]]);J2=J@J
def evalprof(c,t,j=0):
    H=(c.shape[1]-1)//2;k=np.arange(H+1);q=np.column_stack([c[:,0],c[:,1::2]-1j*c[:,2::2]])*(1j*k)**j
    return np.stack([np.polynomial.polynomial.polyval(np.exp(1j*t),v).real for v in q],axis=1)
def rot3(t,flip):
    F=np.zeros((len(t),3,3));F[:,0,0]=F[:,1,1]=np.cos(t);F[:,0,1]=-np.sin(t);F[:,1,0]=np.sin(t);F[:,2,2]=flip;return F
def op(M,v):return np.einsum('qij,qj->qi',M,v)
def material(c,w,s,phase):
    x=evalprof(c,phase);u=evalprof(c,phase,1);v=evalprof(c,phase,2)
    return x,w*u+s*x@J.T,w*w*v+2*w*s*u@J.T+s*s*x@J2.T
def table(c,w,spin,family,Q):
    m,tw,fl,h=family;phase=2*PI*np.arange(Q)/Q;x,_,req=material(c,w,spin,phase)
    field=np.zeros_like(x);loc=np.zeros((Q,3,3));rts=[]
    b=np.linalg.norm(abs(c[:,0])+np.hypot(c[:,1::2],c[:,2::2]).sum(1))
    for j in range(2*m):
        if j==0:continue
        plane,sheet=divmod(j,2);ang=2*PI*plane/m;off=h*ang+PI*sheet;q=tw**plane*(-1)**sheet;flip=fl**plane
        def geom(d):
            S=phase+off-w*d;E=rot3(ang-spin*d,flip);yy=evalprof(c,S);return S,E,x-op(E,yy)
        a=np.zeros(Q);bhi=np.full(Q,2*b+1)
        for _ in range(54):
            d=(a+bhi)/2;_,_,r=geom(d);g=d-np.linalg.norm(r,axis=1)
            a=np.where(g<0,d,a);bhi=np.where(g>=0,d,bhi)
        d=(a+bhi)/2;S,E,r=geom(d);_,v,acc=material(c,w,spin,S);v=op(E,v);acc=op(E,acc)
        n=r/d[:,None];nu=(n*v).sum(1);D=1/(1-nu);g=q/(1+d*d)**1.5;alpha=3*d*d/(1+d*d);pv=v-nu[:,None]*n
        outer=lambda a,b:np.einsum('qi,qj->qij',a,b)
        nn=outer(n,n);HS=g[:,None,None]*((I[None]-alpha[:,None,None]*nn)*D[:,None,None]+(outer(v-(alpha*nu)[:,None]*n,n)+outer(n,pv))*D[:,None,None]**2+nn*((pv*pv).sum(1)-d*(n*acc).sum(1))[:,None,None]*D[:,None,None]**3)
        WW=(g*d*D**2)[:,None,None]*nn;loc+=HS;field+=(g*D)[:,None]*r
        rts.append((plane,sheet,off,d,np.einsum('qij,qjk->qik',HS,E),np.einsum('qij,qjk->qik',WW,E)))
    return (w,spin,loc,rts),float(np.linalg.norm(req-field)/np.linalg.norm(req))
class Engine:
    def __init__(self,tab,K,chi,eta):
        self.w,self.spin,H,rows=tab;self.h=np.arange(-K,K+1);self.n=len(self.h);self.Q=len(H);idx=(self.h[:,None]-self.h[None,:])%self.Q;self.idx=idx
        self.loc=np.fft.fft(H,axis=0)[idx].transpose(0,2,1,3).reshape(3*self.n,3*self.n)/self.Q
        self.ds=[];self.B=[];self.W=[]
        for j,s,off,d,H,W in rows:
            P=(chi**j)*(eta**s)*np.exp(1j*(off-self.w*d[:,None])*self.h)
            self.ds.append(d)
            self.B.append(P[:,:,None,None]*(H[:,None,:,:]-W[:,None,:,:]*(1j*self.w*self.h)[None,:,None,None]-self.spin*np.einsum('qij,jk->qik',W,J)[:,None,:,:]))
            self.W.append(P[:,:,None,None]*W[:,None,:,:])
        self.ds=np.stack(self.ds);self.B=np.stack(self.B);self.W=np.stack(self.W)
        self.f=np.ones(len(self.h));ix=self.h!=0;self.f[ix]=-1/self.h[ix]**2
    def M(self,x):
        w=self.w;s=self.spin;h=self.h;ix=self.idx;e=np.exp(-x*self.ds)
        C=np.einsum('rq,rqhij->qhij',e,self.B)-x*np.einsum('rq,rqhij->qhij',e,self.W)
        A=np.fft.fft(C,axis=0)[ix,np.arange(len(h))[None,:]].transpose(0,2,1,3).reshape(3*self.n,3*self.n)/self.Q-self.loc
        for i,k in enumerate(h):z=x+1j*k*w;A[3*i:3*i+3,3*i:3*i+3]+=z*z*I+2*z*s*J+s*s*J2
        return A*np.repeat(self.f,3)[None,:]/w**2
def scan(i,rec):
    fam=rec['family'];c,w,s,_=chart(rec['H'],np.array(rec['pars']),fam[2]);tab,err=table(c,w,s,fam,129)
    roots=[]
    for chi,eta in [(1,1),(-1,1),(1,-1),(-1,-1)]:
        eng=Engine(tab,5,chi,eta);xx=np.geomspace(.0001,.46,62);fdet=lambda x:np.linalg.slogdet(eng.M(x))[0].real
        ss=[fdet(x) for x in xx]
        for a,b,sa,sb in zip(xx,xx[1:],ss,ss[1:]):
            if sa*sb>=0:continue
            z=brentq(fdet,a,b);h=Engine(tab,9,chi,eta);test=lambda x:np.linalg.slogdet(h.M(x))[0].real
            try:ref=brentq(test,.9*z,1.1*z)
            except ValueError:continue
            roots.append([chi,eta,z,ref])
        if roots:break
    return dict(index=i,family=fam,H=rec['H'],independent_rms=err,real_roots=roots,spin=s,max_tube_fraction=rec['max_tube_fraction'],amplitude=rec['amplitude'])
def controls():
    base_controls()
    c=np.array([[2.,.2,0.,.02,.01],[0.,0.,.03,.01,.02],[.3,.05,.16,.02,-.02]])
    fam=(4,-1,-1,1);w=.91;s=.08;Q=17;t=2*PI*np.arange(Q)/Q
    tab,rr=table(c,w,s,fam,Q);st,F,_,_=field(fam,2,c,w,s,t,False);_,_,a=material(c,w,s,t)
    assert abs(rr-np.linalg.norm(F)/np.linalg.norm(a))<1e-12
    K=3;eng=Engine((w,s,np.zeros((Q,3,3)),[(0,0,0,np.ones(Q),np.zeros((Q,3,3)),np.zeros((Q,3,3)))]),K,1,1)
    z=.3+.2j;vec=np.array([.5,1.2,-.3]);u=np.zeros(3*(2*K+1),complex);u[3*K:3*K+3]=vec
    expect=((z*I+s*J)@(z*I+s*J)@vec)/(w*w);assert np.max(abs((eng.M(z)@u)[3*K:3*K+3]-expect))<1e-12
    print(json.dumps(dict(controls='pass',independent_traveling_field_rms_error=abs(rr-np.linalg.norm(F)/np.linalg.norm(a)),rotating_free_zero_harmonic=True)),flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','scan']);p.add_argument('--H',type=int,default=24);p.add_argument('--workers',type=int,default=4);p.add_argument('--limit',type=int,default=14);a=p.parse_args();controls()
    if a.mode=='controls':return
    rows=[z for l in (OUT/f'meridian-twisted-{a.H}.jsonl').open() for z in json.loads(l)['best'] if z['projected_max']<1e-5]
    rows.sort(key=lambda u:(u['max_tube_fraction'] or 1,u['rms_relative']))
    chosen=[]
    for z in rows:
        if any(max(abs(z['omega']-r['omega']),abs(z['mean_radius']-r['mean_radius']),abs(abs(z['mean_height'])-abs(r['mean_height'])))<1e-4 for r in chosen):continue
        chosen.append(z)
        if len(chosen)>=a.limit:break
    with ProcessPoolExecutor(max_workers=a.workers) as ex,(OUT/f'meridian-twisted-stability-{a.H}.jsonl').open('w',buffering=1) as f:
        fs=[ex.submit(scan,i,z) for i,z in enumerate(chosen)]
        for i,ft in enumerate(as_completed(fs)):
            z=ft.result();f.write(json.dumps(z)+'\n');print(i+1,len(fs),z['index'],z['real_roots'],flush=True)
if __name__=='__main__':main()
