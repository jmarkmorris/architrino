"""Research-only search at K=c_f=ell=1. No projection or support acceleration."""
import argparse
import ctypes
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / '.local-data/smooth-reception-flight-2026-11-23/surfaces'
CIRCLE = 2 * np.pi
LIB = ctypes.CDLL(str(OUT / 'rigid.dylib'))
PTR = np.ctypeslib.ndpointer(dtype=np.float64, flags='C_CONTIGUOUS')
LIB.field.argtypes = [ctypes.c_int, PTR, PTR, ctypes.c_double, ctypes.c_double, PTR, PTR]
LIB.field.restype = ctypes.c_int


def field(cyl, signs, w, core=1.):
    cyl = np.ascontiguousarray(cyl, dtype=float)
    signs = np.ascontiguousarray(signs, dtype=float)
    a = np.zeros_like(cyl)
    diag = np.zeros(4)
    ret = LIB.field(len(cyl), cyl, signs, w, core, a, diag)
    if ret:
        raise ValueError(f'field rejected with {ret}')
    return a, diag


def controls():
    r, b, theta = 1.7, 0.62, np.pi/2
    t = np.sqrt(2)*r
    cyl = [[r,0.,.25],[r,theta+b*t/r,.25]]
    acc, diag = field(cyl, [1,-1],b/r)
    expected = -np.array([r,-r,0.])/((1+t*t)**1.5*(1+b/np.sqrt(2)))
    err = np.max(np.abs(acc[0]-expected))
    assert err < 1e-14 and diag[1] < 1e-13 and diag[2]==2
    rest = field([[1.,0,0],[0,0,0]],[1,-1],0)[0]
    assert np.max(np.abs(rest[:,0]-[-2**-1.5,2**-1.5])) < 1e-15
    print(json.dumps(dict(controls='pass',moving_constructed_retarded_row_error=err,
                          stationary_pair_error=float(abs(rest[0,0]+2**-1.5)))),flush=True)


def geometry(fam, pars):
    """A ring, two rims of equal radius at +/-h, or an equatorial ring plus poles."""
    kind,m,altern,relative,stagger=fam
    R,b=map(np.exp,pars[:2])
    w=b/R
    angle=np.arange(m)*CIRCLE/m
    q=(-1.)**np.arange(m) if altern else np.ones(m)
    h=R*np.exp(pars[2]) if len(pars)>2 else 0.
    cyl=np.column_stack([np.full(m,R),angle,np.full(m,h if kind=='rims' else 0.)])
    if kind=='rims':
        other=cyl.copy()
        other[:,1]+=stagger*np.pi/m
        other[:,2]*=-1
        cyl=np.vstack([cyl,other])
        q=np.concatenate([q,relative*q])
    elif kind=='poles':
        cyl=np.vstack([cyl,[0,0,h],[0,0,-h]])
        q=np.concatenate([q,[relative,relative]])
    return cyl,q,w


def residual(fam, pars, full=False):
    cyl,q,w=geometry(fam,pars)
    a,diag=field(cyl,q,w)
    defect=a.copy()
    defect[:,0]+=w*w*cyl[:,0]
    # Scale by required centripetal acceleration to reject vanishing absolute residuals.
    scale=w*w*cyl[0,0]
    if full:
        return defect/scale
    kind,m,altern,relative,stagger=fam
    if kind=='ring':
        sel=defect[0,:2]
    elif kind=='poles':
        sel=np.r_[defect[0,:2],defect[m,2]]
    else:
        sel=np.r_[defect[0,:],defect[m,:]] if altern and stagger else defect[0,:]
    return sel/scale


def families():
    for m in [2,3,4,5,6,8,10,12,16,20,24,32]:
        for alt in [False,True] if m%2==0 else [False]:
            yield ('ring',m,alt,1,0)
            if m>16:
                continue
            for cross in [-1,1]:
                for stag in [0,1]:
                    yield ('rims',m,alt,cross,stag)
            if not alt:
                yield ('poles',m,False,-1,0)


def one_family(task):
    family,nseeds,seed=task
    rng=np.random.default_rng(seed)
    dim=2 if family[0]=='ring' else 3
    lmin=np.log([.025,.012,.035][:dim])
    lmax=np.log([80.,.985,9.][:dim])
    roots={}
    best=None
    for _ in range(nseeds):
        px=rng.uniform(lmin,lmax)
        sol=least_squares(lambda p:residual(family,p),px,bounds=(lmin,lmax),
                          ftol=1e-12,xtol=1e-12,gtol=2e-12,max_nfev=220)
        per_row=residual(family,sol.x,True)
        defect=float(np.max(np.linalg.norm(per_row,axis=1)))
        if best is None or defect<best['defect']:
            best=dict(pars=sol.x.tolist(),defect=defect)
        if defect>1e-8 or min(np.r_[sol.x-lmin,lmax-sol.x])<1e-5:
            continue
        cyl,q,w=geometry(family,sol.x)
        a,diag=field(cyl,q,w)
        roots[tuple(np.round(sol.x,6))]=dict(pars=sol.x.tolist(),w=w,cyl=cyl.tolist(),
               signs=q.tolist(),defect=defect,field_rows=a.tolist(),diagnostics=diag.tolist())
    return dict(family=family,seeds=nseeds,seed=seed,best=best,roots=list(roots.values()))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['controls','search'])
    parser.add_argument('--seeds',type=int,default=18)
    parser.add_argument('--workers',type=int,default=6)
    parser.add_argument('--resume',action='store_true')
    args=parser.parse_args()
    controls()
    if args.mode=='controls':
        return
    jobs=[(fam,args.seeds,61123+71*i) for i,fam in enumerate(families())]
    path=OUT / f'family-search-{args.seeds}.jsonl'
    if args.resume and path.exists():
        seen={tuple(json.loads(line)['family']) for line in path.open()}
        jobs=[j for j in jobs if j[0] not in seen]
    with ProcessPoolExecutor(max_workers=args.workers) as ex,path.open('a' if args.resume else 'w',buffering=1) as out:
        for i,rec in enumerate(ex.map(one_family,jobs,chunksize=1)):
            out.write(json.dumps(rec)+'\n')
            print(i+1,len(jobs),rec['family'],len(rec['roots']),flush=True)


if __name__=='__main__':
    main()
