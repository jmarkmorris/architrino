# Two radii on a fixed ring torus under smooth short-range reception

Two coplanar concentric circles of unequal radii $r_f>r_s>0$ are the outer and inner equators of a ring torus of major radius $(r_f+r_s)/2$ and tube radius $(r_f-r_s)/2$. A rigid relative equilibrium on these circles requires the free Cartesian reception acceleration of every member to equal its own centripetal acceleration. The laboratory surface is fixed. All results below use $K=c_f=\ell=1$ with unmodified sharp-root weights and the same spatial response on self and partner hits.

## An exclusion for an isolated pair with mixed speeds

**Derived.** Let two members rotate about a common fixed axis at a common nonzero angular rate $\omega$, with speeds $b_f=|\omega|r_f\ge1$ and $b_s=|\omega|r_s<1$. For either member every self ray has nonnegative outward radial component, since its emission point lies on its own circle. If the members have like polarity the outer member receives only outward radial components. Opposite polarities are therefore necessary. An axial height difference also precludes balance because every partner contribution to the receiving member's axial acceleration then has the same nonzero sign while all self contributions have zero axial component. It suffices to consider coplanar opposite polarities.

For any proposed age $d$ and nonzero displacement $\mathbf r=\mathbf x_i(t)-\mathbf x_j(t-d)$, rigid rotation gives $\mathbf v_i(t)-\mathbf v_j(t-d)=\boldsymbol\omega\times\mathbf r$. This is a kinematic identity for rotation in Euclidean space. Therefore $\mathbf n\cdot\mathbf v_i=\mathbf n\cdot\mathbf v_j$, with $\mathbf n=\mathbf r/|\mathbf r|$. Both directions of partner emission have a strictly increasing unsquared wake residual $d-|\mathbf r|$ because $1-\mathbf n\cdot\mathbf v_j\ge1-b_s>0$. Each has precisely one positive root even when the source is fast. The slow member has no self hits. To receive the required inward radial acceleration from its single partner, the fast emitter's past position must be diametrically opposite the slow receiver. All velocities are then perpendicular to that incidence and the transmitter weight equals one.

Put $P(R)=R f(R)=R^2/(1+R^2)^{3/2}$ and $M=\max P=2/(3\sqrt3)<0.385$. Multiplying the slow centripetal balance by its partner's emission distance $r_f+r_s$ yields

$$
b_s(b_f+b_s)=P(r_f+r_s)\le M .
$$

Thus $b_s<0.3$ and $q=r_s/r_f=b_s/b_f<0.3$. At the fast receiver the only possible inward acceleration comes from the slow member. Its delay satisfies $d\ge r_f-r_s$, and its transmitter factor is bounded by $(1-b_s)^{-1}$. Dropping the fast member's outward self contributions gives an upper bound

$$
b_f^2\le \frac{P(d)}{(1-q)(1-b_s)}<\frac{0.385}{0.7^2}<1 .
$$

This contradicts $b_f\ge1$. The argument permits every regular delayed self reception. Singular configurations for which the sharp equation itself leaves an acceleration undefined do not yield an ordinary rigid balance. This exclusion is specific to the softened radial magnitude through the bound on $P$. The [canonical opposite-pair example](../../binary-research/analysis/asymmetric-opposite-pair-closed-form.md) has an unbounded $P$ at small separation.

## Two subwake members

With both members strictly subwake there is only one partner row on each and no self hits. Both retarded rays must be radial. The inner member again requires the outer emitter diametrically opposite. If both emissions are diametric, the angular advances of the two emission intervals sum to an integer multiple of $2\pi$, but their sum is strictly between zero and four radians. If the outer receiver sees the inner emitter on the same radial half-line, the corresponding sum is $2|\omega|r_f=2b_f$ and must be an odd multiple of $\pi$, whereas $0<2b_f<2$. Equal radii also require two diametric emissions for a separated ordinary pair. Hence there is no such two-member ordinary rigid rotation at subwake speeds. This part uses only the sign of the radial response. Both-superwake systems and larger populations have additional source rows and need their own test.

## Numerical inventory

The [complete rotating root evaluator](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/nested.cpp) uses $\alpha=|\omega|d$ and $b_i=|\omega|r_i$. Each partner satisfies $F(\alpha)=\alpha^2-b_i^2-b_j^2+2b_i b_j\cos(\theta-\alpha)=0$ between $|b_i-b_j|$ and $b_i+b_j$. The explicit zeros of $F''$ split $F'$ into monotone pieces, whose zeros in turn split $F$ for full root enumeration on regular cases. Self emission at age zero is excluded. Causal folds remain singular points of the chosen equation. The evaluator passed exact one-hit and three-hit self controls and an independent alternating-square balance before the [two-population fits](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/nested_search.py). The single-ring [fold-cell search](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/rings.py) independently splits equal-radius branches at $u-\arctan u=m\pi/N$ with $u=\sqrt{b^2-1}$. Finite numerical coverage cannot exclude an isolated branch that all the initial seeds miss.

The fold-cell search covered 263 equal-radius alternating-polygon cells from wake speed through the last sampled cells at speed 12, over populations of 2–20. It found no simultaneous tangential and radial balance in its sampled grid and refinements. The two-rim fits admitted 446 of 7,200 starts and six distinct rounded geometries, each subwake. The [independent delayed characteristic calculation](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/nested_modes.py) reproduced all six balances to relative defect below $7\times10^{-13}$ and found a positive-real-part exponent for every geometry. The smallest of the six largest measured real parts was 0.02652. A separate 47,040 fits confined to two superwake rims found no accepted balance. These negative numerical outcomes are restricted to their ansatz, seed coverage and tolerances.

## A stationary central member and a rotating polygon

**Derived with a finite interval calculation.** A uniform regular polygon of $m\ge2$ identical polarities cannot rotate at constant speed around one opposite stationary member at its center for the selected smooth law. This also excludes the corresponding arrangement on a fixed Villarceau torus. The central source supplies the only inward row, so $b^2\le P(R)\le2/(3\sqrt3)$ for $b=|\omega|R$. This bound works also for a putative superwake polygon, since each positive self or rim hit points radially outward. Hence $b<5/8$, there are no self hits, and every distinct rim partner gives one ordinary reception.

For a receiving vertex set its angle to zero and write $\theta=2\pi j/m$ for an emitter's present azimuth. Its emission azimuth $0<\phi<2\pi$ solves $\theta=\phi+bc$, where $c=2\sin(\phi/2)$ and $J=1+b\cos(\phi/2)>0$. Let $x=R^2/(1+R^2)$. Up to a positive common factor the rim tangential acceleration is
$$
T(b,x)=-\sum_{j=1}^{m-1}\frac{\sin\phi_j}{J_j[1+x(c_j^2-1)]^{3/2}} .
$$
For each $m=2,3,4,5,6,7$ the [interval sign check](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/central_ring.py) enclosed $T<0$ on $0<b\le5/8$, $0\le x\le1$. Boxes touching zero instead enclosed $\partial_bT<0$ and used $T(0,x)=0$. The endpoint emissions have signed, outward-rounded brackets. The independent checks were $\partial_b T(0,0)=-2$ for two rim vertices and $\partial_b T(0,1)=-5/4$ for four. The entire angular acceleration is due to the moving rim since the central member supplies a radial row.

For $m\ge8$ at least $\lfloor2m/3\rfloor\ge5$ rim sources have chord $c\in[1,2]$. The emission angles spanning $[\pi/3,5\pi/3]$ correspond to a present-angle interval of the same length, entirely away from the receiver since $b<5/8$. Relative to the center's inward row, each of those partners contributes outward at least $\min(c^2,1/c)/[2(1+b)]\ge1/[4(1+b)]$. Radial balance would require
$$
(1+b)(1-b^2/M)\ge5/4,\qquad M=2/(3\sqrt3).
$$
Its left side is at most $1+b-b^2/M\le1+M/4<5/4$. This closes all larger populations independent of the numerical subdivisions. With a uniformly alternating polygon, its own signed-row acceleration is invariant under one vertex rotation, while the central row reverses sign from vertex to vertex. A single central polarity cannot balance that alternating case either.

## Rotations with independent members

The [irregular rotating-assembly search](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/irregular_rotors.py) allowed different radii, angles and axial heights. Of 4,500 starts, 300 passed the balance filter and gave 36 distinct rounded separation spectra and frequencies. Their populations ranged from four to eight. The [full characteristic calculation](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/irregular_modes.py) evaluated each case with every Cartesian member disturbance independent. The largest independently recomputed relative balance defect was $3.36\times10^{-12}$. Each calculation found an exponent with positive real part, exceeding $0.129$ in every case for at least one mode. Fits of the traced latitude circles found six spheres, three ring tori and one oblate spheroid at the declared tolerances. The fitted axial center in the retained JSON is relative to the mean height of the representatives. The surface checker first recovered the radii of a known translated ring torus and spheroid. These are finite numerical balances and growth measurements. An unexamined shape or a missing branch can have a different outcome.
