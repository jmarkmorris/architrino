"""Test the cycle-averaged and pointwise balance of two synchronized Villarceau circles."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import least_squares


def rows(radius,b,speed,n,angle,sense=1):
    # Work in the doubly tangent plane; coordinates are the two orthonormal
    # plane directions. Opposite platforms are separated by 2*b*radius.
    t=2*np.pi*(np.arange(n)+.267)/n
    signs=np.array([1,-1,1,-1]);side=np.array([1,1,-1,-1])
    rotation=np.array([1,1,sense,sense])
    phase=rotation[:,None]*t[None,:]+np.array([0,np.pi,angle,angle+np.pi])[:,None]
    def path(j,p):
        return radius*np.stack((np.cos(p),side[j]*b+np.sin(p)),axis=-1)
    def tangent(p):
        return np.stack((-np.sin(p),np.cos(p)),axis=-1)
    w=speed/radius
    P=0.;F=0.;loss=0.;q2=0.
    for i in range(4):
        x=path(i,phase[i]);u=rotation[i]*tangent(phase[i]);rad=np.stack((np.cos(phase[i]),np.sin(phase[i])),axis=-1)
        acc=np.zeros_like(x)
        for j in range(4):
            if j==i:continue
            lo=np.zeros(n);hi=np.full(n,2*radius*(1+b)/(1-speed))
            d=np.linalg.norm(x-path(j,phase[j]),axis=1)
            for _ in range(60):
                emission_phase=phase[j]-rotation[j]*w*d
                r=x-path(j,emission_phase);norm=np.linalg.norm(r,axis=1)
                v=rotation[j]*speed*tangent(emission_phase)
                den=1-(r*v).sum(axis=1)/np.maximum(norm,1e-300)
                g=d-norm
                if np.max(abs(g))<3e-13*max(1,radius):break
                hi=np.where(g>0,d,hi);lo=np.where(g<0,d,lo)
                new=d-g/den;d=np.where((new>=lo)&(new<=hi),new,(lo+hi)/2)
            else:raise ArithmeticError('ordinary retarded arrival did not converge')
            acc+=signs[i]*signs[j]*r/((1+d*d)**1.5*den)[:,None]
        desired=-speed*w*rad
        P+=(acc*u).sum(axis=1).mean()/4
        F+=((acc-desired)*rad).sum(axis=1).mean()/4
        loss+=((acc-desired)**2).sum(axis=1).mean()/4
        q2+=((desired**2).sum(axis=1)).mean()/4
    return np.array([P,F]),np.sqrt(loss/q2) if q2 else None


def controls():
    R=.16;b=.5
    # At zero speed directly calculate the simultaneous static row sums at all phases.
    n=13;t=2*np.pi*(np.arange(n)+.267)/n
    A,F=rows(R,b,0.,n,0.)
    sums=np.zeros(2);q=[1,-1,1,-1]
    for p in t:
        unit=np.array([np.cos(p),np.sin(p)]);v=np.array([-np.sin(p),np.cos(p)])
        loc=np.array([R*(np.array([0,h*b])+s*unit) for h,s in zip((1,1,-1,-1),q)])
        for i in range(4):
            d=loc[i]-loc
            a=np.sum((q[i]*np.array(q)/(1+np.sum(d*d,axis=1))**1.5)[:,None]*d,axis=0)
            sums+=np.array([a@v*q[i],a@unit*q[i]])/(4*n)
    assert np.max(abs(sums-A))<2e-15
    print('All-phase static quartet acceleration checked independently.')


def case(job):
    b,phase,R,speed,sense,shape=job
    def f(v,n):
        r=np.exp(v[0]);s=np.exp(v[1])
        aspect,offset=(v[2],v[3]) if shape else (b,phase)
        v0,err=rows(r,aspect,s,n,offset,sense)
        return v0/(s*s/r),err
    initial=list(np.log([R,speed]));lo=list(np.log([.045,.035]));hi=list(np.log([9.,.92]))
    if shape:
        initial.extend((b,phase));lo.extend((.09,-.15));hi.extend((.91,np.pi+.15))
    opt=least_squares(lambda v:f(v,48 if shape else 24)[0],initial,bounds=(lo,hi),
                      max_nfev=55,gtol=2e-11,xtol=2e-11,ftol=2e-11)
    r,s=np.exp(opt.x[:2]);avg,err=f(opt.x,1025 if shape else 257)
    return dict(b=b,phase=phase,sense=sense,aspect=opt.x[2] if shape else b,
                offset=opt.x[3] if shape else phase,initial_radius=R,initial_speed=speed,final_radius=r,final_speed=s,
                normalized_mean=avg.tolist(),relative_rms=err)


def release_case(job):
    fit,mesh,binary,scratch=job
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'smooth_superwake_flight_20261123'))
    from crossing_quartet_departure import run
    b,R,s=fit['aspect'],fit['final_radius'],fit['final_speed']
    period=2*np.pi*R/s
    phase=np.linspace(0,2*np.pi,4*mesh+1)[:,None]+np.array([0,np.pi,fit['offset']+np.pi,fit['offset']])
    signs=np.array([1,1,-1,-1])
    pos=R*np.stack((np.sqrt(1-b*b)*np.cos(phase),b*signs+np.sin(phase),b*np.cos(phase)),axis=2)
    p=phase[0]
    velocity=s*np.column_stack((-np.sqrt(1-b*b)*np.sin(p),np.cos(p),-b*np.sin(p)))
    status,desc,data=run(binary,scratch,pos,velocity,period,mesh,3*period)
    x=data[:,1:].reshape(-1,4,6)[:,:,:3]
    tube=np.hypot(np.linalg.norm(x[:,:,:2],axis=2)-R,x[:,:,2])
    miss=abs(tube/(R*b)-1).max(axis=1)
    k=np.flatnonzero(miss>=.01)
    return dict(radius=R,mesh=mesh,status=status,diagnostic=desc,endpoint_time=data[-1,0],
                first_exit_bracket_periods=[data[k[0]-1,0]/period if k[0]>0 else 0,data[k[0],0]/period] if len(k) else None)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    p.add_argument('--sense',type=int,choices=(-1,1),default=1);p.add_argument('--shape',action='store_true')
    p.add_argument('--release',type=Path);p.add_argument('--binary',type=Path);p.add_argument('--scratch',type=Path);args=p.parse_args()
    if args.controls:controls()
    elif args.release:
        fits=sorted(map(json.loads,args.release.open()),key=lambda v:np.linalg.norm(v['normalized_mean']))
        jobs=[(f,n,args.binary,args.scratch) for f in fits[:3] for n in (128,256,512)]
        with ProcessPoolExecutor(9) as pool,args.out.open('x') as out:
            for r in pool.map(release_case,jobs):print(json.dumps(r),file=out,flush=True)
    else:
        jobs=[(b,p,R,s,args.sense,args.shape) for b in (.25,.5,.75) for p in (0.,np.pi/2,np.pi) for R,s in ((.2,.3),(.7,.5),(1.7,.7),(4.,.55))]
        with ProcessPoolExecutor(12) as pool,args.out.open('x') as out:
            for r in pool.map(case,jobs):print(json.dumps(r),file=out,flush=True)
