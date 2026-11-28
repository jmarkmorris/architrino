# Smooth short-range reception on sharp wake arrivals

The [canonical Master Equation](../../../../../content/markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form) supplies the causal geometry, signs, and ordinary transmitter weight. **Smooth short-range reception** is an official research variant of the Master Equation, retained by operator decision on 2026-11-23. It changes the magnitude of the acceleration supplied by a single positive-delay reception. Its distance scale and radial profile are hypotheses. Its initial selection covers linear breathers and motion on surfaces under free evolution, as recorded in the [three-hour investigation](../../analysis/smooth-reception-flight-2026-11-23.md).

## Equation and scale

For receiver $i$ at $T$ and emitter $j$ at $S$, write $\mathbf r=\mathbf X_i(T)-\mathbf X_j(S)$, $R=\|\mathbf r\|$, $\mathbf n=\mathbf r/R$, and $D_t=c_f-\mathbf n\cdot\mathbf V_j(S)$. Include every simple strictly past root $R=c_f(T-S)>0$. Let $K>0$ be the acceleration coupling for two primitive polarity magnitudes and let $q_i,q_j\in\{-1,+1\}$ denote polarity. The selected law is

$$
\ddot{\mathbf X}_i(T)=
K\sum_{j,S} q_iq_j
\frac{c_f}{|D_t|}
\frac{\mathbf r}{(R^2+\ell^2)^{3/2}},\qquad
\ell=\frac{K}{c_f^2}.
$$

The velocity is unrestricted. Each acceleration lies on the normal of its emission sphere at reception. The same radial response applies to self and partner hits and has zero temporal width. The coincidence $S=T$ is excluded. Simple roots may approach tangency, and at $D_t=0$ the displayed expression itself leaves the acceleration undefined. Any continuation used in an investigation needs to follow from the stated equation in its declared solution class. The selection supplies no prescribed event update.

The dimensions of $K$ and $c_f$ admit a length $K/c_f^2$. This identifies an available scale in the primitives. Choosing its coefficient to be one and choosing a radial shape require independent justification. At large $R$ the spatial magnitude approaches $K/R^2$. At small $R$ it is $KR/\ell^3+O(R^3)$. For a single stationary partner its largest magnitude occurs at $R=\ell/\sqrt2$, where it equals $2K/(3\sqrt3\,\ell^2)$. Both signs follow by reversing one polarity. These statements are derivatives of the selected expression and can be checked by comparing acceleration at independently prepared separations.

## Discriminating consequences

Two different departure ages can contribute at one reception from an affine superwake leader. On a collinear trailing path let $D>0$ be the instantaneous gap and use $c_f=K=\ell=1$. For a leader speed $U>1$ the ages are $D/(U-1)$ and $D/(U+1)$. Their incidence directions oppose each other. Put $P(R)=R f(R)$ for a general positive radial magnitude $f$. The complete relative equation in this sector for opposite polarities is

$$
\ddot D=\frac{P(D/(U-1))-P(D/(U+1))}{D}.
$$

For the canonical inverse-square magnitude this reduces to $-2/D^2$ and gives no separated axial well. For an inverse-distance magnitude it is zero at every gap. For the selected smooth magnitude, $P$ first increases and then decreases. Its two sampled values coincide at one positive gap. A displacement to either side drives the system back toward that gap. The [axial derivation](../../collinear-research/analysis/smooth-reception-flight-2026-11-23.md) gives the entire periodic family, transverse stability tests and independently checked trajectories. The [subwake formation proof](../../collinear-research/analysis/subwake-formation-translating-breather-2026-11-23.md) starts with a separated pair coasting below wake speed and proves capture after release. The [finite-coast result](../../collinear-research/analysis/finite-coast-breather-2026-11-23.md) retains ancient self and partner hits. The [closed relative circles](../../analysis/translating-surface-orbits-2026-11-23.md) give a separate stable moving geometry.

An axial well by itself leaves the radial profile underdetermined. For a positive integrable $f$ the relative potential is the negative integral of $f$ between the two ages. It is strictly negative inside and approaches zero at both ends, yielding a well quite generally. At an equilibrium gap $D$, the small transverse oscillation frequency $\omega_\perp$ gives the common value $r f(r)=D^2\omega_\perp^2/(2U)$ at both wake ages. The [reconstruction and longitudinal consistency check](../../analysis/response-from-separated-pair-2026-11-23.md) show precisely how the free pair can discriminate among profiles.

The [wake-event analysis](../../collinear-research/analysis/smooth-reception-delay-analysis-2026-11-23.md) also finds prepared histories at which the equation lacks a unique future. A successful breather establishes a property of this variant. Global deterministic evolution and its relation to nature remain separate questions.

Four neutral members released from stationary sites on a line can form two oppositely traveling, breathing pairs. Their formation survives small three-dimensional position and velocity changes. For suitably oriented, initially stationary tetrahedra near the line, both trailers turn in the same sense about their respective directions of travel and keep turning indefinitely. A mirror reflection reverses both senses. The separated-pair prediction also admits a stable finite axial orbit and a stable circular orbit in a translating frame. [Formation from rest](../../collinear-research/analysis/stationary-four-prefix-2026-11-23.md) [Handedness of the outgoing pairs](../../collinear-research/analysis/stationary-four-angular-response-2026-11-23.md) [Nonlinear axial stability](../../analysis/nonlinear-stability-translating-breather-2026-11-23.md)

At a different preparation, a tuned pair released from rest has four admissible local futures through simultaneous wake-speed contact. Any single-valued selection there is discontinuous on nearby regular prepared histories. This counterexample follows from the same per-reception law and precludes global determinism in the stated integral solution class. [Critical stationary pair](../../collinear-research/analysis/stationary-simultaneous-contact-nonuniqueness-2026-11-23.md)

Four neutral members can also sustain a standing linear breather with period 4.14306308. Their local opposite pairs cross twice per period. Each close pair gains squared speed over a cycle, balanced by receptions from the farther two members. The standing orbit has growing axial and transverse disturbances. At another preparation, the four-future contact persists under a broad class of radial changes, including changes of the short-distance power whenever the simultaneous event is reached. [Standing quartet](../../braid-program/analysis/smooth-standing-crossing-quartet-2026-11-23.md) [Contact under radial changes](../../collinear-research/analysis/stationary-simultaneous-contact-nonuniqueness-2026-11-23.md#which-radial-changes-preserve-the-obstruction)

Two opposite members prepared on a Villarceau circle of a fixed torus can wind around both the hole and the tube for an arbitrarily large finite number of turns. Reducing the torus size relative to the weakening length delays a calculable outward drift. At major radius $10^{-8}$ in normalized units, the two finest free runs crossed a one-percent tube band at about 111,980 periods. [Torus winding and finite exit](../../braid-program/analysis/smooth-villarceau-windings-2026-11-23.md)
