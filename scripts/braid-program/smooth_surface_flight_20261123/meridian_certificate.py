"""Validated Fourier projection for a reflected-meridian periodic history.

Arb encloses every reception, acceleration and first variation. Binary
approximations only propose reception ages. See the companion proof.
"""
import argparse
import json
from functools import reduce
from pathlib import Path
from flint import arb, acb, acb_mat, acb_poly, ctx
import numpy as np

ctx.prec=128
R,Z=arb,acb
OUT=Path(__file__).resolve().parents[3]/'.local-data/smooth-reception-flight-2026-11-23/surfaces'
def top(x): return float(x.upper())
def lower(x): return float(x.lower())
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def length(x): return dot(x,x).sqrt()
def fourier(c):
    return [[Z(R(row[0]))]+[Z(R(row[k]),-R(row[k+1])) for k in range(1,len(row),2)] for row in c]
def poly(C):
    return [[acb_poly([c*Z(0,k)**j for k,c in enumerate(row)]) for row in C] for j in range(4)]
def jet(pol,Z0,j):
    return [p(Z0).real for p in pol[j]]
def curve_bounds(C,b):
    out=[]
    for j in range(4):
        out.append(length([sum(abs(v)*R(k)**j*(b*k).exp() for k,v in enumerate(row)) for row in C]))
    return out
def emit(vec,cos,sin,flip):
    return [vec[0]*cos,vec[0]*sin,vec[1]*flip]
def response(r,U,V,w,sign,cos,sin,flip):
    d=length(r);n=[x/d for x in r];v=[w*u for u in U];a=[w*w*x for x in V]
    nv=dot(n,v);D=1-nv;dd=1+d*d;g=sign/(dd*dd.sqrt()*D)
    perp=[v[i]-nv*n[i] for i in range(3)]
    e=[perp[i]/d+(dot(perp,v)/d-dot(n,a))*n[i]/D for i in range(3)]
    Hr=[];He=[];We=[];A=[];Aw=[]
    for i in [0,2]:
        h=[g*((i==k)-3*r[i]*r[k]/dd+(v[i]-3*d*nv*r[i]/dd)*n[k]/D+r[i]*e[k]/D) for k in range(3)]
        b=[g*r[i]*n[k]/D for k in range(3)]
        Hr.append((h[0],h[2]));He.append((h[0]*cos+h[1]*sin,h[2]*flip))
        We.append((b[0]*cos+b[1]*sin,b[2]*flip))
        A.append(g*r[i]);Aw.append(d*dot(h,U)+dot(b,[U[k]-w*V[k]*d for k in range(3)]))
    return Hr,He,We,A,Aw,d

def controls():
    z=Z(0,1);C=fourier([[0,2,3],[1,0,-1]]);pol=poly(C)
    assert all(a.contains(b) for a,b in zip(jet(pol,z,0),[3,0]))
    assert all(a.contains(b) for a,b in zip(jet(pol,z,1),[-2,0]))
    zero=[R(0)]*3
    Hr,He,W,A,Aw,_=response([R(2),R(0),R(0)],zero,zero,R(1),1,R(-1),R(0),1)
    g=1/(R(5)*R(5).sqrt())
    assert A[0].overlaps(2*g) and Hr[0][0].overlaps(-7*g/5) and Hr[1][1].overlaps(g)
    assert He[0][0].overlaps(7*g/5) and W[0][0].overlaps(-2*g) and Aw[0].is_zero()
    f=Z.dft([Z(0,2*R.pi()*3*j/16).exp() for j in range(16)])
    assert (f[3]/16).contains(1) and all(z.contains(0) for j,z in enumerate(f) if j!=3)
    print(json.dumps(dict(controls='pass',cases=['sine/cosine jet at pi/2','analytic static distance-two acceleration and first variation','signed Fourier mode projection'])),flush=True)

def tables(rec,K,Q,strip):
    C=fourier(rec['c']);pol=poly(C);m=rec['m'];twist=rec['twist'];w=R(rec['w'])
    theta=[2*R.pi()*k/Q for k in range(Q)];P=[Z(0,t).exp() for t in theta]
    X=[jet(pol,p,0) for p in P];base=[jet(pol,p,2) for p in P]
    real=curve_bounds(C,R(0));beta=R('.06');cb=curve_bounds(C,beta)
    assert w*cb[1]<R('.1') and strip*(1+5*w*cb[1])<beta
    dmax=2*cb[0]+1;defect_min=R(10000);edges=[]
    tc=np.arange(Q)*2*np.pi/Q;co=np.array(C,complex);x=np.vstack([np.polynomial.polynomial.polyval(np.exp(1j*tc),row).real for row in co]).T
    for plane in range(m//2+1):
        angle=2*R.pi()*plane/m;ca,sa=angle.cos(),angle.sin();cf,sf=float(ca),float(sa)
        flip=(-1)**plane;multiplicity=1 if plane in (0,m//2) else 2
        for sheet in (0,1):
            if plane==0 and sheet==0:continue
            hsign=(-1)**sheet;sg=twist**plane*hsign
            basephase=tc+sheet*np.pi;ds=np.zeros(Q)
            for _ in range(20):
                jphase=np.exp(1j*(basephase-float(w)*ds));jpos=[np.polynomial.polynomial.polyval(jphase,row).real for row in co]
                ds=np.sqrt((x[:,0]-cf*jpos[0])**2+(sf*jpos[0])**2+(x[:,1]-flip*jpos[1])**2)
            seq=[];ephase=[]
            for i,(p,t,xx,d0) in enumerate(zip(P,theta,X,ds)):
                di=R(float(d0))
                for _ in range(2):
                    z=p*hsign*Z(0,-w*di).exp();xd=emit(jet(pol,z,0),ca,sa,flip);r=[xx[0]-xd[0],-xd[1],xx[1]-xd[2]]
                    vv=emit(jet(pol,z,1),ca,sa,flip);norm=length(r)
                    di=(di-(di-norm)/(1-w*dot(r,vv)/norm)).mid()
                z=p*hsign*Z(0,-w*di).exp();xd=emit(jet(pol,z,0),ca,sa,flip);r=[xx[0]-xd[0],-xd[1],xx[1]-xd[2]]
                err=abs(di-length(r))/(1-w*real[1]);di+=R(0,err.abs_upper());defect_min=defect_min.min(di)
                z=p*hsign*Z(0,-w*di).exp();xd=emit(jet(pol,z,0),ca,sa,flip);r=[xx[0]-xd[0],-xd[1],xx[1]-xd[2]]
                U=emit(jet(pol,z,1),ca,sa,flip);V=emit(jet(pol,z,2),ca,sa,flip)
                seq.append(response(r,U,V,w,sg*multiplicity,ca,sa,flip));ephase.append(z)
            edges.append((ephase,seq))
    mind=defect_min-2*real[1]*R.pi()/(Q*(1-w*real[1]))
    # For every complex phase in the strip, continue each positive real distance.
    # In a ball |d-d0|<=5 Ub strip, |r-r0|<=Ub strip*(2+5w Ub).
    # If <=.16 d0 then |sqrt(r.r)| >= sqrt(1-2*.16-.16^2)d0,
    # |r/sqrt(r.r)| <=1.44. This bounds the fixed-point derivative and displacement.
    assert cb[1]*strip*(2+5*w*cb[1])<R('.16')*mind and R('1.44')*(2+5*w*cb[1])<5
    nmax=R('1.44');dt=5*cb[1]*strip;Dinv=1/(1-nmax*w*cb[1]);dinv=1/(R('.80')*mind)
    # |Im d| <= dt, so Re(1+d²)>=1-dt². Transposes are bilinear.
    rv=dmax*nmax;vmax=w*cb[1];amax=w*w*cb[2];ddinv=1/(1-dt*dt);g=ddinv**R('1.5')*Dinv
    pv=(1+nmax*nmax)*vmax
    emax=pv*dinv+(pv*vmax*dinv+nmax*amax)*nmax*Dinv
    h=g*(1+3*rv*rv*ddinv+(vmax+3*dmax*nmax*vmax*rv*ddinv)*nmax*Dinv+rv*emax*Dinv)
    ww=g*rv*nmax*Dinv
    M=(2*m-1)*((2*h+w*ww)*(beta*K).exp()+h*dmax*cb[1]+ww*(cb[1]+w*cb[2]*dmax)+2*g*rv/w)/w**2+cb[2]+1
    alias=2*M*(-strip*Q/2).exp()/(1-(-strip*Q).exp())
    omitted=2*M*M*(-strip*Q).exp()/(1-(-2*strip).exp())
    return P,base,edges,real,mind,alias,omitted,M

def run(rec,K,Q,S):
    w=R(rec['w']);m=rec['m'];strip=R(S)
    P,base,edges,real,gap,alias,omit,M=tables(rec,K,Q,strip)
    print(json.dumps(dict(stage='enclosed all distinct retarded rows',min_age=lower(gap),alias=top(alias),strip_M=top(M))),flush=True)
    dim=2*(2*K+1)+1;n=2*K+1;extra=min(100,Q//2-K-1)
    Mat=acb_mat(dim,dim);Tail=acb_mat(4*extra,dim);hsrest=R(0);defect=R(0)
    lowdef=acb_mat(dim,1);highdef=R(0)
    pad=Z(R(0,alias.abs_upper()),R(0,alias.abs_upper()))
    def ftdata(vals):
        return [v/Q for v in Z.dft(vals)]
    def project(vals,i,col,identity=None):
        nonlocal hsrest,defect,highdef
        D=ftdata(vals)
        if col is None:
            dd=omit
            for k in range(-Q//2+1,Q//2):
                if abs(k)<=K:lowdef[i*n+k+K,0]=D[k%Q]+pad
                else:dd+=(abs(D[k%Q]).abs_upper()+alias)**2
            highdef+=dd;defect+=dd+sum((abs(D[k%Q]).abs_upper()+alias)**2 for k in range(-K,K+1));return
        for k in range(-K,K+1):
            Mat[i*n+k+K,col]=D[k%Q]+pad+(1 if k==identity and k else 0)
        for k in list(range(-K-extra,-K))+list(range(K+1,K+extra+1)):
            idx=(k+K+extra if k<0 else extra+k-K-1)
            Tail[2*i*extra+idx,col]=D[k%Q]+pad
        hsrest+=omit+sum((abs(D[k]).abs_upper()+alias)**2 for k in range(K+extra+1,Q-K-extra) if k!=Q//2)
    # Aggregate reception-point coefficients before building the mode columns.
    for i in range(2):
        A=[sum(row[1][j][3][i] for row in edges) for j in range(Q)]
        Aw=[sum(row[1][j][4][i] for row in edges) for j in range(Q)]
        project([a[i]-b/w**2 for a,b in zip(base,A)],i,None)
        project([2*a/w**3-b/w**2 for a,b in zip(A,Aw)],i,dim-1)
        for h in range(2):
            local=[sum(edge[1][j][0][i][h] for edge in edges) for j in range(Q)]
            packed=[(edge[0],[r[1][i][h] for r in edge[1]],[r[2][i][h] for r in edge[1]]) for edge in edges]
            for k in range(-K,K+1):
                fac=R(1) if k==0 else -R(1)/(k*k);iwk=Z(0,w*k)
                vals=[-a*z**k for a,z in zip(local,P)]
                for E,H,W in packed:
                    vals=[v+z**k*(a-iwk*b) for v,z,a,b in zip(vals,E,H,W)]
                project([v*fac/w**2 for v in vals],i,h*n+k+K,k if i==h else None)
    Mat[dim-1,K+1]=Z(0,1/R(2).sqrt());Mat[dim-1,K-1]=Z(0,-1/R(2).sqrt())
    assert R(rec['c'][0][2]).is_zero()
    B=Mat.inv()
    fn=lambda A:sum(abs(A[i,j]).abs_upper()**2 for i in range(A.nrows()) for j in range(A.ncols())).sqrt()
    b=fn(B);leak=fn(Tail*B)+hsrest.sqrt()*b
    # Bounds below use the real entire waveform. The radial weight absorbs powers
    # of chord length, including all terms carrying 1/d in H.
    q=w*real[1];D=1/(1-q);a=w*w*real[2]
    H=(1+3)*D+(q+3*q)*D**2+q*D**2+(q*q+R('.39')*a)*D**3
    W=R('.39')*D**2
    comp=((1+q)/(1-q)).sqrt();k=K+1
    t=(2*m-1)*(H*(1+comp)/(w*k)**2+W*comp/(w*k))
    den=1-t*(1+leak);inv=b+(1+b*t)*(1+leak)/den
    assert den>0,(top(den),top(t),top(leak),top(b),top(defect.sqrt()),top(hsrest.sqrt()))
    pre=fn(B*lowdef);rhs=highdef.sqrt()+leak*fn(lowdef)
    Y=pre+(1+b*t)*rhs/den
    return dict(precision_bits=ctx.prec,K=K,Q=Q,strip=S,m=m,twist=rec['twist'],omega=top(w),gap_lower=lower(gap),position_bounds=[top(x) for x in real],complex_bound=top(M),alias=top(alias),normalized_defect=top(defect.sqrt()),high_defect=top(highdef.sqrt()),finite_inverse=top(b),preconditioned_low_defect=top(pre),high_leak_after_inverse=top(leak),high_columns=top(t),full_inverse=top(inv),newton_displacement=top(Y))
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','certificate']);p.add_argument('--input',type=Path);p.add_argument('--out',type=Path);p.add_argument('--K',type=int,default=24);p.add_argument('--Q',type=int,default=4096);p.add_argument('--strip',default='.035');p.add_argument('--bits',type=int,default=128)
    a=p.parse_args();ctx.prec=a.bits;controls()
    if a.mode=='certificate':
        rec=json.loads(a.input.read_text(),parse_float=str);ans=run(rec,a.K,a.Q,a.strip);print(json.dumps(ans),flush=True)
        if a.out:a.out.write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':main()
