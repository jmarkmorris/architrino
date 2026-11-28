"""A sign change of the exact transverse Schur determinant gives a growing Floquet mode."""
import argparse
import json
import numpy as np
from flint import arb,acb,acb_mat

from chain_wave_certificate import R,Z,OUT,ctx,coeff,bounds,trig,get_wave,top


def table(c,w,Q):
    C=coeff(c);m=len(C);smax=bounds(C,w,R(0))[1]
    theta=[2*arb.pi()*q/Q for q in range(Q)];P=[Z(0,t).exp() for t in theta]
    pos={0:[R(0)]*Q}
    for j,row in enumerate(C,1):
        pos[j]=[trig(row,z) for z in P];pos[-j]=[-v for v in pos[j]]
    numeric=np.array(c,float);f=np.column_stack((numeric[:,0],numeric[:,1::2]-1j*numeric[:,2::2]))
    ft=np.arange(Q)*2*np.pi/Q;wf=float(w.mid());ret=[]
    for i in range(m+1):
        xi=np.zeros(Q) if i==0 else np.polynomial.polynomial.polyval(np.exp(1j*ft),f[i-1]).real
        for j in range(-m,m+1):
            if i==j:continue
            n=1 if i>j else -1
            s=1 if j>0 else -1
            d=np.zeros(Q)
            if j:
                for _ in range(28):
                    xj=np.polynomial.polynomial.polyval(np.exp(1j*(ft-wf*d)),f[abs(j)-1]).real
                    d=n*(xi-s*xj)
            tau=[];em=[];H=[];W=[];T=[]
            for q,th in enumerate(theta):
                x=pos[i][q]
                if j:
                    d0=R(float(d[q]));row=C[abs(j)-1]
                    e0=Z(0,th-w*d0).exp()
                    gap=d0-n*(x-s*trig(row,e0))
                    D0=1-n*w*s*trig(row,e0,1)
                    d0=(d0-gap/D0).mid()
                    e0=Z(0,th-w*d0).exp()
                    defect=abs(d0-n*(x-s*trig(row,e0)))/(1-smax)
                    tv=d0+R(0,defect.abs_upper())
                    e=Z(0,th-w*tv).exp()
                    u=s*trig(row,e,1);upp=s*trig(row,e,2)
                else:
                    tv=n*x;e=Z(0,th-w*tv).exp();u=upp=R(0)
                D=1-n*w*u;dd=1+tv*tv;rho=(-1 if (i+j)%2 else 1)/(dd*dd.sqrt())
                T.append(rho/D);W.append(rho*tv/D**2)
                H.append(rho*((1-3*tv*tv/dd)/D**2-n*tv*w*w*upp/D**3))
                tau.append(tv);em.append(e)
            ret.append((i,j,tau,em,H,W,T))
    return P,ret


def projection(values,Q,K,alias,tail):
    f=Z.dft(values);pad=Z(R(0,alias.abs_upper()),R(0,alias.abs_upper()))
    lo=[f[k%Q]/Q+pad for k in range(-K,K+1)]
    hi=tail
    for j in range(K+1,Q-K):
        if j!=Q//2:hi+=(abs(f[j])/Q+alias)**2
    return lo,hi


def endpoint(P,ret,w,lam,K,alias,tail,t,dbase):
    d=3;n=2*K+1;N=d*n;Q=len(P);mat=acb_mat(N,N);hs=R(0)
    for i in range(d):
        rs=[r for r in ret if r[0]==i]
        local=[sum(a) for a in zip(*(r[6] for r in rs))]
        for p in range(d):
            edges=[(j,E,T,[(-lam*dt).exp() for dt in tau]) for _,j,tau,E,H,W,T in rs if abs(j)==p]
            for k in range(-K,K+1):
                vals=[-v*e**k if i==p else Z(0) for v,e in zip(local,P)]
                for j,E,T,F in edges:
                    vals=[v+h*f*e**k for v,h,f,e in zip(vals,T,F,E)]
                z=lam+Z(0,k*w);low,energy=projection([v/(z*z) for v in vals],Q,K,alias,tail)
                col=p*n+k+K
                for j,v in enumerate(low):
                    row=i*n+j;mat[row,col]=v+(row==col)
                hs+=energy
    s=hs.sqrt()
    B=mat.inv()
    b=sum(abs(B[i,j])**2 for i in range(N) for j in range(N)).sqrt()
    delta=dbase+(t+dbase)*(s+dbase)/(1-t-dbase)
    det=mat.det()
    assert det.imag.contains(0)
    if det.real>0:sign=1
    elif det.real<0:sign=-1
    else:raise ArithmeticError('finite determinant sign unresolved')
    return dict(rate=str(lam.mid()),sign=sign,inverse_upper=top(b),low_to_high_upper=top(s),
                schur_difference_upper=top(delta),sign_preservation_upper=top(b*delta)),b*delta


def certified(rec,K,Q,lo,hi):
    w=R(rec['w']);c=rec['c'];r=R('1.34e-11');delta=6000*r
    assert R('.30')<=lo<hi<=R('.55') and w>1 and w<R('1.02')
    C=coeff(c);sup=bounds(C,w,R('.2'));real=bounds(C,w,R(0))
    q=real[1];comp=((1+q)/(1-q)).sqrt();t=R(3).sqrt()*4*(1+comp)/((1-q)*(w*(K+1))**2)
    strip=R('.08');beta=R('.2');dmax=2*sup[0]
    di=(strip+beta)/w
    f=(1-di*di)**(-R(3)/2)/(1-sup[1])
    M=4*f*(1+(hi*dmax).exp())* (K*beta).exp()/lo**2
    assert strip*(1+sup[1])+beta*sup[1]<beta and di<1
    alias=2*M*(-strip*Q/2).exp()/(1-(-strip*Q).exp())
    tail=2*M*M*(-strip*Q).exp()/(1-(-2*strip).exp())
    P,ret=table(c,w,Q)
    a,ba=endpoint(P,ret,w,lo,K,alias,tail,t,delta)
    b,bb=endpoint(P,ret,w,hi,K,alias,tail,t,delta)
    valid=ba<1 and bb<1 and a['sign']!=b['sign'] and t+delta<1
    return dict(certified=bool(valid),degree=K,grid=Q,real_rate_interval=[float(lo.lower()),float(hi.upper())],
                actual_base_operator_difference=top(delta),high_input_upper=top(t),strip_bound=top(M),
                per_coefficient_alias_upper=top(alias),endpoints=[a,b])


def controls():
    # Independent constant-geometry control for centre and off-centre emitters.
    d=R('.5');w=R('1.1');Q=14;P,ret=table([['.5','0','0']],w,Q)
    err=0.
    for i,j,delay,E,H,W,T in ret:
        known=abs(i-j)*d;dd=1+known*known
        g=(-1 if (i+j)%2 else 1)/(dd*dd.sqrt())
        for a,b in zip(delay,T):
            assert a.overlaps(known) and b.overlaps(g)
            err=max(err,top(abs(a-known)),top(abs(b-g)))
    # The exact constant, cosine and sine coefficients give the full tail energy.
    Q=32;P=[Z(0,2*arb.pi()*q/Q).exp() for q in range(Q)]
    vals=[7+3*z+2*z**5 for z in P]
    lo,hi=projection(vals,Q,2,R(0),R(0))
    assert lo[2].contains(7) and lo[3].contains(3) and hi.contains(4)
    print(json.dumps(dict(controls='pass',static_table_max_error=err,known_high_energy=4)),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['controls','certify']);ap.add_argument('--degree',type=int,default=16)
    ap.add_argument('--grid',type=int,default=1536);ap.add_argument('--lo',default='.40');ap.add_argument('--hi',default='.46');args=ap.parse_args()
    controls()
    if args.mode=='certify':
        r=certified(get_wave(),args.degree,args.grid,R(args.lo),R(args.hi));print(json.dumps(r),flush=True)
        (OUT/f'chain-wave-transverse-certificate-{args.degree}-{args.lo}-{args.hi}.json').write_text(json.dumps(r,indent=2)+'\n')
        assert r['certified']
