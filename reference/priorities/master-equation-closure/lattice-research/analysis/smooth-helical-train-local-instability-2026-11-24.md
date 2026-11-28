# A single displaced member destabilizes the translating helices

**Computer-assisted derivation.** All four rotating, translating infinite trains at radii $0.1$, $0.3$, $0.5$ and $0.8$ have a growing disturbance concentrated initially at one site. In the largest helix its envelope grows at a linear rate between $0.07359$ and $0.07379$ in the exponent. An arbitrarily small perturbation can leave a fixed neighborhood of the rigid motion under the nonlinear equation. The analysis identifies the departure from the helix and leaves the subsequent configuration open.

## Why one receiver is sufficient

Use `smooth-short-range/v1` with $c_f=K=\ell=1$. Site $j$ has polarity $(-1)^j$, axial coordinate $2t+ja$ and transverse coordinates $r(\cos(kj+wt),\sin(kj+wt))$. The [equilibrium enclosure](../../../../../scripts/lattice-research/smooth-helical-train-enclosure.py) supplies the balanced parameters for each radius. Every site receives twice from every member ahead. The ages of those two receptions are strictly positive and their transmitter factors are nonzero.

Give site zero a small displacement or velocity perturbation, in a smooth bounded incoming history. Keep the histories of all other members on the helix. In a sufficiently small uniform position and velocity neighborhood of the reference train, the axial velocities exceed one and the order of the members stays strict. A source that is behind a receiver at reception was even farther behind at emission, by more than the age. No such source can contribute. The same projection excludes positive-age self receptions. The minimum age between distinct sites is bounded below by their minimum axial separation divided by one plus the maximum axial speed of a source. Thus, on successive time intervals shorter than this minimum, all members ahead of zero continue their exact motion. The local receiver equations on each such interval have unique solutions with the fixed smooth source histories. Near the reference train the roots remain simple, neighbouring sources have uniform transversality by compactness, and distant-source derivatives have the summable bounds below. This argument can be continued as long as the system remains in the neighborhood.

The acceleration of the displaced member therefore depends only on its present position and the known infinite forward half-train. In a frame translating at speed two and rotating about the train axis at angular velocity $w$, it is an autonomous three-dimensional position field, with the usual coordinate terms arising from differentiation of the rotating coordinates. Motion of sites behind zero cannot change that field.

## The two arrival derivatives

Measure the screw phase so site zero is at transverse position $(r,0)$ at time zero. For a source $n>0$ let $d$ be its emission age, $D$ the vector from its emission position to the receiver, $v$ its velocity at emission, and $A_s$ its acceleration at emission. Write $h=1-D\cdot v/d$ and $g=D/(dh)$. Implicit differentiation of $|D|^2-d^2=0$ in the receiver position gives
$$
\nabla d=g,\qquad
\nabla^2 d=\frac{I+vg^\mathsf{T}+gv^\mathsf{T}+(|v|^2-1-D\cdot A_s)gg^\mathsf{T}}{d h}.
$$
Let $f(d)=d/(1+d^2)^{3/2}$, the single-reception radial dependence. For the known source the acceleration row is the gradient of $(-1)^n\operatorname{sgn}(h)F(d)$, where $F'=f$. Its receiver-position derivative is therefore symmetric. The total position derivative is the absolutely convergent matrix
$$
L=\sum_{n,d}(-1)^n\operatorname{sgn}(h)\left[f'(d)gg^\mathsf{T}+f(d)\nabla^2d\right].
$$
The angle is $\phi=kn-wd$, so $D\cdot A_s=r^2w^2(1-\cos\phi)$ and $|v|^2-1-D\cdot A_s=3+r^2w^2\cos\phi$. The signed-age primitive is used only for the locally smooth receiver rows; no infinite sum of undifferentiated primitives is needed.

Let $J$ generate transverse rotation about the axial coordinate and $Q=L-w^2 J^2$. A local displacement evolves by $y''+2wJy'=Qy$ at first order. Its characteristic polynomial is
$$
P(s)=\det(s^2 I-Q)+4w^2s^2(s^2-Q_{11}),
$$
where $Q_{11}$ is the axial entry. Roots with positive real part generate growing perturbations of the single receiver.

## Bounds and physical scope

| Helix radius | Real part at disk center | Imaginary part at disk center | Certified disk radius |
| ---: | ---: | ---: | ---: |
| 0.1 | 0.024205 | 0.19887 | 0.0005 |
| 0.3 | 0.06467 | 0.18187 | 0.0001 |
| 0.5 | 0.08126 | 0.15601 | 0.0001 |
| 0.8 | 0.07369 | 0.11576 | 0.0001 |

The [interval calculation](../../../../../scripts/lattice-research/smooth-helical-train-local-enclosure.py) takes the enclosed fixed-point image for each equilibrium, with decimal padding. It forms both arrival derivatives for each of the first 2,048 sites. For all subsequent sites $d\ge na/3$. Put $D_0=(N+1)a/3$ and $m=1-2(2r/D_0)^2-2r^2|w|/D_0>0$. At those roots the transverse component of the unit emission direction has norm at most $2r/d$, so $|h|\ge m$. The norm of each unsigned matrix row is at most $C/d^3$ with
$$
C=\frac{2}{m^2}+\frac1m\left(1+\frac{2\sqrt{4+r^2w^2}}{m}+\frac{3+r^2w^2}{m^2}\right).
$$
The sum of both uncomputed rows over all remaining sites is bounded in norm by $27C/(a^3 N^2)$. This is below $4.16\times10^{-7}$ for $r=0.8$ and $2.41\times10^{-6}$ for $r=0.1$. On each listed circle the linear term of the Taylor expansion of $P$ about the disk center exceeds the constant term and all higher terms together. Each disk contains exactly one root. A separate [Cartesian derivative calculation](../../../../../scripts/lattice-research/smooth-helical-train-local-stability.py) recovers the same growing oscillations from direct derivatives of the unsigned distance and the reception vector. Known controls include two affine arrival curvatures, numerical Cartesian differences of both independently recomputed curved-source receptions, and a sixth-degree polynomial with exact roots.

**Derived nonlinear consequence.** The rotating-frame equilibrium is unstable by linearization of its smooth, finite-dimensional receiver equation. Its unstable manifold supplies arbitrarily small initial position and velocity changes whose forward orbits leave a fixed local tube. These states can be reached at release by arbitrarily small prescribed smooth histories at site zero. Until the departure, the complete forward half-train stays rigid whenever every site remains in the tube. If a site farther behind departs earlier, this already violates stability of the train. Relative displacement from the unperturbed members ahead detects the departure even after a common translation or a change of rotational phase. This result addresses localized changes of incoming histories. No finite end, imposed radial acceleration, or choice of a spatially periodic disturbance is needed.

For reproduction, run each instrument first with `--controls`, then run the interval instrument with `--terms 2048 --out FILE`. It reads the four equilibrium receipts from `.local-data/smooth-six-hour/lattice/helical-train-0.{1,3,5,8}.json`. The separate controls, direct estimates and full interval result are retained under `.local-data/smooth-six-hour/pair/helical-local*`. A missing arrival, failure of local transversality, unbalanced reference helix or failure of a root-disk inequality would invalidate the corresponding conclusion.
