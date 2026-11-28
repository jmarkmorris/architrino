# A stable circular relative orbit of a superwake pair

The smooth short-range sharp-root equation admits both an axial breather and a circular orbit in the frame of a freely translating architrino. The circular orbit and its orbital stability follow from the full three-dimensional delayed acceleration. The sphere containing both members translates in the laboratory. Its motion distinguishes this result from confinement to one of the Surface app's fixed closed surfaces.

## The two arrivals

Take a positive leader on the affine path $(Ut,0,0)$ with $U>1$ and an opposite-polarity trailer at $(Ut-D,y,z)$. Use $K=c_f=\ell=1$ and let $\rho^2=y^2+z^2$, $A=U^2-1$. If $D>0$ and $h^2=D^2-A\rho^2>0$, the unsquared wake relation has precisely two positive ages

$$
t_s=(UD-h)/A,\qquad t_l=(UD+h)/A .
$$

They solve $\tau^2=(U\tau-D)^2+\rho^2$. On a trajectory where both longitudinal speeds exceed one and the leader stays ahead, neither member receives a positive-delay self hit and the leader receives nothing from the trailer. These statements follow by comparing longitudinal displacement alone with wake radius on every positive time interval. They apply to complete histories satisfying the same inequalities. The leader's affine motion then satisfies its own equation.

Write $g(t)=(1+t^2)^{-1/2}$ and $V(D,\rho)=g(t_l)-g(t_s)$. A root of the unsquared wake relation has spatial gradient $\nabla\tau=\mathbf n/(1-U n_x)$ in physical receiver coordinates. The two signed factors have opposite signs. Adding both ordinary acceleration rows gives exactly $-\nabla V$ in coordinates relative to the leader. This potential is derived from the received accelerations. Its axial well supplies the [linear breather](../collinear-research/analysis/smooth-reception-flight-2026-11-23.md).

## Every relative circular orbit

A circle has constant $D,\rho>0$. Parameterize by the age ratio $s=t_l/t_s$ and put

$$
k=\frac{A}{2U},\quad b=\frac{U^2+1}{2U},\quad d=k(1+s),\quad r^2=As-d^2 .
$$

Then $D=t_s d$ and $\rho=t_s r$. An axial balance requires the two reception vectors to point in opposite longitudinal directions. The sum of their longitudinal components vanishes exactly when

$$
\left(\frac{1+s^2t_s^2}{1+t_s^2}\right)^{3/2}
 = Q(s)=\frac{s(bs-k)}{ks-b}.
$$

The positive finite circular family has

$$
\frac{U^2+\sqrt{2U^2-1}}{U^2-1}<s<\frac{U+1}{U-1},\qquad
t_s^2=\frac{Q^{2/3}-1}{s^2-Q^{2/3}},\qquad
\omega^2=\frac{2U}{A(bs-k)(1+t_s^2)^{3/2}} .
$$

The lower endpoint comes from $Q=s^3$, where the common scale diverges. The upper endpoint gives zero cylindrical radius and the axial equilibrium spacing. The squared angular frequency follows by adding the two transverse acceleration components. The trailer's path is a helix in laboratory coordinates and a circle of radius $\rho$ in coordinates translating with the leader. Both paths lie on a moving sphere with radius $c=(D^2+\rho^2)/(2D)$ and center $(Ut-c,0,0)$.

## Stability under free three-dimensional motion

**Derived orbital stability relative to the leader.** At each fixed $\rho>0$ there is a unique minimum of $V$ in $D$ in the trailing cone. To see this, observe that at fixed $\rho$ the age ratio increases from one at its boundary to $(U+1)/(U-1)$ at arbitrarily large $D$. With $D/\rho=d/r$, strict increase follows by differentiating $d/r$, or directly from the two ages. For $s\le b/k$ both longitudinal reception components have nonnegative sign and $V_D<0$. For $s>b/k$ the sign of $-V_D$ is the sign of $Q(s)[(1+t_s^2)/(1+s^2 t_s^2)]^{3/2}-1$. The function $Q$ is strictly decreasing up to the upper endpoint since the sign of $Q'$ is the sign of $s^2-2(b/k)s+1$. The quantity $r^2=As-d^2$ also decreases for $s>b/k$, so $t_s=\rho/r$ increases on a fixed-radius slice. The sign expression therefore crosses zero with strictly negative slope. The formula for the family supplies all the zeros. In particular $V_{DD}>0$ on the family.

Axisymmetry gives the conserved relative angular momentum $L=\rho^2\dot\theta$. The effective potential for $D$ and $\rho$ is $V+L^2/(2\rho^2)$. Along the circular family, $t_s$ decreases with $s$ because $Q$ decreases. Hence $\rho=t_s r$ decreases from infinity to zero. The squared angular momentum of a circle is

$$
L_c^2=\rho^4\omega^2
=\frac{2U}{A}\,\frac{r^4}{bs-k}\,\frac{t_s^4}{(1+t_s^2)^{3/2}} .
$$

Every factor dependent on $s$ is positive and strictly decreasing. Thus $L_c^2$ increases strictly from zero to infinity with increasing $\rho$. Minimize first in $D$. The derivative of the remaining effective potential in $\rho$ equals $(L_c^2(\rho)-L^2)/\rho^3$. Each nonzero angular momentum has exactly one circular minimum, and its two-dimensional Hessian is positive definite. Energy and angular momentum then keep every sufficiently small meridional perturbation close for all future time. A small change in angular momentum moves the minimum continuously. Azimuthal phase may drift. A sufficiently small perturbation retains the margin in longitudinal speed above one, the positive gap, and the two separated root ages, making the reduced equations self-consistent. The proof establishes orbital stability about the circle relative to rotation and translation, with an affine leader and admissible histories.

As a numerical instance, $U=2$, $s=2.7$ give $D=2.9841701920$, $\rho=0.6795963510$, $\omega=0.4004999313$ and $c=1.5694686182$. The [EOM exact-pair check](../../../../scripts/eom/smooth-reception-exact-pair-flight.cpp) returned a zero-containing longitudinal acceleration interval $[-4.94,4.51]\times10^{-11}$ and transverse acceleration in $[-0.109007387227,-0.109007387184]$, containing $-\rho\omega^2$. The certifier found two roots into the trailer, zero into the leader and zero self roots. It used affine longitudinal preparations at that geometry. All such forward superwake trailer histories have the same empty outbound and self ledgers. The [free three-dimensional trajectory instrument](../../../../scripts/braid-program/smooth_superwake_flight_20261123/satellites.py) separately sums both retarded vectors and perturbs position and velocity in all dimensions.

The trajectory instrument evolved five leader speeds and five circle parameters for 24 periods, each with three different initial perturbations. The 25 unperturbed trajectories had maximum relative sphere-radius error $1.32\times10^{-8}$. Across the two perturbed sets, amplitudes $10^{-5}$ and $10^{-3}$ produced maximum errors $1.38\times10^{-4}$ and $1.37\times10^{-2}$ over the measured time. The conserved relative energy and axial angular momentum supply the all-time argument. The finite integrations measure the size of the excursions for those particular perturbations.

## The fixed-midpoint circle at 3.07036 field speeds

The [canonical fixed-midpoint binary](../../../../content/markdown/aaa/dynamics/binary-dynamics.md) has member speed $s c_f$ with $s\simeq3.0703566254$ and orbital radius $a\simeq0.0869416735\ell$ at the same coupling. On that prescribed history the weakening multiplies each canonical reception by $[r/\sqrt{r^2+\ell^2}]^3$, where $r$ is the chord from emission to reception. A chord is at most $2a$. The canonical circle therefore lies well inside the weakening length for every hit.

A direct substitution in units $K=c_f=\ell=1$ uses the positive roots of $u=s h$ with $h=\sqrt{2-2g\cos u}$, $g=+1$ for self and $g=-1$ for partner. The emission chord at reception phase zero is $a(1-g\cos u,g\sin u)$ and the absolute transmitter Jacobian is $|1-gs\sin(u)/h|$. Bracketing the four simple roots at the rounded speed gives reception distances of 0.13006 for self and 0.06667, 0.14453 and 0.17331 for partner. As a control, the canonical sum gives inward acceleration 108.43005 and tangential acceleration within $2\times10^{-9}$ of zero. The smooth sum gives inward acceleration 0.36030 and tangential acceleration $-0.13990$ in the direction convention with forward positive. The required inward acceleration remains 108.43005. Thus the same uniformly rotating history fails both acceleration balances. These numbers test the specified circle; finding circles at other speeds requires solving both balances again.
