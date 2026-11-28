"""Remove the sphere after actual constrained evolution, retaining every emitted history segment."""
import argparse
import collections
import concurrent.futures
import ctypes
import json
import numpy as np
from prepare import DATA,draw,unit
from research import PTR,integrate
LIB=None


def release(x,v,q,r,h,warm,duration,band=.01):
    global LIB
    if LIB is None:
        LIB=ctypes.CDLL(str(DATA/'sphere.dylib'))
        LIB.release_warmed_sphere.argtypes=[ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_double,PTR,PTR,PTR,PTR,PTR,ctypes.POINTER(ctypes.c_int),ctypes.c_double]
    n=len(q);pre=round(warm/h);steps=pre+round(duration/h)
    x,v,q=(np.ascontiguousarray(a,float) for a in (x,v,q))
    data=np.empty((steps+2,12*n+1));tele=np.full(10,np.nan);em=ctypes.c_int(0)
    st=LIB.release_warmed_sphere(n,r,h,steps,1,pre,.98,q,x,v,data,tele,ctypes.byref(em),band)
    data=data[:em.value]
    return st,data[:,0],data[:,1:].reshape(-1,n,4,3)


def controls():
    r=1.;x,v,q=draw('one',r,.4,9)
    for warm in [0.,.5,2.]:
        st,t,state=release(x,v,q,r,.002,warm,3.)
        assert st==5
        exact=warm+np.sqrt(1.01**2-1)/.4
        assert t[-2]<exact<=t[-1]
        k=round(warm/.002)
        td,xx,vv,*_=integrate(x,v,q,r,True,.002,warm)
        assert np.max(abs(xx-state[:k+1,:,0,:]))<2e-14
        expected=state[k,0,0]+(t[-1]-warm)*state[k,0,1]
        assert np.linalg.norm(state[-1,0,0]-expected)<2e-13
    print('Exact constrained prefix, release point/velocity and subsequent tangent-line exit passed at three switch times.',flush=True)


def select():
    out=[]
    for f in (DATA/'independent').glob('*.json'):
        a=json.loads(f.read_text())
        if not a['surface']:continue
        r=a['radius'];end=a['pre95']
        with np.load(f.with_suffix('.npz')) as g:
            t=g['time'];sup=np.linalg.norm(g['support'],axis=-1);v=np.linalg.norm(g['v'],axis=-1)
        # Full initial great-circle emissions flush by 2R throughout the constrained prefix.
        tmin=2*r
        ok=np.flatnonzero((t>=tmin)&(t<=end-.2)&(np.min(v,axis=1)>.02))
        if not len(ok):continue
        h=t[1]-t[0]
        window=max(1,round(min(1.,.5*r)/h))
        local=np.max(sup*r,axis=1)/np.maximum(np.mean(v*v,axis=1),1e-10)
        score=np.convolve(local,np.ones(window)/window,mode='full')[:len(t)]
        best=ok[np.argmin(score[ok])]
        for label,k in [('minimum',best),('middle',ok[len(ok)//2])]:
            out.append((a,float(t[k]),label,float(score[k])))
    return out


def case(task):
    a,warm,label,score=task;r=a['radius'];h=a['h']
    x,v,q=draw(a['kind'],r,a['speed'],a['seed'])
    st,t,s=release(x,v,q,r,h,warm,80)
    use=t>=warm-1e-10
    if not np.any(use):raise ArithmeticError((st,warm,t[-1]))
    xx=s[use,:,0,:];vu=s[use,:,1,:]
    uu=unit(xx);arc=2*np.arcsin(np.minimum(1,np.linalg.norm(np.diff(uu,axis=0),axis=-1)/2)).sum(axis=0)/(2*np.pi)
    return dict(kind=a['kind'],r=r,w=a['speed'],seed=a['seed'],label=label,t0=warm,t=float(t[-1]-warm),h=h,
                score=score,status=st,least_arc=float(min(arc)),mean_arc=float(np.mean(arc)),
                speed0=np.linalg.norm(vu[0],axis=1).tolist(),points=len(xx))


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');a=p.parse_args()
    if a.controls:return controls()
    jobs=select()
    with concurrent.futures.ProcessPoolExecutor(2) as pool:rows=list(pool.map(case,jobs))
    (DATA/'warm-release.json').write_text(json.dumps(rows,indent=1));print(len(rows),collections.Counter(r['status']for r in rows),flush=True)
if __name__=='__main__':main()
