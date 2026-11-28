"""Direct retarded-row integrations of axial, perturbed, and resonant translating pairs."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import subprocess
import time

ap=ArgumentParser()
ap.add_argument("--direct",type=Path,required=True)
ap.add_argument("--floquet",type=Path,required=True)
ap.add_argument("--out",type=Path,required=True)
ap.add_argument("--workers",type=int,default=6)
args=ap.parse_args()
if not 1<=args.workers<=7: ap.error("workers must be between 1 and 7")
# name,U,beta,transverse position,initial relative velocity,cycles,steps per period
cases=[
    ("u2-line-256",2,.1,0,0,0,0,0,1000,256),
    ("u2-line-512",2,.1,0,0,0,0,0,1000,512),
    ("u2-line-1024",2,.1,0,0,0,0,0,1000,1024),
    ("u2-line-long",2,.1,0,0,0,0,0,10000,1024),
    ("u2-tilt-tiny",2,.1,1e-6,0,0,0,0,1000,1024),
    ("u2-tilt-finite",2,.1,.03,.02,0,.005,.01,10000,1024),
    ("u2-broad",2,.5,.04,-.01,0,.001,.004,1000,2048),
    ("u1p1-nearwake",1.1,.4,.003,0,0,.001,0,1000,1024),
    ("u3-transverse",3,.25,.2,.05,0,-.006,.01,2000,1536),
    ("u1p885-resonance-8192",1.885,.9875,1e-7,0,0,0,0,220,8192),
    ("u1p885-resonance-16384",1.885,.9875,1e-7,0,0,0,0,220,16384),
    ("u1p885-line-16384",1.885,.9875,0,0,0,0,0,100,16384),
]
args.out.mkdir(parents=True,exist_ok=True)
def run(case):
    name,u,beta,y,z,vx,vy,vz,cycles,n=case
    # Only the initial turning gap and nominal timestep use the independent
    # phase-quadrature data. The direct instrument locates subsequent turns.
    reduced=next(csv.reader([subprocess.check_output([args.floquet,str(u),str(beta),"8192"],text=True).strip()]))
    gap,period=reduced[4],reduced[11]
    start=time.monotonic()
    subprocess.run([args.direct,str(u),gap,str(y),str(z),str(vx),str(vy),str(vz),period,str(cycles),str(n),
                    args.out/(name+"-samples.csv"),args.out/(name+"-summary.csv")],check=True)
    print(name,round(time.monotonic()-start,2),"s",flush=True)
with ThreadPoolExecutor(args.workers) as workers: list(workers.map(run,cases))
