"""Normal variational equation of arbitrary planar traveling profiles."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from scipy.optimize import brentq
from choreo import OUT,PI
from twisted_meridian import chart
from twisted_stability import table,controls as previous_controls


class Normal:
    def __init__(self,tab,K,chi,eta):
        self.w,s,H,V=tab;self.freq=np.arange(-K,K+1);self.Q=Q=len(H);idx=(self.freq[:,None]-self.freq[None,:])%Q;self.idx=idx
        self.loc=np.fft.fft(H[:,2,2])[idx]/Q
        self.d=np.stack([e[3] for e in V])
        self.B=np.stack([(chi**j)*(eta**a)*np.exp(1j*(off-self.w*d[:,None])*self.freq)*M[:,2,2,None] for j,a,off,d,M,W in V])
    def matrix(self,z):
        C=np.einsum('rq,rqk->qk',np.exp(-z*self.d),self.B)
        mat=np.fft.fft(C,axis=0)[self.idx,np.arange(len(self.freq))[None,:]]/self.Q-self.loc
        return mat+np.diag((z+1j*self.freq*self.w)**2)
    def sign(self,x):return np.linalg.slogdet(self.matrix(x))[0].real


def controls():
    previous_controls();Q=17;h=2;w=.9;d=.4;g=-.58;H=np.zeros((Q,3,3));H[:,2,2]=g
    tab=(w,0.,H,[(0,1,0,np.full(Q,d),H.copy(),np.zeros_like(H))]);m=Normal(tab,h,1,-1);z=.23+.18j
    expect=[(z+1j*k*w)**2-g-g*np.exp(-(z+1j*k*w)*d) for k in range(-h,h+1)]
    assert np.max(abs(m.matrix(z)-np.diag(expect)))<1e-14
    print('Exact constant-delay transverse characteristic of an opposite pair passed.',flush=True)


def rows():
    rr=[z for l in (OUT/'planar-traveling-48.jsonl').open() for z in json.loads(l)['best']]
    rr.sort(key=lambda r:r['residual']);out=[]
    for z in rr:
        if any(max(abs(z['R']-r['R']),abs(z['amplitude']-r['amplitude']),abs(z['area_ratio']-r['area_ratio']))<1e-4 for r in out):continue
        out.append(z)
    return out


def test(i,r):
    fam=r['family'];c,w,s,_=chart(r['H'],np.array(r['pars']),1);tab,err=table(c,w,s,fam,97);roots=[]
    assert max(np.max(abs(e[5][:,2,:])) for e in tab[-1])<1e-16
    checks=[(1,1),(1,-1)]+([(-1,1),(-1,-1)] if fam[0]%2==0 else [])
    x=np.geomspace(.000006,.3,96)
    for chi,eta in checks:
        m=Normal(tab,5,chi,eta);ss=[m.sign(y) for y in x];hi=Normal(tab,11,chi,eta)
        for a,b,fa,fb in zip(x,x[1:],ss,ss[1:]):
            if fa*fb>=0:continue
            z=brentq(m.sign,a,b)
            try:y=brentq(hi.sign,.93*z,1.07*z)
            except ValueError:continue
            roots.append([chi,eta,z,y])
        if roots:break
    return dict(index=i,family=fam,R=r['R'],A=r['amplitude'],omega=w,spin=s,independent_rms=err,real_normal_roots=roots)

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','scan']);p.add_argument('--workers',type=int,default=3);a=p.parse_args();controls()
    if a.mode=='scan':
        rr=rows()
        with ProcessPoolExecutor(max_workers=a.workers) as ex,(OUT/'planar-traveling-normal-48.jsonl').open('w',buffering=1) as f:
            fs=[ex.submit(test,i,z) for i,z in enumerate(rr)]
            for j,ft in enumerate(as_completed(fs)):
                z=ft.result();f.write(json.dumps(z)+'\n')
                if j%12==0:print(j+1,len(fs),z['index'],z['real_normal_roots'],flush=True)
if __name__=='__main__':main()
