"""Free spatial releases from a periodic polyline past, retaining old emissions."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from crossing_quartet import Spline


def run(binary, folder, positions, velocity, period, mesh, end):
    with tempfile.NamedTemporaryFile(mode='w', dir=folder) as archive:
        archive.write(f'{len(positions)-1} {period:.17g}\n')
        np.savetxt(archive, positions.reshape(len(positions), 12), fmt='%.17g')
        np.savetxt(archive, velocity, fmt='%.17g')
        archive.flush()
        call = subprocess.run([str(binary.resolve()), '--periodic-four', archive.name,
                               '+--+', str(1/mesh), str(end), '8'], text=True,
                              capture_output=True, env={**os.environ, 'ARCHITRINO_SPATIAL_TRACE_CADENCE': '.0625'})
    if call.returncode not in (0,3,4):
        raise RuntimeError(call.stderr)
    data = np.loadtxt(io.StringIO(call.stdout), delimiter=',', skiprows=1, ndmin=2)
    return call.returncode, call.stderr.strip(), data


def controls(args):
    nominal = np.array([[0.,0,0],[0.,0,0],[1.,1,1],[1.,1,1]])
    status, _, data = run(args.binary,args.scratch,np.tile(nominal,(9,1,1)), np.zeros((4,3)), 1., 32, 5)
    state = data[:,1:].reshape(-1,4,6)
    assert status == 0 and np.max(abs(state[:,:,:3]-nominal)) < 1e-13 and np.max(abs(state[:,:,3:])) < 1e-13
    t=np.linspace(0,8*np.pi,129)
    assert turns(3+np.sin(t)) == 8
    a=np.column_stack((2*t,0*t,0*t))
    b=a+np.column_stack((0*t-2,np.cos(t),np.sin(t)))
    check=winding(a,b)
    assert abs(check[0]-4)<1e-12 and abs(check[1]-1)<1e-12
    print('Two coincident neutral sites at a fixed oblique separation stayed at rest over five periods.')


def turns(values):
    signs=np.sign(np.diff(values))
    signs=signs[signs!=0]
    return int(np.count_nonzero(signs[1:]!=signs[:-1]))


def winding(a,b):
    axis=a[-1]-a[0]
    speed=np.linalg.norm(axis)
    if speed < 1e-8:return (None,None)
    axis=axis/speed
    basis=np.eye(3)[np.argmin(abs(axis))]
    u=np.cross(axis,basis);u/=np.linalg.norm(u);v=np.cross(axis,u)
    rel=b-a
    X=rel@u;Y=rel@v
    rad=np.hypot(X,Y).min()
    if rad<1e-12:return (None,float(rad))
    theta=np.unwrap(np.arctan2(Y,X))
    return (float((theta[-1]-theta[0])/(2*np.pi)),float(rad))


def release(args, mesh, dimension, seed, epsilon, sideways):
    curve = Spline(np.array(json.loads(args.source.read_text().splitlines()[-1])['vector']))
    t = np.linspace(0,1,1+4*mesh)
    f,v,*_ = curve.evaluate(t)
    g,w,*_ = curve.evaluate(t+.5)
    x = np.zeros((len(t),4,3)); x[:,:,0] = np.column_stack((f,g,-f,-g))
    speed = np.zeros((4,3)); speed[:,0] = np.array([v[0],w[0],-v[0],-w[0]])/curve.T
    a,b = np.random.default_rng(seed).normal(size=(2,4,dimension))
    x[:,:,:dimension] += epsilon*(np.cos(2*np.pi*t)[:,None,None]*a + np.sin(2*np.pi*t)[:,None,None]*b)
    speed[:,:dimension] += epsilon*2*np.pi*b/curve.T
    if sideways:
        # Keep the original axial seed while changing both transverse histories.
        c,d=np.random.default_rng(seed+1906).normal(size=(2,4,2))
        x[:,:,1:] += sideways*(np.cos(2*np.pi*t)[:,None,None]*c + np.sin(2*np.pi*t)[:,None,None]*d)
        speed[:,1:] += sideways*2*np.pi*d/curve.T
    status, message, data = run(args.binary,args.scratch,x,speed,curve.T,mesh,args.end)
    state = data[:,1:].reshape(-1,4,6)
    pos = state[:,:,:3]; vel = state[:,:,3:]
    i,j = np.triu_indices(4,1)
    gaps = np.linalg.norm(pos[:,i]-pos[:,j],axis=2)
    tail=gaps[data[:,0] > data[-1,0]*.65]
    late=pos[data[:,0] > data[-1,0]*.65]
    wind=[]
    for p,q in zip(i,j):
        # The leader is the forward member at the last retained point.
        if (late[-1,p]-late[-1,q]) @ (late[-1,p]+late[-1,q]-late[0,p]-late[0,q])<0:p,q=q,p
        wind.append(winding(late[:,p],late[:,q]))
    return dict(mesh=mesh,dimension=dimension,seed=seed,epsilon=epsilon,sideways=sideways,status=status,
                message=message,time=float(data[-1,0]),max_speed=np.linalg.norm(vel,axis=2).max().item(),
                end_gaps=gaps[-1].tolist(),end_state=state[-1].tolist(),
                tail_projected_winding=wind,
                tail_turns=[turns(g) for g in tail.T],
                tail_min=tail.min(axis=0).tolist(),tail_max=tail.max(axis=0).tolist(),
                first_unit_speed=next((float(t) for t,s in zip(data[:,0],np.linalg.norm(vel,axis=2).max(axis=1)) if s>1),None))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    for key in ('binary','source','scratch','out'):
        p.add_argument('--'+key,type=Path,required=key in ('binary','scratch'))
    p.add_argument('--workers',type=int,default=10);p.add_argument('--end',type=float,default=136)
    p.add_argument('--meshes',type=int,nargs='+',default=[64,128,256])
    p.add_argument('--survey',type=int,default=0);p.add_argument('--seeds',type=int,nargs='+')
    p.add_argument('--tilts',type=float,nargs='+')
    p.add_argument('--dimensions',type=int,nargs='+',choices=(1,3),default=(1,3))
    args=p.parse_args()
    if args.controls:
        controls(args)
    else:
        seeds=[(2,1e-3),(3,1e-3),(2,1e-5)]
        if args.survey or args.seeds:
            seeds=[(s,1e-3) for s in (args.seeds or range(args.survey))]
        dims=[1] if args.tilts else args.dimensions
        jobs=[(n,d,s,e,k) for n in args.meshes for d in dims for s,e in seeds for k in (args.tilts or [0])]
        with ThreadPoolExecutor(args.workers) as pool, args.out.open('x') as out:
            futures=[pool.submit(release,args,*job) for job in jobs]
            for f in as_completed(futures):
                row=f.result()
                print(json.dumps(row),file=out,flush=True)
                print(row['mesh'],row['dimension'],row['seed'],row['status'],row['time'],flush=True)
