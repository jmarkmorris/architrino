"""Linear splitting sectors of three separated stationary, co-located neutral pairs."""
import argparse
import itertools
import json
import numpy as np
from scipy.optimize import root
from prepare import DATA,unit,tangent,draw
from research import integrate


def scalar_roots(d,b):
    def fun(x):
        s=x[0]+1j*x[1]
        f=s*s+2+b*np.exp(-s*d)
        return [f.real,f.imag]
    roots=[]
    for x,y in itertools.product([.01,.15,-.03],np.linspace(.04,2.95,50)):
        opt=root(fun,[x,y],tol=1e-10)
        if opt.success and np.linalg.norm(fun(opt.x))<1e-8:
            z=complex(*opt.x)
            if z.imag<0:z=z.conjugate()
            if all(abs(z-a)>1e-5 for a in roots):roots.append(z)
    return sorted(roots,key=lambda z:-z.real)


def pattern(r,k,seed):
    if k=='equilateral':
        u=np.array([[1.,0,0],[-.5,np.sqrt(3)/2,0],[-.5,-np.sqrt(3)/2,0]])
    elif k=='random':
        rng=np.random.default_rng(seed)
        u=unit(rng.normal(size=(3,3)))
    elif k=='orthogonal':
        u=np.eye(3)
    else: raise ValueError(k)
    return r*u


def pencils(x,surface):
    n=len(x); dim=2 if surface else 3
    if surface:
        u=unit(x)
        b=np.eye(3)[np.argmin(abs(u),axis=1)]
        v=tangent(u,b)
        frames=np.stack((v,np.cross(u,v)),axis=2)
    else: frames=np.broadcast_to(np.eye(3),(n,3,3))
    ingredients=[]
    for i in range(n):
        for j in range(i):
            delta=x[i]-x[j];dist=np.linalg.norm(delta);w=(1+dist*dist)**-1.5
            nn=np.outer(delta,delta)/dist**2
            G=w*(np.eye(3)-3*dist**2*nn/(1+dist*dist))
            H=w*dist*nn
            ingredients.append((slice(i*dim,(i+1)*dim),slice(j*dim,(j+1)*dim),
                                dist,2*frames[i].T@G@frames[j],2*frames[i].T@H@frames[j]))
    return n*dim,ingredients


def matrix(ss,size,rows):
    s=np.atleast_1d(ss)
    mat=(s**2+2)[:,None,None]*np.eye(size)[None,:,:]
    for i,j,d,g,h in rows:
        block=np.exp(-s*d)[:,None,None]*(g[None,:,:]-s[:,None,None]*h)
        mat[:,i,j]=block;mat[:,j,i]=block.transpose(0,2,1)
    return mat


def count(x,surface,margin=1e-6,step=.01):
    n,rows=pencils(x,surface)
    # For Re s>=0, |s|^2<=2+2 sum_j(||G||+|s|*||H||).
    # ||G||<=1, ||H||<=2/(3 sqrt(3)), yielding |s|<3.35 for two other sites.
    a=margin;top=3.5
    ns=max(12,int(np.ceil(top/step)))
    nodes=np.r_[np.linspace(a-1j*top,top-1j*top,ns,endpoint=False),
                np.linspace(top-1j*top,top+1j*top,2*ns,endpoint=False),
                np.linspace(top+1j*top,a+1j*top,ns,endpoint=False),
                np.linspace(a+1j*top,a-1j*top,2*ns+1)]
    phases=np.linalg.slogdet(matrix(nodes,n,rows))[0]
    angles=np.angle(phases[1:]/phases[:-1])
    return round(np.sum(angles)/(2*np.pi)),float(np.max(abs(angles)))


def controls():
    # A known scalar sector from an equatorial equilateral triangle is common to sphere and free.
    for d in [.3,np.pi/np.sqrt(2),3.,6.]:
        x=pattern(d/np.sqrt(3),'equilateral',0)
        w=(1+d*d)**-1.5
        rates=[scalar_roots(d,b)[0] for b in [4*w,-2*w]]
        assert max(z.real for z in rates)>0
        for m in [False,True]:
            n,parts=pencils(x,m)
            for z in rates:
                assert np.linalg.svd(matrix(np.array([z]),n,parts)[0],compute_uv=False)[-1]<2e-8
            count1,ang=count(x,m,step=.0025);count2,_=count(x,m,step=.00125)
            assert count1==count2 and count2>0,(d,m,count1,count2)
    print('Characteristic pencil and winding checks passed closed-form equilateral sectors at four separations, including a resonant delay.',flush=True)


def survey():
    rows=[]
    for k,r,seed,surface in itertools.product(['random','equilateral','orthogonal'],[.08,.18,.4,.8,1.2,1.9,3,5,8,14],range(24),[False,True]):
        if k!='random' and seed:continue
        x=pattern(r,k,19001+seed)
        n,a=count(x,surface,step=.005)
        finer,angle=count(x,surface,step=.001) if a>1.4 or n==0 else (n,a)
        rows.append(dict(k=k,r=r,seed=19001+seed,surface=surface,unstable_count=finer,coarse=n,
                         max_phase=angle,sites=x.tolist()))
    (DATA/'doublet-spectra.json').write_text(json.dumps(rows,indent=1))
    print('Splitting spectra',len(rows),'zero-count',sum(r['unstable_count']==0 for r in rows),flush=True)


def nonlinear():
    rows=[]
    for r in [.35,.8,1.2,1.9,3.,5.]:
        d=np.sqrt(3)*r; w=(1+d*d)**-1.5
        for mult,b in [('sum',4*w),('difference',-2*w)]:
            z=scalar_roots(d,b)[0]
            if z.real<.02:continue
            sites=pattern(r,'equilateral',1)
            scale=np.ones(3) if mult=='sum' else np.array([1.,-1.,0.])
            t=min(65,6/z.real)
            for eps,surface in itertools.product([1e-6,3e-7],[False,True]):
                x=np.repeat(sites,2,axis=0)
                q=np.tile([1.,-1.],3)
                x[:,2]=np.repeat(scale,2)*q*eps*r/2
                x=r*unit(x);v=np.zeros_like(x)
                tt,xx,vv,net,support,info=integrate(x,v,q,r,surface,.01,t,2)
                sig=(xx[:,::2,2]-xx[:,1::2,2])@scale/(scale@scale)
                peaks=np.where((abs(sig)[1:-1]>=abs(sig)[:-2])&(abs(sig)[1:-1]>abs(sig)[2:]))[0]+1
                peaks=peaks[(tt[peaks]>t/3)&(abs(sig[peaks])<.01*r)]
                rate=float(np.polyfit(tt[peaks],np.log(abs(sig[peaks])),1)[0]) if len(peaks)>=3 else None
                rows.append(dict(r=r,sector=mult,eps=eps,surface=surface,rate=z.real,fit=rate,
                                 omega=z.imag,amp=float(max(abs(sig))/(eps*r)),status=info['status']))
    (DATA/'doublet-perturbations.json').write_text(json.dumps(rows,indent=2))
    print('Nonlinear symmetry-breaking releases',len(rows),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('job',choices=['controls','survey','nonlinear'])
    getattr_method=globals()[p.parse_args().job];getattr_method()
