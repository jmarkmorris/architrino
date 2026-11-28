# Four stationary members form two permanently breathing pairs

**Computer-assisted result.** Prepare the four stationary sites $(-17/8,-1/8,1/8,17/8)$ with polarities $(+,-,-,+)$ for every $s\le0$, and release them at time zero. Under the [smooth short-range sharp-reception variation](../../equation-variants/smooth-short-range/definition.md), in units $c_f=K=\ell=1$, a reflection-symmetric integral trajectory separates into two pairs moving in opposite directions. Both gaps remain positive and bounded, and both continue to oscillate. The acceleration is the same root sum for self and partner. The prescribed history ends at release. The [independent numerical trajectories and later entrance theorem](stationary-four-two-breathers-2026-11-23.md) provide an additional comparison.

## Ordinary reception and the event sequence

Write $O=x_0$ for the initially left outer member and $I=x_2$ for the initially right inner member. Their reflected partners have coordinates $-I=x_1$ and $-O=x_3$. Both $O$ and $I$ increase from release through the finite prefix. For a base member $B\in\{O,I\}$, put $w_B=B-t$ and $H_B=B+t$. The forward clock $w_B$ decreases before $B'=1$ and increases afterward. The clock $H_B$ increases throughout. Each direction in the following table names the normal of the sharp arrival at its receiver. All ages are strictly positive in an ordinary open interval.

| Receiver and source | Root census |
| --- | --- |
| $I$ or $O$ from itself | Empty before that member's birth. One positive-normal root on its old decreasing $w$ branch after birth. The same-time root is excluded. |
| $I$ from $-I$ | One positive-normal root on the increasing $H_I$ clock. |
| $I$ from $O$ | One positive-normal root on the old $w_O$ branch. The same-direction partner stays behind $I$. |
| $I$ from $-O$, and $O$ from $-I$ | Before $I=-O$, one negative-normal root on the opposite member's old $w$ branch. At contact two additional rows appear, a negative-normal root on its increasing $w$ branch and a positive-normal root on its increasing $H$ branch. The two negative-normal roots disappear together when the receiver's $H$ reaches the negative of the transmitter's minimum $w$. The positive-normal root continues. |
| $O$ from $-O$ | The same three stages occur at $O=0$ and its subsequent partner fold. Their polarity product is positive. |
| $O$ from $I$ | One negative-normal root on $H_I$ throughout. When $w_O$ rises through $\min w_I$, two additional positive-normal roots appear, one on either side of the minimum. Both continue. |

For example, a negative-normal ray from the reflected source $-I$ into $O$ requires $w_I(s)=-H_O(t)$. Its early and young roots coalesce when this level reaches $w_I(b_I)$. The opposite positive-normal ray requires $H_I(s)=-w_O(t)$. After contact its source moves backward from the common event because $w_O$ increases. Such roots therefore sample the precontact portion of the transmitter whenever the decreasing target meets the upper edge of a stored source arc. In contrast, the forward-normal rays from $I$ to the same-direction receiver $O$ satisfy $w_I(s)=w_O(t)$. Their pair is created as this level increases away from $\min w_I$. At a genuine late source encounter $w_O(t)<w_I(t)$ ensures that its young emission precedes reception. The same-direction ordering is verified on whole interval slabs and $I+O$ increases through its unique zero. Reflection gives the census for the other two receivers.

The [outward interval instrument](../../../../../scripts/collinear-research/smooth-reception-quartet-enclosure.cpp) gives these enclosures with divisor 262144. Each time applies simultaneously to a reflected pair of events except the single outer–outer coincidence.

| Event | Time |
| --- | --- |
| Inner self births | $[2.4025429492,2.4025429505]$ |
| Outer self births | $[2.4532456049,2.4532456082]$ |
| Adjacent opposite-polarity coincidences | $[2.4640321314,2.4640321531]$ |
| Negative-normal arrivals from the reflected outer member coalesce at $I$ | $[2.4641051998,2.4641052314]$ |
| Negative-normal arrivals from the reflected inner member coalesce at $O$ | $[2.4665259719,2.4665260143]$ |
| Outer members cross the midpoint | $[3.2334893,3.2335709]$ |
| Two arrivals from the opposite outer member coalesce | $[3.3753456,3.3754628]$ |
| Two forward-normal arrivals from the inner member appear at $O$ | $[5.5384165,5.5393490]$ |

## Interval equations through births and folds

The regular prebirth integration encloses the positions and velocities of the two independent members. Each partner row is evaluated by inverting its monotone source clock on every emitter slab whose clock range can meet the receiver level. Each ordinary step checks a Picard tube. A second-order velocity enclosure uses the acceleration derivative and a third-order position enclosure uses that same derivative. A comparison continuation of the subwake equation after a birth is used to locate the next event only where each actual receiver samples true prebirth emissions. The birth charts independently check the emitter-time limit for those old branches.

At an increasing-speed birth $b$ use $q=b-s$, $J=1-v(b-q)$, $\tau=t-b$, $\gamma=w(t)-w(b)$ and $P=v(t)-1$. The source-clock equations are
$$
\gamma'=J,\qquad \tau'=J/P,\qquad (P^2)'=2f(q+\tau)+2J A_{\rm partner},\qquad f(z)=z(1+z^2)^{-3/2}.
$$
The [increasing-speed birth theorem](smooth-reception-delay-analysis-2026-11-23.md) provides the local integral continuation. Each launch encloses its limits in a checked inward rectangle for $\tau/q$ and $P/q$, then iterates the integrated identities inside the rectangle. The mesh shrinks toward the origin of the emission coordinate. At finite coincidence the selected root equation excludes the same-time partner term. Each newly appearing near-contact arrival has $f(0)=0$ in the limit and introduces no impulse. All subwake approach rows from the opposing member sample a strictly prebirth emitter. The postbirth arcs determine the coincidence by a two-sided sign bracket and interval Newton contraction.

For an opposite-traveling source fold, let $q$ parameterize the transmitter's own two branches with emission times $s_e=b-q$ and $s_y=b+\tau(q)$. The receiver state obeys $H_{\rm rec}=-w_{\rm src}(b-q)$. The transmitter's two positive Jacobian magnitudes are $J(q)$ and $P(q)$ and $ds_y/dq=J/P$. Set $z=-q$ and let $\epsilon$ be the signed acceleration coefficient of either coalescing ray, including its normal. With $v$ the receiver velocity and $R$ its sum of regular physical acceleration rows,
$$
\frac{dt}{dz}=\frac{J}{1+v},\qquad
\frac{dv}{dz}=\frac{JR+\epsilon[f(t-s_e)+(J/P)f(t-s_y)]}{1+v}.
$$
The birth bounds control $J/P$ at zero. This finite integral equation reaches the singular reception with continuous velocity, including when two births produce a partner fold only about $0.000073$ after contact. Both roots are absent on the ordinary outgoing side. A folded transmitter can possess an unbounded acceleration at an emission sampled later. The instrument preserves its bounded, continuous velocity and uses a first-order integral enclosure on the affected cells.

For the final, same-direction partner fold, $w_O=w_I(b_I-q)$ increases and the two new positive-normal arrival coefficients are negative. With $P_O=v_O-1$ the regularized equations on the outgoing side are
$$
\frac{dt}{dq}=\frac{J}{P_O},\qquad
\frac{d(P_O^2)}{dq}=2\left[JR-f(t-s_e)-(J/P)f(t-s_y)\right].
$$
Between exceptional events $w$ itself serves as the independent coordinate, with $dt/dw=1/P$ and $d(P^2)/dw=2A$. For the same-direction group the smallest verified separation across the postcontact time bins through 13 exceeds $1.64$ on the finest mesh; before $O=0$ the signs also ensure $I>O$. The two independent geometrical and clock formulations agree on the event order. The strictly past double roots at their single event times are outside the ordinary equation. The interval equations implement a locally integrable continuation through them.

## The entrance at time 13

Write $L=I$, $B=O$, $D=L-B$, $p=\dot D$, $u=\dot L$ and $J_{\rm ex}=p^2/2+V_u(D)-V_{\min}(u)$, where $V_u$ is the [two-arrival potential](smooth-reception-flight-2026-11-23.md). Here $J_{\rm ex}$ denotes the excitation above the potential minimum. The finest outward run encloses the following quantities at 13.

| Quantity | Enclosure |
| --- | --- |
| $L$ | $[19.9481991,19.9482955]$ |
| $B$ | $[18.0434733,18.0663143]$ |
| $D$ | $[1.8818848,1.9048221]$ |
| $p$ | $[0.1123168,0.1260313]$ |
| $u$ | $[1.7945742,1.7945853]$ |
| $J_{\rm ex}$ | $[0.01102519,0.01350098]$ |

To reproduce the energy bound, put $a=u-1$, $b=u+1$, $A=a^{2/3}$, $C=b^{2/3}$. The minimum is at $D_*=\sqrt{AC(A+C)}$ with $V_{\min}=(A-C)/\sqrt{A^2+AC+C^2}$. The interval $D$ at 13 is below $D_*$. The potential decreases with $D$ there and increases with $u$, so its minimum and maximum on each rectangle are bounded at opposite endpoints. Cube roots are enclosed by verifying the cubed interval endpoints.

Across $[0,8]$ all source fronts satisfy $x_i(s)-s<3.5$ and $x_i(s)+s>-3.5$. In the two base coordinates the largest possible $w$ is at release or the time-8 endpoint, and $H$ increases. At 8, $w_I<2.971$ and $w_O<1.039$. From 8 onward the right pair is ordered $L>B>0$ and both speeds exceed one. The leader has $w_I(10.5)>4.960$, and $1.79457<u<1.79532$ throughout $[10.5,13]$. At 13 the trailer's forward coordinate exceeds 5.04. The [twenty-row outgoing census](stationary-four-two-breathers-2026-11-23.md#a-sufficient-finite-history-entrance) therefore applies, with an ancient-only leader buffer starting at 10.5. Each pair member receives four stationary-past rows. Each trailer also receives two recent rows from its own leader. The other pair recedes in the opposite direction.

## The all-time bound from the verified entrance

Bootstrap $1.78<u<1.81$, $1<D<4.4$ and $|p|<0.25$. These give trailer speed greater than one and preserve the complete census. At $T=13$ use the broader strict endpoint inequalities $L(T)>19.9$, $D(T)<1.95$, $1.79<u(T)<1.80$ and $0.007<J_{\rm ex}(T)<0.020$, all satisfied even at divisor 65536. At $T+h$ the age of either recent leader emission is at most $\min(4.4,1.95+0.25h)/0.78$. Indeed, integrating the leader's minimum forward excess speed from the hypothesized earlier endpoint already spans the present gap. The earliest resulting source time is at least 10.5. This justifies using the verified pre-entrance buffer on both rays.

Each signed quartet of stationary-source accelerations has magnitude at most $27/(x-17/8)^4$ at rightward position $x$, by its vanishing total polarity and first spatial moment and the [stationary quartet second-difference bound](stationary-four-two-breathers-2026-11-23.md#cancellation-from-the-four-stationary-source-sites). After $T+h$ the leader's least distance from the closest stationary site is $19.9-17/8+1.78h$. For the trailer use $19.9-4.4-17/8+1.78h$. During either recent ray's flight the leader's distance from that site is at least
$$
19.9-\frac{17}{8}-1.81\frac{1.95}{0.78}
+\left(1.78-1.81\frac{0.25}{0.78}\right)h.
$$
The constant is $13.25$ and the slope exceeds $1.1998$. The [two-ray replacement estimate](stationary-triple-capture-2026-11-23.md#an-earlier-entrance-with-larger-admissible-errors) has summed coefficient below $1.39013$ on the speed interval $[1.78,1.81]$. Integrating $27/(c+dh)^4$ gives $9/(dc^3)$. The leader and trailer ancient impulses are below $0.00090032$ and $0.00211321$. The two recent rays differ in total integrated acceleration from the frozen-leader expression by less than $0.00448244$. Each of the two positive speed derivatives $\partial_u V_u(D)$ and $V_{\min}'(u)$ is less than $0.385/(u-1)$. In particular their difference in absolute value is below one. Consequently
$$
|J_{\rm ex}(T+h)-J_{\rm ex}(T)|<0.00277430,\qquad
|u(T+h)-u(T)|<0.00090032 .
$$
The barrier $V_u(D)-V_{\min}(u)$ exceeds $0.11596$ at $D=1$ and $0.08232$ at $D=4.4$ throughout this speed range. The energy bound gives $|p|<0.214$ and $0.00422<J_{\rm ex}<0.02278$, so all bootstrap inequalities improve strictly. The absolute-integral bounds give limits for both $u$ and $J_{\rm ex}$. The finest entrance bounds place $J_{\rm ex}(\infty)$ in $(0.0082508,0.0162753)$. At this strictly positive excitation every time-translation limit lies on a regular nonconstant bound orbit of the autonomous two-arrival potential. Both turning gaps recur indefinitely, by the same compactness and continuous-dependence argument as for the [two-member tail](smooth-capture-tail-2026-11-23.md). The reflection-symmetric example proves permanent double binding from one neutral stationary preparation. The independent-site calculation below also covers an explicit open set of nonsymmetric collinear preparations. The [spatial finite-history argument](stationary-four-spatial-prefix-2026-11-23.md) treats small independent Cartesian perturbations of all sites and incoming velocities.

## Four independently movable stationary sites

**Computer-assisted open region.** Each initial site may move independently by up to $\varepsilon=2^{-26}$ along the line. All four velocities remain zero before release. The positions need neither mirror symmetry nor a fixed midpoint. Both resulting pairs satisfy the same permanent binding conclusion. This width, approximately $1.49\times10^{-8}$ per site in each direction, is a sufficient enclosure. Its small size gives no estimate of the physical basin boundary.

For this calculation the outer interval path encloses both $x_0$ and $-x_3$, while the inner interval path encloses both $x_2$ and $-x_1$. They are four independently evolving oriented histories. The two classes bound the ranges of their clocks and accelerations. A call that uses the same interval class as transmitter and receiver ranges over both members when the actual physical labels differ. Reflection reverses the normal and position for a leftward member, so the directed row formulas in the table apply to each label separately. The initial control checks all four signed launch accelerations for an asymmetric selection of stationary sites inside deliberately wider class intervals.

The two adjacent contact times can now differ. Each lies in the common interval Newton bracket for $X_{\rm outer}+X_{\rm inner}=0$ using their corresponding source and receiver arcs. Each newborn chart retains its own emitter-clock coordinate at its own contact. Similar enclosures cover the two first-coalescence times in each reflected event class. Splitting the chronological ordering of events on distinct members adds no arrivals. Their active postcontact opposite-normal sources move backward into the precontact arcs, and every incident source inversion is bounded on its own member's arc. The same-direction ordering is verified on all time bins for the two classes. In particular the interval method never requires equality of the two directions' event times or assumes equal leader speeds.

At the outer–outer encounter the common coordinate in the original frame need not vanish. The algorithm continues the regular incoming equations as comparison arcs until each encloses time 3.26, then brackets the actual zero of $x_0+x_3^{\rm oriented}$ with both outer histories independently ranged. It encloses each member's clock and velocity over that contact-time bracket and locates the appropriate early emission from the opposite outer history. The laboratory coincidence follows from $x_3^{\rm oriented}=-x_3$. Only the incoming segment through actual coincidence is required from this regular comparison. The causal endpoint of the backward-moving young source is its own corresponding contact. The proven postcontact arcs cover the actual continuation.

The stationary ancient rows for the perturbed sites still have total polarity zero. A displacement of at most $\varepsilon$ changes one signed contribution by at most $2\varepsilon/(x-17/8-\varepsilon)^3$, because $|f'(r)|\le2/r^3$. Comparing the sum with the symmetric reference therefore bounds its magnitude by
$$
\frac{27}{(x-17/8-\varepsilon)^4}+\frac{8\varepsilon}{(x-17/8-\varepsilon)^3}.
$$
This estimate applies separately to either outward orientation. The integrated majorant at distance $c+dh$ becomes $9/(dc^3)+4\varepsilon/(dc^2)$. At divisor 131072 the entire four-site box has $D(13)\in[1.8453719,1.9454176]$, $p(13)\in[0.0923263,0.1535430]$ and $J_{\rm ex}(13)\in[0.00765049,0.01887588]$ for each pair. All source-clearance, speed and order tests pass, and the excitation drift is below $0.00277430$. The indexed receipt is axial/quartet-sites-131072-26.log. The exact and perturbed checks use the same source and mathematical continuation.

For the central symmetric start the limiting speed can be enclosed directly from the old leader integral. Write $\phi(x)=(1+x^2)^{-1/2}$ and $A=17/8$, $b=1/8$. Then
$$
u_\infty^2=u(13)^2+2[-\phi(L-A)-\phi(L+A)+\phi(L-b)+\phi(L+b)]_{t=13}.
$$
A separate 128-bit Arb evaluation on the finest central interval gives $1.79393966<u_\infty<1.79395125$. The sign and normalization follow from differentiating the signed quartet potential and its vanishing limit at infinite distance.

## A sharper limiting orbit for the central preparation

The [independent Arb calculation](../../../../../scripts/collinear-research/smooth-reception-quartet-limit.py) bounds the nominal orbit for use in a transverse stability calculation. At the final partner-fold creation, partition the already enclosed receiver time and speed into eight closed intervals each. Advance each of the 64 fully covering rectangles to 13 using the complete precomputed source histories. The union gives $0.01208472<J_{\rm ex}(13)<0.01233259$. The exact old-leader integral with endpoint evaluation of its monotone potential gives $1.7939399387<u_\infty<1.7939509675$.

Let $S(x)=f(x-A)+f(x+A)-f(x-b)-f(x+b)$ for the symmetric preparation. On the range of interest $S(x)>0$ and $S'(x)<0$. These follow from the signed double integral of $f''$ above, since $f''>0$ and $f'''=(-24x^4+72x^2-9)/(1+x^2)^{9/2}<0$ throughout the source-distance interval. The leader obeys $u'=-S(L)$; the trailer's ancient contribution is $+S(B)$. The previous confinement and excitation bound sharpen the allowed gap to $1.65<D<2.95$ and $|p|<0.17383$ on this central history.

For either recent ray let $d$ be its age, $a_t=u(t)-n$, $a_s=u(t-d)-n$, and $F=f(d)/a_s$. The exact frozen response is $F_0=f(D/a_t)/a_t$. Write $\Delta u=u(t-d)-u(t)>0$ and $M=\int_{t-d}^t[u(z)-u(t)]\,dz$. Integrating the leader speed over the flight and applying the mean value theorem gives
$$
F-F_0=-\Delta u\left[\frac{f(d)}{a_sa_t}+\frac{d\, f'(\xi)}{a_t^2}\frac{M}{d\,\Delta u}\right],
\qquad d\le\xi\le d a_s/a_t.
$$
Since $S(L)$ decreases during the flight, the time-weighted mean $M/(d\,\Delta u)$ is between zero and one half. This follows by pairing points equidistant from the midpoint in $M=\int_{t-d}^t[z-(t-d)]\,S(L(z))\,dz$. The Arb instrument subdivides each permitted age range into 256 closed cells and checks the positive sign of the bracket on every cell. The two corrections to the individual row magnitudes are thus both nonpositive, and their difference is bounded by the larger individual magnitude. Multiplying the bracket by $d$ gives upper bounds $0.56922$ and $0.04667$ on the two rays. For $\lambda=1-|p|_{\max}/(u_\infty-1)$ the earliest emission is later than $10.5+\lambda(t-13)$; integrating its decreasing acceleration gives a total historical-acceleration bound $[u(10.5)-u_\infty]/\lambda<0.001763$. The recent-ray contribution to the total excitation change is smaller than $0.00017434$.

The old relative contribution is $-\int_{13}^\infty p[S(L)+S(B)]\,dt$. For either $S$ factor, integration by parts against $D-D(13)$ removes the endpoint because $S\to0$. Its sign-weighted total is sandwiched using the allowed gap and the initial $S$ value. Intersect this estimate with the absolute impulse bound. For the leader the latter is $u(13)-u_\infty$. For the trailer it is bounded by its total old potential at time 13 divided by its minimum forward speed. This puts the old contribution in $[-0.00027731,0.00010914]$. The remaining speed term in the energy derivative has magnitude below $0.00006249$ using the explicit $\partial_u V(D)-V_{\min}'(u)$ on the certified gap. Together these bounds yield
$$
0.0115706009<J_{\rm ex}(\infty)<0.0126785304.
$$
This refinement applies to the central symmetric preparation. The preceding independent-site box retains its own broader excitation bound.

## Checks and reproduction

Exact controls precede the target runs. They cover two static launch accelerations and jerks, all three oriented inversions of an affine superwake source, both signs of a split-quadratic partner fold through its vertex, and the outward cube-root primitive. The full directed calculation passes at divisors 65536, 131072 and 262144. The [spatial panel evolution](../../../../../scripts/collinear-research/smooth-spatial-formation.cpp) and the separately authored [signed-clock impulse evolution](../../../../../scripts/collinear-research/smooth-resting-ensemble-clocks.cpp) independently locate the corresponding trajectories and events. Agreement between interval meshes alone checks sensitivity. Dropping any directed arrival, invalidating a limiting event chart, or failing the certified entrance or strict bootstrap inequalities would overturn the result.

```sh
source=scripts/collinear-research/smooth-reception-quartet-enclosure.cpp
probe=.tmp/smooth-reception-flight-2026-11-23/axial/quartet
mkdir -p .tmp/smooth-reception-flight-2026-11-23/axial
clang++ -O3 -std=c++17 -ffp-contract=off "$source" -o "$probe"
"$probe" --controls
"$probe" 65536 13
"$probe" 131072 13
"$probe" 262144 13
"$probe" 131072 13 26
"$probe" 262144 13 0 8
```

The Arb input is axial/quartet-certified-262144.log together with axial/quartet-refine-262144-0-8.log. Run the Python instrument with --controls first, then --receipt and --focus with those two paths. Its JSON output is axial/quartet-limit-64.json. The full local receipts are axial/quartet-certified-65536.log, axial/quartet-certified-131072.log and axial/quartet-certified-262144.log under .local-data/smooth-reception-flight-2026-11-23.
