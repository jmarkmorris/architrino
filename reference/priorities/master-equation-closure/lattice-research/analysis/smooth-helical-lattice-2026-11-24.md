# An unconstrained helical lattice on a fixed cylinder

**Computer-assisted existence result.** In the Smooth short-range reception variant, an infinite alternating lattice can propagate and rotate freely with every member remaining on the same fixed cylindrical surface forever. Four certified examples have cylinder radii 0.1, 0.3, 0.5 and 0.8. Each receives from every site ahead of it. The combined receptions supply precisely its radial acceleration, with zero axial and tangential acceleration. No member coasts at the front and no geometric constraint acts. These exact prepared motions establish existence. A separate [single-site instability proof](smooth-helical-train-local-instability-2026-11-24.md) finds a growing disturbance in every example. For radius 0.8 the growth rate exceeds 0.07359. Formation from a disordered array remains open.

![Positions in the radius 0.8 lattice and the transverse coordinates of a single freely evolving member](../../../../../content/assets/images/codex-generated/smooth-helical-lattice.png)

## Complete path and reception census

Take $c_f=K=\ell=1$. Put $q_j=(-1)^j$ for every $j\in\mathbb Z$. Let $a$ denote the axial site spacing, $k$ the phase advance from one site to the next, and $w$ the angular velocity in absolute time. The trial worldlines are

$$
X_j(t)=\big(2t+ja,\ r\cos(kj+wt),\ r\sin(kj+wt)\big).
$$

A rotation and axial translation carry each member and its whole environment to the representative $j=0$, $t=0$. An emission age $d>0$ from $j=n$ has phase $\phi=nk-wd$. Its chord is $C=(2d-na,r(1-\cos\phi),-r\sin\phi)$. A member behind the receiver and the receiver's own history cannot emit a strictly past arrival because their longitudinal chord alone exceeds $d$. For $n>0$, write $L=na$. The exact wake condition is

$$
3(d-L/3)(L-d)=2r^2(1-\cos\phi).
$$

All roots belong to two short closed age intervals adjacent to the affine ages $L/3$ and $L$. Specifically, they lie between these ages and $(2L\mp\sqrt{L^2-12r^2})/3$, respectively. The squared residual is nonpositive at the two affine ages and nonnegative in the intermediate interval. On either allowed age interval its derivative has magnitude at least $2\sqrt{L^2-12r^2}-2r^2|w|$. This is positive at $n=1$ in every reported parameter box, and increases thereafter. Thus exactly two rays contribute from each site ahead. The unsquared condition follows because $d>0$. All emission factors are regular.

The transmitter factor is $J=1-[2(2d-L)-r^2w\sin\phi]/d$. Sum $(-1)^n C/[(1+d^2)^{3/2}|J|]$ over both rays of every $n>0$. The three residuals are the axial sum, the radial sum divided by $r$ plus $w^2$, and the tangential sum divided by $r$. Simultaneously setting all three to zero makes the trial motion an exact solution. The series are absolutely convergent; no boundary summation choice is needed.

| Radius $r$ | Axial spacing $a$ | Adjacent phase $k$ (rad) | Angular velocity $w$ |
| ---: | ---: | ---: | ---: |
| 0.1 | 2.990313 | 2.477266 | −0.552956 |
| 0.3 | 3.344535 | 2.455497 | −0.504280 |
| 0.5 | 4.017305 | 2.440558 | −0.421719 |
| 0.8 | 5.388653 | 2.457283 | −0.300842 |

Each displayed center represents an existence box of half-widths 0.00015 in $a$, 0.0001 in $k$ and 0.00005 in $w$, with the unrounded centers used by the certificate. For the last example a member makes a turn in about 20.89 time units and advances about 41.77 along the cylinder. Its instantaneous neighbors remain separated, preserving the helical shape.

## Independent calculation and infinite-tail test

The [Cartesian balance calculation](../../../../../scripts/lattice-research/smooth-helical-train.py) first recovers the straight-train transverse characteristic equation at zero radius and checks the curved-source chord derivative using actual emission positions. Direct solutions with 256, 1,024 and 4,096 emitting sites locate the four finite-radius candidates. The [outward-rounded existence calculation](../../../../../scripts/lattice-research/smooth-helical-train-enclosure.py) then encloses the two roots and their derivatives for the first 512 upstream members throughout an entire parameter box. The implicit age derivative uses the unsmoothed signed residual. The zero-radius axial sum and a separately bisected nonzero-radius emission and derivative supply known controls.

For the remote sites let $b=2-\sigma$ and $d_0=L/b$. The squared wake equation gives $|d-d_0|\le4r^2/L$. Write $h=1/b-4r^2/L_0^2$ for $L_0=513a_{\min}$. Then $d\ge hL$. With $j=(8br^2/L_0+r^2|w|)/h$ one has $|J-J_0|\le j/L$, $|J|\ge b-j/L_0>0$. These inequalities bound each radial and tangential row by a constant times $L^{-3}$. Subtracting the known signed axial row at $d_0$ leaves the same summable tail order. The unperturbed infinite axial sum is included by the [straight-train enclosure](smooth-infinite-translating-train-2026-11-24.md). Summing $n^{-3}$ after 512 bounds the whole omitted vector. For radius 0.8 the axial residual tail is below $1.02\times10^{-8}$ and the radial and tangential tails below $2.44\times10^{-7}$ and $1.22\times10^{-7}$.

Finally the finite residual at the center, its interval Jacobian over the box and the full uniform tail bound show that $z\mapsto z-MF_{\infty}(z)$ maps the closed box strictly into itself. Here $M$ is a nonsingular approximate inverse of the center Jacobian. Continuity and Brouwer's fixed-point theorem give an exact infinite-array zero inside the box. The proof establishes existence at the four radii tested. It does not require uniqueness of the parameter triplet. A missing root, a vanishing transmitter factor, failure of the uniform tail or of the box inclusion would invalidate the corresponding example.

**Reproduction.** Both scripts accept <code>--controls</code>. Run the balance calculation with <code>--out SCAN</code>, then the enclosure with <code>--source SCAN --radius R --out RECORD</code>. The [figure generator](../../../../../scripts/lattice-research/smooth-helical-train-figure.py) takes the radius-0.8 record. Raw receipts and the scan are in <code>.local-data/smooth-six-hour/lattice/</code>.
