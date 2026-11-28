"""Linear response of a spatially uniform neutral continuum with isotropic velocities."""

import argparse
import math

import numpy as np
from scipy.integrate import quad
from scipy.special import k1, spherical_jn


def ballistic(z):
    """Characteristic function of one Cartesian component of the uniform 3-ball."""
    z = np.abs(np.asarray(z))
    values = np.ones_like(z,dtype=float)
    np.divide(3*spherical_jn(1,z),z,out=values,where=z!=0)
    return values


def response(population, length, vmax, coast, final, h):
    k = 2 * math.pi / length
    before,steps=round(coast/h),round(final/h)
    if not np.allclose([coast,final],[h*before,h*steps],atol=1e-13,rtol=0):
        raise ValueError("Coast and horizon must lie on grid")
    lag=np.arange(steps+before+1)*h
    wake=(lag/np.hypot(1,lag))**3*spherical_jn(1,k*lag)
    free=ballistic(k*vmax*lag)
    source=free[:before+1][::-1].tolist()+[0.]*steps
    source=np.asarray(source)
    earlier=source[0]
    field=np.zeros(steps+1)
    coefficient=4*math.pi*population*k/length**3
    for i in range(steps+1):
        # The receiving perturbation accumulates from release. The upper
        # integration endpoint has zero displacement weight.
        if i:
            weights=lag[1:i+1]*free[1:i+1]
            response_sum=np.dot(weights,field[i-1::-1])-.5*weights[-1]*field[0]
            source[before+i]=free[i]-coefficient*h*response_sum
        j=before+i
        # At maximum age the source equals the static reference; at zero
        # age the wake vanishes. Only interior nodes enter the correction.
        correction=np.dot(wake[1:j],source[j-1:0:-1]-earlier) if j>1 else 0.
        field[i]=k1(k)*earlier+h*correction
    return source[before:]


def control():
    # Independent velocity-component integral, normalized slice area of unit sphere.
    for z in [0,.7,2.1,4.3]:
        expected=quad(lambda u: .75*(1-u*u)*math.cos(z*u),-1,1)[0]
        np.testing.assert_allclose(ballistic(z),expected,atol=1e-14)
    h=1/1024
    zero=response(0,.75,.4,.75,1.25,h)
    np.testing.assert_allclose(zero,ballistic(2*math.pi/.75*.4*np.arange(len(zero))*h),atol=1e-14)
    # Independent twice-differentiated cold Volterra equation from the earlier experiment.
    from runpy import run_path
    from pathlib import Path
    cold=run_path(str(Path(__file__).with_name("smooth-periodic-cube-linear.py")))["response"]
    t=np.arange(1281)*h
    k=2*math.pi/.75
    kernel=(t/np.hypot(1,t))**3*spherical_jn(1,k*t)
    expected=cold(h,t,kernel,k1(k),4*math.pi*128*k/.75**3)
    np.testing.assert_allclose(response(128,.75,0,.75,1.25,h),expected,atol=2e-9,rtol=0)
    print("Velocity integral, zero-coupling streaming, and prior cold integral equation passed.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--control",action="store_true")
    args=p.parse_args()
    if args.control:
        control()
    else:
        print("N,vmax,coast,t,projected,ballistic,step_change")
        for n in [64,128]:
            for cap in [0,.05,.1,.2,.4]:
                for coast in [0,.75,1.5]:
                    coarse=response(n,.75,cap,coast,1.25,1/512)
                    fine=response(n,.75,cap,coast,1.25,1/1024)
                    for i in range(0,len(fine),64):
                        t=i/1024
                        print(n,cap,coast,t,fine[i],ballistic(2*math.pi*cap*t/.75),abs(fine[i]-coarse[i//2]),sep=",")
