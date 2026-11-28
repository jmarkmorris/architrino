"""Enclose free stationary points of the softened signed spatial sum and an unstable direction."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from flint import arb, acb, arb_mat, acb_mat, ctx
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from smooth_static_spectrum_20261123 import catalog, chain_scan
from smooth_static_flight_20261123 import characteristic


def orient(p,rank):
    # Choose well-separated anchors to remove rigid position/orientation symmetries.
    i,j=np.unravel_index(np.argmax(np.linalg.norm(p[:,None]-p[None,:],axis=2)),(len(p),len(p)))
    v=p-p[i]
    e=v[j]/np.linalg.norm(v[j])
    rem=v-v.dot(e)[:,None]*e
    anchors=[i,j];basis=[e]
    if rank>1:
        k=np.argmax(np.linalg.norm(rem,axis=1));f=rem[k]/np.linalg.norm(rem[k])
        basis.append(f);anchors.append(k)
        if rank==3:basis.append(np.cross(e,f))
    order=anchors+[k for k in range(len(p)) if k not in anchors]
    return (v@np.array(basis).T)[order],order


def make_geometry(P,q,d,coords,need_J):
    n=len(q); size=len(coords); ident={(i,a):k for k,(i,a) in enumerate(coords)}
    F=[arb(0) for _ in range(size)]
    J=arb_mat(size,size)
    one=arb(1)
    for i in range(n):
        for j in range(i):
            r=[P[i][a]-P[j][a] for a in range(d)]
            base=one+sum((v*v for v in r),arb(0))
            w=int(q[i]*q[j])/(base*base.sqrt())
            for a in range(d):
                for m,sgn in [(i,1),(j,-1)]:
                    k=ident.get((m,a))
                    if k is None:continue
                    F[k]+=sgn*w*r[a]
                    if need_J:
                        for b in range(d):
                            h=sgn*w*(int(a==b)-3*r[a]*r[b]/base)
                            for l,tau in [(i,1),(j,-1)]:
                                k2=ident.get((l,b))
                                if k2 is not None:J[k,k2]=J[k,k2]+tau*h
    return arb_mat([[v] for v in F]),J


def enclose_point(hit):
    d=hit['rank']
    p,order=orient(np.array(hit['points']),d)
    q=np.array(hit['charges'])[order].astype(int)
    coords=[(i,a) for i in range(len(q)) for a in range(d) if i>a]
    center=[arb(float(p[i,a])) for i,a in coords]
    vec=arb_mat([[x] for x in center]);N=len(coords)
    def restore(v):
        points=[[arb(0) for _ in range(d)] for _ in q]
        for (i,a),x in zip(coords,v):points[i][a]=x
        return points
    pc=restore(center)
    f,j=make_geometry(pc,q,d,coords,True)
    C=j.mid().inv().mid();eye=arb_mat(np.eye(N,dtype=int).tolist())
    for radius in ['1e-9','1e-10','1e-8','1e-7']:
        diff=[arb(0,radius) for x in center]
        P=restore([x+r for x,r in zip(center,diff)])
        _,jb=make_geometry(P,q,d,coords,True)
        H=eye-C*jb
        update=-C*f+H*arb_mat([[v] for v in diff])
        contraction=max(float(sum((abs(H[i,j]) for j in range(N)),arb(0)).abs_upper()) for i in range(N))
        ratio=max(float(abs(v).abs_upper())/float(radius) for v in update.entries())
        if ratio<1 and contraction<1:
            tight=restore([x+y for x,y in zip(center,update.entries())])
            return tight,q,ratio,contraction
    raise ArithmeticError('no stationary inclusion')


def rayleigh(P,q):
    points=np.array([[float(v.mid()) for v in row]+[0.]*(3-len(row)) for row in P])
    eig,vec=np.linalg.eigh(-characteristic(points,q,0.))
    if eig[-1]<1e-7:return None
    v=vec[:,-1].reshape(-1,3)
    lower=arb(0)
    for i in range(len(q)):
        for j in range(i):
            r=[a-b for a,b in zip(P[i],P[j])]
            base=1+sum(x*x for x in r)
            # Treat every binary64 basis vector component as an exact dyadic.
            dv=[arb(float(v[i,k]))-arb(float(v[j,k])) for k in range(3)]
            inner=sum(a*b for a,b in zip(r,dv))
            lower+=int(q[i]*q[j])/(base*base.sqrt())*(sum(a*a for a in dv)-3*inner*inner/base)
    if not lower>0:raise ArithmeticError('sign unresolved')
    return float(lower.lower())


def chain_mode(P,q,z):
    n=len(q)
    def both(la):
        M=acb_mat(n,n);G=acb_mat(n,n)
        for i in range(n):
            M[i,i]=la*la;G[i,i]=2*la
            for j in range(n):
                if i==j:continue
                R=abs(P[i][0]-P[j][0])
                base=1+R*R
                w=int(q[i]*q[j])/(base*base.sqrt())
                h=w*(1-3*R*R/base)
                g=w*R
                ex=(-la*R).exp()
                k=(h-la*g)*ex
                M[i,j]=k; M[i,i]-=h;G[i,j]=-R*k-g*ex
        det=M.det();der=acb(0)
        for j in range(n):
            C=acb_mat(M)
            for i in range(n):C[i,j]=G[i,j]
            der+=C.det()
        return det,der
    center=acb(arb(z.real),arb(z.imag))
    val,der=both(center);inv=(1/der).mid()
    for rad in ('1e-8','1e-7','1e-6'):
        B=acb(arb(0,rad),arb(0,rad))
        _,wide_der=both(center+B)
        delta=-inv*val+(1-inv*wide_der)*B
        if B.contains_interior(delta):
            return [float(center.real.mid()),float(center.imag.mid()),float(rad)]
    raise ArithmeticError('no spectral inclusion')


def solve(hit):
    ctx.prec=144
    try:
        P,q,ratio,contraction=enclose_point(hit)
        lower=rayleigh(P,q)
        mode=None
        if lower is None:
            options=chain_scan(hit)['roots']['axial']
            if not options:raise ArithmeticError('no point eigenvalue in search')
            for x,y,_ in sorted(options,reverse=True):
                try:
                    mode=chain_mode(P,q,complex(x,y))
                    break
                except ArithmeticError:
                    continue
            if mode is None:raise ArithmeticError('no spectral inclusion on any point root')
        return dict(seed=hit['seed'],n=len(q),rank=hit['rank'],static_inclusion_ratio=ratio,
                    static_contraction=contraction,rayleigh_lower=lower,axial_growth_box=mode)
    except (ArithmeticError,ZeroDivisionError,ValueError) as err:
        return dict(seed=hit['seed'],n=len(hit['charges']),rank=hit['rank'],error=str(err))


def controls():
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    triple=dict(seed=-1,rank=1,charges=[1,-1,1],points=[[-r,0,0],[0,0,0],[r,0,0]],residual=0)
    out=solve(triple)
    assert 'error' not in out and abs(out['axial_growth_box'][0]-.2425568944)<1e-8,out
    # Trial of unstable static Jacobian on a symmetric ring plus central opposite charge:
    # no equilibrium assumption needed to check the quadratic-form evaluator itself.
    P=[[arb(-1)],[arb(1)]];q=np.array([1,1])
    val=rayleigh(P,q)
    assert abs(val-2/(5*np.sqrt(5)))<2e-14,val
    print('Exact triple and its independent analytic parity-root inclusion, and known radial/transverse quadratic form passed',flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--survey',type=Path,nargs='+')
    p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=4)
    a=p.parse_args()
    if a.controls:controls();return
    _,hits=catalog(a.survey)
    with a.out.open('x') as stream,ProcessPoolExecutor(max_workers=a.workers) as pool:
        for rec in pool.map(solve,hits):
            print(json.dumps(rec,separators=(',',':')),file=stream,flush=True)
    print(f'Processed {len(hits)} fitted signatures',flush=True)

if __name__=='__main__':main()
