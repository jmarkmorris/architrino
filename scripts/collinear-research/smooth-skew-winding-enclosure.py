"""Arb reversible-shooting certificate for an exact seven-turn, four-breath pair."""
import argparse
import importlib.util
import json
from pathlib import Path

from flint import arb as A, arb_mat, arb_series, ctx

root=Path(__file__).resolve().parents[2]
path=root/'reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-skew-prefix.py'
spec=importlib.util.spec_from_file_location('integration',path)
integration=importlib.util.module_from_spec(spec)
spec.loader.exec_module(integration)

D0=A(105)/32
R0=A(3)/4


class Dual:
    def __init__(self,a,u=0,w=0):self.a,self.u,self.w=a,u,w
    def __add__(self,b):
        if isinstance(b,Dual):return Dual(self.a+b.a,self.u+b.u,self.w+b.w)
        return Dual(self.a+b,self.u,self.w)
    __radd__=__add__
    def __neg__(self):return Dual(-self.a,-self.u,-self.w)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if isinstance(b,Dual):return Dual(self.a*b.a,self.u*b.a+self.a*b.u,self.w*b.a+self.a*b.w)
        return Dual(self.a*b,self.u*b,self.w*b)
    __rmul__=__mul__
    def inv(self):
        q=self.a.inv() if isinstance(self.a,arb_series) else 1/self.a
        return Dual(q,-self.u*q*q,-self.w*q*q)
    def __truediv__(self,b):return self*b.inv() if isinstance(b,Dual) else self*(1/b)
    def sqrt(self):
        v=self.a.sqrt()
        inv=v.inv()/2 if isinstance(v,arb_series) else 1/(2*v)
        return Dual(v,self.u*inv,self.w*inv)


def fields(U,w,z):
    D,r,dD,dr,angle=[Dual(*v) for v in zip(z[:5],z[5:10],z[10:])]
    L=w*R0
    A2=(U-1)*(U+1)
    h=(D*D-A2*r*r).sqrt()
    ds=(D*D+r*r)/(U*D+h);dl=(U*D+h)/A2
    def weight(d):
        v=1+d*d
        return d/(v*v.sqrt()*h)
    ws,wl=weight(ds),weight(dl)
    derivatives=[dD,dr,(U*ds-D)*ws+(U*dl-D)*wl,-r*(ws+wl)+(L*L)/(r*r*r),L/(r*r)]
    return [x.a for x in derivatives]+[x.u for x in derivatives]+[x.w for x in derivatives]


def integrate(U,w,T,order,divisor,monitor=False):
    h=A(1)/divisor
    n=int(float(T.lower())*divisor)
    t=A(0);state=[D0,R0,A(0),A(0),A(0)]+[A(0)]*10
    du=Dual(U,A(1),A(0));dw=Dual(w,A(0),A(1))
    def rhs(time,z):return fields(du,dw,z)
    outer=True
    global_speed=A(0)
    for k in range(n+1):
        length=h if k<n else T-t
        if not length>=0:raise ValueError('uncertain terminal subdivision')
        if length==0:break
        state,box,_,_=integration.validated_step(rhs,t,state,length,order,pad_floor=A('.001'))
        D,r,dD,dr=box[:4]
        # Axis speed above one excludes self and reverse receptions locally.
        if not (U-abs(dD)>1 and D>0 and r>0 and D*D-(U*U-1)*r*r>0):
            raise ValueError('two-reception geometry left its domain')
        speed=(w*R0/r)**2+dD*dD+dr*dr
        global_speed=global_speed.union(speed)
        rates=rhs(t,box)
        gap_slope=D*dD+r*dr
        gap_curvature=dD*dD+dr*dr+D*rates[2]+r*rates[3]
        if k<2*divisor:
            if not (rates[2]<0 and gap_curvature<0):outer=False
        elif k>(n-2*divisor):
            if not (rates[2]>0 and gap_curvature>0):outer=False
        elif not (dD<0 and gap_slope<0):outer=False
        t+=length
        if monitor and k%max(1,3*divisor)==0:
            print('t',float(t.mid()),'state radius',float(state[0].rad()),flush=True)
    rhsEnd=rhs(t,state)
    residual=[state[2],state[3],state[4]-7*A.pi()/4]
    jac=arb_mat([[state[5+j],state[10+j],rhsEnd[j]] for j in (2,3,4)])
    return residual,jac,outer,global_speed,state[:2]


def kraw(center,radii,F,J0,J):
    # A point approximate inverse suffices. Every entry of M below is an exact
    # dyadic midpoint of an Arb enclosure, itself enclosed by the following operations.
    inv=J0.inv()
    M=arb_mat([[inv[i,j].mid() for j in range(3)] for i in range(3)])
    unit=arb_mat([[int(i==j) for j in range(3)] for i in range(3)])
    defect=unit-M*J
    offset=-(M*arb_mat([[z] for z in F]))
    box=arb_mat([[(-r).union(r)] for r in radii])
    image=offset+defect*box
    if not all(box[i,0].contains_interior(image[i,0]) for i in range(3)):
        raise ValueError('shooting box not contracted '+str([integration.bounds(image[i,0]) for i in range(3)]))
    # The usual interval inclusion yields existence. The weighted operator
    # norm of the defect also proves uniqueness of the shooting parameters.
    ratio=max(sum(abs(defect[i,j]).upper()*radii[j] for j in range(3))/radii[i] for i in range(3))
    if not ratio<1:raise ValueError('shooting uniqueness not certified')
    return [center[i]+image[i,0] for i in range(3)],ratio


def controls():
    a,b=Dual(A(3),A(1),A(0)),Dual(A(4),A(0),A(1))
    v=(a*a+b*b).sqrt()
    assert v.a.contains(A(5)) and (5*v.u).contains(A(3)) and (5*v.w).contains(A(4))
    z=[A(3),A(0),A(0),A(0),A(0)]+[A(0)]*10
    # The stored validated integrator independently encloses harmonic motion.
    integration.known()
    M=arb_mat([[2,1,0],[0,3,1],[1,0,2]])
    image,q=kraw([A(1),A(2),A(3)],[A('.001')]*3,[A(0)]*3,M,M)
    assert all(x.contains(A(i+1)) for i,x in enumerate(image)) and q<A('1e-20')
    # Check full dual field at a positive radius against derivative differences
    # of the analytic scalar azimuthal velocity L/r^2.
    z[1]=A(3)/4
    y=fields(Dual(A(2),A(1),A(0)),Dual(A(1)/4,A(0),A(1)),z)
    assert y[4].contains(A(1)/3) and y[9].contains(A(0)) and y[14].contains(A(4)/3)
    # Check the mixed zero derivative/series case in the real field.
    ss=[arb_series([a],prec=3) for a in z]
    series=fields(Dual(A(2),A(1),A(0)),Dual(A(1)/4,A(0),A(1)),ss)
    assert all(aa[0].overlaps(bb) for aa,bb in zip(series,y))
    print('Known harmonic Taylor tube, spatial affine source, signed azimuth derivative, dual square root and linear Krawczyk inclusion passed.')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--order',type=int,default=11)
    p.add_argument('--divisor',type=int,default=24);p.add_argument('--bits',type=int,default=160)
    p.add_argument('--width',default='1e-9');p.add_argument('--out',type=Path)
    p.add_argument('--recenter',action='store_true')
    args=p.parse_args();ctx.prec=args.bits;ctx.cap=args.order+2
    if args.controls:controls();return
    center=list(map(A,['1.8413840946942566','.25563016989201315','13.356122339873957']))
    radii=list(map(A,[args.width]*3))
    F,j0,o0,s0,_=integrate(*center,args.order,args.divisor,True)
    if args.recenter:
        correction=j0.inv()*arb_mat([[v] for v in F])
        center=[(value-correction[i,0]).mid() for i,value in enumerate(center)]
        F,j0,o0,s0,_=integrate(*center,args.order,args.divisor,True)
    print('center residuals',[integration.bounds(z) for z in F],flush=True)
    box=[x+(-r).union(r) for x,r in zip(center,radii)]
    _,J,ordinary,sp,turn=integrate(*box,args.order,args.divisor,True)
    image,norm=kraw(center,radii,F,j0,J)
    rec=dict(order=args.order,divisor=args.divisor,bits=args.bits,D0=integration.bounds(D0),R0=integration.bounds(R0),
             parameter_box=[integration.bounds(x) for x in box],newton_image=[integration.bounds(x) for x in image],
             newton_image_ball=[x.str(65) for x in image],
             center_residuals=[integration.bounds(z) for z in F],defect_norm_upper=integration.bounds(norm)[1],
             one_breath=ordinary,relative_speed_squared=integration.bounds(sp),half_phase='7 pi / 4',
             lower_turn=[integration.bounds(z) for z in turn],
             min_gap=integration.bounds((turn[0]**2+turn[1]**2).sqrt()),
             max_gap=integration.bounds((D0**2+R0**2).sqrt()))
    if not ordinary:raise ValueError('one-breath classification incomplete')
    with args.out.open('x') as f:json.dump(rec,f,indent=2)
    print(json.dumps(rec))

if __name__=='__main__':main()
