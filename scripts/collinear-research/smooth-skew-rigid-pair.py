"""All positive-age self and partner arrivals on a standing antipodal fast circle."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, root


def contact_angles(beta):
    # Half the rotation angle x obeys x=beta|sin x| for the member's
    # own past, or x=beta|cos x| for the antipodal partner.
    angles=[]
    def record(sign,x):
        j=1-sign*beta**2*np.sin(2*x)/(2*x)
        angles.append((sign,x,j))
    x=brentq(lambda x:x-beta*math.cos(x),0,math.pi/2,xtol=2e-15)
    record(-1,x)
    if beta<=1:return np.array(angles)
    critical=math.acos(1/beta)
    def lobe(sign,left):
        smallest=left+critical
        if smallest>=beta:return
        def eq(t):return t-beta*math.sin(t-left)
        if eq(smallest)>=0:return
        if left>0:record(sign,brentq(eq,left,smallest,xtol=2e-15))
        record(sign,brentq(eq,smallest,left+math.pi,xtol=2e-15))
    for m in range(math.ceil(2*beta/math.pi)):
        lobe(1 if m%2==0 else -1,m*math.pi/2)
    return np.array(angles)


def rows(beta,angles,radius,travel=False):
    sign,x,j=angles.T
    radii=np.atleast_1d(radius)[:,None]
    weights=1/abs(j)*(1+(2*radii*x/beta)**2)**(-1.5)
    radial=np.sum(weights*(sign-np.cos(2*x)),axis=1)
    tangent=np.sum(weights*np.sin(2*x),axis=1)
    first=np.sum(weights*sign*2*x,axis=1) if travel else beta**2+radii[:,0]**2*radial
    return np.stack([first,tangent],axis=1)


def folds(bmax):
    if bmax<=1:return [bmax]
    cuts=[1.]
    for m in range(1,math.ceil(2*bmax/math.pi)+1):
        left=m*math.pi/2
        def f(b):return left+math.acos(1/b)-math.sqrt(b*b-1)
        if f(bmax)<=0:cuts.append(brentq(f,1.,bmax))
    return cuts+[bmax]


def known():
    beta=math.pi/(2*math.sqrt(2))
    a=contact_angles(beta)
    assert len(a)==2 and max(abs(a[:,1]-math.pi/4))<3e-14
    R=.5
    val=rows(beta,a,R)[0]
    z=1/(1+2*R*R)**1.5
    direct=np.array([beta*beta+R*R*z*(1/(1-math.pi/4)-1/(1+math.pi/4)),
                     z*(1/(1-math.pi/4)+1/(1+math.pi/4))])
    assert max(abs(val-direct))<2e-13
    axial=rows(beta,a,R,True)[0,0]
    assert abs(axial-(math.pi/2)*z*(1/(1-math.pi/4)-1/(1+math.pi/4)))<3e-13
    a=contact_angles(.5)
    assert len(a)==1 and a[0,0]==-1 and abs(a[0,1]-.5*math.cos(a[0,1]))<2e-15
    bounded=folds(12)
    for i,b in enumerate(bounded[1:-1],1):
        assert len(contact_angles(b+1e-8))-len(contact_angles(b-1e-8))==2
    print('Exact equal-age antipodal two-row census at beta=pi/(2 sqrt 2), signed radial/tangential sums and two rooted sides of each fold passed.')


def scan(bmax,nb,nr,output,travel=False):
    cuts=folds(bmax);found=[]
    R=np.geomspace(1e-5,1e4,nr)
    for low,high in zip(cuts,cuts[1:]):
        if high-low<1e-7:continue
        fractions=np.unique(np.r_[np.geomspace(1e-11,.05,max(12,nb//6)),
                                  np.linspace(.001,.999,nb),
                                  1-np.geomspace(1e-11,.05,max(12,nb//6))])
        prev=[]
        candidate=[]
        for b in low+fractions*(high-low):
            a=contact_angles(b)
            table=rows(b,a,R,travel)
            crossings=np.flatnonzero(np.signbit(table[1:,1])!=np.signbit(table[:-1,1]))
            now=[]
            for k in crossings:
                r=brentq(lambda r:rows(b,a,r,travel)[0,1],R[k],R[k+1],xtol=5e-14)
                radial=rows(b,a,r,travel)[0,0]
                now.append([b,r,radial])
                if prev:
                    old=min(prev,key=lambda v:abs(math.log(v[1]/r)))
                    if old[2]*radial<0:
                        candidate.append([(b+old[0])/2,math.log(r*old[1])/2])
            prev=now
        for guess in candidate:
            def fun(t):
                b,logr=t
                if not low<b<high or not -30<logr<30:return [1e10,1e10]
                return rows(b,contact_angles(b),math.exp(logr),travel)[0]
            ans=root(fun,guess,tol=1e-11)
            if np.max(abs(fun(ans.x)))>3e-7:continue
            b,logr=ans.x;r=math.exp(logr)
            if any(abs(b-f['beta'])<1e-8 and abs(r/f.get('scale_radius',f['R'])-1)<1e-7 for f in found):continue
            a=contact_angles(b);v=fun(ans.x)
            rec=dict(beta=float(b),R=float(r),omega=float(b/r),rad=float(v[0]),tangent=float(v[1]),
                     self_count=int(sum(a[:,0]==1)),partner_count=int(sum(a[:,0]==-1)),min_abs_J=float(min(abs(a[:,2]))))
            if travel:
                c2=1-rows(b,a,r)[0,0]/b**2
                rec.update(scale_radius=float(r),c2=float(c2),R=(float(r*math.sqrt(c2)) if c2>0 else None),
                           U=(float(math.sqrt(1-c2)) if 0<c2<1 else None))
            found.append(rec);print(json.dumps(rec),file=output,flush=True)
        print('beta interval',low,high,'solutions so far',len(found),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--controls',action='store_true');ap.add_argument('--out',type=Path)
    ap.add_argument('--bmax',type=float,default=30);ap.add_argument('--nb',type=int,default=192)
    ap.add_argument('--nr',type=int,default=97);ap.add_argument('--travel',action='store_true');args=ap.parse_args()
    if args.controls:known()
    else:
        with args.out.open('x') as f:scan(args.bmax,args.nb,args.nr,f,args.travel)
