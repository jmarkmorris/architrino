# Two six-member standing linear breather candidates

**Measured.** Under [Smooth short-range reception](../../equation-variants/smooth-short-range/definition.md) with coupling, weakening length and wake speed one, a free six-member preparation can closely approximate either of two standing periodic paths. Each has three pairs of opposite polarity, with a pair crossing at each of three fixed sites. They require no applied acceleration. Both are sensitive to disturbances along the line and perpendicular to it.

A [Fourier search](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/general_chain.py) used 896 starts across eight six-to-eight-member polarity arrangements and refined 24 candidates. The two retained six-member seeds have alternating polarity. A separately implemented [cubic collocation calculation](../../../../../scripts/braid-program/smooth-standing-six.py) refined each profile to 1,024 cells, allowing the period and shape to change. The tabulated residual evaluates the equations at 13 offset points per cell outside the fit. Coincident source and receiver endpoints make the crossing instants exceptional and are excluded as zero-age hits. Periodicity and stability of exact solutions remain open.

| Measured quantity | Slower pattern | Faster pattern |
| --- | ---: | ---: |
| Period | 6.832260 | 3.362528 |
| Maximum sampled speed | 0.02827 | 0.31813 |
| Side-member position on the right | 0.9875 to 1.0352 | 0.6844 to 0.9490 |
| Central excursion to either side | 0.03074 | 0.16544 |
| Relative RMS acceleration residual | 0.00000147 | 0.00001823 |
| Maximum absolute acceleration residual | 0.000000524 | 0.000447 |
| Estimated leading axial growth rate | 0.26360 | 0.46941 |
| Estimated leading transverse growth rate | 0.27574 | 0.38930 |
| Axial and transverse displacement gains over three cycles | 580 and 224 | 114 and 42 |

**Independent perturbation check.** The [variational calculation and free release](../../../../../scripts/braid-program/smooth-standing-six-stability.py) allowed all six paths to vary independently. A Cartesian time integrator evaluated full perturbed histories at amplitudes of opposite sign. The difference cancels the common base-profile error to first order. At amplitude $10^{-8}$ and a step of 1/1024 period the discrepancy from the predicted mode over three periods was 0.14% and 0.055% for the slower axial and transverse disturbances, and 0.12% and 0.52% for the faster ones. These growing disturbances count against both candidates as stable standing assemblies. A failure to reproduce that growth on smaller steps or an independently validated periodic solution with different multipliers would change this inference.

**Reproduction.** Run the collocation script with `--controls`, then `--seeds` pointing to the [two compact Fourier seeds](../evidence/smooth-standing-six-seeds.jsonl), `--frequency .919635` or `--frequency 1.86859`, `--grids 32 64 128 256 512 1024` and `--out <profile>`. Compile [the independent Cartesian integrator](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_overlap.cpp) as a shared C++17 library, give that file to the stability script with `--library`, run its `--controls`, then pass `--profile <profile> --channel axial` or `--channel transverse` and `--out <result>`.
