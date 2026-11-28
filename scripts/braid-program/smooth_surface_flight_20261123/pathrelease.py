"""Unconstrained releases of inclined or winding histories, including thin toroidal meridians."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import ctypes
import json
import numpy as np
from scipy.spatial.distance import pdist
from nonrigid import OUT,PTR,PI,path,whole
from release import LIB,controls as original_controls
from multirelease import metrics
LIB.release_paths.argtypes=LIB.release.argtypes+[ctypes.c_int,PTR,ctypes.c_double,ctypes.c_double,
                        ctypes.c_double,ctypes.c_double,ctypes.c_double]
LIB.release_paths.restype=ctypes.c_int


def simulate(c,q,kind,R,rate,b,kick,gamma,h,steps,stride,retention,stop=0.):
    c,q,kick=[np.ascontiguousarray(v,float) for v in [c,q,kick]]
    n=len(q);ns=steps//stride+3
    y=np.zeros((ns,n,6));t=np.zeros(ns);a=np.zeros((n,3));diag=np.zeros(8)
    status=LIB.release_paths(n,np.zeros((n,3)),q,0.,kick,gamma,h,steps,stride,y,t,a,diag,
                           kind,c,R,rate,b,retention,stop)
    nout=int(diag[1])
    if not nout:raise RuntimeError([status,diag.tolist()])
    return status,t[:nout],y[:nout],a,diag


def controls():
    original_controls()
    # A lone member with any strictly subwake old trajectory has an exactly affine future.
    c=np.array([[.3,.512,1.,-.8,.27,0,0,0,0,0]])
    phase=path(c,1,[0]);R,rate=1.4,.25
    status,t,y,a,diag=simulate(c,[1],1,R,rate,.4,np.zeros((1,3)),.3,.035,400,4,1.2)
    ref=R*phase[0][0,0]+t[:,None]*rate*phase[1][0,0]
    err=float(np.max(abs(y[:,0,:3]-ref)))
    assert status==0 and err<1e-12
    # Analytic stationary triple, including long post-release propagation on a rolling history.
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)));c=np.zeros((3,10));c[:,0]=[r,0,-r]
    status,t,y,_,d=simulate(c,[1,-1,1],0,1.,0.,0.,np.zeros((3,3)),.3,.02,600,5,2.3)
    static=float(np.max(abs(y-y[0])));assert status==0 and static<1e-13
    short,*_=simulate(c,[1,-1,1],0,1.,0.,0.,np.zeros((3,3)),.3,.02,600,5,.2)
    assert short==5
    print(json.dumps(dict(controls='pass',free_torus_tangent_error=err,rolling_static_error=static,
                     short_history_status=short)),flush=True)


def screen_nonrigid(rec,div):
    kind,R,rate,c,q=rec['kind'],rec['R'],rec['rate'],np.array(rec['coefs']),np.array(rec['signs'])
    fam=rec['family'];period=2*PI*R/rate
    h=min(period/div,rec['min_gap_lower']*R/8);steps=int(np.ceil(2*period/h));stride=max(1,int(period/h/200))
    status,t,y,first,diag=simulate(c,q,kind,R,rate,rec['speed_upper'],np.zeros((6,3)),0.,h,steps,stride,8*R,0.)
    x=y[:,:,:3];rho=np.linalg.norm(x[:,:,:2],axis=2);z=x[:,:,2]
    if fam[0]=='sphere':normal=np.max(abs(np.hypot(rho,z)/R-1),axis=1)
    elif fam[0]=='oblate':normal=np.max(abs(np.hypot(rho,z/.6)/R-1),axis=1)
    else:normal=np.max(abs(np.hypot(rho-R,z)/(R*c[0,4])-1),axis=1)
    nominal=R*path(c,kind,t*rate/R)[0]
    defect=np.max(np.linalg.norm(x-nominal,axis=2),axis=1)/R
    tag='-'.join(str(v) for v in [*fam,div])
    np.savez_compressed(OUT/f'path-release-{tag}.npz',t=t,x=x,v=y[:,:,3:],normal=normal,nominal=nominal)
    return dict(tag=tag,family=fam,pars=rec['pars'],period=period,status=status,dt=h,final_t=t[-1],
                residual_rms=rec['rms_relative'],surface=metrics(t,normal),path=metrics(t,defect),
                Dmin=diag[2],max_root_defect=diag[3],certified_speed=diag[4],generated=int(diag[7]))


def thin(n,R,a,refine,eps,phase_case='triplet'):
    # Three pairs occupy disjoint meridian planes at 0°,120°,240° on the same ring torus.
    c=[]
    for j in range(n//2):
        ph=2*PI*j/3;theta=-2*PI*j/3 if phase_case=='triplet' else .28+1.31*j
        for k in range(2):c.append([ph,theta+k*PI,0.,1.,a/R,0.,0.,0.,0.,0.])
    c=np.array(c);q=np.tile([1.,-1.],n//2)
    w=np.sqrt(2/(1+4*a*a)**1.5)
    rate=w*R;b=w*a;P=2*PI/w
    # Step is shorter than the local partner delay and the oscillation period.
    h=min(P/(500*refine),.65*a/refine)
    tlimit=max(4*P,min(600*P,.4/a))
    steps=int(np.ceil(tlimit/h));stride=max(1,int(P/h/80))
    rng=np.random.default_rng(18417)
    kick=rng.normal(size=(n,3));kick-=np.mean(kick,axis=0);kick*=eps*a/np.max(np.linalg.norm(kick,axis=1))
    st,t,y,initial,d=simulate(c,q,1,R,rate,b,kick,.3,h,steps,stride,6*R+2*P,.25)
    x=y[:,:,:3];v=y[:,:,3:];rho=np.linalg.norm(x[:,:,:2],axis=2)
    normal=np.max(abs(np.hypot(rho-R,x[:,:,2])/a-1),axis=1)
    mid=(x[:,::2]+x[:,1::2])/2
    local=(x[:,::2]-x[:,1::2])/2
    vrel=(v[:,::2]-v[:,1::2])/2
    radius=np.linalg.norm(local,axis=2)
    ep=np.column_stack([np.cos(c[::2,0]),np.sin(c[::2,0]),np.zeros(n//2)])
    ephi=np.column_stack([-ep[:,1],ep[:,0],ep[:,2]])
    radial=np.sum(local*ep,axis=2)
    angle=np.unwrap(np.arctan2(local[:,:,2],radial),axis=0)
    turns=(angle-angle[0])/(2*PI)
    local_error=np.max(abs(radius/a-1),axis=1)
    shift=np.max(np.linalg.norm(mid-R*ep,axis=2),axis=1)/a
    normal_to_plane=np.max(abs(np.sum(local*ephi,axis=2)),axis=1)/a
    ang_momentum=np.linalg.norm(np.cross(local,vrel),axis=2)
    tag=f'thin-{n}-{R}-{a}-{refine}-{eps}-{phase_case}'
    np.savez_compressed(OUT/f'{tag}.npz',t=t,x=x,v=v,normal=normal,local_radius=radius,
                        midpoint=mid,turns=turns,angular_area_rate=ang_momentum)
    cross=metrics(t,normal)
    turn_at={}
    for threshold,tt in cross['crossings'].items():
        turn_at[threshold]=[float(np.interp(tt,t,turns[:,j])) for j in range(n//2)]
    return dict(tag=tag,n=n,major=R,tube=a,omega=w,period=P,dt=h,eps=eps,phase_case=phase_case,
        refine=refine,status=st,final_t=t[-1],turns_final=turns[-1].tolist(),
        tube_error=cross,turns_at_threshold=turn_at,local_radius=metrics(t,local_error),
        pair_centre_shift_in_tube=metrics(t,shift),meridian_plane_error=metrics(t,normal_to_plane),
        first_acceleration=initial.tolist(),Dmin=d[2],max_root_defect=d[3],speed_bound=d[4],
        min_delay=d[5],rows=int(d[6]),generated=int(d[7]))


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','nonrigid','thin','deep'])
    p.add_argument('--workers',type=int,default=5);args=p.parse_args();controls()
    if args.mode=='controls':return
    if args.mode=='nonrigid':
        records=[json.loads(l) for l in (OUT/'nonrigid-14.jsonl').open()]
        best=[min((s for r in records for s in r['best'] if s['family'][0]==surf),key=lambda s:s['rms_relative']) for surf in ['sphere','oblate','torus']]
        jobs=[(r,div) for r in best for div in [500,1000,2000]];fn=screen_nonrigid
    elif args.mode=='thin':
        jobs=[(n,R,a,1,0.) for n in [2,6] for R in [1.22,3.,8.,20.] for a in [.15,.075,.03,.01,.003]]
        fn=thin
    else:
        jobs=[(6,R,a,ref,eps) for R in [8.,20.,40.] for a in [.01,.003,.001] for ref,eps in [(1,1e-4),(2,0.),(2,1e-4)]]
        jobs.extend((2,8.,a,r,0.) for a in [.01,.003,.001] for r in [1,2])
        fn=thin
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'pathrelease-{args.mode}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(fn,*j) for j in jobs]
        for i,f in enumerate(as_completed(fs)):
            rec=f.result();dest.write(json.dumps(rec)+'\n');print(i+1,len(jobs),rec['tag'],rec['status'],flush=True)


if __name__=='__main__':
    main()
