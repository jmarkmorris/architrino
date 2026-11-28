"""Poisson coefficients for the complete static signed simple-cubic array."""
import argparse
import math
import numpy as np
from pathlib import Path
from scipy.special import k1


def coefficients(a,cut=64,transverse=False):
    step=math.pi/a;N=math.ceil(cut/step);ids=np.arange(-N,N+1);ids=ids[ids%2!=0]
    transverse_norm=(ids[:,None]**2+ids[None,:]**2).ravel()
    pairs=[]
    for j in ids[ids>0]:
        ks=step*np.sqrt(j*j+transverse_norm);use=ks<cut
        weight=8*math.pi/a**3*(step*j)*np.sum(k1(ks[use])/ks[use])
        if transverse:
            weight=8*math.pi/a**3*np.sum((step*step*transverse_norm[use]/2)*k1(ks[use])/ks[use])
        pairs.append((step*j,weight))
    return np.array(pairs)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--spacing",type=float,default=1);p.add_argument("--control",action="store_true")
    p.add_argument("--output",required=True,type=Path);p.add_argument("--transverse",action="store_true");args=p.parse_args()
    c=coefficients(args.spacing,transverse=args.transverse)
    if args.control:
        # One held source shifted receiver at y=.2; real lattice paired on neutral
        # complete 2^3 cells, directly summed without any Fourier data.
        a=args.spacing;y=.2;n=np.arange(-48,48);q=n*a;yy=q[:,None]**2+q[None,:]**2
        sign=(-1.)**(n[:,None]+n[None,:]);truth=0.
        for j in n:
            z=1+(y-a*j)**2+yy
            held=(z**-1.5-3*q[:,None]**2*z**-2.5) if args.transverse else (y-a*j)/z**1.5
            truth+=np.sum((-1.)**j*sign*held)
        value=np.sum(c[:,1]*(np.cos(c[:,0]*y) if args.transverse else np.sin(c[:,0]*y)))
        assert abs(value-truth)<6e-8,(value,truth)
        print(f"independent neutral-cell static lattice sum {truth:.12g}, Poisson {value:.12g}")
    np.savetxt(args.output,c)
