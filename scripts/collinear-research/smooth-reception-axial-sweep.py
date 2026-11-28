"""Parallel parameter sweep of the compiled axial smooth-reception research instrument."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
import csv
from decimal import Decimal
from pathlib import Path
import subprocess
import time

parser = ArgumentParser()
parser.add_argument("mode", choices=["contact", "release"])
parser.add_argument("--probe", type=Path, required=True)
parser.add_argument("--out", type=Path, required=True)
parser.add_argument("--name", required=True)
parser.add_argument("--h", required=True)
parser.add_argument("--horizon", required=True)
parser.add_argument("--range", nargs=3, type=Decimal, metavar=("START", "STOP", "STEP"))
parser.add_argument("--values", nargs="+", type=Decimal)
parser.add_argument("--workers", type=int, default=7)
parser.add_argument("--events", action="store_true")
args = parser.parse_args()
if args.workers < 1 or args.workers > 7:
    parser.error("workers must be in [1,7]")
values = list(args.values or [])
if args.range:
    low, high, step = args.range
    if step <= 0 or low > high:
        parser.error("require ascending scan")
    while low <= high:
        values.append(low)
        low += step
if not values:
    parser.error("provide --values or --range")
args.out.mkdir(parents=True, exist_ok=True)
headers = "seed,omega,phase,h,horizon,stop,t,x,v,max_speed,crossings,turns,first_turn,last_turn,last_cross_speed".split(",")

def sample(value):
    v = str(value)
    event_path = args.out / f"{args.name}-{v}-events.csv" if args.events else "/dev/null"
    seed = ["--contact", v] if args.mode == "contact" else [v, "0", "0"]
    run = subprocess.run([args.probe, *seed, args.h, args.horizon, event_path],
                         capture_output=True, text=True, check=True)
    row = next(csv.reader([run.stdout.strip()]))
    if len(row) != len(headers):
        raise ValueError(f"unexpected output for {value}: {run.stdout!r}")
    return row

started = time.monotonic()
with ThreadPoolExecutor(args.workers) as workers, (args.out / f"{args.name}.csv").open("w") as report:
    writer = csv.writer(report)
    writer.writerow(headers)
    for i, row in enumerate(workers.map(sample, values), 1):
        writer.writerow(row)
        report.flush()
        if i % 100 == 0:
            print(f"{i}/{len(values)} rows at {time.monotonic()-started:.1f} s", flush=True)
print(f"{len(values)} rows in {time.monotonic()-started:.1f} s", flush=True)
