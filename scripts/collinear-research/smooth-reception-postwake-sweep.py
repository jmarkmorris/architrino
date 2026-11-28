"""Run a bounded follow-up on all selected wake exits, retaining each unresolved history."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import subprocess
import sys
import time

ap=argparse.ArgumentParser()
ap.add_argument("--screen",type=Path,required=True)
ap.add_argument("--mode",choices=["release","contact"],required=True)
ap.add_argument("--probe",type=Path,required=True)
ap.add_argument("--out",type=Path,required=True)
ap.add_argument("--step",type=float,required=True)
ap.add_argument("--workers",type=int,default=6)
ap.add_argument("--seed",nargs="*",type=float)
args=ap.parse_args()
if not 1<=args.workers<=7: ap.error("worker allocation")
screen=list(csv.DictReader(args.screen.open()))
seeds=sorted({float(r["seed"]) for r in screen if r["stop"]=="subwake_boundary"})
if args.seed: seeds=sorted(set(args.seed))
args.out.mkdir(parents=True,exist_ok=True)
start=time.monotonic()
def one(seed):
    dest=args.out/(f"{args.mode}-{seed:.12g}.json")
    cmd=[sys.executable,Path(__file__).with_name("smooth-reception-axial-postwake.py"),
         "--mode",args.mode,"--seed",str(seed),"--probe",args.probe,"--step",str(args.step),"--out",dest]
    result=subprocess.run(cmd,capture_output=True,text=True)
    if result.returncode:
        lines=result.stderr.strip().splitlines()
        category="unresolved"
        if "prefix ended at " in result.stderr: category="changed_prefix_classification"
        err=lines[-1] if lines else f"process exit {result.returncode}"
        (dest.with_suffix(".log")).write_text(result.stderr)
        return [seed,category,"","","","","","","",err]
    j=json.loads(dest.read_text())
    return [seed,j["terminal"],j["birth_t"],j["birth_x"],j["contact_v"],j["fold_v"],j["v"],
            j["terminal_speed"],j["recross_acceleration"],""]
with ThreadPoolExecutor(args.workers) as workers,(args.out/"summary.csv").open("w") as f:
    w=csv.writer(f);w.writerow("seed,status,birth_t,birth_x,contact_v,fold_v,last_v,asymptotic_speed,recross_acceleration,detail".split(","))
    for i,row in enumerate(workers.map(one,seeds),1):
        w.writerow(row);f.flush()
        if i%50==0: print(i,"/",len(seeds),round(time.monotonic()-start,1),"s",flush=True)
print(len(seeds),"completed",round(time.monotonic()-start,1),"s",flush=True)
