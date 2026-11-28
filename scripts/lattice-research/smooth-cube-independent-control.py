"""Independent Ewald and delay-potential controls for the spatially periodic cube."""
import argparse
from collections import Counter
import csv
import functools
import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import erfc, k1


class Static:
    """Gaussian split of 1/sqrt(1+r²), omitting its constant Fourier mode."""
    def __init__(self, side, sites, polarities, alpha=None, tail=40):
        self.side=side
        self.sites=np.asarray(sites);self.p=np.asarray(polarities)
        alpha=3.6/side if alpha is None else alpha
        self.alpha=alpha
        depth=math.ceil(math.sqrt(tail)/(alpha*side))+1
        modes=math.ceil(math.sqrt(tail)*alpha*side/math.pi)
        grid=lambda n:np.array(list(itertools.product(range(-n,n+1),repeat=3)))
        self.images=side*grid(depth)
        ns=grid(modes);ns=ns[(ns!=0).any(axis=1)]
        self.ks=2*np.pi*ns/side
        def symbol(k2):
            k2=float(k2)*(2*math.pi/side)**2
            v0=k2/(4*alpha**2)
            integrand=lambda v:math.exp(-v-k2/(4*v))
            return 4*math.pi/(side**3*k2)*quad(integrand,v0,v0+tail,epsabs=1e-18)[0]
        norms=np.sum(ns**2,axis=1);values={n:symbol(n) for n in np.unique(norms)}
        weights=np.array([values[n] for n in norms]);self.rho=np.einsum('j,jm->m',self.p,np.exp(-1j*np.einsum('ji,mi->jm',self.sites,self.ks)))*weights

    def field(self,x):
        d=np.asarray(x)-self.sites
        d-=self.side*np.round(d/self.side)
        z=d[:,None,:]-self.images[None,:,:]
        r2=1+np.sum(z*z,axis=-1);r=np.sqrt(r2);a=self.alpha
        w=erfc(a*r)/(r*r2)+2*a/math.sqrt(math.pi)*np.exp(-a*a*r2)/r2
        real=np.einsum('j,jn,jnk->k',self.p,w,z)
        # Multiplying the complex charge density by exp(ikx) leaves sin(k·d).
        wave=np.einsum('m,mi->i',np.imag(self.rho*np.exp(1j*np.einsum('mi,i->m',self.ks,x))),self.ks)
        return real+wave


def direct_fourier(side,sites,p,x,cut):
    n=math.ceil(cut*side/(2*math.pi));K=2*math.pi/side
    vec=np.array(list(itertools.product(range(-n,n+1),repeat=3)),dtype=float)*K
    kn=np.linalg.norm(vec,axis=1);ok=(kn>0)&(kn<=cut);vec=vec[ok];kn=kn[ok]
    sine=np.sin(np.einsum('ji,mi->jm',np.asarray(x)-sites,vec))
    return np.einsum('j,jm,m,mi->i',p,sine,(4*np.pi/side**3)*k1(kn)/kn,vec)


def bare_images(side,sites,p,x,depth):
    # Whole neutral cells, grouped around a sphere in image-index space.
    axis=np.arange(-depth,depth+1);total=np.zeros(3)
    yz=np.array(list(itertools.product(axis,axis)));norm=np.sum(yz**2,axis=1)
    for n in axis:
        plane=yz[n*n+norm<=depth**2];images=side*np.column_stack([np.full(len(plane),n),plane]);z=x-sites[:,None,:]-images
        inv=(1+np.sum(z*z,axis=-1))**-1.5;total+=np.einsum('j,jn,jnd->d',p,inv,z)
    return total


def controls():
    p=np.array([1,-1]);s=np.array([[3.,2.,2.],[1.,2.,2.]])
    a=Static(4,s,p)
    assert max(np.linalg.norm(a.field(q)) for q in s)<3.e-14
    np.testing.assert_allclose(a.field([2.,2.,2.])[1:],0,atol=1e-14)
    # For an isolated uniform subwake source v=1/2 on the axis and a receiver
    # x=2 ahead at t=0, d=4, d_x=2 and the acceleration is 8/17^(3/2).
    pot=lambda x:1/math.hypot(1,brentq(lambda d:abs(x+.5*d)-d,0,20))
    grad=-(pot(2.00001)-pot(1.99999))/.00002
    assert abs(grad-8/17**1.5)<2.e-10
    # A single static source on a unit torus has zero field at its own site
    # and at every half-lattice offset even with the neutralizing zero mode.
    st=Static(1,np.zeros((1,3)),[1]);assert np.linalg.norm(st.field(np.array([.5,.5,0])))<1e-13
    print('Exact half-cell and uniform-motion potential-gradient controls passed.',flush=True)


def get_sites(path):
    with path.open() as f:rows=list(csv.DictReader(f))
    return np.array([[float(q[k]) for k in 'xyz'] for q in rows]),np.array([float(q['p']) for q in rows])


def static_case(path,side):
    s,p=get_sites(path);kernels=[Static(side,s,p,alpha=a) for a in (.65,.9,1.25)]
    rows=[]
    for i,x in enumerate(s):
        refs=np.array([p[i]*g.field(x) for g in kernels]);result=refs[1];fourier={str(K):(p[i]*direct_fourier(side,s,p,x,K)).tolist() for K in [12,20,32,44]}
        third=np.eye(3);h=.00002
        der=np.column_stack([p[i]*(kernels[1].field(x+h*d)-kernels[1].field(x-h*d))/(2*h) for d in third]);fourth=(der-np.eye(3))@result
        rows.append(dict(site=i,acceleration=result.tolist(),split_spread=float(np.max(np.abs(refs-result))),fourier=fourier,x_fourth=fourth.tolist()))
    x=s[0];dip=p@s;shift=-4*math.pi*dip/(3*side**3)
    imgs={str(n):(p[0]*bare_images(side,s,p,x,n)).tolist() for n in (4,8,16,32)}
    return dict(side=side,sites=s.tolist(),p=p.tolist(),rows=rows,force_sum=np.sum([r['acceleration'] for r in rows],axis=0).tolist(),bare_spherical=imgs,bare_predicted_offset=(p[0]*shift).tolist())


class MirrorDelay:
    """Axial mirror motion by differentiating the scalar causal-age potential."""
    def __init__(self,side,r0,end,span,delta):
        self.side=side;self.r0=r0;self.span=span;self.delta=delta
        self.history=[];self.predict=None
        self.static=Static(side,np.array([[r0,0,0],[-r0,0,0]]),[1,-1])
        bound=math.ceil(end/side)+1
        transverse=Counter(i*i+j*j for i in range(-bound,bound+1) for j in range(-bound,bound+1))
        self.images=[(sign,nx*side,m*side*side,mult) for sign in (1,-1) for nx in range(-bound,bound+1) for m,mult in transverse.items() if not(sign==1 and nx==m==0) and m*side*side<=(end+.1)**2]
        self.self_emissions=0

    def pos(self,t):
        if t<=0:return self.r0
        idx=int(t/self.span)
        if idx<len(self.history):return self.history[idx](t)[0]
        return self.predict(t)[0]

    def correction(self,t,x,skip_winding=False):
        # The displaced receiver's stationary own central image has no actual
        # counterpart on a strictly subwake path. Remove its scalar potential.
        result=-1/math.hypot(1,x-self.r0)
        for sign,base,b2,mult in self.images:
            if skip_winding and sign==1:continue
            dx=x-sign*self.r0-base;distance=math.sqrt(dx*dx+b2)
            if distance>=t:continue
            def cone(s):
                d=x-base-sign*self.pos(s)
                return s+math.sqrt(d*d+b2)-t
            s=brentq(cone,0.,t,xtol=2e-14,rtol=1e-14)
            age=t-s
            # g(age)-g(distance) in rationalized form.
            a=math.hypot(1,age);b=math.hypot(1,distance)
            result+=sign*mult*((distance-age)*(distance+age)/(a*b*(a+b)))
        return result

    def rhs(self,t,state,skip_winding=False):
        x,v=state;e=self.delta
        # A centered spatial derivative at fixed reception time; positive-age
        # factors emerge from the derivative and are never supplied as inputs.
        derivative=(self.correction(t,x+e,skip_winding)-self.correction(t,x-e,skip_winding))/(2*e)
        return [v,self.static.field(np.array([x,0.,0.]))[0]-derivative]

    def solve(self,end,release_speed=0.,iteration_tol=6e-12):
        z=np.array([self.r0,release_speed]);out=[]
        for i in range(round(end/self.span)):
            t=i*self.span;n=(i+1)*self.span
            self.predict=lambda q,z=z,t=t:np.array([z[0]+(q-t)*z[1],z[1]])
            for k in range(7):
                old=self.predict
                sol=solve_ivp(self.rhs,(t,n),z,method='DOP853',dense_output=True,rtol=3e-9,atol=6e-11,max_step=self.span/2)
                assert sol.success and np.max(np.abs(sol.y[1]))<.9
                self.predict=sol.sol
                error=max(abs(sol.sol(q)[0]-old(q)[0]) for q in (t+self.span/4,t+self.span/2,t+3*self.span/4,n))
                if error<iteration_tol:break
            else:raise ArithmeticError(('local delayed segment failed its iteration',i,t,error))
            self.history.append(sol.sol);z=sol.y[:,-1]
            acc=self.rhs(n,z)[1]
            out.append(dict(t=n,iteration_delta=error,x=float(z[0]+self.side/2),vx=float(z[1]),ax=acc,live_self_image_ax=acc-self.rhs(n,z,True)[1]))
            if (i+1)%int(1/self.span)==0: print('completed time',n,flush=True)
        return out


class HistoryAudit:
    """Scalar differentiation on supplied Hermite paths in all three dimensions."""
    def __init__(self,trajectory,side):
        rows=np.genfromtxt(trajectory,delimiter=',',names=True)
        self.time=np.unique(rows['t']);self.N=int(max(rows['site']))+1;self.side=side
        self.x=np.stack([rows[c].reshape(-1,self.N) for c in 'xyz'],axis=-1)
        self.v=np.stack([rows['v'+c].reshape(-1,self.N) for c in 'xyz'],axis=-1)
        self.acc=np.stack([rows['a'+c].reshape(-1,self.N) for c in 'xyz'],axis=-1)
        self.p=rows['p'][:self.N];self.kernel=Static(side,self.x[0],self.p)
        dt=np.diff(self.time)[:,None,None]
        mid=3*np.diff(self.x,axis=0)/dt-self.v[1:]-self.v[:-1]
        maxima=np.maximum(np.max(np.linalg.norm(self.v[:-1],axis=-1),axis=1),np.max(np.linalg.norm(self.v[1:],axis=-1),axis=1))
        self.speed=np.maximum(maxima,np.max(np.linalg.norm(mid,axis=-1),axis=1))

    def at(self,s,j):
        idx=np.minimum(np.searchsorted(self.time,s,side='right')-1,len(self.time)-2)
        h=self.time[idx+1]-self.time[idx];t=((s-self.time[idx])/h)[:,None];h=h[:,None];t2=t*t
        return ((1+2*t)*(1-t)**2*self.x[idx,j]+t*(1-t)**2*h*self.v[idx,j]
                +t2*(3-2*t)*self.x[idx+1,j]+t2*(t-1)*h*self.v[idx+1,j])

    def correction(self,x,t,i):
        L=self.side;start=self.x[0]
        # All images younger than t lie in this bounded union for x displaced
        # by the coordinate finite difference. Images centered around each
        # source's nearest copy avoid any dependence on winding convention.
        shifts=np.rint((x-start)/L).astype(int);ng=math.ceil(t/L+.5)
        grid=np.array(list(itertools.product(range(-ng,ng+1),repeat=3)))
        image=(shifts[:,None,:]+grid[None,:,:]).reshape(-1,3)
        js=np.repeat(np.arange(self.N),len(grid));off=image*L
        dist=np.linalg.norm(x-self.x[0,js]-off,axis=1)
        central=(js==i)&np.all(image==0,axis=1);assert np.sum(central)==1
        own=-1/math.hypot(1,dist[central][0]);keep=(dist<t)&~central
        js,off,dist=js[keep],off[keep],dist[keep];m=len(js)
        if m==0:return np.array([own,0.]),[0,0]
        lo=np.zeros(m);hi=np.full(m,t);is_self=(js==i)
        for _ in range(52):
            s=(lo+hi)/2;source=self.at(s,js)+off;sgn=s+np.linalg.norm(x-source,axis=1)>t
            hi=np.where(sgn,s,hi);lo=np.where(sgn,lo,s)
        d=t-(lo+hi)/2;da=np.hypot(1,d);db=np.hypot(1,dist)
        pot=self.p[i]*self.p[js]*(dist-d)*(dist+d)/(da*db*(da+db))
        return np.array([own+sum(pot),sum(pot[is_self])]),[m,int(np.sum(is_self))]

    def snapshot(self,k,eps=.000025,sites=None):
        t=self.time[k];assert k==0 or np.max(self.speed[:k])<1
        out=[]
        for i in (range(self.N) if sites is None else sites):
            x=self.x[k,i];cols=[]
            for direction in np.eye(3):
                f,_=self.correction(x+eps*direction,t,i);b,_=self.correction(x-eps*direction,t,i);cols.append(-(f-b)/(2*eps))
            corr=np.array(cols);force=self.p[i]*self.kernel.field(x)+corr[:,0]
            _,counts=self.correction(x,t,i)
            out.append(dict(site=i,acceleration=force.tolist(),error=(force-self.acc[k,i]).tolist(),self_history_correction=corr[:,1].tolist(),evolved_rows=counts[0],evolved_self_windings=counts[1]))
        return dict(time=t,max_verified_Hermite_speed=float(np.max(self.speed[:k])) if k else 0,rows=out)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--controls',action='store_true');ap.add_argument('--static',type=Path);ap.add_argument('--side',type=float,default=4);ap.add_argument('--mirror',type=float);ap.add_argument('--audit',type=Path);ap.add_argument('--times',type=float,nargs='+');ap.add_argument('--sites',type=int,nargs='+');ap.add_argument('--end',type=float,default=8);ap.add_argument('--span',type=float,default=.25);ap.add_argument('--delta',type=float,default=.00008);ap.add_argument('--out',type=Path);a=ap.parse_args()
    if a.controls: controls()
    else:
        if a.audit:
            audit=HistoryAudit(a.audit,a.side);value=[audit.snapshot(int(np.argmin(abs(audit.time-t))),a.delta,a.sites) for t in a.times]
        else:value=static_case(a.static,a.side) if a.mirror is None else MirrorDelay(a.side,a.mirror,a.end,a.span,a.delta).solve(a.end)
        with a.out.open('x') as f:json.dump(value,f,indent=2)
