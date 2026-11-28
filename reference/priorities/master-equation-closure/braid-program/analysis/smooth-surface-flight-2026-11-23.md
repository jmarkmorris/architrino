# Free motion on closed surfaces under smooth sharp-root reception

## Equation and physical question

Can a set of architrinos follow a fixed sphere, oblate spheroid, torus or pair of parallel circles through its own received acceleration? This study selects the [proposed smooth radial sharp-root comparison](../../brainstorming.md#proposed-sharp-root-comparison-and-its-first-event-test), with $K=c_f=\ell=1$. For each strictly positive simple delay $\tau$, the source supplies $\sigma \mathbf r/[(1+\tau^2)^{3/2}D]$, where $\mathbf r=\mathbf X_i(t)-\mathbf X_j(t-\tau)$, $\tau=\|\mathbf r\|$, $D=1-\hat{\mathbf r}\cdot\mathbf V_j(t-\tau)$, and $\sigma$ is the polarity product. All histories treated here remain strictly below wake speed up to the reported stopping boundary. Each distinct noncoincident partner has one positive root, by strict monotonicity of the retarded-time gap; the self chord of a strictly subwake history cannot cover its elapsed time. The numerical instruments halt at the boundary of this chart. They supply no continuation rule. Every path uses ordinary three-dimensional acceleration with zero artificial support.

A balance means that the received vector equals the acceleration of the prescribed trajectory at every event in the symmetry class. A growing radial mode or a freely released history leaving the declared surface addresses stability separately. A circle can also lie on several different surfaces. Where multiple shapes fit the same motion, the observations count one configuration with multiple surface descriptions.

## A five-member standing linear breather

The same equation admits a nonconstant, periodic, five-member assembly on a bounded laboratory line with a stationary midpoint. An infinite-dimensional periodic inverse and a contracting Newton ball verify existence near the numerical Fourier series. The period is approximately $6.17095026257$. A generic $10^{-5}$ perturbation drives a labeled distance beyond its entire nominal range by one percent of the inner first-harmonic amplitude in $3.99$ periods. The symmetry-preserving collinear perturbation also grows. The motion supplies a standing linear breather and remains a distinct question from stable residence on a closed curved surface. [Derivation, existence certificate and free perturbations](smooth-standing-five-member-breather-2026-11-23.md)

The search began with static collinear chains of alternating polarity. Validated static equilibria were found for every odd population from 3 to 21 in the selected branches. For each of the larger populations, interval Krawczyk tests enclosed growing characteristic roots even inside exact member inversion, with 38 positive-growth mode certificates across the axial and transverse sectors. This gives a family of unstable equilibria, from which the separate search for complete periodic paths was seeded. Growing oscillations alone do not establish a periodic solution. [Equilibrium and mode search](../../../../../scripts/braid-program/smooth_surface_flight_20261123/chain_parity.py) Mode certificates (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/chain-parity-certificates-10.jsonl`)

## A fixed torus with a symmetry-restricted attracting set

**Derived.** Place a negative central member at a fixed point $C$ and two positive members at $C\pm x(t)$. Impose this inversion on the histories alone. The received rows of the outer pair at the centre cancel exactly. The outer accelerations remain negatives of each other by uniqueness. Any plane through $C$ containing the complete histories also remains invariant. For the outer displacement write $Y=x(t)+x(t-\tau)$ and $n=Y/\|Y\|$. In the subwake noncoincidence neighborhood, the exact reduced equation is

$$
\ddot x=-\frac{x}{(1+\|x\|^2)^{3/2}}+
\frac{Y}{(1+\|Y\|^2)^{3/2}(1+n\cdot\dot x(t-\tau))},\qquad \tau=\|Y\|.
$$

Every constant $x=r e$ with unit direction $e$ is an equilibrium, where $w(d)=(1+d^2)^{-3/2}$, $w(r)=2w(2r)$ and $r^2=(2^{2/3}-1)/(4-2^{2/3})$. A real neighborhood of these histories converges exponentially to some nearby axis and the same stationary spacing within the inversion class.

**Radial stability.** Write $L=2r$, $h(d)=(1-2d^2)/(1+d^2)^{5/2}$, $b=-h(L)>0$, $A=h(r)+b>b$ and $a=Lw(L)>0$. For an antipodal perturbation along $e$ the exact characteristic equation is

$$
z^2+A+(b+az)e^{-Lz}=0.
$$

Temporarily replace $L$ in the exponential only by $s\in[0,L]$. At $s=0$ both roots of the quadratic have negative real parts. Any root in the closed right half-plane lies in one fixed disk since $|z|^2\le A+b+a|z|$. The origin is never a root. Hence a change of right-half-plane count requires a nonzero imaginary-axis crossing. Substituting $z=iy$ gives $(y^2-A)^2=b^2+a^2y^2$. For $y>0$ this gives exactly two values. The first nonnegative delay at the higher frequency is $\arctan(ay/b)/y$ and at the lower it is $(\pi+\arctan(ay/b))/y$. Interval arithmetic places the two critical delays in $(1.18140,1.18142)$ and $(8.20311,8.20313)$, respectively. The physical delay lies in $(0.98685,0.98687)$. All axial roots therefore have negative real part. [Interval calculation and analytic controls](../../../../../scripts/braid-program/smooth_surface_flight_20261123/mirror_torus.py)

**Transverse stability.** Each perpendicular component has characteristic equation $z^2+c(1-e^{-Lz})=0$ with $c=w(L)$. Its zero is simple since the derivative is $cL$. Every other root satisfies $z=-c\int_0^L e^{-zs}\,ds$. If $\Re z\ge0$ this gives $|z|\le cL$, hence $|\Im z|L\le cL^2<0.352<\pi/2$. The real part of the integral is then strictly positive, contradicting $\Re z\ge0$. The two zero modes rotate the axis. The fixed-axis subclass has only the stable axial spectrum.

**Nonlinear conclusion.** Treat position and velocity as independent first-order state coordinates. Near the static triple, choose a finite history longer than its largest delay, keep every distinct separation positive, and bound history velocities and position-history derivatives strictly below one. The implicit gap equation then gives a continuously differentiable delayed-evaluation functional on $C^1$ histories. Its derivative with respect to a history perturbation uses only values of that perturbation at zero and at the delayed times. Derivatives of the *base* history may occur in its coefficients. Thus this derivative extends continuously in the perturbation to the uniform history norm, as required for the solution-manifold theorem. On compatible histories, the antipodal system has a two-dimensional centre subspace and strictly stable remaining spectrum. Its exact two-dimensional manifold of constant rotations supplies all local centre dynamics. Indeed every such constant history lies on the local centre manifold by its entire bounded backward orbit, and equal dimensions plus matching tangents give local equality. The state-dependent delay reduction principle gives local stability, and exponential tracking gives convergence to one of the constant histories. In a fixed plane the equilibrium family is a circle. On a fixed line each chosen ordering has an isolated exponentially stable equilibrium. [Stumpf, Proposition 2.1 and Theorem 3.1](https://arxiv.org/pdf/1502.03142)

**Fixed torus geometry.** Set the ring torus's major radius $R=r$ and tube radius $d=r/2$. In torus-centred coordinates take the plane $(x,y,z)=(u\cos\alpha,v,u\sin\alpha)$ with $\sin\alpha=d/R=1/2$. On this plane the torus equation factors as

$$
\big[u^2+(v-d)^2-R^2\big]\big[u^2+(v+d)^2-R^2\big]=0.
$$

The section consists of two Villarceau circles. Set $C=(u,v)=(0,d)$, the centre of the first. Because $2d=R$, $C$ lies on the second circle. Every stationary triple $C, C\pm r e$ with $e$ in this plane therefore has all three members on this single fixed torus. Under the proved local attraction, nearby compatible planar antipodal histories remain near the torus and their actual distances to it tend exponentially to zero. The transient trajectories need not lie exactly on it. This basin has two independent position-history functions, or four instantaneous position and velocity components, out of eighteen in the unrestricted three-member system. The history restriction itself has infinite codimension. Removing the plane restriction preserves attraction to a stationary axis, but a general final axis need not place both outer members on this particular torus. A sphere or an oblate spheroid intersects any line in at most two points, so no such surface can contain all three distinct members of the collinear static configuration.

![Exact torus section and three free releases](../../../../../content/assets/images/codex-generated/smooth-reception-fixed-torus-triple.png)

### The unrestricted saddle

**Computer-assisted derivation.** The full stationary triple has exactly six real unstable dimensions and five neutral dimensions. The neutral directions translate the triple and rotate its axis. This fixes the local history tuning required to reach a specified triple even without exact midpoint inversion.

For each axial or transverse Cartesian coordinate the endpoint-exchange symmetry separates the inversion-preserving and midpoint-moving sectors. The former were treated above. For the latter let $h_j=h(jr)$ and $b_j=jr\,w(jr)$ in the axial sector, and $h_j=w(jr)$ and $b_j=0$ in each transverse sector. Write $A_0=h_1-h_2$, $U=2h_1$. The two equal-endpoint displacements and the central displacement have determinant

$$
D(z)=(z^2+A_0)(z^2+U)+e^{-Lz}\left[(h_2-zb_2)(z^2+U)-2(h_1-zb_1)^2\right].
$$

The two terms at zero cancel exactly. The derivative is in $(0.48821,0.48823)$ axially and $(0.51326,0.51329)$ transversely, so the translational zeros are simple. For $|z|\ge10$ and $\Re z\ge0$, the polynomial factor has magnitude at least $(|z|^2-2)^2$. The other term has magnitude at most $(1+|z|)(|z|^2+2)+2(1+|z|)^2$, strictly smaller. Thus the entire right-half-plane count follows from the closed contour $0\le\Re z\le10$, $|\Im z|\le10$. An interval argument-principle calculation for the entire function $D(z)/z$ certifies two zeros in the interior in each sector and zero boundary zeros. A second winding count puts one root in a square of half-width $10^{-6}$ about $0.2425568944+0.7610676961i$ axially, and about $0.2125122675+1.3326514062i$ transversely. Conjugacy identifies the other root. The two perpendicular directions contribute two copies of the transverse pair. [Interval winding instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/mirror_full_spectrum.py)

The contour instrument encloses the image of every boundary segment in one open coordinate half-plane. Neighboring half-planes overlap at the true image of their shared vertex. Counting signed quarter turns of these half-planes computes the winding exactly. Near zero it evaluates $(e^{-Lz}-1)/z$ via $-L\int_0^1 e^{-Lzs}\,ds$ after symbolic cancellation. Controls with known counts $3$, $0$ and reversed orientation $-1$ were recorded before running the triple. The local stable manifold converging exponentially to one *specified* triple has codimension $6+5=11$ in the full compatible history manifold. The local centre-stable manifold has codimension six. A verified imaginary-axis crossing in either reduced determinant, incorrect root multiplicity, or breakdown of the bounded simple-root chart would change these conclusions. [Hartung, Krisztin, Walther and Wu, §3.5](https://doi.org/10.1016/S1874-5725(06)80009-X) [Qesmi and Walther, centre-stable manifolds](https://doi.org/10.3934/dcds.2009.23.1009)

**Measured free releases.** The three-dimensional release engine advanced all three Cartesian positions independently. In 36 antipodal histories spanning axial, bent planar and spatial preparations, two steps, two phases and three amplitudes, all reached $T=340$. In the planar case with history amplitude $0.03r$, phase zero and step $0.008$, the largest distance from the fixed torus in the first five time units was $0.0553955$ tube radii. At $T=340$ it was $1.5863\times10^{-8}$ tube radii. A spatial antipodal preparation of the same normalized amplitude recovered the separation to $6.84\times10^{-9}$ of $r$ but settled at a tilted axis with a residual torus miss of $0.0028034$ tube radii. Perturbing the middle history by $10^{-8}r$ in the planar experiment produced a torus miss exceeding one tube radius before $T=85$, while the perturbed histories remained on the simple-root chart up to the reported readout. The eventual retention limit terminates that run. These are finite checks of the restricted attraction and unrestricted instability proved above. [Release definitions and controls](../../../../../scripts/braid-program/smooth_surface_flight_20261123/mirror_torus.py)

## A family on two separated circles

**Derived under the selected law.** Four members can remain on two parallel circles through their received acceleration alone. Each circle contains an opposite pair at diametrically opposed points. At least one family exists for every sufficiently large integer $n$. The plane separation $L$, common radius $a$ and angular frequency $\omega$ obey

$$
aL^4\longrightarrow \frac32,\qquad \omega\longrightarrow\sqrt2,\qquad \omega L-n\pi\sim-\frac{3}{\sqrt2 L}.
$$

The discrete separation comes from requiring the interaction between the two pairs to satisfy both tangential and axial balance. The travel time to the other circle approaches $L$. An arriving emission is nearly half an integer number of revolutions old. The small displacement away from that phase sets the orbit radius. This is a prediction about a selected configuration of the hypothesized equation. The reception law contains the dimensionless length $\ell=1$ before this calculation starts.

Choose the axis perpendicular to the planes, separated by $L$. At reception, one member of the upper pair sits at $(a,0,L/2)$. Its partner has azimuth $\pi$. The lower members have azimuths $0,\pi$ and polarity products $s,-s$ relative to the receiver. A source with height difference $l$ and current azimuth $\phi$ reaches the receiver after a delay determined by

$$
\tau^2=l^2+2a^2(1-\cos\theta),\qquad \theta=\phi-\omega\tau,\qquad D=1+\omega a^2\frac{\sin\theta}{\tau}.
$$

Write $F=(1+\tau^2)^{-3/2}/D$. The row in radial, tangential and axial coordinates is $\sigma F\big(a(1-\cos\theta),-a\sin\theta,l\big)$. The target vector is $(-\omega^2a,0,0)$. Rotation by $\pi$ accompanied by reversing every polarity interchanges the two members of either pair. Reflection between the planes accompanied by a global polarity reversal when $s=-1$ interchanges the pairs. The reference member's three equations therefore imply all twelve component equations.

### Existence for sufficiently large separations

Set $x=1/L$ and $\omega_0=\sqrt2$. Use variables $A,B,C$ defined by

$$
a=x^4 A,\qquad \omega=\omega_0+x^3 C,\qquad \omega L=n\pi+xB,\qquad s=(-1)^n .
$$

For the local partner, set $u_0=\tau_0/a$. Its equation $u_0=2\cos(\omega a u_0/2)$ gives an analytic root through $u_0=2$ by the implicit-function theorem. The local partner's radial contribution divided by $a$ is $-2+O(a^2)$ and its tangential contribution divided by $a$ is $2\omega a+O(a^3)$. Its axial contribution vanishes.

Relabel the cross-ring emissions by $\eta=\pm1$, their polarity products after accounting for the half-turn $n\pi$. The emission close to the receiver's azimuth has $\eta=+1$. Write $\tau_\eta=L+x a^2 u_\eta$ and $Z_\eta=xB+\omega x a^2u_\eta$. Then $\cos\theta_\eta=\eta\cos Z_\eta$ and $\sin\theta_\eta=-\eta\sin Z_\eta$. The delay equations become

$$
u_\eta+\tfrac12 x^2a^2u_\eta^2=1-\eta\cos Z_\eta.
$$

The derivative in $u_\eta$ equals one at $x=0$, where $u_+=0$ and $u_-=2$. Both roots thus extend analytically through $x=0$. Factor the physical weight as $F_\eta=x^3 f_\eta$ for positive $x$. Its analytic extension is

$$
f_\eta=
\frac{[1+x^2+2x^2a^2(1-\eta\cos Z_\eta)]^{-3/2}}
{1-\eta\omega a^2 x\sin Z_\eta/(1+x^2a^2 u_\eta)}.
$$

Both $f_\eta$ tend to one. Their difference has an analytic factor $x^2a^2$. In the numerator the difference of the two spatial terms already has this factor. In the denominator $Z_\eta$ is divisible by $x$, so $x a^2\sin Z_\eta$ has it too. Expanding after division gives $(f_+-f_-)/(x^2a^2)\to 6+2\omega_0 B$. The spatial factor supplies 6 and the transmitter Jacobian supplies $2\omega_0B$.

The radial residual divided by $a$ is the local term plus $\omega^2+x^3\sum_\eta\eta(1-\eta\cos Z_\eta)f_\eta$. The cross part tends to $-2x^3$ at leading order. The tangential residual divided by $a$ is the local term plus $x^3\sum_\eta \sin Z_\eta f_\eta$. Its cross part has leading coefficient $2B x^4$. The axial equation is $f_+-f_-=0$. The radial and tangential residuals have analytic factors $x^3$ and $x^4$ after the indicated division by $a$. Dividing out those factors, and using the scaled axial difference above, gives the following system at $x=0$:

$$
 2\omega_0 C-2=0,\qquad
 2\omega_0 A+2B=0,\qquad
 6+2\omega_0 B=0.
$$

In the order $(C,A,B)$ the derivative matrix is upper triangular with three diagonal entries $2\omega_0$. The analytic implicit-function theorem gives a unique local branch with $A(0)=3/2$, $B(0)=-3/\sqrt2$ and $C(0)=1/\sqrt2$. For small positive $x$, the phase function $\omega(x)/x-xB(x)$ tends to infinity and has derivative $-\omega_0/x^2+O(1)$. It takes every sufficiently large value $n\pi$ exactly once within this neighborhood. The resulting $a,\omega$ are positive, $\omega a<1$, and all members are distinct. This proves existence of the stated family within its circular symmetry assumptions. It gives a local high-order branch and leaves other geometries and branches open.

**Measured at finite order.** A separate 70-decimal delay-and-balance solve gives the following examples. The spatial coordinates are in units of $\ell$. The sign refers to the two members with equal present azimuth in opposite planes.

| $n$ | Cross sign | Circle radius $a$ | Plane separation $L$ | Angular speed $\omega$ | $aL^4/(3/2)$ |
|---:|---:|---:|---:|---:|---:|
| 1 | $-$ | 0.06766541820 | 1.648183056 | 1.454329086 | 0.332887 |
| 2 | $+$ | 0.00408857288 | 4.099104947 | 1.422538384 | 0.769550 |
| 3 | $-$ | 0.00078267356 | 6.433362658 | 1.416646465 | 0.893802 |
| 4 | $+$ | 0.00024459254 | 8.712847193 | 1.415232081 | 0.939707 |
| 32 | $+$ | 0.00000005876 | 71.06493109 | 1.414215531 | 0.999058 |

The numerical search returned all 32 specified orders. The existence argument establishes its own sufficiently-large-$n$ domain and does not give an explicit starting order. A nonzero residual when substituting the independently measured radii, frequencies and retarded source positions into the full vector equation would challenge a listed finite-order solution. A surviving term in any of the three divided equations that changes its limit or makes its Jacobian singular would challenge the asymptotic proof.

### Instability of the widely separated circles

**Derived for all sufficiently large orders.** The branch has a growing oscillatory perturbation with

$$
\lambda=i\omega+L^{-2}\big[1+O(L^{-1})\big].
$$

It tips the members out of their circle planes. The real part shrinks as the circles separate. Long residence near the rings at large $L$ is therefore compatible with instability. The sign comes from the delayed transmitter velocity in the Jacobian. An accelerating displacement in one pair changes the density of wakes that the other pair receives close to a half-period later.

For detail, use the row derivatives $H,W$ in the next section, now in three dimensions with $J(x,y,z)=(-y,x,0)$. In each member's local rotating basis a mode varies as $e^{\lambda t}$. Select the cyclic character $-1$ across the diameter and reflection parity $-1$ across the midplane. Thus the other member of a circle has the same physical horizontal displacement and the opposite axial displacement. In local coordinates the other circle transforms by $P=\operatorname{diag}(-1,-1,1)$. These symmetries reduce the four-member characteristic equation to three components. For a source with angular index $j=0,1$, its delayed columns contain $(-1)^j Q_j$ followed, for a cross-plane source, by $P$.

Set $x=1/L$ and $\lambda=i\omega+x^2 z$ for complex $z$ in a fixed neighborhood of one. The two horizontal circular basis vectors $e_-=(1,i,0)/\sqrt2$ and $e_+=(1,-i,0)/\sqrt2$ satisfy $Je_-=-ie_-$ and $Je_+=ie_+$. Along $e_-$ the local velocity operator $L_\lambda=\lambda I+\omega J$ has eigenvalue $x^2 z$. Along $e_+$ its eigenvalue tends to $2i\omega_0$. For the local partner, the character and the half-turn cancel on horizontal vectors, giving the delayed horizontal map $e^{-\lambda\tau_0}Q(-\omega\tau_0)$. On $e_-$ the difference of this map from the identity is $O(x^2\tau_0)=O(x^6)$. On $e_+$ it is $O(\tau_0)=O(x^4)$. The local row has $H=O(1)$ and $W=O(a)=O(x^4)$, and horizontal and vertical components decouple within that row. Its vertical receptor and emitter displacement terms together add $2+O(x^4)$ to $\lambda^2$.

For each cross-plane row the normal has horizontal part $O(a/L)=O(x^5)$ and axial component $1+O(x^{10})$. The emission velocity and acceleration are horizontal and $O(a)=O(x^4)$. Substitution into the row derivatives gives $W_{zz}=\sigma x^2[1+O(x^2)]$ and $H_{zz}=O(x^3)$. Each mixed horizontal–axial block of $H$ and $W$ is $O(x^7)$ or smaller. In the horizontal block the leading term of $H$ is $\sigma(1+L^2)^{-3/2} I_2$. The remainder is $O(x^{12})$: the angle deviation contributes $O(x^{10})$ to the horizontal projector, the horizontal source-velocity/normal product is $O(x^9)$, and the spatial weight changes by relative $O(x^{10})$. The horizontal block of $W$ is $O(x^{12})$. The two opposite cross signs cancel the leading horizontal term both at reception and in the delayed horizontal map. For the latter cancellation their emission delays differ by $O(xa^2)=O(x^9)$, and their character-adjusted horizontal rotations are $Q(-\omega\tau_j)$ for both members.

The cross-plane velocity terms in the vertical component have *equal* sign after multiplying by the character: each has $\sigma(-1)^j=s$, and reflection parity leaves its axial coordinate positive. In addition,
$$
e^{-\lambda\tau_j}=s\big[1+O(x)\big]
$$
because $\omega L=n\pi+xB$ and $x^2zL=xz$. Their contribution to the characteristic matrix is therefore $-2i\omega_0x^2+O(x^3)$. As $\lambda^2+2=2i\omega_0x^2z+O(x^3)$, the axial diagonal is $2i\omega_0x^2(z-1)+O(x^3)$.

The resulting matrix in the basis $(e_-,e_+,e_z)$ has the following bounds, uniformly on $|z-1|\leq1/4$:

$$
\begin{pmatrix}
x^4 z^2+O(x^6)&O(x^4)&O(x^7)\\
O(x^6)&-4\omega_0^2+O(x^2)&O(x^7)\\
O(x^7)&O(x^7)&2i\omega_0 x^2(z-1)+O(x^3)
\end{pmatrix}.
$$

The determinant divided by $x^6$ equals $-8i\omega_0^3 z^2(z-1)+O(x)$. All entries are holomorphic in $z$ for these finite simple delays. On $|z-1|=1/4$ the leading polynomial is bounded away from zero. Rouché's theorem gives exactly one zero in the disk for sufficiently small positive $x$. Substitution gives $z=1+O(x)$. The horizontal minor is invertible there, so the null vector has a nonzero axial component. This rules out linear stability on the two assigned circles in the high-order limit. It does not assert an asymptotic threshold in $n$ or exclude other periodic geometries.

**Computer-assisted finite orders.** A 70-decimal interval Krawczyk calculation puts each of the first 32 full geometric balances inside its scaled parameter box of half-width $10^{-23}$. The calculation uses the rationalized difference of the cross-plane weights in the axial equation. In the same geometry enclosures the complex determinant and its derivative, evaluated in the cyclic and reflection sector above, enclose a growing root for each of orders 1 through 32. As examples the centers are $0.2439470814+1.4260421942i$, $0.0507013056+1.4206312576i$, and $0.0013645174+1.4142490167i$ at orders 1, 2, and 12. The real and imaginary half-widths are at most $10^{-8}$. A separately implemented Cartesian Brent evaluator checks the twelve full acceleration balances. Opposite determinant behavior, a missing mixed term of lower order in $x$ or a failure of the interval inclusion would challenge the corresponding stability claim.

**Measured free evolution.** Perturb each circular history by the real part of $10^{-5}a\,e^{\lambda t}$ times its normalized, co-rotating characteristic vector. This smooth preparation perturbs positions and velocities consistently through the entire past. With four freely evolving three-dimensional members, the first one-percent distance from an assigned circle occurs at $T=28.46359$, $136.92968$ and $321.54979$ on the finest meshes at orders 1, 2 and 3, respectively. Halving the step changes these times by approximately $0.000002$, $0.00106$ and $0.00971$. The third solution lasts about 72.5 revolutions before a member misses its assigned circle by one percent of the local radius. The maximum certified history speeds over the respective releases stay below $0.101$, $0.0061$ and $0.0012$. The discrepancy from the independently calculated mode, normalized by its exponential envelope while it grows from five times its initial size to $0.001a$, stays below $1.2\times10^{-4}$ in these three fine runs. Distance here is the actual Euclidean distance to the fixed circle, $\sqrt{(\rho-a)^2+(z-z_0)^2}$, divided by $a$. With $a\ll L$, a sphere of radius $\sqrt{a^2+L^2/4}$ is a substantially less discriminating observational surface.

Orders four and five cross the same one-percent assigned-circle threshold after $129.98$ and $202.48$ revolutions on finer releases. Each of these two endpoint estimates changed by less than $0.001$ revolutions under mesh refinement.

### Why the two pairs must synchronize if their angular rates are constant

**Derived within the subwake, separated-circle class.** In the receiver's rotating basis a source row from a different coaxial circle depends on time only through the relative azimuth $\delta=(\omega_s-\omega_r)t+\phi_s-\phi_r$. Each member of a uniformly rotating neutral source ring contributes the same unsigned periodic vector function of $\delta$, with its own phase shift. If $\omega_s\ne\omega_r$, the mean over one relative revolution therefore vanishes after summing the source polarities. This cancellation holds component by component even with the delayed transmitter weight. By contrast, the partner of a subwake diametric opposite pair contributes a strictly positive tangential acceleration in the direction of rotation. For positive angular rate, its delay satisfies $0<\omega\tau\leq2\omega a<2<\pi$, and its signed tangential row is proportional to $\sin(\omega\tau)>0$. An unforced constant-rate circle requires mean tangential acceleration zero. Thus two opposite pairs on separated coaxial circles cannot sustain unequal constant angular rates, including opposite senses. Variable angular rates and noncoaxial motion have different balance equations.

### Any two disjoint coaxial circular populations must synchronize

**Derived for the selected softened sharp law.** Consider an isolated finite assembly on two geometrically disjoint coaxial circles of positive radii. All members of a given circle move with its one constant angular velocity. Within each circle allow arbitrary distinct azimuths and arbitrary signs. If the complete trajectories are ordinary solutions, their angular velocities must agree. This includes two rates of unequal magnitude and opposite rates of equal magnitude. The exclusion concerns two populations. Several source circles at the same relative frequency, variable rates, a moving common axis, or a different radial kernel require their own argument.

Fix a receiver on radius $R$ and a source on radius $a$ with plane separation $H$. Let $\delta$ be the source's present angle relative to the receiver. If its radius-vector angle at emission is $\theta$, put

$$
d(\theta)=\sqrt{R^2+a^2+H^2-2Ra\cos\theta},\qquad
F(\theta)=\theta+\omega_s d(\theta),\qquad \delta=F(\theta)\pmod{2\pi}.
$$

The denominator before absolute value is $F'(\theta)=1+\omega_sRa\sin\theta/d$. Direct maximization gives

$$
\max_{\theta}|d'(\theta)|=\frac{\sqrt{H^2+(R+a)^2}-\sqrt{H^2+(R-a)^2}}2.
$$

If $|\omega_s|\max|d'|\ge1$, some phase has $F'=0$. Distinct angular rates sweep every relative phase, reaching that individual singular event, which the ordinary sharp rule does not define. Otherwise $F'>0$ everywhere and the source has a unique simple root for each relative phase, even if its orbital speed exceeds wake speed.

Define $U(\delta)=[1+d(F^{-1}(\delta))^2]^{-1/2}$. In the receiver's rotating frame the unsigned source's tangential contribution is $-a\sin\theta/[(1+d^2)^{3/2}F'(\theta)]=U'(\delta)/R$. All contributions from members on the receiver's own circle are constant in that frame, including any ordinary positive-delay self hits. Consequently, constant-rate balance with a different-rate second ring requires $\sum_j q_j U'(\delta+\phi_j)$ to be constant in $\delta$. Its mean is zero by periodicity. The finite sum of translated $U$ itself would therefore have to be constant.

Here is a proof that the translates at distinct azimuths are linearly independent modulo constants. Continue the implicit angle in the complex domain, writing $v=e^{i\theta}$ and $w=e^{i\delta}$. On the algebraic curve

$$
d^2=B-Ra(v+v^{-1}),\qquad w=v e^{i\omega_s d},\qquad B=R^2+a^2+H^2,
$$

$v$ and $d$ are meromorphic on the connected compact normalization. The two finite roots $d=0$ give distinct simple branch points because the circles are disjoint. This gives the connected two-sheeted cover of the punctured $v$ plane. Away from poles of $d$, the nonzero finite critical values of $w$ are finite in number, since $dw/w=dv/v+i\omega_s\,dd$ is a meromorphic differential on the compact curve. The softening singularities $d=\pm i$ have positive real $v$ because $v+v^{-1}=(B+1)/(Ra)>2$. Their $w=v e^{\mp\omega_s}$ are therefore all on the positive real ray.

There is no nonzero finite asymptotic value of $w$ at the punctures. For $\omega_s=0$ this follows directly from $w=v$. Otherwise, as $|d|\to\infty$, $v$ is asymptotic to a nonzero constant times $d^2$ or $d^{-2}$. If $w\to w_*\ne0,\infty$ along an escaping continuous curve, its modulus would force $\Im d=O(\log |d|)$. Eventually $d$ remains close in argument to one of the two real half-axes. There is then a continuous logarithm of $v$ with bounded imaginary part. Both $\log v+i\omega_s d$ and a continuous logarithm of $w$ near $w_*$ exponentiate to the same value; their difference is a fixed multiple of $2\pi i$. Taking imaginary parts contradicts $|\Re d|\to\infty$.

Choose one translated term with a nonzero coefficient and rotate $w$ so its shift is zero. From its physical sheet continue to a point with $d=i$, avoiding preimages of all translated critical values and all translated softening values except at the final endpoint. Removing these discrete preimages from the connected punctured curve leaves admissible paths, and the final path can be chosen as a short ray in a local parameter at the selected point. Along the projected path all other physical inverse branches continue: the only obstructions before the endpoint would be critical values or escape to an asymptotic value. At the endpoint the selected term $U=(1+d^2)^{-1/2}$ diverges. Every other shifted term sees a $w$ on a different ray from positive real. Its lift approaches a finite preimage even if that preimage is critical. It has $d\ne\pm i$ and hence bounded $U$. Thus the divergent term cannot be cancelled. This contradicts analytic continuation of a constant sum. A coincident opposite-sign cancellation would remove that source from the signed angular distribution and lies outside the stated distinct-site hypotheses.

One extension follows from temporal Fourier frequencies. At a given receiver, if one other circle's nonzero relative angular frequency has irrational ratio to the relative frequency of every other contributing different-rate circle, its nonconstant periodic tangential field has a nonzero harmonic that no other source circle supplies. The long-time Fourier average isolates that harmonic, contradicting constant tangential balance. This rules out an isolated-frequency source circle even in a larger collection. Commensurate frequencies can share harmonics. The three-circle case is treated below.

**Three coaxial populations.** The same argument excludes any unequal rate assignment to three disjoint coaxial circles. With exactly two rates, a receiver in the two-circle rate class sees only one different-rate source circle. With three distinct rates, write $a=\omega_2-\omega_1>0$, $b=\omega_3-\omega_2>0$ after ordering. Define the symmetric geometric quantity

$$
\alpha_{ij}=\operatorname{arcosh}\frac{R_i^2+R_j^2+(z_i-z_j)^2+1}{2R_iR_j}>0.
$$

For receiver $i$ and source circle $j$, the four possible signed imaginary parts of complex reception time at the softening points are $(\pm\alpha_{ij}\pm\omega_j)/|\omega_j-\omega_i|$. Each is attainable by continuation from the physical sheet. One lifts $w=e^{i\delta}$ to its logarithm along the source curve. All other rings' critical and softening times form locally finite sets in the complex time plane, and their lifts can be avoided before the chosen endpoint. Other members on source ring $j$ have different real phase intercepts. Therefore the two differing source circles at each receiver must have equal sets of these four heights. From their maximum and their smallest absolute value one reconstructs the *unordered* pair $\{\alpha_{ij}/|\omega_j-\omega_i|,|\omega_j|/|\omega_j-\omega_i|\}$. If a rate is zero, its source-height set has two elements, whereas any nonzero rate yields three or four. At another receiver the sets cannot match.

For three rates of one sign, let $m_i=|\omega_i|$. Equality of maximum heights at each receiver requires

$$
\frac{\alpha_{12}+m_2}{a}=\frac{\alpha_{13}+m_3}{a+b},\quad
\frac{\alpha_{12}+m_1}{a}=\frac{\alpha_{23}+m_3}{b},\quad
\frac{\alpha_{13}+m_1}{a+b}=\frac{\alpha_{23}+m_2}{b}.
$$

Elimination gives $(m_2-m_1)/a+(m_3-m_2)/b-(m_3-m_1)/(a+b)=0$. For rates all of one sign the left side is $+1$ or $-1$. For mixed nonzero signs reflect the azimuth coordinate if needed and order the rates as $\omega_1<0<\omega_2<\omega_3$. At receiver 1, the speed entries $\omega_j/(\omega_j-\omega_1)$ are unequal since this is strictly increasing for positive $\omega_j$. Equality of unordered pairs must therefore exchange their geometric and speed entries. At receiver 2, $|\omega_1|/(\omega_2-\omega_1)<1$ while $\omega_3/(\omega_3-\omega_2)>1$, so the entries must also exchange. These two exchanges give $\alpha_{12}/a=|\omega_3|/(a+b)=|\omega_3|/b$, which is impossible. This proof holds for any numbers of members on the three circles.

A direct real-phase check used the static right-angle root and a constructed moving right-angle root as controls before evaluating 16 different signed angular patterns and speeds. Across the tested set, the full-period tangential range is at least $0.2105$ in normalized acceleration units. The direct received row and a spectral derivative of the independently tabulated softened potential agree within $6.1\times10^{-13}$. This is a numerical check on the derivative identity. The general noncancellation follows from the analytic argument. [Two-ring verification](../../../../../scripts/braid-program/smooth_surface_flight_20261123/coaxial_unequal.py)

## Compact-motion obstructions

An isolated, centrally antipodal, opposite-polarity pair cannot remain indefinitely on a fixed laboratory sphere at any radius in the subwake chart. Sphere balance bounds its path curvature and forces its squared speed to increase at every event. The argument includes arbitrary three-dimensional changing latitude, nonuniform speed and nonplanar paths. On a sufficiently mildly flattened centered ellipsoid the same argument applies after a linear coordinate transformation.

For many members, a separate small-radius expansion applies to any bounded laboratory region. In a uniformly subwake family of size $R$ the physical separation of every same-majority pair in a nonneutral assembly is $O(R^2)$. In a neutral assembly the long-time mean squared speed divided by $R^2$ vanishes at least as $O(R^{2/3})$. No minimum intermember separation is needed for the latter conclusion. At fixed population, any nonconstant periodic motion with simultaneous gaps bounded below by a fixed fraction of $R$ is also impossible in a sufficiently small laboratory ball, regardless of its period or amplitude. Neutral stationary assemblies in sufficiently small balls require exact sitewise polarity cancellation. A same-polarity population also cannot execute any noncoincident periodic bounded motion under the positive simple-hit weights, regardless of speed. [Proofs and direct field checks](smooth-compact-motion-obstructions-2026-11-23.md)

## Size exclusion for stationary neutral spherical shells

**Derived for arbitrary finite populations.** A nonempty finite neutral assembly of distinct stationary members on a sphere of radius $R\le\sqrt2$ cannot balance under this normalized law. More generally, let $L$ be the lowest degree at which the signed angular distribution has a nonzero spherical harmonic. Any stationary balance requires

$$
R>\sqrt{L(L+1)}.
$$

In dimensional form the right side is multiplied by $\ell$. This restriction addresses stationary shells. A moving shell requires a nonzero normal acceleration and a full delayed calculation.

To see the obstruction, centre the sphere at zero and put $X_i=R e_i$. Contraction of every received acceleration with the respective position and addition over the members gives the necessary scalar balance

$$
0=\sum_i X_i\cdot A_i
 =\frac12\sum_{ij}q_i q_j\,\frac{d_{ij}^2}{(1+d_{ij}^2)^{3/2}},\qquad d_{ij}^2=2R^2(1-e_i\cdot e_j).
$$

The diagonal contributes zero. Put $D=\sqrt{1+4R^2}$ and $t=(D-1)/(D+1)$. The Legendre generating function, and its derivative with respect to $t$, expand the contraction as

$$
\sum_i X_i\cdot A_i
 =\frac{1-t}{2}\sum_{l=0}^{\infty}t^l
 \left[1-\frac{2l+1}{D}\right] S_l,\qquad
 S_l=\sum_{ij}q_iq_j P_l(e_i\cdot e_j)
 =\frac{4\pi}{2l+1}\sum_{m=-l}^l\left|\sum_i q_i Y_{lm}(e_i)\right|^2\ge0.
$$

Here $1+d_{ij}^2=(1-2t e_i\cdot e_j+t^2)/(1-t)^2$. The kernel in the contraction is the difference of powers $(1+d^2)^{-1/2}-(1+d^2)^{-3/2}$. Neutrality eliminates $S_0$. If $D\le2L+1$, every surviving coefficient is nonpositive and all coefficients beyond degree $L$ are strictly negative. A nonzero finite atomic signed measure cannot have only finitely many nonzero harmonic coefficients, since that would represent it by a smooth density. Consequently the sum is strictly negative. The independent direct row contraction and a 330-degree Legendre sum agreed within $1.4\times10^{-15}$ on 15 finite geometries after an analytic two-member control. The alternating cube first contributes at degree three, and the equatorial alternating twelve-gon at degree six. [Generating function](https://dlmf.nist.gov/14.7.E19) [Addition theorem](https://dlmf.nist.gov/14.30.E9) [Numerical contraction and controls](../../../../../scripts/braid-program/smooth_surface_flight_20261123/shell_multipoles.py)

## Rotating alternating polygons

**Computer-assisted derivation.** Each of the seven regular alternating polygons below has a subwake rotating solution and a positive *radial* growth rate. No imposed surface acceleration is required to follow the exactly balanced circular history. A common perturbation of all radii and angular phases can grow exponentially. Thus even perturbations that preserve the entire cyclic symmetry disqualify these orbits as linearly stable surface motion.

| Members | Radius | Tangential speed | Enclosed positive real growth rate |
|---:|---:|---:|---:|
| 4 | 0.68540512 | 0.40868246 | $(0.341,0.342)$ |
| 6 | 1.21384898 | 0.45454313 | $(0.330,0.331)$ |
| 8 | 1.72083749 | 0.46996151 | $(0.300,0.301)$ |
| 10 | 2.21818274 | 0.47716261 | $(0.274,0.275)$ |
| 12 | 2.70922056 | 0.48102282 | $(0.253,0.254)$ |
| 16 | 3.67891848 | 0.48467075 | $(0.222,0.223)$ |
| 20 | 4.63860984 | 0.48622447 | $(0.200,0.201)$ |

For one member at radius $R$, let $b=\omega R$, $u_j=\tau_j/R$, and $\theta_j=2\pi j/N-bu_j$. The scaled delay equation is $u_j^2=2(1-\cos\theta_j)$. The radial and tangential balances use the same delayed rows as the two-circle derivation above, with sign $(-1)^j$ and zero height difference. A 45-decimal interval calculation includes the radial and tangential equations and every delay equation in a single vector map. It places their Krawczyk image strictly inside each reported center plus or minus $2\times10^{-10}$ in every unknown. The maximum infinity-norm contraction bound is below $10^{-6}$ across the seven cases. The application encloses a unique zero in each box.

For the perturbation calculation, write $\mathbf r=\mathbf x-\mathbf X$, $d=\|\mathbf r\|$, $\mathbf n=\mathbf r/d$, $D=1-\mathbf n\cdot\mathbf V$, $G=I+\mathbf V\mathbf n^\top/D$, and $f=\sigma/(1+d^2)^{3/2}$. A perturbation of the instantaneous receiver position and the source position and velocity at fixed emission time gives

$$
\delta\mathbf a=H(\delta\mathbf x-\delta\mathbf X)+W\delta\mathbf V,
\qquad W=\frac{f}{D^2}\mathbf r\mathbf n^\top,
$$

$$
H=\frac fD\left(I-\frac{3\mathbf r\mathbf r^\top}{1+d^2}\right)G+
\frac{f}{D^2}\mathbf r\left[\frac{\mathbf V^\top(I-\mathbf n\mathbf n^\top)G}{d}
  -\frac{(\mathbf n\cdot\mathbf A)\mathbf n^\top}{D}\right],
$$

where $\mathbf A$ is source acceleration at emission. These expressions follow by differentiating the causal root, the normal and the transmitter Jacobian. For the common co-rotating radial/tangential perturbation $e^{\lambda t}\mathbf v$, put $J(x,y)=(-y,x)$ and $L_\lambda=\lambda I+\omega J$. The two-dimensional characteristic matrix is

$$
 M(\lambda)=L_\lambda^2-\sum_jH_j
 +\sum_j e^{-\lambda\tau_j}\left[H_jQ_j-W_jQ_jL_\lambda\right],
$$

with $Q_j$ the rotation through the source's retarded azimuth relative to the receiver. Interval evaluations over the *enclosed balance* give opposite determinant signs at the endpoints of each listed growth interval. A continuous real determinant has a zero between them. At least one entry of the tangential column excludes zero over the entire interval, so its null vector has a nonzero radial component. Changing the sign enclosure, showing a nonpositive-delay root entered the calculation or finding an omitted first-variation term would invalidate the corresponding certificate.

**Measured nonlinear departure.** A free three-dimensional release of the hexagon from a differentiable history perturbation of magnitude $10^{-5}R$ reaches a one-percent sphere-radius departure at $T=15.824519$ and $15.824526$ on the two finest steps, shorter than the nominal period $16.779129$. One-percent distortion of a labeled intermember distance occurs at $T=14.312485$ and $14.312489$. Numerical departure of the nominally unperturbed history moves substantially later under refinement, as expected when truncation seeds an unstable mode. This independent release measures finite departure within the simple-root chart. The exact equilibrium and its instability follow from the separate interval calculation.

## Rigid motion at several latitudes

**Measured.** A search over 95 regular one-ring, paired-rim and polar families with 14 starts each, followed by 112 three- and four-rim families with 64 starts each, found 48 distinct fitted rotating configurations with at least one fixed sphere, oblate spheroid or proper circular torus interpretation in the multi-rim release screen. The counts use the geometry and de-duplication filters in the scripts and do not exhaust the continuous configurations. The search fitted every independent radial, tangential and axial acceleration. A separate all-member Cartesian evaluation with bracketed scalar roots checked the fitted balances. These multi-rim fits have numerical balance checks. [One- and two-rim search](../../../../../scripts/braid-program/smooth_surface_flight_20261123/search.py) [Multi-rim search](../../../../../scripts/braid-program/smooth_surface_flight_20261123/multiring.py) [Independent acceleration and free releases](../../../../../scripts/braid-program/smooth_surface_flight_20261123/multirelease.py)

A neutral twelve-member fit rotates on a torus with major radius $0.9933472683$ and tube radius $0.5070318020$. Four axial latitudes occupy two distinct cylindrical radii. Its independently calculated full-vector relative acceleration residual is $7.0\times10^{-15}$. Smooth, unsymmetrized $10^{-5}$-scale preparation errors produce one percent of tube-radius departure at $T=9.691348$ and $9.691359$ on successive meshes, before the $13.41940$ rotation period. A different neutral twelve-member fit on an oblate spheroid of equatorial and polar radii $(1.9642364557,0.5609955491)$ crossed one percent of the normalized ellipsoidal level at $T=12.8920492$ and $12.8920489$, versus a $26.28937$ rotation period. The oblate metric is $|\sqrt{\rho^2/a^2+z^2/b^2}-1|$. The torus metric is the true distance to the surface divided by tube radius.

Across 53 surface identifications of the 48 configurations, one sample per configuration crossed one percent on all 20 spheres, all six oblate spheroids and 26 of 27 tori within the simple-root chart. One 48-member torus kept its tube miss below $0.59\%$ until the subwake guard after $0.524$ turns, by which time a fixed-reference intermember distance had changed by $16.1\%$ of the declared length scale. A separate history in a calculated modal direction eventually crossed one percent on that torus. Contamination by faster perturbations prevented quantitative attribution of that escape to the slow mode. [Linearized multi-rim sectors and mode releases](../../../../../scripts/braid-program/smooth_surface_flight_20261123/multimodes.py)

## Nonrigid periodic motion

**Measured.** Six repeating, strongly nonrigid candidate motions survive independent full-vector acceleration evaluation and direct unconstrained release. Their meridian excursions remain localized on a twelve- or sixteen-member assembly. The calculations also identify consistently growing perturbations for all six.

For $m$ azimuthal locations with $m=6$ or $8$, define $e_j=(\cos(2\pi j/m),\sin(2\pi j/m),0)$. At each location place two opposite members with phase difference $\pi$. For $s\in\{0,1\}$ the fitted paths are

$$
X_{js}(t)=e_j\,u(\omega t+\pi s)+(-1)^j e_z\,v(\omega t+\pi s),\qquad
q_{js}=\eta^j(-1)^s,\quad\eta\in\{-1,1\}.
$$

Reflection in a member's meridian plane pairs the off-plane rows. Frequency, both meridian waveform components, their means and their higher harmonics were varied together against the radial and vertical acceleration residuals. The numerical procedure ran 1,920 low-order starts, selected 23 distinct candidates and continued the strongest to Fourier degree 96. Pairwise distances vary around the cycle. Each listed meridian curve winds once about its own local centre and zero times around the centre of its fitted standard torus tube. A near-fit to a named surface can therefore conceal motion comparable to the entire local excursion. [Collocation kernel](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo.cpp) [Fit and harmonic continuation](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_refine.py)

| Candidate | Members | Period | Independent relative RMS acceleration residual | Measured growing exponent, real part | Turns to 1% intrinsic distortion, mode history | Turns to 1%, generic history |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 12 | 4.33042 | $5.32\times10^{-14}$ | 0.062710 | 28.49 | 29.81 |
| 4 | 12 | 4.30447 | $4.79\times10^{-12}$ | 0.062522 | 25.16 | 29.99 |
| 13 | 16 | 5.06380 | $9.62\times10^{-15}$ | 0.247329 | 5.52 | 6.23 |
| 14 | 16 | 4.53519 | $2.96\times10^{-14}$ | 0.184888 | 9.01 | 9.97 |
| 15 | 16 | 4.35409 | $7.71\times10^{-13}$ | 0.081312 | 18.50 | 24.00 |
| 19 | 16 | 4.28020 | $2.96\times10^{-11}$ | 0.038211 | 41.46 | 56.46 |

The independent audit resummed every ordered member pair at 49 staggered phases using polynomial Horner evaluation and independent per-row bisection. The relative RMS normalizer is the RMS required Cartesian acceleration. In separate releases, an exactly prepared nominal history tracked candidate 13 through eight periods to within $3\times10^{-8}$ of its local radial first-harmonic amplitude. This is numerical periodic-orbit evidence. A rigorous periodic-orbit inclusion, of the kind available above for rigid rotations, remains open. [Independent all-member audit and free release](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_free.py)

The Floquet calculation used state-dependent delay variations, including both the source position and velocity variations, and allowed all Cartesian perturbation components. It retained independent endpoint waveforms in each discrete azimuthal sector. Growing roots were refined through temporal basis degree 12 and 127 phase nodes. The matched perturbation has initial magnitude $10^{-5}$ times the candidate's first radial harmonic. After the preparation history flushed, the unrestricted nonlinear integrator tracked the predicted small growing amplitude with maximum relative error $2.2\times10^{-5}$ to $1.7\times10^{-4}$ across the six candidates in the predeclared amplitude window. At candidate 19 the oscillatory first crossing occurred at 40.96 and 41.46 periods on successively refined meshes. The intrinsic-distortion lower bound compares each labeled pair distance against its range over *all* nominal phases, enlarging that range by an analytic global speed bound between samples. A discrepancy of one percent means one percent of the local first radial harmonic. This criterion excludes a common phase shift, translation or rigid rotation as an explanation for the measured shape change. [Floquet operator](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_floquet.py) [Independent matched free releases](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_mode_release.py)

Candidate 3 keeps its nominal sampled paths within $0.354\%$ of a fitted sphere and $0.182\%$ of a fitted oblate level. Candidate 19 keeps nominal paths within $0.03156\%$ of a torus of major radius $7.11675$ and tube radius $3.32261$. The same torus miss is $0.291$ times the entire first-harmonic radial amplitude. A generic perturbed history stayed within $0.03266\%$ of that tube radius for 70 periods while an intermember distance exceeded its entire nominal range by more than $7\%$ of the local amplitude. These measurements distinguish local assembly stability from persistence near a much larger geometric surface.

A second free Cartesian release instrument continued through partner delays shorter than an integration stage. It interpolates the provisional stage's own position and velocity and checks a quadratic Bézier speed bound on that dense segment. Controls included an exact stationary triple with within-stage receptions, a moving pair converging to a separate fine disjoint-delay integration, and an exactly coincident subwake pair with no strictly past root. From the generic $10^{-5}$ preparation, candidates 4 and 19 reached one percent of the fitted torus tube radius after $47.76$ and $104.40$ full periods. At candidate 19, two step sizes gave endpoints $104.40177$ and $104.40171$ periods. A $10^{-6}$ preparation extended this to $118.22$ periods. Every future degree of freedom remained free. [Within-stage free integrator](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_overlap.cpp) [Controls and residence measurements](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_overlap.py)

### Full torus-tube windings

A [two-member Villarceau release](smooth-villarceau-windings-2026-11-23.md) winds about both the major and tube circles of a fixed ring torus. Its first one-percent departure scales inversely with torus size at fixed aspect ratio. The finest free run at major radius $10^{-8}$ reached approximately 111,980 periods.

An earlier six-member prescribed-path screen used 40 inclined sphere, oblate and torus configurations with 14 starts each. The smallest held-out full-vector relative RMS residuals were $0.357$ on the sphere, $0.746$ on the oblate spheroid, and $0.194$ on the torus under its nondegeneracy and pair-distance-variation filters. Free release of the selected cases left the corresponding one-percent bands within a period. A follow-up 1,232-start search specifically bounded mean meridian height in units of local radial amplitude so that a waveform could wind about an actual ring-torus tube. Six retained fits had a nonzero geometric winding, with the best low-order projected peak residual $0.00225$ and best held-out RMS $0.00418$. None reached the $2\times10^{-6}$ projected residual threshold for harmonic continuation. These finite screens leave other windings and motions open. [Fixed-path screen](../../../../../scripts/braid-program/smooth_surface_flight_20261123/nonrigid.py) [Winding-targeted collocation](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_winding.py)

Preparing three widely separated opposite pairs to trace actual meridian circles on a very thin fixed torus gives a different long transient. With major radius 40 and tube radius $0.001$, the first one-, ten- and twenty-five-percent tube departures occur after approximately $2.24$, $20.27$ and $44.46$ meridian revolutions. A matched isolated pair gives $2.24$, $20.39$ and $45.07$ revolutions. At tube radius $0.003$, major radius $15.4764$ and selected phases, three pairs reached ten-percent departure after $8.744$ turns versus $6.953$ for the matched isolated pair. Thus finite cross-pair reception can extend residence here. Long duration by itself is also available through small, nearly isolated excursions and does not establish stability. [Free tube releases](../../../../../scripts/braid-program/smooth_surface_flight_20261123/pathrelease.py) [Coupled and isolated comparison](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_scan.py)

Runtime receipts, parameter records, certificates and trajectories for this investigation are under the local surface-run directory (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/`). Repeating a result with shorter history, a clipped root search, added surface acceleration or a different kernel changes the mathematical question.

## Precessing patterns and latitude waves

A rigid pattern on the fixed sphere can vary every member's latitude through two rotations, $X_i(t)=R R_z(kt/R)R_y(\beta)R_z(lt/R)e_i$, while preserving all pair distances. The finite search considered 54 single-ring and two-ring families, 864 starts, both signs of the relative spin, and lower bounds of 0.22 radians on tilt and 0.11 on the smaller rotation fraction. Its smallest all-member held-out relative RMS field error was $0.02663$ for a hexagon, at the minimum tilt and precession fraction. A separate relative-periodic search varied both the latitude and rotating-frame azimuth using Fourier coefficients, with 1,281 starts across 183 reflected-ring families on fixed spheres, oblate spheroids and ring tori. Eleven fits passed the first screening criteria for third-harmonic continuation. The best held-out full Cartesian relative RMS field errors after continuation were $0.08051$, $0.06287$ and $0.07770$ respectively. These finite tests gave no additional balanced nonrigid surface path. [Precessing rotations](../../../../../scripts/braid-program/smooth_surface_flight_20261123/precess_sphere.py) [Latitude and azimuth waves](../../../../../scripts/braid-program/smooth_surface_flight_20261123/polar_path.py)


## Exact nonrigid meridian orbits and small-population equilibria

Six of the previously fitted meridian histories are now proved periodic solutions of the unconstrained full-vector equations, comprising two 12-member and four 16-member assemblies. Each has a certified positive Floquet exponent even when perturbations remain in the meridian planes. Case 19 stays within $0.031597\%$ of its fitted ring torus for all time on the exact history. Four enclosed phases rule out every exact circular ring torus, sphere or ellipsoid for each orbit, under arbitrary center and axis choices. A smooth torus determined by the solution's star-shaped sections contains all paths exactly. [Proof and certificates](smooth-meridian-periodic-assemblies-2026-11-23.md)

All stationary configurations of four distinct members are now classified in this variant. The only one is an equilateral same-sign triangle around the opposite center. Its full delayed spectrum has ten real growing dimensions. Among five distinct members that span three dimensions, the only equilibrium is the regular same-sign tetrahedron around its opposite center, with fifteen growing dimensions. The five-member planar and collinear cases lie outside the latter classification. [Classification, exact elimination and characteristic counts](smooth-four-and-spatial-five-static-2026-11-23.md)


## Longer residence after population continuation

The 32-member configuration in the figure has 16 paired sites on two reflected rings. Its nominal maximum torus deviation is about $0.0040021\%$ of the fitted tube radius. After a full three-dimensional perturbation of $10^{-5}$ times the first radial harmonic, two integration meshes put the first one-percent tube departure at 216.40911 and 216.41072 turns. Changing the perturbation direction on the finer mesh gave 223.26927 turns. Reducing its amplitude to $10^{-6}$ with the original direction gave 243.80973 turns. The first radial harmonic is $0.00074926$, so one percent of the fitted tube radius is approximately 78 local amplitudes. Waveform fidelity is a stricter criterion than this surface-band residence. [Unrestricted release instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_population_stability.py)

![Free paired trajectories and the eventual departure from a fixed ring torus](../../../../../content/assets/images/codex-generated/smooth-reception-32-member-torus-release.png)

Periodic existence and uniform tube tolerances have since been certified for the 32- and 48-member orbits. The latter stays within $0.0017390\%$ of its fitted fixed ring torus in the exact unperturbed motion. An eight-member standard-torus preparation made over 1,100 actual paired revolutions before leaving its one-percent tube band. [Population continuation, other-site balance and fixed-surface controls](smooth-surface-population-and-traveling-phase-2026-11-23.md)
