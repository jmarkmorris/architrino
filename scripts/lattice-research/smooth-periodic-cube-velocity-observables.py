"""Compare each signed cube pattern with its initial state and matched straight-line motion."""

import argparse
import csv
import json
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.spatial import cKDTree


HERE = Path(__file__).parent
read_history = run_path(str(HERE / "smooth-periodic-cube-observables.py"))["read_history"]
intensity = run_path(str(HERE / "smooth-periodic-cube-modes.py"))["intensity"]


def local_composition(x, q, length):
    tree = cKDTree(x % length, boxsize=length)
    distance, neighbors = tree.query(tree.data, k=2)
    return np.mean(q == q[neighbors[:,1]]), np.mean(distance[:,1])


def frame_measures(x, q, length):
    power, number, _, projection = intensity(x, q, length)
    signed = power.mean(axis=1)
    return {
        "projection": projection,
        "power": signed,
        "unsigned_power": number.mean(axis=1),
        "amplitude_ratio": np.sqrt(signed / signed[0]) if signed[0] > 0 else np.full(len(x),np.nan),
    }


def check():
    # Two opposite sites a quarter period apart move by half a cell, reversing
    # the only nonzero signed mode without changing its magnitude or neighbor.
    x = np.array([[[.1,.3,.1],[.35,.3,.1]],[[.6,.3,.1],[.85,.3,.1]]])
    q = np.array([1,-1])
    values = frame_measures(x,q,1.)
    np.testing.assert_allclose(values["projection"], [1,-1])
    np.testing.assert_allclose(values["amplitude_ratio"], [1,1])
    np.testing.assert_allclose(local_composition(x[0],q,1.), [0,.25])
    # The two closest pairs straddle the boundary and share polarity.
    y = np.array([[.98,0,0],[.02,0,0],[.47,0,0],[.53,0,0]])
    np.testing.assert_allclose(local_composition(y,np.array([1,1,-1,-1]),1.), [1,.05])
    print("Known phase reversal, fixed amplitude, and two nearest-neighbor geometries passed.")


def run_records(manifest):
    for row in json.loads(manifest.read_text())["runs"]:
        status = json.loads((manifest.parent / row["status"]).read_text())
        t,q,x,v = read_history(manifest.parent / row["trajectory"])
        length = row["L"]
        ballistic = x[0,None] + t[:,None,None]*v[0,None]
        dynamics = frame_measures(x,q,length)
        coasting = frame_measures(ballistic,q,length)
        for i,ti in enumerate(t):
            if ti > 1.25:
                continue
            same, gap = local_composition(x[i],q,length)
            free_same, free_gap = local_composition(ballistic[i],q,length)
            yield dict(id=row["id"], h=row["h"], cohort=row["cohort"], seed=row["seed"], N=len(q), L=length, t=ti,
                       last=status["last"], status=status["status"],
                       vmax=row.get("vmax",0.), coast=row.get("D", row.get("coast",0.)),
                       init_rms=np.sqrt(np.mean(np.sum(v[0]**2,axis=1))),
                       **{k: values[i] for k,values in dynamics.items()},
                       **{"free_"+k: values[i] for k,values in coasting.items()},
                       same=same, gap=gap, free_same=free_same, free_gap=free_gap)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--control",action="store_true")
    p.add_argument("--manifest",nargs="+",type=Path)
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    if args.control:
        check()
        return
    with args.output.open("w") as f:
        writer=None
        for manifest in args.manifest:
            for record in run_records(manifest):
                if writer is None:
                    writer=csv.DictWriter(f,fieldnames=record)
                    writer.writeheader()
                writer.writerow(record)


if __name__=="__main__":
    main()
