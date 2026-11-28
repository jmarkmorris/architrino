"""Reproduce the inclined dyadic launch with all spatial root branches and retain its trace."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--binary',type=Path,required=True);p.add_argument('--directory',type=Path,required=True)
    p.add_argument('--mesh',type=int,nargs='+',required=True);p.add_argument('--time',type=int,required=True)
    p.add_argument('--workers',type=int,default=2);p.add_argument('--stride',type=float,default=.125)
    p.add_argument('--keep-all-panels',action='store_true')
    args=p.parse_args()
    def run(n):
        path=args.directory/(f'dyadic-h{n}-t{args.time}'+('-all' if args.keep_all_panels else '')+'.csv')
        env=dict(os.environ,ARCHITRINO_SPATIAL_TRACE_CADENCE=str(args.stride))
        if not args.keep_all_panels:env['ARCHITRINO_SPATIAL_PRUNE_AFTER']='16'
        with path.open('x') as out:
            proc=subprocess.run([str(args.binary),'5.3125','.98828125','.4375','0','-.0546875',
                    str(1/n),str(args.time),'8','0','0','-.046875','.98046875'],env=env,stdout=out)
        if proc.returncode:raise RuntimeError(f'{path} stopped with code {proc.returncode}')
        return path
    with ThreadPoolExecutor(args.workers) as pool:
        for path in pool.map(run,args.mesh):print(path,flush=True)


if __name__=='__main__':main()
