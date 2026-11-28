# Transverse affine-source folds inside an ordinary EOM step

**Measured.** The ordinary EOM solver now halts the free three-member capture preparation on all eight tested meshes before publishing the step that crosses the final source-cone fold. At step $1/16384$, the last accepted time after release is $0.01873779296875$. The proposed endpoint is $0.018798828125$. The independently integrated continuous path reaches the fold at $0.01877422350301525$ after release. The solver returns `display_singular_chart` and the last common accepted endpoint of all members. The continuous weak encounter uses a separate integration through the singularity. [Three-member capture](../../master-equation-closure/binary-research/analysis/smooth-third-member-capture-2026-11-23.md) · [Manual EOM fixture](../../../../scripts/eom/fixtures/display-affine-fold.py)

## Why a crossing can be proved

**Derived.** Use normalized wake speed $c_f=1$. On a retained affine source piece let $X_e(s)=B+Vs$, with $\alpha=|V|^2-1>0$. At reception $t$ on the proposed free quadratic receiver, put $g=X_r(t)-X_e(t)$, using the affine continuation only to form this algebraic quantity. Write $d=t-s$ and $\beta=V\cdot g$. The cone equation $|X_r(t)-X_e(t-d)|=d$ with $d>0$ becomes

$$
\alpha d^2+2\beta d+|g|^2=0,\qquad D(t)=\beta^2-\alpha |g|^2.
$$

At $D=0$ the candidate age is $d_*=-\beta/\alpha$, with emission $s_*=t+\beta/\alpha$. If $\beta<0$ and $s_*$ is strictly interior to the valid affine time domain, the nearby real roots on the $D>0$ side are both strictly past, lie on the same represented source and satisfy the unsquared equation. There are none on the $D<0$ side of this local chart. The positive age gives a nonzero chord and the double root has vanishing transmitter factor. A strict sign change of $D$ across a reception-time bracket and an interval enclosure of $D'$ excluding zero throughout prove a transverse crossing. These conditions apply equally to delayed self and partner receptions.

**Implemented.** After the free ordinary integrator constructs all proposed paths, outward binary64 interval arithmetic evaluates these conditions on the stored nominal decimal polynomials. It tests strict signs at bracket endpoints, analytically encloses the derivative, and verifies age and emission-time coverage throughout the bracket. This step establishes an event on the proposed interpolant. Its inputs carry no certified truncation bound to the true trajectory. A strictly internal source-piece join is admissible if exact rational evaluation proves the adjoining pieces are the identical affine worldline. A join tolerance, or extrapolation beyond the retained history, cannot establish that equality. A source can emit earlier within the same proposed step. A rolling hull rejects impossible pairs and narrows the search to possible emission times. Only the final check on the actual source piece or exactly joined pieces can halt a step. [Interval calculation](../../../../src/eom/src/DisplayAffineFold.hpp) · [Atomic publication](../../../../src/eom/src/DisplayEvolution.cpp)

The guard covers free ordinary sharp canonical, logarithmic, radial three-halves and smooth-short-range profiles. Detection is one-sided. It has a budget of 128 interval brackets and 24 subdivisions in depth per possible source piece. Near-multiple roots, finite arithmetic overflow, insufficient precision to separate a crossing from an endpoint, curved emission pieces or constrained receiver steps can leave an interior event unrecognized. Inconclusive checks retain the existing display behavior. A singularity exactly at a reception step boundary retains the existing point convention. The right endpoint can be published on a final step whose open interior is regular, and the next ordinary evaluation can halt there. A general proof of an event-free accepted interval would require bounds on all contributing source pieces and on the trajectory error.

## Independent controls and measured outcomes

**Derived control.** Put $V=(5/4,0,0)$ and $g=(-9/4,4-2t,0)$ on $0\leq t\leq1$. Then $D=(81-9(4-2t)^2)/16$. Its unique crossing in the step is at $t=1/2$, has age $5$, and uses emission time $-9/2$. Starting outside the cone gives a straight receiver on the proposed step. Changing the transverse coordinate to $4-8t$ puts two crossings in the same step, with zero contributing roots at both endpoints. The analytic controls ran before the capture target.

**Measured.** All 21 geometry, endpoint and model controls passed. The old control build published both crossing examples. The guarded build halted each at time zero with no extension for any member. It also detected a delayed self fold through an older affine history, rotation of the emission axis, a translated clock and spatial origin, an emission during the proposed step, and a fold exactly at an internally split identical affine worldline. Future-directed or missing emissions, finite history endpoints, grazing without a sign change, and mismatched source pieces admitted by storage tolerance produced no interior halt in the corresponding controls. Both builds halted on the already singular left-endpoint controls. The instantaneous Weber profile followed its own existing evolution. The ordinary research-provider and constrained-geodesic manual qualification suites also passed. [Provider qualification](../../../../scripts/eom/fixtures/research-equation-qualification.mjs) · [Surface controls](../../../../scripts/eom/fixtures/display-sphere-geodesic.py)

| Step | Last accepted time | End of refused step |
|---|---:|---:|
| $1/128$ | 0.015625 | 0.0234375 |
| $1/256$ | 0.015625 | 0.01953125 |
| $1/512$ | 0.017578125 | 0.01953125 |
| $1/1024$ | 0.0185546875 | 0.01953125 |
| $1/2048$ | 0.0185546875 | 0.01904296875 |
| $1/4096$ | 0.0185546875 | 0.018798828125 |
| $1/8192$ | 0.0186767578125 | 0.018798828125 |
| $1/16384$ | 0.01873779296875 | 0.018798828125 |

**Measured cost and regular trajectories.** A separately built control differed only by removing the call to the fold check. Three alternating pairs of one-thread Mac Studio processes produced byte-identical serialized `publishedExtensions` for each control geometry. Median wall time includes CLI startup, calculation and output. The difference on the two superwake examples was about 3–4%. These measurements do not establish cost on near-degenerate histories.

| Ordinary control | Steps | Previous median (s) | Guarded median (s) |
|---|---:|---:|---:|
| 24 initially stationary members | 16 | 0.0379 | 0.0356 |
| 81 coplanar coasting members, no hits | 8 | 0.5699 | 0.5893 |
| 136-member four-layer array with 2,220 active arrivals | 8 | 1.4757 | 1.5351 |

**Reproduction.** With a fresh EOM CLI, run the [manual fixture](../../../../scripts/eom/fixtures/display-affine-fold.py) first with `--controls`, then with `--binary <CLI>`. For a matched previous behavior build remove the `display_fold::step_crosses` dispatch from a private source copy and configure the same Release build. Run the fixture with `--baseline --binary <control CLI>`, then with `--binary <CLI> --compare <control CLI>` for regular trajectories. The guarded build's configuration/source receipt is `67b6f192d6ee7425d3d44393a660b09576c467e9b6973894de0e7965f9d78b34`. Local receipts are under `.local-data/smooth-six-hour/fold-guard/` in `current.json`, `matched-baseline.json` and `final-regular.json`. A crossing claimed outside a valid affine history, a nontransverse halt in the analytic grazing control, publication of any member's refused extension, or a regular-control coefficient change would falsify the respective claims.
