"""A posteriori growing meridian eigenfunctions with certificates of normal displacement."""
import argparse
import json
from pathlib import Path
import numpy as np
from flint import acb_mat
from meridian_certificate import R,Z,ctx,tables,fourier,poly,jet,controls,top,lower
from meridian_nonlinear import nonlinear
from meridian_mode_polish import residual,vjet,evalvec

def norm(A):return sum(abs(A[i,j]).abs_upper()**2 for i in range(A.nrows()) for j in range(A.ncols())).sqrt()
def certify(rec,mc,old,r,K,Q):
    ctx.prec=max(256,old.get('precision_bits',128))
    w=R(rec['w']);m=rec['m'];e=R(r);L=Z(R(mc['lambda_real']),R(mc['lambda_imag']))
    p=[[Z(R(a),R(b)) for a,b in zip(ra,rb)] for ra,rb in zip(mc['real'],mc['imag'])]
    H=len(p[0])//2;piv,kh=mc['pivot'];gsq=sum((abs(v).abs_upper()*(k*k if k else 1))**2 for row in p for k,v in zip(range(-H,H+1),row));pg=gsq.sqrt()
    pres=abs(p[piv][H+kh]*(-kh*kh if kh else 1)-1)
    sb=sum(abs(v)*(1+w*abs(k))**2*(R('.06')*abs(k)).exp() for row in p for k,v in zip(range(-H,H+1),row))
    data=tables(rec,K,Q,R(old['strip']));P,_,edges,real,gap,alias,om,M=data
    dmax=2*real[0]+1
    big=100*(1+dmax)**2*(1+sb)*(abs(L)*dmax).exp()
    alias*=big;om*=big**2
    dim=2*(2*K+1)+1;n=2*K+1;extra=min(100,Q//2-K-1)
    A=acb_mat(dim,dim);Tail=acb_mat(4*extra,dim);low=acb_mat(dim,1)
    rest=R(0);high=R(0);pad=Z(R(0,alias.abs_upper()),R(0,alias.abs_upper()))
    def put(vals,i,col,identity=None):
        nonlocal rest,high
        df=[z/Q for z in Z.dft(vals)]
        for j in range(-K,K+1):
            v=df[j%Q]+pad;row=i*n+j+K
            if col is None:low[row,0]=v
            else:A[row,col]=v+(identity[1] if identity and identity[0]==j else 0)
        if col is None:
            high+=om+sum((abs(df[j]).abs_upper()+alias)**2 for j in range(K+1,Q-K) if j!=Q//2);return
        for j in list(range(-K-extra,-K))+list(range(K+1,K+extra+1)):
            ix=j+K+extra if j<0 else extra+j-K-1
            Tail[2*i*extra+ix,col]=df[j%Q]+pad
        rest+=om+sum((abs(df[j]).abs_upper()+alias)**2 for j in range(K+extra+1,Q-K-extra) if j!=Q//2)
    rv,dv=residual(data,p,w,L)
    for i in range(2):
        put([v[i] for v in rv],i,None);put([v[i] for v in dv],i,dim-1)
        for h in range(2):
            local=[sum(ed[1][j][0][i][h] for ed in edges) for j in range(Q)]
            packed=[]
            for E,seq in edges:
                ex=[(-L*b[5]).exp() for b in seq]
                packed.append((E,[(b[1][i][h]-L*b[2][i][h])*a for b,a in zip(seq,ex)],[b[2][i][h]*a for b,a in zip(seq,ex)]))
            for k in range(-K,K+1):
                fac=R(1) if k==0 else -R(1)/(k*k);v=[-a*z**k for a,z in zip(local,P)]
                for E,J,W in packed:v=[a+z**k*(h0-Z(0,w*k)*b) for a,z,h0,b in zip(v,E,J,W)]
                ident=(k,(L+Z(0,k*w))**2*fac/w**2) if i==h else None
                put([a*fac/w**2 for a in v],i,h*n+k+K,ident)
    A[dim-1,piv*n+K+kh]=1;low[dim-1,0]=p[piv][H+kh]*(-kh*kh if kh else 1)-1
    B=A.inv();b=norm(B);leak=norm(Tail*B)+rest.sqrt()*b
    q=w*real[1];D=1/(1-q);Hr=4*D+5*q*D**2+(q*q+R('.39')*w*w*real[2])*D**3
    Wr=R('.39')*D**2;k=K+1;comp=((1+q)/(1-q)).sqrt();ab=abs(L)
    assert L.real>0
    t=2*ab/(w*k)+ab**2/(w*k)**2+(2*m-1)*(Hr*(1+comp)/(w*k)**2+Wr*comp*(1/(w*k)+ab/(w*k)**2))
    den=1-t*(1+leak);assert den>0,(top(t),top(leak))
    inv=b+(1+b*t)*(1+leak)/den
    pre=norm(B*low)+(1+b*t)*(high.sqrt()+leak*norm(low))/den
    primitive=close_enclosure(rec,mc,old,r,pre,inv,pg,real)
    primitive.update(precision_bits=ctx.prec,K=K,Q=Q,mode_defect_upper=top((norm(low)**2+high).sqrt()),leak=top(leak))
    return primitive

def close_enclosure(rec,mc,old,r,pre,inv,pg,real):
    w=R(rec['w']);m=rec['m'];e=R(r);L=Z(R(mc['lambda_real']),R(mc['lambda_imag']));ab=abs(L)
    p=[[Z(R(a),R(b)) for a,b in zip(ra,rb)] for ra,rb in zip(mc['real'],mc['imag'])]
    H=len(p[0])//2;dmax=2*real[0]+1
    z=nonlinear(old,r);c=lambda key:R(z[key])*(1+R('1e-12'))
    wp=w+e;da=c('d_delay');ds=c('d_phase');comp=c('composition');HH=c('H0');WW=c('W0');dH=c('dH_lipschitz');dW=c('dW_lipschitz')
    # Uniform perturbation over a complex 0.001 disk around the nominal rate.
    circle=R('.001');u=ab+circle;expo=(circle*dmax).exp()
    dt=2*(1+expo)*dH+HH*expo*(2*ds+2*u*da)+2*expo*(wp+u)*dW+WW*expo*(2+wp*comp*ds+2*u*ds+2*(wp+u)*u*da)
    delta=e*(2*u+2*u*u+(2*m-1)*(dt+2*(2*(1+expo)*HH+2*expo*(wp+u)*WW)))
    # Direct lambda derivatives on the same disk use moment bounds of the radial weight.
    mom=[R(1),R('.39'),R('.39'),R(1)];qm=c('maximum_speed');D=1/(1-qm);aa=wp**2*(real[2]+comp*e)
    Hp=[mom[j]*(4*D+5*qm*D**2+qm**2*D**3)+mom[j+1]*aa*D**3 for j in range(3)]
    Wp=[mom[j+1]*D**2 for j in range(3)]
    T1=2*(1+u)+(2*m-1)*expo*(2*Hp[1]+2*Wp[0]+2*(wp+u)*Wp[1])
    T2=2+(2*m-1)*expo*(2*Hp[2]+4*Wp[1]+2*(wp+u)*Wp[2])
    Y=pre+inv*delta*pg
    radius=2*Y
    lip=inv*(delta+delta*pg/circle+(2*T1+T2*pg)*radius)
    assert radius<circle and lip<R('.5'),(top(pre),top(inv),top(delta),top(pg),top(Y),top(lip))
    err=Y/(1-lip);assert L.real>err
    # Find a visually favorable phase numerically, then enclose its actual
    # flight velocity and eigenfunction independently using Arb at that phase.
    N=128;vp=poly(fourier(rec['c']));yp=vjet(p,0)
    best=R(0);best_j=None;phasebest=None
    for j in range(N):
        zz=Z(0,2*R.pi()*j/N).exp();uv=jet(vp,zz,1);yy=evalvec(yp,zz,H);num=abs(uv[0]*yy[1]-uv[1]*yy[0])
        # A complex normal displacement is enough for a real growing mode after taking a real part.
        U=real[1];pabs=(abs(yy[0])**2+abs(yy[1])**2).sqrt()
        lo=(num-2*e*pabs-2*err*(U+2*e))/(U+2*e)
        if lo>best:best=lo;best_j=j;phasebest=zz
    assert best>0
    return dict(rate_disk=top(circle),mode_harmonics=H,lambda_real=mc['lambda_real'],lambda_imag=mc['lambda_imag'],pivot=mc['pivot'],mode_hilbert_upper=top(pg),linear_inverse=top(inv),preconditioned_defect=top(pre),true_base_operator_change=top(delta),centre_displacement=top(Y),lipschitz=top(lip),rate_and_mode_error=top(err),normal_component_lower=lower(best),witness_phase_numerator=best_j,witness_phase_denominator=N)
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','certify']);p.add_argument('--wave',type=Path);p.add_argument('--modefile',type=Path);p.add_argument('--base',type=Path);p.add_argument('--radius');p.add_argument('--K',type=int);p.add_argument('--Q',type=int);p.add_argument('--out',type=Path);a=p.parse_args();controls()
    assert R('.39')>2/(R(3)*R(3).sqrt())
    print('Known supremum of d²/(1+d²)^(3/2) is enclosed.',flush=True)
    if a.mode=='certify':
        rec=json.loads(a.wave.read_text(),parse_float=str);mc=json.loads(a.modefile.read_text());old=json.loads(a.base.read_text())
        out=certify(rec,mc,old,a.radius,a.K or old['K'],a.Q or old['Q']);print(json.dumps(out),flush=True)
        if a.out:a.out.write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
