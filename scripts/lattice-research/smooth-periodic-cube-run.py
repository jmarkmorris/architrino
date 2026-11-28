"""Replay neutral periodic cube releases and record their independent initial draws."""
import argparse
import csv
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from math import ceil, exp, pi, sqrt
from pathlib import Path

import numpy as np


@cache
def frozen_tail_per_source(length, cutoff):
    """Analytic shell majorant for the omitted acceleration from one source."""
    spacing = 2*pi/length
    half_diagonal = sqrt(3)*spacing/2
    radius = cutoff + 50 + 2*half_diagonal
    extent = ceil(radius/spacing)
    indices = np.arange(-extent, extent+1)
    squares = indices[:, None]**2 + indices[None, :]**2
    shell = 0.0
    # K1(k) <= exp(-k+1/(2k)) sqrt(pi/(2k)) by its cosh integral.
    for index in indices:
        norms = spacing*np.sqrt(squares + index**2)
        k = norms[(norms > cutoff-1e-10) & (norms <= radius+1e-10)]
        shell += np.sum(np.sqrt(pi/(2*k))*np.exp(-k+1/(2*k)))
    # Tile reciprocal space. Every point in a cell centered beyond radius
    # lies outside radius-half_diagonal and its norm differs by <= half_diagonal.
    inner = radius - half_diagonal
    exterior = 4*pi/spacing**3 * (inner**2+2*inner+2) * exp(-inner)
    exterior *= sqrt(pi/(2*radius)) * exp(1/(2*radius)+half_diagonal)
    return 1.0000001 * (4*pi/length**3) * (shell+exterior)


def initial_file(directory, n, length, seed, vmax=None, *, uniform_speed_min=None):
    speed_label = "" if vmax is None else f"-V{vmax:g}"
    if uniform_speed_min is not None:
        if vmax is None or not 0 <= uniform_speed_min <= vmax:
            raise ValueError("A uniform speed range requires 0 <= minimum <= maximum")
        speed_label = f"-uniform-speed-{uniform_speed_min:g}-{vmax:g}"
    path = directory / f"initial-N{n}-L{length:.9g}{speed_label}-s{seed}.csv"
    points = length * np.random.Generator(np.random.PCG64(seed)).random((n, 3))
    data = points
    header = ["p", "x", "y", "z"]
    if vmax is not None:
        rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed, 0x56454c])))
        u, v, w = rng.random((n, 3)).T
        cosine = 2*u-1
        phi = 2*pi*v
        if uniform_speed_min is None:
            radius = vmax*np.cbrt(w)
        else:
            radius = uniform_speed_min + (vmax-uniform_speed_min)*w
        radial = radius*np.sqrt(1-cosine**2)
        vectors = np.column_stack((radial*np.cos(phi), radial*np.sin(phi), radius*cosine))
        data = np.column_stack((points, vectors))
        header += ["vx", "vy", "vz"]
    with path.open("w") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(header)
        for i, xyz in enumerate(data):
            writer.writerow([(-1) ** i, *map(lambda v: format(v, ".17g"), xyz)])
    return path.name


def velocity_plan(out, group):
    if group == "velocity":
        cases = [(n,.75,s,v,.75,1.25,1/32,24) for s in range(201,217) for n in (64,128) for v in (.05,.2,.4)]
        label = "vcoast"
    elif group == "velocityrefine":
        cases = [(n,.75,s,v,.75,1.25,h,k) for s in (201,202,203,204) for n in (64,128) for v in (.05,.2,.4) for h,k in ((1/64,32),(1/128,40))]
        label = "vref"
    elif group == "velocitythreshold":
        cases = [(128,.75,s,.1,.75,1.25,1/32,24) for s in range(201,217)]
        cases += [(128,.75,s,.1,.75,1.25,h,k) for s in range(201,205) for h,k in ((1/64,32),(1/128,40))]
        label = "vthreshold"
    elif group == "velocitykick":
        cases = [(n,.75,s,v,0,1.25,1/32,24) for s in range(201,217) for n in (64,128) for v in (.05,.2,.4)]
        cases += [(n,.75,201,v,0,1.25,1/128,40) for n in (64,128) for v in (.05,.2,.4)]
        label = "vkick"
    elif group == "velocityladder":
        cases = [(n,4,s,v,.75,8,1/32,24) for s in (201,202,203,204) for n in (2,4,8,16,32) for v in (.05,.2,.4)]
        cases += [(1024,1.5,s,v,.75,1.25,1/32,24) for s in (201,202,203,204) for v in (.05,.2,.4)]
        label = "vladder"
    else:
        raise ValueError(group)
    runs = []
    for n,L,s,v,duration,T,h,K in cases:
        suffix = "" if h == 1/32 else f"-h{round(1/h)}"
        id_ = f"{label}-N{n}-L{L:g}-V{v:g}-D{duration:g}-s{s}{suffix}"
        runs.append(dict(id=id_,cohort=label,N=n,L=L,seed=s,vmax=v,D=duration,T=T,h=h,K=K,sample=1/16,
                         initial=initial_file(out,n,L,s,v),trajectory=id_+".csv",status=id_+".json"))
    return runs


def plan(out, group):
    if group == "manydense":
        runs = []
        for n in (256,1024,1025):
            L = .75*(256/128)**(1/3) if n==256 else 1.5
            for s in range(201,209):
                meshes = [(1/64,32),(1/128,40)] if s in (201,202) else [(1/64,32)]
                for h,K in meshes:
                    suffix = "-h128" if h==1/128 else ""
                    id_ = f"many-N{n}-s{s}{suffix}"
                    runs.append(dict(id=id_,cohort="many",N=n,L=L,seed=s,vmax=.05,D=.75,T=1.25,h=h,K=K,sample=1/64,
                                     meanFreeOptIn=(n%2!=0),polaritySum=n%2,initial=initial_file(out,n,L,s,.05),
                                     trajectory=id_+".csv",status=id_+".json"))
        return runs
    if group.startswith("velocity"):
        return velocity_plan(out, group)
    if group == "primary":
        seeds = [101, 102, 103, 104, 105, 106, 107, 108]
        specs = [("fixed4", n, 4, seed, 8, 1/32, 24) for n in [2,4,8,16,32,64,128] for seed in seeds]
        specs += [("fixed2", n, 2, seed, 4, 1/32, 24) for n in [2,4,8,16,32,64,128] for seed in seeds]
        specs += [("density", n, 4*(n/8)**(1/3), seed, 8*(n/8)**(1/3), 1/32, 24) for n in [2,4,16,32,64] for seed in seeds[:4]]
        specs += [("fixed8", n, 8, seed, 16, 1/32, 24) for n in [2,8,32,64] for seed in seeds[:4]]
    elif group == "small":
        specs=[(f"small{L:g}",n,L,seed,3*L,1/32,24) for L in [1,1.5,.75] for n in [8,16,32,64,128] for seed in [101,102,103,104]]
    elif group == "long":
        specs=[(f"long{L}",n,L,seed,10*L,1/32,24) for n,L in [(2,4),(2,8),(4,2),(4,4)] for seed in [101,102,103,104]]
    elif group == "selected":
        specs=[("long4fine",2,4,102,40,1/64,32),("long2",4,2,106,20,1/32,24),
               ("long2fine",4,2,106,20,1/64,32),("long4fine",2,4,101,40,1/64,32)]
        specs += [("tightfine",n,.75,seed,2.25,1/64,32) for n in [64,128] for seed in [101,102,103,104]]
        specs += [("tighter",n,.75,101,2.25,1/128,40) for n in [64,128]]
        specs += [("small0.625",n,.625,seed,1.875,1/64,32) for n in [64,128] for seed in [101,102,103,104]]
    elif group == "extension":
        specs=[("extend4",2,4,102,48,1/32,24),("extend4fine",2,4,102,48,1/64,32),
               ("extend2",4,2,106,40,1/32,24),("extend2fine",4,2,106,40,1/64,32)]
    elif group == "heldout":
        specs=[("heldout",n,.75,seed,1.25,1/32,24) for seed in range(201,217) for n in (64,128)]
    elif group == "largebox":
        specs=[("largebox",n,.75*(n/128)**(1/3),seed,1.25,1/32,24)
               for n in (256,512,1024) for seed in range(201,205)]
    elif group == "refine":
        specs=[(f"refine{L}",n,L,seed,2*L,1/64,32) for L in [2,4] for n in [2,8,32,64] for seed in [101,102,103]]
    else:
        raise ValueError(group)
    desc = []
    for cohort,n,L,seed,T,h,K in specs:
        id_ = f"{cohort}-N{n}-s{seed}"
        desc.append(dict(id=id_,cohort=cohort,N=n,L=L,seed=seed,T=T,h=h,K=K,sample=1/16,
                         initial=initial_file(out,n,L,seed),trajectory=id_+".csv",status=id_+".json"))
    return desc


def main():
    a=argparse.ArgumentParser()
    a.add_argument("--out",type=Path,required=True)
    a.add_argument("--binary",type=Path,required=True)
    a.add_argument("--group",choices=["primary","refine","small","long","selected","extension","heldout","largebox",
                                      "velocity","velocityrefine","velocitykick","velocityladder","velocitythreshold","manydense"],default="primary")
    a.add_argument("--prepare",action="store_true")
    a.add_argument("--verify",action="store_true")
    a.add_argument("--workers",type=int,default=4)
    args=a.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    manifest=args.out/f"manifest-{args.group}.json"
    if args.prepare:
        runs=plan(args.out,args.group)
        record=dict(law="smooth-short-range/v1",coupling=1,receptionLength=1,wakeSpeed=1,
                                           wavenumberField="K is the reciprocal wavenumber cutoff",
                                           random="NumPy PCG64; sequential uniform XYZ by ID, even/odd +/-",
                                           runs=runs)
        if args.group.startswith("velocity") or args.group=="manydense":
            record["velocitySampler"]="Independent PCG64(SeedSequence([seed,0x56454c])); three uniform values U,V,W per member. cos(theta)=2U-1, phi=2*pi*V, speed=vmax*cbrt(W)."
            record["preparation"]="Static at x-Dv before -D; kick at -D and straight motion until free release at t=0. Stationary trace at isolated kick-front equality."
        if args.group=="manydense":
            record["periodicConvention"]="Zero spatially constant frozen vector field. Odd N=1025 opts in to this convention at net polarity +1. Global sign reversal leaves all accelerations invariant."
        manifest.write_text(json.dumps(record,indent=2)+"\n")
        print("prepared",len(runs),manifest,flush=True);return
    runs=json.loads(manifest.read_text())["runs"]
    if args.verify:
        checks=[]
        for r in runs:
            status=json.loads((args.out/r["status"]).read_text())
            data=np.loadtxt(args.out/r["trajectory"],delimiter=",",skiprows=1,ndmin=2)
            n=r["N"]
            if len(data)%n or data.shape[1]!=12 or not np.all(np.isfinite(data)):
                raise ValueError(r["id"]+" has malformed Cartesian frames")
            frames=data.reshape(-1,n,12)
            times=frames[:,0,0]
            initial=np.loadtxt(args.out/r["initial"],delimiter=",",skiprows=1,ndmin=2)
            assert len(initial)==n and sum(initial[:,0])==r.get("polaritySum",0)
            if "meanFreeOptIn" in r:
                assert status["meanFreeOptIn"]==r["meanFreeOptIn"] and status["polaritySum"]==r["polaritySum"]
            assert np.all(frames[:,:,0]==times[:,None]) and np.all(frames[:,:,1]==np.arange(n))
            assert np.all(frames[:,:,2]==initial[:,0]) and np.all(frames[0,:,3:6]==initial[:,1:4])
            velocity = initial[:,4:7] if "vmax" in r else np.zeros((n,3))
            assert np.all(frames[0,:,6:9]==velocity) and times[0]==0
            if "vmax" in r:
                assert status["coastDuration"]==r["D"] and np.max(np.linalg.norm(velocity,axis=1))<=r["vmax"]
            assert np.all(np.diff(times)>0) and max(np.diff(times),default=0)<=r["sample"]+1e-12
            assert abs(times[-1]-status["last"])<1e-13 and status["N"]==n and status["L"]==r["L"]
            assert status["maxCommittedSpeedBound"]<.975 and status["minJacob"]>0
            if status["status"]=="speed_guard":assert status["guardAttempt"]>=.975
            elif status["status"]=="reached":assert r["T"]-1e-12<=times[-1]<r["T"]+r["h"]+1e-12
            else:raise ValueError("unknown run status")
            # Translation symmetry of the old spatial potential cancels the
            # initial accelerations of every ordered pair against its reverse.
            balance=np.linalg.norm(frames[0,:,9:12].sum(axis=0))
            if r.get("D",0)==0:assert balance<1e-11*(1+n)
            checks.append(dict(id=r["id"],frames=len(times),last=float(times[-1]),
                               status=status["status"],initialAccelerationSum=float(balance),
                               staticFieldTruncationUpper=n*frozen_tail_per_source(r["L"],status["maxWavenumber"])))
        (args.out/f"verification-{args.group}.json").write_text(json.dumps(checks,indent=2)+"\n")
        print("verified",len(checks),"trajectories",sum(c["frames"] for c in checks),"complete frames");return
    def one(r):
        cmd=[str(args.binary),str(r["L"]),str(r["h"]),str(r["T"]),str(r["sample"]),str(r["K"]),
             str(args.out/r["initial"]),str(args.out/r["trajectory"]),str(args.out/r["status"])]
        if "D" in r:cmd.append(str(r["D"]))
        if r.get("meanFreeOptIn"):cmd.append("--mean-free")
        with (args.out/(r["id"]+".log")).open("w") as log:
            subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
        data=json.loads((args.out/r["status"]).read_text())
        print(r["id"], data["status"],data["last"],"of",r["T"],flush=True)
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        list(workers.map(one,runs))


if __name__=="__main__":
    main()
