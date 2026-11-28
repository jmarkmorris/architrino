"""Point-solver drift after the free pairs finish sampling their curved source histories."""
import argparse
import concurrent.futures
import json
import numpy as np
from prepare import DATA
from staged import make_paths,offsets
from eom_runs import run_paths,BINARY


def invariant(x,v):
    leader=x[:,::2];trail=x[:,1::2];velocity=v[:,::2]
    u=np.linalg.norm(velocity,axis=-1);z=leader-trail;p=velocity-v[:,1::2]
    D=np.einsum('tpi,tpi->tp',z,velocity)/u
    A=u*u-1
    rho2=np.maximum(0,np.sum(z*z,axis=-1)-D*D)
    disc=np.sqrt(D*D-A*rho2)
    l=(u*D+disc)/A;s=(u*D-disc)/A
    return .5*np.sum(p*p,axis=-1)+1/np.sqrt(1+l*l)-1/np.sqrt(1+s*s)


def run_case(item):
    h,r,noise,eta,t,model=item
    folder=DATA/'solver-refinement'
    tag=f'{model}-r{r:g}-h{h:g}-eta{eta:g}-j{noise:g}-T{t:g}'
    filename=folder/(tag+'.json')
    if filename.exists():return
    pats=make_paths(r,t,.5,offsets(6719,noise),tail_fraction=eta)
    out,x,v,a,clock=run_paths(tag,r,pats,False,t,h)
    tt=np.array([0]+[float(s['end'])for s in out['publishedExtensions'][0]['segments']])
    H=invariant(x,v);ds=np.linalg.norm(x[:,::2]-x[:,1::2],axis=-1)
    minj=np.flatnonzero(tt>=5)[0]
    applied=a[:,::2,:]-a[:,1::2,:]
    signed=np.sum((v[:,::2]-v[:,1::2])*np.pad(applied,((0,1),(0,0),(0,0)),mode='edge'),axis=-1)
    # Integral p.Hessian(V).p = [p.grad V]+integral |grad V|².
    quadrature=(np.sum(np.sum(applied[minj:]**2,axis=-1),axis=0)*h-signed[-1]+signed[minj])/2
    row=dict(h=h,radius=r,noise=noise,eta=eta,accepted=tt[-1],status=out['status'],halt=out['halt']['code'],binary=str(BINARY),
        build=out['resolvedModel']['build'],H5=H[minj].tolist(),Hend=H[-1].tolist(),energy_shift=(H[-1]-H[minj]).tolist(),
        predicted_shift_over_h=quadrature.tolist(),observed_shift_over_h=((H[-1]-H[minj])/h).tolist(),
        gaps_min=ds.min(axis=0).tolist(),gaps_max=ds.max(axis=0).tolist(),seconds=clock)
    np.savez_compressed(folder/(tag+'.npz'),time=tt,x=x,v=v,H=H)
    filename.write_text(json.dumps(row,indent=1));print(tag,row['gaps_min'][0],row['gaps_max'][0],row['seconds'],flush=True)


def controls():
    # Axial, affine pair with constant instantaneous separation has the exact simple potential.
    x=np.array([[[2.,0,0],[0.,0,0]]]);v=np.array([[[2.,0,0],[2.,0,0]]])
    assert abs(invariant(x,v)[0,0]-(1/np.sqrt(5)-3/np.sqrt(13)))<1e-15
    print('Independent exact axial affine invariant value passed.',flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('job',choices=['controls','coarse','fine','extrapolate']);a=p.parse_args()
    if a.job=='controls':return controls()
    (DATA/'solver-refinement').mkdir(exist_ok=True)
    hs={'coarse':[.1,.05,.025],'fine':[.0125,.00625],'extrapolate':[.003125]}[a.job]
    tasks=[(h,160.,0.,0.,85.,'fixed') for h in hs]
    with concurrent.futures.ProcessPoolExecutor(1) as pool:list(pool.map(run_case,tasks))
if __name__=='__main__':main()
