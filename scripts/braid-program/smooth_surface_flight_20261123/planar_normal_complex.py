"""Complex transverse Floquet seeds from the slow-frequency quadratic projection."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from scipy.linalg import eig
from choreo import OUT,PI
from twisted_meridian import chart
from twisted_stability import table
from planar_normal import Normal,rows,controls


def term(m,z,p):
    C=np.einsum('rq,rqk->qk',(-m.d)**p*np.exp(-z*m.d),m.B)
    v=np.fft.fft(C,axis=0)[m.idx,np.arange(len(m.freq))[None,:]]/m.Q
    if p==0:return v-m.loc+np.diag((z+1j*m.freq*m.w)**2)
    if p==1:return v+np.diag(2*(z+1j*m.freq*m.w))
    if p==2:return v+2*np.eye(len(m.freq))
    raise ValueError(p)


def seeds(m):
    A=term(m,0,0);B=term(m,0,1);C=term(m,0,2)/2;n=len(A);I=np.eye(n);O=np.zeros_like(A)
    left=np.block([[O,I],[-A,-B]]);right=np.block([[I,O],[O,C]])
    return eig(left,right,right=False)


def polish(m,z):
    for k in range(15):
        M=term(m,z,0);D=term(m,z,1)
        left,_,right=np.linalg.svd(M);v=right[-1].conj();l=left[:,-1].conj()
        a=l@D@v
        if abs(a)<2e-8:return None
        corr=(l@M@v)/a
        if abs(corr)<2e-11:return z
        z-=corr
        if not np.isfinite(z) or abs(z)>.4:return None
    return None


def run(i,r):
    fam=r['family'];c,w,s,_=chart(r['H'],np.array(r['pars']),1);tab,err=table(c,w,s,fam,97)
    roots=[]
    for j in range(fam[0]//2+1):
        # All characters of the real cyclic group represented by this half and their conjugates.
        chi=np.exp(2j*PI*j/fam[0])
        for eta in (1,-1):
            a=Normal(tab,5,chi,eta);b=Normal(tab,10,chi,eta)
            near=sorted([z for z in seeds(a) if z.real>2e-6 and abs(z)<.23],key=lambda z:-z.real)
            for z in near:
                x=polish(a,z)
                if x is None or x.real<1e-5:continue
                y=polish(b,x)
                if y is None or y.real<1e-5 or abs(y-x)>.012*abs(x)+5e-7:continue
                roots.append([j,eta,x.real,x.imag,y.real,y.imag]);break
            if roots:break
        if roots:break
    return dict(index=i,family=fam,R=r['R'],A=r['amplitude'],independent_rms=err,normal_roots=roots)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','scan']);p.add_argument('--workers',type=int,default=3);a=p.parse_args();controls()
    Q=17;D=np.full(Q,.4);H=np.zeros((Q,3,3));H[:,2,2]=-.58;tab=(.9,0.,H,[(0,1,0,D,H.copy(),np.zeros_like(H))]);m=Normal(tab,4,1,-1)
    z=.03+.08j;assert np.max(abs(term(m,z,0)-m.matrix(z)))<1e-14
    assert np.max(abs(term(m,z,1)-(m.matrix(z+1e-5)-m.matrix(z-1e-5))/2e-5))<1e-9
    print('Analytic derivative of the full delayed characteristic verified on constant-delay pair.',flush=True)
    if a.mode=='scan':
        rr=rows()
        with ProcessPoolExecutor(max_workers=a.workers) as ex,(OUT/'planar-traveling-complex-48.jsonl').open('w',buffering=1) as hf:
            fs=[ex.submit(run,i,r) for i,r in enumerate(rr)]
            for j,ft in enumerate(as_completed(fs)):
                r=ft.result();hf.write(json.dumps(r)+'\n')
                if j%12==0:print(j+1,len(fs),r['index'],r['normal_roots'],flush=True)
if __name__=='__main__':main()
