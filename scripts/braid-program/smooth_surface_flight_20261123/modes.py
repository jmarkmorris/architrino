"""Subwake sharp-root linearization and modal search about balanced symmetric rotors."""
import argparse
import json
import numpy as np
from scipy.optimize import brentq, root
from concurrent.futures import ProcessPoolExecutor
from search import OUT, CIRCLE

I=np.eye(3)
J=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,0.]])


def rot(th):
    c,s=np.cos(th),np.sin(th)
    return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])


def blocks(x,X,V,A,sigma):
    r=x-X
    d=np.linalg.norm(r)
    n=r/d
    D=1-n@V
    G=I+np.outer(V,n)/D
    f=sigma/(1+d*d)**1.5
    H=f/D*((I-3*np.outer(r,r)/(1+d*d))@G)
    H+=f/D**2*np.outer(r,V@(I-np.outer(n,n))@G/d - (n@A)*n/D)
    W=f/D**2*np.outer(r,n)
    return H,W


def ledger(cyl,q,w,i):
    ri,ph,zi=cyl[i]
    x=np.array([ri,0.,zi])
    entries=[]
    a=np.zeros(3)
    for j,(rj,pj,zj) in enumerate(cyl):
        if i==j:
            continue
        def source(t):
            return rot(pj-ph-w*t)@np.array([rj,0,zj])
        top=np.hypot(ri+rj,zi-zj)
        tau=brentq(lambda t:t-np.linalg.norm(x-source(t)),0,top*(1+1e-12),
                   xtol=2e-15,rtol=1e-15)
        X=source(tau)
        V=w*J@X
        A=w*J@V
        r=x-X
        D=1-(r/tau)@V
        factor=q[i]*q[j]/(1+tau*tau)**1.5/D
        a+=factor*r
        H,W=blocks(x,X,V,A,q[i]*q[j])
        Rs=rot(pj-ph-w*tau)
        entries.append((j,tau,H,H@Rs,W@Rs))
    return a,entries


def modal_matrix(k,m,w,groups,rows):
    n=len(groups)
    const=np.kron(np.eye(n),w*w*(J@J)).astype(complex)
    rate=np.kron(np.eye(n),2*w*J)
    pairs=[]
    for ir,row in enumerate(rows):
        ii=slice(3*ir,3*ir+3)
        for j,t,H,Hs,Ws in row:
            jr,offset=divmod(j,m)
            jj=slice(3*jr,3*jr+3)
            const[ii,ii]-=H
            phase=np.exp(2j*np.pi*k*offset/m)
            pairs.append((ii,jj,t,phase*(Hs-Ws@(w*J)),-phase*Ws))
    unit=np.eye(3*n)
    def mat(z):
        zs=np.atleast_1d(z).astype(complex)
        v=const[None,:,:]+zs[:,None,None]*rate[None,:,:]+(zs**2)[:,None,None]*unit
        for ii,jj,t,B,C in pairs:
            v[:,ii,jj]+=np.exp(-zs*t)[:,None,None]*(B+zs[:,None,None]*C)
        return v
    return mat


def controls():
    x=np.array([2.,0,0]); X=np.array([0.,0,0]); z=np.zeros(3)
    H,W=blocks(x,X,z,z,1)
    # A radial displacement differentiates f(d)=d/(1+d²)^(3/2).
    # A transmitter speed toward x changes 1/(1-v_x).
    expectedH=np.diag([-7/5**2.5,5**-1.5,5**-1.5])
    expectedW=np.diag([2/5**1.5,0,0])
    err=max(float(np.max(abs(H-expectedH))),float(np.max(abs(W-expectedW))))
    assert err<5e-15
    r,b=1.7,.62
    a,_=ledger(np.array([[r,0,.25],[r,np.pi/2+b*np.sqrt(2),.25]]),[1,-1],b/r,0)
    exact=-np.array([r,-r,0])/((1+2*r*r)**1.5*(1+b/np.sqrt(2)))
    moving=float(np.max(abs(a-exact)))
    assert moving<1e-14
    # Delayed vertical two-body derivative about a prescribed planar stationary pair:
    # antisymmetric z gives lambda² = f*(1+exp(-2lambda)); positive real root for like.
    c=np.array([[1.,0,0],[1.,np.pi,0]])
    _,row=ledger(c,[1,1],0.,0)
    M=modal_matrix(1,2,0.,[0],[row])
    val=brentq(lambda l:l*l-(1+np.exp(-2*l))/5**1.5,.001,1.,xtol=1e-15)
    derr=abs(M(val)[0,2,2]);assert derr<1e-13
    print(json.dumps(dict(controls='pass',static_derivative_error=err,moving_delay_error=moving,
                          antisymmetric_vertical_matrix_error=float(derr))),flush=True)


def roots_for(family,sol):
    cyl=np.array(sol['cyl']); q=np.array(sol['signs']); w=sol['w']; m=family[1]
    groups=list(range(0,len(q),m))
    if len(q)%m or family[0] not in ('ring','rims'):
        raise ValueError('unsupported cyclic layout')
    all_rows=[ledger(cyl,q,w,i) for i in range(len(q))]
    needs=np.column_stack([-w*w*cyl[:,0],np.zeros((len(q),2))])
    rel=float(np.max(np.linalg.norm(np.array([a for a,row in all_rows])-needs,axis=1))/(w*w*max(cyl[:,0])))
    out=[]
    for k in range(m//2+1):
        M=modal_matrix(k,m,w,groups,[all_rows[i][1] for i in groups])
        def det(zs):
            values=np.atleast_1d(zs)
            return np.linalg.det(M(values))/(1+abs(values))**(6*len(groups))
        # Rectangular contour at positive real part avoids rotational and translation zeros.
        def count(n):
            xl,xr,y=.002,3.,4.
            corners=[xl-1j*y,xr-1j*y,xr+1j*y,xl+1j*y,xl-1j*y]
            z=np.concatenate([np.linspace(a,b,n,endpoint=False) for a,b in zip(corners,corners[1:])])
            ds=det(z)
            steps=np.angle(np.roll(ds,-1)/ds)
            return int(np.rint(sum(steps)/(2*np.pi))),float(np.max(abs(steps)))
        count1,step1=count(600)
        count2,step2=count(1200)
        found={}
        def f(x):
            ds=det(complex(*x))[0]
            return [ds.real,ds.imag]
        for re in [.06,.35,.8,1.5]:
            for im in [-2.,-1.25,-.7,-.25,.15,.55,1.,1.6,2.5]:
                result=root(f,[re,im],tol=1e-9)
                z=complex(*result.x)
                if not result.success or not (.002<z.real<3. and abs(z.imag)<4.):
                    continue
                matrix=M(z)[0]
                _,sing,vh=np.linalg.svd(matrix)
                if sing[-1]>1e-8:
                    continue
                v=vh[-1].conj()
                axial=float(np.linalg.norm(v[2::3])/np.linalg.norm(v))
                found[(round(z.real,6),round(z.imag,6))]=[z.real,z.imag,axial,float(sing[-1])]
        out.append(dict(k=k,count_coarse=count1,count_fine=count2,max_phase_coarse=step1,
                        max_phase_fine=step2,roots=sorted(found.values(),reverse=True)))
    return dict(family=family,pars=sol['pars'],w=w,independent_relative_balance=rel,mode_records=out)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['controls','scan'])
    p.add_argument('--workers',type=int,default=5)
    p.add_argument('--max-members',type=int,default=24)
    args=p.parse_args()
    controls()
    if args.mode=='controls':
        return
    jobs=[]
    for line in (OUT/'family-search-14.jsonl').open():
        r=json.loads(line); f=r['family']
        if f[0] not in ['ring','rims'] or not f[2] or f[-1]!=0:continue
        sol=sorted((s for s in r['roots'] if s['defect']<1e-10 and len(s['signs'])<=args.max_members),
                   key=lambda s:s['pars'][-1])
        # Near-decoupled very widely separated rims can give small relative defects
        # without an isolated zero. Take only the shortest positive separation.
        if sol:
            jobs.append((f,sol[0]))
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'mode-search-{args.max_members}.jsonl').open('w',buffering=1) as handle:
        fut=[ex.submit(roots_for,*j) for j in jobs]
        from concurrent.futures import as_completed
        for i,job in enumerate(as_completed(fut)):
            rec=job.result()
            handle.write(json.dumps(rec)+'\n')
            print(i+1,len(jobs),rec['family'],flush=True)


if __name__=='__main__':
    main()
