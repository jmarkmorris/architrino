"""Interval certificates for separated-circle geometry and isolated unstable complex roots."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
import mpmath as mp
from enclose import iv,Jet,sin,cos,sqrt,krawczyk,controls as base_control
from search import OUT
mp.mp.dps=75
iv.dps=70


def terms(vars,order,xref):
    y,A,B,C,u0,up,um=vars
    x=y*xref
    x2=x*x;x3=x2*x;x4=x2*x2
    a=x4*A;w=x3*C+iv.sqrt(2)
    d=w*a*u0
    fl=1/((1+a*a*u0*u0)*sqrt(1+a*a*u0*u0)*(1+w*a*sin(d)/u0))
    cs=[];ss=[];speedD=[];dist=[];g=[];eq=[]
    for eta,u in [(1,up),(-1,um)]:
        Z=x*B+w*x*a*a*u
        s,c=sin(Z),cos(Z)
        cs.append(c);ss.append(s)
        den=1+x2*a*a*u
        D=1-eta*w*a*a*x*s/den
        co=1+x2+2*x2*a*a*(1-eta*c)
        dR=sqrt(co)
        speedD.append(D);dist.append(dR);g.append(1/(co*dR))
        eq.append(u+.5*x2*a*a*u*u-1+eta*c)
    fp,fm=g[0]/speedD[0],g[1]/speedD[1]
    # Scaled difference of the two nearly equal delayed cross weights. Difference
    # of inverse cubes is rationalized before interval evaluation.
    dP,dM=dist
    spatial=2*(cs[0]+cs[1])*(dM*dM+dM*dP+dP*dP)/((dM+dP)*dP*dP*dP*dM*dM*dM)
    dt=w*(ss[0]/(x*(1+x2*a*a*up))+ss[1]/(x*(1+x2*a*a*um)))
    az=spatial/speedD[0]+g[1]*dt/(speedD[0]*speedD[1])
    ar=C*(w+iv.sqrt(2))+(2-(1+cos(d))*fl)/x3+(1-cs[0])*fp-(1+cs[1])*fm
    at=sin(d)*fl/x4+(ss[0]*fp+ss[1]*fm)/x
    return [ar,at,az,w-x*(x*B+order*iv.pi),u0-2*cos(d/2),*eq]


def geometry(rec):
    order=rec['n'];a,L,w=map(mp.mpf,[rec['radius'],rec['separation'],rec['omega']])
    x=1/L;A=a/x**4;B=(w*L-order*mp.pi)/x;C=(w-mp.sqrt(2))/x**3
    t0,tp,tm=map(mp.mpf,rec['delays'])
    if order%2:tp,tm=tm,tp
    cen=[1,A,B,C,t0/a,(tp-L)/(x*a*a),(tm-L)/(x*a*a)]
    center=[mp.nstr(z,58) for z in cen]
    # Upper cross delay is close to L; its conversion from retained 56 digits
    # has at least 30 useful decimal digits even for the 32nd branch.
    width=['1e-23']*len(center)
    ref=iv.mpf(mp.nstr(x,60))
    rec0,box=krawczyk(lambda j:terms(j,order,ref),center,width)
    if not (rec0['interior'] and rec0['derivative_norm_upper']<1):raise RuntimeError([order,rec0])
    y,A,B,C,u0,up,um=box;x=y*ref;a=x**4*A;w=iv.sqrt(2)+x**3*C
    return rec0,dict(x=x,a=a,L=1/x,w=w,B=B,u0=u0,up=up,um=um)


def rotational(x,y):
    return iv.matrix([[x,-y,0],[y,x,0],[0,0,1]])


def linear_rows(z,s):
    a,w,L,x=z['a'],z['w'],z['L'],z['x']
    d=w*a*z['u0']
    specs=[(-1,-iv.cos(d),iv.sin(d),iv.mpf(0),a*z['u0'],1,False)]
    for eta,u in [(1,z['up']),(-1,z['um'])]:
        Z=x*z['B']+w*x*a*a*u
        specs.append((eta,eta*iv.cos(Z),-eta*iv.sin(Z),L,L+x*a*a*u,0 if eta==s else 1,True))
    eye=iv.eye(3);J=iv.matrix([[0,-1,0],[1,0,0],[0,0,0]])
    ret=[]
    for sign,c,sn,l,tau,joff,lower in specs:
        Q=rotational(c,sn)
        r=iv.matrix([a*(1-c),-a*sn,l])
        V=iv.matrix([-w*a*sn,w*a*c,0])
        A=w*J*V
        n=r/tau;D=1-(n.T*V)[0];f=sign/((1+tau*tau)*iv.sqrt(1+tau*tau))
        G=eye+V*n.T/D
        H=f/D*(eye-3*r*r.T/(1+tau*tau))*G
        H+=(f/D**2)*r*(V.T*(eye-n*n.T)*G/tau-(n.T*A)[0]*n.T/D)
        W=(f/D**2)*r*n.T
        ret.append((H,W,Q,tau,joff,lower))
    return ret


def det3(M):
    return (M[0,0]*(M[1,1]*M[2,2]-M[1,2]*M[2,1])
            -M[0,1]*(M[1,0]*M[2,2]-M[1,2]*M[2,0])
            +M[0,2]*(M[1,0]*M[2,1]-M[1,1]*M[2,0]))


def characteristic(geometry,rows,k,parity,lam):
    J=iv.matrix([[0,-1,0],[1,0,0],[0,0,0]]);eye=iv.eye(3)
    L=lam*eye+geometry['w']*J
    M=L*L;der=2*L
    for H,W,Q,tau,offset,lower in rows:
        P=((-1)**(k*offset))*(parity*iv.matrix([[1,0,0],[0,1,0],[0,0,-1]]) if lower else eye)
        e=iv.exp(-lam*tau)
        T=(H*Q-W*Q*L)*P
        M+=-H+e*T
        der+=e*(-tau*T-W*Q*P)
    deriv=0
    for col in range(3):
        N=M.copy()
        for i in range(3):N[i,col]=der[i,col]
        deriv+=det3(N)
    return det3(M),deriv


def complex_box(func,re,im,eps):
    c=iv.mpc(iv.mpf(str(re)),iv.mpf(str(im)))
    d=iv.mpf(['-'+str(eps),str(eps)])
    e=iv.mpc(d,d);Z=c+e
    fc,dfc=func(c);_,dfz=func(Z)
    bc=1/complex(float(dfc.real.mid),float(dfc.imag.mid))
    B=iv.mpc(iv.mpf(str(bc.real)),iv.mpf(str(bc.imag)))
    G=1-B*dfz
    K=c-B*fc+G*e
    g=float((abs(G.real)+abs(G.imag)).b)
    interior=all(bool(v.a>b.a) and bool(v.b<b.b) for v,b in [(K.real,Z.real),(K.imag,Z.imag)])
    return dict(center=[re,im],width=eps,interior=interior,derivative_norm_upper=g,
                max_radius_ratio=max(float(abs(K.real-c.real).b),float(abs(K.imag-c.imag).b))/float(eps))


def certify(r,mode):
    check,z=geometry(r)
    rec=dict(n=r['n'],geometric=check,geometric_scaled_half_width='1e-23')
    if mode is not None:
        found=[(v,s['k'],s['parity']) for s in mode['sectors'] for v in s['roots'] if v['lam_im']>0]
        root,k,parity=max(found,key=lambda q:q[0]['lam_re'])
        rows=linear_rows(z,r['sign'])
        f=lambda l:characteristic(z,rows,k,parity,l)
        eps=1e-8 if r['n']<5 else (1e-9 if r['n']<=12 else 1e-11)
        enc=complex_box(f,float(root['lam_re']),float(root['lam_im']),eps)
        if not(enc['interior'] and enc['derivative_norm_upper']<1):raise RuntimeError([r['n'],enc])
        rec['unstable_characteristic']=dict(k=k,parity=parity,**enc)
    return rec


def controls():
    base_control()
    pos=complex_box(lambda z:(z*z+1,2*z),0.,1.,1e-6)
    neg=complex_box(lambda z:(z*z+1,2*z),0.005,1.,1e-6)
    assert pos['interior'] and not neg['interior']
    # With no rows and zero rotation the 3D determinant is lambda^6.
    l=iv.mpc('0.34','0.7')
    f,der=characteristic({'w':iv.mpf(0)},[],1,-1,l)
    assert float(abs(f-l**6).b)<1e-63 and float(abs(der-6*l**5).b)<1e-63
    print(json.dumps(dict(controls='pass',complex_known_root=pos,complex_wrong_box=neg)),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','certify'])
    p.add_argument('--workers',type=int,default=6)
    p.add_argument('--mode-orders',type=int,choices=[12,32],default=32)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    rr=[json.loads(l) for l in (OUT/'separated-32.jsonl').open()]
    modes={r['n']:r for line in (OUT/f'separated-modes-{args.mode_orders}.jsonl').open() if (r:=json.loads(line))}
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'separated-certificates-{args.mode_orders}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(certify,r,modes.get(r['n'])) for r in rr]
        for i,f in enumerate(as_completed(fs)):
            rec=f.result();dest.write(json.dumps(rec)+'\n');print(i+1,len(fs),rec['n'],flush=True)


if __name__=='__main__':main()
