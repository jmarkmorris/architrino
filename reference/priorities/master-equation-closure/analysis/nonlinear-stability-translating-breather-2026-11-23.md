# Nonlinear orbital stability of a freely translating linear breather

An opposite-polarity pair can oscillate on a line and remain close to that motion after a small displacement or velocity change in any direction. One such solution has leader speed $U=2$. In its moving frame the gap ranges from $1.64312$ to $4.00737$ with period $27.47701765917$. Its amplitude is finite. The reference phase may drift. The result uses the [smooth short-range reception variation](../equation-variants/smooth-short-range/definition.md) in units $K=c_f=\ell=1$.

## Geometry and the stability statement

The [two causal arrivals](translating-surface-orbits-2026-11-23.md) of the affine leader give a conservative relative equation. With $D$ the longitudinal gap and $\mathbf y$ the transverse displacement, let $\rho=|\mathbf y|$, $A=U^2-1$ and $h=\sqrt{D^2-A\rho^2}$. The ages are $l=(UD+h)/A$ and $s=(UD-h)/A$. The relative first integral is

$$
H=\tfrac12(p^2+|\mathbf v|^2)+V(D,\rho),\qquad
V(D,\rho)=(1+l^2)^{-1/2}-(1+s^2)^{-1/2},
$$

where $p=\dot D$ and $\mathbf v=\dot{\mathbf y}$. These are rates of relative coordinates. Their use as canonical variables is a mathematical property of the derived gradient equation. Rotation symmetry around the leader's direction conserves $L=y_1v_2-y_2v_1$.

Let $D_*$ denote the separated axial minimum and $V_*=V(D_*,0)$. The stated orbit has energy $E=0.9V_*$. Its two directed receptions stay simple and both members always advance faster than wake speed. Orbital stability means that for every sufficiently small neighborhood of the entire reference curve in relative position and velocity, there is a smaller initial neighborhood whose trajectories remain in it for all future time. Distances are measured relative to the moving leader. Small changes in its speed or direction are allowed in the corresponding translating frame.

## A return at fixed energy

First restrict to an invariant plane with one signed transverse displacement $y$. The section $D=D_*$, $p>0$ at fixed $E$ has area form $dy\wedge dv$. Every nearby trajectory returns transversely. Reflection about the axis makes its analytic return map odd, so its first nonlinear terms are cubic.

For section input $\epsilon(u,v_0)$ expand the axial coordinate as $D_0+\epsilon^2 z+O(\epsilon^4)$ and the signed transverse coordinate as $\epsilon y+\epsilon^3 c+O(\epsilon^5)$. Put $F=-\partial_D V(D,0)$ and write $\partial_y V(D,y)=k(D)y+m(D)y^3+O(y^5)$. Differentiating the ages gives

$$
k=\frac{f(l)+f(s)}{D},\qquad m=\frac{f'(s)-f'(l)+A k}{2D^2},\qquad f(r)=r(1+r^2)^{-3/2},
$$

using the axial ages in these coefficients. The variation equations are

$$
\ddot D_0=F,\quad \ddot y=-ky,\quad
\ddot z=F'z-\tfrac12 k'y^2,\quad
\ddot c=-kc-k'zy-my^3.
$$

The initial conditions are $(y,\dot y)=(u,v_0)$ and $z=c=\dot c=0$. Fixing the energy gives $\dot z(0)=-(v_0^2+k(D_*)u^2)/(2p(0))$. The perturbed return time is $T+\epsilon^2\delta t+O(\epsilon^4)$ with $\delta t=-z(T)/p(T)$. The linear return is $(y,\dot y)(T)$ and its cubic coefficient is $(c,\dot c)(T)+\delta t(\dot y,-ky)(T)$. Four inputs $(1,0),(0,1),(1,1),(1,-1)$ determine the entire cubic.

The [outward-rounded return instrument](../../../../scripts/collinear-research/smooth-pair-return-twist.py) uses 576 steps with Taylor derivatives through degree 18. An interval Picard inclusion encloses each full segment. The degree-18 derivative evaluated throughout its box bounds the Taylor remainder. The section, crossing direction, period and section-time correction are enclosed. The pre-target control was a harmonic axial oscillator and an independent transverse Duffing oscillator. Their exact twist $-0.9/1.96$ was enclosed within $10^{-23}$.

The target trace is between $0.380400705649$ and $0.380400705651$. The linear map is elliptic and has determinant one. Transform it by a real linear map of determinant one to a rotation $R$. For the cubic $C$ in these coordinates the first signed angular change per transverse action, expressed in full turns, is

$$
\tau=\frac1\pi\,\operatorname{mean}_{|e|=1}\det(Re,C(e)).
$$

Indeed the action is $|\epsilon e|^2/2$. A cubic coordinate change adds an angular difference with zero rotational mean. The integrand has trigonometric degree at most four, so eight equally spaced points integrate it exactly. The signed linear rotation modulo one is $0.2195431200331$ turns. Its multiples of orders 1 through 16 all lie more than $0.02411$ turns from an integer. The certified twist lies between $-0.588265912452$ and $-0.588265912448$. Separate [Cartesian free releases](../../../../scripts/collinear-research/smooth-pair-twist-release.py) measured $-0.588200$, $-0.588249$ and $-0.588262$ at transverse amplitudes $0.01$, $0.005$ and $0.0025$. They evaluate both retarded vectors and locate actual section crossings without using the variation equations.

## Barriers to spatial departure

On the planar section, nonresonance and nonzero twist give invariant closed curves surrounding the axial fixed point at arbitrarily small radii. These curves separate the small-displacement interior from points farther away. This uses the invariant-curve theorem for analytic area-preserving annulus maps and its elliptic-point corollary. [Moser’s theorem](https://www.mathnet.ru/eng/mat236) [Simó’s elliptic-point criterion](https://hdl.handle.net/2445/151240)

In the full spatial section there are two transverse polarizations. To account for both, use the exact axial rotation symmetry. In harmonic coordinates $z_j=(\sqrt\mu\,y_j+i v_j/\sqrt\mu)/\sqrt2$ with any fixed $\mu>0$, let $z_\pm=(z_1\pm i z_2)/\sqrt2$. A physical axial rotation changes their two phases by opposite angles. Up to sign the action difference $|z_+|^2-|z_-|^2$ is $L$. At fixed $L$, quotient by physical rotations. Wherever both complex amplitudes are nonzero there is a regular annulus with angle $\phi=\arg(z_+z_-)$ and action $J=(|z_+|^2+|z_-|^2)/2$. Substitution into the two action–angle forms gives $dJ\wedge d\phi$ on this quotient. The section return preserves that area, including its small-action interior. An essential circle must therefore intersect its image: disjoint nested circles bound interiors of different areas.

At $L=0$ this annulus is the signed planar annulus with antipodes identified, since the transverse position and velocity vectors are then parallel. Its twofold angular cover is the signed planar section. On every fixed compact annulus $0<J_1\le J\le J_2$ in the planar section neighborhood, the reduced map and its cover vary analytically with nearby $L,E,U$. Indeed $|z_\pm|=\sqrt{J\pm L/2}$ are bounded away from zero there and the return remains transverse. The action $J=|L|/2$ at the very center never enters the annular change of coordinates.

In the planar cover choose one of the arbitrarily small annuli on which finite Birkhoff normalization gives a twist map satisfying the strict small-remainder bounds of Moser's theorem. Nonresonance through degree 16 permits higher finite normalization before this choice. The leading twist is the enclosed nonzero number. For the chosen annulus its strict bounds persist for all sufficiently small $|L|$ and sufficiently nearby $E,U$. An essential invariant circle again exists on the cover. Its half-turn image is another invariant circle. If the two intersect they coincide by irrational minimal rotation on each. If disjoint they would be strictly ordered, yet applying the order-preserving half-turn would interchange them. Thus this circle descends to the reduced section. Its interior has uniformly small $|\mathbf y|$ and $|\mathbf v|$, and section points initially sufficiently close to the nominal orbit stay inside. Continuous dependence over a single return bounds the motion between crossings. Conservation of $H$ then keeps the axial state close to the nominal periodic curve. This proves spatial nonlinear orbital stability with both transverse velocities and nonzero angular momentum allowed. The argument gives existence of a neighborhood without quantifying its radius.

Smooth ordinary pre-release histories may also vary. Require small changes about the nominated history, retaining a uniform margin in forward velocity above one. The leading member receives no future arrivals and coasts at its launch velocity. For a fixed finite time interval the two simple roots and the motion depend continuously on these histories near the given solution. The lags stay positive, emitter velocity is locally Lipschitz on the smooth pieces, and remote emissions are excluded by the uniform forward-speed margin. After a uniform finite time the advancing trailer clears the forward front of all pre-release emissions. From then on only the two affine-leader rows act, so the relative orbital stability applies. Histories intersecting an event have different hypotheses.

## A small-amplitude family

There are also stable nonconstant axial breathers at every sufficiently small positive amplitude near the $U=2$ equilibrium. On a meridional plane expand the same two-age potential at $D_*$. The fourth-order Birkhoff normal form of the derived first integral is

$$
H=V_*+wI+vJ+A_4I^2+B_4IJ+C_4J^2+O(\|(x,y,p,v_y)\|^5).
$$

The [equilibrium expansion](../../../../scripts/collinear-research/smooth-pair-twist.py) encloses the resonant terms of $H_4+\{H_3,W_3\}/2$ with $\{H_2,W_3\}=-H_3$. Its pre-target controls included mixed square-root Taylor coefficients and separate oscillators with known cubic and quartic corrections. The target has $v/w=1.72296173520$, $A_4=-0.0966715963$, $B_4=-0.2418511204$ and $C_4=-0.0555404665$. At fixed energy the derivative of the frequency ratio with respect to transverse action at the origin equals

$$
\frac{2}{w}\big[C_4-B_4(v/w)+A_4(v/w)^2\big]=0.57384045196\ldots.
$$

For axial action $I_0>0$, scale all local coordinates by $\sqrt{I_0}$ and divide the Hamiltonian by $I_0$. The axial orbit then stays a fixed distance from the origin, the quartic correction is of order $I_0$, and the analytic remainder is $O(I_0^{3/2})$ with its first four derivatives on a smaller scaled neighborhood. The section is regular there. The normalizing transformation preserves the axial subspace by transverse reflection. The signed return twist per unscaled action consequently tends to the negative of the frequency-ratio derivative, with error $O(\sqrt{I_0})$. The nonzero twist and finite nonresonance persist, so the same spatial annulus argument applies. A [larger-excursion pair at another speed](../collinear-research/analysis/smooth-reception-flight-2026-11-23.md) has a growing transverse mode. Extrapolation to every axial orbit would fail on that example.

## Stability over a range of leader speeds and amplitudes

The same outward-rounded return calculation passed on a 36-point grid. The nine leader speeds were 1.15, 1.35, 1.6, 1.79394, 2, 2.16532, 2.30, 3 and 5. At each speed, the four excitations above the axial minimum were 0.027, 0.1, 0.3 and 0.60 times the smaller of the well depth and $(U-1)^2/2$. This choice leaves a strict forward-speed margin everywhere on each orbit. Across those individual points the signed twist ranged from about $-1.5432$ to $-0.5621$ and the nearest tested resonance through order 16 was more than $0.00144$ turns away. The annulus argument gives three-dimensional orbital stability in a neighborhood of every tested point. The 36 certificates can be regenerated with the return instrument's `--map --degree 18 --workers 8 --out <new-path>` options. The unsampled region includes independent examples of axial orbits with a growing transverse mode.

## Reproduction and falsifiers

Using the shared project Python, run the finite-return script first with the options shown below, followed by the equilibrium expansion's control and its target. The EOM solver supplies a separate check on simple retarded ages in this geometry.

~~~text
scripts/collinear-research/smooth-pair-return-twist.py --controls --steps 80 --degree 16
scripts/collinear-research/smooth-pair-return-twist.py --steps 576 --degree 18
scripts/collinear-research/smooth-pair-twist.py --controls
scripts/collinear-research/smooth-pair-twist.py --U 2
~~~

A trace outside the elliptic interval, a vanishing cubic twist, an omitted reception, or failure of the conserved angular-momentum reduction or annulus hypotheses would invalidate the corresponding stability inference. Repeated numerical returns alone establish only finite-time behavior.

## An explicit finite tolerance for persistent spatial breathing

For a freely coasting leader let $r=|q|$ be Euclidean gap and $\theta$ the angle behind its direction of flight, so $D=r\cos\theta$. At a given $r$, the affine ages have product $r^2/(U^2-1)$. The ratio $s=d_l/d_s$ increases up to its maximum on the backward axis. Increasing that ratio with product fixed increases $d_l$, decreases $d_s$, and makes $V=g(d_l)-g(d_s)$ more negative. Hence the exact accessible interval of Euclidean gaps on an energy surface $E=-m<0$ is the same as the axial interval between the two roots of $V_U(r,0)=-m$. Every endpoint is attained on the axial orbit.

There is also a sharp angular bound. The ratio $s$ alone fixes the angle because $\cos\theta=\sqrt{U^2-1}(\sqrt{s}+1/\sqrt{s})/(2U)$. Minimize $g(s d_s)-g(d_s)$ over its scale by equating $d_s f(d_s)=d_l f(d_l)$. If $t=s^{2/3}$ this gives $d_s^2=(t+1)/t^2$ and minimum $-(t-1)/\sqrt{t^2+t+1}$. Consequently
$$
t\ge t_m=\frac{2+m^2+m\sqrt{12-3m^2}}{2(1-m^2)},\qquad
\cos\theta\ge\frac{\sqrt{U^2-1}}{2U}(t_m^{3/4}+t_m^{-3/4}).
$$
At the extremal scale and zero relative speed the bound is attained. For the $U=2$ reference energy, every spatial trajectory at that energy lies in the same radial shell $1.6431157<r<4.0073739$ and within $13.773$ degrees of the backward axis, including trajectories with angular momentum. This geometry bounds the accessible region; closeness to the reference orbit in *both* position and velocity under arbitrarily small disturbances follows from the return-map theorem.

There is a finite box that gives a quantitative example. Take leader speed in $[1.99,2.01]$. In a coordinate frame aligned with its actual velocity take $D=D_*(2)\pm0.10$, each of the two transverse coordinates in $[-0.10,0.10]$, the outward gap speed $0.2817316230\pm0.02$ about its exact nominal value $\sqrt{-V_{\min}(2)/5}$, and each transverse velocity in $[-0.04,0.04]$. These bounds may be combined independently. Supply complete histories with exactly the two affine-leader arrivals and the stated forward speed margins, for example by extending the resulting autonomous solution to both signs of time. The [outward-rounded spatial envelope](../../../../scripts/collinear-research/smooth-pair-spatial-envelope.py) first checked an exact axial turning gap and an oblique extremal state with age ratio two. On the box it gives $-0.364743<E<-0.344960$, $1.51468<r<4.33940$, $\theta<15.907$ degrees, and relative speed below $0.329$. Both members retain the speed margin for the claimed ledger. A fixed trial point of the angular effective potential lies more than $0.01434$ below the energy throughout the box, excluding a constant-gap limiting solution. Thus every member of this explicitly sized family retains a bounded and persistently varying separation indefinitely.
