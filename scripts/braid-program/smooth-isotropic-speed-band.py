"""Independent speed magnitudes and directions in the permanent two-ray launch sector."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import leggauss

LO,HI=2.5,3.5
WIDTH=HI-LO
GAPS=[.0625,.125,.25,.5,1.,2.,4.,8.,16.,32.,64.]
def allowed(R,U,x):
    # x=sqrt(U² mu²-(U²-1)), in [0,1]. Stable squared escape speed L².
    A=U**2-1
    t=np.sqrt(A+x*x);ds=R/(t+x);dl=R*(t+x)/A
    gs=np.sqrt(1+ds*ds);gl=np.sqrt(1+dl*dl)
    return 8*R**2*t*x/(A*A*gs*gl*(gs+gl))

def integrated(U,L):
    vmin=np.maximum(LO,U-L);vmax=np.minimum(HI,U+L)
    delta=vmax-vmin
    integral=(L**2-U**2)*np.log1p(delta/vmin)+delta*(2*U-(vmax+vmin)/2)
    return integral/(4*U*WIDTH)

def fraction(R,order=96):
    x,w=leggauss(order);x=(x+1)/2;w=w/2
    U=(LO+WIDTH*x)[:,None]
    t=np.sqrt(U**2-1+x*x)
    L=np.sqrt(allowed(R,U,x))
    ans=integrated(U,L)*x/(U*t)
    return np.sum(w[:,None]*w*ans)

def independent(R):
    # Directly integrate the angle of relative velocity over each of the two speeds.
    def geom(U):
        A=U*U-1
        def integrand(x):
            t=np.sqrt(A+x*x);ds=R/(t+x);dl=R*(t+x)/A
            V=1/np.hypot(1,dl)-1/np.hypot(1,ds)
            l=np.sqrt(max(0.,-2*V))
            u1=max(LO,U-l);u2=min(HI,U+l)
            return quad(lambda v:max(-2*V-(U-v)**2,0.)/(4*U*v),u1,u2,epsabs=1e-13)[0]*x/(U*t*WIDTH)
        return quad(integrand,0,1,epsabs=8e-10)[0]/WIDTH
    return quad(geom,LO,HI,epsabs=1e-9)[0]

def controls():
    for U in (2.6,3.,3.4):
        for L in (.001,.15,.65):
            q=quad(lambda v:(L*L-(U-v)**2)/(4*U*v*WIDTH),max(LO,U-L),min(HI,U+L),epsabs=1e-15)[0]
            assert abs(q-integrated(U,L))<1e-15
    R=2;U=3;x=.6;t=np.sqrt(U*U-1+x*x)
    direct=2*(1/np.hypot(1,R/(t+x))-1/np.hypot(1,R*(t+x)/(U*U-1)))
    assert abs(direct-allowed(R,U,x))<1e-15
    assert abs(fraction(2)-independent(2))<4e-9
    print('Exact speed-window integral, rationalized two-age potential and independent nested solid-angle quadrature passed.')

def survey(count,seed):
    rng=np.random.default_rng(seed);counts=np.zeros(len(GAPS),dtype=np.int64)
    for begin in range(0,count,262144):
        n=min(262144,count-begin)
        W=rng.normal(size=(2,n,3));W*=rng.uniform(LO,HI,(2,n,1))/np.linalg.norm(W,axis=2)[:,:,None]
        v1,v2=W
        diff2=np.sum((v1-v2)**2,axis=1)
        for v,sign in ((v1,-1),(v2,1)):
            U=np.linalg.norm(v,axis=1);x2=v[:,0]**2-(U*U-1)
            idx=(sign*v[:,0]>0)&(x2>0)
            x=np.sqrt(x2[idx]);u=U[idx];vv=diff2[idx]
            for i,R in enumerate(GAPS):counts[i]+=np.count_nonzero(vv<allowed(R,u,x))
    probs=[float(fraction(R,144)) for R in GAPS]
    best=minimize_scalar(lambda r:-fraction(r,96),bounds=(.2,12),method='bounded')
    return dict(count=count,seed=seed,speed_band=[LO,HI],gaps=GAPS,counts=counts.tolist(),probabilities=probs,
                largest_quadrature_change=float(max(abs(p-fraction(R,96)) for p,R in zip(probs,GAPS))),
                apparent_peak=[best.x,-best.fun])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--count',type=int,default=67108864);p.add_argument('--seed',type=int,default=3178026);p.add_argument('--out',type=Path);args=p.parse_args()
    if args.controls:controls()
    else:
        result=survey(args.count,args.seed);args.out.write_text(json.dumps(result,indent=2)+'\n');print(result)
