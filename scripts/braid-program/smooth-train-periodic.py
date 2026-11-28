"""Periodic translating axial train, by continuation downstream and periodic BVP shooting.

The source wave clocks are inverted at each receiver, in normalized wake units.
The last optional check runs the unchanged EOM point provider on Hermite prehistories.
"""
import argparse
import json
from decimal import Decimal, localcontext
from pathlib import Path
import runpy
import subprocess

import numpy as np
from scipy.integrate import solve_ivp, solve_bvp

HERE=Path(__file__).resolve().parent
train=runpy.run_path(str(HERE/'smooth-train-flight.py'))
eom=runpy.run_path(str(HERE/'smooth-collection-eom.py'))


def phase_orbit(gap,amp):
    h=train['axial']
    def equation(t,state):
        u,v=state
        return [v,-h(gap-u,2)]
    def turn(t,y):return y[1]
    turn.direction=-1
    sol=solve_ivp(equation,[0,40],[amp,0],method='DOP853',rtol=3e-13,atol=1e-15,
                  events=turn,max_step=.16,dense_output=True)
    P=next(t for t in sol.t_events[0] if t>1)
    return P,lambda t:sol.sol(np.mod(t,P))


def field(time,offset,index,z,orbits):
    a=np.zeros_like(time,dtype=float)
    for j in range(index):
        d=z[index]-z[j]-offset
        for n,b in [(1,1),(-1,3)]:
            tau=d/b
            if j==0:
                vel=0
            else:
                for _ in range(80):
                    uj,wj=orbits[j](time-tau)
                    new=(d+uj)/b
                    if np.max(np.abs(new-tau))<2e-14:break
                    tau=new
                else:raise RuntimeError('source-clock inversion failed')
                vel=wj
            assert np.min(tau)>0 and np.min(2+vel)>1
            a+=(-1)**(index+j)*n*tau/((1+tau*tau)**1.5*np.abs(1-n*(2+vel)))
    return a


def build(n,amp,mesh,tol):
    z,_=train['aligned'](2.,n)
    period,first=phase_orbit(z[1],amp)
    def lead(t):
        t=np.asarray(t)
        return np.stack((np.zeros_like(t),np.zeros_like(t)))
    orbits=[lead,first]
    for i in range(2,n):
        def rhs(t,y):return np.vstack([y[1],field(t,y[0],i,z,orbits)])
        t=np.linspace(0,period,mesh+1)
        r=solve_bvp(rhs,lambda a,b:a-b,t,np.zeros((2,len(t))),tol=tol,max_nodes=10000)
        if not r.success:raise RuntimeError(r.message)
        def orbit(t,sol=r.sol):return sol(np.mod(t,period))
        orbits.append(orbit)
    return period,z,orbits


def controls():
    z=np.array([0.,3.])
    t=np.array([0.,16.])
    ax=field(t,np.zeros(2),1,z,[None])
    assert np.allclose(ax,-train['axial'](3.,2),rtol=0,atol=2e-16)
    P,_=phase_orbit(train['aligned'](2.,2)[0][1],.00001)
    omega=.2585413243
    assert abs(P-2*np.pi/omega)<2e-7
    print('Affine source and independent small-oscillation period controls passed.',flush=True)


def run(args):
    P,z,orbits=build(args.size,args.amplitude,args.mesh,args.tol)
    t=np.linspace(0,P,513); curves=np.array([f(t) for f in orbits])
    allgaps=z[1:,None]-z[:-1,None]+curves[:-1,0]-curves[1:,0]
    stats=dict(period=P,max_displacement=np.abs(curves[:,0]).max(axis=1).tolist(),
               min_gap=float(allgaps.min()),longitudinal_speed_min=float(2+curves[:,1].min()),
               longitudinal_speed_max=float(2+curves[:,1].max()),gap_swings=np.ptp(allgaps,axis=1).tolist())
    if args.eom_step:
        h=args.eom_step
        depth=int(np.ceil((z[-1]+1)/h))*h
        times=np.arange(-depth,h/2,h); times[-1]=0.
        pos=np.array([[f(0.)[0]-zi,0.,0.] for zi,f in zip(z,orbits)])
        vel=np.array([[2.+f(0.)[1],0.,0.] for f in orbits])
        q=np.where(np.arange(len(orbits))%2,-1,1)
        request=eom['make_request'](pos,vel,q,depth,args.periods*P,h,1e-11)
        for i,orbit in enumerate(orbits):
            y,w=orbit(times);xx=2*times-z[i]+y;vv=2+w
            rows=[]
            for k,(a,b) in enumerate(zip(times,times[1:])):
                # Use exact dyadic endpoints and derivatives. Adjacent position
                # and tangent polynomials must join exactly at the retained knots.
                with localcontext() as ctx:
                    ctx.prec=240
                    x0,x1,w0,w1=map(Decimal.from_float,map(float,(xx[k],xx[k+1],vv[k],vv[k+1])))
                    d=Decimal(str(b))-Decimal(str(a))
                    slope=(x1-x0)/d
                    co=[x0,w0,(3*slope-2*w0-w1)/d,(w0+w1-2*slope)/d**2]
                rows.append(dict(start=str(a),end=str(b),coefficients=[list(map(str,co)),['0']*4,['0']*4],
                                 positionErrors=['0']*3,velocityErrors=['0']*3))
            request['paths'][i]['history']['segments']=rows
        proc=subprocess.run([args.binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=request)),
                            capture_output=True,text=True,check=True,timeout=args.timeout)
        result=json.loads(proc.stdout)
        if result.get('status') not in ('completed','halted'):raise ValueError(str(result)[:400])
        et,x,v=eom['read_states'](result,pos,vel)
        oracle=np.array([2*et-zi+f(et)[0] for zi,f in zip(z,orbits)]).T
        stats.update(eom_status=result['status'],eom_halt=result.get('halt'),eom_end=float(et[-1]),
                     eom_requested_end=args.periods*P,
                     eom_max_x_error=np.abs(x[:,:,0]-oracle).max(axis=0).tolist())
    np.savez_compressed(str(args.out)+'.npz',t=t,z=z,curves=curves)
    args.out.write_text(json.dumps(stats,indent=2)+'\n');print(json.dumps(stats),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--size',type=int,default=4);parser.add_argument('--amplitude',type=float,default=.002)
    parser.add_argument('--mesh',type=int,default=32);parser.add_argument('--tol',type=float,default=1e-9)
    parser.add_argument('--eom-step',type=float);parser.add_argument('--periods',type=float,default=1.)
    parser.add_argument('--binary',type=Path,default=eom['BIN']);parser.add_argument('--timeout',type=int,default=900)
    parser.add_argument('--out',type=Path)
    a=parser.parse_args()
    if a.controls:controls()
    else:run(a)
