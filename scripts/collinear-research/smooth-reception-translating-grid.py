"""Tabulate periods and transverse monodromy of the exact translating family."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from decimal import Decimal
from pathlib import Path
import subprocess
import time

ap=argparse.ArgumentParser()
ap.add_argument("--probe",type=Path,required=True)
ap.add_argument("--out",type=Path,required=True)
ap.add_argument("--u",nargs=3,type=Decimal,required=True,metavar=("FIRST","LAST","STEP"))
ap.add_argument("--fractions",type=int,required=True)
ap.add_argument("--steps",type=int,required=True)
ap.add_argument("--workers",type=int,default=6)
args=ap.parse_args()
if not (1<=args.workers<=7 and args.fractions>=1 and args.steps>=4):
    ap.error("unusable grid or worker allocation")
low,high,step=args.u
if not (1<low<=high and step>0): ap.error("require ordered superwake speed grid")
speeds=[]
while low<=high:
    speeds.append(str(low)); low+=step
def row(speed):
    return subprocess.check_output([args.probe,"--row",speed,str(args.fractions),str(args.steps)],text=True)
args.out.parent.mkdir(parents=True,exist_ok=True)
start=time.monotonic()
with ThreadPoolExecutor(args.workers) as workers,args.out.open("w") as f:
    f.write("U,beta,half_steps,Dstar,Dmin,Dmax,relative_speed_max,Vmin,E,k_axial,k_transverse,period,trace,half_determinant_defect\n")
    for i,block in enumerate(workers.map(row,speeds),1):
        f.write(block); f.flush()
        if i%100==0: print(i,"of",len(speeds),flush=True)
print(len(speeds)*args.fractions,"cells in",time.monotonic()-start,"s",flush=True)
