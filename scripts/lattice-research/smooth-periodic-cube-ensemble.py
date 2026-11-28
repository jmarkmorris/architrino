"""Initial rms acceleration for independent uniform rest sites in a neutral cube."""

import argparse
import math

import numpy as np
from scipy.special import k1


def spectral_power(length, cutoff):
    step = 2 * math.pi / length
    limit = math.floor(cutoff / step)
    index = np.arange(-limit, limit + 1)
    transverse = index[:, None] ** 2 + index[None, :] ** 2
    power = 0.0
    for i in index:
        squares = i * i + transverse
        selected = (squares > 0) & (squares <= (cutoff / step) ** 2)
        power += np.sum(k1(step * np.sqrt(squares[selected])) ** 2)
    return power * (4 * math.pi / length**3) ** 2


def control():
    # Between the first two shells a cube has exactly six signed wave vectors.
    length = 2 * math.pi
    first_shell = spectral_power(length, 1.2)
    expected = 6 * (4 * math.pi * k1(1) / length**3) ** 2
    assert math.isclose(first_shell, expected, rel_tol=1e-14)
    print(f"First-shell power {first_shell:.15g}, six-mode reference {expected:.15g}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true")
    parser.add_argument("--populations", nargs="*", type=int, default=[2, 4, 8, 16, 32, 64, 128])
    options = parser.parse_args()
    if options.control:
        control()
    else:
        print("N,L,number_density,rms_acceleration,rms_change_from_cutoff_20")
        for n in options.populations:
            for length in sorted({2.0, 4.0, 8.0, 4 * (n / 8) ** (1 / 3)}):
                rms = math.sqrt((n - 1) * spectral_power(length, 32))
                lower = math.sqrt((n - 1) * spectral_power(length, 20))
                print(f"{n},{length:.12g},{n/length**3:.12g},{rms:.12g},{abs(rms-lower):.2g}")
