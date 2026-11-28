"""Independent Floquet refinement of rates suggested by free 3D stroboscopic releases."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.linalg import svd,eigvals
from choreo import OUT,PI
from choreo_floquet import Floquet,retarded_table,polish,controls as base_controls


def dmd(X,rank):
    a=X[:-1].T;b=X[1:].T
    u,s,v=svd(a,full_matrices=False)
    r=min(rank,int(np.sum(s>s[0]*1e-8)))
    return eigvals(u[:,:r].conj().T@b@v[:r].conj().T/s[:r])


def controls():
    base_controls()
    t=np.arange(30);z=[1.1*np.exp(.19j),.96*np.exp(-.08j)]
    X=np.column_stack([z[0]**t,z[1]**t])@np.array([[1,.4j],[-.2,1.1j]])
    rr=dmd(X,2);assert max(min(abs(y-rr)) for y in z)<2e-14
    print('Known two growing/decaying complex multipliers recovered.',flush=True)


def run(i,seed):
    n={17:32,18:48}[i];rec=json.loads(Path(__file__).with_name(f'population_{n}_waveform.json').read_text())
    c=np.array(rec['c'],float);w=float(rec['w']);H=74;a=c[0,1]
    p=np.r_[c[:,0],np.log(a),np.log(w),c[0,3:2*H+1]/a,c[1,1:2*H+1]/a]
    row=dict(H=H,pars=p,m=n//2,twist=rec['twist']);tab=retarded_table(row,127)
    x=np.load(OUT/f'population-stroboscopic-certified-{i}-1-1e-05-{seed}.npz');P=float(x['period'])
    X=x['sector'];t=x['t']/P;A=np.linalg.norm(X.reshape(len(t),X.shape[1],-1),axis=2)
    rr=[]
    for k in [0,n//4]:
        data=X[:,k].reshape(len(t),-1);tags=[(34,80),(64,104),(86,126),(95,145)]
        seeds=[]
        for lo,hi in tags:
            aa=data[(t>=lo)&(t<=hi)]
            for rank in [2,4,6]:
                for mu in dmd(aa,rank):
                    z=np.log(mu)/P
                    if .002<z.real<.105 and abs(z.imag)<w/2 and all(abs(z-y)>8e-4 for y in seeds):seeds.append(z)
        seeds.extend([.017+.002j,.023+.015j,.018+.055j,.027+.022j])
        low=Floquet(tab,3,k);high=Floquet(tab,7,k);fresh=Floquet(tab,11,k);found=[]
        for z in seeds:
            q=polish(low,z)
            if q is None or q[0].real<.002:continue
            if any(abs(q[0]-r['lo'])<2e-5 for r in found):continue
            h=polish(high,q[0]);f=polish(fresh,h[0]) if h else None
            if not f or f[0].real<.002 or abs(f[0]-h[0])>.005*abs(f[0])+1e-6:continue
            found.append(dict(lo=q[0],high=h[0],fine=f[0],res=f[1]))
        found.sort(key=lambda u:-u['fine'].real)
        for y in found:
            for key in ['lo','high','fine']:y[key]=[y[key].real,y[key].imag]
        rr.append(dict(k=k,growth=found,strobe_late20=[float(np.log(A[j,k]/A[j-20,k])/(20*P)) for j in [80,100,120]]))
    return rr


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','measure']);p.add_argument('--index',type=int);p.add_argument('--seed',type=int,default=731);a=p.parse_args();controls()
    if a.mode=='measure':
        z=run(a.index,a.seed);(OUT/f'population-full-growth-{a.index}.json').write_text(json.dumps(z,indent=2)+'\n');print(json.dumps(z))
if __name__=='__main__':main()
