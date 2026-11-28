"""Cold uniform continuum response of one signed reciprocal mode, normalized at rest."""

import argparse
import math

import numpy as np
from scipy.special import k1, spherical_jn


def response(h, t, kernel, initial_field, coefficient):
    output = np.ones(len(t))
    output[1] -= .5*h*h*coefficient*initial_field
    for i in range(1,len(t)-1):
        # The omitted trapezoid endpoints vanish since kernel(0)=0 and B(0)=1.
        convolution = h * np.dot(kernel[1:i],output[i-1:0:-1]-1)
        output[i+1] = 2*output[i]-output[i-1]-h*h*coefficient*(initial_field+convolution)
    return output


def control():
    # For kernel a, unit coefficient and initial field, differentiating twice
    # gives (B-1)''''=-(B-1), with B''(0)=-1 and B'(0)=B'''(0)=0.
    h = 1/1024
    t = np.arange(1025)*h
    numeric = response(h,t,t,1,1)[-1]
    exact = 1 + sum((-1)**(j+1)/math.factorial(4*j+2) for j in range(8))
    assert abs(numeric-exact) < 1e-7
    print(f"Unit ramp memory at t=1 gave {numeric:.11f}; analytic series {exact:.11f}.")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--control",action="store_true")
    args=p.parse_args()
    if args.control:
        control()
    else:
        print("N,L,t,b_linear,h,change_on_halving")
        for length in (.625,.75,1.,2.,4.):
            for n in (32,64,128):
                wave=2*math.pi/length
                curves=[]
                for h in [1/1024,1/2048]:
                    t=np.arange(round(2/h)+1)*h
                    kernel=(t/np.hypot(1,t))**3*spherical_jn(1,wave*t)
                    curves.append(response(h,t,kernel,k1(wave),4*math.pi*n*wave/length**3))
                for i in range(0,len(curves[0]),64):
                    print(f"{n},{length},{i/1024},{curves[1][2*i]:.9g},{1/2048},{abs(curves[0][i]-curves[1][2*i]):.3g}")
