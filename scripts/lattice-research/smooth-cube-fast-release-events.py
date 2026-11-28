"""First launch-sphere and Mach-cone events for prescribed affine right histories."""
import argparse
from pathlib import Path
import json
import numpy as np


def draw(n, side, seed):
    x = side*np.random.Generator(np.random.PCG64(seed)).random((n,3))
    u, v, w = np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed,0x56454c]))).random((n,3)).T
    speed=1+4*w
    z=2*u-1
    phi=2*np.pi*v
    rho=np.sqrt(1-z*z)
    directions=np.column_stack((rho*np.cos(phi),rho*np.sin(phi),z))
    return x,speed[:,None]*directions


def quadratic(a,b,c):
    """Two real zeros of a*t*t+2*b*t+c where a is nonzero."""
    disc=b*b-a*c
    root=np.sqrt(np.maximum(disc,0))
    q=-b-np.copysign(root,b)
    with np.errstate(invalid='ignore',divide='ignore'):
        roots=[q/a,c/q]
        linear=np.where(b!=0,-c/(2*b),np.nan)
    return [np.where((a==0)&(index==0),linear,np.where((disc>=0)&(a!=0),r,np.nan)) for index,r in enumerate(roots)]


def candidates(x,v,L,T):
    speed=np.linalg.norm(v,axis=1)
    # For a moving-root event |d0| <= |vi|t + (t-s) + |vj|s.
    distance=(2*max(speed)+1)*T
    if not distance<L/2:raise ValueError('unique neighboring image not assured on this search window')
    rr=[];ss=[];dd=[]
    for i,xi in enumerate(x):
        d=xi-x
        d-=L*np.rint(d/L)
        near=(np.einsum('ij,ij->i',d,d)<distance**2)
        near[i]=False
        j=np.flatnonzero(near)
        rr.extend([i]*len(j));ss.extend(j);dd.extend(d[j])
    return np.asarray(rr,dtype=int),np.asarray(ss,dtype=int),np.asarray(dd).reshape(-1,3)


def ballistic(x,v,L,T):
    i,j,d=candidates(x,v,L,T)
    dot=lambda u,w:np.einsum('ij,ij->i',u,w)
    vi=v[i];vj=v[j];rel=vi-vj
    b=dot(d,vj);e=dot(rel,vj);a=dot(vj,vj)-1
    events=[]
    for t in quadratic(e*e-a*dot(rel,rel),b*e-a*dot(d,rel),b*b-a*dot(d,d)):
        age=-(b+t*e)/a
        for k in np.flatnonzero((t>0)&(t<T)&(age>0)&(age<t)):
            events.append(dict(kind='interior_fold',time=float(t[k]),s=float(t[k]-age[k]),receiver=int(i[k]),source=int(j[k])))
    for t in quadratic(dot(vi,vi)-1,dot(d,vi),dot(d,d)):
        for k in np.flatnonzero((t>0)&(t<T)):
            events.append(dict(kind='launch_front',time=float(t[k]),s=0.,receiver=int(i[k]),source=int(j[k])))
    return sorted(events,key=lambda q:q['time'])


def control():
    # A rightward speed-two source launched at zero. A resting receiver at
    # (1,1/8) first meets the envelope at T=(1+sqrt(3)/8)/2.
    x=np.array([[1.,.125,0.],[0.,0.,0.]])
    v=np.array([[0.,0.,0.],[2.,0.,0.]])
    e=ballistic(x,v,20.,1.5)
    f=next(r for r in e if r['kind']=='interior_fold' and r['receiver']==0)
    expected=(1+np.sqrt(3)/8)/2
    assert abs(f['time']-expected)<1e-14
    front=next(r for r in e if r['kind']=='launch_front' and r['receiver']==0)
    assert abs(front['time']-np.sqrt(1+1/64))<2e-15
    return dict(time=f['time'],analytic=expected,front=front['time'])


def main():
    a=argparse.ArgumentParser();a.add_argument('--control',action='store_true');a.add_argument('--seed',type=int,default=201)
    a.add_argument('--out',type=Path);a.add_argument('--search',type=float,default=.0015)
    args=a.parse_args()
    if args.control:print(json.dumps(control()));return
    args.out.mkdir(parents=True,exist_ok=True)
    x,v=draw(1024,.15,args.seed);q=np.where(np.arange(1024)%2==0,1,-1)
    np.savetxt(args.out/f'start-s{args.seed}.csv',np.column_stack((q,x,v)),delimiter=',',header='p,x,y,z,vx,vy,vz',comments='',fmt='%.17g')
    rows=ballistic(x,v,.15,args.search)
    (args.out/f'affine-events-s{args.seed}.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('seed',args.seed,'first',rows[:4])

if __name__=='__main__':main()
