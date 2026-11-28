"""Validated return and Birkhoff twist of the meridional band of the 7:4 pair."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import importlib.util
import json
from pathlib import Path

from flint import acb,arb as A,arb_series as Series,ctx

path=Path(__file__).with_name('smooth-skew-winding-enclosure.py')
spec=importlib.util.spec_from_file_location('enclosure',path)
base=importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
integrator=base.integration
ZERO=A(0);ONE=A(1)
DIRECTIONS=[(1,0),(0,1),(1,1),(1,-1)]


def invert_scalar(v):return v.inv() if isinstance(v,Series) else 1/v


class Jet:
    """Ordinary coefficients through cubic order in one initial direction."""
    def __init__(self,c):
        self.c=list(c) if isinstance(c,(list,tuple)) else [c,0,0,0]
    def __add__(self,b):
        if isinstance(b,Jet):return Jet([a+c for a,c in zip(self.c,b.c)])
        return Jet([self.c[0]+b,*self.c[1:]])
    __radd__=__add__
    def __neg__(self):return Jet([-v for v in self.c])
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if not isinstance(b,Jet):return Jet([v*b for v in self.c])
        return Jet([sum((self.c[j]*b.c[i-j] for j in range(i+1)),0) for i in range(4)])
    __rmul__=__mul__
    def inv(self):
        y=[invert_scalar(self.c[0])]
        for k in range(1,4):
            y.append(-y[0]*sum((self.c[j]*y[k-j] for j in range(1,k+1)),0))
        return Jet(y)
    def sqrt(self):
        y=[self.c[0].sqrt()];factor=invert_scalar(y[0])/2
        for k in range(1,4):
            y.append(factor*(self.c[k]-sum((y[j]*y[k-j] for j in range(1,k)),0)))
        return Jet(y)
    def __truediv__(self,b):return self*b.inv() if isinstance(b,Jet) else self*invert_scalar(b)


def flatten(jets):return [A(z) if isinstance(z,(int,float)) else z for v in jets for z in v.c]
def unpack(z):return [Jet(z[j:j+4]) for j in range(0,len(z),4)]


class Chart:
    def __init__(self,p,control=False):
        self.control=control
        self.U,self.w,self.T=p
        self.D0=ONE if control else base.D0
        self.r0=ZERO if control else base.R0
        self.L=self.w*self.r0
        self.nu=A('.37');self.kappa=ONE/8

    def ages(self,D,r):
        u=self.U;a=(u-1)*(u+1)
        h=(D*D-r*r*a).sqrt()
        return h,(D*D+r*r)/(D*u+h),(D*u+h)/a

    def rhs(self,t,values):
        D,r,p,z=unpack(values)
        if self.control:
            nu=r*r*self.kappa+z*z*self.kappa+self.nu
            return flatten([p,nu*z,-D,-nu*r])
        h,ds,dl=self.ages(D,r)
        def W(d):
            v=1+d*d
            return d/(v*v.sqrt()*h)
        ws,wl=W(ds),W(dl)
        return flatten([p,z,(ds*self.U-D)*ws+(dl*self.U-D)*wl,-r*(ws+wl)+(r*r*r).inv()*(self.L**2)])

    def energy(self,D,r,z):
        if self.control:
            norm=r*r+z*z
            return (D*D+norm*self.nu)/2+norm*norm*(self.kappa/4)
        _,ds,dl=self.ages(D,r)
        return z*z/2+(r*r).inv()*(self.L**2/2)+(1+dl*dl).sqrt().inv()-(1+ds*ds).sqrt().inv()

    def initial(self,direction):
        D=Jet(self.D0);r=Jet([self.r0,A(direction[0]),ZERO,ZERO])
        z=Jet([ZERO,A(direction[1]),ZERO,ZERO])
        F=-self.rhs(ZERO,flatten([D,r,Jet(ZERO),z]))[8]
        if not F>0:raise ArithmeticError('outer turning section is not transverse')
        for k in range(1,4):
            D.c[k]=-self.energy(D,r,z).c[k]/F
        return flatten([D,r,Jet(ZERO),z])


def arm_job(args):
    params,direction,control,degree,divisor,bits=args
    ctx.prec=bits;ctx.cap=degree+2
    field=Chart([A(v) for v in params],control)
    values=field.initial(direction);h=ONE/divisor;t=ZERO;n=int(float(field.T.lower())*divisor)
    for i in range(n+1):
        length=h if i<n else field.T-t
        if not length>=0:raise ArithmeticError('time endpoint not covered')
        if length==0:break
        values,tube,_,_=integrator.validated_step(field.rhs,t,values,length,degree,pad_floor=A('.01'))
        t+=length
        if not control and i%(divisor*4)==0:
            print('jet',direction,'t',round(float(t.mid()),3),'max radius',max(float(v.rad()) for v in values),flush=True)
    # The exact shot at xi=0 has both momenta exactly zero at its inner turn.
    if not (values[8].contains(ZERO) and values[12].contains(ZERO)):raise ArithmeticError('base missed inner turn')
    values[8]=values[12]=ZERO
    coeff=integrator.coefficients(field.rhs,t,values,3)
    flow=[unpack([row[k] for row in coeff]) for k in range(4)]
    delta=Jet(ZERO)
    def substitute(index):
        w=flow[3][index]
        for k in (2,1,0):w=w*delta+flow[k][index]
        return w
    slope=flow[1][2].c[0]
    if not slope>0:raise ArithmeticError('inner section tangent')
    for k in range(1,4):delta.c[k]=-substitute(2).c[k]/slope
    y,v=substitute(1),substitute(3)
    return [[A(c).str(70) for c in row.c] for row in (y,v)]


# Homogeneous polynomials in two real/complex coordinates, truncated at degree three.
def plus(f,g):return {k:f.get(k,0)+g.get(k,0) for k in f.keys()|g.keys()}
def scale(f,a):return {k:v*a for k,v in f.items()}
def product(f,g):
    result={}
    for (i,j),v in f.items():
        for (k,l),w in g.items():
            if i+j+k+l<=3:
                a=(i+k,j+l);result[a]=result.get(a,0)+v*w
    return result
def compose(f,x,y):
    xp=[{(0,0):1},x];yp=[{(0,0):1},y]
    for _ in (2,3):xp.append(product(xp[-1],x));yp.append(product(yp[-1],y))
    q={}
    for (i,j),v in f.items():q=plus(q,scale(product(xp[i],yp[j]),v))
    return q


def extract(parts):
    x,y,p,m=[[A(z) for z in row] for row in parts]
    return {(1,0):x[1],(0,1):y[1],(2,0):x[2],(0,2):y[2],(1,1):(p[2]-m[2])/2,
            (3,0):x[3],(0,3):y[3],(2,1):(p[3]-m[3])/2-y[3],(1,2):(p[3]+m[3])/2-x[3]}


def inverse_pair(F):
    a,b=F[0].get((1,0),ZERO),F[0].get((0,1),ZERO)
    c,d=F[1].get((1,0),ZERO),F[1].get((0,1),ZERO)
    det=a*d-b*c
    if not det.contains(ONE):raise ArithmeticError('section map failed canonical area check')
    # The section two-form is exactly dr wedge dp_r, hence its exact determinant is one.
    inv=[{(1,0):d,(0,1):-b},{(1,0):-c,(0,1):a}]
    for k in (2,3):
        residual=[compose(h,*inv) for h in F]
        for i in range(k+1):
            key=(i,k-i);u,v=[g.get(key,0) for g in residual]
            inv[0][key]=-d*u+b*v;inv[1][key]=c*u-a*v
    return inv


def calculate(F):
    Finv=inverse_pair(F)
    middle=[F[0],scale(F[1],-1)]
    P=[compose(h,*middle) for h in Finv];P[1]=scale(P[1],-1)
    a,b=P[0][1,0],P[0][0,1];c,d=P[1][1,0],P[1][0,1]
    trace=a+d
    if not (-2<trace and trace<2) or c.contains(ZERO):raise ArithmeticError('not an isolated elliptic chart')
    if any(trace.contains(A(k)) for k in (-1,0)):raise ArithmeticError('low-order resonance')
    lam=acb(trace/2,(ONE-(trace/2)**2).sqrt())
    kappa=(lam-a)/c
    denom=kappa-kappa.conjugate()
    xx={(1,0):-kappa.conjugate()/denom,(0,1):kappa/denom}
    yy={(1,0):1/denom,(0,1):-1/denom}
    C=compose(plus(P[0],scale(P[1],kappa)),xx,yy)
    if (C[1,0]-lam).contains(0) is False or not C[0,1].contains(0):
        raise ArithmeticError('complex linear diagonalization')
    quadratic={ij:v for ij,v in C.items() if sum(ij)==2}
    h2={ij:v/(lam**ij[0]*lam.conjugate()**ij[1]-lam) for ij,v in quadratic.items()}
    hbar={(j,i):v.conjugate() for (i,j),v in h2.items()}
    innerx=plus({(1,0):1},h2);innery=plus({(0,1):1},hbar)
    cubic=C[2,1]+compose(quadratic,innerx,innery)[2,1]
    ratio=cubic/lam
    if not ratio.real.contains(ZERO):raise ArithmeticError('area-preserving cubic-radius condition')
    if ratio.imag.contains(ZERO):raise ArithmeticError('twist sign unresolved '+str(ratio))
    return trace,ratio.imag


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--params',type=Path)
    p.add_argument('--out',type=Path);p.add_argument('--order',type=int,default=13)
    p.add_argument('--divisor',type=int,default=32);p.add_argument('--bits',type=int,default=192)
    args=p.parse_args();ctx.prec=args.bits;ctx.cap=args.order+2
    params=['0','0',A.pi().str(68)] if args.controls else json.loads(args.params.read_text())['newton_image_ball']
    if args.controls:
        f={(1,0):A(1),(0,2):A('.25')};g={(0,1):A(1)}
        inv=inverse_pair([f,g])
        assert compose(f,*inv).get((0,2),ZERO).contains(ZERO)
    with ProcessPoolExecutor(4) as pool:
        arms=list(pool.map(arm_job,[(params,d,args.controls,args.order,args.divisor,args.bits) for d in DIRECTIONS]))
    if args.out:
        with args.out.with_suffix('.arms.json').open('x') as f:json.dump(arms,f)
    F=[extract([arm[j] for arm in arms]) for j in (0,1)]
    trace,twist=calculate(F)
    if args.controls:
        expected_trace=2*(2*A.pi()*A('.37')).cos()
        expected_twist=A.pi()/4
        if not (trace.overlaps(expected_trace) and twist.overlaps(expected_twist)):
            raise ValueError(f'controlled twist failed: trace {trace}, twist {twist}')
        # An independent nonlinear canonical shear commutes with time reversal
        # and changes the quadratic coefficients while preserving twist.
        shear=[{(1,0):ONE,(0,2):ONE/4},{(0,1):ONE}]
        sheared=[compose(v,*shear) for v in F]
        conjugated=[compose(v,*sheared) for v in inverse_pair(shear)]
        tr2,tw2=calculate(conjugated)
        if not tr2.overlaps(expected_trace) or not tw2.overlaps(expected_twist):
            raise ValueError('quadratic change of coordinates did not preserve known twist')
        print('Manufactured analytic nonlinear oscillator return, exact trace and signed cubic twist pi/4 before/after a nonlinear canonical shear passed.')
    rec=dict(trace=integrator.bounds(trace),twist=integrator.bounds(twist),order=args.order,divisor=args.divisor,bits=args.bits)
    if args.out:
        with args.out.open('x') as f:json.dump(rec,f,indent=2)
    print(rec)

if __name__=='__main__':main()
