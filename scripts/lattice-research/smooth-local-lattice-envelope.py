"""Uniform bounds on paired gaps in a causally disturbed infinite spacing-two lattice."""
import argparse
import io
import json
from pathlib import Path

import numpy as np


def read_complete(path):
    with path.open("rb") as stream:
        rows = stream.readlines()
    if rows and not rows[-1].endswith(b"\n"):
        rows.pop()
    return np.genfromtxt(io.BytesIO(b"".join(rows)), names=True, delimiter=",")


def measure(t, nominal_gap, position_bound, direct=None):
    gap = abs(nominal_gap)
    lower = np.maximum(0, gap - 2 * position_bound)
    upper = gap + 2 * position_bound
    if direct is not None:
        direct_min, direct_max = direct
        if np.any(direct_min < lower - 1e-12) or np.any(direct_max > upper + 1e-12):
            raise ValueError("enumerated pair gaps exceed the displacement envelope")
        lower, upper = direct
    valleys = np.where((gap[1:-1] < gap[:-2]) & (gap[1:-1] <= gap[2:]))[0] + 1
    cycles = []
    for left, right in zip(valleys, valleys[1:]):
        # Low and high epochs are common to every pair. Choose the best lower
        # bound between these two fixed low epochs, preserving their time order.
        top = left + int(np.argmax(lower[left:right + 1]))
        margin = lower[top] - max(upper[left], upper[right])
        cycles.append(dict(start=t[left], peak=t[top], end=t[right],
                           upperAtStart=upper[left], lowerAtPeak=lower[top],
                           upperAtEnd=upper[right], margin=margin))
    consecutive = 0
    for cycle in cycles:
        if cycle["margin"] <= 0:
            break
        consecutive += 1
    # Each physical speed is below one on the admitted causal history chart.
    # The nearest time sample is within half the maximum time gap.
    radius = float(max(gap / 2 + position_bound) + np.max(np.diff(t)) / 2)
    result = dict(end=t[-1], pulseEnd=t[0], completedCommonGapCycles=consecutive,
                  cycles=cycles, maximumSampledPositionBound=max(position_bound),
                  wholeWindowMemberRadiusBound=radius, matchedGapUpperBound=2 * radius,
                  otherPairGapLowerBound=2 * np.sqrt(2) - 2 * radius,
                  usesDirectAllPairExtrema=direct is not None)
    if direct is not None:
        width = upper - lower
        if np.any(width < -1e-12):
            raise ValueError("negative spread in enumerated pair gaps")
        widest = int(np.argmax(width))
        result["widestSampledGapSpread"] = dict(t=t[widest], smallest=lower[widest],
                                                largest=upper[widest], spread=width[widest])
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--control", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.control:
        t = np.linspace(0, 4 * np.pi, 65)
        gap = .25 * np.cos(t)
        measured = measure(t, gap, np.full(len(t), .01))
        assert measured["completedCommonGapCycles"] == 3
        assert abs(measured["cycles"][-1]["margin"] - .21) < 1e-13
        assert measure(t, gap, np.full(len(t), .2))["completedCommonGapCycles"] == 0
        extremes = (np.maximum(0, abs(gap) - .01), abs(gap) + .01)
        enumerated = measure(t, gap, np.full(len(t), .01), extremes)
        assert abs(enumerated["widestSampledGapSpread"]["spread"] - .02) < 1e-13
        result = dict(control="three known gap cycles and an overlapping-envelope control",
                      cycles=3, margin=measured["cycles"][-1]["margin"])
    else:
        data, baseline = read_complete(args.input), read_complete(args.baseline)
        last = min(data["t"][-1], baseline["t"][-1])
        data = data[data["t"] <= last]
        index = np.searchsorted(baseline["t"], data["t"])
        if not np.array_equal(baseline["t"][index], data["t"]):
            raise ValueError("reference epochs do not match measured times")
        nominal_gap = (baseline["ref_gap"] if "ref_gap" in baseline.dtype.names
                       else 2 - 2 * baseline["y"])[index]
        position_bound = (data["max_position_shift"] if "max_position_shift" in data.dtype.names
                          else data["peak"])
        direct = ((data["min_pair_gap"], data["max_pair_gap"])
                  if "min_pair_gap" in data.dtype.names else None)
        result = measure(data["t"], nominal_gap, position_bound, direct)
    args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
