"""Positive-octant reciprocal modes of the complete stationary checkerboard."""
import argparse
from pathlib import Path
import numpy as np
from scipy.special import k1
p=argparse.ArgumentParser();p.add_argument('--a',type=float,default=2.);p.add_argument('--cutoff',type=float,default=48.)
p.add_argument('--output',type=Path,required=True);args=p.parse_args()
step=np.pi/args.a;idx=np.arange(1,int(args.cutoff/step)+1,2)
I=np.stack(np.meshgrid(idx,idx,idx,indexing='ij'),axis=-1).reshape(-1,3)
k=np.linalg.norm(I*step,axis=1);use=k<=args.cutoff;I=I[use];k=k[use];weights=32*np.pi/args.a**3*k1(k)/k
np.savetxt(args.output,np.c_[I,weights],fmt=['%d','%d','%d','%.17g'])
