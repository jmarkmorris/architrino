# A finite-duration bound for two nearly antipodal paths on a fixed surface

Two opposite members moving below wake speed cannot both stay indefinitely near antipodes of a fixed sphere of radius $0.5\le R\le2$ under the [smooth short-range comparison](../../equation-variants/smooth-short-range/definition.md). Here near antipodes means $|X_1(t)+X_2(t)|\le0.1R$ throughout, in coordinates centered on the sphere. Their speeds and paths can vary independently. There is no assumption of uniform rotation, a common great circle, planarity, or reflection symmetry. The exclusion extends to a specified neighborhood of the sphere among fixed oblate spheroids.

## The geometry of one delayed chord

Use $K=c_f=\ell=1$. Let $a$ be the largest semiaxis of a centered ellipsoid and let the smallest be at least $a/\kappa$. Apply the diagonal linear transformation carrying its three semiaxes to $a$. Its singular values are between 1 and $\kappa$. Call the transformed coordinates $Y_i$. Their norm on the putative paths is exactly $a$. Let $Y_j(s)$ be the unique retarded partner position for receiver $i$ at $t$, with physical wake age and distance $d=t-s>0$. The transformed chord has length $g_t=|Y_i(t)-Y_j(s)|$, so $g_t/\kappa\le d\le g_t$. Assume a simultaneous antipodal error $|Y_i(u)+Y_j(u)|\le\epsilon a$ throughout the relevant history.

Strict subwake motion excludes self hits and gives one ordinary partner reception. Its transformed acceleration points along $Y_j(s)-Y_i(t)$ with positive coefficient $\alpha=f(d)/(dD_t)$, where $D_t=1-\mathbf n\cdot \mathbf v_j(s)>0$. Let $V_i=|\dot Y_i|$. Differentiating $|Y_i|^2=a^2$ twice gives $\alpha=2V_i^2/g_t^2$. In particular the instantaneous space curvature of member $i$ is bounded by $2/g_t$. This necessary relation follows from the free acceleration with no applied support.

The displacement of member $i$ itself during the delay is at most $\kappa d\le\kappa g_t$. The length $|Y_i(t)+Y_i(s)|$ is at most $g_t+\epsilon a$. The sum of the squares of its chord and its sum equals $4a^2$, so

$$
g_t\ge g a,\qquad
g=\frac{\sqrt{4(1+\kappa^2)-\kappa^2\epsilon^2}-\epsilon}{1+\kappa^2}.
$$

Let $P(r)=r f(r)$. The radial identity gives $V_i^2=f(d)g_t^2/(2dD_t)\ge P(d)/4$ because physical source speed is below one. In a family with $a_0\le a\le a_1$ there is a common positive speed floor $v_0=\tfrac12\sqrt{\min_{a_0g/\kappa\le r\le2a_1}P(r)}$. The upper bound is $V_i\le\kappa$. For the selected profile the minimum on this finite interval occurs at an endpoint.

## The partner must increase the receiver's speed

Let $\mathbf T$ be the unit tangent of $Y_i$ at reception. Over an arc segment of length $u$, the angle of its tangent can turn by at most $Ku$, with $K=2/(ga)$. The geometric statement uses the arclength of the unit tangent on the unit sphere. The length $\lambda$ traveled during the physical delay obeys $v_0ga/\kappa\le\lambda\le2\kappa a$. For $4\kappa/g<\pi$, integration of the tangent along the arc yields

$$
\mathbf T(t)\cdot [Y_i(t)-Y_i(s)]\ \ge\ \frac{\sin(K\lambda)}K\ \ge\ a\,b,
\qquad b=\frac g2\min\{\sin(2v_0/\kappa),\ \sin(4\kappa/g)\}.
$$

Write $Y_j(s)=-Y_i(s)+e(s)$ with $|e(s)|\le\epsilon a$. Since $\mathbf T(t)\cdot Y_i(t)=0$, the component of $Y_j(s)-Y_i(t)$ along this tangent is at least $(b-\epsilon)a$. When $b>\epsilon$ the partner's attraction points forward along the receiver's own path at every reception. Using $g_t\le2a$ in the radial identity gives

$$
\dot V_i\ge\frac{b-\epsilon}{2a}V_i^2.
$$

Integration of the reciprocal speed shows that the assumptions can persist for at most $2a(1/v_0-1/\kappa)/(b-\epsilon)$ once the lagged arcs used in the estimate satisfy the same free equations and the separation bound. For a preparation starting at a finite release, two successive delays of at most $2a$ suffice to put all such arcs and their sources after release.

## Numerical bounds and scope

An [independent Arb evaluation of the bounds](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/near_antipodal.py) first checked an exact circular arc and the exactly antipodal chord bound. For $a\in[0.5,2]$ it gives the following results. The larger allowed aspect can be used for the whole ellipsoid class by taking $\kappa$ to be that upper bound.

| Fixed surface | Simultaneous antipodal error | Lower transformed retarded chord | Lower speed | Lower tangent projection of own chord | Maximum subsequent duration |
| --- | --- | --- | --- | --- | --- |
| Sphere | $0.10a$ | $1.36332a$ | $0.23888$ | $0.14049a$ | $157.35a$ |
| Ellipsoid with largest to smallest semiaxis ratio at most $1.025$ | $0.05a$ in transformed coordinates | $1.37204a$ | $0.23888$ | $0.10478a$ | $117.21a$ |

Thus neither a sustained motion under these hypotheses nor orbital stability of such a motion can hold. The exclusion leaves geometries far from antipodal, stronger oblateness, larger populations and histories with wake-speed events open. For an exactly antipodal pair the same argument works at every fixed size and for any strictly positive continuous radial profile whenever $2\kappa\sqrt{1+\kappa^2}<\pi$. A verified path satisfying the assumptions longer than the stated bound, or a violation of the chord or acceleration identity, would falsify the corresponding conclusion. [Other fixed-surface exclusions](smooth-compact-motion-obstructions-2026-11-23.md)

## A radius bound without any antipodal assumption

**Derived.** On a fixed sphere of radius $R$, an isolated opposite pair with uniformly subwake histories cannot sustain any separated free motion if $R\le1/2$. The positions, directions, angular speeds, and trajectory planes may differ. More generally the largest semiaxis $a$ of a fixed ellipsoid and its aspect ratio $\kappa=a/c$ give the sufficient exclusion $2\kappa^2 a\le1$, with $c$ its smallest semiaxis. These distances use the selected weakening length as one unit.

Write the ellipsoid as $X^T M X=1$. At a partner reception with chord $r=X_i(t)-X_j(s)$, length $d$ and unit direction $n$, the geometric identity $X_i^T M r=r^T M r/2=-X_j^T M r$ fixes the normal projections at both endpoints. The sender velocity is tangent to its surface. With $Q<1$ the supremum of the two speeds over a complete motion, this gives $J\ge1-Q\sqrt{1-x^2}$ for $x=d/(2\kappa a)$. Indeed the absolute sender-normal projection of $n$ is $r^T M r/(2d|M X_j|)\ge dc/(2a^2)$. Differentiating the receiver constraint twice gives $v_i^T M v_i=f(d)r^T M r/(2dJ)$. Hence
$$
2|v_i|^2(1-Q\sqrt{1-x^2})\le\kappa^2 P(d),\qquad P(d)=d^2/(1+d^2)^{3/2}.
$$
On the sphere the weighted radial identity is the exact equality $2|v_i|^2 J=P(d)$. For a permanent future on the surface one can use the eventual speed limsup as $Q$. The maximum age $2a$ sends every speed-maximizing sequence to arbitrarily late emission times as well. A uniform bound below wake speed ensures this limsup is strictly below one.

Take the limiting chord of such a sequence by compactness. If $Q<1/\sqrt2$ the [general slow opposite-pair escape theorem](../../analysis/slow-opposite-pair-escape-2026-11-23.md) already excludes a permanently bounded nontrivial future. For $Q\in[1/\sqrt2,1]$, the function $Q^2(1-Q\sqrt{1-x^2})$ has its minimum at an endpoint, since its only positive interior critical point is a maximum. At $Q=1$ and $d>0$, twice this expression is $2x^2/(1+\sqrt{1-x^2})\ge x^2\ge\kappa^2 d^2>\kappa^2 P(d)$ under the claimed radius bound. At $Q=1/\sqrt2$ and $x\le1/2$, the right side is at most $1/4<1-1/\sqrt2$. For $x\ge1/2$ we have $d\le2a\le1/\kappa^2$. Thus $\kappa^2 P(d)\le d/(1+d^2)^{3/2}\le2/(3\sqrt3)<1-\sqrt{3/8}$. Both endpoints violate the necessary inequality for every positive limiting chord. A limiting chord of zero would require $Q^2(1-Q)=0$. This exhausts the positive, uniformly subwake possibilities. When using eventual speeds, bounded ages allow two successive past receptions to clear any finite preparation before applying the slow escape argument.

For a sphere a known stricter speed ceiling extends the excluded radius. In the table each radius is rounded down and applies to every smaller sphere as well.

| Maximum speed in wake units | 0.75 | 0.80 | 0.85 | 0.90 | 0.95 | 0.99 | 0.999 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Fixed sphere radius excluded | 1.2200 | 1.1709 | 1.0595 | 0.9221 | 0.7663 | 0.6033 | 0.5304 |

For each stated ceiling $q$, a case with $Q\le0.707$ is already excluded by slow escape. Test the endpoints $0.707$ and $q$ in the preceding polynomial in $Q$. At either endpoint call its value $w$. For a feasible chord there must be a $y=(1+d^2)^{-1/2}\in(0,1)$ satisfying
$$
R^2 y^2[4w^6-(2w^2-y+y^3)^2]-w^6(1-y^2)\ge0.
$$
This follows by squaring the incidence inequality with $1-P(d)/(2w^2)>0$. The [rational polynomial checker](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/sphere_pair_radius.py) uses exact real-root counts on $(0,1)$ and strictly negative endpoint signs to exclude every distance. Its prior controls were the analytic small-sphere case and the explicit $d=3/4$, $w=4/5$, $R=8$ feasibility witness. Increasing $R$ only relaxes the incidence condition at a fixed $d$. A verified separated free orbit under the corresponding radius and speed bounds would contradict either the chord identity or slow-pair escape. Larger populations remain eligible, including the freely rotating fixed-sphere polygons.
