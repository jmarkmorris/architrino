"""Computer-assisted inverse and defect for a periodic standing five-member solution.

The accompanying derivation specifies the Hilbert norm, analytic strip,
Newton ball, and nonlinear derivative bound. All certificate inequalities
and table enclosures use Arb at 104 bits. Binary64 is a root proposal only.
"""
import argparse
import json
from pathlib import Path
from functools import reduce

import numpy as np
from flint import arb,acb,acb_mat,ctx

OUT=Path(__file__).resolve().parents[3]/'.local-data/smooth-reception-flight-2026-11-23/surfaces'

ctx.prec=104
R=arb
Z=acb


def top(a):
    return float(a.upper())


def get_wave():
    return json.loads(Path(__file__).with_name('standing_five_waveform.json').read_text(),parse_float=str)


def coeff(c):
    return [[Z(R(row[0]))]+[Z(R(row[j]),-R(row[j+1])) for j in range(1,len(row),2)] for row in c]


def bounds(C,w,beta):
    degree=len(C[0])-1
    return [reduce(arb.max,(sum(abs(u)*(w*k)**n*(beta*k).exp() for k,u in enumerate(row)) for row in C)) for n in range(5)]


def trig(row,z,der=0):
    # The real projection is used only at a real phase; z encloses exp(i theta).
    v=Z(0)
    for k in range(len(row)-1,-1,-1):
        v=v*z+row[k]*(Z(0,k)**der if der else 1)
    return v.real


def table(c,w,P,R0s):
    C=coeff(c);m=len(C);omega=float(w.mid());Q=len(P)
    pos={0:[R(0)]*Q};base={};zeros=[R(0)]*Q
    for i,row in enumerate(C,1):
        pos[i]=[trig(row,z) for z in P];pos[-i]=[-x for x in pos[i]]
        base[i]=[trig(row,z,2) for z in P]
    numeric=np.array(c,float)
    proposals=[]
    phi=2*np.pi*np.arange(Q)/Q
    cc=np.column_stack((numeric[:,0],numeric[:,1::2]-1j*numeric[:,2::2]))
    for i in range(1,m+1):
        xi=np.polynomial.polynomial.polyval(np.exp(1j*phi),cc[i-1]).real
        for j in range(-m,m+1):
            if j==i:continue
            n=np.sign(i-j);d=np.zeros(Q)
            if j:
                for _ in range(28):
                    xj=np.polynomial.polynomial.polyval(np.exp(1j*(phi-omega*d)),cc[abs(j)-1]).real
                    d=n*(xi-np.sign(j)*xj)
            proposals.append((i,j,d))
    theta=[R.pi()*2*k/Q for k in range(Q)]
    ret=[]
    for i,j,t,*_ in proposals:
        if i==0:continue
        n=1 if i>j else -1
        if j==0:
            tau=[n*x for x in pos[i]];U=zeros;V=zeros
            E=[((Z(0,1)*(th-w*tau0)).exp()) for th,tau0 in zip(theta,tau)]
        else:
            row=C[abs(j)-1];s=1 if j>0 else -1
            tau=[];U=[];V=[];E=[]
            for x,th,t0 in zip(pos[i],theta,t):
                t0=R(float(t0));ph=th-w*t0;z=Z(0,ph).exp()
                gap=t0-n*(x-s*trig(row,z))
                slope=1-n*w*s*trig(row,z,1)
                t0=(t0-gap/slope).mid()
                z=Z(0,th-w*t0).exp()
                err=abs(t0-n*(x-s*trig(row,z)))/(1-R0s[1])
                tv=t0+R(0,err.abs_upper());tau.append(tv)
                zz=Z(0,th-w*tv).exp();E.append(zz)
                U.append(s*trig(row,zz,1));V.append(s*trig(row,zz,2))
        H=[];W=[];A=[];Aw=[]
        for d,u,upp in zip(tau,U,V):
            D=1-n*w*u;dd=1+d*d;rho=(-1 if (i+j)%2 else 1)/(dd*dd.sqrt());g=1-3*d*d/dd
            H.append(rho*(g/D**2-n*d*w*w*upp/D**3))
            W.append(rho*d/D**2)
            A.append(rho*n*d/D)
            Aw.append(rho*((g*d*u+d*u)/D**2-d*w*upp*d/D**3))
        ret.append((i,j,E,H,W,A,Aw))
    return ret,pos,base


def setup(c,w,K,Q):
    C=coeff(c);m=len(c);b=R('0.2');strip=R('.08')
    bound=bounds(C,w,b);real=bounds(C,w,R(0))
    assert bound[0]<R('.88') and bound[1]<R('.36') and bound[2]<R('.52')
    assert strip*(1+bound[1])+b*bound[1]<b
    assert real[0]<R('.82') and real[1]<R('.27') and real[2]<R('.36') and real[3]<R('.66')
    assert R(1)<w and w<R('1.02') and K<=32
    # Imaginary phase of emission <= b. Thus |Im tau| <= (b+s)/w,
    # |tau| <= 2 max |X|, and Re(1+tau²) >= 1-|Im tau|².
    dmax=2*bound[0];dimg=(b+strip)/w;dinv=1/(1-bound[1])
    rho=(1-dimg*dimg)**(-R(3)/2);G=1+3*dmax*dmax/(1-dimg*dimg)
    H=rho*(G*dinv**2+dmax*bound[2]*dinv**3);W=rho*dmax*dinv**2
    # g-basis has |x|<=1 locally, and |u|<=1 per harmonic after integration.
    # For any column, sum of both local/delayed contributions at <=4 edges.
    Mfield=4*(2*H+w*W)*(b*K).exp()/w**2
    Aw=rho*((G+1)*dmax*bound[1]/w*dinv**2+dmax*dmax*bound[2]/w*dinv**3)
    MOmega=4*(2*rho*dmax*dinv/w**3+Aw/w**2)
    Mres=(bound[2]+4*rho*dmax*dinv)/w**2
    M=R(1000000)
    assert Mfield<M and MOmega<M and Mres<M
    E=2*M*(-strip*Q/2).exp()/(1-(-strip*Q).exp())
    omitted=2*M*M*(-strip*Q).exp()/(1-(-2*strip).exp())
    return real,E,omitted,M


def certificate(rec,K,Q):
    c=rec['c'];w=R(rec['w']);m=len(c);n=2*K+1;dim=m*n+1
    B0,alias,omitted,M=setup(c,w,K,Q)
    P=[Z(0,2*R.pi()*k/Q).exp() for k in range(Q)];ret,pos,base=table(c,w,P,B0)
    gap=reduce(arb.min,(b-a for i in range(m) for a,b in zip(pos[i],pos[i+1])))-2*B0[1]*R.pi()/(w*Q)
    assert gap>R('.036')
    Mat=acb_mat(dim,dim);hs=R(0);defect=R(0)
    pad=Z(R(0,alias.abs_upper()),R(0,alias.abs_upper()))
    all_h=range(-K,K+1)
    # Continuous coefficient enclosure from a certified strip and trapezoidal alias bound.
    def proj(vals,body,column,identity=None):
        nonlocal hs
        DFT=Z.dft(vals)
        for k in all_h:
            v=DFT[k%Q]/Q+pad
            if identity==k and k:v+=1
            Mat[(body-1)*n+k+K,column]=v
        h=omitted
        for j in range(K+1,Q-K):
            if j==Q//2:continue
            h+=(abs(DFT[j]).abs_upper()/Q+alias)**2
        hs+=h
    for i in range(1,m+1):
        edges=[a for a in ret if a[0]==i]
        locH=[sum(v) for v in zip(*(e[3] for e in edges))]
        acc=[sum(v) for v in zip(*(e[5] for e in edges))]
        aw=[sum(v) for v in zip(*(e[6] for e in edges))]
        frequency=[2*a/w**3-d/w**2 for a,d in zip(acc,aw)]
        proj(frequency,i,dim-1)
        # The same data, used without the derivative, check the candidate defect.
        vals=[u-a/w**2 for u,a in zip(base[i],acc)]
        ft=Z.dft(vals)
        dd=omitted
        for j,z in enumerate(ft):
            if j!=Q//2:dd+=(abs(z).abs_upper()/Q+alias)**2
        defect+=dd
        for p in range(1,m+1):
            edges_p=[e for e in edges if abs(e[1])==p]
            for k in all_h:
                D=R(1) if k==0 else -R(1)/(k*k)
                L=[(-h*z**k if i==p else Z(0)) for h,z in zip(locH,P)]
                for _,j,E,H,W,_,_ in edges_p:
                    s=1 if j>0 else -1
                    L=[v+s*e**k*(h-Z(0,w*k)*b) for v,e,h,b in zip(L,E,H,W)]
                proj([v*D/w**2 for v in L],i,(p-1)*n+k+K,k if p==i else None)
    Mat[dim-1,K+1]=Z(0,1/R(2).sqrt());Mat[dim-1,K-1]=Z(0,-1/R(2).sqrt())
    # Phase gauge is exactly zero in the stored series.
    assert R(c[0][2]).is_zero()
    B=Mat.inv()
    b=sum(abs(B[i,j])**2 for i in range(dim) for j in range(dim)).sqrt();s=hs.sqrt()
    comp=((1+B0[1])/(1-B0[1])).sqrt()
    # Real H<=5 and W<=.76, globally, as bounded in the proof.
    Hr=2/(1-B0[1])**2+R('.39')*B0[2]/(1-B0[1])**3
    Wr=R('.39')/(1-B0[1])**2
    t=R(2).sqrt()*(4*Hr*(1+comp)/(w*(K+1))**2+3*Wr*comp/(w*(K+1)))
    denom=1-t-s*b*t
    assert denom>0
    inv=b+(1+b*t)*(1+s*b)/denom
    r=R('1e-8');L=R(50000);q=inv*L*r;Y=inv*defect.sqrt()
    assert q<1 and Y+q*r<r,(q,Y,r,inv,defect.sqrt())
    return dict(status='strict self-map and contraction',degree=K,grid=Q,arb_bits=ctx.prec,
        full_phase_gap_lower=float(gap.lower()),real_speed_upper=top(B0[1]),
        analytic_bound=top(M),per_coefficient_alias_upper=top(alias),continuous_tail_squared_upper=top(omitted),
        local_inverse_Frobenius_upper=top(b),high_output_HS_upper=top(s),high_input_upper=top(t),
        Schur_denominator_lower=float(denom.lower()),inverse_norm_upper=top(inv),normalized_defect_L2_upper=top(defect.sqrt()),
        nonlinear_derivative_Lipschitz_upper=50000,radius=1e-8,newton_image_centre_upper=top(Y),
        contraction_upper=top(q),newton_image_ball_upper=top(Y+q*r))


def controls():
    row=coeff([['0.4','0.12','-0.03']])[0];ph=R('.47');z=Z(0,ph).exp()
    assert trig(row,z).overlaps(R('.4')+R('.12')*ph.cos()-R('.03')*ph.sin())
    # Exact scalar trig series, its l2 norm, and a 2x2 inverse with an interval entry.
    N=32;F=Z.dft([3+2*Z(0,2*R.pi()*j/N).exp() for j in range(N)])
    assert (F[0]/N).contains(3) and (F[1]/N).contains(2) and all(v.contains(0) for v in F[2:])
    assert sum((abs(v)/N)**2 for v in F).contains(13)
    A=acb_mat(2,2,[R(2,R(0, R('1e-18')).rad()),1,1,3]);I=A.inv()
    assert I[0,0].contains(R(3)/5) and I[0,1].contains(-R(1)/5)
    # Complex strip alias estimate checked on (1-a exp(i theta))^-1 with exact coefficients.
    a=R('.33');strip=R('.2');M=1/(1-a*strip.exp());F=Z.dft([1/(1-a*Z(0,2*R.pi()*j/N).exp()) for j in range(N)])
    for k in range(-15,16):
        exact=a**k if k>=0 else R(0)
        assert abs(F[k%N]/N-exact)<2*M*(-strip*(N-abs(k))).exp()/(1-(-strip*N).exp())
    print(json.dumps(dict(controls='pass',known_series='real trig and two Fourier coefficients',known_norm_squared=13,
                           known_inverse='[[3,-1],[-1,2]]/5',known_alias='geometric series')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','certify']);p.add_argument('--degree',type=int,default=24);p.add_argument('--grid',type=int,default=2048);p.add_argument('--waveform',type=Path);p.add_argument('--output',default='chain-wave-existence-certificate.json');args=p.parse_args();controls()
    if args.mode=='certify':
        assert args.grid%2==0 and args.grid>4*args.degree and args.degree>=1
        rec=get_wave() if args.waveform is None else json.loads(args.waveform.read_text(),parse_float=str)
        result=certificate(rec,args.degree,args.grid);print(json.dumps(result),flush=True)
        OUT.mkdir(parents=True,exist_ok=True)
        (OUT/args.output).write_text(json.dumps(result,indent=2)+'\n')
