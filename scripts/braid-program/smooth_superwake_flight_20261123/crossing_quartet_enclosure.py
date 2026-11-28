"""Interval evaluation of a piecewise Bernstein acceleration waveform for the standing quartet."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path

import numpy as np
from flint import arb as R, arb_series as Series, ctx

from crossing_quartet_acceleration import Integrated

ctx.prec=100
ctx.cap=4
ZERO=R(0)
ONE=R(1)
DEN=2**44


def pack(source,out):
    row=json.loads(source.read_text().splitlines()[-1]);v=np.asarray(row['values'])
    m=Integrated(v[:-1]);c=m.g
    bern=np.column_stack((c[:,0],c[:,0]+c[:,1]/3,c[:,0]+2*c[:,1]/3+c[:,2]/3,c.sum(axis=1)))
    bern[:,0]=(bern[:,0]+np.roll(bern[:,3],1))/2
    values=np.rint(bern[:,:3]*DEN).astype(np.int64)
    out.write_text(json.dumps(dict(scale=DEN,mean=round(m.mean*DEN),period=round(v[-1]*DEN),
                                   bernstein=values.tolist()),separators=(',',':'))+'\n')


def up(x):
    return math.nextafter(float(x.abs_upper()),math.inf)


class Periodic:
    def __init__(self,rec):
        self.n=n=len(rec['bernstein']);scale=rec['scale'];self.h=h=ONE/n
        self.T=R(rec['period'])/scale
        self.mean=R(rec['mean'])/scale
        b=[[R(j)/scale for j in row] for row in rec['bernstein']]
        for i in range(n):b[i].append(b[(i+1)%n][0])
        avg=sum(sum(row) for row in b)/(4*n)
        self.c=c=[(a-avg,3*(b1-a),3*(a-2*b1+b2),b3-3*b2+3*b1-a) for a,b1,b2,b3 in b]
        v=[ZERO];x1=[];x2=[]
        speed_est=ZERO
        for co in c:
            v.append(v[-1]+h*sum(f/(k+1) for k,f in enumerate(co)))
            x1.append(h*h*sum(f/((k+1)*(k+2)) for k,f in enumerate(co)))
            x2.append(h*h*sum(f/((k+1)*(k+2)*(k+3)) for k,f in enumerate(co)))
        meanv=sum(v[:-1])/n+sum(x1)/(h*n)
        self.v0=[w-meanv for w in v[:-1]]
        x=[ZERO]
        for vel,off in zip(self.v0,x1):x.append(x[-1]+h*vel+off)
        meanx=sum(x[:-1])/n+h*sum(self.v0)/(2*n)+sum(x2)/n
        self.x0=[w-meanx+self.mean for w in x[:-1]]
        self.co=[]
        for i,co in enumerate(c):
            # x(t) as a power series in the local phase z=(t-i/n)*n.
            self.co.append([self.x0[i],self.v0[i]*h]+[h*h*f/((k+1)*(k+2)) for k,f in enumerate(co)])
        self.der=[]
        for co in self.co:
            rows=[co]
            for _ in range(5):
                rows.append([v*(k+1)*n for k,v in enumerate(rows[-1][1:])])
            self.der.append(rows)
        self.maxima=[max(self.poly(i,R('.5','.5'),k).abs_upper() for i in range(n)) for k in range(6)]
        assert self.maxima[1]<self.T*R('.11')

    def poly(self,i,z,order):
        v=ZERO
        for c in reversed(self.der[i%self.n][order]):v=v*z+c
        return v

    def at(self,t,order):
        nt=t*self.n
        # Endpoint equality can harmlessly include an adjoining polynomial.
        l=math.floor(float(nt.lower())-2e-10);u=math.floor(float(nt.upper())+2e-10)
        result=None
        for i in range(l,u+1):
            left=max(nt.lower(),R(i));right=min(nt.upper(),R(i+1))
            if left>right:continue
            z=left.union(right)-i
            vv=self.poly(i,z,order)
            result=vv if result is None else result.union(vv)
        if result is None:raise ValueError('empty segment')
        return result

    def jets(self,t,order,depth):
        return Series([self.at(t,order+j)/math.factorial(j) for j in range(depth+1)])

    def signs(self,t):
        # At a contact use the one-sided prescribed branch.
        return (1 if float(t.mid())<.5 else -1,-1,-1) if self.at(R('.25'),0)>self.at(R('.75'),0) else (-1 if float(t.mid())<.5 else 1,-1,-1)

    def rows(self,t,order=0):
        x=self.at(t,0)
        result=[]
        for shift,geom,p,n in zip((ONE/2,ZERO,ONE/2),(1,-1,-1),(-1,-1,1),self.signs(t)):
            # Solve the signed equation even in test functions away from the phase section.
            age=(n*(x-geom*self.at(t+shift,0))).mid()
            for _ in range(4):
                s=t+shift-age/self.T
                f=age-n*(x-geom*self.at(s,0))
                den=1-n*geom*self.at(s,1)/self.T
                age=(age-f/den).mid()
            residual=age-n*(x-geom*self.at(t+shift-age/self.T,0))
            age=age+R(0,(residual.abs_upper()/(1-self.maxima[1]/self.T)).abs_upper())
            s=t+shift-age/self.T
            if order==0:
                sv=geom*self.at(s,1)/self.T;sa=geom*self.at(s,2)/self.T**2
                den=1-n*sv;r=n*age;rho=p/(1+r*r)**(R('1.5'))
                A=rho*r/den
                H=rho*((1-3*r*r/(1+r*r))/den**2-r*sa/den**3)
                W=rho*age/den**2
                result.append((s,H,W,A,(H*age*sv+W*(sv-age*sa)),geom))
            else:
                # Differentiate the two-clock relation to the requested order.
                src = [geom*self.at(s,k) for k in range(order+2)]
                rx = [self.at(t,k) for k in range(order+1)]
                tau=Series([age]+[ZERO]*order)
                tjet=Series([ZERO,ONE]);den=1-n*src[1]/self.T
                def compose(vals,z):
                    out=Series([ZERO])
                    for k in reversed(range(len(vals))):
                        out=out*z+vals[k]/math.factorial(k)
                    return out
                for k in range(1,order+1):
                    delta=tjet-(tau-age)*(1/self.T)
                    val=n*(rx[k]/math.factorial(k)-compose(src[:k+1],delta)[k])/den
                    tau=Series([tau[j] for j in range(k)]+[val])
                z=tjet-(tau-age)*(1/self.T)
                vel=compose(src[1:],z)*(1/self.T)
                r=n*tau
                result.append(p*r*(1+r*r)**(R('-1.5'))*(1-n*vel)**(-1))
        return result


def check_control():
    # Four panels of equal constant acceleration lose their common mean,
    # leaving a static pair of coincident neutral sites on each side.
    p=Periodic(dict(scale=1,period=5,mean=-2,bernstein=[[3,3,3]]*4))
    assert p.at(R('.2','.1'),0).contains(-2) and p.at(R('.125','.125'),1).is_zero()
    for t in [R('.01'),R('.42'),R('.51'),R('.95')]:
        a=p.rows(t)
        assert sum(v[3] for v in a).contains(0)
        for k in (1,2):
            v=p.rows(t,k)
            assert all(q[k].contains(0) for q in v)
    # An affine source x=v*t gives tau'=n(x'_i-v)/(1-n*v/T).
    rate=R('.38');vi=R('-.2');T=R(3)
    slope=(vi-rate)/(1-rate/T)
    s=Series([R('.7'),slope])
    assert (s-(R('.7')+Series([0,vi])-rate*(Series([0,1])-(s-R('.7'))*(1/T))))[1].contains(0)
    print('Constant acceleration integration, static signed coefficients and affine clock derivative passed',flush=True)


def defect(rec,count,worker,start,end):
    a=Periodic(rec);h=ONE/count
    total=ZERO;peak=ZERO
    for i in range(start,end):
        mid=(R(i)+ONE/2)*h;box=(i*h).union((i+1)*h)
        # Nominal x'''' need only be piecewise bounded. x'' is continuous,
        # and breakpoints of its derivative coincide with panel endpoints.
        # The mesh is an integer multiple of the number of panels.
        ix=i*a.n//count
        vals=[]
        for t,k in [(mid,0),(mid,1),(box,2)]:
            local=(t*a.n-ix)
            q=a.poly(ix,local,k+2)/math.factorial(k)
            rows=a.rows(t,k)
            A=sum(row[3] for row in rows) if k==0 else sum(row[k] for row in rows)
            vals.append(q-a.T**2*A)
        err=vals[0].abs_upper()+h/2*vals[1].abs_upper()+h*h/4*vals[2].abs_upper()
        total+=(err/(4*R.pi()**2))**2/count
        peak=max(peak,err.abs_upper())
    return str(total),str(peak)


if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    from functools import partial
    p=argparse.ArgumentParser();p.add_argument('--pack',type=Path);p.add_argument('--source',type=Path)
    p.add_argument('--out',type=Path);p.add_argument('--controls',action='store_true')
    p.add_argument('--count',type=int,default=65536);p.add_argument('--workers',type=int,default=6)
    a=p.parse_args()
    if a.controls:check_control()
    elif a.pack:pack(a.pack,a.out)
    else:
        rec=json.loads(a.source.read_text());obj=Periodic(rec)
        assert a.count%obj.n==0
        n=a.workers*4
        with ProcessPoolExecutor(a.workers) as pool:
            results=list(pool.map(defect,[rec]*n,[a.count]*n,range(n),
                                  [a.count*i//n for i in range(n)],[a.count*(i+1)//n for i in range(n)]))
        err=sum(R(x[0]) for x in results).sqrt()
        phase=obj.at(ZERO,0)-obj.at(ONE/2,0)
        bound=(err**2+phase**2).sqrt().abs_upper()
        result=dict(norm_residual=up(bound),rms_field=up(err),phase=up(phase),points=a.count,
                    maxima_physical=[up(v/obj.T**k) for k,v in enumerate(obj.maxima)])
        print(result)
        a.out.write_text(json.dumps(result)+'\n')
