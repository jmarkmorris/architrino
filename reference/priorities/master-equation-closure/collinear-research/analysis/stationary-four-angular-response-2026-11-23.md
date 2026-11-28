# Angular response of the initially stationary quartet

The [four-site axial release](stationary-four-prefix-2026-11-23.md) has two outgoing pairs, each with zero angular projection about its leader's velocity. Small independent displacements of the initial sites preserve both bound pairs by the [spatial formation theorem](stationary-four-spatial-prefix-2026-11-23.md). **Computer-assisted result.** Starting all four members at rest on a sufficiently small, suitably oriented noncoplanar perturbation produces two permanently breathing pairs whose trailers wind indefinitely in the same sense about their individual forward axes. Mirroring the preparation reverses both senses. The angular projections are quadratic to leading order in the displacement, and their common unit shape coefficient lies between 9.68 and 18.72. The proof gives a neighborhood on each nondegenerate shape cone without specifying a finite displacement cutoff. We retain $c_f=K=\ell=1$, the selected smooth short-range sharp-reception profile and the locally integrable continuation.

## A transverse variation without differentiating a fold time

Perturb a single transverse coordinate of every stationary site by $\eta Y_i^0$, keeping all incoming velocities zero. Write $Y_i^\eta$ for the resulting transverse coordinate divided by $\eta$. For an ordinary ray of age $d=t-s$ put $k(d)=(1+d^2)^{-3/2}$. The transverse component of the *exact* perturbed equation is
$$
(Y_i^\eta)''(t)=\sum_{j,s}\frac{\sigma_{ij} k(d)}{|1-n\cdot v_j(s)|}\,[Y_i^\eta(t)-Y_j^\eta(s)].
$$
The roots, ages, velocities and normals in this expression belong to the perturbed path. The finite-time continuity theorem gives convergence of its paths and velocities to the axial reference. For partner rows its proof gives uniform integrability of the coefficients themselves. In the local opposing-contact estimate replace $|K|\le C\rho$ by the bound $k\le1$. The total weight of all roots of age below $\rho$ becomes $O(\rho)$, still tending to zero. On every positive-age rectangle the same regular and critical charts apply. At the self birth write the bracket as $d$ times the average of $(Y_i^\eta)'$ over $[s,t]$. The factor $d/|1-n\cdot v_i(s)|$ has a uniform finite bound from the [spatial birth chart](smooth-reception-delay-analysis-2026-11-23.md#two-increasing-speed-events-in-three-dimensions). All older self roots have a positive age and need only the ordinary coefficient estimate.

For each fixed finite horizon, integrating the equation and applying Grönwall now gives a uniform bound for $Y_i^\eta$ and $(Y_i^\eta)'$. These estimates are uniform over any fixed compact set of normalized transverse shapes by the same subsequence argument. Uniform integrability gives their $C^1$ precompactness. At ordinary limiting times all emission times converge on their separate simple branches, so the limit solves the displayed *linear* equation with every weight evaluated on the nominal collinear history. The same integral bound applied to the difference gives uniqueness. Thus the transverse first variation exists and is independent of the particular nearby integral continuation. This conclusion does not require differentiability of the longitudinal velocity at a moved fold. For simultaneous perturbations in both transverse directions the same proof gives one copy of the linear equation for each component.

## Two independent shape modes

Reflection of the axial coordinate permutes members $0\leftrightarrow3$ and $1\leftrightarrow2$ and preserves every signed transverse weight. The transverse data split into even and odd vectors under this permutation. The constant vector is the exact translation mode $Y_i(t)=1$. An infinitesimal rigid rotation gives the exact tilt mode $Y_i(t)=x_i(t)$. Removing these leaves one even and one odd stationary shape mode, which we choose as
$$
E=(0,1,1,0),\qquad A=(0,-1,1,0).
$$
Any infinitesimal three-dimensional shape is therefore specified, up to rigid motions, by two transverse vectors giving the coefficients of $E,A$. Their signed planar determinant measures its orientation and vanishes for a coplanar first-order displacement.

For the rightward pair let $L=x_2$, $B=x_0$, $u=L'>0$, $q=B-L$, $p=B'-u$. For either mode let
$$
m=Y_L'/u,\qquad Q=Y_B-Y_L-qm,\qquad P=Y_B'-Y_L'-pm.
$$
These are the two transverse displacements and velocities relative to the instantaneous leader axis after the infinitesimal tilt has been removed. Starting with $E$ in the $y$ coordinate and $A$ in the $z$ coordinate, the angular projection of $(X_B-X_L)\times(V_B-V_L)$ on the unit leader velocity is $\eta^2 W(t)+o(\eta^2)$, where
$$
W(t)=Q_E P_A-Q_A P_E.
$$
For arbitrary transverse directions multiply $W$ by their oriented shape determinant. This expansion is an algebraic consequence of the cross product and the two proved transverse first variations. Both motions removed above give $Q=P=0$. In particular, take the four stationary positions $(x_i,\eta E_i,\eta A_i)$. Their signed tetrahedral determinant $\mathcal V=(a_1-a_0)\cdot[(a_2-a_0)\times(a_3-a_0)]$ equals $17\eta^2/2$. For any fixed nondegenerate shape direction the two asymptotic ratios $J(\infty)/\mathcal V$ therefore tend to $2W(\infty)/17$. This geometric prediction uses the labels in their original axial order. Reflection reverses the odd shape and the forward axis together, so the leading angular projections of the two outward pairs have the same sign and magnitude in their respective forward frames.

## A source-clock enclosure of the linear equation

The [interval instrument](../../../../../scripts/collinear-research/smooth-reception-quartet-variation.cpp) takes the direct axial source-clock enclosures from the [nominal calculation](stationary-four-prefix-2026-11-23.md). For a one-dimensional ray let $k_n(t)=t-nx_i(t)$. On a monotone branch of a source, inversion of the same null clock gives the range of $s$. A branch inverse clamped to its end stays constant after a fold. Accordingly the total unsigned row weight on a receiving cell can be bounded either by direct time integration of $k(d)/|1-nv_j|$ on a simple branch or by source integration of $k(d)/|1-nv_i|$ between the two clamped emission endpoints. The second bound remains finite through the reception of a folded source. For a self birth the enclosed quantity is $d\,k(d)/|1-nv_i(s)|$ multiplying the mean transverse velocity. The same-time root is excluded. Cells straddling a contact where the causal-age sign is uncertain use zero as a lower weight bound.

The mode equation is linear in the delayed and receiving coordinates. Picard tubes cover each full receiving step. A known affine-clock inversion and a manufactured static-path, positive-delay transverse oscillator with exact cosine solution control the clock and mode calculations before the quartet is run. The computed rigid tilt is also checked against the independently enclosed axial positions and velocities as it evolves. Two Cartesian directions on a separate noncoplanar trajectory give an additional finite-displacement measurement of the shape determinant.

A second enclosure integrates the determinant itself. Write $b=Y_L-mL$ and, for each source position $x_j(s)$, put $C_j=b-Y_j(s)+m x_j(s)$. Each $C_j,m,Q,P$ below is a two-vector indexed by the even and odd modes. With $w_{ij}=\sigma_{ij}k(d)/|1-nv_j|$, the exact identities are
$$
m'=u^{-1}\sum_{L,j}w_{Lj} C_j,\qquad Q'=P-qm',\qquad P'=Q\sum_{B,j} w_{Bj}+\sum_{B,j}w_{Bj} C_j-B'm'.
$$
The scalar multiplying $Q$ drops out of $W'$. Thus every trailer row contributes $w_{Bj}\det(Q,C_j)$, and every leader row contributes $-w_{Lj}[B'\det(Q,C_j)+q\det(C_j,P)]/u$. These terms are integrated on the same certified clock cells. For a recent emission from the leader itself one can intersect the direct $C_j$ enclosure with $(L(t)-L(s))$ times a bound on the variation of $m$ over that flight, since $C_L(t,s)=\int_s^t u(z)[m(z)-m(t)]\,dz$. A separate manufactured product-rule control tests the signs of the angular terms. The direct determinant at cell endpoints intersects the integrated enclosure. Local moving phase-plane coordinates retain the correlation in each member's transverse position and velocity after time 5.75.

| Divisor for the axial reference | Transverse steps per unit time | Enclosed $W(13)$ |
| --- | --- | --- |
| 65536 | 2048 | $[4.7263,23.7386]$ |
| 131072 | 8192 | $[9.4991,18.8833]$ |
| 262144 | 16384 | $[10.7650,17.6380]$ |

In the finest run the endpoint intervals also give $|Q_E|<4.848$, $|P_E|<0.569$, $|Q_A|<20$, $|P_A|<5.947$. For the leader tilt and intercept they give $|m_E|<0.510$, $|b_E|<1.324$, $|m_A|<0.706$, $|b_A|<7.419$. These are computer-assisted finite-time bounds. The two measured spatial displacements in the [spatial quartet calculation](stationary-four-spatial-prefix-2026-11-23.md#independent-numerical-checks) have infinitesimal shape determinant $7/170$. Dividing both observed angular projections by $\eta^2(7/170)$ gives 14.22442–14.22445 at time 13. The panel data and their finite-difference quotient provide an independent check of the sign and scale of the validated linear calculation.

## Angular transfer to the outgoing tail

The four ancient sites are $a_j\in\{-A,-b_0,b_0,A\}$, with $A=17/8$ and $b_0=1/8$. Write $s_j$ for the product of the polarity at site $j$ with the leader polarity and define
$$
S(z)=\sum s_j k(z-a_j),\qquad M(z)=\sum s_j a_j k(z-a_j),\qquad C_Y(z)=\sum s_jY_j^0 k(z-a_j).
$$
On the verified two-pair tail the leader receives only its four ancient rows. Consequently
$$
u m'=S(L)b-C_Y(L)+mM(L),\qquad b'=-Lm'.
$$
The trailer receives the opposite signs on those same stationary sites, together with two recent leader rows. Their part proportional to $Q$ is a common scalar. The remaining part from each recent arrival is $-k(d)C_L(t,s)/|1-nu(s)|$. In particular, if $|m'|\le F$ over the flight, then $|C_L(t,s)|\le u_{\max}d^2 F/2$.

A double integration of $|k''(x)|\le12/x^5$ and a single integration of $|k'(x)|\le3/x^4$ give
$$
|S(z)|\le\frac{54}{(z-A)^5},\quad |M(z)|\le\frac{27.2}{(z-A)^4},\quad |C_E(z)|\le\frac{2}{(z-b_0)^3},\quad |C_A(z)|\le\frac{0.75}{(z-b_0)^4}.
$$
The last two estimates use the exact values at the even and odd inner sites. These powers and the certified leader buffer give finite signed-angular variation, provided the homogeneous transverse oscillator on the actual outgoing axial history has a bounded propagator. Its coefficient is the sum of the two recent $k(d)/|1-nu(s)|$ values minus the trailer's signed ancient sum multiplying $Q$. A positive Floquet metric for the frozen axial oscillator gives a way to bound this propagator through the slowly varying speed and excitation.

The [verified time-dependent propagator bound](../../analysis/spatial-stability-of-formed-breathers-2026-11-23.md#a-finite-bound-on-transverse-amplification-in-the-true-outgoing-history) gives raw Euclidean operator norm below 4 on every subinterval of $[13,\infty)$. The [outward torque calculation](../../../../../scripts/collinear-research/smooth-reception-quartet-angular-tail.py) uses the looser bound 4.2. For completeness set $u_0=1.793$, $u_1=1.796$, $q_0=2.95$ and $p_0=0.174$. On the verified axial tail we have $L(13)>19.94$, $L(10.5)>15.46$, $|q|<q_0$ and $|p|<p_0$. Both young sources at time $13+h$ emit later than $10.5+\lambda h$ with $\lambda=1-p_0/(u_0-1)$. This follows from the time-13 gap below 1.905 and the prior speed buffer. For each mode bound the leader tilt and intercept by $(m_*,b_*)=(0.55,2)$ or $(0.8,9)$ respectively. The final interval calculation verifies both bounds over all of $[10.5,13]$.

With $(c,n)=(2,3)$ or $(0.75,4)$ define
$$
R(z)=\frac{54 b_*}{(z-A)^5}+\frac{27.2 m_*}{(z-A)^4}+\frac{c}{(z-b_0)^n}.
$$
Then $|m'|\le R(L)/u_0$ and $|b'|\le L R(L)/u_0$. Integrate using $L(13+h)\ge19.94+u_0h$. The even tilt and intercept variations are below 0.001150 and 0.041567, and the odd variations are below 0.000785 and 0.021520. Together with the finite endpoint intervals they strictly improve both bootstrap choices. For the trailer's old rows, the drive independent of $Q$ has magnitude at most $R(B)$, using $B\ge L-q_0$. Its additional tilt term has magnitude at most $(u_1+p_0)|m'|$. For the recent error use $d^2k(d)\le2/(3\sqrt3)$ and denominators $u_0-1$ and $u_0+1$. Therefore its time integral is at most
$$
\frac{u_1}{3\sqrt3}\left(\frac1{u_0-1}+\frac1{u_0+1}\right)
\int_0^\infty \frac{R(15.46+u_0\lambda h)}{u_0}\,dh .
$$
All integrals reduce to $\int_0^\infty(z_0+vh)^{-n}dh=z_0^{1-n}/[(n-1)v]$. Let $D_E,D_A$ be total integrated magnitudes of the two-component drives in $(Q',P')$, including $-qm'$ in the first component. The outward calculation gives $D_E<0.010382$ and $D_A<0.008062$. The homogeneous propagator bound gives $\sup|(Q,P)|\le4.2(|(Q,P)(13)|+D)$ for each mode. Writing these two state bounds as $N_E,N_A$ yields
$$
|W(\infty)-W(13)|\le N_E D_A+N_A D_E<1.07571,\qquad 9.68929<W(\infty)<18.71370 .
$$
The common scalar part of the oscillator cancels exactly in the determinant derivative. The independent Floquet calculation is needed to control the size of the two driven modes in the remaining terms.

## Interchanging the shape limit and the long-time limit

The [enclosed Floquet family](../../analysis/spatial-stability-of-formed-breathers-2026-11-23.md#a-finite-bound-on-transverse-amplification-in-the-true-outgoing-history) has strictly elliptic transverse monodromy near the attainable limiting speeds and excitations, with its trace strictly separated from $\pm2$. On such a compact parameter set the positive invariant metric of the periodic linear oscillator extends smoothly in phase, excitation and speed, with finite distortion and derivatives. This follows by solving $P^{\mathsf T}GP=G$ for a positive form at a fixed phase of the elliptic return matrix $P$, normalizing its determinant, and transporting it along one full nontrivial axial period. The resulting metric is periodic.

Consider initially stationary perturbations of size $\eta$ about the axial sites, with the two transverse shape modes above. At any fixed sufficiently late $T$ the transverse displacements and velocities are $O(\eta)$ by the finite variation. For the outgoing leader let $e=V_L/|V_L|$ and let $b_\perp$ be the projection of $X_L$ onto the plane normal to $e$. Its old spatial acceleration has the projected form $\sum s_j k(|X_L-a_j|)[b_\perp-(a_j)_\perp]$. On the outgoing cone all source distances grow at least linearly. The perpendicular coordinates of a stationary site are $O(\eta+|e-e_x|)$ relative to its nominal axis $e_x$, while $|b_\perp'|\le2|X_L||e'|$. Integrating these two inequalities gives $b_\perp,e-e_x=O(\eta)$ and $|e'|\le C\eta t^{-3}$ for all later time. This estimate uses only the leader's old rows. Its full acceleration is $O(t^{-4}+\eta t^{-3})$, since the signed site count vanishes and its signed first moment is $O(\eta)$. These conclusions apply independently to either leader.

In a frame carried by $e$ with no rotation about $e$, write $y,p_\perp$ for the transverse components of the trailer's relative position and velocity. The projected recent acceleration is a scalar times $y$, plus an $O(\eta t^{-3})$ error from the transverse displacement of the leader during a bounded ray flight. On the separated, simple two-root sector the scalar is smooth in the source arcs. Its difference from the frozen *axial* coefficient at the current longitudinal position and leader speed is $O(|y|^2+t^{-3})$. The first derivative with respect to a frozen transverse displacement vanishes by rotation about the leader axis. The projected ancient acceleration is $O((|y|+\eta)t^{-3})$. The rotating-frame terms are $O(\eta t^{-3})$ on the compact bounded relative state. In longitudinal axial phase and excitation coordinates, the deviations from the frozen phase speed and constant excitation are $O(|y,p_\perp|^2+t^{-3})$. These coordinates are smooth at turning points on a compact annulus of nonzero axial excitation, by the local return-time construction on a transverse section.

Let $R$ be the norm of $(y,p_\perp)$ in the positive periodic metric. The homogeneous frozen evolution preserves this norm. Differentiating the metric and using the bounds just established gives the scalar upper differential inequality
$$
R'\le C(R^2+t^{-3})R+C\eta t^{-3}.
$$
Taking $T$ large and then $\eta$ small keeps $R\le C_T\eta$ up to $t=1/\eta$. For example an $O(\eta)$ bootstrap bounds the cubic integral by $O(\eta^2)$ there, while the integrable linear term is absorbed by Grönwall. The axial excitation changes by $O(\eta)+O(T^{-2})$, which keeps it inside the compact elliptic family. The angular projection is $J=(q\times p)\cdot e$ in three-vector notation. Its derivative in this interval is $O(\eta^2t^{-3})$. The common scalar recent term has zero angular projection, all other transverse accelerations are $O(\eta t^{-3})$, and the part of $q\times p$ perpendicular to $e$ is $O(\eta)$. For $t>1/\eta$, use bounded relative position and velocity from the open binding result. The total signed ancient acceleration is $O(t^{-4}+\eta t^{-3})$ at both members. The residual projected torque from curved leader flights is $O(\eta t^{-3})$ even with an unrestricted bounded transverse relative excursion. The integrated remainder beyond $1/\eta$ is $O(\eta^3)$.

These bounds show that $J(\infty)/\eta^2$ tends to the limiting first-variation determinant $W(\infty)$ under the stated ellipticity condition. To see the order of limits explicitly, fix one initial late $T$ at which the bootstrap is established, and estimate the remainder from a later $T_1$ by $C_T\eta^2/T_1^2+O(\eta^3)$. Take $\eta\to0$ with $T_1$ fixed, then $T_1\to\infty$. The positive enclosed limit supplies that sign. Uniformity on compact sets of normalized stationary shapes whose oriented two-mode determinant stays away from zero gives an open cone of such releases. For every sufficiently small release in the cone the angular projection tends to a nonzero limit. About the limiting leader axis its signed azimuthal rate is eventually bounded away from zero, since the forward projection differs by a vanishing quantity and the bounded gap gives an upper bound on the squared cylindrical radius. This gives indefinite winding of each persistently breathing pair. The argument establishes the sign near the axial preparation and leaves the upper extent of the winding basin unmeasured.

## Measured spatial turns and reproduction

![Initial four-site geometry, emergence of the two angular projections, and measured winding about both outgoing axes](../../../../../content/assets/images/codex-generated/smooth-reception-four-rest-winding.png)

The [Cartesian trajectory measurement](../../../../../scripts/collinear-research/smooth-reception-quartet-winding.py) uses the independent three-dimensional panel evolution on the noncoplanar sites in the [spatial prefix](stationary-four-spatial-prefix-2026-11-23.md#independent-numerical-checks). Runs at initial displacement scales $10^{-3},10^{-4}$ and two time steps, $1/1024,1/2048$, reach time 256. Their angular projections divided by $\eta^2(7/170)$ lie between 14.23170 and 14.23180 at the final time. In the finest small-displacement run the trailers travel 16.4724 and 16.4937 azimuthal turns from time 32 to 256 about axes parallel to their leaders' final velocities. Both gaps range approximately from 1.747 to 2.783 on this interval. These are finite-path measurements. The limiting sign and indefinite winding follow from the independent analytical and interval argument. A two-arm elliptical helix with known pitch, signed angular projections and turn count checks the measurement before its application.

The [C++ interval calculation](../../../../../scripts/collinear-research/smooth-reception-quartet-variation.cpp) uses IEEE-754 outward arithmetic and the exact nominal branch charts. Compile with `clang++ -std=c++17 -O3 -ffp-contract=off`, run its `--controls`, and then run it with the three arguments `262144 16384 13` for the finest row. The finite stationary-past source grid begins at $-128$. Over $0\le t\le13$ every causal arrival from a stationary site has age well below 128 by the certified position ranges. The analytic stationary inverse is used for the older part of the source clock. The self-birth comparison is restricted to the time before the lower bound of the earliest true contact. The [Arb tail check](../../../../../scripts/collinear-research/smooth-reception-quartet-angular-tail.py) runs first with `--controls` and then with `--receipt` pointing to the C++ text receipt. Decimal endpoints are widened before the outward evaluation. The nominal receipts are axial/quartet-variation-audited-{65536-2048,131072-8192,262144-16384}.log and axial/quartet-angular-tail-audited.json under .local-data/smooth-reception-flight-2026-11-23. The [figure source](../../../../../scripts/collinear-research/smooth-reception-quartet-winding-figure.py) reads the checked finite traces and torque receipt.
