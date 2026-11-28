"""Choose the finite Fourier cutoff for a normalized complex Floquet eigenpair."""
import json
import numpy as np
from chain_wave_floquet import Floquet,weights
from chain_wave_free import shape
from search import OUT

if __name__=='__main__':
 r=json.loads((OUT/'chain-wave-series-72.json').read_text());w=r['w'];c=shape(np.array(r['c']));table=weights(c,w,601)
 for line in (OUT/'chain-wave-mode-series-72.jsonl').open():
    mode=json.loads(line);lam=complex(*mode['rate']);Kbig=72
    y=(np.array(mode['real'])+1j*np.array(mode['imag']));d=len(y);y=y.flatten()
    e=Floquet(table,w,2,Kbig,mode['direction'],mode['parity'])
    R=np.tile(1/(lam+1j*w*e.F)**2,d);M=e.matrix(lam);J=M*R[None,:]
    C=e.matrix(lam,True)@y;res=np.linalg.norm(M@y)
    piv=mode['pivot'];ipiv=piv[0]*e.n+piv[1]+Kbig
    for K in [12,24,32,40]:
        low=np.flatnonzero(np.tile(abs(e.F)<=K,d));high=np.flatnonzero(np.tile(abs(e.F)>K,d));n=len(low)
        Mlow=np.zeros((n+1,n+1),complex);Mlow[:-1,:-1]=J[low,:][:,low]
        Mlow[:-1,-1]=C[low];Mlow[-1,np.flatnonzero(low==ipiv)[0]]=1.
        b=np.linalg.norm(np.linalg.inv(Mlow));s=np.hypot(np.linalg.norm(J[high,:][:,low]),np.linalg.norm(C[high]))
        if mode['direction']=='axial':H=4.2;W=.75
        else:H=1.38;W=0.
        zmin=float(w*(K+1)-abs(lam.imag));t=np.sqrt(d)*4*(H*2.34/zmin**2+W*1.34/zmin)
        den=1-t-b*s*t
        norm=b+(1+b*t)*(1+s*b)/den if den>0 else -1
        print(mode['direction'],mode['parity'],round(lam.real,5),'K',K,'b',round(b,2),'s',round(s,4),'t',round(t,3),'norm',round(norm,2),'res',res)
