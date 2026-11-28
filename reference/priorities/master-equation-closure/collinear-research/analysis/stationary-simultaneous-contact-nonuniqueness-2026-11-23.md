# A stationary mirror release reaches a contact with four continuations

**Computer-assisted existence theorem.** For the [smooth spatial response at sharp reception times](../../equation-variants/smooth-short-range/definition.md), some opposite-polarity pair prepared at rest at positions $-A$ and $A$ reaches coincidence exactly when both members first attain wake speed. The isolated simultaneous event admits at least four continuations with continuous positions, absolutely continuous velocities, the prescribed strictly past row sum almost everywhere, and zero impulse. Each member can cross below or above wake speed. Two continuations preserve reflection symmetry and two break it. All four satisfy the same initial history and the same universal spatial response, including on self hits.

The proof uses $c_f=K=\ell=1$ and $f(d)=d/(1+d^2)^{3/2}$. It establishes existence of a tuned half-gap in an interval. Uniqueness of the initial half-gap, its exact decimal value, and its prevalence in other history classes are separate questions.

## Reaching a simultaneous event

Before the first coincidence or wake event, let $r>0$ denote the right member's position. Its velocity starts at zero and decreases strictly. Only one partner root exists. Its source $s$ and the receiver time $T$ satisfy
$$
T-r(T)=s+r(s),\qquad d=T-s=r(T)+r(s),\qquad
r''(T)=-\frac{f(d)}{1+r'(s)} .
$$
In this sector the partner and receiver clocks are strictly monotone and there are no self roots. The strictly decreasing velocity develops a negative magnitude bounded away from zero after any fixed positive elapsed time. Therefore either the speed reaches one with positive separation, the gap closes below speed one, or both limits occur at the same finite time. Before either boundary the simple roots and smooth delayed evolution continue locally. Position and velocity have limits at the first boundary by monotonicity.

The first two outcomes are open in $A$. On a compact interval strictly before the first event, positive source-clock slopes and positive gap give ordinary continuous dependence by successive delay intervals. For a wake-first endpoint with a positive gap, the sampled partner emission precedes the end by a positive age and has a strictly positive denominator. The acceleration stays negative there, so a nearby release also hits wake speed first. For a contact-first endpoint strictly below wake speed, the nonzero approach speed and a margin in the source and receiver speeds persist up to an arbitrarily small gap. A bound on the acceleration then keeps the nearby trajectories subwake until contact.

One endpoint can be chosen analytically. At $A=1/8$, until contact or $|r'|=1/2$ every sampled position lies in $[0,A]$, $f(d)\le 2A$, and the source denominator is at least $1/2$. Consequently $|r''|\le4A$. Integrating with respect to position gives $(r')^2\le 8A^2<1/4$, which rules out reaching $1/2$ before contact. At $A=3$, an independent outward enclosure at step $1/32768$ places the first wake in $T\in[12.85085078,12.85106374]$ with $r(T)\in[0.02578474,0.02602401]$. Passing from one open outcome to the other along the connected interval of half-gaps requires an intermediate simultaneous arrival.

A narrower interval follows from the same outward calculation at source step $1/262144$. With $A=2.078125$ the first contact satisfies $(1-r')^2<3.999999602$. With $A=2.08203125$ the first wake has $r(T)>0.00009064$. At step $1/1048576$, the smaller half-gap $2.0797119140625$ has a certified contact with $(1-r')^2<3.999999964$, and $2.0799560546875$ reaches the wake with $r(T)>2.81\times10^{-6}$. Thus an actual simultaneous event occurs for some $2.0797119140625<A<2.0799560546875$. The intermediate test value $2.079833984375$ stayed unresolved at this mesh. The bracketing argument does not assign that value an outcome.

## The incoming history at the simultaneous event

Translate this event to $t=0$ and follow the originally left member, $X(0)=0$, $X'(0)=1$. Set $X(-y)=-y+h(y)$. Then $h(0)=h'(0)=0$, $h'>0$ and $h''>0$ for small $y>0$. Let $-y$ be the partner emission and $-Z(y)$ its reception. The exact incoming null condition and acceleration give
$$
2Z-h(Z)=h(y),\qquad h''(Z)=\frac{f(y-Z)}{h'(y)}.
$$
In particular $Z(y)=o(y)$. Differentiation followed by integration yields
$$
(2-h'(Z(y)))^2=4-2\int_0^y f(s-Z(s))\,ds,\qquad
h'(Z(y))\sim y^2/4 .
$$
No finite trace of incoming acceleration was used. Since $Z(y)<y$ and $h'$ increases, $h'(y)\ge c y^2$ and $h(y)\ge c' y^3$ near zero. The clock identity now gives $Z(y)\ge h(y)/2\ge c''y^3$, so $h'(z)\le C z^{2/3}$. In particular $\int_0^y h'(s)\,ds/s$ is finite and tends to zero. The existing [finite-curvature trace calculation](smooth-reception-delay-analysis-2026-11-23.md) yields additional asymptotic coefficients when that trace exists. The bounds here suffice for actual outgoing existence at the reached event.

## A subwake continuation

Put $X(t)=t-u(t)$ for $t>0$. The strictly subwake sector has no self rows and one partner row, with $2s-u(s)=u(t)$ and
$$
u''(t)=\frac{f(t-s)}{2-u'(s)},\qquad u(0)=u'(0)=0 .
$$
This outgoing equation uses only $s\ge0$. For small time take the class of nonnegative $u,u'$ with $0\le u''\le1$, zero initial data and $u'\le1/2$. Each input has a unique clock inverse $s$ with $0\le s\le t$. The integrated right side preserves these bounds on a sufficiently short interval. Lipschitz inversion of $2s-u(s)$ controls changes in $s$ by the supremum change in $u$. The bounded Lipschitz norm of $u'$ controls changes in the denominator due to that change in $s$. Two integrations therefore give a contraction in the $C^1$ norm after shrinking the time interval. The closed class may equivalently use Lipschitz $u'$ and the derivative bound almost everywhere. The fixed equation then supplies a continuous second derivative. Here $s=o(t)$ and $u''(t)\sim t/2$, giving $X(t)=t-t^3/12+o(t^3)$. The member passes through the common position below wake speed. For positive $t$ its causal rows have strictly positive delays and simple denominators.

## A superwake continuation without assuming a curvature trace

Instead put $X(t)=t+u(t)$ with $u>0$ and $p=u'>0$. The new forward self ray has emitter $-y$ determined exactly by $u=h(y)$. There is also one forward partner ray from $-Z(y)$, with the same $Z$ as above. All prior incoming speeds are subwake, the outgoing speed exceeds one, and the backward null clocks are strictly monotone, so these are all the strictly past roots. Their signed contributions are $f(t+y)/h'(y)$ and $-f(t+Z(y))/(2-h'(Z(y)))$. Let $P(t,y)$ denote the latter. In emission coordinate $y$ the exact equations are
$$
\frac{dt}{dy}=\frac{h'(y)}p,\qquad
\frac{d(p^2)}{dy}=2f(t+y)+2h'(y)P(t,y).
$$

Start these regular equations at $y=\varepsilon>0$ with $t=0$ and $p=\varepsilon$. For sufficiently small $t+y$, the first term in the second equation is comparable to $t+y$, and $|P(t,y)|\le t+y$. Because $h'(y)\to0$, the full derivative lies between $c(t+y)$ and $C(t+y)$ with constants independent of $\varepsilon$. Thus $p\ge c_1y$ and
$$
0\le t(y)\le C_1\int_0^y\frac{h'(s)}s\,ds\le C_2y^{2/3},\qquad
p(y)^2\le C_3(y^2+y^{5/3}) .
$$
A fixed small emission interval satisfies the assumed $t+y$ bound for all $\varepsilon$. On every closed subinterval away from zero the variables and their derivatives are bounded, $p$ is bounded away from zero, and these original equations are regular. Compactness and a diagonal subsequence as $\varepsilon\downarrow0$ give a solution with $t(0)=p(0)=0$, strictly increasing $t(y)$, and $p(y)>0$ for $y>0$. Inverting $t$ gives $u'(t)=p$ by the first equation. The second gives both causal rows directly. Since $p$ is smooth on positive times near the event, increasing and continuous down to zero, integration of its derivative over $(\delta,t)$ and passage $\delta\downarrow0$ give absolute continuity and a finite acceleration integral. The member crosses with speed above one. This history differs immediately from the subwake history yet starts with precisely the same incoming position and velocity and applies no impulse.

## Two symmetry-breaking continuations

Let the member moving right follow the superwake branch $X_L(t)=t+u(t)$ just constructed. Its own source stays in the incoming history. Its partner row also stays there, at $-Z(y)$, regardless of the opposite member's outgoing choice. To see this for a subwake opposite member write $X_R(t)=-t+b(t)$, with $0<b(t)=o(t)$. For every $0<s<t$ the partner's forward and backward clock levels are $-2s+b(s)<0$ and $b(s)<2t$. Neither can produce an extra hit on $X_L(t)>t$.

The left-moving member can indeed realize this subwake choice. Its sole partner source solves
$$
2s+u(s)=b(t),\qquad b''(t)=\frac{f(t-s)}{2+u'(s)},\qquad b(0)=b'(0)=0 .
$$
Here the entire partner path $u$ is already known. The inverse of $2s+u(s)$ is continuous, as is $u'$, so existence of this ordinary scalar equation follows from the continuous-field existence theorem. One can extend the inverse by zero for a negative trial $b$. Bounded acceleration initially gives $|b(t)|\le Ct^2$, so the source associated with its positive part obeys $s<t$, and the acceleration is positive on a sufficiently short positive interval. Thus $b(t)>0$, $b''(t)\sim t/2$, and $b(t)\sim t^3/12$. Its own complete history stays subwake except for the single instant of tangency, so it has no self root. The other signed partner channel has negative receiver level $-2t+b(t)$ whereas the right-moving partner has nonnegative forward clock on both sides of the event. This exhausts the ledger. Reflection gives the other mixed history.

The existence of four local futures also shows that symmetric preparation does not enforce symmetry of every solution in this event class. A numerical solver can select one future through its implementation choices. Agreement with any selected branch is compatible with all four.

## Event enclosure and independent controls

The [stationary-approach enclosure](../../../../../scripts/collinear-research/smooth-reception-stationary-critical.cpp) uses partner emission time $s$, starts at $(s,T,B,r)=(-2A,0,1,A)$ and writes $B=(1-r'(T))^2$. Its equations are
$$
T'=\frac{1+r'(s)}{\sqrt B},\qquad B'=2f(T-s),\qquad r'_{\!s}=(1-\sqrt B)T' .
$$
Each time slab has an interval Picard enclosure. All earlier receiver slabs overlapping the emission-time query contribute to its source-speed bound. Directed elementary arithmetic and monotone slab order preserve the full uncertainty. To classify contact first, write $m=1-1/\sqrt B>0$. Since the source velocity is nonpositive, $d'=T'-1\le-m$ throughout the remaining approach and the residual increase in $B$ is at most $d^2/m$, using $2f(d)\le2d$. An upper bound strictly below 4 therefore certifies the first contact occurs below wake speed. To classify a separated first wake the instrument brackets $B=4$, checks that the entire candidate receiver-position range is positive, and continues past the bracket with positive gap within the regular one-partner extension. The strictly subwake past supplies the source rows until the first event.

Before using the instrument on its target, the exact affine full-history solution, a stationary-emitter first integral and the analytical small-$A$ contact case passed. With $A=1$ the enclosed first integral on the stationary-source segment was $[-0.447233684,-0.447193506]$ against $-1/\sqrt5$. The two endpoint outcomes also occur in the separate reception-time survey, which uses Hermite history rather than interval emission clocks. Only the outward proof and the connectedness argument establish reachability of the simultaneous case. An uncovered source, failed interval inclusion, or failure to maintain two distinct continuation ledgers would invalidate the corresponding conclusion.

From the repository root use a binary64 compiler without fast-math or floating-point contraction.

```sh
src=scripts/collinear-research/smooth-reception-stationary-critical.cpp
probe=.tmp/smooth-reception-flight-2026-11-23/axial/stationary-critical
mkdir -p .tmp/smooth-reception-flight-2026-11-23/axial
clang++ -O3 -std=c++17 -ffp-contract=off "$src" -o "$probe"
"$probe" --controls
"$probe" 3 32768
"$probe" 2.078125 262144
"$probe" 2.08203125 262144
"$probe" 2.0797119140625 1048576
"$probe" 2.0799560546875 1048576
```

## Every single-valued selection is discontinuous at the reached history

**Derived from the two reflection-symmetric continuations.** Measure a prepared history by its positions and velocities on a compact interval containing all relevant earlier emissions, or uniformly on the entire stationary-remote past. Let $H_0$ be the history ending at the simultaneous contact. Write $X_-(t)$ and $X_+(t)$ for the outgoing right-moving member on the subwake and superwake solutions. Both extend the same $H_0$. For each $\varepsilon>0$ make two nearby preparations by ending these actual solutions at $\varepsilon$ and resetting that endpoint to time zero. Positions and velocities are continuous across the contact, coincide before it, and are constant sufficiently far in the incoming past. Both shifted histories therefore converge to $H_0$ in the stated sense.

Choose a small positive observation time $t_0$ inside both ordinary outgoing charts. For each positive $\varepsilon$ small enough, its future through $t_0$ is fixed by ordinary simple-root evolution. On the subwake branch its sole partner source has a strictly positive clock slope. On the superwake branch its active sources lie on the already given incoming histories and both transmitter factors stay nonzero on the compact interval from $\varepsilon$ to $t_0+\varepsilon$. Thus the two forced limits of the position readout are $X_-(t_0)$ and $X_+(t_0)$. Since $X_-(t_0)=t_0-t_0^3/12+o(t_0^3)$ while $X_+(t_0)>t_0$, their difference exceeds $t_0^3/24$ for all sufficiently small fixed $t_0$. The corresponding speed difference exceeds $t_0^2/8$. A deterministic endpoint choice cannot agree continuously with both regular families. Any continuous predictor on this neighborhood has worst-case position error at least half the separation of these limits, however fine its numerical step is.

This obstruction applies to a flow accepting nearby finite prepared histories and reproducing ordinary evolution. The nearby examples are time shifts of genuine solutions, including the short outgoing portion in their supplied past. Whether two families of initially stationary half-gaps alone select the two different continuations in the limit is a narrower, open question. A different topology, restricted domain, additional physical state or different law would require its own justification.

## Which radial changes preserve the obstruction?

**Derived for a class of universal radial profiles.** Keep the same strictly past sharp arrivals and the absolute transmitter factor. Assume a symmetric opposite pair reaches its first coincidence exactly at wake speed. Let $f$ be continuous, positive on a punctured interval and zero at the origin. Suppose that for some finite $M\ge1$,
$$
f(v)\le M f(w)\qquad(0\le v\le w\le\delta).
$$
This includes every positive profile that increases away from zero near the origin, even one flatter than every power. It also includes every continuous profile asymptotic to $c r^\gamma$ with $c,\gamma>0$. The local acceleration law admits all four continuations at the reached contact. Consequently simply making an everywhere-positive weakening steeper cannot restore uniqueness at such an event under these hypotheses. Its actual reachability from a specified past is a separate question.

The incoming function $h$ and clock $Z$ defined above satisfy $0<Z(y)<y$, $h(0)=h'(0)=0$ and $h'(y)>0$ increasing. These properties follow from strictly attractive incoming partner reception and the definition of the transverse first contact in the two clocks. For the future subwake branch define the integral map by the unique inverse $2s-u(s)=u(t)$ and the two integrations of $f(t-s)/(2-u'(s))$. On a short interval it preserves the nonempty compact convex set of $C^1$ functions with zero initial data and $0\le u''\le1$ almost everywhere. Indeed $u'$ is uniformly Lipschitz, $u'\le1/2$, and continuity of $f$ at zero makes the integrand nonnegative and at most one. The clock inverse depends continuously on $u$ and is uniformly Lipschitz. Therefore the map is continuous on that set in $C^1$. Schauder's fixed-point theorem gives a subwake solution. Its displacement is strictly positive for $t>0$ because $s=o(t)$ and $f$ is positive. If $f(r)\sim c r^\gamma$, the displacement below the wake line is asymptotic to $c t^{\gamma+2}/[2(\gamma+1)(\gamma+2)]$.

For a superwake branch use $u=h(y)$, $p=du/dt$, approximate from $y=\varepsilon>0$, $t=0$, $p=\varepsilon$, and keep $t+y\le\delta$. The partner correction in $(p^2)'(y)$ has magnitude at most $2M h'(y)f(t+y)/(2-h'(Z(y)))$. Consequently for sufficiently small $y$ the signed right side lies between $f(t+y)$ and $2f(t+y)$. From $dt/dy=h'(y)/p$,
$$
\frac{dp}{dt}=\frac{(p^2)'(y)}{2h'(y)}
\ge\frac{f(t)}{2M h'(Y)}\quad\text{whenever }\varepsilon\le y\le Y.
$$
Integrate twice in reception time. With $G(t)=\int_0^t(t-v)f(v)\,dv$, one obtains
$$
G(t(Y))\le2M h'(Y)[h(Y)-h(\varepsilon)-\varepsilon t(Y)]
\le2M h'(Y)h(Y).
$$
The right side tends to zero with $Y$, and $G$ strictly increases from zero. Choose $Y$ so small that the estimate and $Y$ itself keep $t+y<\delta$. All regularizations then reach this same $Y$, and their times tend uniformly to zero at the origin. Their squared speeds also tend uniformly to zero there by their upper derivative bound and the continuity of $f$. On every closed subinterval away from zero they are bounded away from zero because $(p^2)'(y)\ge f(y)/M$. Compactness on these subintervals gives a limiting solution of the two exact clock equations. Its $t(y)$ is strictly increasing and $p$ is positive on $y>0$. The same finite-impulse argument used above gives absolute continuity through contact. The partner ages remain those enumerated for the original superwake branch. The two mixed branches retain their previous clock inequalities and follow by the same continuous-field existence argument. No temporal-width prescription or new event update enters the proof.

Reachability persists for an open class around the selected law. At half-gap $1/8$ the selected contact has a strict subwake margin, and at half-gap 3 the first wake has a strictly positive separation. Both outcomes persist under sufficiently small $C^1$ changes of $f$ on a compact interval covering all incoming radii through those events, within the class of positive profiles with $f(0)=0$. Before the event the source and receiver clocks have strict ordinary margins on compact subintervals. At the contact-first endpoint $f(0)=0$ and the subwake margin bound the residual acceleration. At the wake-first endpoint the received partner age and its denominator stay positive and the crossing acceleration stays negative. These are the same continuity arguments as varying the initial separation. A small enough $C^1$ change also preserves $f'(0)>0$, so $\gamma=1$ on this neighborhood. For every such profile the two open outcomes as functions of the half-gap are disjoint and nonempty. A half-gap between them reaches the simultaneous event and admits four continuations. Hence the determinacy problem survives an open set of changes in the universal radial magnitude. This local result gives neither the numerical radius of that set nor a classification of all possible sharp-reception equations.
