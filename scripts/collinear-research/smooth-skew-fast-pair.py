"""Classify and integrate two-root spatial releases behind a prescribed affine leader."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def fields(q,U):
    D=-q[0];A=U*U-1;rho2=q[1]*q[1]+q[2]*q[2]
    h=math.sqrt(D*D-A*rho2)
    if D<=0:raise ValueError('receiver outside future two-root trailing cone')
    short=(D*D+rho2)/(U*D+h);long=(U*D+h)/A
    w0=short/(h*math.hypot(1,short)**3)
    w1=long/(h*math.hypot(1,long)**3)
    acc=-(w0+w1)*q
    acc[0]-=U*(short*w0+long*w1)
    return 1/math.hypot(1,long)-1/math.hypot(1,short),acc,(short,long)


def minimum(U):
    x=(U-1)**(2/3);y=(U+1)**(2/3)
    return (x-y)/math.sqrt(x*x+x*y+y*y), math.sqrt(x*y*(x+y))


def circle(U,k):
    if not 0<k<1/U:raise ValueError('invalid transverse/axial gap ratio for circular balance')
    delta=U-1
    def longitudinal(D):
        return fields(np.array([-D,k*D,0.]),U)[1][0]
    l=1e-9;r=1
    while longitudinal(r)*longitudinal(l)>0:r*=2
    D=brentq(longitudinal,l,r,xtol=2e-15)
    rho=k*D
    omega=math.sqrt(-fields(np.array([-D,rho,0.]),U)[1][1]/rho)
    return dict(D=D,rho=rho,omega=omega,predicted_D=(4*delta/(1-k**4))**(1/3),
                predicted_omega=math.sqrt((1+k*k)/2))


def known():
    U=2.
    V,a,d=fields(np.array([-3.,0,0]),U)
    exact=1/(3*math.sqrt(8))-3/(10*math.sqrt(10))
    assert d==(1.,3.) and abs(a[0]-exact)<3e-16 and abs(V-1/math.sqrt(10)+1/math.sqrt(2))<2e-15
    v,D=minimum(U)
    assert abs(fields(np.array([-D,0.,0]),2)[1][0])<1e-14 and abs(fields(np.array([-D,0.,0]),2)[0]-v)<3e-15
    c=circle(U,.6795963510/2.9841701920)
    assert abs(c['D']-2.9841701920)<5e-9 and abs(c['omega']-.4004999313)<5e-9
    print('Known two-ray ages, axial acceleration, minimum and circular orbit passed')


def write_cases(out):
    cases=[]
    def add(name,offset,U,speed):
        cases.append(dict(id=name,D=float(np.linalg.norm(offset)),X=[[0,0,0],list(map(float,offset))],
                          v0=[float(U),0,0],v1=list(map(float,speed))))
    for n in (500,2000,8000,32000):
        U=1+1/n;c=circle(U,.5)
        add('circle-'+str(n),[-c['D'],c['rho'],0],U,[U,0,c['rho']*c['omega']])
    for name,U,q,p in [('compact-skew',1.9375,[-2.25,.1875,0],[-.3125,.6875,.1875]),
                       ('close-skew',2.,[-.25,.0625,0],[.015625,.03125,.09375]),
                       ('positive-radial',2.,[-3.,.0625,0],[-.99,0.,.0625])]:
        add(name,q,U,np.array(p)+[U,0,0])
    cases.append(dict(id='blind-close',D=.0625,X=[[0,0,0],[0,.0625,0]],
                      v0=[1.5,0,.5],v1=[1.5,0,-.375]))
    with out.open('x') as f:
        for case in cases:print(json.dumps(case),file=f)


def run(case,T,dt,rtol):
    U=case['v0'][0];start=np.array(case['X'],float)
    q=start[1]-start[0];p=np.array(case['v1'])-case['v0']
    t=np.linspace(0,T,round(T/dt)+1)
    if case['id']=='blind-close':
        X=np.array([start+ti*np.array([case['v0'],case['v1']]) for ti in t]);v=np.tile([case['v0'],case['v1']],(len(t),1,1))
        return np.column_stack([t,X[:,0],v[:,0],X[:,1],v[:,1]]),dict(U_perp=1.5,gap=float(np.linalg.norm(X[-1,0]-X[-1,1])))
    def rhs(t,s):return [*s[3:],*fields(s[:3],U)[1]]
    actual=solve_ivp(rhs,(0,T),[*q,*p],t_eval=t,method='DOP853',rtol=rtol,atol=rtol/30)
    if not actual.success:raise RuntimeError(actual.message)
    Q=actual.y[:3].T;P=actual.y[3:].T
    e0=fields(q,U)[0]+np.dot(p,p)/2;vmin,_=minimum(U)
    E=np.array([fields(z,U)[0]+np.dot(y,y)/2 for z,y in zip(Q,P)])
    J=np.cross(Q,P)[:,0];rho=np.hypot(Q[:,1],Q[:,2])
    V0=np.tile([U,0,0],(len(t),1));X0=V0*t[:,None];X1=X0+Q
    trace=np.column_stack([t,X0,V0,X1,V0+P])
    size=np.linalg.norm(Q,axis=1);angle=np.unwrap(np.arctan2(Q[:,2],Q[:,1]))
    return trace,dict(U=U,E=e0,J=float(J[0]),E_max_drift=float(np.max(abs(E-e0))),
                      J_max_drift=float(np.max(abs(J-J[0]))),D_range=[float(-max(Q[:,0])),float(-min(Q[:,0]))],
                      gap_range=[float(min(size)),float(max(size))],rho_range=[float(min(rho)),float(max(rho))],
                      forward_lower=U-math.sqrt(max(0,2*(e0-vmin))),turns=float((angle[-1]-angle[0])/(2*np.pi)),
                      initial_angle_degrees=float(math.degrees(math.atan2(np.linalg.norm(p[1:]),U+p[0]))))


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--controls',action='store_true');a.add_argument('--write-cases',type=Path)
    a.add_argument('--cases',type=Path);a.add_argument('--ids',nargs='*');a.add_argument('--T',type=float,default=64)
    a.add_argument('--dt',type=float,default=.03125);a.add_argument('--rtol',type=float,default=2e-12)
    a.add_argument('--out',type=Path);p=a.parse_args()
    if p.controls:known()
    elif p.write_cases:write_cases(p.write_cases)
    else:
        p.out.mkdir(parents=True,exist_ok=True)
        for case in map(json.loads,p.cases.read_text().splitlines()):
            if p.ids is not None and case['id'] not in p.ids:continue
            y,m=run(case,p.T,p.dt,p.rtol)
            with (p.out/(case['id']+'.json')).open('x') as f:json.dump(m,f,indent=2)
            np.savetxt(p.out/(case['id']+'.csv'),y,delimiter=',',fmt='%.16g',comments='',
                       header='t,x0,y0,z0,vx0,vy0,vz0,x1,y1,z1,vx1,vy1,vz1')
            print(case['id'],m,flush=True)
