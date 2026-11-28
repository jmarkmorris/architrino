# Two free members can wind around both directions of a fixed torus

Choose a standard ring torus in the laboratory before release. Two opposite architrinos can travel around its hole and its tube repeatedly while remaining inside one percent of the tube radius. For every desired finite number of turns a sufficiently small torus admits such a preparation. Its size is fixed throughout each experiment. There is a predictable outward drift and a finite exit time for each sufficiently small positive size. This is long-lived motion across the surface under the [selected universal sharp-reception rule](../../equation-variants/smooth-short-range/definition.md). The members experience only the ordinary acceleration of their partner's delayed emission.

## Geometry and full equation

In units $K=c_f=\ell=1$ write $\varepsilon$ for the major radius and $b\varepsilon$ for the tube radius, $0<b<1$. The circle cut by a doubly tangent plane is a Villarceau circle. One parameterization in units of $\varepsilon$ is
$$
z(\phi)=(\sqrt{1-b^2}\cos\phi,\ b+\sin\phi,\ b\cos\phi).
$$
It has center $c=(0,b,0)$ and unit radius. Substitution gives $[\sqrt{z_x^2+z_y^2}-1]^2+z_z^2=b^2$. The azimuthal projection encloses the origin once. The poloidal angle has opposite winding, as follows directly from $\sqrt{z_x^2+z_y^2}=1+b\sin\phi$ and $z_z=b\cos\phi$. The second member occupies the point half a cycle away. For the entire supplied past let $\phi=\sqrt2\,t$. After release both motion and the delayed ages are solved freely in three-dimensional Euclidean space. Symmetry preserves the midpoint and plane in the nominal release.

Write their positions $\varepsilon c\pm\varepsilon y(t)$, identifying the orthonormal in-plane coordinates with $\mathbb R^2$. As long as both speeds remain below wake speed and the members are separated, there are zero strictly past self hits and exactly one partner arrival into each. The delay and scaled acceleration obey
$$
d=\varepsilon |y(t)+y(t-d)|,\quad n=\frac{y(t)+y(t-d)}{|y(t)+y(t-d)|},\qquad
y''=-\frac{y(t)+y(t-d)}{(1+d^2)^{3/2}[1+\varepsilon n\cdot y'(t-d)]}.
$$

## Why the number of turns increases as the torus shrinks

**Derived.** On a compact region with scaled position bounded away from zero and scaled velocity bounded, the unique delay is $d=2\varepsilon|y|+O(\varepsilon^2)$. The exact equation bounds the acceleration uniformly there. Taylor expansion of the position through its linear term and the bound $y'(t-d)=y'(t)+O(\varepsilon)$ give the uniform perturbed oscillator
$$
y''+2y=2\varepsilon\left(|y|y'+\frac{y\cdot y'}{|y|}y\right)+O(\varepsilon^2).
$$
The only first-order term is $2\varepsilon\,d(|y|y)/dt$. For a near-circular orbit it points along the velocity and slowly increases the orbit radius. The radial weakening at zero supplies the leading harmonic acceleration. The finite travel time supplies its first correction.

Let $w=\sqrt2$, $\tau=\varepsilon t$, and use the position and velocity amplitudes obtained by undoing the rotation of the unperturbed oscillator in phase space. Their evolution in physical time is $\varepsilon$ times a smooth periodic function of fast phase and amplitudes, with a uniform $O(\varepsilon^2)$ remainder on this region. Over one period the amplitudes vary by $O(\varepsilon)$. Freezing them and integrating gives the period mean times $\varepsilon$ with $O(\varepsilon^2)$ error per cycle. Summing the errors with the Lipschitz bound for the mean proves $O(\varepsilon)$ agreement with the averaged evolution on each compact slow-time interval before exit from that region. The subwake clock has strictly positive derivative and the delay stays positive for each fixed $\varepsilon$ there, allowing local continuation throughout this comparison interval.

For circular amplitudes $y=a(\cos wt,\sin wt)$ the perturbation is $2\varepsilon a y'$. Writing $y=A\cos wt+B\sin wt$ in vector coordinates, with the usual oscillator velocity constraint, the averaged equations are $dA/d\tau=aA$, $dB/d\tau=aB$ on the circular family $A\perp B$, $|A|=|B|=a$. Consequently the averaged orbit stays circular with
$$
a(\tau)=\frac{1}{1-\tau}.
$$
The compact averaged annulus and a first-exit argument close the bounds on the exact orbit, including its scaled velocity, on every fixed $0\le\tau\le\tau_1<1$. In particular these trajectories explore the whole Villarceau circle while this calculation applies.

For a fixed $0<\delta<1$, let $N_\delta$ denote time to first departure by $\delta$ times the tube radius, divided by the launch period. At any phase a radial change from $1$ to $a$ in the circle plane moves a point by $a-1$ in scaled units. Distance to the torus is bounded by that displacement, and attains it on the outer equator at $\sin\phi=1$. A launch member reaches that phase once per fast cycle. The uniform error estimate therefore brackets the first exit in slow time about $1-(1+\delta b)^{-1}$. This gives
$$
\boxed{\displaystyle\lim_{\varepsilon\downarrow0}\varepsilon N_\delta=\frac{\sqrt2}{2\pi}\frac{\delta b}{1+\delta b}.}
$$
The angle about the circle center advances strictly since position and velocity are close to the expanding circular solution. Closing each turn at successive crossings of the positive in-plane $y$ ray by a short radial segment preserves both torus angles. With $b<|y|<1+b$ the projected azimuth avoids the torus axis and the meridian avoids its core circle. Every complete turn has the two claimed windings by deformation to the launch circle. For any fixed number of turns strictly inside the band, continuous dependence also gives a neighborhood of three-dimensional release histories with the same finite tolerance, using a sufficiently small perturbation for the chosen size and duration.

## Why a rotating slow pair cannot stay there forever

**Derived independently of the expansion.** For an antipodal pair write $z=X_+-C$ in its plane, with signed areal rate $L=z\times\dot z$ oriented so the circular past has $L>0$. With $s=t-d$ the exact equation gives $\dot L=-z(t)\times z(s)/[(1+d^2)^{3/2}D]$, where $D>0$ is the transmitter factor. While all speeds are subwake the member travels distance less than $d=|z(t)+z(s)|$ from $s$ to $t$, so it cannot reach the ray opposite $z(s)$ on this interval. Any such path has length at least $|z(s)|+|z(t)|$. Also $|z(t)-z(s)|<|z(t)+z(s)|$, which makes the endpoint dot product positive. As long as $L$ stays positive the intervening angle is therefore strictly between zero and $\pi/2$. The exact torque increases $L$, preserving $L\ge L(0)>0$ by continuation.

If the motion stayed uniformly bounded, $|z|\le B$, subwake speed would require $|z|\ge L(0)$ and the positive dot product would give $d\ge\sqrt2 L(0)$. In any flight the angle advances by at least $dL(0)/B^2$. With $D\le2$, $d\le2B$ and $\sin\theta\ge2\theta/\pi$ throughout that angular range, the torque then has a uniform strictly positive lower bound. This contradicts $L\le B$. The same sign argument applies to any continuous strictly positive radial strength on the attained compact interval of positive ages. It excludes bounded one-way antipodal rotation with a wholly subwake history. Continuation after a later wake-speed event is a separate problem.

## Free numerical releases

The [Cartesian release instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/villarceau_pair.py) reconstructs the prescribed history and then solves the partner's unsquared delayed distance equation at each integration stage. Before the target runs it recovered both winding numbers of the geometric circle, its fixed tube radius, both launch positions and the analytic delayed acceleration from an independently inverted circular flight relation. Its reported departure is the first accepted endpoint crossing the band. The geometric limit uses the exact continuous first exit.

At $b=1/2$ and $\delta=0.01$, the leading coefficient is $0.00111979641313$. The table uses the same normalized coupling, weakening length and wake speed in every row. The major and tube radii decrease together.

| Major radius | Predicted periods from the leading term | Free departure at 1,024 steps per period |
| ---: | ---: | ---: |
| $10^{-4}$ | 11.20 | 11.23 |
| $10^{-5}$ | 111.98 | 112.23 |
| $10^{-6}$ | 1,119.80 | 1,120.24 |
| $10^{-7}$ | 11,197.96 | 11,198.25 |
| $10^{-8}$ | 111,979.64 | 111,980.25 |

At the smallest radius, 512, 1,024 and 2,048 steps per period gave 112,009.75, 111,980.25 and 111,979.75 periods to first departure. The independently accumulated azimuthal and poloidal angles each made more than 111,979 complete turns on the finest mesh. The half-period shift between the two finer departure times reflects a shallow crossing at successive outer-equator passages. For $\varepsilon=10^{-7}$ three different three-dimensional disturbances reached the one-percent band in 10,694–11,077 periods at 1,024 steps per period. Their past includes a common displacement of magnitude $0.1\varepsilon^2$ and opposite displacements of magnitude $10^{-4}\varepsilon$, each proportional to $e^{0.75t}$ before release, with compatible velocities. These are finite computations. Exact indefinite stability of a configuration on a fixed standard torus remains open.

![Villarceau orbit and departure time as the prescribed torus shrinks](../../../../../content/assets/images/codex-generated/smooth-reception-villarceau-winding.png)

At major radius $10^{-7}$, the fourth refinement to 4,096 steps per period returned 11,198.24805 periods, agreeing with the 2,048-step-per-period result to the displayed precision. The supplementary 4,096-step-per-period calculation at radius $10^{-8}$ reached its compute deadline before returning a departure. The finest completed result for that radius uses 2,048 steps per period.

An independent shape check varied the aspect ratio and tolerance while keeping their product fixed. With major radius $10^{-6}$, aspect ratio 0.2 at two-percent tolerance and aspect ratio 0.8 at half-percent tolerance predict the same leading exit of 896.7294 periods. Direct releases gave 896.7490 and 896.7480 periods. Eight runs across two sizes, two aspect ratios and two tolerances lay within 0.39 periods of their respective leading predictions.

## Can another pair cancel the outward drift?

The two Villarceau circles in the same tangent plane have centers at $(0,+b\varepsilon)$ and $(0,-b\varepsilon)$ in plane coordinates. A [four-member comparison](../../../../../scripts/braid-program/smooth_surface_flight_20261123/villarceau_quartet.py) prescribed opposite members on each circle, varied the major radius and common speed and evaluated every delayed acceleration on both circles. Across 36 co-rotating and 36 counterrotating trial fits with fixed relative phase and aspect ratio, the smallest normalized magnitude of the two cycle-averaged residuals was 0.06293 and 0.02219 respectively. This is a finite search over uniformly moving histories.

Allowing the relative phase and aspect ratio to vary produced a co-rotating fit of major radius 0.561018, aspect ratio 0.172345, angular phase separation 1.96103 and tangential speed 0.370621. The mean tangential and radial residuals across all four members were below $7\times10^{-12}$ of the required centripetal acceleration at 1,025 independent receiving phases. Yet the pointwise vector error had RMS magnitude 1.957 times that acceleration. A second pair can balance these two averages while steering the members off the prepared torus almost immediately. Three free time meshes gave the first sampled one-percent departure between 0.0065 and 0.0132 periods for this fit. The other two best mean-balanced configurations left within 0.018 periods. One of their fine runs stopped at panel iteration much later than the measured exit. A subsequent torus search should allow the angular speed and the separation of the two members on each loop to vary with phase and fit the full acceleration at each phase. [Small-assembly restrictions](smooth-compact-motion-obstructions-2026-11-23.md)
