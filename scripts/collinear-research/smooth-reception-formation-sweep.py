"""Map released affine subwake histories with the weak two-path instrument."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import subprocess
import time

ap=ArgumentParser()
ap.add_argument("--probe",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
ap.add_argument("--gaps",nargs="+",type=float);ap.add_argument("--left",nargs="+",type=float)
ap.add_argument("--right",nargs="+",type=float);ap.add_argument("--same",action="store_true")
ap.add_argument("--cases",type=Path);ap.add_argument("--h",type=float,required=True)
ap.add_argument("--horizon",type=float,required=True);ap.add_argument("--workers",type=int,default=6)
ap.add_argument("--retain",action="store_true");ap.add_argument("--stride",type=int,default=50)
args=ap.parse_args()
if not 1<=args.workers<=7:ap.error("worker allocation")
if args.cases:
    with args.cases.open() as f: cases=[(float(r["gap"]),float(r["vl"]),float(r["vr"])) for r in csv.DictReader(f)]
else:
    cases=[(d,l,r)for d in args.gaps for l in args.left for r in ([l] if args.same else args.right)]
headers="gap,vl,vr,h,horizon,status,t,x0,x1,v0,v1,births,folds,contacts,both_time,co_turns,last_turn,frozen_energy,frozen_margin,tail_min_gap,tail_max_gap,min_fold_transversality".split(",")
args.out.parent.mkdir(parents=True,exist_ok=True)
def run(case):
    d,l,r=case
    stem=args.out.parent/(args.out.stem+f"-d{d:g}-l{l:g}-r{r:g}")
    event=str(stem)+"-events.csv" if args.retain else "/dev/null"
    trace=str(stem)+"-trace.csv" if args.retain else "/dev/null"
    out=subprocess.run([args.probe,str(d),str(l),str(r),str(args.h),str(args.horizon),event,trace,str(args.stride)],
                       capture_output=True,text=True)
    if out.returncode: return [d,l,r,args.h,args.horizon,"error: "+out.stderr.strip()]+[""]*(len(headers)-6)
    row=next(csv.reader([out.stdout.strip()]))
    if len(headers)!=len(row):raise ValueError(row)
    return row
start=time.monotonic()
with ThreadPoolExecutor(args.workers) as workers,args.out.open("w") as f:
    w=csv.writer(f);w.writerow(headers)
    for i,r in enumerate(workers.map(run,cases),1):
        w.writerow(r);f.flush()
        if i%100==0:print(i,"/",len(cases),round(time.monotonic()-start,1),"s",flush=True)
print("finished",len(cases),round(time.monotonic()-start,1),"s",flush=True)
