"""Bracket changes of outcome on two explicitly sampled emission-clock families."""
from argparse import ArgumentParser
import csv
from pathlib import Path
import subprocess

ap=ArgumentParser()
ap.add_argument("family",choices=["return","outgoing"])
ap.add_argument("--probe",type=Path,required=True)
ap.add_argument("--out",type=Path,required=True)
ap.add_argument("--step",type=float,required=True)
ap.add_argument("--width",type=float,default=1e-6)
args=ap.parse_args()
outgoing=args.family=="outgoing"
lo,hi=(.921,.923) if outgoing else (.753,.754)
def calc(p,writer,stream):
    argv=[args.probe,str(p),str(args.step),"50000000" if outgoing else "50"]
    if outgoing: argv.append("--outgoing")
    row=next(csv.reader([subprocess.check_output(argv,text=True).strip()]))
    writer.writerow(row)
    stream.flush()
    if row[2] in {"first_return","outward_turn","outward_turn_bound"}: return -1
    if row[2] in {"subwake_boundary","outward_escape_lyapunov"}: return 1
    raise RuntimeError("unclassified bracket point: "+repr(row))
with args.out.open("w") as f:
    writer=csv.writer(f)
    writer.writerow("p,ds,status,emitter_t,receiver_t,x,v,turn,work,work_residual".split(","))
    if calc(lo,writer,f)!=-1 or calc(hi,writer,f)!=1: raise RuntimeError("invalid bracket endpoints")
    while hi-lo>args.width:
        p=(lo+hi)/2
        if calc(p,writer,f)<0: lo=p
        else: hi=p
print(args.family,args.step,lo,hi,flush=True)
