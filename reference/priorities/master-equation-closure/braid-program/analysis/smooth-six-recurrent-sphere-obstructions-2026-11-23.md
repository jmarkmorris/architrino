# Can three opposite pairs recur together in three dimensions?

For the [smooth short-range variant](../../equation-variants/smooth-short-range/definition.md) with $K=c_f=\ell=1$, six mutually distinct members of a neutral assembly cannot remain indefinitely in a sufficiently small fixed laboratory ball if every pair stays separated by a fixed fraction of the ball radius and all speeds stay uniformly below wake speed. The proof permits arbitrary nonrigid motion and every member continuously receives from the other five. It applies to a moving spherical center whenever the entire six-member formation stays in the stated small laboratory ball. It permits long finite residence, unresolved close pairs, and motion at larger size or near wake speed.

Two further exclusions are quantitative or apply beyond that small-size regime. A rigid regular octahedron with opposite polarities at every pair of antipodal vertices cannot even meet the acceleration requirements instantaneously at **any radius** if all relevant past speeds are at most 0.04. Its center may move and its rotation axis may precess. For bounded periodic paths of arbitrary speed with simple arrivals, the positive tracks and negative tracks cannot remain in strictly separated spatial slabs. These are necessary conditions. No all-radius exclusion of an arbitrary recurrent six-member assembly follows.

## Removing periodicity from the resolved small-ball obstruction

Fix an even population $N$ with equal numbers of the two polarities, a normalized gap $\delta>0$ and a speed margin $q<1$. Suppose that from some time onward all $X_i$ lie in a fixed ball of radius $R$, all simultaneous gaps exceed $\delta R$, and all relevant histories are uniformly subwake. At late times the bound $d\le 2R$ holds for every reception: age minus distance is strictly increasing and at $d=2R$ the two endpoints are in the ball. There is one strictly past partner reception per directed pair and no self reception. No ancient source outside the ball can contribute a second hit under this subwake hypothesis. Define $Y_i=(X_i-X_{\rm center})/R$, $U_i=Y_i'$ and $P=\sum_i q_iY_i$.

The [resolved-periodic derivation](smooth-compact-motion-obstructions-2026-11-23.md#resolved-periodic-clouds-cannot-move-at-arbitrarily-small-size) uses two properties of the periodic time average. They hold for infinite-window averages on a bounded forward history as follows.

1. Choose lengths $T_k\to\infty$ attaining the upper limit of $T^{-1}\int_0^T\sum_i|U_i|^2dt$. Pass to a subsequence on which the finite list of integrals of bounded products required in that derivation has a limit. Write the resulting mean inner product as $\langle f,g\rangle$ and associated seminorm as $\|f\|$. Changing the fixed starting time, or discarding the finite preparation interval, changes no such limit. For bounded differentiable factors with bounded derivatives the boundary term in integration by parts is $[fg]_0^{T_k}/T_k\to0$. The exact simultaneous radial work and the changes of kinetic and collective diagnostics have zero mean by the same identity. The simultaneous potential is bounded at each fixed $R$, which is all that this step requires.
2. For each delayed-time map $s(t)=t-d(t)$ the derivative $s'=(1-n\cdot V_i)/(1-n\cdot V_j(s))$ stays between $(1-q)/(1+q)$ and its reciprocal. The interpolants $u_\theta(t)=t-\theta d(t)$ satisfy these same bounds for $0\le\theta\le1$. Upon changing variables in the squared-norm integral the endpoints move by at most $2R$. The extra integral divided by $T_k$ tends to zero uniformly in $\theta$ for bounded factors. Thus $\|f\circ u_\theta\|\le C\|f\|$ in the upper-limit sense, and $\|f\circ s-f\|\le CR\|f'\|$ follows by integrating along those interpolants. No recurrence of the lag at the integration endpoints is needed.

The smooth, uniformly separated subwake equation gives the bounded position, velocity, acceleration and differentiated-row factors used here. For example scaled acceleration is bounded by $2(N-1)/(1-q)$ once both endpoints are in the ball. A one-sided Taylor estimate over a fixed length bounds scaled velocity independently of the late time. The subwake equation differentiates through every simple partner root. The fixed gap separates positive delays from zero by $\delta R/(1+q)$. A late starting time discards the finite interval before the required causal history and differentiated rows exist. All time-boundary errors vanish at fixed $R$ before the small-$R$ estimates are invoked.

For clarity, let $u^2=\sum_i\|U_i\|^2$, $w_i=q_iU_i$, $w=P'/N$, $e_i=w_i-w$, and $L(r)=|r|I+rr^T/|r|$ with $L(0)=0$. The cited relative row estimate and integration by parts now have exactly the same constants $C=C(N,q,\delta)$ for these mean seminorms. The estimates are

$$
\|U_i''+q_iP'\|\le CRu,\qquad
\bigl\|Y_i''-F_i^0-R\sum_jq_iq_j L(Y_i-Y_j)U_j\bigr\|\le CR^2u,
$$

where $F_i^0$ is the exact simultaneous softened row. Hence for $\mathcal P=\sum_{ij} w_i\cdot L(Y_i-Y_j)w_j$ the mean of total work gives $|\langle\mathcal P\rangle|\le CRu^2$. The uniform collective-energy argument in the same proof uses bounded forward iteration over one *comparison oscillator* period and already permits arbitrary bounded motions. It gives $\sup|U_i|\le C\sqrt R$ on a sufficiently late tail. To see where the mean argument enters again, pair $P'''+NP'$ with $L(Y_i-Y_j)e_j$ and integrate by parts. The resulting cross terms are $O(\sqrt R\,u^2)$, using $\|e_j'\|\le C\sqrt R\,u$ from the $e_j''$ bound, and $\sup|(L(Y_i-Y_j))'|\le C\sqrt R$. The simultaneous-profile correction to collective work is also a sum of product-derivative boundary terms and $O(R^2u^2)$, as in the cited proof. These two controls and zero mean derivative of collective energy imply $\|P'\|^2\le C\sqrt R\,u^2$.

At every time $\sum_i e_i=0$. The strictly negative quadratic form on such arrays has coefficient at least $c_\delta=\delta/(4\sqrt{\pi N})$ when all scaled positions remain separated by $\delta$. Consequently

$$
\langle\mathcal P\rangle\le-c_\delta u^2+C\sqrt R\,u^2,\qquad
|\langle\mathcal P\rangle|\le CRu^2.
$$

For sufficiently small $R$ the two inequalities force $u=0$. Since the subsequence attained the upper limit, the full late time average of $\sum_i|U_i|^2$ tends to zero at each such fixed $R$. Up to this point sparse nonrecurrent episodes of motion would still be compatible with the mean statement.

A compactness argument now gives a static limit. Fix a window width $L>2R+2$. Since the mean of the nonnegative squared velocities tends to zero, there are arbitrarily late windows of width $L$ on which their integral tends to zero. Otherwise disjoint windows would give a positive mean. Bounded accelerations make the velocities uniformly Lipschitz. On these windows their sup norms tend to zero, since any speed bounded away from zero needs an interval of uniformly nonzero length to change appreciably. The positions converge uniformly, along a subsequence, to constant points $Z_i$ in the closed ball. Separation gives $|Z_i-Z_j|\ge\delta R$. On a unit interval at least $2R$ inside each window the complete received histories therefore converge to stationary point histories, all denominators approach one, and the acceleration converges uniformly to the simultaneous static acceleration at $Z_i$. Integrating the acceleration over that unit interval shows it equals zero for every member. This would be a distinct neutral static equilibrium inside the same ball. The [small-ball static theorem](smooth-compact-motion-obstructions-2026-11-23.md#neutral-static-assemblies-in-arbitrary-small-balls) excludes such points for sufficiently small $R$. Taking the smaller of the static and dynamic thresholds proves the forward-residence exclusion. Its threshold depends on population, separation and the uniform speed margin. Its falsifier would be a family satisfying these same hypotheses at radii tending to zero.

## A regular octahedron at any radius

Let the six current positions be $X_{a\sigma}=C+\sigma R O e_a$ with $a=1,2,3$, charge $q_{a\sigma}=\sigma$, a fixed $R>0$ and an orthogonal orientation $O(t)$. A constant reflection or relabeling of the axes has no consequence. Form the matrix of opposite-column acceleration differences in body coordinates,

$$
M=O^T\bigl[(A_{1+}-A_{1-})/(2R),\ (A_{2+}-A_{2-})/(2R),\ (A_{3+}-A_{3-})/(2R)\bigr].
$$

Rigid compatibility requires $M=O^TO''$. Set $\Omega=O^TO'$. Orthogonality implies $\operatorname{sym}(O^TO'')=\Omega^2$, whose eigenvalues in three dimensions are $(-b,-b,0)$ with $b\ge0$. Center acceleration cancels, and no constant-angular-speed hypothesis enters.

Let $f_s=(1+2R^2)^{-3/2}$ at a side chord and $f_2=(1+4R^2)^{-3/2}$ at an antipodal chord. With simultaneous source positions the five rows per receiver give exactly

$$
M_0=-2\bigl[f_s\mathbf1\mathbf1^T+(f_2-f_s)I\bigr].
$$

The ordered eigenvalues are $-2(f_2+2f_s)$ and a repeated $2(f_s-f_2)$. Since the gap between the two lowest eigenvalues is $6f_s$, the operator-norm distance to any symmetric matrix with its lowest two eigenvalues equal is at least $3f_s$. This bound holds for every choice of angular velocity.

To estimate the complete delay error, suppose every emitter speed on the relevant histories is at most $q<1$. For an instantaneous chord $r$ of length $D$, the delayed chord $r_d$ of length $d$ obeys $|r_d-r|\le qd$, so $D/(1+q)\le d\le D/(1-q)$. With $f(d)=(1+d^2)^{-3/2}$ and $J=1-n\cdot V_j$, the positive scalar $g=f(d)/(Jf(D))$ obeys

$$
\frac{(1-q)^3}{1+q}\le g\le\frac{(1+q)^3}{1-q}.
$$

This uses only the selected softened response and the subwake denominator bounds. The upper deviation from one dominates the lower deviation because the sum of the two bounds exceeds two by $(14q^2+2q^4)/(1-q^2)$. Thus

$$
|f(d)r_d/J-f(D)r|\le f(D)D\left[\frac{(1+q)^3}{(1-q)^2}-1\right].
$$

There are four side chords and one antipodal chord per member. The same bound applies after half-differencing opposite accelerations. Bounding a three-column matrix by its Frobenius norm gives

$$
\|\operatorname{sym}M-M_0\|\le\sqrt3(4\sqrt2f_s+2f_2)\left[\frac{(1+q)^3}{(1-q)^2}-1\right].
$$

At $q=0.04$ this is less than $2.926f_s$, leaving a strict gap of at least $0.0749f_s$ to any kinematic matrix. All radii and all moving centers satisfy the same bound. Only the current octahedral geometry and the entire relevant subwake speed bound enter the acceleration estimate; the path must seek to preserve this geometry to require the prescribed second derivative.

The [independent direct-source inversion](../../../../../scripts/braid-program/smooth_sphere_six_hour_20261123/octahedron.py) prescribed rotations about two axes with different time dependence and a moving center. It bracketed all 30 directed ages using the subwake bound, assembled the six full Cartesian accelerations, and formed their opposite differences directly. Its first control recovered the stationary octahedral acceleration spectrum. In 35 moving tests over radii 0.02–40 and seven orientations at speed ceiling 0.04, the largest difference from the simultaneous matrix was $0.146f_s$. The smallest difference from the actual kinematic matrix for those motions was $4.59f_s$. These sampled values test the signs and normalization independently of the eigenvalue proof. Numerical receipts (local evidence at `.local-data/smooth-six-hour/spheres/octahedron.json`)

## Separated layers of opposite polarity

Suppose a fixed laboratory direction $n$ strictly separates the tracks of the two polarities for an entire bounded periodic assembly. Orient $n$ so every positive point lies above every negative point. At the minimum attained by $n\cdot X_i(t)$ over all positive members and phases, every positive source at every past emission has height at least the receiver height. All like-polarity accelerations there have nonpositive projection along $n$. All negative sources have strictly smaller heights and hence strictly negative projected opposite-polarity contributions. Because the trajectories are bounded and the current locations distinct, continuity ensures at least one positive-age partner arrival from each negative member. If all contributing roots are simple with finite sums, the receiver's total projected acceleration is strictly negative. A twice differentiable path at its height minimum requires a nonnegative projection. This rules out the periodic assembly. It also applies if the separating slabs touch but at least one opposite source stays strictly below the lowest positive layer. The argument differs from the earlier [static simultaneous-acceleration convex-hull identity](neutral-six-point-balance-and-phase-compensated-symmetric-rotation.md).

A regular octahedron rotating about the body diagonal $(1,1,1)$ has three positive and three negative latitude tracks on opposite sides of the equator. This case is excluded at all radii and angular speeds on its simple-root chart. In fact, because each positive track has the same constant height, its like-polarity rows have zero axial component while all opposite-polarity rows point down. The direct rigid-circle calculation independently checked this sign in twelve examples with 30, 36 or 48 total positive-age receptions, including superwake self hits. At $R=1$ and angular speed 3 the positive members' measured axial acceleration was $-0.32765$, although a rigid rotation requires zero. The same sign exclusion applies to fixed-axis rotations with all three positive tracks above the negative tracks, and to variable-speed motions confined to two separated fixed planes.

The six-member long-winding preparation occupies a small laboratory sphere for a finite time before leaving, consistent with these restrictions. Its three heights and large numbers of actual circuits give no contradiction to the infinite-residence theorem. The three permanently breathing pairs use three different escaping centers and do not form one compact six-member object. A remaining genuinely distinct case is a finite-size, nonrigid formation whose two polarities traverse overlapping height ranges in every fixed direction. [Measured free sphere windings](smooth-six-latitude-sphere-windings-2026-11-23.md) · [Three escaping pairs](smooth-three-pairs-from-one-sphere-2026-11-23.md)
