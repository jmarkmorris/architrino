"""Run the directed two-path capture certificate with the designated first-event bounds."""
from argparse import ArgumentParser
from pathlib import Path
import hashlib
import json
import subprocess
import tempfile

ap=ArgumentParser()
ap.add_argument("--entry",type=Path,required=True);ap.add_argument("--source",type=Path,required=True)
ap.add_argument("--probe",type=Path,required=True);ap.add_argument("--divisor",type=int,default=8192)
ap.add_argument("--out",type=Path,required=True)
args=ap.parse_args()
if args.divisor<128 or args.divisor&(args.divisor-1):ap.error("use a dyadic divisor")
data=json.loads(args.entry.read_text());atlas=json.loads(args.source.read_text())
parameter_keys=["initial_gap","initial_drift"]
if any(key in record for key in parameter_keys for record in [data,atlas]):
    for key in parameter_keys:
        if key not in data or key not in atlas or data[key]!=atlas[key]:
            raise ValueError(f"entry and source must declare identical values for {key}")
else:
    parameter_keys=[]
if atlas["columns"]!=["normal","t_min","t_max","W_min","W_max","H_min","H_max","v_min","v_max"]:
    raise ValueError(f"unexpected source atlas columns: {atlas['columns']}")
args.out.parent.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=args.out.parent) as temp:
    area=Path(temp);meta=area/"entry.txt";source=area/"source.txt"
    keys=["overtake_time","A_W_contact","right_speed","A_two_ancient_time","A_two_ancient_speed"]
    with meta.open("w") as f:
        for key in keys+parameter_keys: print(*data[key],file=f)
    with source.open("w") as f:
        for row in atlas["rows"]:print(*row[1:],file=f)
    out=subprocess.run([args.probe,meta,source,str(args.divisor)],capture_output=True,text=True)
    receipt=dict(divisor=args.divisor,entry=args.entry.name,source=args.source.name,
                 entry_sha256=hashlib.sha256(args.entry.read_bytes()).hexdigest(),
                 source_sha256=hashlib.sha256(args.source.read_bytes()).hexdigest(),
                 initial_gap=data.get("initial_gap",[6,6]),initial_drift=data.get("initial_drift",["199/200","199/200"]),
                 exit=out.returncode,result=out.stdout,diagnostic=out.stderr)
    args.out.write_text(json.dumps(receipt,indent=2)+"\n")
    print(out.stdout,flush=True)
    if out.returncode:raise RuntimeError(out.stderr)
