"""Free traveling neutral-pair loops continued in a common horizontal plane."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed

import numpy as np
from scipy.optimize import least_squares
from choreo import OUT,PI,basis
from twisted_meridian import Problem,chart,pack,limits,field,controls
from tangent_surface_release import selected,convert
from tangent_surface_branch import chart as angles


def seed(H):
    z=next(z for z in selected(2,4) if z['kind']==2 and z['family']==[4,1,1,1])
    c,R,A,w,s,f,v=angles(2,2,np.array(z['pars']))
    C,_=convert(2,c,R,f,H)
    C[2]=0.;theta=np.arctan2(C[1,0],C[0,0]);ct,st=np.cos(theta),np.sin(theta)
    C[:2]=np.array([[ct,st],[-st,ct]])@C[:2];C[1,0]=0.
    delta=np.arctan2(C[0,2],C[0,1]);k=delta*np.arange(1,H+1)
    a=C[:,1::2].copy();b=C[:,2::2].copy();C[:,1::2]=a*np.cos(k)+b*np.sin(k);C[:,2::2]=-a*np.sin(k)+b*np.cos(k)
    return C,w,s


def solve(f,H,old=None):
    m,tw,flip,k=f;n=2*H+1;pro=Problem(f,H,4*H+13);FL,FH=limits(H,1)
    nfree=len(FL)-2*H;lo,hi=FL[:nfree],FH[:nfree];lo[0]=.55;hi[0]=85.;lo[1]=np.log(.00004)
    def ev(x):
        p=np.r_[x,np.zeros(2*H)];r,j=pro.evaluate(p)
        return r[:2*n],j[:2*n,:nfree]
    if old is None:
        C,w,s=seed(H)
        scales=[(.60,1.5,-.00002),(.82,.6,0.),(1.,1.,0.),(1.15,3.,.00004),(1.38,5.,0.),(.75,12.,0.),(1.,30.,0.),(1.70,1.,0.)]
    else:
        c,w,s,_=chart(old['H'],np.array(old['pars']),1)
        C=np.zeros((3,n));C[:,:c.shape[1]]=c;scales=[(1.,1.,0.)]
    ans=[]
    for sc,amp,spin in scales:
        c=C.copy();c[:,0]*=sc*(np.sin(PI/4)/np.sin(PI/m) if old is None else 1.);c[:,1:]*=amp
        x=pack(c,w,s+spin,1)[:nfree]
        x=np.clip(x,lo+1e-8,hi-1e-8)
        sol=least_squares(lambda v:ev(v)[0],x,jac=lambda v:ev(v)[1],bounds=(lo,hi),x_scale='jac',gtol=4e-13,ftol=4e-13,xtol=4e-13,max_nfev=130)
        p=np.r_[sol.x,np.zeros(2*H)];c,omega,spin,_=chart(H,p,1);t=2*PI*(np.arange(8*H+79)+.381)/(8*H+79)
        st,F,J,D=field(f,H,c,omega,spin,t,False)
        if st:continue
        B,V,A=basis(H,t);xx=B@c.T;dx=V@c.T;aa=omega**2*(A@c.T)
        aa[:,0]+=-2*spin*omega*dx[:,1]-spin*spin*xx[:,0];aa[:,1]+=2*spin*omega*dx[:,0]-spin*spin*xx[:,1]
        area=abs(np.sum((xx[:,0]-c[0,0])*np.roll(xx[:,1],-1)-xx[:,1]*np.roll(xx[:,0]-c[0,0],-1)))/(2*PI*c[0,1]**2)
        pmax=max(abs(sol.fun));interior=min(np.r_[sol.x-lo,hi-sol.x]);err=float(np.linalg.norm(F)/np.linalg.norm(aa))
        if area<.03 or D[0]<.035*c[0,1] or interior<5e-6:continue
        z=dict(family=f,H=H,pars=p.tolist(),omega=omega,spin=spin,amplitude=c[0,1],R=c[0,0],area_ratio=area,min_gap=D[0],residual=err,projected_max=pmax,interior=interior)
        if not any(max(abs(z['R']-j['R']),abs(z['omega']-j['omega']),abs(z['amplitude']-j['amplitude']))<1e-5 for j in ans):ans.append(z)
    ans.sort(key=lambda z:z['projected_max']);return dict(family=f,H=H,best=ans)


def main():
    a=argparse.ArgumentParser();a.add_argument('mode',choices=['controls','screen','extend']);a.add_argument('--workers',type=int,default=3);a.add_argument('--H',type=int,default=3);p=a.parse_args();controls()
    c,w,s=seed(3);assert max(abs(c[2]))==0 and c[0,1]>0 and abs(c[0,2])<1e-15
    print('Planar translated Fourier gauge and vertical invariance passed.',flush=True)
    if p.mode=='controls':return
    if p.mode=='screen':
        jobs=[((m,tw,1,k),3,None) for m in [3,4,5,6,8,10,12,16] for tw in ([-1,1] if m%2==0 else [1]) for k in range(m//2+1)]
        out=OUT/'planar-traveling-3.jsonl'
    else:
        z=[r for l in (OUT/f'planar-traveling-{p.H}.jsonl').open() for r in json.loads(l)['best'] if r['projected_max']<5e-6]
        jobs=[(tuple(r['family']),2*p.H,r) for r in z];out=OUT/f'planar-traveling-{2*p.H}.jsonl'
    with ProcessPoolExecutor(max_workers=p.workers) as ex,out.open('w',buffering=1) as handle:
        fs=[ex.submit(solve,*j) for j in jobs]
        for i,ft in enumerate(as_completed(fs)):
            r=ft.result();handle.write(json.dumps(r)+'\n')
            if i%12==0:print(i+1,len(fs),r['family'],[a['projected_max'] for a in r['best']],flush=True)
if __name__=='__main__':main()
