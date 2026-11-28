"""Fourier search for free, standing linear breathers of symmetric odd chains."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
from scipy.optimize import least_squares
from scipy.optimize import brentq

from search import OUT,PTR
from choreo import basis

LIB=ctypes.CDLL(str(OUT/'chain-breather.dylib'))
LIB.chain_periodic.argtypes=[ctypes.c_int,ctypes.c_int,PTR,ctypes.c_double,ctypes.c_int,
                             PTR,ctypes.c_int,PTR,PTR,PTR]
LIB.chain_periodic.restype=ctypes.c_int
TAU=2*np.pi


def field(c,w,t,der=True):
    c=np.ascontiguousarray(c,float);t=np.ascontiguousarray(t,float)
    m,width=c.shape;H=(width-1)//2
    r=np.zeros((len(t),m));j=np.zeros((len(t),m,c.size+1));d=np.zeros(4)
    status=LIB.chain_periodic(m,H,c,w,len(t),t,int(der),r,j,d)
    return status,r,j,d


class Problem:
    def __init__(self,m,H,pivot,extra=9,shift=.0):
        self.m=m;self.H=H;self.width=2*H+1;self.pivot=pivot
        self.time=TAU*(np.arange(4*H+extra)+shift)/(4*H+extra)
        self.projection=basis(H,self.time)[0].T/len(self.time);self.projection[1:]*=2
        self.free=[(j,k) for j in range(m) for k in range(1,self.width) if j!=pivot or k>2]
        self.cache=None

    def unpack(self,p):
        m=self.m;c=np.zeros((m,self.width));a,w=np.exp(p[m:m+2])
        c[:,0]=p[:m];c[self.pivot,1]=a
        d=np.zeros((c.size+1,len(p)));d[-1,m+1]=w
        for j in range(m):d[j*self.width,j]=1.
        for i,(j,k) in enumerate(self.free):
            c[j,k]=a*p[m+2+i]
            d[j*self.width+k,m+2+i]=a
        d[:-1,m]=np.where(np.arange(c.size)%self.width,c.ravel(),0.)
        return c,w,d

    def pack(self,c,w):
        a=c[self.pivot,1]
        return np.r_[c[:,0],np.log(a),np.log(w),[c[j,k]/a for j,k in self.free]]

    def speed(self,c,w):
        freq=np.arange(1,self.H+1)
        bounds=np.hypot(c[:,1::2],c[:,2::2])@freq
        j=np.argmax(bounds);bound=bounds[j]*w
        return bound,j

    def evaluate(self,p):
        if self.cache is not None and np.array_equal(p,self.cache[0]):return self.cache[1:]
        c,w,D=self.unpack(p);a=c[self.pivot,1];bound,jmax=self.speed(c,w)
        if bound>=.998:
            # A certified trigonometric velocity bound and its active derivative.
            deriv=np.zeros(c.size+1)
            for k in range(1,self.H+1):
                pair=c[jmax,2*k-1:2*k+1];mag=np.linalg.norm(pair)
                if mag:deriv[jmax*self.width+2*k-1:jmax*self.width+2*k+1]=w*k*pair/mag
            deriv[-1]=bound/w
            F=np.full(len(p),10+bound);J=np.tile(deriv@D,(len(p),1))
        else:
            st,raw,jac,diag=field(c,w,self.time)
            if st:
                F=np.full(len(p),12.);J=np.zeros((len(p),len(p)));J[:,self.m]=1.
            else:
                F=(self.projection@raw).T.ravel()/(a*w*w)
                J=np.einsum('kt,tmv,vp->mkp',self.projection,jac,D,optimize=True).reshape((-1,len(p)))/(a*w*w)
                J[:,self.m]-=F;J[:,self.m+1]-=2*F
        self.cache=(p.copy(),F,J)
        return F,J

    def audit(self,p,n):
        c,w,_=self.unpack(p);a=c[self.pivot,1]
        t=TAU*(np.arange(n)+.3719)/n
        st,res,_,d=field(c,w,t,False)
        if st:return None
        b,db,ddb=basis(self.H,t);x=b@c.T
        acc=w*w*ddb@c.T
        rr=np.sqrt(np.mean(res*res))/np.sqrt(np.mean(acc*acc))
        diffs=np.diff(np.column_stack((np.zeros(len(t)),x)),axis=1)
        return dict(c=c.tolist(),w=w,a=a,relative_rms=float(rr),max_residual=float(max(abs(res).flat)),
                    min_sample_gap=d[0],min_ordered_gap=float(diffs.min()),Dmin=d[1],root_defect=d[2],
                    speed_bound=float(self.speed(c,w)[0]),rms_required=float(np.sqrt(np.mean(acc*acc))),
                    body_amplitudes=np.ptp(x,axis=0).tolist())


def limits(m,H,x):
    radius=x[-1];gap=min(np.diff(np.r_[0.,x]));width=m*(2*H+1)
    lo=np.full(width,-4.);hi=-lo
    lo[:m]=-radius*.5;hi[:m]=2.7*radius+1.
    lo[m:m+2]=[np.log(max(.004,.025*gap)),np.log(.16)]
    hi[m:m+2]=[np.log(min(2.2,2.5*radius)),np.log(3.1)]
    return lo,hi


def search(geo,modes,H,seed,starts):
    m=geo['m'];x=np.array(geo['positions'],float);gap=geo['minimum_gap']
    rng=np.random.default_rng(seed)
    best=[];rejected={}
    for i in range(starts):
        c=rng.normal(0,.015,(m,2*H+1));c[:,0]=x+rng.normal(0,.23*gap,m)
        if modes and i%3!=2:
            v=modes[i%len(modes)];z=np.array(v['vector_re'])+1j*np.array(v['vector_im'])
            pivot=int(np.argmax(abs(z)));z/=z[pivot]
            w=v['imag']*np.exp(rng.uniform(-.35,.35))
        else:
            z=rng.normal(size=m)+1j*rng.normal(size=m);pivot=int(np.argmax(abs(z)));z/=z[pivot]
            w=np.exp(rng.uniform(np.log(.4),np.log(1.9)))
        a=gap*np.exp(rng.uniform(np.log(.042),np.log(1.5)))
        c[:,1]=a*z.real;c[:,2]=-a*z.imag;c[pivot,2]=0.;c[pivot,1]=a;c[:,3:]*=a
        prob=Problem(m,H,pivot);p=prob.pack(c,w);lo,hi=limits(m,H,x)
        p=np.clip(p,lo+1e-10,hi-1e-10)
        fit=least_squares(lambda v:prob.evaluate(v)[0],p,jac=lambda v:prob.evaluate(v)[1],bounds=(lo,hi),
            xtol=2e-11,ftol=2e-11,gtol=2e-11,x_scale='jac',max_nfev=130)
        peak=float(max(abs(fit.fun)))
        if peak>.05:continue
        row=prob.audit(fit.x,149)
        if row is None:continue
        row.update(m=m,n=2*m+1,H=H,pivot=pivot,pars=fit.x.tolist(),projected_peak=peak,
                   minimum_bound_distance=float(min(np.r_[fit.x-lo,hi-fit.x])))
        if not any(abs(row['w']-v['w'])<5e-4 and np.linalg.norm(np.array(row['body_amplitudes'])-v['body_amplitudes'])<1e-3
                   and np.linalg.norm(np.array(row['c'])[:,0]-np.array(v['c'])[:,0])<1e-3 for v in best):
            best.append(row)
    best.sort(key=lambda v:v['projected_peak'])
    return dict(n=2*m+1,m=m,H=H,starts=starts,seed=seed,best=best[:12])


def refine(rec,degrees):
    c=np.array(rec['c']);w=rec['w'];m=rec['m'];pivot=rec['pivot'];results=[]
    x=np.array([float(v) for v in geometries()[m]['positions']])
    for H in degrees:
        cc=np.zeros((m,2*H+1));cc[:,:c.shape[1]]=c
        p=Problem(m,H,pivot,extra=15,shift=.143);u=p.pack(cc,w)
        lo,hi=limits(m,H,x);lo[m]=np.log(.0005);hi[:m]=np.maximum(hi[:m],np.max(abs(cc[:,0]))+2.)
        fit=least_squares(lambda v:p.evaluate(v)[0],u,jac=lambda v:p.evaluate(v)[1],bounds=(lo,hi),
                x_scale='jac',xtol=1e-13,ftol=1e-13,gtol=1e-13,max_nfev=140)
        row=p.audit(fit.x,max(337,10*H+31))
        if row is None:break
        row.update(m=m,n=2*m+1,H=H,pivot=pivot,projected_peak=float(max(abs(fit.fun))))
        results.append(row);c=np.array(row['c']);w=row['w']
        if row['projected_peak']>.005:break
    return dict(start=rec,refinements=results)


def independent(rec,count=61):
    c=np.array(rec['c']);w=rec['w'];m=len(c);a=rec['a']
    coeff=np.column_stack((c[:,0],c[:,1::2]-1j*c[:,2::2]))
    orders=np.arange(coeff.shape[1])
    idx=np.arange(-m,m+1);vmax=np.max(w*np.sum(abs(coeff)*orders,axis=1))
    top=2*np.max(np.sum(abs(coeff),axis=1))+1e-10
    def body(i,phase,degree=0):
        if i==0:return np.zeros_like(phase)
        return np.sign(i)*np.polynomial.polynomial.polyval(np.exp(1j*phase),coeff[abs(i)-1]*(1j*orders)**degree).real*w**degree
    errors=[];need=[];Dmin=1.;maxg=0.
    for p in TAU*(np.arange(count)+.722)/count:
        x=np.array([body(i,p) for i in idx]);acc=np.zeros(2*m+1)
        for k,i in enumerate(idx):
            for l,j in enumerate(idx):
                if i==j or x[k]==x[l]:continue
                fn=lambda tau:tau-abs(x[k]-body(j,p-w*tau))
                lag=brentq(fn,0.,top,xtol=2e-15)
                r=x[k]-body(j,p-w*lag);v=body(j,p-w*lag,1)
                D=1-np.sign(r)*v
                acc[k]+=(-1.)**(i+j)*r/((1+r*r)**1.5*D)
                Dmin=min(Dmin,D);maxg=max(maxg,abs(fn(lag)))
        actual=np.array([body(i,p,2) for i in idx]);errors.extend((acc-actual)**2);need.extend(actual*actual)
    return dict(relative_rms=float(np.sqrt(np.mean(errors)/np.mean(need))),Dmin=Dmin,max_root_defect=maxg,
                phases=count,members=2*m+1,speed_bound=float(vmax))


def controls():
    a=.08;r=.4;theta=.77
    tau=2*r+a*(1+np.cos(theta));w=theta/tau
    c=np.array([[r,a,0.]])
    rc=r+a*np.cos(theta)
    want=-rc/(1+rc*rc)**1.5+tau/(1+tau*tau)**1.5+w*w*a*np.cos(theta)
    st,res,_,d=field(c,w,[theta])
    e=abs(res[0,0]-want);assert st==0 and e<1e-13
    c=np.array([[.45,.055,.0,-.006,.009],[1.05,.04,.019,.012,-.005]]);w=.91;t=[.342,1.8,2.9]
    st,R,J,_=field(c,w,t);diff=[];h=2e-6
    for j in range(c.size+1):
        v=np.r_[c.ravel(),w];v[j]+=h;pos=field(v[:-1].reshape(c.shape),v[-1],t,False)[1]
        v[j]-=2*h;neg=field(v[:-1].reshape(c.shape),v[-1],t,False)[1]
        diff.append(np.max(abs((pos-neg)/(2*h)-J[:,:,j])))
    assert max(diff)<1e-7
    pr=Problem(2,2,0);u=pr.pack(c,w);f,J=pr.evaluate(u);der=[]
    for j in range(len(u)):
        pos=u.copy();pos[j]+=h;neg=u.copy();neg[j]-=h
        der.append(np.max(abs((pr.evaluate(pos)[0]-pr.evaluate(neg)[0])/(2*h)-J[:,j])))
    assert max(der)<2e-7
    print(json.dumps(dict(control='passed',constructed_triple_moving_field=e,
                          raw_jacobian_error=max(diff),chart_jacobian_error=max(der))),flush=True)


def geometries():
    return {r['m']:r for l in (OUT/'chain-parity-balance-10.jsonl').open() if (r:=json.loads(l))['balance']}


def main():
    pp=argparse.ArgumentParser();pp.add_argument('mode',choices=['controls','search','refine','audit'])
    pp.add_argument('--H',type=int,default=2);pp.add_argument('--starts',type=int,default=24);pp.add_argument('--workers',type=int,default=5)
    args=pp.parse_args();controls()
    if args.mode=='controls':return
    geos=geometries();modes={r['m']:r['modes'] for l in (OUT/'chain-parity-modes-10.jsonl').open() if (r:=json.loads(l))['direction']=='axial'}
    searchpath=OUT/f'chain-breather-search-{args.H}-{args.starts}.jsonl'
    dest=OUT/f'chain-breather-{args.mode}-{args.H}-{args.starts}.jsonl'
    with ProcessPoolExecutor(max_workers=args.workers) as ex,dest.open('w',buffering=1) as out:
        if args.mode=='search':
            jobs=[ex.submit(search,geos[m],modes[m],args.H,8071+29*m+197*j,args.starts)
                  for m in [1,2,3,4,5] for j in range(7)]
        elif args.mode=='refine':
            selected={}
            for l in searchpath.open():
                for r in json.loads(l)['best']:
                    if r['projected_peak']>3e-7 or r['minimum_bound_distance']<1e-7:continue
                    key=(r['m'],round(r['w'],3),tuple(np.round(r['body_amplitudes'],3)),tuple(np.round(np.array(r['c'])[:,0],3)))
                    selected.setdefault(key,r)
            jobs=[ex.submit(refine,r,[3,5,8,12,20,32,48]) for r in selected.values()]
        else:
            records=[json.loads(l) for l in (OUT/f'chain-breather-refine-{args.H}-{args.starts}.jsonl').open()]
            jobs=[ex.submit(independent,r['refinements'][-1]) for r in records if r['refinements'] and r['refinements'][-1]['relative_rms']<1e-5]
        for i,f in enumerate(as_completed(jobs)):
            r=f.result();out.write(json.dumps(r)+'\n');print(i+1,len(jobs),r.get('n'),flush=True)


if __name__=='__main__':main()
