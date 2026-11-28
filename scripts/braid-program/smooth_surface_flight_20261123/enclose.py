"""Interval inclusion for a balanced alternating ring and its symmetry-preserving radial instability."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
from search import OUT

mp.iv.dps=45
iv=mp.iv


class Jet:
    def __init__(self,val,grad):
        self.val=val
        self.grad=grad

    def constant(self,v):
        return v if isinstance(v,Jet) else Jet(v,[0]*len(self.grad))

    def __add__(self,v):
        v=self.constant(v)
        return Jet(self.val+v.val,[a+b for a,b in zip(self.grad,v.grad)])
    __radd__=__add__

    def __neg__(self):
        return Jet(-self.val,[-a for a in self.grad])

    def __sub__(self,v):
        return self+(-self.constant(v))

    def __rsub__(self,v):
        return self.constant(v)-self

    def __mul__(self,v):
        v=self.constant(v)
        return Jet(self.val*v.val,[a*v.val+self.val*b for a,b in zip(self.grad,v.grad)])
    __rmul__=__mul__

    def __rtruediv__(self,v):
        return self.constant(v)/self

    def __truediv__(self,v):
        v=self.constant(v)
        out=self.val/v.val
        return Jet(out,[(a-out*b)/v.val for a,b in zip(self.grad,v.grad)])


def sin(a):
    return Jet(iv.sin(a.val),[iv.cos(a.val)*v for v in a.grad])


def cos(a):
    return Jet(iv.cos(a.val),[-iv.sin(a.val)*v for v in a.grad])


def sqrt(a):
    y=iv.sqrt(a.val)
    return Jet(y,[v/(2*y) for v in a.grad])


def equations(x,m):
    r,b,*us=x
    radial=b*b
    tangent=0
    rows=[]
    for j,u in enumerate(us,1):
        th=(-b*u)+(2*j*iv.pi/m)
        c,s=cos(th),sin(th)
        D=1+b*s/u
        d2=1+(r*u)*(r*u)
        f=(-1)**j*r*r/(d2*sqrt(d2)*D)
        radial+=f*(1-c)
        tangent-=f*s
        rows.append(u*u-2*(1-c))
    return [radial,tangent,*rows]


def krawczyk(func,center,widths):
    n=len(center)
    cs=[iv.mpf(str(v)) for v in center]
    ds=[iv.mpf(['-'+str(v),str(v)]) for v in widths]
    xs=[v+d for v,d in zip(cs,ds)]
    def jets(vals):
        return [Jet(a,[iv.mpf(int(i==j)) for j in range(n)]) for i,a in enumerate(vals)]
    fc=func(jets(cs))
    fx=func(jets(xs))
    # The preconditioner is a numerical approximation inserted as fixed decimal points.
    C=np.linalg.inv(np.array([[float(a.mid) for a in row.grad] for row in fc]))
    B=iv.matrix([[iv.mpf(str(a)) for a in row] for row in C])
    G=iv.eye(n)-B*iv.matrix([row.grad for row in fx])
    reach=iv.matrix(cs)-B*iv.matrix([row.val for row in fc])+G*iv.matrix(ds)
    image=[reach[i] for i in range(n)]
    norm=max(float(sum(abs(G[i,j]) for j in range(n)).b) for i in range(n))
    strict=all(bool(y.a>x.a) and bool(y.b<x.b) for x,y in zip(xs,image))
    return dict(interior=strict,derivative_norm_upper=norm,
                radius_ratio=max(float(abs(y-c).b)/float(w) for y,c,w in zip(image,cs,widths))),xs


def modal(lambda_,m,xs):
    R,b,*us=xs
    w=b/R
    I=iv.eye(2)
    J=iv.matrix([[0,-1],[1,0]])
    L=lambda_*I+w*J
    M=L*L
    for j,u in enumerate(us,1):
        th=2*j*iv.pi/m-b*u
        c,s=iv.cos(th),iv.sin(th)
        Rs=iv.matrix([[c,-s],[s,c]])
        X=iv.matrix([R*c,R*s])
        V=w*J*X
        A=w*J*V
        r=iv.matrix([R,0])-X
        d=R*u
        n=r/d
        D=1-(n.T*V)[0]
        G=I+(V*n.T)/D
        d2=1+d*d
        f=(-1)**j/(d2*iv.sqrt(d2))
        H=(f/D)*(I-3*(r*r.T)/d2)*G
        H+=(f/(D*D))*r*(V.T*(I-n*n.T)*G/d-(n.T*A)[0]*n.T/D)
        W=(f/(D*D))*r*n.T
        M+=-H+iv.exp(-lambda_*d)*(H*Rs-W*Rs*L)
    return M


def bound(v):
    return [float(v.a),float(v.b)]


def certify(fam,sol,positive):
    m=fam[1]
    R=float(sol['cyl'][0][0]);b=R*sol['w']
    us=[brentq(lambda u:u-np.sqrt(2*(1-np.cos(2*np.pi*j/m-b*u))),0.,2.00001,
                xtol=1e-15,rtol=1e-15) for j in range(1,m)]
    centers=[R,b,*us];widths=[2e-10]*len(centers)
    check,xs=krawczyk(lambda x:equations(x,m),centers,widths)
    if not(check['interior'] and check['derivative_norm_upper']<1):
        raise RuntimeError([m,check])
    # Positive determinant zero by continuity between independently evaluated signs.
    a=np.floor(positive*1000)/1000
    z=np.ceil(positive*1000)/1000
    bounds=[str(a),str(z)]
    signs=[]
    for q in bounds:
        M=modal(iv.mpf(q),m,xs)
        signs.append(bound(M[0,0]*M[1,1]-M[0,1]*M[1,0]))
    M=modal(iv.mpf(bounds),m,xs)
    tangent_column=[bound(M[0,1]),bound(M[1,1])]
    opposite=(signs[0][1]<0<signs[1][0] or signs[1][1]<0<signs[0][0])
    radial=any(lo>0 or hi<0 for lo,hi in tangent_column)
    if not (opposite and radial):raise RuntimeError([m,signs,tangent_column])
    return dict(m=m,centers=centers,half_widths=widths,geometric_inclusion=check,
                lambda_interval=bounds,determinant_intervals=signs,tangent_column=tangent_column,
                has_radial_component=radial)


def controls():
    positive,_=krawczyk(lambda x:[x[0]*x[0]-2],[1.4142135623730951],[1e-7])
    negative,_=krawczyk(lambda x:[x[0]*x[0]-2],[1.415],[1e-7])
    assert positive['interior'] and positive['derivative_norm_upper']<1 and not negative['interior']
    # No rows and zero angular rate give the free 2D displacement matrix lambda² I.
    test=modal(iv.mpf('0.4'),1,[iv.mpf(1),iv.mpf(0)])
    assert 0.16-1e-14 < float(test[0,0].a) and float(test[1,1].b)<0.16+1e-14
    assert float(test[0,1].b)==0 and float(test[1,0].a)==0
    print(json.dumps(dict(controls='pass',sqrt_two=positive,wrong_box=negative)),flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['controls','certify'])
    args=p.parse_args();controls()
    if args.mode=='controls':return
    modes=[json.loads(s) for s in (OUT/'mode-search-24.jsonl').open()]
    rings={r['family'][1]:r for r in modes if r['family'][0]=='ring'}
    jobs=[]
    for s in (OUT/'family-search-14.jsonl').open():
        r=json.loads(s);f=r['family'];m=f[1]
        if f[0]!='ring' or not f[2] or m not in rings:continue
        zero=rings[m]['mode_records'][0]
        real=max(z[0] for z in zero['roots'] if abs(z[1])<1e-6)
        jobs.append((f,r['roots'][0],real))
    with ProcessPoolExecutor(max_workers=4) as ex,(OUT/'ring-certificates.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(certify,*j) for j in jobs]
        for k,f in enumerate(as_completed(fs)):
            rec=f.result();dest.write(json.dumps(rec)+'\n')
            print(k+1,len(jobs),rec['m'],rec['geometric_inclusion'],rec['lambda_interval'],flush=True)


if __name__=='__main__':
    main()
