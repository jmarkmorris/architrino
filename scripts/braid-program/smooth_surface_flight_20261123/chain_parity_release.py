"""Free nonlinear releases of finite odd chains from inversion-preserving mode histories."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor,as_completed

import numpy as np
from scipy.signal import find_peaks

from search import OUT,PTR
from chain_parity import charge
from separated_release import evolve

LIB=ctypes.CDLL(str(OUT/'chain-overlap-r2.dylib'))
LIB.chain_dense_release.argtypes=[ctypes.c_int,PTR,PTR,PTR,ctypes.c_double,PTR,ctypes.c_double,
        ctypes.c_double,ctypes.c_int,ctypes.c_int,ctypes.c_double,PTR,PTR,PTR,PTR]
LIB.chain_dense_release.restype=ctypes.c_int


def advance(x,q,amplitude,alpha,nu,h,T,stride):
    n=len(q);steps=round(T/h);ns=steps//stride+4
    cyl=np.zeros((n,3));cyl[:,2]=x
    im=np.zeros((n,10));im[:,:3]=amplitude.imag
    y=np.zeros((ns,n,6));t=np.zeros(ns);field=np.zeros((n,3));d=np.zeros(11)
    status=LIB.chain_dense_release(n,cyl,im,np.ascontiguousarray(q,float),nu,np.ascontiguousarray(amplitude.real),
                  alpha,h,steps,stride,0.,y,t,field,d)
    nout=int(d[1])
    if nout==0:raise RuntimeError(['unavailable initial history',status])
    return status,t[:nout],y[:nout],field,d


def controls():
    # One point with a complex rotating perturbation must become exactly affine.
    amp=np.array([[.04+.02j,-.03+.05j,.07-.03j]])
    st,t,y,_,_=advance(np.array([.75]),[1.],amp,.2,.312,.016,8.,2)
    x0=np.array([0.,0.,.75])+amp[0].real;v0=.2*amp[0].real-.312*amp[0].imag
    error=np.max(abs(y[:,0,:3]-x0-t[:,None]*v0))
    assert st==0 and error<1e-13
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    x=np.array([-r,0.,r]);q=np.array([1.,-1.,1.]);amp=np.zeros((3,3),complex)
    st,t,y,_,d=advance(x,q,amp,0.,0.,.66,6.6,1)
    estatic=np.max(abs(y-y[0]))
    assert estatic<1e-13 and d[8]>0
    # Nonlinear mirrored triple using a separately bracketed disjoint-delay replay,
    # after the independent exact affine and stationary controls above.
    amp[0]=[.006+.002j,.003+.001j,.005-.004j];amp[2]=-amp[0]
    st,t,y,_,d=advance(x,q,amp,.3,.7,.01,25.,5)
    cyl=np.zeros((3,3));cyl[:,2]=x
    status,ts,ref,_=evolve(cyl,q,0.,amp,.3,.7,.01,2500,5,5.,0.)
    cross=np.max(abs(y-ref))
    assert st==status==0 and np.max(abs(t-ts))==0 and cross<1e-10
    print(json.dumps(dict(controls='pass',analytic_affine_error=error,exact_static_overlap_error=estatic,
                          disjoint_history_comparison=cross)),flush=True)


def nonlinear(geometry,direction,mode,scale,phase,h,T):
    m=geometry['m'];n=2*m+1;x=np.array(geometry['positions'],float)
    gap=float(geometry['minimum_gap']);x=np.r_[-x[::-1],0.,x]
    signs=np.array([charge(j) for j in range(-m,m+1)])
    alpha,nu=mode['real'],mode['imag']
    coeff=np.array(mode['vector_re'])+1j*np.array(mode['vector_im'])
    coeff*=np.exp(1j*phase)*scale*gap/np.max(abs(coeff))
    v=np.r_[-coeff[::-1],0j,coeff]
    amp=np.zeros((n,3),complex);amp[:,2 if direction=='axial' else 0]=v
    st,t,y,a,d=advance(x,signs,amp,alpha,nu,h,T,max(1,round(.035/h)))
    ref=np.zeros((n,3));ref[:,2]=x
    delta=y[:,:,:3]-ref
    sym=np.max(np.linalg.norm(y[:,:,:3]+y[:,::-1,:3],axis=2),axis=1)/gap
    growth=np.max(np.linalg.norm(delta,axis=2),axis=1)/gap
    predicted=(np.exp((alpha+1j*nu)*t)[:,None,None]*amp[None,:,:]).real
    cloud=scale*np.exp(alpha*t)
    sample=(cloud>=3*scale)&(cloud<min(.001,100*scale))&(t>max(x)-min(x)+.01)
    early=float(np.max(np.linalg.norm(delta[sample]-predicted[sample],axis=2)/gap/cloud[sample,None])) if np.any(sample) else None
    # Sign reversals of labeled intermember gaps measure actual axial interchanges.
    ii,jj=np.triu_indices(n,1);seps=y[:,ii,2]-y[:,jj,2]
    reversals=np.sum(seps[:-1]*seps[1:]<0,axis=0)
    radius=np.max(np.linalg.norm(y[:,:,:3],axis=2),axis=1)
    speed=np.max(np.linalg.norm(y[:,:,3:],axis=2),axis=1)
    peaks=find_peaks(radius,prominence=.005*gap)[0]
    exits={}
    for cut in [.001,.01,.1,1.]:
        hits=np.flatnonzero(growth>=cut)
        if len(hits):
            i=hits[0];exits[str(cut)]=float(t[i] if i==0 else np.interp(cut,growth[i-1:i+1],t[i-1:i+1]))
    tag=f'chain-parity-{n}-{direction}-{scale}-{phase}-{h}'
    np.savez_compressed(OUT/(tag+'.npz'),t=t,x=y[:,:,:3],v=y[:,:,3:],growth=growth,radius=radius,speed=speed,symmetry=sym)
    return dict(tag=tag,n=n,direction=direction,scale=scale,phase=phase,h=h,status=st,final_t=t[-1],
                exits=exits,normalized_early_error=early,symmetry_error=max(sym),speed_at_end=speed[-1],
                peak_radii=radius[peaks][-12:].tolist(),peak_times=t[peaks][-12:].tolist(),
                axial_label_crossings=int(sum(reversals)),max_crossings_per_pair=int(max(reversals)),
                initial_radius=radius[0],max_radius=max(radius),end_radius=radius[-1],
                within_stage_roots=int(d[8]),exact_coincidences=int(d[9]),min_gap=d[10],
                Dmin=d[2],max_root_defect=d[3],rows=int(d[6]))


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','screen','refine'])
    p.add_argument('--workers',type=int,default=5);args=p.parse_args();controls()
    if args.mode=='controls':return
    geos={r['n']:r for l in (OUT/'chain-parity-balance-10.jsonl').open() if (r:=json.loads(l))['balance']}
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'chain-parity-release-{args.mode}.jsonl').open('w',buffering=1) as out:
        jobs=[]
        for line in (OUT/'chain-parity-modes-10.jsonl').open():
            rec=json.loads(line);n=rec['n'];di=rec['direction']
            if n not in [5,7,9,11,15,21] or not rec['modes']:continue
            trials=[(1e-5,0.,.008),(1e-5,1.7,.008),(1e-6,0.,.008)] if args.mode=='screen' else [(1e-5,0.,.004),(1e-5,0.,.002)]
            for scale,ph,h in trials:
                jobs.append(ex.submit(nonlinear,geos[n],di,rec['modes'][0],scale,ph,h,180.))
        for i,f in enumerate(as_completed(jobs)):
            r=f.result();out.write(json.dumps(r)+'\n')
            print(i+1,len(jobs),r['tag'],r['status'],r['final_t'],flush=True)


if __name__=='__main__':main()
