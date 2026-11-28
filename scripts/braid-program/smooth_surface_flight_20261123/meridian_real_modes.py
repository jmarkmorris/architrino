"""Real characteristic-root proposals within reflected-meridian symmetry sectors."""
import json
import numpy as np
from scipy.linalg import det
from scipy.optimize import brentq
from choreo_floquet import retarded_table,controls
from choreo import OUT
class EvenMode:
    def __init__(self,tab,K,section,chi):
        self.w,m,H,rows=tab;self.h=h=np.arange(-K,K+1);self.Q=Q=len(H[0]);self.n=n=len(h);ix=(h[:,None]-h[None,:])%Q
        self.idx=ix;sel=[0,2]
        self.local=np.fft.fft(H[0][:,sel][:,:,sel],axis=0)[ix].transpose(0,2,1,3).reshape(2*n,2*n)/Q
        self.edges=[]
        for i,s,j,d,J,W in rows:
            if i:continue
            J=J[:,sel][:,:,sel];W=W[:,sel][:,:,sel];ph=(section**s)*(chi**j)*np.exp((-1j*self.w*d[:,None]+s*1j*np.pi)*h)
            self.edges.append((d,ph[:,:,None,None]*(J[:,None]-W[:,None]*(1j*self.w*h)[None,:,None,None]),ph[:,:,None,None]*W[:,None]))
    def M(self,x):
        h=self.h;Q=self.Q;ix=self.idx;omega=self.w
        E=sum(np.exp(-x*d)[:,None,None,None]*(B-x*W) for d,B,W in self.edges)
        T=np.fft.fft(E,axis=0)[ix,np.arange(self.n)[None,:]].transpose(0,2,1,3).reshape(2*self.n,2*self.n)/Q-self.local
        T.flat[::T.shape[0]+1]+=np.repeat((x+1j*omega*h)**2,2)
        factors=np.ones(h.shape);factors[h!=0]=-1/h[h!=0]**2
        return T*np.repeat(factors,2)[None,:]/omega**2
def main():
    controls()
    d=1.4;g=(1+d*d)**-1.5;w=.61;Q=17;H=np.zeros((2,Q,3,3));H[:,:,2,2]=g
    W=np.zeros((Q,3,3));J=W.copy();J[:,2,2]=g
    eq=EvenMode((w,1,H,[(0,1,0,np.full(Q,d),J,W)]),2,-1,1)
    l=brentq(lambda x:x*x-g*(1+np.exp(-d*x)),0,1)
    assert abs(eq.M(l)[5,5])<1e-11
    print('Reduced meridian characteristic control passed.',flush=True)
    from argparse import ArgumentParser
    p=ArgumentParser();p.add_argument('mode',choices=['controls','scan']);a=p.parse_args()
    if a.mode=='controls':return
    allres=[]
    for r in [json.loads(l) for l in (OUT/'choreo-final.jsonl').open()]:
        tab=retarded_table(r['refinements'][-1],97)
        for sec in [-1,1]:
            for chi in [-1,1]:
                eng=EvenMode(tab,7,sec,chi);L=np.r_[np.geomspace(.0002,.014,20),np.arange(.015,.40,.003)]
                signs=[]
                for x in L:
                    s,ld=np.linalg.slogdet(eng.M(x));assert abs(s.imag)<1e-4;signs.append(s.real)
                zz=[]
                for a,b,sa,sb in zip(L,L[1:],signs,signs[1:]):
                    if sa*sb<0:
                        f=lambda x:det(eng.M(x)).real
                        zz.append(brentq(f,a,b))
                ans=dict(index=r['index'],sheet_sign=sec,plane_sign=chi,positive_real=zz)
                allres.append(ans);print(json.dumps(ans),flush=True)
    (OUT/'meridian-real-root-screen.json').write_text(json.dumps(allres,indent=2)+'\n')
if __name__=='__main__':main()
