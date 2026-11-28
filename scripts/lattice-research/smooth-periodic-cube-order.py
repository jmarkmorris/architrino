"""Measure neutral rest-release structure-factor curvature on a fine periodic grid."""

import argparse
import math

import numpy as np
from scipy.special import k1


def acceleration_kernel(length, size):
    wave = np.fft.fftfreq(size) * size * (2 * math.pi / length)
    components = np.meshgrid(wave, wave, wave, indexing="ij", sparse=True)
    norm = np.sqrt(sum(k * k for k in components))
    mask = (norm > 0) & (norm < math.pi * size / length)
    coeff = np.zeros_like(norm)
    coeff[mask] = 4 * math.pi / length**3 * k1(norm[mask]) / norm[mask]
    return np.stack([np.fft.ifftn(-1j * k * coeff).real * size**3 for k in components], axis=-1)


def curvature(phase, acceleration, weights, step):
    # Rest release implies zero velocity and hence zero first derivative.
    total = np.sum(phase * weights[:, None], axis=-2)
    second = np.sum(1j * step * acceleration * phase * weights[:, None], axis=-2)
    return np.mean(2 * (total.conj() * second).real / len(weights), axis=-1)


def control():
    # Two opposite sites, quarter period apart on x, unit inward accelerations.
    phase = np.array([[1, 1, 1], [1j, 1, 1]])
    accel = np.array([[1, 0, 0], [-1, 0, 0]])
    assert np.isclose(curvature(phase, accel, np.array([1, -1]), 1), -2/3)
    assert np.isclose(curvature(phase, accel, np.ones(2), 1), 2/3)
    # A long cell's nearest displacement points outward. Direct reciprocal sum
    # of the first component at x=L/4 uses only odd x harmonics.
    length, size = 4.0, 32
    kernel = acceleration_kernel(length, size)
    wave = 2 * math.pi / length
    expected = 0.
    for i in range(1, size//2, 2):
        for j in range(-size//2, size//2):
            for k in range(-size//2, size//2):
                radius = math.sqrt(i*i+j*j+k*k)
                if radius < size/2:
                    expected += 8 * math.pi / length**3 * k1(wave*radius) * i/radius * (-1)**(i//2)
    assert np.allclose(kernel[size//4,0,0], [expected,0,0], atol=1e-13)
    print(f"Quarter-period inward pair curvatures -2/3 and +2/3; static grid sample {expected:.12g}.")


def measure(length, n, size, samples, seed):
    rng = np.random.default_rng(seed)
    kernel = acceleration_kernel(length, size)
    step = 2 * math.pi / length
    q = np.tile([1, -1], n // 2)
    modes = np.exp(2j * math.pi * np.arange(size) / size)
    metrics = []
    for start in range(0, samples, 32):
        sites = rng.integers(size, size=(min(32,samples-start),n,3))
        diff = sites[:, :, None, :] - sites[:, None, :, :]
        kernel_rows = kernel[diff[...,0], diff[...,1], diff[...,2]]
        accel = np.einsum("bsjc,j,s->bsc", kernel_rows, q, q)
        phase = modes[sites]
        metrics.append(np.stack([np.mean(np.sum(accel**2,axis=-1),axis=-1),
                                 curvature(phase, accel, q, step),
                                 curvature(phase, accel, np.ones(n), step)], axis=-1))
    values = np.concatenate(metrics)
    mean = values.mean(axis=0)
    se = values.std(axis=0, ddof=1) / math.sqrt(samples)
    theory = 2 * (4 * math.pi / length**3) * step * k1(step)
    print(n, samples, *(f"{value:.8g}" for value in [*mean,*se,-(n-1)*theory,theory]), sep=",")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true")
    parser.add_argument("--length", type=float, default=4.0)
    parser.add_argument("--samples", type=int, default=4096)
    parser.add_argument("--populations", type=int, nargs="+", default=[2,4,8,16,32,64])
    args = parser.parse_args()
    if args.control:
        control()
    else:
        print("N,samples,mean_square_a,signed_curvature,number_curvature,se_square_a,se_signed,se_number,predicted_signed,predicted_number")
        for population in args.populations:
            measure(args.length, population, 64, args.samples, 20261123+population)
