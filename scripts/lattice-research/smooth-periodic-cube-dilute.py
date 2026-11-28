"""Run uniform neutral and one-excess populations at equal dilute number density."""

import argparse
import json
import math
import os
from pathlib import Path
from runpy import run_path
import subprocess
import tempfile
import time

import numpy as np
from scipy.special import k1


HERE=Path(__file__).parent
frozen=run_path(str(HERE/"smooth-periodic-static-grid.py"))
initial_file=run_path(str(HERE/"smooth-periodic-cube-run.py"))["initial_file"]


def simulate(binary, directory, scratch, rows, initial, side, cutoff, step, sample, end, label, coast, grid_spacing):
    sites=np.column_stack([rows[k]-coast*rows["v"+k] for k in "xyz"])
    start=time.monotonic()
    grid=frozen["field_grid"](sites,rows["p"],side,cutoff,grid_spacing)
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        field=Path(tmp)/"frozen.bin"
        frozen["save_grid"](field,sites,rows["p"],side,cutoff,grid)
        grid_nodes=len(grid)
        del grid
        args=[binary, str(side),str(step),str(end),str(sample),str(cutoff),directory/initial,
              directory/(label+".csv"),directory/(label+".json"),str(coast)]
        if sum(rows["p"]):
            args.append("--mean-free")
        env=dict(os.environ,ARCHITRINO_PERIODIC_STATIC_GRID=str(field))
        subprocess.run(args,env=env,check=True)
    status=json.loads((directory/(label+".json")).read_text())
    print(label,status["status"],status["last"],"nodes",grid_nodes,"wall seconds",round(time.monotonic()-start,2),flush=True)
    return status


def check(args):
    side=4
    initial=initial_file(args.out,5,side,716,0.)
    rows=np.genfromtxt(args.out/initial,names=True,delimiter=",")
    k=2*math.pi/side
    label="known-odd-six-modes"
    simulate(args.binary,args.out,args.scratch,rows,initial,side,1.1*k,1/64,1/64,0,label,0,.15)
    x=np.column_stack([rows[d] for d in "xyz"])
    a=rows["p"][:,None]*np.sum(np.sin(k*(x[:,None,:]-x[None,:,:]))*rows["p"][None,:,None],axis=1)
    truth=a*(8*math.pi/side**3)*k1(k)
    trace=np.genfromtxt(args.out/(label+".csv"),names=True,delimiter=",")
    got=np.column_stack([trace["a"+d] for d in "xyz"])
    err=np.max(abs(got-truth))
    assert err<3e-7,(err,got,truth)
    print(f"Odd five-site off-grid C++ interpolant versus exact six-wave field: {err:.3g}",flush=True)


def stratified_file(out, initial, side, n, seed):
    """One member of each polarity near separate quarter-cell sites in every cell."""
    shape={256:(4,4,8),1024:(8,8,8),1025:(8,8,8)}[n]
    cells=np.array(list(np.ndindex(shape)))
    rng=np.random.default_rng(np.random.SeedSequence([seed,0x53545241]))
    rows=np.loadtxt(out/initial,delimiter=",",skiprows=1)
    # The odd extra has a uniform position independent of the other draws.
    shifts=np.tile([[.25,.25,.25],[.75,.75,.75]],(len(cells),1))
    jitter=rng.uniform(-.15,.15,(2*len(cells),3))
    rows[:2*len(cells),1:4]=(np.repeat(cells,2,axis=0)+shifts+jitter)*(side/np.array(shape))
    name="stratified-"+initial
    np.savetxt(out/name,rows,delimiter=",",header="p,x,y,z,vx,vy,vz",comments="",fmt="%.17g")
    return name


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--binary",type=Path,required=True)
    parser.add_argument("--scratch",type=Path,required=True)
    parser.add_argument("--control",action="store_true")
    parser.add_argument("--stratified",action="store_true")
    parser.add_argument("--pop",type=int,nargs="+",default=[256,1024,1025])
    parser.add_argument("--seeds",type=int,nargs="+",default=[201,202])
    parser.add_argument("--spacing",type=float,default=4.)
    parser.add_argument("--step",type=float,default=1/32)
    parser.add_argument("--cutoff",type=float,default=16.)
    parser.add_argument("--grid-spacing",type=float,default=.20)
    parser.add_argument("--end",type=float,default=12.)
    parser.add_argument("--suffix",default="")
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True);args.scratch.mkdir(parents=True,exist_ok=True)
    if args.control:
        check(args)
        return
    for seed in args.seeds:
        for n in args.pop:
            baseline=n if n%2==0 else n-1
            side=args.spacing*baseline**(1/3)
            initial=initial_file(args.out,n,side,seed,.05)
            if args.stratified:
                initial=stratified_file(args.out,initial,side,n,seed)
            rows=np.genfromtxt(args.out/initial,names=True,delimiter=",")
            cohort="stratified" if args.stratified else "dilute"
            label=f"{cohort}-a{args.spacing:g}-N{n}-s{seed}{args.suffix}"
            simulate(args.binary,args.out,args.scratch,rows,initial,side,args.cutoff,args.step,1/16,
                     args.end,label,.75,args.grid_spacing)


if __name__=="__main__":
    main()
