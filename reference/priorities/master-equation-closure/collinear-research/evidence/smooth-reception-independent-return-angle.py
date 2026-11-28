"""Measure the first planar twist by direct nonlinear section crossings."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp


class Experiment:
    def __init__(self, speed, excitation, control):
        self.speed=speed
        self.excitation=excitation
        self.control=control
        self.A=speed*speed-1
        self.center=3. if control else math.sqrt(
            (self.A**(2/3))*((speed-1)**(2/3)+(speed+1)**(2/3)))
        self.energy=self.geometry(self.center,0)[0]+excitation

    def geometry(self,d,y):
        if self.control:
            return .5*(d-3)**2+.245*y*y+.075*y**4,3-d,-.49*y-.3*y**3,.49
        u=self.speed;h=math.sqrt(d*d-self.A*y*y)
        long=(u*d+h)/self.A
        short=(d*d+y*y)/(u*d+h)
        def g(age):return 1/math.sqrt(1+age*age)
        fl=long*g(long)**3;fs=short*g(short)**3
        k=(fl+fs)/h
        return g(long)-g(short),(fl*(u+d/h)-fs*(u-d/h))/self.A,-k*y,k

    def crossing(self,initial,linear):
        def rhs(t,s):
            if linear:
                d,p,a,b,c,e=s
                _,ad,_,k=self.geometry(d,0.)
                return [p,ad,c,e,-k*a,-k*b]
            d,p,y,v=s
            _,ad,ay,_=self.geometry(d,y)
            return [p,ad,v,ay]
        def section(t,s):return s[0]-self.center
        section.direction=1
        section.terminal=True
        tol=dict(method='DOP853',rtol=2.3e-13,atol=2e-15)
        # Synchronize strictly after the initial upward crossing.
        first=solve_ivp(rhs,(0.,.05),initial,**tol)
        run=solve_ivp(rhs,(.05,100.),first.y[:,-1],events=section,**tol)
        if len(run.t_events[0])!=1 or run.y_events[0][0,1]<=0:
            raise RuntimeError('Failed to locate next ascending longitudinal crossing')
        return run.t_events[0][0],run.y_events[0][0]

    def measure(self):
        period,base=self.crossing([self.center,math.sqrt(2*self.excitation),1.,0.,0.,1.],True)
        M=base[2:].reshape(2,2)
        cos=np.trace(M)/2
        sin=math.copysign(math.sqrt(1-cos*cos),M[0,1])
        beta=M[0,1]/sin;alpha=(M[0,0]-M[1,1])/(2*sin)
        B=np.array([[math.sqrt(beta),0.],[-alpha/math.sqrt(beta),1/math.sqrt(beta)]])
        raw=[]
        for radius in (.04,.02,.01):
            sample=[]
            for i in range(20):
                phi=2*math.pi*i/20
                v0=B@np.array([radius*math.cos(phi),radius*math.sin(phi)])
                y,v=v0
                p=math.sqrt(2*(self.energy-self.geometry(self.center,y)[0])-v*v)
                _,end=self.crossing([self.center,p,y,v],False)
                lin=np.linalg.solve(B,M@v0);act=np.linalg.solve(B,end[2:])
                delta=math.atan2(lin[0]*act[1]-lin[1]*act[0],lin.dot(act))
                sample.append(delta/(math.pi*radius**2))
            raw.append(float(np.mean(sample)))
        first=(4*raw[1]-raw[0])/3
        second=(4*raw[2]-raw[1])/3
        return dict(speed=self.speed,excitation=self.excitation,period=period,half_trace=cos,determinant=np.linalg.det(M),
                    radii=[.04,.02,.01],mean_nonlinear_angle_per_action=raw,
                    extrapolated_twist=(16*second-first)/15,lower_order_extrapolations=[first,second])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('known','run'));p.add_argument('--control',type=Path);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--speed',type=float,default=1.793945);p.add_argument('--excitation',type=float,nargs='+',default=[.012])
    a=p.parse_args()
    if a.mode=='known':
        result=Experiment(2,.012,True).measure()
        exact=-3*.3/(4*.49)
        if abs(result['extrapolated_twist']-exact)>2e-6 or abs(result['half_trace']-math.cos(2*math.pi*.7))>1e-9:
            raise ValueError('Direct angular instrument failed its uncoupled Duffing test')
        result.update(control='passed',exact=exact)
    else:
        if not a.control or json.loads(a.control.read_text()).get('control')!='passed':
            raise ValueError('Run analytic control before target')
        result=[Experiment(a.speed,e,False).measure() for e in a.excitation]
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
if __name__=='__main__':main()
