"""Interval first Birkhoff coefficient on an entire rectangle of axial breather parameters.

The axial phase is the independent variable. Its energy fixes its instantaneous radius.
Only a two-dimensional linear equation and one scalar quartic average remain.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import json
import math
from pathlib import Path

from flint import arb as R, ctx

ctx.prec = 100
ZERO = R(0)
ONE = R(1)


def interval(a, b):
    return R(a).union(R(b))


def matrix_product(m, n):
    a,b,c,d=m
    e,f,g,h=n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def matrix_norm(m):
    a,b,c,d=m
    return max(a.abs_upper()+b.abs_upper(), c.abs_upper()+d.abs_upper())


class Axial:
    def __init__(self, u, excitation, control):
        self.control = control
        self.u = u
        self.excitation = excitation
        self.B = (2*excitation).sqrt()
        if control:
            self.center=R(3); self.omega=ONE; self.A=self.B; self.nu=R('.7')
        else:
            self.a=a=u-1;self.b=b=u+1
            self.center=(a*b)**(ONE/3)*(a**(ONE*2/3)+b**(ONE*2/3)).sqrt()
            self.ca=a*a+self.center**2
            self.cb=b*b+self.center**2
            _,fd,k,_,_=self.field(self.center)
            self.omega=(-fd).sqrt()
            self.A=self.B/self.omega
            self.nu=k.mid().sqrt()

    def field(self,d):
        if self.control:
            return 3-d,-ONE,R('.49'),ZERO,R('.3')
        a=self.a;b=self.b;d2=d**2
        ia=1/(a*a+d2);ib=1/(b*b+d2)
        fa=ia*ia.sqrt();fb=ib*ib.sqrt()
        aa=(a*a-2*d2)*fa*ia;bb=(b*b-2*d2)*fb*ib
        k=a*a*fa+b*b*fb
        return d*(a*fa-b*fb),a*aa-b*bb,k,-3*d*(a*a*fa*ia+b*b*fb*ib),(b**3*bb-a**3*aa+(self.u**2-1)*k)/(2*d2)

    def divided(self,delta,order):
        # 2[V(D)-V(D*)]/delta^2 and -F(D)/delta, continued at delta=0.
        if self.control: return ONE
        d=self.center+delta
        shift=delta*(2*self.center+delta)
        def term(coef,base):
            z=(1+shift/base).sqrt()
            if order==2: return coef*(z+2)/(base**2*base.sqrt()*z*(1+z)**2)
            return coef*(z*z+z+1)/(base**2*base.sqrt()*z**3*(z+1))
        val=term(self.a,self.ca)-term(self.b,self.cb)
        return (d+self.center)*((d+self.center) if order==2 else d)*val

    def radius(self,theta):
        _,cs=theta.sin_cos();c2=cs**2
        a=self.A;b=self.B;omega=self.omega
        def relation(r):
            return r**2*(1+c2*(self.divided(a*r*cs,2)/omega**2-1))-1
        def derivative(r):
            return 2*r*(1+c2*(self.divided(a*r*cs,1)/omega**2-1))
        # Positivity of H_r at every r>0 with D>0 follows by the sign of the
        # unique axial well. Outward sign tests bracket its positive root.
        lo=R(0.4);hi=R(2)
        if not (self.center-2*a>0 and relation(lo)<0 and relation(hi)>0):
            raise ArithmeticError("phase radius bracket")
        # Two-sided interval bisection first avoids dependency at horizontal extrema.
        left=float(lo);right=float(hi)
        for _ in range(18):
            mid=(left+right)/2
            if relation(R(mid))<0:left=mid
            else:right=mid
        left2=float(lo);right2=float(hi)
        for _ in range(18):
            mid=(left2+right2)/2
            if relation(R(mid))>0:right2=mid
            else:left2=mid
        r=interval(left,right2)
        for _ in range(2):
            dr=derivative(r)
            if dr>0:
                cut=r.mid()-relation(r.mid())/dr
                r=r.intersection(cut)
        return r,cs

    def phase(self,theta):
        r,cs=self.radius(theta)
        a,b,omega=self.A,self.B,self.omega
        c2=cs**2
        d=self.center+a*r*cs
        F,Fd,k,kd,m=self.field(d)
        secant=self.divided(a*r*cs,1)
        g=1/(omega*(1+c2*(secant/omega**2-1)))
        hr=a*b*r/g
        if not hr>0: raise ArithmeticError('phase speed')

        # K4 = P (v^2+k y^2)^2 + Q (v^2+k y^2)y^2 + Z y^4.
        P=g*(a*cs)**2*(-Fd-secant)/(8*hr**2)
        Q=-g*a*cs*kd/(4*hr)
        Z=g*m/4
        return g*self.nu,g*k/self.nu,P,Q,Z,k


def rotation(a,b,t):
    w=(a*b).sqrt()
    si,co=(t*w).sin_cos()
    return co,a*si/w,-b*si/w,co


def compute(ulo,uhi,jlo,jhi,steps,control=False):
    u=interval(ulo,uhi);ex=interval(jlo,jhi)
    f=Axial(u,ex,control);h=R.pi()/steps
    nominal=(ONE,ZERO,ZERO,ONE);error=ZERO;segments=[]
    def enclosure(c,e):
        # G=C^{-1}M has ||G-I||_infinity <= e; each row of C(G-I)
        # is bounded by that row's absolute sum times e.
        a,b,x,y=c
        r1=R(0,(a.abs_upper()+b.abs_upper())*e)
        r2=R(0,(x.abs_upper()+y.abs_upper())*e)
        return a+r1,b+r1,x+r2,y+r2
    for i in range(steps):
        theta=(i*h).union((i+1)*h)
        a,b,P,Q,Z,k=f.phase(theta)
        am=a.mid();bm=b.mid()
        # The central propagator C is exactly symplectic. Bound the error in
        # the co-moving matrix frame over this one interval.
        ct=matrix_product(rotation(am,bm,ZERO.union(h)),nominal)
        x,y,z,w=ct
        da=a-am;db=b-bm
        # C^{-1} (A-A0) C, using C^{-1}=[w,-y;-z,x].
        e11=w*da*z+y*db*x
        e12=w*w*da+y*y*db
        e21=-z*z*da-x*x*db
        e22=-z*da*w-x*db*y
        error+=h*matrix_norm((e11,e12,e21,e22))
        segments.append((enclosure(ct,error.expm1().abs_upper()),P,Q,Z,k))
        nominal=matrix_product(rotation(am,bm,h),nominal)
    a,b,c,d=enclosure(nominal,error.expm1().abs_upper())
    # Time reversal gives full M = diag(1,-1) H^{-1} diag(1,-1) H.
    half_trace=a*d+b*c
    if not (half_trace>-1 and half_trace<1): raise ArithmeticError('ellipticity unresolved')
    beta_sq=-(b*d)/(a*c)
    if not beta_sq>0: raise ArithmeticError('normalizing metric')
    beta=beta_sq.sqrt()
    # M in (Y,V)=(sqrt(nu)*y,v/sqrt(nu)) coordinates. Starting unit
    # circle goes through diag(sqrt(beta),1/sqrt(beta)).
    total=ZERO
    for mtx,P,Q,Z,k in segments:
        a,b,c,d=mtx
        yy=(a**2*beta+b**2/beta)/f.nu
        vv=(c**2*beta+d**2/beta)*f.nu
        yv=a*c*beta+b*d/beta
        y4=3*yy**2/8;v4=3*vv**2/8
        y2v2=(1+3*yv**2)/8
        total+=P*v4+(2*k*P+Q)*y2v2+(P*k**2+Q*k+Z)*y4
    twist=-8*total/steps
    # For the first Birkhoff coefficient, nonresonance through order four
    # excludes cos(theta) = 1,-1,0,-1/2.
    gap=min((half_trace-t).abs_lower() for t in [ONE,-ONE,ZERO,-ONE/2])
    return dict(half_trace=half_trace,twist=twist,order_four_gap=gap,transport_error=error.expm1())


def show(args):
    ul,uh,jl,jh,steps,control=args
    try:
        v=compute(ul,uh,jl,jh,steps,control)
        return dict(ulo=ul,uhi=uh,jlo=jl,jhi=jh,steps=steps,
                    certified=bool(v['order_four_gap']>0 and v['twist'].abs_lower()>0),
                    **{k:[math.nextafter(float(w.lower()),-math.inf),
                          math.nextafter(float(w.upper()),math.inf)] for k,w in v.items()})
    except (ValueError,ZeroDivisionError,ArithmeticError) as e:
        return dict(ulo=ul,uhi=uh,jlo=jl,jhi=jh,steps=steps,certified=False,message=str(e))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--speed',nargs=2,default=['1.79393965','1.79395126'])
    p.add_argument('--excitation',nargs=2,default=['.0082508','.0162753'])
    p.add_argument('--steps',type=int,default=1024);p.add_argument('--cells',type=int,default=1)
    p.add_argument('--u-cells',type=int,default=1);p.add_argument('--workers',type=int,default=1)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:
        v=compute('2','2','.012','.012',a.steps,True)
        # Independent analytic Duffing amplitude shift; free axial period is 2*pi.
        exact=-3*R('.3')/(4*R('.49'))
        assert v['twist'].contains(exact) and v['twist'].rad()<R('.03')
        assert v['half_trace'].contains((2*R.pi()*R('.7')).cos())
        print('Exact Duffing twist and uncoupled axial return angle enclosed',v,flush=True)
    else:
        # Grid endpoints in integer units of a power of ten; emitted decimal
        # brackets overlap and cover the exact input rectangle.
        def split(limits,n):
            from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
            x,y=map(Fraction,limits)
            def decimal(z,rounding):
                with localcontext() as ctx:
                    ctx.prec=24;ctx.rounding=rounding
                    return str(Decimal(z.numerator)/Decimal(z.denominator))
            points=[x+(y-x)*j/n for j in range(n+1)]
            return [(decimal(i,ROUND_FLOOR),decimal(j,ROUND_CEILING)) for i,j in zip(points,points[1:])]
        jobs=[(ul,uh,jl,jh,a.steps,False) for ul,uh in split(a.speed,a.u_cells)
              for jl,jh in split(a.excitation,a.cells)]
        with ProcessPoolExecutor(a.workers) as pool:
            if a.out:
                with a.out.open('x') as o:
                    for i,v in enumerate(pool.map(show,jobs),1):
                        print(json.dumps(v),file=o,flush=True)
                        if i%10==0 or i==len(jobs):print(i,len(jobs),v['certified'],flush=True)
            else:
                for r in pool.map(show,jobs): print(json.dumps(r),flush=True)
