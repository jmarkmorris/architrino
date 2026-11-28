"""Concentric rims and three-dimensional latitude rings, freely rotating at a common rate."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from scipy.optimize import least_squares
from search import OUT, CIRCLE, field, controls as field_controls


def geometry(family,p):
    kind,m,alt,second,twist,stagger=family
    R,b,ratio=np.exp(p[:3]);R2=R*ratio;w=b/max(R,R2)
    phase=p[3]
    h1=R*np.exp(p[5]) if kind=='four' else 0.
    h2=R*np.exp(p[4]) if kind!='nested' else 0.
    angle=np.arange(m)*CIRCLE/m; basic=(-1.)**np.arange(m) if alt else np.ones(m)
    rings=[(R,0,h1,1)]
    if kind=='four':
        rings.append((R,stagger*np.pi/m,-h1,twist))
    rings.append((R2,phase,h2,second))
    if kind!='nested':
        rings.append((R2,phase+stagger*np.pi/m,-h2,second*twist))
    c=np.vstack([np.column_stack([np.full(m,r),angle+a,np.full(m,z)]) for r,a,z,q in rings])
    q=np.concatenate([s*basic for r,a,z,s in rings])
    return c,q,w


def residual(family,p,full=False):
    kind,m,*_=family
    c,q,w=geometry(family,p)
    a,diag=field(c,q,w)
    d=a.copy();d[:,0]+=w*w*c[:,0]
    d/=w*w*np.max(c[:,0])
    if full:return d
    if kind=='nested':return d[[0,m],:2].flatten()
    if kind=='tri':return np.r_[d[0,:2],d[m]]
    return d[[0,2*m]].flatten()


def shapes(c):
    # Probe whether every ring (r,z) point lies on a common surface centred at z=0.
    # The free fit has only the named surface dimensions, fixed ahead of release.
    rr,zz=c[:,0],abs(c[:,2]);rmax=max(rr)
    s2=rr*rr+zz*zz
    out={}
    if np.ptp(s2)<1e-8*rmax**2:out['sphere']=float(np.sqrt(np.mean(s2)))
    if np.ptp(zz)>1e-8*rmax and np.ptp(rr)>1e-8*rmax:
        B=np.column_stack([rr*rr,zz*zz])
        coeff=np.linalg.lstsq(B,np.ones(len(c)),rcond=None)[0]
        if min(coeff)>0 and coeff[1]>coeff[0] and max(abs(B@coeff-1))<1e-8:
            out['oblate']=(1/np.sqrt(coeff)).tolist()
    if np.ptp(rr)>1e-8*rmax:
        B=np.column_stack([2*rr,np.ones(len(c))])
        major,inter=np.linalg.lstsq(B,s2,rcond=None)[0]
        t2=major*major+inter
        if t2>0 and major>np.sqrt(t2) and max(abs(s2-B@[major,inter]))<1e-8*rmax*rmax:
            out['torus']=[major,np.sqrt(t2)]
    return out


def families():
    for m in [2,3,4,5,6,8,10,12]:
        for alt in [False,True] if m%2==0 else [False]:
            for second in [-1,1]:
                if not alt and second>0:
                    # A mirror sign flip still supplies the opposite polarity.
                    yield ('four',m,alt,second,-1,0)
                    yield ('four',m,alt,second,-1,1)
                    continue
                yield ('nested',m,alt,second,1,0)
                yield ('tri',m,alt,second,1,0)
                for twist in [-1,1]:
                    yield ('four',m,alt,second,twist,0)
                    if not alt:
                        yield ('four',m,alt,second,twist,1)


def solve(family,seeds,seed):
    rng=np.random.default_rng(seed);kind,m,*_=family
    dim={'nested':4,'tri':5,'four':6}[kind]
    lo=np.array([np.log(.16),np.log(.055),np.log(.16),-4*np.pi/m,np.log(.055),np.log(.055)])[:dim]
    hi=np.array([np.log(14.),np.log(.965),np.log(4.),4*np.pi/m,np.log(2.5),np.log(2.5)])[:dim]
    roots={};unresolved=0;near=0
    for _ in range(seeds):
        p=rng.uniform(lo,hi)
        try:
            sol=least_squares(lambda v:residual(family,v),p,bounds=(lo,hi),
                      ftol=2e-12,xtol=2e-12,gtol=2e-12,max_nfev=140)
        except ValueError:
            unresolved+=1
            continue
        if np.max(abs(sol.fun))>3e-8:continue
        d=residual(family,sol.x,True)
        if np.max(np.linalg.norm(d,axis=1))>1e-8:continue
        c,q,w=geometry(family,sol.x)
        a,diag=field(c,q,w)
        singular=np.linalg.svd(sol.jac,compute_uv=False)
        if singular[-1]<5e-6 or diag[3]<.035*max(c[:,0]) or min(np.r_[sol.x-lo,hi-sol.x])<1e-5:
            near+=1;continue
        # Signed and phase-invariant geometric fingerprint, plus rotation rate.
        xyz=np.column_stack([c[:,0]*np.cos(c[:,1]),c[:,0]*np.sin(c[:,1]),c[:,2]])
        separations=np.linalg.norm(xyz[:,None]-xyz[None,:],axis=2)
        key=(round(w,5),tuple(np.round(np.sort((q[:,None]*q[None,:]*separations)[np.triu_indices(len(q),1)]),4)))
        record=dict(pars=sol.x.tolist(),w=w,cyl=c.tolist(),signs=q.tolist(),field_rows=a.tolist(),
                    diagnostics=diag.tolist(),defect=float(np.max(np.linalg.norm(d,axis=1))),
                    jac_condition=float(singular[0]/singular[-1]),jac_min=float(singular[-1]),shapes=shapes(c))
        if key not in roots or record['defect']<roots[key]['defect']:roots[key]=record
    return dict(family=family,seeds=seeds,seed=seed,unresolved=unresolved,near_singular=near,roots=list(roots.values()))


def controls():
    field_controls()
    # Prescribed lower and upper latitude plus equator for radii 5 and 3 and height 2.4.
    # Their circumscribed oblate spheroid has polar radius 3; the torus has R0=2.56.
    c=np.array([[5.,0.,0.],[3.,0.,2.4],[3.,np.pi,-2.4]])
    s=shapes(c)
    assert np.max(abs(np.array(s['oblate'])-[5.,3.]))<2e-13
    assert np.max(abs(np.array(s['torus'])-[2.56,2.44]))<2e-13
    # Four uniform alternating-sign rims reflect with polarity reversal; geometry fixes
    # the entire equations at the two representatives, including lower axial sign.
    f=('four',3,False,-1,-1,1);p=np.array([.4,-.7,-.2,.31,-.3,-.8])
    d=residual(f,p,True)
    assert np.max(abs(d[0]-d[3]*[1,1,-1]))<2e-12 and np.max(abs(d[6]-d[9]*[1,1,-1]))<2e-12
    print(json.dumps(dict(controls='pass',constructed_oblate=s['oblate'],constructed_torus=s['torus'])),flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['controls','search'])
    p.add_argument('--workers',type=int,default=7)
    p.add_argument('--seeds',type=int,default=48)
    p.add_argument('--batch',type=int,default=0)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    jobs=[(f,args.seeds,111789+1999*args.batch+31*k) for k,f in enumerate(families())]
    out=OUT/f'multiple-{args.batch}-{args.seeds}.jsonl'
    with ProcessPoolExecutor(max_workers=args.workers) as ex,out.open('w',buffering=1) as dest:
        futures=[ex.submit(solve,*j) for j in jobs]
        for i,fut in enumerate(as_completed(futures)):
            rec=fut.result();dest.write(json.dumps(rec)+'\n')
            print(i+1,len(jobs),rec['family'],len(rec['roots']),flush=True)


if __name__=='__main__':
    main()
