"""Six finite-gap members on one sphere, with a shared remote stationary past per pair."""
import argparse
import os
import itertools
import json
import numpy as np
from prepare import DATA
from eom_runs import BINARY,run_paths

W=10.
U=2.
GAP=1.6431157622

def basis(j):
    phi=j*2*np.pi/3
    return np.array([np.cos(phi),np.sin(phi),0.]),np.array([-np.sin(phi),np.cos(phi),0.]),np.array([0.,0.,1.])


def offsets(seed,noise):
    rng=np.random.default_rng(seed)
    return rng.uniform(-noise,noise,size=(6,2))


def path(t,i,r,changes,planar=False,tail_fraction=0.):
    t=np.asarray(t,dtype=float)
    e,h,n=basis(i//2)
    a=GAP*(.5-i%2)
    dv,dz=changes[i]
    z=np.clip((t+2*W)/W,0,1)
    ease=z*z*(3-2*z)
    ease_d=6*z*(1-z)/W
    center=-4*W+2*W*(2*z*z-z**3)
    center_d=2*(4*z-3*z*z)
    # Endpoint-preserving signed time for the independent longitudinal and transverse change.
    adjusted=-W*ease+W*(z**3-z*z)
    adjusted_d=-W*ease_d+3*z*z-2*z
    before=t < -W
    s=np.where(before,center+a*(tail_fraction+(1-tail_fraction)*ease)+dv*adjusted,2*t+a+dv*t)
    ds=np.where(before,center_d+a*(1-tail_fraction)*ease_d+dv*adjusted_d,2+dv)
    b=np.where(before,dz*adjusted,dz*t)
    db=np.where(before,dz*adjusted_d,dz)
    if planar:
        return r*e+s[...,None]*h+b[...,None]*n,ds[...,None]*h+db[...,None]*n
    ca=np.cos(s/r)[...,None];sa=np.sin(s/r)[...,None]
    cb=np.cos(b/r)[...,None];sb=np.sin(b/r)[...,None]
    plane=e*ca+h*sa
    return r*(cb*plane+sb*n),cb*(-sa*e+ca*h)*ds[...,None]+(-sb*plane+cb*n)*db[...,None]


def make_paths(r,t,mesh,changes,planar=False,tail_fraction=0.):
    nodes=np.r_[-(5*r+6*t+100),np.linspace(-2*W,0,round(2*W/mesh)+1)]
    rows=[]
    for i in range(6):
        x,v=path(nodes,i,r,changes,planar,tail_fraction)
        cc=[]
        for j,dt in enumerate(np.diff(nodes)):
            delta=x[j+1]-x[j]
            c=np.stack((x[j],v[j],3*delta/dt**2-(2*v[j]+v[j+1])/dt,-2*delta/dt**3+(v[j]+v[j+1])/dt**2),axis=1)
            cc.append(dict(start=str(nodes[j]),end=str(nodes[j+1]),coefficients=c.astype(str).tolist(),
                      positionErrors=['1e-9']*3,velocityErrors=['1e-9']*3))
        rows.append(dict(pathId=f'p{i}',charge=str(1-2*(i%2)),history=dict(kind='cubic',segments=cc)))
    return rows


def controls():
    random=offsets(6719,.012)
    for i in range(6):
        for t in [-22.,-20.,-17.,-10.,-4.,0.]:
            x,v=path(t,i,250.,random)
            assert abs(x@x-250**2)<4e-10 and abs(x@v)<2e-12
            d=1e-5
            fd=(path(t+d,i,250.,random)[0]-path(t-d,i,250.,random)[0])/(2*d)
            assert np.linalg.norm(v-fd)<6e-6,(i,t,v,fd)
        assert np.linalg.norm(path(-21,i,250.,random)[0]-path(-21,i^1,250.,random)[0])==0
    paths=make_paths(250.,1.,.5,np.zeros((6,2)),True)
    out,x,v,a,_=run_paths('staged-affine-control',250.,paths,False,.02,.01)
    assert out['status']=='completed'
    d=GAP;l=d/(U-1);s=d/(U+1)
    f=lambda z:z/(1+z*z)**1.5
    for j in range(3):
        _,h,_=basis(j)
        assert np.linalg.norm(a[0,2*j])<4e-10
        assert np.linalg.norm(a[0,2*j+1]-(f(s)/(U+1)-f(l)/(U-1))*h)<4e-9,(j,a[0,2*j+1])
    (DATA/'staged-controls.json').write_text(json.dumps(dict(samples=36,flat_leader_peak=float(np.max(abs(a[0,::2]))),
                flat_trailer_expected=f(s)/(U+1)-f(l)/(U-1)),indent=2))
    print('Known planar affine finite-gap pair acceleration, zero leader and curved common-site past controls passed.',flush=True)


def case(job):
    r,noise,seed,m,t,h,mesh,*tail=job
    fraction=tail[0] if tail else 0.
    changes=offsets(seed,noise)
    tag=f'staged_R{r:g}_j{noise:g}_s{seed}_m{int(m)}_T{t:g}_h{h:g}_a{mesh:g}'
    if fraction:tag+=f'_tail{fraction:g}'
    folder=DATA/os.environ.get('ARCHITRINO_SIX_STAGED_FOLDER','staged')
    folder.mkdir(exist_ok=True)
    fname=folder/(tag+'.json')
    if fname.exists():return
    paths=make_paths(r,t,mesh,changes,tail_fraction=fraction)
    out,x,v,a,sec=run_paths(tag,r,paths,m,t,h)
    case=dict(binary=str(BINARY),build=out['resolvedModel']['build'],radius=r,noise=noise,tail_fraction=fraction,seed=seed,surface=m,T=t,h=h,past_h=mesh,status=out['status'],halt=out['halt']['code'],seconds=sec)
    if len(x):
        tt=np.array([0]+[float(p['end']) for p in out['publishedExtensions'][0]['segments']])
        pairs=np.linalg.norm(x[:,::2]-x[:,1::2],axis=-1)
        others=np.array([np.linalg.norm(x[:,i]-x[:,j],axis=-1)for i,j in itertools.combinations(range(6),2)if i//2!=j//2])
        peaks=[np.flatnonzero((p[1:-1]>p[:-2])&(p[1:-1]>=p[2:]))+1 for p in pairs.T]
        d=np.max(abs(np.linalg.norm(x,axis=2)/r-1),axis=1)
        k=np.flatnonzero(d>=.01)
        case.update(accepted=float(tt[-1]),pair_min=pairs.min(0).tolist(),pair_max=pairs.max(0).tolist(),
                    maxima_times=[tt[k].tolist()for k in peaks],other_min=float(np.min(others)),final_deviation=float(d[-1]),
                    sphere_exit=float(tt[k[0]]) if len(k) else None,leader_bend=float(np.max(abs(v[:,::2]-v[0,::2]))))
        np.savez_compressed(fname.with_suffix('.npz'),time=tt,x=x,v=v)
    fname.write_text(json.dumps(case,indent=2))
    print(tag,case['status'],case.get('accepted'),flush=True)


def main():
    import concurrent.futures
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['controls','survey','distinct','one'])
    p.add_argument('--case',nargs=7)
    a=p.parse_args()
    if a.mode=='controls':return controls()
    (DATA/'staged').mkdir(exist_ok=True)
    if a.mode=='one':
        r,j,s,m,t,h,mesh=a.case
        return case((float(r),float(j),int(s),bool(int(m)),float(t),float(h),float(mesh)))
    cases=[(r,j,s,m,85.,h,.5)for r,j,s,m,h in itertools.product([160.,320.],[0.,.012],[6719],[False,True],[.1,.05])]
    if a.mode=='distinct':
        cases=[(r,.012,s,m,85.,h,.5,1.) for r,s,m,h in itertools.product([160.,320.],[6719,6720],[False,True],[.1,.05])]
    with concurrent.futures.ProcessPoolExecutor(2) as pool:
        list(pool.map(case,cases))
if __name__=='__main__':main()
