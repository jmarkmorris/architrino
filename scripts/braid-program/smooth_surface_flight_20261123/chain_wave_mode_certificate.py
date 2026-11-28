"""Validated normalized complex Floquet eigenpairs, including the exact standing orbit."""
import argparse
import json
from functools import reduce
from pathlib import Path

from flint import acb_mat,arb
from chain_wave_certificate import R,Z,OUT,ctx,coeff,bounds,top,certificate,get_wave
from chain_wave_stability_certificate import table,projection

HERE=Path(__file__).parent


def obj(path):
    return json.loads(path.read_text(),parse_float=str)


def read_mode(rec):
    return [[Z(R(a),R(b)) for a,b in zip(re,im)] for re,im in zip(rec['real'],rec['imag'])]


def modevalue(c,e):
    result=Z(0);K=len(c)//2
    for a in reversed(c):result=result*e+a
    return result/(e**K)


def totalnorm(values,Q,alias,tail):
    f=Z.dft(values)
    return tail+sum((abs(z).abs_upper()/Q+alias)**2 for k,z in enumerate(f) if k!=Q//2)


def normcurve(y,w,L,degree,beta=R(0)):
    K=len(y[0])//2
    return reduce(arb.max,(sum(abs(u)*(beta*abs(k)).exp()*abs(L+Z(0,k*w))**degree for k,u in zip(range(-K,K+1),row)) for row in y))


def certify(orbit,mode,K,Q):
    w=R(orbit['w']);L=Z(R(mode['rate'][0]),R(mode['rate'][1]))
    assert L.real>R('.24') and abs(L.imag)<R('.4') and abs(L)<R('.54')
    y=read_mode(mode);Ky=len(y[0])//2
    reps=list(range(int(mode['parity']=='odd'),3));d=len(reps)
    idx={physical:i for i,physical in enumerate(reps)}
    axis=mode['direction']=='axial';n=2*K+1;dim=n*d+1
    H0=range(-Ky,Ky+1);coeffs=[[[v*(L+Z(0,k*w))**l for k,v in zip(H0,row)] for row in y] for l in range(3)]
    vg=sum(abs(v)**2 for row in coeffs[2] for v in row).sqrt()
    pk,kh=mode['pivot'];pres=abs(coeffs[2][pk][kh+Ky]-1);assert abs(kh)<=K and vg<R(3)
    sb=bounds(coeff(orbit['c']),w,R('.2'));rb=bounds(coeff(orbit['c']),w,R(0))
    strip=R('.08');beta=R('.2');dmax=2*sb[0];dinv=1/(1-sb[1]);di=(beta+strip)/w
    assert strip*(1+sb[1])+beta*sb[1]<beta and di<1
    rho=(1-di*di)**(-R(3)/2);G=1+3*dmax*dmax/(1-di*di)
    Hb=rho*((G*dinv**2+dmax*sb[2]*dinv**3) if axis else dinv)
    Wb=rho*dmax*dinv**2 if axis else R(0)
    E=(abs(L)*dmax).exp();uv=normcurve(y,w,L,0,beta);vv=normcurve(y,w,L,1,beta)
    av=normcurve(y,w,L,2,beta)
    Mres=av+4*(Hb*(1+E)*uv+Wb*E*vv)
    Ml=2*vv+4*E*(dmax*Hb*uv+Wb*(dmax*vv+uv))
    Mcols=4*(K*beta).exp()*(Hb*(1+E)/L.real**2+Wb*E/L.real)
    M=R(1000000000)
    assert max(Mres,Ml,Mcols)<M
    alias=2*M*(-strip*Q/2).exp()/(1-(-strip*Q).exp())
    tail=2*M*M*(-strip*Q).exp()/(1-(-2*strip).exp())
    P,rt=table(orbit['c'],w,Q)
    A=acb_mat(dim,dim);hs=R(0);resid=pres**2
    for i in reps:
        ii=idx[i];rows=[]
        for a,j,tau,em,H,W,T in rt:
            if a!=i:continue
            if not axis:H=T;W=[R(0)]*Q
            fac=[(-L*t).exp() for t in tau]
            rows.append((j,tau,em,H,W,fac))
        local=[sum(a) for a in zip(*(r[3] for r in rows))]
        delta=[2*modevalue(coeffs[1][ii],e) for e in P]
        cy=[modevalue(y[ii],e) for e in P];acc=[modevalue(coeffs[2][ii],e) for e in P]
        remaining=[u-h*v for u,h,v in zip(acc,local,cy)]
        for j,tau,em,H,W,F in rows:
            if abs(j) not in idx:continue
            sign=-1 if j<0 and mode['parity']=='odd' else 1
            jj=idx[abs(j)]
            yt=[sign*modevalue(y[jj],e) for e in em];vt=[sign*modevalue(coeffs[1][jj],e) for e in em]
            remaining=[u+f*(h*a-b*v) for u,f,h,b,a,v in zip(remaining,F,H,W,yt,vt)]
            delta=[u+f*(-t*(h*a-b*v)-b*a) for u,f,t,h,b,a,v in zip(delta,F,tau,H,W,yt,vt)]
        resid+=totalnorm(remaining,Q,alias,tail)
        lo,s=projection(delta,Q,K,alias,tail);hs+=s
        for k,v in enumerate(lo):A[ii*n+k,dim-1]=v
        for p in reps:
            jj=idx[p];edges=[r for r in rows if abs(r[0])==p]
            for k in range(-K,K+1):
                z=L+Z(0,k*w)
                vals=[-v*e**k if i==p else Z(0) for v,e in zip(local,P)]
                for j,tau,em,H,W,F in edges:
                    sign=-1 if j<0 and mode['parity']=='odd' else 1
                    vals=[v+sign*f*(h-z*b)*e**k for v,f,h,b,e in zip(vals,F,H,W,em)]
                lo,s=projection([v/z**2 for v in vals],Q,K,alias,tail);hs+=s
                col=jj*n+k+K
                for kk,v in enumerate(lo):
                    row=ii*n+kk;A[row,col]=v+(row==col)
    A[dim-1,pk*n+kh+K]=1
    B=A.inv();b=sum(abs(B[i,j])**2 for i in range(dim) for j in range(dim)).sqrt();s=hs.sqrt()
    q=rb[1];comp=((1+q)/(1-q)).sqrt()
    h=2/(1-q)**2+R('.39')*rb[2]/(1-q)**3 if axis else 1/(1-q)
    ww=R('.39')/(1-q)**2 if axis else R(0)
    zmin=w*(K+1)-abs(L.imag)
    t=R(d).sqrt()*4*(h*(1+comp)/zmin**2+ww*comp/zmin)
    den=1-t-s*b*t
    assert den>0,(den,s,b,t)
    inv=b+(1+b*t)*(1+s*b)/den
    # Norm of the nominal-base operator change, plus its lambda derivative
    # by Cauchy's formula on a 0.04 circle, as shown in the analysis.
    de=R('9e-15');delta=70000*de;dprime=delta/R('.04')
    residual=resid.sqrt()+delta*vg
    radius=R('2e-7');lip=inv*(delta+dprime*vg+(2*1800+3000*vg)*radius)
    Y=inv*residual
    assert lip<1 and Y+lip*radius<radius,(lip,Y,resid.sqrt(),inv)
    posterior=Y/(1-lip)
    return dict(certified=True,direction=mode['direction'],parity=mode['parity'],nominal_rate=mode['rate'],
            degree=K,mode_degree=Ky,grid=Q,analytic_strip_upper=top(M),alias_upper=top(alias),
            residual_on_represented_base_upper=top(resid.sqrt()),mode_norm_upper=top(vg),
            low_inverse_upper=top(b),high_leakage_upper=top(s),high_input_upper=top(t),inverse_upper=top(inv),
            refined_base_distance=top(de),true_base_residual_upper=top(residual),newton_radius=top(radius),
            contraction_upper=top(lip),centre_image_upper=top(Y),rate_and_mode_error_upper=top(posterior))


def controls():
    r=[Z(1,2),Z(3),Z(-1,1)];z=Z(0,R('.32')).exp()
    assert modevalue(r,z).overlaps(r[0]/z+r[1]+r[2]*z)
    Q=48;v=[Z(0,2*arb.pi()*q/Q).exp() for q in range(Q)]
    vals=[3+2*z**(-7)+Z(0,2)*z**3 for z in v]
    energy=totalnorm(vals,Q,R(0),R(0));assert energy>=17 and energy<17+R("1e-25")
    print(json.dumps(dict(controls='pass',complex_laurent='negative and positive harmonics',continuous_norm_squared=17)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('op',choices=['controls','certify']);p.add_argument('--index',type=int,default=0)
    p.add_argument('--degree',type=int,default=32);p.add_argument('--grid',type=int,default=2048);a=p.parse_args();controls()
    if a.op=='certify':
        base=obj(HERE/'standing_five_waveform_refined.json');modes=obj(HERE/'standing_five_growing_modes.json')
        old=get_wave()
        sep=(R(base['w'])-R(old['w']))**2
        for previous,current in zip(old['c'],base['c']):
            sep+=(R(previous[0])-R(current[0])).abs_upper()**2
            for j in range(1,len(current)):
                k=(j+1)//2
                diff=R(current[j])-(R(previous[j]) if j<len(previous) else 0)
                sep+=k**4*diff.abs_upper()**2/2
        separation=sep.sqrt()
        assert separation+R('9e-15')<R('1e-8')
        bound=certificate(base,24,2048)
        # The rigorous receipt is outward-rounded in the written proof below
        # before being used as the refined centre-to-orbit distance.
        assert bound['newton_image_centre_upper']<8.7e-15 and bound['contraction_upper']<.019
        result=certify(base,modes[a.index],a.degree,a.grid)
        result['refined_to_original_Hilbert_upper']=top(separation)
        print(json.dumps(result),flush=True)
        (OUT/f'chain-wave-exact-mode-{a.index}-{a.degree}.json').write_text(json.dumps(result,indent=2)+'\n')
