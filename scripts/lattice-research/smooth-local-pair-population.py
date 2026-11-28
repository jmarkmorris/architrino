"""Recover terminal material-pair gaps and centers from the full Cartesian site displacements."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np


def summarize(sites, reference):
    pairs = {}
    for key, displacement in sites.items():
        i, j, k = key
        positive = key if (i + j + k) % 2 == 0 else (i - 1, j, k)
        if positive not in pairs:
            pairs[positive] = [np.zeros(6), np.zeros(6)]
        pairs[positive][int(key != positive)] = displacement
    # An untranslated exterior pair supplies its reference values exactly.
    gaps = [abs(reference)]
    changes, tilt, center = [], [], []
    center_norm_squared = internal_norm_squared = 0.
    for plus, minus in pairs.values():
        relative_state = minus - plus
        center_state = (plus + minus) / 2
        chord = relative_state[:3] + [reference, 0, 0]
        length = np.linalg.norm(chord)
        gaps.append(length)
        changes.append(abs(length - abs(reference)))
        tilt.append(np.linalg.norm(chord[1:]))
        center.append(np.linalg.norm(center_state[:3]))
        center_norm_squared += 2 * np.dot(center_state, center_state)
        internal_norm_squared += np.dot(relative_state, relative_state)/2
    def counts(values):
        return {str(s): int(np.sum(np.asarray(values) > s)) for s in (.01, .05, .1, .2)}
    return dict(smallestGap=min(gaps), largestGap=max(gaps),
                gapChangeCount=counts(changes), transverseGapCount=counts(tilt),
                centerShiftCount=counts(center), maxCenterShift=max(center, default=0.),
                centerNormSquared=center_norm_squared, internalNormSquared=internal_norm_squared)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path)
    parser.add_argument("--control", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.control:
        sites = {(0, 0, 0): np.array([.3, 0, 0, 0, 0, .1]),
                 (3, 0, 0): np.array([0., .4, 0, 0, 0, 0])}
        result = summarize(sites, 1.)
        assert abs(result["smallestGap"] - .7) < 1e-14
        assert abs(result["largestGap"] - np.hypot(1., .4)) < 1e-14
        assert result["gapChangeCount"]["0.05"] == 2
        assert result["transverseGapCount"]["0.1"] == 1
        assert abs(result["centerNormSquared"] - .13) < 1e-14
        assert abs(result["internalNormSquared"] - .13) < 1e-14
    else:
        with Path(str(args.input) + ".sites.csv").open() as stream:
            sites = {tuple(int(r[k]) for k in ("i", "j", "k")):
                     np.array([float(r[k]) for k in ("ux", "uy", "uz", "vx", "vy", "vz")])
                     for r in csv.DictReader(stream)}
        with Path(str(args.input) + ".pair.csv").open() as stream:
            end = list(csv.DictReader(stream))[-1]
        result = summarize(sites, float(end["ref_gap"]))
        result["t"] = float(end["t"])
        with args.input.open() as stream:
            direct = list(csv.DictReader(stream))[-1]
        assert abs(result["smallestGap"] - float(direct["min_pair_gap"])) < 1e-11
        assert abs(result["largestGap"] - float(direct["max_pair_gap"])) < 1e-11
        total = result["centerNormSquared"] + result["internalNormSquared"]
        assert abs(total - float(direct["norm"])**2) <= 1e-10 * (1 + total)
        result["internalFractionOfSquaredNorm"] = result["internalNormSquared"] / total if total else None
    args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
