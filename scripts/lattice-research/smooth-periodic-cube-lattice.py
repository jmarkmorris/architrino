"""Compare neutral checkerboards in the periodic cube before and after positional disorder."""

import argparse
import itertools
import json
import subprocess
from pathlib import Path

import numpy as np


def layout(cells, length, jitter):
    grid = np.array(list(itertools.product(range(cells), repeat=3)))
    signs = 1 - 2 * (grid.sum(axis=1) % 2)
    spacing = length / cells
    ideal = (grid + .5) * spacing
    rng = np.random.default_rng(20261123)
    directions = rng.normal(size=ideal.shape)
    shift = jitter * spacing * directions / np.linalg.norm(directions, axis=1, keepdims=True)
    return signs, ideal, ideal + shift


def run(binary, directory, cells, jitter, h, time):
    length = 4
    signs, ideal, start = layout(cells, length, jitter)
    n = len(signs)
    prefix = directory / f"grid{cells}-j{jitter:g}-h{h:g}"
    initial = Path(str(prefix) + ".init.csv")
    trace = Path(str(prefix) + ".csv")
    status = Path(str(prefix) + ".json")
    np.savetxt(initial, np.column_stack([signs,start]), delimiter=",", header="p,x,y,z", comments="", fmt="%.17g")
    subprocess.run([binary, str(length), str(h), str(time), "0.0625", "24" if h==1/32 else "32", initial, trace, status], check=True)
    rows = np.genfromtxt(trace, delimiter=",", names=True)
    x = np.stack([rows[k] for k in ("x","y","z")], axis=-1).reshape(-1,n,3)
    disp = x - ideal[None,:,:]
    disp -= disp.mean(axis=1, keepdims=True)
    rms = np.sqrt(np.mean(np.sum(disp**2, axis=-1),axis=1)) / (length/cells)
    t = rows["t"].reshape(-1,n)[:,0]
    def at(instant):
        match = np.flatnonzero(np.isclose(t,instant))
        return float(rms[match[0]]) if len(match) else None
    return dict(N=n, jitter=jitter, h=h, last=float(t[-1]), status=json.loads(status.read_text())["status"],
                rms0=float(rms[0]), rms1=at(1), rms2=at(2), rms4=at(4), rms8=at(8), end_rms=float(rms[-1]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("binary", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--control", action="store_true")
    p.add_argument("--cells", type=int, default=2)
    p.add_argument("--step", type=float, default=1/32)
    a=p.parse_args()
    if a.control:
        # Each static site's entire signed array has inversion symmetry.
        result = run(a.binary,a.output,2,0,a.step,4.125)
        assert result["end_rms"] < 1e-12 and result["status"]=="reached"
    else:
        result = run(a.binary,a.output,a.cells,.01,a.step,8)
    print(json.dumps(result))
