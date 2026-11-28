"""Compare the crossing-quartet collocation with independently released histories."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import io
import json
from pathlib import Path
import subprocess
import tempfile
import numpy as np
from crossing_quartet import Spline


def preparation(curve, seed, epsilon):
    t=np.linspace(-1,0,curve.n+1)
    x,v,*_=curve.evaluate(t)
    s,w,*_=curve.evaluate(t+.5)
    pos=np.column_stack((x,s,-x,-s))
    vel=np.column_stack((v,w,-v,-w))/curve.T
    rng=np.random.default_rng(seed);a,b=rng.normal(size=(2,4))
    # Periodic smooth displacements and velocities on the whole supplied past.
    pos+=epsilon*(a*np.cos(2*np.pi*t[:,None])+b*np.sin(2*np.pi*t[:,None]))
    vel+=epsilon*2*np.pi/curve.T*(-a*np.sin(2*np.pi*t[:,None])+b*np.cos(2*np.pi*t[:,None]))
    return np.column_stack((t*curve.T,np.stack((pos,vel),axis=2).reshape(len(t),8)))


def call(binary,scratch,data,signs,mesh,cycles):
    with tempfile.TemporaryDirectory(dir=scratch) as folder:
        path=Path(folder)/'history.csv'
        np.savetxt(path,data,delimiter=',',fmt='%.17g')
        rp=subprocess.run([str(binary.resolve()),signs,str(path),str(mesh),str(cycles)],capture_output=True,text=True)
        if rp.returncode not in (0,3):raise RuntimeError(rp.stderr)
        return rp.returncode,np.loadtxt(io.StringIO(rp.stdout),delimiter=',',ndmin=2)


def controls(binary,scratch):
    # Exact static outer-positive triple; full pipeline includes past interpolation.
    d=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    t=np.linspace(-3,0,97)
    hist=np.column_stack([t,np.full(len(t),-d),0*t,0*t,0*t,np.full(len(t),d),0*t])
    st,y=call(binary,scratch,hist,'+-+',256,2)
    assert st==0 and np.max(abs(y[:,1::2]-[-d,0,d]))<4e-13
    # Any one-member strictly subwake prescribed periodic past gives zero future acceleration.
    t=np.linspace(-4,0,129);x=.2*np.sin(np.pi*t/2);v=.1*np.pi*np.cos(np.pi*t/2)
    st,y=call(binary,scratch,np.column_stack((t,x,v)),'+',128,1)
    assert st==0 and max(abs(y[:,1]-y[:,0]*v[-1]))<5e-13
    print('Static signed triple and exact free tangent to a periodic one-member history passed',flush=True)


def release(args):
    binary,scratch,source,mesh,seed,eps,cycles=args
    rec=json.loads(source.read_text().splitlines()[-1]);m=Spline(np.asarray(rec['vector']))
    st,y=call(binary,scratch,preparation(m,seed,eps),'+--+',mesh,cycles)
    x=y[:,1::2];t=y[:,0];v=y[:,2::2];T=m.T
    pp=m.evaluate(t/T)[0];qq=m.evaluate(t/T+.5)[0]
    reference=np.column_stack((pp,qq,-pp,-qq))
    amp=rec['range'][1]-rec['range'][0]
    # Pair-distance envelopes are independent of the phase or midpoint of the perturbed state.
    i,j=np.triu_indices(4,1)
    phase=np.arange(65536)/65536
    p=m.evaluate(phase)[0];q=m.evaluate(phase+.5)[0]
    z=np.column_stack((p,q,-p,-q));g0=abs(z[:,i]-z[:,j])
    g=abs(x[:,i]-x[:,j]);departure=np.maximum(g-g0.max(axis=0),g0.min(axis=0)-g).max(axis=1)
    groups={}
    for frac in (.001,.01,.1):
        ids=np.flatnonzero(departure>frac*amp)
        groups[str(frac)]=float(t[ids[0]]/T) if len(ids) else None
    ids=[np.argmin(abs(t-k*T)) for k in (1,3,5,10,20)]
    return dict(mesh=mesh,seed=seed,epsilon=eps,end_period=float(t[-1]/T),status=st,
                phase_free_departure=groups,per_cycle_position_error=[float(np.max(abs(x[k]-reference[k]))) for k in ids],
                max_speed=float(np.max(abs(v))),max_pair_excursion=float(max(departure)))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path,required=True)
    p.add_argument('--scratch',type=Path,required=True);p.add_argument('--source',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--cycles',type=int,default=40)
    a=p.parse_args()
    if a.controls:controls(a.binary,a.scratch)
    else:
        jobs=[(a.binary,a.scratch,a.source,n,seed,eps,a.cycles) for n in [512,2048,8192] for seed,eps in [(2,0.),(2,1e-7),(2,1e-5),(3,1e-5),(4,-1e-5)]]
        with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as o:
            for row in pool.map(release,jobs):
                print(json.dumps(row),file=o,flush=True);print(row['mesh'],row['seed'],row['phase_free_departure'],flush=True)
