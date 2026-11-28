"""Exact retarded rows and leading retardation power on scaled spherical histories."""
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq

OUT=Path(__file__).resolve().parents[3]/'.local-data/smooth-reception-flight-2026-11-23/surfaces'


def state(p,speeds,t):
    ang=speeds*t;cs=np.cos(ang);sn=np.sin(ang)
    x=np.array([p[:,0]*cs-p[:,1]*sn,p[:,0]*sn+p[:,1]*cs,p[:,2]]).T
    v=np.array([-x[:,1]*speeds,x[:,0]*speeds,0*sn]).T
    return x,v


def field(R,p,speed,q):
    y,v=state(p,speed,0);n=len(q);exact=np.zeros_like(y);leading=np.zeros_like(y);first=np.zeros_like(y);tau_table=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            if i==j:continue
            static=y[i]-y[j];d0=np.linalg.norm(static)
            sig=q[i]*q[j]
            leading[i]+=sig*static
            first[i]+=sig*(d0*v[j]+static*(static@v[j])/d0)
            def gap(tau):
                emit,_=state(p[j:j+1],speed[j:j+1],-tau)
                return tau-R*np.linalg.norm(y[i]-emit[0])
            lag=brentq(gap,0,2*R*(1+1e-13),xtol=1e-17,rtol=1e-15)
            xj,uj=state(p[j:j+1],speed[j:j+1],-lag)
            z=y[i]-xj[0];norm=np.linalg.norm(z);D=1-R*(z@uj[0])/norm
            exact[i]+=sig*z/((1+lag*lag)**1.5*D);tau_table[i,j]=lag
    return y,v,exact,leading,first,tau_table


def controls():
    p=np.array([[1.,0.,0.],[0.,1.,0.]])
    q=np.array([1.,-1.]);R=.23;_,_,a,_,_,lag=field(R,p,np.zeros(2),q)
    L=R*np.sqrt(2);known=(p[1]-p[0])/(1+L**2)**1.5
    e=np.max(abs(a[0]-known));assert e<2e-15 and abs(lag[0,1]-L)<1e-15
    w=.72;phi=w*L;p[1]=[-np.sin(phi),np.cos(phi),0.]
    _,_,a,_,_,lag=field(R,p,np.array([0.,w]),q)
    D=1+R*w/np.sqrt(2);er=np.max(abs(a[0]-known/D));assert er<1e-14 and abs(lag[0,1]-L)<1e-15
    print(json.dumps(dict(controls='pass',static_absolute_error=e,constructed_retarded_moving_error=er)),flush=True)


def campaign():
    rows=[];q=np.array([1.,1.,-1.,-1.]);a=.62;h=np.sqrt(1-a*a);w=2.
    p=np.column_stack((q*a,np.zeros(4),np.array([h,-h,h,-h])))
    for R in [.2,.1,.05,.025,.0125,.00625,.003125,.0015625,.00078125]:
        y,v,actual,zeroth,one,lag=field(R,p,np.full(4,w),q)
        desired=np.column_stack((-w*w*y[:,0],-w*w*y[:,1],np.zeros(4)))
        exact_power=np.sum(v*(actual-desired));predicted=np.sum(v*one)
        independent=a*a*w*w*sum(np.linalg.norm(p[i]-p[j]) for i in range(4) for j in range(4) if i!=j)
        assert np.max(abs(zeroth-desired))<1e-13 and abs(independent-predicted)<1e-12
        rows.append(dict(R=R,limiting_cycle_angular_frequency=w,actual_excess_power=exact_power,
                         actual_excess_power_over_R=exact_power/R,limiting_positive_power=predicted,
                         max_scaled_field_remainder_over_R_squared=np.max(np.linalg.norm(actual-zeroth-R*one,axis=1))/R**2))
    return rows


if __name__=='__main__':
    controls()
    if len(sys.argv)>1 and sys.argv[1]=='run':
        rows=campaign();print(json.dumps(rows),flush=True)
        (OUT/'small-sphere-work.json').write_text(json.dumps(rows,indent=2)+'\n')
