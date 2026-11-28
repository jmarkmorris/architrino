"""Separated stationary, prescribed affine and generated histories in a periodic cell."""
import argparse
import csv
import importlib.util
import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

modpath=Path(__file__).with_name('smooth-cube-independent-control.py')
spec=importlib.util.spec_from_file_location('cube_static_and_paths',modpath)
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)


def affine_age(R,v):
    """R is the vector from the extrapolated affine source at reception time."""
    norm2=np.sum(R*R,axis=-1);b=np.sum(R*v,axis=-1);a=1-np.sum(v*v,axis=-1)
    assert np.all(a>0)
    root=np.sqrt(b*b+a*norm2)
    # Either expression is a positive solution. Protect the nearly cancelled one.
    return np.where(b>=0,(b+root)/a,np.divide(norm2,root-b,out=np.zeros_like(norm2),where=root>b))


def checks():
    base.controls()
    v=np.array([.5,0,0]);R=np.array([[2.,0,0],[-2.,0,0],[0.,3.,0]])
    a=affine_age(R,v);np.testing.assert_allclose(a,[4,4/3,2*math.sqrt(3)],atol=1e-14)
    # Start of coast at x=0, speed .5, receiver x=.75. Old age .75 and
    # short-coast age .75 meet with n·v=.5, giving the acceleration jump.
    expected=.75/(1+.75**2)**1.5
    assert abs(expected-48/125)<1e-15
    print('Three exact affine ages and the analytical signed front jump passed.',flush=True)


def release_field(path,L,D):
    data=np.genfromtxt(path,names=True,delimiter=',');N=len(data)
    x=np.stack([data[c] for c in 'xyz'],axis=1);v=np.stack([data['v'+c] for c in 'xyz'],axis=1);p=data['p']
    anc=x-D*v;frozen=base.Static(L,anc,p);Nim=math.ceil(D/L+.5)
    grid=np.array(list(itertools.product(range(-Nim,Nim+1),repeat=3)));result=[]
    def kernel(y):return y/(1+np.sum(y*y,axis=-1))[:,None]**1.5
    for i in range(N):
        center=np.rint((x[i]-anc)/L).astype(int);ij=(center[:,None,:]+grid[None,:,:]).reshape(-1,3)
        ref=np.repeat(np.arange(N),len(grid));off=L*ij;old=x[i]-anc[ref]-off
        radius=np.linalg.norm(old,axis=1);central=(ref==i)&np.all(ij==0,axis=1);keep=(radius<D)&~central
        js=ref[keep];R=x[i]-x[js]-off[keep];d=affine_age(R,v[js]);assert np.all(d>0)
        delta=R+v[js]*d[:,None];jac=1-np.sum(delta*v[js],axis=1)/d
        assert np.all(jac>0);rows=p[i]*p[js,None]*(kernel(delta)/jac[:,None]-kernel(old[keep]))
        value=p[i]*frozen.field(x[i])-kernel(old[central])[0]+np.sum(rows,axis=0)
        result.append(dict(site=i,a=value.tolist(),coast_rows=len(d),self_rows=int(sum(js==i))))
    return result


class CoastAudit(base.HistoryAudit):
    def __init__(self,trajectory,side,coast):
        super().__init__(trajectory,side);self.D=coast
        self.anchor=self.x[0]-coast*self.v[0];self.kernel=base.Static(side,self.anchor,self.p)
        assert np.all(np.linalg.norm(self.v[0],axis=1)<1)

    def correction(self,x,t,i):
        L,D=self.side,self.D;shifts=np.rint((x-self.anchor)/L).astype(int);ng=math.ceil((t+D)/L+.5)
        grid=np.array(list(itertools.product(range(-ng,ng+1),repeat=3)));image=(shifts[:,None,:]+grid[None,:,:]).reshape(-1,3)
        js=np.repeat(np.arange(self.N),len(grid));off=image*L
        dist=np.linalg.norm(x-self.anchor[js]-off,axis=1);central=(js==i)&np.all(image==0,axis=1)
        assert np.sum(central)==1;own=-1/math.hypot(1,dist[central][0])
        keep=(dist<t+D)&~central;js,off,dist=js[keep],off[keep],dist[keep]
        release_vec=x-self.x[0,js]-off;active=np.linalg.norm(release_vec,axis=1)<t;d=np.zeros(len(js));pre=~active
        d[pre]=affine_age(release_vec[pre]-t*self.v[0,js[pre]],self.v[0,js[pre]])
        j=js[active];lo=np.zeros(len(j));hi=np.full(len(j),float(t));oo=off[active]
        if len(j):
            for _ in range(52):
                s=(lo+hi)/2;side=s+np.linalg.norm(x-self.at(s,j)-oo,axis=1)>t
                hi=np.where(side,s,hi);lo=np.where(side,lo,s)
            d[active]=t-(lo+hi)/2
        r=np.hypot(1,d);b=np.hypot(1,dist);pot=self.p[i]*self.p[js]*(dist-d)*(dist+d)/(r*b*(r+b));ss=js==i
        return np.array([own+sum(pot),sum(pot[ss])]),[len(js),int(sum(ss)),int(sum(pre)),int(sum(active)),int(sum(ss&pre)),int(sum(ss&active))]

    def snapshot(self,k,eps,sites):
        rows=[];t=self.time[k];L=self.side;D=self.D
        ng=int(math.ceil((t+D)/L+.5));grid=np.array(list(itertools.product(range(-ng,ng+1),repeat=3)))
        for i in range(self.N) if sites is None else sites:
            x=self.x[k,i];center=np.rint((x-self.anchor)/L).astype(int);images=center[:,None,:]+grid[None,:,:]
            distance=np.linalg.norm(x-self.anchor[:,None,:]-L*images,axis=-1)
            central=np.all(images[i]==0,axis=1);distance[i,central]=np.inf
            front=float(np.min(abs(distance-(t+D))))
            # The scalar potential is continuous across the start front. Its
            # derivative jumps. Keep both probes on the receiver's exact side.
            e=min(eps,front/4)
            if e<1.e-10:raise ArithmeticError(('finite difference intersects the preparation front',i,t,front))
            point=super().snapshot(k,e,[i]);row=point['rows'][0]
            _,count=self.correction(x,t,i)
            row['affine_emissions'],row['postrelease_emissions'],row['affine_self_windings'],row['postrelease_self_windings']=count[2:]
            row['changed_from_ancient']=row.pop('evolved_rows');row['changed_self_windings']=row.pop('evolved_self_windings')
            row['minimum_front_distance']=front;row['spatial_step']=e;rows.append(row)
        r=dict(time=t,max_verified_Hermite_speed=float(np.max(self.speed[:k])) if k else 0,rows=rows)
        return r


class CoastMirror(base.MirrorDelay):
    def __init__(self,side,r0,v0,D,end,span,delta):
        super().__init__(side,r0,end+D,span,delta)
        self.v0=v0;self.D=D;self.anc=r0-D*v0
        self.static=base.Static(side,np.array([[self.anc,0,0],[-self.anc,0,0]]),[1,-1])
    def correction(self,t,x,skip_winding=False):
        result=-1/math.hypot(1,x-self.anc)
        for sign,off,b2,mult in self.images:
            if skip_winding and sign==1:continue
            old=math.hypot(x-off-sign*self.anc,math.sqrt(b2))
            if old>=t+self.D:continue
            rel=math.hypot(x-off-sign*self.r0,math.sqrt(b2))
            if rel>=t:
                R=x-off-sign*(self.r0+t*self.v0);b=R*sign*self.v0;A=1-self.v0*self.v0
                d=(b+math.sqrt(b*b+A*(R*R+b2)))/A
            else:
                def cone(s):return s+math.hypot(x-off-sign*self.pos(s),math.sqrt(b2))-t
                d=t-brentq(cone,0,t,xtol=2e-14,rtol=1e-14)
            da=math.hypot(1,d);db=math.hypot(1,old);result+=sign*mult*(old-d)*(old+d)/(da*db*(da+db))
        return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--trajectory',type=Path);p.add_argument('--release-positions',type=Path);p.add_argument('--side',type=float,default=4);p.add_argument('--coast',type=float,default=.75);p.add_argument('--times',type=float,nargs='+');p.add_argument('--sites',type=int,nargs='+');p.add_argument('--mirror',type=float);p.add_argument('--speed',type=float,default=0);p.add_argument('--span',type=float,default=.0625);p.add_argument('--end',type=float,default=8);p.add_argument('--delta',type=float,default=.000025);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:checks()
    else:
        if a.release_positions is not None:r=release_field(a.release_positions,a.side,a.coast)
        elif a.mirror is not None:r=CoastMirror(a.side,a.mirror,a.speed,a.coast,a.end,a.span,a.delta).solve(a.end,release_speed=a.speed,iteration_tol=1.e-9)
        else:
            instrument=CoastAudit(a.trajectory,a.side,a.coast)
            r=[instrument.snapshot(int(np.argmin(abs(instrument.time-t))),a.delta,a.sites) for t in a.times]
        with a.out.open('x') as f:json.dump(r,f,indent=2)
