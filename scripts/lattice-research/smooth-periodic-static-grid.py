"""Compute the periodic frozen field by Fourier synthesis at Cartesian grid nodes."""
import argparse
import math
import struct
from pathlib import Path

import numpy as np
from scipy.fft import irfftn, next_fast_len
from scipy.special import k1
from scipy.linalg.blas import zgemm


def field_grid(anchors, signs, side, cutoff, spacing):
    # Each structure factor is the direct sum over sources. Vectorize a slab
    # of z modes at a time so the temporary storage scales with source count.
    lmax=math.floor(cutoff*side/(2*math.pi))
    size=next_fast_len(max(2*lmax+2,math.ceil(side/spacing),8))
    index=np.arange(-lmax,lmax+1)
    phase=[np.exp((-2j*math.pi/side)*np.outer(index,anchors[:,i])) for i in range(3)]
    ix=index % size
    axis=(2*math.pi/side)*index
    kz=axis[lmax:]
    shape=(size,size,size//2+1)
    coeff=np.zeros(shape,dtype=complex)
    first=phase[0]*signs[None,:]
    for z in range(0,lmax+1,4):
        cz=min(4,lmax+1-z)
        yz=phase[1][:,None,:]*phase[2][None,lmax+z:lmax+z+cz,:]
        sf=zgemm(1., first, yz.reshape(-1,len(signs)), trans_b=1).reshape(len(index),len(index),cz)
        if not np.all(np.isfinite(sf)) or np.max(abs(sf))>len(signs)*(1+1e-12):
            raise ArithmeticError("Invalid signed Fourier structure factor")
        k=np.sqrt(axis[:,None,None]**2+axis[None,:,None]**2+kz[None,None,z:z+cz]**2)
        choose=(k>0)&(k<=cutoff)
        factor=np.zeros_like(k)
        factor[choose]=(4*math.pi/side**3)*k1(k[choose])/k[choose]
        coeff[np.ix_(ix,ix,np.arange(z,z+cz))]=-1j*sf*factor
    freq=2*math.pi*np.fft.fftfreq(size)*size/side
    zfreq=2*math.pi*np.fft.rfftfreq(size)*size/side
    samples=np.empty((size,size,size,3),dtype='<f4')
    for j,d in enumerate([freq[:,None,None],freq[None,:,None],zfreq[None,None,:]]):
        samples[...,j]=irfftn(coeff*d,s=(size,)*3,axes=(0,1,2),norm="forward")
    return samples


def save_grid(path, sites, signs, side, cutoff, samples):
    with path.open("wb") as f:
        f.write(struct.pack("<QIIdd",0x314446505241,len(samples),len(signs),side,cutoff))
        np.column_stack([signs,sites]).astype("<f8").tofile(f)
        samples.tofile(f)


def control():
    # Cut between the first two shells. A single positive source at the
    # origin has only axial sine components of known amplitude.
    side=4.; k=2*math.pi/side
    g=field_grid(np.zeros((1,3)),np.ones(1),side,1.1*k,.21)
    amplitude=8*math.pi*k1(k)/side**3
    axis=amplitude*np.sin(2*math.pi*np.arange(len(g))/len(g))
    for i,values in enumerate(np.meshgrid(axis,axis,axis,indexing="ij")):
        np.testing.assert_allclose(g[...,i],values,atol=5e-8,rtol=0)
    print(f"Exact single-source axial shell passed at every node of {len(g)}^3 grid.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--control",action="store_true")
    p.add_argument("--initial",type=Path)
    p.add_argument("--side",type=float)
    p.add_argument("--cutoff",type=float)
    p.add_argument("--spacing",type=float,default=.20)
    p.add_argument("--duration",type=float,default=.75)
    p.add_argument("--out",type=Path)
    args=p.parse_args()
    if args.control:
        control()
    else:
        rows=np.genfromtxt(args.initial,names=True,delimiter=",")
        sites=np.column_stack([rows[k]-args.duration*rows["v"+k] for k in "xyz"])
        g=field_grid(sites,rows["p"],args.side,args.cutoff,args.spacing)
        save_grid(args.out,sites,rows["p"],args.side,args.cutoff,g)
        print(f"Saved {len(g)}^3 periodic field samples for {len(sites)} members.",flush=True)
