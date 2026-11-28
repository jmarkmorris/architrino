"""Small finite paired loops tangent to an exact catalogue surface at every phase."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from scipy.optimize import least_squares
from polar_path import OUT,PI,direct,controls as inherited
from choreo import basis
def frame(m,tw,offset,flip):
    a=2*PI*np.arange(m)/m;E=np.array([[aa,offset*aa+PI*s,flip**j] for j,aa in enumerate(a) for s in (0,1)])
    q=np.array([tw**j*(-1)**s for j in range(m) for s in (0,1)]);return E,q
def chart(kind,H,u):
    R,A,w=np.exp(u[:3]);spin=u[3];th=u[4];f=u[5] if kind else 1.;pos=6 if kind else 5
    g=R*(f if kind==2 else np.hypot(np.cos(th),f*np.sin(th)));rho=R*((1+f*np.cos(th)) if kind==2 else np.sin(th))
    c=np.zeros((2,2*H+1));c[0,0]=th;c[0,1]=A/g;c[0,3:]=A/g*u[pos:pos+2*H-2];c[1,1:]=A/rho*u[pos+2*H-2:]
    k=np.arange(1,H+1);arc=R*(f if kind==2 else 1);rmax=R*(1+f if kind==2 else 1.)
    speed=arc*w*sum(np.hypot(c[0,1::2],c[0,2::2])*k)+rmax*(abs(spin)+w*sum(np.hypot(c[1,1::2],c[1,2::2])*k))
    return c,R,A,w,spin,f,speed
def measure(kind,fam,H,u,Q,full=False):
    c,R,a,w,s,f,v=chart(kind,H,u);t=2*PI*(np.arange(Q)+(0.389 if full else 0))/Q;E,q=frame(*fam)
    rep=np.arange(len(q)) if full else [0]
    if v>.99:return None if full else np.full(3*(2*H+1),100+v)
    st,Y,req,field,d=direct(kind,c,E,q,rep,t,R,R*w,R*s,f)
    if st:return None if full else np.full(3*(2*H+1),100.)
    den=R*a*w*w
    if not full:
        proj=basis(H,t)[0].T/Q;proj[1:]*=2
        # Net mean is second order near neutral paired sites. Keep this balance
        # visible beside the oscillatory rows while auditing the unscaled field.
        v=(proj@Y[:,0,:])/den;v[0]/=max(a,.0002);return v.flatten()
    return dict(kind=kind,family=fam,H=H,pars=u.tolist(),R=R,flatten=f,amplitude=a,omega=w,spin=s,speed=v,
                rms=float(np.linalg.norm(Y)/np.linalg.norm(req)),peak=float(np.max(np.linalg.norm(Y,axis=2))/np.sqrt(np.mean(np.sum(req*req,axis=2)))),
                min_gap=R*d[0],min_D=d[1],area_proxy=abs(u[-(2*H)+1]),required=float(np.linalg.norm(req)/np.sqrt(Q*len(q))/R))
def bounds(kind,H):
    pos=6 if kind else 5;n=pos+4*H-2;lo=np.full(n,-2.8);hi=-lo
    lo[:5]=[np.log(.5),np.log(.00035),np.log(.80),-.025,.12];hi[:5]=[np.log(45),np.log(.30),np.log(2.2),.025,3.02]
    if kind:lo[5]=.12;hi[5]=.96
    return lo,hi
def init(kind,fam,H,src,amp,shape,sg):
    rho,z,major,tube,a=src;z=abs(z);R=np.hypot(rho,z);th=np.arctan2(rho,z);f=.68
    if kind==1:R=np.hypot(rho,z/f);th=np.arctan2(rho,z/f)
    if kind==2:R=major;f=tube/major;th=np.arctan2(z,rho-major)
    u=np.r_[np.log(R),np.log(a*amp),np.log(np.sqrt(2)),0.,th,([f] if kind else []),np.zeros(4*H-2)]
    u[-2*H]=shape;u[-2*H+1]=sg*np.sqrt(max(.08,1-shape*shape))
    lo,hi=bounds(kind,H);return np.clip(u,lo+1e-8,hi-1e-8)
def run(kind,fam,H,seed=None):
    lo,hi=bounds(kind,H);m=fam[0];samples=[]
    if seed is None:
        src1=[4.42296,1.94505,7.11675,3.32261,.003606]
        src2=[11.32753,5.47012,9.27239,5.84344,.000749]
        src3=[3.867,1.998,3.838,1.998,.006]
        for j,(src,amp,sk,sg) in enumerate([(src1,1.,.12,1),(src1,3.,-.42,-1),(src2,2.,-.18,1),(src3,2.5,.38,-1)]):
            samples.append(init(kind,fam,H,src,amp,sk,sg))
    else:
        a=np.array(seed['pars']);pos=6 if kind else 5;old=seed['H'];u=np.zeros(len(lo));u[:pos]=a[:pos]
        u[pos:pos+2*old-2]=a[pos:pos+2*old-2];u[pos+2*H-2:pos+2*H-2+2*old]=a[pos+2*old-2:];samples=[u]
    ans=[];Q=4*H+10
    for x in samples:
        fn=lambda u:measure(kind,fam,H,u,Q)
        z=least_squares(fn,x,bounds=(lo,hi),x_scale='jac',gtol=3e-11,xtol=3e-11,ftol=3e-11,max_nfev=100,diff_step=1e-5)
        r=measure(kind,fam,H,z.x,19+4*H,True)
        if r is None or r['min_gap']<.05*r['amplitude'] or r['area_proxy']<.055:continue
        r.update(projected_peak=float(max(abs(z.fun))),boundary=float(min(np.r_[z.x-lo,hi-z.x])))
        ans.append(r)
    ans.sort(key=lambda z:z['rms']);return dict(kind=kind,family=fam,H=H,best=ans[:3])
def main():
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['controls','screen','extend']);ap.add_argument('--workers',type=int,default=3);ap.add_argument('--H',type=int,default=1);ap.add_argument('--limit',type=int,default=30);a=ap.parse_args();inherited()
    fam=(4,-1,1,-1);u=init(2,fam,1,[2.,.5,1.75,.56,.03],1,0,1);c,R,A,w,s,f,v=chart(2,1,u)
    assert abs(c[0,1]*R*f-A)<1e-13 and abs(c[1,2]*R*(1+f*np.cos(c[0,0]))-A)<1e-13
    print('Tangential displacement normalization of both first harmonics passed.',flush=True)
    if a.mode=='controls':return
    if a.mode=='screen':
        jobs=[(kind,(m,tw,k,fl),1,None) for kind in [0,1,2] for m in [4,6,8,12,16,24] for k in sorted(set([0,1,m//4])) for tw in [-1,1] for fl in [-1,1]]
        dest=OUT/'meridian-catalogue-1.jsonl'
    else:
        rows=[z for l in (OUT/f'meridian-catalogue-{a.H}.jsonl').open() for z in json.loads(l)['best']]
        rows.sort(key=lambda z:z['rms']);chosen=[]
        for z in rows:
            if any(x['kind']==z['kind'] and x['family']==z['family'] for x in chosen):continue
            chosen.append(z)
            if len(chosen)>=a.limit:break
        H=a.H+1;jobs=[(z['kind'],tuple(z['family']),H,z) for z in chosen];dest=OUT/f'meridian-catalogue-{H}.jsonl'
    with ProcessPoolExecutor(max_workers=a.workers) as ex,dest.open('w',buffering=1) as f:
        fs=[ex.submit(run,*j) for j in jobs]
        for k,ft in enumerate(as_completed(fs)):
            r=ft.result();f.write(json.dumps(r)+'\n')
            if k%12==0:print(k+1,len(fs),r['kind'],r['family'],[z['rms'] for z in r['best']],flush=True)
if __name__=='__main__':main()
