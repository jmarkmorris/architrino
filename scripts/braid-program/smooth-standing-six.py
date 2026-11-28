"""Independent piecewise cubic collocation and linear release of three breathing doublets."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

sys.path.insert(0,str(Path(__file__).resolve().parent/'smooth_superwake_flight_20261123'))
from crossing_quartet import Spline

# body index -> (generator, geometry sign, half-period shift)
BODIES=[(0,1,0.),(0,1,.5),(1,1,0.),(1,-1,0.),(0,-1,.5),(0,-1,0.)]
POLARITY=[1,-1,1,-1,1,-1]


class Six:
    def __init__(self,z):
        self.z=z;self.n=n=(len(z)-1)//3;self.T=z[-1]
        assert n%2==0 and len(z)==3*n+1 and self.T>0
        self.curves=[Spline(np.r_[z[:2*n],self.T])]
        y=z[2*n:2*n+n//2];v=z[2*n+n//2:-1]
        self.curves.append(Spline(np.r_[y,-y,v,-v,self.T]))

    def eval(self,i,t):
        g,sign,shift=BODIES[i];x,v,a,ids,h,d,dd=self.curves[g].evaluate(t+shift)
        if g:
            n=self.n;j=ids%n;parity=np.where(j<n//2,1.,-1.)
            ids=2*n+(ids//n)*(n//2)+j%(n//2)
            h=h*parity;d=d*parity;dd=dd*parity
        return sign*x,sign*v,sign*a,ids,sign*h,sign*d,sign*dd

    def residual(self,phases,derivative):
        n=self.n;rows=[];columns=[];data=[];outputs=[];row0=0
        for i,t in zip([0,2],phases):
            T=self.T;x,v,aa,ids,h,d,dd=self.eval(i,t)
            local=np.arange(row0,row0+len(t));row0+=len(t)
            def add(index,value):
                rows.append(np.broadcast_to(local,index.shape).ravel())
                columns.append(index.ravel());data.append(value.ravel())
            res=aa/T**2;dT=-2*res/T
            if derivative:add(ids,dd/T**2)
            for j in range(6):
                if i==j:continue
                now=x-self.eval(j,t)[0];normal=np.sign(now);age=abs(now)
                for _ in range(24):
                    sx,sv,sa,si,sh,sd,_=self.eval(j,t-age/T)
                    vv=sv/T;rr=x-sx;den=1-normal*vv
                    if min(den)<.1:raise ValueError('strictly subwake chart')
                    change=(age-normal*rr)/den;age-=change
                    if max(abs(change))<7e-14:break
                else:raise ValueError('retardation failed')
                base=1+rr*rr;g=POLARITY[i]*POLARITY[j]/(base*np.sqrt(base))
                res=res-g*rr/den
                if derivative:
                    acc=sa/T**2
                    hx=g*((1-3*rr*rr/base)/den**2-rr*acc/den**3)
                    hv=g*rr*normal/den**2
                    add(ids,-hx*h);add(si,hx*sh-hv*sd/T)
                    dT+=(hx*age*vv+hv*(vv-age*acc))/T
            outputs.append(res)
            if derivative:add(np.full((1,len(t)),3*n),dT[None,:])
        outputs.append(np.array([self.z[0]-self.z[n//2]]))
        residual=np.concatenate(outputs)
        if not derivative:return residual
        rows.append(np.array([row0,row0]));columns.append(np.array([0,n//2]));data.append(np.array([1.,-1.]))
        return residual,coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(columns))),shape=(row0+1,3*n+1)).tocsc()

    def prolong(self,n):
        t=np.arange(n)/n;x,v,*_=self.eval(0,t);y,w,*_=self.eval(2,t[:n//2])
        return np.r_[x,v,y,w,self.T]


def known():
    n=12;t=np.arange(n)/n
    z=np.r_[-1.4+.08*np.cos(2*np.pi*t),-.08*2*np.pi*np.sin(2*np.pi*t),
            .07*np.sin(2*np.pi*t[:n//2]),.07*2*np.pi*np.cos(2*np.pi*t[:n//2]),4.]
    m=Six(z);ph=[(np.arange(2*n)+.179)/(2*n),(np.arange(n)+.371)/(2*n)]
    full,J=m.residual(ph,True)
    for k in [0,5,12,20,24,28,30,35,36]:
        delta=np.zeros(len(z));delta[k]=3e-7
        FD=(Six(z+delta).residual(ph,False)-Six(z-delta).residual(ph,False))/(2*delta[k])
        assert max(abs(FD-J[:,k].toarray().ravel()))<6e-7
    # Independent Cartesian row at all stationary equidistant doublet centers:
    # each coincident positive/negative remote pair cancels exactly.
    rest=np.r_[np.full(n,-1.),np.zeros(2*n),5.];r=Six(rest).residual(ph,False)
    assert max(abs(r))<2e-13
    assert max(abs(m.eval(2,t)[0]+m.eval(2,t+.5)[0]))<2e-14
    print('Static neutral doublets, half-period reflection and nine analytic Jacobian columns passed.',flush=True)


def initialize(data,n,frequency):
    rows=[v['rows'][-1] for v in map(json.loads,data.read_text().splitlines()) if v['signs']=='+-+-+-' and v['rows']]
    row=min(rows,key=lambda a:abs(a['w']-frequency))
    assert abs(row['w']-frequency)<.005
    c=np.array(row['c']);orders=np.arange(1,(c.shape[1]+1)//2)
    def coord(i,t,der=0):
        coeff=c[i,1::2]-1j*c[i,2::2]
        z=np.exp(2j*np.pi*np.asarray(t)[...,None]*orders)*(2j*np.pi*orders)**der
        return (0 if der else c[i,0]-c[2,0])+(z*coeff).real.sum(axis=-1)
    grid=np.linspace(0,1,101);d=coord(0,grid)-coord(0,grid+.5);k=np.flatnonzero(d[:-1]*d[1:]<0)[0]
    phase=brentq(lambda t:coord(0,t)-coord(0,t+.5),grid[k],grid[k+1])
    t=np.arange(n)/n+phase
    return Six(np.r_[coord(0,t),coord(0,t,1),coord(2,t[:n//2]),coord(2,t[:n//2],1),2*np.pi/row['w']])


def polish(m):
    n=m.n;nodes=(np.arange(n)[:,None]+np.array([.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]))/n
    phases=[nodes.ravel(),nodes[:n//2].ravel()]
    for k in range(12):
        f,j=m.residual(phases,True);err=max(abs(f))
        if err<max(3e-12,n*n*2e-15):break
        dz=spsolve(j,-f)
        for scale in [1.,.5,.25,.125,.0625]:
            next_m=Six(m.z+scale*dz)
            if max(abs(next_m.residual(phases,False)))<err:break
        else:raise ValueError('line search stalled')
        m=next_m
    pts=(np.arange(13*n)+.384)/(13*n)
    residual=m.residual([pts,pts],False)[:-1]
    acc=np.concatenate([m.eval(i,pts)[2] for i in [0,2]])/m.T**2
    return m,dict(n=n,period=m.T,frequency=2*np.pi/m.T,relative_rms=np.linalg.norm(residual)/np.linalg.norm(acc),
                  absolute_max=float(max(abs(residual))),collocation=float(max(abs(m.residual(phases,False)))),
                  ranges=[[float(min(xx)),float(max(xx))] for xx in [m.eval(i,pts)[0] for i in range(6)]],
                  maximum_speed=float(max(np.max(abs(m.eval(i,pts)[1])) for i in range(6))/m.T))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--seeds',type=Path)
    p.add_argument('--frequency',type=float);p.add_argument('--grids',type=int,nargs='+',default=[32,64,128,256])
    p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:known()
    else:
        m=initialize(a.seeds,a.grids[0],a.frequency);rows=[]
        for n in a.grids:
            m,r=polish(Six(m.prolong(n)));rows.append(r)
            print(n,r['period'],r['relative_rms'],r['collocation'],flush=True)
            a.out.write_text(json.dumps(dict(refinements=rows,vector=m.z.tolist()))+'\n')
