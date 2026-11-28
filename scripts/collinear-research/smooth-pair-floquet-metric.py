"""Enclose the periodic quadratic norm and its parameter rates on an axial breather.

Norms refer to the original displacement and velocity. Independent variables are
axial phase, leader speed and absolute excitation above the axial minimum.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import json
import math
from pathlib import Path
import runpy

from flint import arb as R, arb_series as S, ctx

common = runpy.run_path(str(Path(__file__).with_name('smooth-pair-phase-twist.py')))
Axial = common['Axial']
mul = common['matrix_product']
rotation = common['rotation']
interval = common['interval']
norm_inf = common['matrix_norm']
ctx.cap = 2
one, zero = R(1), R(0)


def adj(m):
    a, b, c, d = m
    return d, -b, -c, a


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def norm(m):
    # Each frame has determinant one and reciprocal singular values.
    t = max(R(2),sum(x**2 for x in m).upper())
    return ((t+max(R(0),(t*t-4).upper()).sqrt())/2).sqrt().abs_upper()


class Derivatives:
    def __init__(self, f, z):
        self.f = f
        u = S([f.u, int(z == 0)])
        j = S([f.excitation, int(z == 1)])
        a, b = self.a, self.b = u-1, u+1
        self.c = (a*b)**(one/3)*(a**(one*2/3)+b**(one*2/3)).sqrt()
        self.ca = a*a+self.c**2
        self.cb = b*b+self.c**2
        def df(t, base):
            return t*(t*t-2*self.c**2)/(base**2*base.sqrt())
        self.omega = (df(b,self.cb)-df(a,self.ca)).sqrt()
        self.B = (2*j).sqrt()
        self.A = self.B/self.omega

    def divided(self, delta, order):
        d = self.c+delta
        shift = delta*(2*self.c+delta)
        def term(coef, base):
            z = (1+shift/base).sqrt()
            if order == 2:
                return coef*(z+2)/(base**2*base.sqrt()*z*(1+z)**2)
            return coef*(z*z+z+1)/(base**2*base.sqrt()*z**3*(z+1))
        v = term(self.a,self.ca)-term(self.b,self.cb)
        return (d+self.c)*((d+self.c) if order==2 else d)*v

    def coefficient(self,r,c,fr,nu):
        r0 = S([r])
        F = r0**2*(1+c*c*(self.divided(self.A*r0*c,2)/self.omega**2-1))-1
        radius = S([r,-F[1]/fr])
        d = self.c+self.A*radius*c
        secant = self.divided(self.A*radius*c,1)
        g = 1/(self.omega*(1+c*c*(secant/self.omega**2-1)))
        k = self.a**2/(self.a**2+d*d)**(one*3/2)+self.b**2/(self.b**2+d*d)**(one*3/2)
        return (g*nu)[1], (g*k/nu)[1]


def enclose_c(c,e):
    a,b,x,y = c
    r1 = R(0,(a.abs_upper()+b.abs_upper())*e)
    r2 = R(0,(x.abs_upper()+y.abs_upper())*e)
    return a+r1,b+r1,x+r2,y+r2


def bounds(u,j,steps,control):
    f = Axial(u,j,control)
    nu = R('.5')
    deriv = [] if control else [Derivatives(f,i) for i in range(2)]
    center = f if control else Axial(u.mid(),j.mid(),False)
    h = R.pi()/steps
    ident = (one,zero,zero,one)
    central = ident
    error = zero
    w = [(zero,)*4,(zero,)*4]
    segments = []
    for i in range(steps):
        theta = (i*h).union((i+1)*h)
        r,c = f.radius(theta)
        sec = f.divided(f.A*r*c,1)
        factor = 1+c**2*(sec/f.omega**2-1)
        g = 1/(f.omega*factor)
        k = f.field(f.center+f.A*r*c)[2]
        a,b = g*nu,g*k/nu
        slopes = [(zero,zero)]*2 if control else [d.coefficient(r,c,2*r*factor,nu) for d in deriv]
        if not control:
            rr,cc = center.radius(theta)
            ss = center.divided(center.A*rr*cc,1)
            gg = 1/(center.omega*(1+cc**2*(ss/center.omega**2-1)))
            kk = center.field(center.center+center.A*rr*cc)[2]
            du,dj = u-u.mid(),j-j.mid()
            a = a.intersection(gg*nu+slopes[0][0]*du+slopes[1][0]*dj)
            b = b.intersection(gg*kk/nu+slopes[0][1]*du+slopes[1][1]*dj)
        am,bm = a.mid(),b.mid()
        ct = mul(rotation(am,bm,zero.union(h)),central)
        err = mul(adj(ct),mul((zero,a-am,bm-b,zero),ct))
        error += h*norm_inf(err)
        mt = enclose_c(ct,error.expm1().abs_upper())
        updated = []
        for z in range(2):
            az,bz = slopes[z]
            wz = mul(adj(mt),mul((zero,az,-bz,zero),mt))
            updated.append(tuple(x+h*y for x,y in zip(w[z],wz)))
        segments.append((mt,[(tuple(x.union(y) for x,y in zip(left,right))) for left,right in zip(w,updated)],(zero,a,-b,zero)))
        w = updated
        central = mul(rotation(am,bm,h),central)
    m = enclose_c(central,error.expm1().abs_upper())
    a,b,c,d = m
    half_trace = a*d+b*c
    if not (-1 < half_trace and half_trace < 1):
        raise ArithmeticError('unresolved return ellipse')
    beta_sq = -(b*d)/(a*c)
    if not beta_sq>0: raise ArithmeticError('ellipse axes unresolved')
    beta = beta_sq.sqrt()
    l = beta.sqrt()
    h0 = (1/l,zero,zero,l)
    raw = (nu.sqrt(),zero,zero,1/nu.sqrt())
    logs = []
    for wz in w:
        aa,bb,cc,dd = mul(m,wz)
        logs.append((bb/b+dd/d-aa/a-cc/c)/2)
    result = dict(norm=zero,inverse=zero,theta_rate=zero,u_rate=zero,j_rate=zero)
    for mt,sums,at in segments:
        bframe = mul(h0,adj(mt))
        mat = mul(bframe,raw)
        result['norm'] = max(result['norm'],norm(mat))
        result['inverse'] = max(result['inverse'],norm(adj(mat)))
        rates = [mul(bframe,mul(at,adj(bframe)))]
        for log,wz in zip(logs,sums):
            q = tuple(-v for v in mul(h0,mul(wz,adj(h0))))
            rates.append(add((-log/2,zero,zero,log/2),q))
        for name,q in zip(('theta_rate','u_rate','j_rate'),rates):
            # Only the symmetric part changes the norm. Trace is exactly zero.
            sym_norm = (q[0].abs_upper()**2+((q[1]+q[2])/2).abs_upper()**2).sqrt().abs_upper()
            if not sym_norm.is_finite(): raise ArithmeticError('unbounded metric derivative')
            result[name] = max(result[name],sym_norm)
    return {name:math.nextafter(float(v.abs_upper()),math.inf) for name,v in result.items()}


def run(job):
    ul,uh,jl,jh,steps=job
    try:
        v=bounds(interval(ul,uh),interval(jl,jh),steps,False)
        return dict(ulo=ul,uhi=uh,jlo=jl,jhi=jh,**v)
    except (ArithmeticError,ValueError) as exc:
        return dict(ulo=ul,uhi=uh,jlo=jl,jhi=jh,error=str(exc))


def split(lo,hi,n):
    # Binary fractions and exact decimal strings, by a terminating dyadic subdivision.
    from decimal import Decimal
    lo,hi=Decimal(lo),Decimal(hi)
    edges=[str(lo+(hi-lo)*i/n) for i in range(n+1)]
    assert all(Fraction(x)==Fraction(lo)+(Fraction(hi)-Fraction(lo))*i/n for i,x in enumerate(edges))
    return list(zip(edges,edges[1:]))


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--speed',nargs=2,default=['1.7939','1.7947'])
    p.add_argument('--excitation',nargs=2,default=['.009','.016'])
    p.add_argument('--steps',type=int,default=2048)
    p.add_argument('--cells',type=int,default=32)
    p.add_argument('--u-cells',type=int,default=4)
    p.add_argument('--workers',type=int,default=4)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:
        res=bounds(R(2),R('.012'),256,True)
        # Constant transverse oscillator of frequency .7 has conserved norm
        # (.7 Q²+P²/.7)^.5, independent of both parameters and phase.
        assert 1/math.sqrt(.7)<=res['norm']<1.33 and res['theta_rate']<.05
        assert res['u_rate']<1e-20 and res['j_rate']<1e-20
        print('Exact harmonic norm, inverse and three norm rates enclosed',res)
    else:
        jobs=[(*u,*j,a.steps) for u in split(*a.speed,a.u_cells) for j in split(*a.excitation,a.cells)]
        with ProcessPoolExecutor(a.workers) as pool:
            if a.out:
                with a.out.open('x') as o:
                    for i,v in enumerate(pool.map(run,jobs),1):
                        print(json.dumps(v),file=o,flush=True)
                        if i%8==0 or i==len(jobs):print(i,len(jobs),v,flush=True)
            else:
                for v in pool.map(run,jobs):print(v)
