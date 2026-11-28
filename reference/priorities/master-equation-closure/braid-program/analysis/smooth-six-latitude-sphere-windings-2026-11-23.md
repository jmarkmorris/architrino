# Six free members can wind around a fixed sphere for arbitrarily many turns

Three opposite-polarity pairs released at the three heights $-0.1R,0,+0.1R$ can all wind around the same fixed laboratory sphere while remaining within one percent of its radius. Every simultaneous separation at launch exceeds $0.1R$. No normal acceleration is imposed after release. For each desired finite number of turns there is a strictly positive sphere radius that permits them. For these preparations the first departure time from the stated band is bounded both above and below by constant multiples of $1/R$ as $R\to0$. It is collective six-member motion: the members of each opposite pair stay on opposite sides of the assembly. The [three freely separating local pairs](smooth-three-pairs-from-one-sphere-2026-11-23.md) have a different history and outcome.

All sizes, speeds and times use the [smooth short-range equation](../../equation-variants/smooth-short-range/definition.md) with $K=c_f=\ell=1$. The radius is measured in units of the single weakening length. These paths do not assume a law of rotation, binding potential or external material support.

## Launch measured in units of the sphere radius

Let $z_j\in\{-h,0,h\}$, $h=0.1$, $a_j=\sqrt{1-z_j^2}$, $a=(a_1+a_2+a_3)/3$, $\omega=\sqrt6$ and $\sigma=\pm1$ the polarity. Write $y=X/R$. Take

$$
y_{j\sigma}(0)=(\sigma a_j,0,z_j),\qquad
y'_{j\sigma}(0)=(0,\sigma\omega a,0).
$$

Each prepared past is the great circle determined by this initial point and tangent velocity, continued back indefinitely at constant speed. The actual physical launch speed is $\omega a R$. Future motion follows the full free Cartesian equation. Both polarities move in the same azimuthal sense around the laboratory $z$ axis.

In the small-radius limit the signed mean $Y=\frac16\sum_i q_i y_i$ satisfies $Y''+6Y=0$ and each $C_i=y_i-q_iY$ is constant for this initial velocity. The six leading paths are

$$
y^0_{j\sigma}(t)=\big(\sigma[a_j-a+a\cos(\omega t)],\;\sigma a\sin(\omega t),\;z_j\big).
$$

Their squared radii equal $1-2a(a_j-a)(1-\cos\omega t)$. The largest absolute radius mismatch is $2(1-a)<0.00669$, attained by the middle pair. Every loop encircles the laboratory axis. The like-polarity neighbors have constant relative displacement, with adjacent heights separated by $0.1$ and a small additional horizontal difference. Opposite-polarity separations exceed 1.97 throughout. All six leading trajectories clear a 1% spherical band with a strict margin. The [classification of exact spheres in the leading system](smooth-compact-motion-obstructions-2026-11-23.md#shrinking-a-fixed-laboratory-region) permits at most two heights for a moving exact sphere. The explicit mismatch above permits this third one.

### A concrete guaranteed turn count

The following conservative finite-time bound does not require the first delay correction. Before leaving $|y_i|<2$ and $|y'_i|<3$, all positive ages are at most $4R$. If $R\le0.01$, the difference of the scaled softened row from its simultaneous linear displacement has norm at most

$$
\frac{12R+4(3R+24R^2)}{1-3R}<27R.
$$

Indeed an emitter moves by at most $12R$ in scaled coordinates during the delay, the transmitter factor differs from one by at most $3R$, and the radial scalar differs from one by at most $24R^2$. This includes all five directed partner rows and excludes self hits by the strict subwake bound. It remains valid at an instantaneous coincidence by continuous extension. Thus $y_i''=-6q_iY+e_i$, $|e_i|\le140R$. The signed mean error obeys a harmonic equation driven by at most $140R$, and the center error satisfies $|C_i''|\le280R$. For these initial states, up to time $T$,

$$
|y_i-y_i^0|\le140R(T^2+T/\sqrt6),\qquad
|y_i'-(y_i^0)'|\le420RT.
$$

The two bounds close the assumed position and speed margins whenever the right sides are below $0.001$ and $0.3$. They also yield normalized pair separation above $0.098$, plus free residence inside the one-percent band. The projections remain a bounded distance away from the axis and their azimuthal lifts differ from the reference lifts by less than 0.002 radians. Taking $T=2\pi(N+1)/\sqrt6$ supplies at least $N$ complete actual windings by every member. In particular $R=10^{-12}$ guarantees 1,000 turns and $R=10^{-15}$ guarantees 30,000 turns. These are exact finite-time lower bounds under the model. Numerical departures occur at much larger radii for the same numbers of turns.

## Why the residence grows with inverse radius

The [first delay expansion](smooth-compact-motion-obstructions-2026-11-23.md#first-retardation-correction-and-sustained-activity), written here for bounded scaled positions, velocities and accelerations, gives

$$
y_i''=-6q_iY+Rq_i\sum_jq_j L(y_i-y_j)y_j'+O(R^2),\qquad
L(r)=|r|I+rr^T/|r|,\quad L(0)=0.
$$

These bounds hold on the smooth prepared portion sampled by the first interval as well. Set $B(r)=r|r|$, so $D B=L$. In a compact neighborhood of the leading paths put

$$
E_i(C,Y)=\sum_{j:q_j=q_i}L(C_i-C_j)Y+
\frac{1}{2q_i}\sum_{j:q_j=-q_i} B(C_i-C_j+2q_iY),\qquad
\bar E=\tfrac16\sum_i E_i.
$$

The self term vanishes. Differentiating with the current center velocities shows $\frac{d}{dt} E_i=\sum_j L(y_i-y_j)Y'+O(\max_j|C_j'|)$. All factors are bounded. Distinct simultaneous sites remain separated inside a sufficiently small neighborhood of the reference. Substitution of $y_i'=q_iY'+C_i'$ yields

$$
C_i''=Rq_i\frac d{dt}(E_i-\bar E)+O(R\max_j|C_j'|+R^2).
$$

The adjusted center velocity $C_i'-Rq_i(E_i-\bar E)$ starts at $O(R)$. Its derivative is bounded by a constant times $R$ times the maximum adjusted velocity plus $O(R^2)$. Grönwall's inequality therefore bounds $\max|C_i'|$ by $O(R)$ up to any sufficiently small fixed multiple of $1/R$. The driven oscillator $Y$ differs from its leading harmonic orbit by $O(Rt)$ in both position and velocity. Center displacements are $O(Rt)$ as well. By choosing the fixed multiplier small compared with the strict 1% band margin, these estimates close their compact-neighborhood bootstrap and prove a residence time of at least $c/R$ with at least $c'/R$ complete turns. Initial scaled position and velocity changes of order $R$ are allowed, including independent tangent changes. The ordinary unscaled velocity tolerance in this statement is of order $R^2$.

### The same launch must eventually leave

A complementary estimate uses only a fixed bounding ball while the paths remain in their band. The physical speed stays uniformly subwake for sufficiently small $R$. To see this, stop at a putative first speed of $1/2$. Until then the scaled acceleration is bounded by a constant since every source lies in the bounding ball and the transmitter factor is at least $1/2$. On the first time unit this bounds scaled velocity by its initial value plus that constant. Subsequently a one-unit backward Taylor bound uses only the bounded positions and accelerations. Both bounds exclude physical speed $1/2$ for small $R$. A local continuation encounters neither a wake singularity nor an unbounded acceleration while the band holds.

The leading row gives $|C_i''|=O(R)$ in this ball. On the first $R^{-1/2}$ units the initial $C_i'=O(R)$ implies $C_i'=O(\sqrt R)$. Thereafter a backward Taylor bound over $R^{-1/2}$ units gives that same estimate from bounded centers. For the collective oscillator diagnostic $\mathcal E=(|Y'|^2+6|Y|^2)/2$ the delay expansion implies

$$
\mathcal E'=R Y'\cdot M Y'+O(R^{3/2}),\qquad
M=\tfrac16\sum_{ij}L(y_i-y_j)\succeq 6|Y| I.
$$

The inequality follows from neutrality: for every $j$, $\sum_i q_i(y_i-y_j)=6Y$. It requires no lower bound on individual separations. On one nominal period starting from any bounded current state, $Y$ and its velocity differ by $O(R)$ from the exact harmonic motion with that state as initial data. For a harmonic orbit of energy one the integral of $|Y||Y'|^2$ over a period is strictly positive. Its minimum over the compact unit-energy set is also positive, since a nonzero harmonic solution cannot have that integrand identically zero. Rescaling yields a positive lower bound proportional to $\mathcal E^{3/2}$ for any energy. The launch energy approaches $6a^2>0$. Thus each complete period in the band increases the diagnostic by at least $c_0 R$ for sufficiently small $R$, by induction from the launch value. Bounded positions and velocities bound the diagnostic above. After at most $C/R$ periods the fixed band must have been left. Together the bounds give the order of the actual first-exit time. They do not establish a sharp coefficient for any fixed radius. An identical argument applies to bounded neutral preparations with small initial internal center velocities and collective energy bounded away from zero.

## Measured free windings and sensitivity

The [free Cartesian release](../../../../../scripts/braid-program/smooth_sphere_six_hour_20261123/latitude_windings.py) evaluated the delayed interaction independently at every stage. It checked the exact limiting circle mismatch, the orientation of all six full windings, and an independently bracketed census of all 30 launch receptions before the target. The reported travel is the smallest unwrapped laboratory azimuth across all six members. Every run stopped on the first accepted endpoint outside the band. Finite step error matters increasingly at the smallest sizes.

| Sphere radius | Least actual turns at 256 steps/period | At 512 steps/period | At 1,024 steps/period |
| ---: | ---: | ---: | ---: |
| $10^{-3}$ | 1.183 | 1.183 | 1.183 |
| $10^{-4}$ | 8.426 | 8.424 | 8.423 |
| $10^{-5}$ | 82.488 | 82.488 | 82.487 |
| $3\times10^{-6}$ | 275.479 | 275.478 | 275.477 |
| $10^{-6}$ | 824.496 | 824.492 | — |
| $10^{-7}$ | 8,246.50 | 8,242.50 | — |
| $3\times10^{-8}$ | 27,518.50 | 27,476.50 | — |

At $R=3\times10^{-8}$ and 512 steps per period, the smallest spherical arclength divided by the great-circle circumference exceeded 27,339. The smallest simultaneous separation across every member pair remained above $0.1001R$. The reference period is $2\pi/\sqrt6\simeq2.5651$, independent of radius. Absolute speeds and circumferences both shrink with $R$. Counts measure actual travel and carry no microscopic physical-unit calibration.

Independent random changes of *all six* positions and tangent velocities shortened the residence. Each position received a random tangent displacement of the stated fraction of $R$, and was then normalized to the original sphere. Each velocity was matched to its perturbed tangent plane and received a separately sampled tangent change of that same fraction of launch speed. At $R=10^{-6}$ and 512 steps per period, the measured least azimuthal travel over seeds 801–812 was

| Relative perturbation | Minimum actual turns | Median | Maximum |
| ---: | ---: | ---: | ---: |
| $10^{-2}$ | 0.14 | 0.16 | 0.22 |
| $10^{-3}$ | 0.40 | 1.25 | 1.42 |
| $10^{-4}$ | 5.35 | 8.95 | 13.32 |
| $10^{-5}$ | 50.41 | 81.09 | 112.36 |
| $10^{-6}$ | 395.53 | 487.10 | 523.39 |

A freely sampled tangent direction over its full circle is a much larger change than these perturbations. The [360,000-preparation support screen](smooth-six-member-sphere-2026-11-23.md) treats that question independently. Sensitivity to width and the eventual exit distinguish many genuine turns from stability on the original sphere. The formulas can be falsified by a correctly counted out-of-band trajectory before the explicit conservative time, or by a missing causal reception in the stated subwake chart. Trajectory and refinement records (local evidence at `.local-data/smooth-six-hour/spheres/latitude-windings`)

![Six free trajectories, radial ranges per turn, and the number of full turns before sphere departure](../../../../../content/assets/images/codex-generated/smooth-six-member-free-sphere-windings.png)
