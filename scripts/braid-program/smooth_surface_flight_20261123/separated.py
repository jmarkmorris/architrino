"""Solve the four-member two-circle equations outside the comparable-height/radius regime."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import mpmath as mp
import numpy as np
from search import OUT
mp.mp.dps=70


def row(a,w,L,phi):
    # The uniformly subwake source has one positive delayed root. The separate
    # cross-ring phase-zero row has L>0. The same-ring partner has phi=pi.
    t=mp.sqrt(L*L+4*a*a*mp.sin(phi/2)**2)
    for _ in range(30):
        angle=phi-w*t
        d=mp.sqrt(L*L+4*a*a*mp.sin(angle/2)**2)
        D=1+w*a*a*mp.sin(angle)/d
        delta=(t-d)/D
        t-=delta
        if abs(delta)<mp.mpf('1e-58')*(1+abs(t)):break
    theta=phi-w*t
    D=1+w*a*a*mp.sin(theta)/t
    f=1/((1+t*t)**mp.mpf('1.5')*D)
    return (1-mp.cos(theta))*f, -mp.sin(theta)*f, f,t,D


def residual(a,w,L,s):
    local=row(a,w,0,mp.pi)
    near=row(a,w,L,0);far=row(a,w,L,mp.pi)
    r=w*w-local[0]+s*(near[0]-far[0])
    u=-local[1]+s*(near[1]-far[1])
    z=s*(near[2]-far[2])*(1+L*L)**mp.mpf('1.5')/(a*a)
    return r,u,z,[local,near,far]


def controls():
    a=mp.mpf('1.7');b=mp.mpf('.62');w=b/a
    rr,tt,f,t,D=row(a,w,0,mp.pi/2+b*mp.sqrt(2))
    expected=1/((1+2*a*a)**mp.mpf('1.5')*(1+b/mp.sqrt(2)))
    err=max(abs(t-mp.sqrt(2)*a),abs(f-expected),abs(rr-expected),abs(tt+expected))
    assert err<mp.mpf('1e-58')
    # The axial source difference divided by a² has this independently expanded limit.
    a=mp.mpf('1e-9');w=mp.mpf('1.38');L=mp.mpf('2.25')
    val=residual(a,w,L,1)[2]
    prediction=6*mp.cos(w*L)/(1+L*L)+2*w*mp.sin(w*L)/L
    error=abs(val-prediction)
    assert error<mp.mpf('1e-17')
    print(json.dumps(dict(controls='pass',constructed_row_error=str(err),
                          limiting_cross_axis_error=str(error))),flush=True)


def solve(n):
    s=(-1)**n
    w0=mp.sqrt(2)
    L0=(n*mp.pi-mp.mpf('.13'))/w0
    w,L=mp.findroot(lambda w,L:(w*w-2-2*s*mp.cos(w*L)/(1+L*L)**mp.mpf('1.5'),
              3*L*mp.cos(w*L)/(1+L*L)+w*mp.sin(w*L)),(w0,L0),tol=mp.mpf('1e-55'))
    a0=-s*mp.sin(w*L)/(w*(1+L*L)**mp.mpf('1.5'))
    if a0<=0:raise RuntimeError('limiting branch has nonpositive radius')
    def fx(loga,w,L):
        a=mp.exp(loga)
        r,t,z,_=residual(a,w,L,s)
        return r,t/a0,z
    loga,w,L=mp.findroot(fx,(mp.log(a0),w,L),tol=mp.mpf('1e-52'),maxsteps=40)
    a=mp.exp(loga);b=w*a;r,t,z,rows=residual(a,w,L,s)
    assert a>0 and L>0 and 0<b<1 and max(abs(r),abs(t/a0),abs(z))<mp.mpf('1e-45')
    # Cylindrical order: upper positive, upper negative, lower s, lower -s.
    cf=[[float(a),0.,float(L/2)],[float(a),np.pi,float(L/2)],
        [float(a),0.,-float(L/2)],[float(a),np.pi,-float(L/2)]]
    return dict(n=n,sign=s,radius=mp.nstr(a,56),separation=mp.nstr(L,56),omega=mp.nstr(w,56),beta=mp.nstr(b,56),
                raw_diagnostics=[mp.nstr(r,10),mp.nstr(t,10),mp.nstr(z,10)],
                delays=[mp.nstr(v[3],56) for v in rows],Dmin=mp.nstr(min(v[4] for v in rows),56),
                cyl=cf,signs=[1.,-1.,float(s),-float(s)],ratio_to_large_L_asymptote=float(a*L**4/(mp.mpf(3)/2)))


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','search'])
    p.add_argument('--orders',type=int,default=32);p.add_argument('--workers',type=int,default=6)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'separated-{args.orders}.jsonl').open('w',buffering=1) as out:
        fs=[ex.submit(solve,n) for n in range(1,args.orders+1)]
        for j,f in enumerate(as_completed(fs)):
            r=f.result();out.write(json.dumps(r)+'\n')
            print(j+1,args.orders,r['n'],r['radius'][:14],r['separation'][:14],flush=True)


if __name__=='__main__':main()
