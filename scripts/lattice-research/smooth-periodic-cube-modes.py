"""Signed and unsigned box-scale modes of the evolved periodic cube trajectories."""

import argparse
import json
from pathlib import Path

import numpy as np


def intensity(x, q, length):
    phase = np.exp((2j*np.pi/length)*x)
    count = len(q)
    sign_mode = np.abs(np.sum(phase*q[None,:,None],axis=1))**2/count
    number_mode = np.abs(np.sum(phase,axis=1))**2/count
    signed_amplitude = np.sum(phase*q[None,:,None],axis=1)
    normalization = np.sum(np.abs(signed_amplitude[0])**2)
    projection = (signed_amplitude*signed_amplitude[0].conj()).sum(axis=1).real / normalization if normalization else np.full(len(x),np.nan)
    return sign_mode, number_mode, (count-number_mode)/(count-1), projection


def control():
    # Two members on opposite x faces of a half-length interval; displacement
    # L/2 gives equal and opposite unit phasors along x and equal ones on y,z.
    x = np.array([[[0,0,0],[.5,0,0]]])
    s,d,null,projection=intensity(x,np.array([1,-1]),1)
    np.testing.assert_allclose(s,[[2,0,0]],atol=1e-14)
    np.testing.assert_allclose(d,[[0,2,2]],atol=1e-14)
    np.testing.assert_allclose(null,s,atol=1e-14)
    flipped=np.concatenate([x,x[:,::-1]])
    np.testing.assert_allclose(intensity(flipped,np.array([1,-1]),1)[3],[1,-1])
    np.testing.assert_allclose(intensity(x,np.array([1,-1]),.5)[0],np.zeros((1,3)),atol=1e-14)
    print("Second harmonic of half-period pair vanishes.")
    print("Known sign-swapped projection +1 then -1.")
    print("Known half-period pair returned signed intensities [2,0,0], number [0,2,2] and its exact permutation mean.")


def record(path, harmonic):
    status=json.loads(path.read_text())
    n,L=status["N"],status["L"]
    rows=np.genfromtxt(path.with_suffix(".csv"),names=True,delimiter=",")
    x = np.stack([rows[k] for k in "xyz"],axis=-1).reshape(-1,n,3)
    t = rows["t"][::n]
    q = rows["p"][:n]
    s,d,null,projection=intensity(x,q,L/harmonic)
    for f in range(len(t)):
        print(path.stem,n,L,t[f],*(f"{a:.9g}" for a in (s[f].mean(),d[f].mean(),null[f].mean(),projection[f],*s[f])),sep=",")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("status",nargs="*",type=Path)
    p.add_argument("--control",action="store_true")
    p.add_argument("--harmonic",type=int,default=1)
    args=p.parse_args()
    if args.harmonic < 1:
        p.error("Harmonic must be a positive integer")
    if args.control:
        control()
    else:
        print("run,N,L,t,signed,number,permutation_signed,projection,signed_x,signed_y,signed_z")
        for path in args.status:
            record(path,args.harmonic)
