"""Validated cubic Poincare return of one free, finite-amplitude axial breather."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path

from flint import arb as R, arb_series as Series, ctx

ctx.prec=180


def period_guess(U,fraction):
    # This number only chooses a trial return time. The target calculation
    # brackets the ascending section and checks the intervening crossing.
    from scipy.integrate import quad
    from scipy.optimize import brentq
    a=U-1;b=U+1
    base=(a*b)**(1/3)*math.sqrt(a**(2/3)+b**(2/3))
    def V(x):
        return a/math.hypot(a,x)-b/math.hypot(b,x)
    E=V(base)+fraction*min(-V(base),.5*a*a)
    upper=2*base
    while V(upper)<E:
        upper*=2
    lo=brentq(lambda x:V(x)-E,0,base);hi=brentq(lambda x:V(x)-E,base,upper)
    amp=(hi-lo)/2;mid=(hi+lo)/2
    def dt(theta):
        cs=math.cos(theta);d=mid-amp*cs
        use_low=cs>=0
        e=lo if use_low else hi
        aa,ab=math.hypot(a,d),math.hypot(a,e)
        ba,bb=math.hypot(b,d),math.hypot(b,e)
        divided=a/(aa*ab*(aa+ab))-b/(ba*bb*(ba+bb))
        half=math.cos(theta/2) if use_low else math.sin(theta/2)
        return math.sqrt(amp)*half/math.sqrt((1 if use_low else -1)*(d+e)*divided)
    return 2*quad(dt,0,math.pi,epsabs=1e-10,points=[math.pi/2])[0]


class Field:
    def __init__(self,control,U='2',fraction='.1',trial=None):
        self.control=control
        if control:
            self.section=R(3)
            self.speed=R(1)/4
            self.trial=2*R.pi()
        else:
            self.a=a=R(U)-1;self.b=b=R(U)+1;self.A=R(U)*R(U)-1
            self.section=(a*b)**(R(1)/3)*(a**(R(2)/3)+b**(R(2)/3)).sqrt()
            V=a/(a*a+self.section**2).sqrt()-b/(b*b+self.section**2).sqrt()
            self.speed=(2*R(fraction)*min(-V,a*a/2)).sqrt()
            self.trial=R(trial if trial is not None else period_guess(float(U),float(fraction)))
        self.k0=self.coefficients(self.section)[2]

    def coefficients(self,d):
        if self.control:
            return 3-d,0*d-1,0*d+R('0.49'),0*d,0*d+R('0.3')
        a=self.a;b=self.b;d2=d*d
        ia=1/(a*a+d2);ib=1/(b*b+d2)
        fa=ia*ia.sqrt();fb=ib*ib.sqrt()
        aa=(a*a-2*d2)*fa*ia;bb=(b*b-2*d2)*fb*ib
        F=d*(a*fa-b*fb);Fd=a*aa-b*bb
        k=a*a*fa+b*b*fb
        kd=-3*d*(a*a*fa*ia+b*b*fb*ib)
        m=(b**3*bb-a**3*aa+self.A*k)/(2*d2)
        return F,Fd,k,kd,m

    def rhs(self,x):
        d,p,y,v,z,b,c,e=x
        F,Fd,k,kd,m=self.coefficients(d)
        return p,F,v,-k*y,b,Fd*z-R('.5')*kd*y*y,e,-k*c-kd*z*y-m*y*y*y

    def start(self,u,v):
        return [self.section,self.speed,u,v,R(0),-(v*v+self.k0*u*u)/(2*self.speed),R(0),R(0)]


def coefficients(f,x,n):
    cols=[[v] for v in x]
    for j in range(n):
        state=[Series(c,prec=j+1) for c in cols]
        dx=f.rhs(state)
        for c,g in zip(cols,dx):
            c.append(g[j]/(j+1))
    return cols


def tube(f,x,h):
    span=R(0).union(h)
    vals=f.rhs(x)
    width=[h.abs_upper()*(v.abs_upper()+R('0.001'))*R('1.4') for v in vals]
    for _ in range(12):
        box=[a+R(0,b) for a,b in zip(x,width)]
        delta=[span*g for g in f.rhs(box)]
        if all(d.abs_upper()<w for d,w in zip(delta,width)):
            return box
        width=[max(w,d.abs_upper()*R('1.4')+R('1e-30')) for w,d in zip(width,delta)]
    raise ArithmeticError('failed local existence enclosure')


def advance(f,x,h,degree):
    box=tube(f,x,h)
    regular=coefficients(f,x,degree-1)
    whole=coefficients(f,box,degree)
    result=[]
    for col,tail in zip(regular,whole):
        s=tail[-1]
        for c in reversed(col):
            s=c+h*s
        result.append(s)
    return result, box


def shot(job):
    control,steps,degree,u0,v0,U,fraction,trial=job
    ctx.cap=degree+1
    f=Field(control,U,fraction,trial);x=f.start(R(u0),R(v0));h=f.trial/steps
    interior=True
    edge=max(2,steps//100)
    for i in range(steps):
        x,box=advance(f,x,h,degree)
        # Leave the initial monotone neighborhood, then forbid crossing the
        # ascending section until the final monotone neighborhood is reached.
        if i<edge or i>=steps-edge:
            interior=interior and box[1]>0
        else:
            interior=interior and (box[1]<0 or (box[0]-f.section).abs_lower()>0)
        if not interior:
            raise ArithmeticError('ascending section uniqueness unresolved')
    # Propagate the signed return-time uncertainty. A trial arbitrarily near
    # the section is sufficient because the positive speed is enclosed.
    margin=f.speed/2
    time_error=(x[0]-f.section).abs_upper()/margin
    if not time_error<R('.0001'):
        raise ArithmeticError(f'trial return uncertainty {time_error} too large')
    time=R(0,time_error)
    xb=tube(f,x,time)
    if not xb[1]>margin:
        raise ArithmeticError('transverse section not established')
    err=(f.section-x[0])/xb[1]
    x,_=advance(f,x,err,degree)
    if not (x[0]-f.section).contains(0):
        raise ArithmeticError('period not enclosed')
    d,p,y,v,z,b,c,e=x
    dt=-z/p
    # The shift from the trajectory's return time at order eps^2 is essential.
    return [v.str(48) for v in [y,v,c+dt*v,e-dt*f.k0*y,f.trial+err]]


def cubic(results):
    c30=results[0][2:4];c03=results[1][2:4]
    plus=results[2][2:4];minus=results[3][2:4]
    c21=[(a-b)/2-d for a,b,d in zip(plus,minus,c03)]
    c12=[(a+b)/2-d for a,b,d in zip(plus,minus,c30)]
    return [c30,c21,c12,c03]


def analyze(results):
    a,c=results[0][:2];b,d=results[1][:2]
    det=a*d-b*c
    if not det.contains(1):
        raise ArithmeticError('analytic area preservation contradicted')
    co=(a+d)/2
    si=(1-co**2).sqrt()
    if b<0:si=-si
    alpha=(a-d)/(2*si);beta=b/si
    if not beta>0:
        raise ArithmeticError('elliptic rotation not enclosed')
    s=beta.sqrt();polys=cubic(results);angles=[]
    for j in range(4):
        sine,cosine=(R.pi()*j/4).sin_cos()
        u=s*cosine;v=(sine-alpha*cosine)/s
        weights=[u*u*u,u*u*v,u*v*v,v*v*v]
        cx,cv=[sum((poly[k]*m for poly,m in zip(polys,weights)),R(0)) for k in (0,1)]
        angles.append((a*u+b*v)*cv-(c*u+d*v)*cx)
    # Mean signed angular change per action, expressed in full turns.
    twist=sum(angles,R(0))/(4*R.pi())
    angle=co.acos()/(2*R.pi())
    if si>0:angle=-angle
    gap=min((n*angle-j).abs_lower() for n in range(1,17) for j in range(-9,10))
    return dict(trace=2*co,det=det,angle=angle,discrete_nonresonance=gap,
                signed_twist=twist,period=results[0][-1])


def run(control,steps,degree,workers,U='2',fraction='.1'):
    trial=None if control else period_guess(float(U),float(fraction))
    jobs=[(control,steps,degree,i,j,U,fraction,trial) for i,j in [(1,0),(0,1),(1,1),(1,-1)]]
    if workers>1:
        with ProcessPoolExecutor(workers) as pool:
            results=list(pool.map(shot,jobs))
    else:
        results=list(map(shot,jobs))
    r=analyze([[R(z) for z in row] for row in results])
    if control:
        # Angular frequency of a Duffing oscillator is
        # w+3*m*J/(4*w²)+O(J²). The reference axial oscillator has period 2pi.
        exact=-3*R('.3')/(4*R('.49'))
        if not r['signed_twist'].overlaps(exact) or r['signed_twist'].rad()>R('1e-3'):
            raise ArithmeticError(f'known Duffing twist {exact}, got {r}')
    else:
        if not r['discrete_nonresonance']>0 or r['signed_twist'].contains(0):
            raise ArithmeticError(f'unresolved certificate {r}')
    return dict(U=U,fraction=fraction,steps=steps,degree=degree,**{k:str(v) for k,v in r.items()})


def map_case(job):
    U,fraction,degree=job
    T=period_guess(float(U),float(fraction));steps=max(480,math.ceil(T*26))
    try:
        return dict(status='certified',**run(False,steps,degree,1,U,fraction))
    except (ValueError,ArithmeticError) as exc:
        return dict(U=U,fraction=fraction,status='unresolved',steps=steps,message=str(exc))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--steps',type=int,default=288);p.add_argument('--degree',type=int,default=16)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--out',type=Path)
    p.add_argument('--U',default='2');p.add_argument('--fraction',default='.1')
    p.add_argument('--map',action='store_true')
    a=p.parse_args()
    if a.map:
        jobs=[(U,b,a.degree) for U in ['1.15','1.35','1.6','1.79394','2','2.16532','2.30','3','5']
              for b in ['.027','.1','.3','.60']]
        with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
            for i,r in enumerate(pool.map(map_case,jobs),1):
                print(json.dumps(r),file=out,flush=True);print(i,len(jobs),r['status'],flush=True)
    else:
        res=run(a.controls,a.steps,a.degree,a.workers,a.U,a.fraction)
        print(json.dumps(res,indent=2))
        if a.out:a.out.write_text(json.dumps(res,indent=2)+'\n')
