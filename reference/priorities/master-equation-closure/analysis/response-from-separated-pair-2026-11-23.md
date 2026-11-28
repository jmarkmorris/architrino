# Measuring a universal reception profile with a separated pair

A freely translating opposite-polarity pair can report the strength of a single reception at two different distances. Measure the equilibrium gap of the pair and the period of a small sideways displacement. Repeating these two measurements with other leader speeds can sample the full radial profile. A small longitudinal displacement gives an independent consistency test. All three predictions follow from the two incident wake normals and their ordinary transmitter weights. They assume an affine leader and the [two-arrival geometry](translating-surface-orbits-2026-11-23.md).

## Two ages at one gap

Use $c_f=1$ and let $f(r)$ be the positive acceleration magnitude at distance $r$ before multiplication by polarity and the absolute transmitter weight. Define $P(r)=r f(r)$. At leader speed $U>1$ and axial lag $D>0$, the younger and older hits have ages and radii $s=D/(U+1)$ and $l=D/(U-1)$ respectively. At a separated equilibrium the longitudinal accelerations cancel. The common quantity

$$
C=P(s)=P(l)
$$

contains the unknown magnitude. A small transverse displacement $y$ changes the ages only at quadratic order, by axial symmetry. Both incident normals acquire a first-order transverse component pointing back toward the axis for the opposite-polarity trailer. Thus $\ddot y=-\omega_\perp^2 y$ to first order, with

$$
\omega_\perp^2=\frac{f(s)}{(U+1)s}+\frac{f(l)}{(U-1)l}
=\frac{2U C}{D^2}.
$$

So the two measured quantities give $f(s)=D^2\omega_\perp^2/(2Us)$ and $f(l)=D^2\omega_\perp^2/(2Ul)$. The speed–gap curve alone cannot determine a profile. Any strictly increasing change $P\mapsto h(P)$ with $h(0)=0$ preserves all equal-height pairs. Even the far-field coefficient can be preserved by taking $h'(0)=1$. The transverse frequency determines the previously missing height. This is a model-level observability result. A physical inference would also require an independently observed system known to occupy the assumed two-arrival sector.

The small longitudinal frequency depends on the slopes sampled at the same radii. Differentiating the exact gap acceleration with respect to $D$ at equilibrium gives

$$
\omega_\parallel^2=\frac1D\left[\frac{P'(s)}{U+1}-\frac{P'(l)}{U-1}\right].
$$

On a smooth branch, write $D'=dD/dU$ and $C'=d[D^2\omega_\perp^2/(2U)]/dU$. Eliminating the two profile slopes gives a consistency relation, valid when its displayed denominator is nonzero,

$$
\omega_\parallel^2=-\frac{C'(l-s)}{D(D'-l)(D'-s)}.
$$

Failure of this relation in a fully isolated simple-root pair would falsify the joint assumptions of a universal radial $f$, the sharp two-arrival geometry, and the stated transmitter weight. It offers a test even before selecting a radial power.

## The selected weakening law

For $K=\ell=1$ the [selected variation](../equation-variants/smooth-short-range/definition.md) has $P(r)=r^2/(1+r^2)^{3/2}$. It rises from zero to a single maximum at $r=\sqrt2$, then decreases to zero. Every height strictly between zero and the maximum has exactly two positive preimages $s,l$. The required leader speed is $U=(l+s)/(l-s)>1$, and the corresponding gap is $(U+1)s$. The two radii therefore cover every $r>0$ except the maximum, whose magnitude follows by continuity. The entire response is identifiable from the ideal continuum of equilibria and transverse frequencies. A finite number of experiments samples only finitely many radii.

Two distinct limiting predictions identify which parts of the response the experiment probes. If $f(r)\sim c_0r^p$ at zero and $f(r)\sim c_\infty r^{-q}$ at infinity, with $p>-1$, $q>1$, then on the low-speed branch with $s\to0$ and $l\to\infty$,

$$
D^{p+q}\sim 2^{p+1}(c_\infty/c_0)(U-1)^{q-1}.
$$

If the corresponding logarithmic derivatives also converge to $p$ and $-q$, then $\omega_\parallel^2/\omega_\perp^2\to(p+q)/2$. For the selected comparison this gives $D\sim[4(U-1)]^{1/3}$, $\omega_\perp^2\to1/2$ and $\omega_\parallel^2\to3/4$. At the other extreme, $D/U\to\sqrt2$ as $U\to\infty$. Expanding $P$ about its maximum in the two formulas above gives $\omega_\perp^2\sim 2/(3\sqrt3\,U)$ and $\omega_\parallel^2\sim8/(9\sqrt3\,U^3)$. These are predictions of the chosen radial shape, available for comparison with an independent derivation or a competing official variant.

## Free evolution and the EOM solver

The [measurement script](../../../../scripts/collinear-research/smooth-pair-profile-observables.py) locates the equilibrium from Cartesian acceleration and measures both frequencies from repeated same-direction zero crossings of freely perturbed trajectories. It then reconstructs the two magnitudes without supplying the response formula to the reconstruction. Its pre-target controls were an exactly soluble oscillator, an inverse-distance two-hit example, and an independent signed-acceleration fixture. The EOM solver separately isolated both ages of explicit affine histories at each finite transverse offset. This checks the analytic inversion against known model input. It supplies no external evidence for that input.

At $U=2$ the gap is $2.5311721660$. The small axial and transverse angular frequencies are approximately $0.2585413243$ and $0.4454568088$. Their corresponding younger and older distances are $0.8437240553$ and $2.5311721660$. The inferred per-hit magnitudes are $0.3766987270$ and $0.1255662423$ respectively. At nine leader speeds from 1.015625 through 12, the smallest of three displacement scales gave maximum relative magnitude discrepancy below $2.53\times10^{-10}$ and maximum longitudinal squared-frequency discrepancy below $8.54\times10^{-8}$, including finite differencing in leader speed. A changing product $r f(r)$ at two balancing distances, or a transverse frequency inconsistent with the EOM solver's independent near-axis acceleration, would overturn the reconstruction on that case.

## What can set a length on a uniformly coasting pair?

Both worldlines of the separated equilibrium are straight with constant velocities, including at emission and reception. Every worldline acceleration and curvature vanishes there. The two retarded flight lengths scale together when the gap is changed at fixed speed. The incidence normals, transmitter factors and age ratio stay fixed. Consequently a dimensionless response depending only on those local speeds, angles, or ratios, multiplying any single homogeneous radial power, gives either a fixed sign of gap acceleration at that speed or cancellation at every gap. A unique separated distance requires something that breaks this scaling. This conclusion holds for different finite angular weights on the two rays as well. It only assumes those weights are invariant when both lengths are rescaled.

With just the canonical coupling $K$ and wake speed $c_f$ available as dimensional primitives, dimensional analysis requires every coasting-pair prediction for a unique gap to take the form $D_*=(K/c_f^2)\,h(U/c_f)$ for some dimensionless function $h$. The length can be read from the reception itself by comparing the extrapolated canonical velocity increment in one flight, $(K/r^2)(r/c_f)$, with $c_f$. Their ratio is $K/(r c_f^2)$. A weakening rule activated by that ratio would apply to every arrival. The response chosen for the flight is one possible function of it. Its detailed shape remains an independent hypothesis. The gap together with the transverse frequency tests that shape without invoking a microscopic analogue of a higher-level law.

## Where the axial and transverse small oscillations match

Let $n(r)=rP'(r)/P(r)$ be the logarithmic slope of the radial quantity balanced at the two ages. At a separated equilibrium with younger radius $s$ and older radius $l$, the squared frequency ratio simplifies to
$$
\frac{\omega_\perp^2}{\omega_\parallel^2}=\frac{2U}{n(s)-n(l)} .
$$
The denominator is positive on a branch with $P'(s)>0>P'(l)$. For the selected spatial response $n(r)=2-3r^2/(1+r^2)$. Write $t=(l/s)^{2/3}=[(U+1)/(U-1)]^{2/3}$. The equilibrium gives $s^2=(t+1)/t^2$ and $l^2=t(t+1)$. Substitution yields
$$
\frac{\omega_\perp^2}{\omega_\parallel^2}=\frac{2U}{3}\frac{t^2+t+1}{t^2-1}.
$$
As $U$ increases above one, $t$ decreases from infinity toward one. The rational factor decreases strictly as a function of $t>1$ and its multiplier $U$ increases. Consequently the transverse-to-axial frequency ratio increases strictly from $\sqrt{2/3}$ to infinity. Every value above that limit occurs at precisely one leader speed, including equality of the two oscillation frequencies. Finite-amplitude transverse instability requires its own return calculation. This relation locates small-amplitude resonances directly from the chosen reception profile.

At unit wake speed the unique equality occurs at $1.17995967956<U<1.17995967958$. Direct interval evaluation of the displayed rational formula is below one at the lower endpoint and above one at the upper endpoint.

The matching speed and gap have simple exact forms. Set $x=[(U+1)/(U-1)]^{1/3}>1$. Factoring the equality polynomial gives $(x+1)(x^2+x+1)(x^4-2x^3-2x+1)=0$. Thus $z=x+1/x=1+\sqrt3$, $U^2=(z^3-3z+2)/(z^3-3z-2)$ and $D_*^2=4z/(z^3-3z-2)$. In normalized units,
$$
U_0=\sqrt{6\sqrt3-9},\qquad D_0=\sqrt6-\sqrt2 .
$$

## A narrow range of traveling speeds makes small axial oscillations bend

**Derived for the selected smooth sharp-arrival law.** There are orbitally unstable translating linear breathers of arbitrarily small positive amplitude, at speeds approaching $U_0$ from below. They stay energetically bound. A sufficiently small transverse disturbance can grow out of the initial line. This result complements the [spatially stable families](nonlinear-stability-translating-breather-2026-11-23.md). Both arise from exactly the same two normal arrivals.

Use the axial potential $V$ and the transverse stiffness $k(D)=V_{yy}(D,0)$ from the two-age reduction. At the equilibrium for each $U$ define $w^2=V''$, $a=V'''/2$, $b=V''''/6$ and $k_0=k(D_*)$, with all derivatives in $D$. Write $e$ for the first cosine amplitude of the gap, with the other fundamental-phase component zero at the outer turn. With phase $\phi$ of period $2\pi$, the small axial orbit has
$$
D=D_*+e\cos\phi+e^2(h_0+h_2\cos2\phi)+O(e^3),\qquad
\dot\phi=w+e^2\nu+O(e^3),
$$
where $h_0=-a/(2w^2)$, $h_2=a/(6w^2)$ and $\nu=3b/(8w)-5a^2/(12w^3)$. These follow by inserting the expansion into the scalar axial equation and canceling the resonant cosine at third order. Analytic dependence here follows also by setting the signed energy coordinate to $\operatorname{sgn}(D-D_*)\sqrt{2[V(D)-V(D_*)]}/w$. It is analytic with derivative one at the nondegenerate minimum. Substitution of this coordinate as a sinusoid regularizes the period quadrature at both turns. The first Fourier amplitude has derivative one with respect to this small oscillation parameter, so it too is an analytic coordinate.

Let $r(U)=k_0/w^2$. In phase, the transverse equation to order two in $e$ has coefficient $r(U)+e q\cos\phi+e^2(q_0+q_2\cos2\phi)$ with
$$
q=k'/w^2,\quad q_0=(k'h_0+k''/4)/w^2-2\nu k_0/w^3,\quad q_2=(k'h_2+k''/4)/w^2 .
$$
Take $U=U_0+m e^2$ and set $d=q_0+m r'(U_0)$. All coefficients in the following limit are evaluated at $U_0$. Start with $A\cos\phi+B\sin\phi$. The bounded periodic first-order correction is $-qA/2+(q/6)(A\cos2\phi+B\sin2\phi)$. At second order, projection onto the fundamental sines and cosines gives the mean change of the amplitudes per unit slow phase $e^2\phi$,
$$
M=\tfrac12\begin{pmatrix}0&d-C_s\\ C_c-d&0\end{pmatrix},\qquad
C_c=5q^2/12-q_2/2,\quad C_s=-q^2/12+q_2/2.
$$
The remaining third harmonics have bounded periodic particular solutions. After this periodic change of basis the true return is $I+2\pi e^2 M+O(e^3)$ by analytic dependence on a fixed phase interval. If $d$ lies strictly between $C_c$ and $C_s$, $M$ has two distinct real eigenvalues of opposite sign. One multiplier of the exact axial orbit therefore exceeds one for all sufficiently small $e>0$. The instability is already present in one transverse coordinate. Rotation symmetry supplies a second copy.

The [outward-rounded coefficient calculation](../../../../scripts/collinear-research/smooth-pair-first-resonance.py) puts the two limiting coefficients $m$ at $-0.08441030$ and $-0.03076960$ (rounded). The predicted middle is $m=-0.05758995$, with physical growth exponent $0.01481528e^2+O(e^3)$. Two single-harmonic controls give the known periodic splitting before the model derivatives are evaluated. The independent [turning-point time integration](../../../../scripts/collinear-research/smooth-reception-translating-floquet.cpp) measured the ratio of growth exponent to squared amplitude as 0.01481792, 0.01481595, 0.01481545 and 0.01481534 at trial amplitudes 0.08, 0.04, 0.02 and 0.01. These trials used axial excitation $w(U_0)^2e^2/2$, which agrees with the definition of $e$ to leading order. Errors of order $e^3$ in the perturbation expansion can move a finite-amplitude instability boundary. The exact zero-amplitude matching speed alone cannot decide finite-amplitude stability.

A separate outward-rounded physical-time integration used 512 Taylor steps of degree 18 per return. It enclosed traces strictly above two for all four middle trials and strictly between minus two and two for the eight off-center trials $m=-0.1,-0.012$. At $e=0.01$ the central physical exponent is between $1.48153216\times10^{-6}$ and $1.48153218\times10^{-6}$. At exactly $U_0$ and sufficiently small nonzero amplitude the linear transverse return is elliptic. Indeed $\det M>0$ there and the exact unit-determinant return satisfies $2-\operatorname{tr}R=\det(R-I)=4\pi^2 e^4\det M+O(e^5)>0$. The fully nonlinear stability at exactly this resonance is a separate question.
