# Persistent linear breathing after finite superwake preparation

The [exact translating breather](smooth-reception-flight-2026-11-23.md) uses an affine leader throughout its past. A prepared pair can also breathe indefinitely with both members stationary in their remote past. Ancient emissions then continue to hit both members. The finite-age experiment provides a test of the universal response on self and partner arrivals simultaneously. It also distinguishes an exact periodic relative solution from a released motion whose separation approaches a periodic orbit.

## Preparation and complete root count

Use the universal smooth spatial response on sharp roots with $K=c_f=\ell=1$. Prepare two opposite polarities on the same line, separated by $D_0=1.65$. Let the leader's position be $x_L(t)=2t$ on $[-L,0]$, with $L=32$, and let $x_T=x_L-D_0$ during preparation. Both members are stationary before $-L-1$. During the intervening unit interval their common speed rises from zero to two. In local time $0\le u\le 1$, take $v=4u^2$ up to $1/2$ and $v=2-4(1-u)^2$ thereafter. This gives continuous velocity and acceleration, and total displacement one. The old stationary sites are $-65$ and $-66.65$. At $t=0$ both members are released under the selected equation. The preparation prescribes their earlier launch. It does not establish that this launch can arise from two stationary isolated members under that equation.

Write $D=x_L-x_T$, $z=x_L+65$, $f(r)=r/(1+r^2)^{3/2}$, and $g(r)=(1+r^2)^{-1/2}$. While $1<D<6$ and $|\dot D|<1/2$, the following counts hold, provided $\dot x_L\ge 2$ as verified by its equation below.

| Receiver | Emitter | Past hits | Origin |
| --- | --- | ---: | --- |
| Leader | Leader | 1 | Old stationary self emission |
| Leader | Trailer | 1 | Old stationary partner emission |
| Trailer | Trailer | 1 | Old stationary self emission |
| Trailer | Leader | 3 | One old stationary emission and two recent emissions from opposite directions |

Both receivers have moved far ahead of the entire launch interval's outgoing wavefront at release. The bound $(2-1)L>6+1+2$ leaves a strict forward margin for either receiver, which increases thereafter. In particular every point of either launch segment at a time $s$ is at least $2t+58>t+33$ behind the trailer at reception, whereas every such wake has available radius at most $t+33$. The latest candidate old stationary emission is earlier than $-59-t<-33$. Each stationary path supplies exactly one old root. Since both longitudinal speeds exceed one on the recent interval, neither recent self path can reach its present and the trailer cannot send a recent signal to the leader. For each of the trailer's two recent leader receptions, sign $\sigma=\pm1$ specifies incidence along or against the positive direction and the age $d_\sigma$ solves

$$
x_L(t)-x_L(t-d_\sigma)-\sigma d_\sigma=D(t).
$$

The left side grows strictly from zero to at least $D$ for $d\le6$, giving exactly one root per sign. These roots stay in the recent history. The EOM solver's exact-pair root certification was first checked at $L=8,D_0=1$ with independently known ages. On the specified release it certified the six ages $65,66.65,65,63.35,1.65,0.55$, with each expected value in the reported bracket to the displayed precision. The [EOM check](../../../../../scripts/eom/smooth-reception-exact-pair-flight.cpp) bounds rounding on the smooth launch segments.

## An all-time trapping estimate

The leader evolves independently of the trailer's current state,

$$
\ddot x_L=f(z)-f(z+D_0)>0,\qquad
U_\infty^2=4+2[g(65)-g(65+D_0)] .
$$

This follows by summing its two old rows and integrating with respect to position. In particular $2\le u(t)=\dot x_L(t)\le U_\infty<2.0002$. The bound $0<\dot u\le2D_0/z^3$ follows from $|f'(r)|\le2/r^3$. Thus $z\ge 2(t+32.5)$. The trailer's old acceleration is $-f(z-D)+f(z-D+D_0)$. Its two recent rows have opposite directions, with absolute transmitter factors $u(t-d_+)-1$ and $u(t-d_-)+1$.

For a constant comparison speed $w$ define

$$
V_w(D)=g\big(D/(w-1)\big)-g\big(D/(w+1)\big).
$$

We follow the actual leader speed by setting $E(t)=\dot D^2/2+V_{u(t)}(D)$. On the region $1\le D\le6$, $|\dot D|\le1/2$, let $M=6$. During a recent flight the leader speed differs from its present value by at most

$$
\eta(t)=\frac{2MD_0}{[2(32.5+\max(t-M,0))]^3}.
$$

Writing $d_\sigma=D/(\overline u-\sigma)$, where the bar is the average speed over that flight, gives $|d_\sigma-D/(u-\sigma)|\le D\eta/(2-\sigma)^2$. Since $|f'|\le1$ and $0\le f<0.385$, the sum of both recent lag-acceleration errors relative to $-\partial_D V_u$ is bounded by $6.66\eta$. The four ancient rows enter the relative equation as two differences of nearby $f$ values. Their combined magnitude is at most $4D_0/(z-M)^3$. Differentiating the comparison potential gives $|\partial_u V_u|<2.57$. Consequently

$$
|E(t)-E(0)|\le \tfrac12\int_0^t \left(6.66\eta(s)+\frac{4D_0}{[2(32.5+s)-M]^3}\right)ds+2.57(U_\infty-2)<0.00609 .
$$

For the final numeric bound the first integral of $\eta$ to infinity is at most $(2MD_0/8)[M/(32.5)^3+1/(2(32.5)^2)]$, the second integral without its outer half is $D_0/(65-M)^2$, and $U_\infty-2\le D_0/(2\cdot65^2)$. Since $E(0)=-0.357914193\ldots$, the trajectory remains between energy levels $-0.365$ and $-0.351$. The axial potential at $D=1$ and $D=6$ exceeds $-0.285$ at $u=2$ and changes by at most $2.57(0.0002)$ across the speed range. The exact axial minimum at $u=2$ exceeds $-0.397$ and the same change bound applies throughout $[1,6]$. These inequalities prevent either geometric endpoint or the velocity bound $|\dot D|=1/2$ from being reached. All the assumed causal counts and regularity margins therefore persist for all future time. Existence follows from the ordinary smooth equation of the leader and then the ordinary forced equation for $D$ with the two simple retarded ages determined uniquely by that leader history.

The comparison energy tends to a limit because its derivative is integrable. The limiting well has minimum below $-0.396$, as seen by evaluating at $D=2.5$ with $u=2$ and allowing the $0.000514$ speed correction. Hence the limiting energy between $-0.365$ and $-0.351$ is strictly above that minimum and below zero. The difference between $\ddot D$ and $-\partial_DV_{U_\infty}(D)$ tends uniformly to zero on the trapped interval. Every limit trajectory of time translates therefore solves the autonomous limiting scalar equation at this energy. Its regular connected energy curve is a single periodic orbit, and the only nonempty compact subset invariant under that flow is the entire orbit. Hence the relative gap keeps oscillating between distinct limiting turning points. Successive same-direction passage periods approach the period of that orbit by transversality. The same bounds give a stronger late-time statement. The leader speed approaches $U_\infty$ with error $O(t^{-2})$. The energy derivative is $O(t^{-3})$, so the energy differs from its limit by $O(t^{-2})$. In smooth phase and energy coordinates on this compact annulus of regular periodic orbits, the angular rate differs from its limiting value by $O(t^{-2})$. Its time integral converges, giving a definite phase offset and $O(t^{-1})$ phase error relative to the limiting periodic motion. The independent delay analysis also checked the six root counts and the $0.00609$ energy bound.

## Numerical cross-checks

The [finite-coasting integrator](../../../../../scripts/collinear-research/smooth-finite-coast.cpp) evaluates the six-root chart directly, solves both recent emission times from the integrated leader path, and stops if the declared gap or speed bounds fail. Its controls checked the release ledger at different known ages and the independent leader first integral. The [survey driver](../../../../../scripts/collinear-research/smooth-coast-survey.py) checked both initial turning points against the independent affine-family quadrature before launching the speed, amplitude and preparation-duration survey. Complete integrated and diagnostic records reside under the checkout's ignored evidence directory at `.local-data/smooth-reception-flight-2026-11-23/finite-coast/`.

The six-row free evolution reached time 2,750,000 at steps $1/32,1/64,1/128$. Each run returned 100,303 completed cycles. On the finest mesh the final turning gaps were 1.6499467911 and 3.9896150847, with period 27.41680413. Between the two finest meshes the final turning gaps differed by less than $3\times10^{-8}$ and the period by less than $1.3\times10^{-7}$. The independently derived leader integral and the trapping argument above provide checks outside the integrator. The separate preparation survey completed 140 speed, amplitude and coasting-duration combinations at two resolutions, with 171–1,499 counted cycles per run.
