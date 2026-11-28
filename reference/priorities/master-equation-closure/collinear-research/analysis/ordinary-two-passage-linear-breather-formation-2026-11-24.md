# Three incoming members form a translating linear breather

Under [smooth short-range reception](../../equation-variants/smooth-short-range/definition.md), three free collinear members initially separated by unbounded distances can form a permanent two-member linear breather. Every speed stays above the normalized wake speed $c_f=1$. Two members pass each other at each of two isolated times. Coincident positions carry zero same-time weight and every positive-age receipt remains simple. The construction uses the same spatial response for all eligible emissions, with $K=\ell=1$ and no imposed restoring acceleration or prescribed incoming path.

**Computer-assisted derivation.** The original front member $A$ is positive, the middle member $B$ negative, and the rear member $C$ positive. In the remote past their limiting speeds are $2.5$, $3.75$ and between $4.01187$ and $4.06204$, respectively. At time zero $B$ passes $A$. At time three $C$ passes $A$. From that second passage onward $B$ coasts at $3.75$ while $C$ oscillates between gaps $3.6144024126$ and $7.5477135388$ behind it. Each full oscillation takes $70.0239771170$ time units. The original front member falls behind the pair and its separation from both members grows without bound.

![Three axial paths at two overtaking events and the subsequently repeating pair gap](../../../../../content/assets/images/codex-generated/smooth-three-to-two-linear-breather.png)

## What determines the two passages

Set $U=5/2$, $W=15/4$, and take $x_A(0)=x_B(0)=0$, $v_A(0)=U$, $v_B(0)=W$. Define $f(d)=d/(1+d^2)^{3/2}$ and the axial potential and acceleration for a positive gap $D$ behind an affine opposite member of speed $u$ by

$$
V_u(D)=\frac{1}{\sqrt{1+[D/(u-1)]^2}}-\frac{1}{\sqrt{1+[D/(u+1)]^2}},\qquad F_u(D)=-V_u'(D).
$$

The rear member receives a forward-normal emission of age $D/(u-1)$ and a backward-normal emission of age $D/(u+1)$. The signed sum gives $D''=F_u(D)=f(D/(u-1))/(u-1)-f(D/(u+1))/(u+1)$ for opposite polarities. The sign reverses for equal polarities. Let $H_u(r)$ solve $H_u''=F_u(H_u)$ with $H_u(0)=0$, $H_u'(0)=W-U=5/4$. Its constant relative energy is $(W-U)^2/2>0$. Since $V_u(D)<0$ for $D>0$, $H_u'(r)\ge W-U$ for every positive $r$.

As long as $C$ stays rearmost, the first two members are therefore determined on both sides of their contact. For $t<0$, $x_A(t)=Ut$ and $x_B(t)=Ut-H_U(-t)$. For $0<t<3$, $x_B(t)=Wt$ and $x_A(t)=Wt-H_W(t)$. At each receiving time after the first passage, any $B$ source sampled by $A$ emitted after their coincidence, because the two source clocks $x(t)-t$ and $x(t)+t$ are strictly increasing. The speed of the initially driven member $B$ tends to $W$ in the remote past. Absolute position need not approach an affine intercept.

Place $C$ at $x_A(3)$ with speed $v_C(3)=29/8$. The enclosure gives $H_W(3)=3.983959336796515\ldots$ and $H_W'(3)=1.39954262908000\ldots$. Thus $C$ overtakes $A$ transversely. Both clocks of $C$ have already advanced past $B$'s first passage by time three because $C$ is then coincident with $A$. The negative member $B$ can now receive nothing if it stays in front, and $C$ can receive only its two affine $B$ rays if $A$ stays behind. Those order conditions are verified on the complete paths below.

Define $D=x_B-x_C$ after $t=3$. Its exact data are $D(3)=H_W(3)$, $D'(3)=W-29/8=1/8$. Its autonomous gap integral is

$$
E=\frac12D'^2+V_W(D)=-0.19029728530608437\ldots .
$$

The potential starts at zero, has one nondegenerate minimum, and approaches zero at large gap. Write $a=(W-1)^{2/3}$, $b=(W+1)^{2/3}$. The minimum occurs at $D_*^2=ab(a+b)$ and lies strictly below $E$. There are therefore exactly two distinct turning gaps and the gap reverses at each under nonzero acceleration toward the interior. The scalar gap orbit is periodic and stable against small changes of the gap data within the axial problem. The third path supplies no later disturbance to the pair.

## Verifying all receiving paths

With all speeds above one, every strictly earlier source is uniquely recovered by inverting its strictly increasing clocks $x(s)-\sigma s$, for $\sigma\in\{-1,+1\}$. A receiver behind a source has exactly one root for each sign. A receiver ahead has none. At coincidence the two clock equations give only $s=t$, which is outside the emission-age domain. Each ordinary row vanishes continuously on approach to that coincidence. The source denominators are bounded away from zero on the verified trajectory. Switching which member is ahead gives a locally Lipschitz continuation on these crossing histories.

The [interval calculation](../../../../../scripts/collinear-research/smooth-collinear-triad-two-passages.py) starts at the second coincidence and runs outwards in both time directions. For each active source row it evolves its age $d=t-s$, emitting position, and emitting velocity. Direct differentiation of the unsquared source-clock equation gives

$$
\frac{ds}{dt}=\frac{v_{\rm receiver}-\sigma}{v_{\rm source}(s)-\sigma}>0.
$$

The source follows one of the scalar paths $H_U,H_W$, an affine line, or the final periodic pair orbit. This gives ordinary differential equations whose solutions retain the clock equalities, including at a crossing where an age starts at zero. Before the second coincidence, both $A$ and $B$ act on $C$. Each normal changes its source formulas when $C$ first receives the wavefront from the original $A,B$ passage at time zero. Both sources cross that emission time simultaneously for each individual normal. The calculation uses $x_C(t)-\sigma t$ as an independent variable up to its zero, checks that both source states enclose their known common site and individual velocities, then continues on the earlier emission branch. The last switch in backward integration lies at $t=0.712362677535165\ldots$. After that, both normals sample the true precontact $A,B$ histories. After $t=3$, the original front member receives two emissions from $B$ and two from $C$. Every $C$ emission it receives is later than the second coincidence.

Arb order-12 Taylor enclosures at 192-bit precision verify positive ages, source and receiving projections above one, and the requisite order on each finite interval. At the two coeval boundary rows the age derivative in the integration direction is strictly positive, proving positivity immediately off the endpoint. The global source branches have superwake speed from their own scalar integrals, and the following bounds close the two infinite tails.

**Remote past.** Write $R=x_A-x_C$ and parametrize the past by increasing reverse elapsed time. After $8192$ units on the ancient branch, $12669.3839<R<12669.3840$ and $1.53695384<R'<1.53695386$. Since the middle member has positive relative energy and lag $H_U(-t)\ge(W-U)(-t)$, its earlier speed relative to $A$ is bounded above by $b=\sqrt{(W-U)^2+4/H_{\min}}$, with $H_{\min}=(W-U)(8192-0.712363)$. Here $|V_U(D)|\le2/D$ follows by differentiating $a/\sqrt{a^2+D^2}$ with respect to $a$. The instantaneous $B,C$ separation exceeds $2420.4004$ because each age times the corresponding lower source-clock speed bounds this separation from below.

If a source speed lies in $[v_-,v_+]$ and the instantaneous separation is $g$, the magnitude of its two contributions is at most $M/g^2$, where

$$
M=\frac{(v_+-1)^2}{v_--1}+\frac{(v_++1)^2}{v_-+1}.
$$

Indeed the corresponding age exceeds $g/(v_+-\sigma)$ and $f(d)\le1/d^2$. Suppose the reverse-time growth of $R$ exceeds $b+1/8$. Then the middle-to-rear separation increases at least at $1/8$. Integrating the separate bounds from $A$ and $B$ gives a total remaining speed change below $0.025079$. The resulting strict $R'>b+1/8$ closes the assumption. The three separations diverge, velocities have integrable derivatives, and the limiting speeds obey the enclosures quoted above. None of the incoming members is bound to another.

**Remote future.** After $100$ additional time units beyond the second passage, the $A$ lag behind $B$ is $128.00835131\ldots$ with lag speed $1.2463809561\ldots$. The bound member $C$ has gap below $2/|E|$ and absolute speed within $0.182504$ of $W$ for the entire periodic orbit. Assuming the escaping lag grows at speed at least $0.75$, the same two-row bound gives a future speed change below $0.176574$ from both members combined. This leaves the lag speed above $0.75$, positive separation from $C$, and the physical speed of $A$ above $2.3270$ throughout. No third-member reception can return to the pair, including from an older part of its worldline.

The crossing speeds differ strictly, all age and projection tests are strict away from the two specified coincidences, and the escape and energy tests all have margin. The finite-interval ordinary equations depend continuously on their inputs. Slight changes of $U,W$, the time and speed of the second overtake preserve this pattern in the axial family; the breathing amplitude and period change. The proof does not impose a velocity impulse, contact scattering rule, surface, or independent spring.

## What happens without the third member

The two eventual partners approach from infinity with limiting speeds $3.75$ and more than $4.01187$. Their asymptotic relative kinetic integral exceeds $0.0342$. An isolated opposite pair with these same incoming speeds cannot bind. Its slower front member coasts until the rear one passes. The gap has constant positive energy $E=(\Delta v_\infty)^2/2$, so its approach speed never vanishes. At zero gap the speed difference returns to $\Delta v_\infty$ because $V(0)=0$. The faster member becomes the new affine leader. The original front follows with the same positive gap energy, since all its source times after the crossing lie after the coincidence. The two separate indefinitely. The forward projections remain above one for the specified velocities even at the minimum of the two-arrival potential. This comparison matches the incoming speeds; the three-member histories themselves already interact at arbitrarily early finite times.

## Measurements and independent checks

A [search over widely separated launches](../../../../../scripts/collinear-research/smooth-collinear-three-launches.py), using a [separate historical root integrator](../../../../../scripts/collinear-research/smooth-collinear-ordinary-capture.cpp), suggested the two-passage order. For example, positions $(0,-74,-100)$ and speeds $(2.5,3.8125,4.3125)$ on affine prescribed histories gave two passages near $54.7$ and $57.5$. The certified construction above uses its own exact first-passage data and dynamically determines the entire incoming past. An [alternative single-passage search](../../../../../scripts/collinear-research/smooth-collinear-triad-survey.py) with [direct source-clock inversion](../../../../../scripts/collinear-research/smooth-collinear-triad-overtake.cpp) illustrated the need for the ancient check. Some launches with a distant third member retained a bounded pair gap throughout the sampled backward interval. Whether all three had come from infinity remained undetermined for those launches.

The two gaps solving $V_W(D)=E$ were enclosed by bisection on the two monotone sides of the well. Following the gap back to its initial value and orientation encloses the period in $[70.0239771169767,70.0239771169773]$. Independently, inversion of the first-member gap quadrature and sine substitution in the final period integral give the same second-passage lag to fourteen decimal places and a period within $9.1\times10^{-11}$ of the enclosure. The [separate numerical trajectory](../../../../../scripts/collinear-research/smooth-collinear-triad-paths.py) uses unsquared source-clock inversion along dense contributing paths and direct DOP853 evolution. It uses neither the interval receiver-clock coordinates nor their recorded path values. Its controls recover two analytical affine ages, their signed weighted contributions, and the excluded endpoint.

The EOM solver independently reproduced both order exchanges and followed the final pair through a complete period. The three fixed-step point runs used the same cubic Hermite approximation to the historical paths from $t=-17$ to $t=-1$, with knots spaced $1/16$. The analytical root clocks put all subsequently required emissions after $-17$. The solver received this finite history at $t=-1$ and evolved to $t=75$. In the table, errors are the greatest absolute differences at published segment endpoints against the separate trajectory instrument; the gap is that of the eventual bound pair.

| EOM step | Position error | Speed error | Gap error |
| ---: | ---: | ---: | ---: |
| $1/32$ | 0.20857 | 0.006027 | 0.035869 |
| $1/64$ | 0.10535 | 0.003050 | 0.018125 |
| $1/128$ | 0.05294 | 0.001534 | 0.009111 |

For all three steps the first samples in the new orders occurred one step after the two exact passages. Halving the step approximately halved the errors. These are finite point comparisons with error-bound checking set to `none`; the interval argument above supplies the all-time claim. Reproduce the three runs with the numerical trajectory instrument using `--binary EOM_EXECUTABLE --h STEP --T 76 --out FILE` and decimal steps $0.03125$, $0.015625$, $0.0078125$. The retained records are `two-passages-eom-{32,64,128}.json` in the raw directory below.

For either small perpendicular displacement $y$, linearization about the exact gap $D(t)$ gives $y''+[f(D/(W-1))+f(D/(W+1))]y/D=0$. The [independent transverse check](../../../../../scripts/braid-program/smooth-captured-axis-transverse.py) gives a Floquet trace $-0.9691545\pm3.07\times10^{-8}$ for each of the two transverse directions about the actual periodic axial orbit. Its direct three-dimensional integration over five periods agrees with the variational displacement to $1.74\times10^{-8}$ of the launch perturbation for transverse offsets $10^{-6}$. The first-principles interval instrument independently propagated both the full transverse system and the reversal-symmetric half orbit. The latter yields $-0.969154480<\operatorname{tr}P<-0.969154477$. The trace is strictly between minus two and two, so sideways disturbances remain bounded at linear order. The [nonlinear spatial stability proof](captured-linear-breather-spatial-stability-2026-11-24.md) encloses a nonzero cubic twist and uses conserved axial angular momentum to remove the planar restriction. It proves that sufficiently small arbitrary three-dimensional perturbations of the isolated, post-formation pair stay close to the breathing orbit in the frame of the leader, allowing shifts of phase.

For reproduction in the project Python environment, run the interval instrument with `--controls` and then separately with `--branch past`, `--branch future` and `--branch period`, each with a fresh `--out FILE`. The numerical trajectory instrument accepts `--controls`, `--trace FILE` and `--figure FILE`. Raw receipts are under `.local-data/smooth-six-hour/pair/`, including `two-passages-complete-{past,future,period}.json` and `captured-axis-transverse.json`. A further positive-delay reception, a lapse of the common superwake condition, an incoming or outgoing tail failing its speed bound, or an energy above the escape level would overturn the associated conclusion.
