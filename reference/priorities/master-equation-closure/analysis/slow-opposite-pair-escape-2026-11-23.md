# A slow isolated opposite pair must separate in any spatial dimension

Suppose two freely evolving opposite-polarity members, with all their source histories below wake speed, remain at speeds bounded by a single $q<1/\sqrt2$ in units $c_f=1$. Under the [selected smooth short-range reception law](../equation-variants/smooth-short-range/definition.md), a nontrivial such pair separates to arbitrarily large distance and its separation tends to infinity. It cannot settle into a bound orbit on a line, plane, sphere or torus. A pair that binds must leave this slow regime or have additional contributing members or history outside the hypotheses. The speed $1/\sqrt2$ is a sufficient geometric cutoff in this argument.

## Comparing two successive receptions

At a reception on member $i$ at time $t$, let $s=t-d$ be its partner $j$'s emission time. Define $\mathbf r=X_i(t)-X_j(s)$, $|\mathbf r|=d$, $\mathbf n=\mathbf r/d$ and $J=1-\mathbf n\cdot v_j(s)>0$. On a subwake history each distinct pair has exactly one such hit away from coincidence, and there are no positive-delay self hits. The acceleration into $i$ is $-f(d)\mathbf n/J$ with $f(r)=r/(1+r^2)^{3/2}$. At an intermediate time $s\le u\le t$, member $j$ itself receives an earlier emission from $i$ at $v=u-b$. The direction of that earlier *attraction* is the unit vector along $\mathbf b=X_i(v)-X_j(u)$, with $|\mathbf b|=b$.

The distance between the tips of these two chords is bounded by the combined motion of their endpoints,

$$
|\mathbf r-\mathbf b|\le q[(t-v)+(u-s)]=q(d+b).
$$

The law of cosines and the triangle inequality therefore give

$$
\frac{\mathbf r\cdot\mathbf b}{db}\ge\frac{(1-q^2)(d^2+b^2)}{2db}-q^2\ge1-2q^2>0,\qquad
\frac{1-q}{1+q}\le\frac bd\le\frac{1+q}{1-q}.
$$

Every intervening acceleration on the sender has a positive component in the current chord direction. These estimates require no symmetry of the simultaneous positions, velocities or orbital plane.

## A monotone quantity

Let $F(d)=\int_0^d f(r)\,dr=1-(1+d^2)^{-1/2}$. With $d_1,d_2$ the two directed ages, construct

$$
H=\tfrac14|v_1(t)-v_2(t)|^2+\tfrac12[F(d_1)+F(d_2)].
$$

This diagnostic is nonnegative and bounded by $q^2+1$. Differentiating the unsquared wake relation gives $\dot d_i=\mathbf n_i\cdot[v_i(t)-v_j(s_i)]/J_i$. Substitution of both received accelerations yields

$$
\dot H=\frac12\sum_{i=1}^2\frac{f(d_i)}{J_i}\,\mathbf n_i\cdot[v_j(t)-v_j(s_i)].
$$

The velocity difference is the integral of the intervening attractions on $j$. The chord estimate makes every integrand strictly positive whenever $d_i>0$. The vanishing of $f$ at a subwake coincidence extends both the diagnostic and the integral identity through such an event. Equivalently one may prove monotonicity on the open separated intervals and use absolute continuity to join them. The same calculation is valid at any finite time after release once all intervening source histories are free. An incoming wholly affine prescribed past has zero acceleration before release and contributes zero on that part of the integral.

Let $g(t)=|X_i(t)-X_j(t)|$. At fixed time $g/(1+q)\le d_i\le g/(1-q)$. Whenever $0<\delta\le g(t)\le M$, both the current ages and all the intervening ages lie in a compact interval strictly inside $(0,\infty)$ by the age-ratio bound above. The positive minimum of $f$ on that interval, the positive length $d_i$ and the common bounds on $J_i$ give a strictly positive lower bound for $\dot H$ depending only on $\delta,M,q$. A bounded increasing $H$ can spend only finite total time at such gaps. Since $g$ is $2q$-Lipschitz, infinitely many visits to any point of $(0,\infty)$ within a sufficiently small neighborhood would produce infinitely much residence time in a slightly larger interval. Continuity therefore forces $g(t)\to0$ or $g(t)\to\infty$.

If $g\to0$ both ages and accelerations tend to zero. The relative position vector then tends to zero with bounded second derivative. Taking finite forward differences and bounding the derivative error by the length of the time increment times the supremum of the second derivative shows that relative velocity tends to zero as well. This would give $H\to0$, impossible after any strictly positive value. The exceptional future with $H$ identically zero has exactly coincident, comoving members. For general smooth subwake prehistories, every relevant source eventually lies after release: bounded subwake displacement gives $s_i(t)\ge[(1-q)t-g(0)]/(1+q)$. The conclusion applies to a future that remains nontrivial after that clearance.

This argument also applies to a general continuous positive radial profile with finite integral on $(0,\infty)$ and continuous decay to zero at coincidence. The corresponding $F$ is bounded and nonnegative. For profiles lacking one of these properties, the angular and differential identities can still apply on separated regular intervals, but the escape conclusion needs separate end estimates. The theorem does not forbid a slow pair from later crossing the speed boundary and forming a [translating breather](nonlinear-stability-translating-breather-2026-11-23.md).

An independent repeat can evaluate both directed retarded ages and $H$ along a slow trajectory. A verified drop of $H$ on a self-consistent, separated slow history, or a permanently bounded noncoincident motion obeying the speed and causal hypotheses, would overturn this result.

## A skew pair that actually remains slow

As a concrete free example, take an initial longitudinal gap 256 and transverse offset 2, with incoming affine histories $v_0=(-0.30,0.12,0.05)$ and $v_1=(0.35,-0.10,0.08)$. Bootstrap both speeds below $0.60$ and the longitudinal gap above $256+0.40t$. Its length bounds each retarded age below by the longitudinal gap divided by $1.60$. The ordinary denominator is at least $0.40$, so either acceleration has magnitude at most $6.4/(256+0.40t)^2$. Each velocity therefore changes by at most $0.0625$. Both speeds remain below $0.44$, and the longitudinal separation speed remains at least $0.525$. The bounds close strictly, giving an explicit permanently slow three-dimensional scattering example.

The [two-ray diagnostic](../../../../scripts/collinear-research/smooth-slow-pair-diagnostic.py) independently reconstructed the ages from spatial trajectory samples and evaluated the velocities in the work identity alongside consecutive changes in $H$. Across 33 releases it retained 25,762 sample times under its slow cutoff. The smallest consecutive increment was positive, approximately $2.0\times10^{-13}$, in the large-gap control. These are sampled values. The all-time result follows from the chord argument.
