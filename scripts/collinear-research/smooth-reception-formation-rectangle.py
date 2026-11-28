"""Enclose a rectangular continuum of collinear preparations on exact decimal tiles."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from itertools import product
import hashlib
import json
from pathlib import Path
from shutil import copy2
import subprocess
import sys


def partition(center, half_width, count):
    radius = half_width / count
    cells = [(center - half_width + (2*i+1)*radius, radius) for i in range(count)]
    endpoints = [(c-r, c+r) for c,r in cells]
    if endpoints[0][0] != center-half_width or endpoints[-1][1] != center+half_width:
        raise ValueError("inexact decimal end of tile")
    if any(a[1] != b[0] for a,b in zip(endpoints,endpoints[1:])):
        raise ValueError("gap between decimal tiles")
    return cells


def controls():
    d = Decimal
    assert partition(d(1),d(2),4) == [(d("-.5"),d(".5")), (d(".5"),d(".5")),
                                       (d("1.5"),d(".5")), (d("2.5"),d(".5"))]
    corners = list(product(partition(d(0),d(1),2),partition(d(0),d(1),2)))
    assert len(corners) == 4 and corners[-1] == ((d(".5"),d(".5")),(d(".5"),d(".5")))
    print("Exact tile endpoints, shared boundaries and Cartesian product passed.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--controls", action="store_true")
    ap.add_argument("--prefix", type=Path)
    ap.add_argument("--probe", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--gap-center", type=Decimal, default=Decimal(6))
    ap.add_argument("--drift-center", type=Decimal, default=Decimal(".995"))
    ap.add_argument("--gap-half-width", type=Decimal)
    ap.add_argument("--drift-half-width", type=Decimal)
    ap.add_argument("--axis-tiles", type=int, default=2)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--divisor", type=int, default=32768)
    args=ap.parse_args()
    if args.controls:
        controls()
        return
    if not all((args.prefix,args.probe,args.out,args.gap_half_width,args.drift_half_width)):
        ap.error("prefix, probe, output and widths are required")
    if not (1 <= args.workers <= 7 and 1 <= args.axis_tiles <= 100):
        ap.error("worker or tile count outside supported range")
    gaps=partition(args.gap_center,args.gap_half_width,args.axis_tiles)
    drifts=partition(args.drift_center,args.drift_half_width,args.axis_tiles)
    args.out.mkdir(parents=True,exist_ok=True)
    # One launch studies one immutable pair of instruments even while the
    # shared checkout continues improving other initial histories.
    snapshot=args.out/"instruments"
    snapshot.mkdir(exist_ok=True)
    prefix=Path(copy2(args.prefix,snapshot/"first.py"))
    enclosure=Path(copy2(args.probe,snapshot/"enclosure"))
    second=Path(copy2(Path(__file__).with_name("smooth-reception-formation-certificate.py"),snapshot/"second.py"))
    known=snapshot/"first-known.json"
    subprocess.run([sys.executable,str(prefix),"known","--output",str(known)],check=True,capture_output=True)
    subprocess.run([str(enclosure),"--controls"],check=True,capture_output=True)

    def solve(item):
        (i,(gap,dg)),(k,(drift,du))=item
        dest=args.out/f"tile-{i}-{k}"
        dest.mkdir(exist_ok=True)
        entry=dest/"prefix.json"
        atlas=dest/"source.json"
        receipt=dest/"entrance.json"
        launch=[sys.executable,str(prefix),"prefix","--control",str(known),
                "--bins","8192","--refine","6","--output",str(entry),"--envelope",str(atlas),
                "--gap-center",str(gap),"--drift-center",str(drift),
                "--gap-half-width",str(dg),"--drift-half-width",str(du)]
        with (dest/"run.log").open("w") as log:
            proc=subprocess.run(launch,stdout=log,stderr=subprocess.STDOUT)
            if proc.returncode==0:
                proc=subprocess.run([sys.executable,str(second),"--entry",str(entry),"--source",str(atlas),
                                     "--probe",str(enclosure),"--divisor",str(args.divisor),"--out",str(receipt)],
                                    stdout=log,stderr=subprocess.STDOUT)
        return dict(tile=[i,k],gap=[str(gap-dg),str(gap+dg)],drift=[str(drift-du),str(drift+du)],
                    exit=proc.returncode,receipt=str(receipt.relative_to(args.out)))

    with ThreadPoolExecutor(args.workers) as pool:
        rows=list(pool.map(solve,product(enumerate(gaps),enumerate(drifts))))
    passed=sum(row["exit"]==0 for row in rows)
    summary=dict(passed=passed,total=len(rows),gap_center=str(args.gap_center),
                 drift_center=str(args.drift_center),gap_half_width=str(args.gap_half_width),
                 drift_half_width=str(args.drift_half_width),tiles=rows,
                 sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [prefix,second,enclosure]})
    (args.out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(f"{passed}/{len(rows)} verified tiles",flush=True)
    if passed!=len(rows):
        sys.exit(1)


if __name__=="__main__":
    main()
