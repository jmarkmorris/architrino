"""Full-vector search for relative-periodic sphere, oblate and torus latitude oscillations."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor,as_completed

import numpy as np
from scipy.optimize import least_squares,brentq
from search import OUT,PTR
from precess_sphere import I32

LIB=ctypes.CDLL(str(OUT/'polar-path.dylib'))
LIB.polar_field.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_int,PTR,PTR,ctypes.c_int,I32,ctypes.c_int,PTR,PTR,
      ctypes.c_double,ctypes.c_double,ctypes.c_double,ctypes.c_double,PTR,PTR,PTR,PTR]
PI=np.pi


def embed(m,alt,b,trav,shift,twist):
    phi=2*PI*np.arange(m)/m;q=(-1.)**np.arange(m) if alt else np.ones(m)
    E=np.vstack((np.column_stack((phi,trav*phi,np.ones(m))),
                 np.column_stack((phi+twist*PI/m,trav*phi+shift*PI,-np.ones(m)))))
    return E,np.r_[q,b*q]


def direct(kind,c,E,q,rep,t,R,w,p,f):
    double=lambda a:np.ascontiguousarray(a,float)
    rep=np.ascontiguousarray(rep,np.int32);z=np.zeros((len(t),len(rep),3));A=z.copy();F=z.copy();d=np.zeros(3)
    st=LIB.polar_field(kind,(c.shape[1]-1)//2,len(q),double(E),double(q),len(rep),rep,len(t),double(t),double(c),
                       R,w,p,f,z,A,F,d)
    return st,z,A,F,d


def unpack(par,H,kind):
    R,w=np.exp(par[:2]);p=par[2];f=1. if kind==0 else par[3]
    start=3 if kind==0 else 4;theta,a=par[start:start+2]
    width=2*H+1;c=np.zeros((2,width));c[0,0]=theta;c[0,1]=a
    c[0,3:]=par[start+2:start+2+2*(H-1)]
    c[1,1:]=par[start+2+2*(H-1):]
    freq=np.arange(1,H+1)
    tbound=np.sum(freq*np.hypot(c[0,1::2],c[0,2::2]))
    zbound=np.sum(freq*np.hypot(c[1,1::2],c[1,2::2]))
    rmax=1.+f if kind==2 else 1.;arc=f if kind==2 else 1.
    speed=np.hypot(w*arc*tbound,rmax*(abs(p)+w*zbound))
    return c,R,w,p,f,speed


def limits(kind,H):
    lo=[np.log(.17),np.log(.085),-.69];hi=[np.log(9.5),np.log(1.5),.69]
    if kind:lo+=[.18 if kind==1 else .12];hi+=[.94 if kind==1 else .78]
    lo.extend([.32,.063] if kind!=2 else [.35,.063])
    hi.extend([1.36,.52] if kind!=2 else [2.75,.67])
    lo+= [-.20]*(2*H-2)+[-.38]*(2*H);hi+=[.20]*(2*H-2)+[.38]*(2*H)
    return np.array(lo),np.array(hi)


def evaluate(par,H,family,phases,full=False):
    kind,m,alt,b,trav,shift,twist=family;E,q=embed(m,alt,b,trav,shift,twist)
    c,R,w,p,f,v=unpack(par,H,kind);rep=list(range(len(q))) if full else [0,m]
    if v>=.985:return None if full else np.full((len(phases)*len(rep)*3,),3+4*(v-.985))
    st,z,A,F,d=direct(kind,c,E,q,rep,phases,R,w,p,f)
    if st:return None if full else np.full((len(phases)*len(rep)*3,),5.)
    den=max(np.sqrt(np.mean(A*A)),.00001);res=z.ravel()/den
    if not full:return res
    return dict(R=R,w=w,spin=p,shape=f,latitude=c[0,0],amplitude=c[0,1],speed_bound=v,
        normalized_rms=float(np.sqrt(np.mean(res*res))),peak=float(np.max(abs(res))),min_gap=d[0],min_D=d[1],
        root_residual=d[2],acceleration_rms=den,parameters=par.tolist(),
        latitude_speed_fraction=float(w*c[0,1]/(abs(p)+w*c[0,1])))


def project(par,kind,H,H1):
    c,R,w,p,f,v=unpack(np.array(par),H,kind);extra=np.zeros((2,2*H1+1));extra[:,:2*H+1]=c
    head=[np.log(R),np.log(w),p]+([f] if kind else [])
    return np.r_[head,extra[0,0],extra[0,1],extra[0,3:],extra[1,1:]]


def optim(family,H,starts,seed,initial=None):
    lo,hi=limits(family[0],H);rng=np.random.default_rng(seed)
    ph=2*PI*(np.arange(2*H+6)+.371)/(2*H+6)
    best=[]
    for j in range(starts):
        p=rng.uniform(lo,hi);k=3 if family[0]==0 else 4
        p[k+1]=rng.uniform(.083,.39)
        p[2]=rng.uniform(-.37,.51)
        p[k+2:]=rng.normal(0,.08,len(p)-k-2)
        p[1]=np.log(rng.uniform(.17,.95));p=np.clip(p,lo+1e-9,hi-1e-9)
        if initial is not None:p=project(initial['parameters'],family[0],initial['H'],H)
        sol=least_squares(lambda pp:evaluate(pp,H,family,ph),p,bounds=(lo,hi),x_scale='jac',max_nfev=85,
                         ftol=2e-9,gtol=2e-9,xtol=2e-9)
        z=evaluate(sol.x,H,family,2*PI*(np.arange(49)+.192)/49,True)
        if z is None or z['min_gap']<.045 or z['latitude_speed_fraction']<.08:continue
        z.update(H=H,inside=min(np.r_[sol.x-lo,hi-sol.x]),train_rms=np.sqrt(np.mean(sol.fun**2)))
        if not any(np.linalg.norm(sol.x-np.array(r['parameters']))<.003 for r in best):best.append(z)
    best.sort(key=lambda x:x['normalized_rms'])
    return dict(family=family,H=H,starts=starts,seed=seed,best=best[:4])


def controls():
    # Two members on one equator give a circular root and field known independently.
    c=np.array([[PI/2,0.,0.],[0.,0.,0.]]);E=np.array([[0.,0.,1.],[PI,0.,1.]])
    R=.68;p=.41;d=brentq(lambda x:x-2*np.cos(p*x/2),0,2,xtol=2e-15)
    st,z,A,F,diag=direct(0,c,E,[1.,-1.],[0],[0.],R,.27,p,1.)
    delta=np.array([1+np.cos(p*d),-np.sin(p*d),0.]);v=p*np.array([-np.sin(p*d),-np.cos(p*d),0.])
    want=-R**2*delta/((1+(R*d)**2)**1.5*(1-delta@v/d));err=np.max(abs(want-F[0,0]));assert st==0 and err<1e-14
    # The ordinary acceleration for a nonuniformly varying polar+toroidal
    # trajectory is independently checked by direct finite differences in time.
    c=np.array([[.65,.19,-.05,.013,.008],[0.,-.11,.03,.019,-.014]]);phi=.38;w=.77;p=-.33;f=.62
    E=np.array([[.2,.14,-1.]])
    def x(t,kind):
        th=phi+.14+w*t;vec=np.array([1,np.cos(th),np.sin(th),np.cos(2*th),np.sin(2*th)])
        lat,off=c@vec;az=.2+p*t+off
        rho=np.sin(lat) if kind<2 else 1+f*np.cos(lat)
        zz=f*np.cos(lat) if kind<2 else f*np.sin(lat)
        return np.array([rho*np.cos(az),rho*np.sin(az),-zz])
    h=.00025;errors=[]
    for kind in [1,2]:
        st,z,A,_,_=direct(kind,c,E,[1.],[0],[phi],R,w,p,f)
        e=np.max(abs((x(h,kind)-2*x(0.,kind)+x(-h,kind))/h**2-A[0,0]));errors.append(e)
        assert st==0 and e<2e-8
    print(json.dumps(dict(controls='pass',circular_pair_error=err,independent_polar_acceleration_errors=errors)),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['controls','search','refine']);ap.add_argument('--workers',type=int,default=6);ap.add_argument('--starts',type=int,default=5)
    a=ap.parse_args();controls()
    if a.mode=='controls':exit()
    dest=OUT/f'polar-path-{a.mode}-{a.starts}.jsonl'
    with ProcessPoolExecutor(max_workers=a.workers) as ex,dest.open('w',buffering=1) as output:
        jobs=[]
        if a.mode=='search':
            fs=[]
            for kind in range(3):
                for m in [2,3,4,6,8]:
                    pol=[(0,-1)]+([(1,-1),(1,1)] if m%2==0 else [])
                    for alt,b in pol:
                        for trav,shift,twist in [(0,0,0),(0,1,1),(1,0,1),(1,1,0),(m//2,0,1)]:
                            fam=(kind,m,alt,b,trav,shift,twist)
                            if fam not in fs:fs.append(fam)
            jobs=[ex.submit(optim,f,1,a.starts,883311+23*i) for i,f in enumerate(fs)]
        else:
            rows=[json.loads(l) for l in (OUT/f'polar-path-search-{a.starts}.jsonl').open()]
            pool=[(r['family'],b) for r in rows for b in r['best'] if b['normalized_rms']<.17]
            pool.sort(key=lambda a:a[1]['normalized_rms'])
            jobs=[ex.submit(optim,f,3,1,811391+i,initial=b) for i,(f,b) in enumerate(pool[:85])]
        for i,ff in enumerate(as_completed(jobs)):
            r=ff.result();output.write(json.dumps(r)+'\n');print(i+1,len(jobs),r['family'],[b['normalized_rms'] for b in r['best'][:1]],flush=True)
