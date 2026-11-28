# Axial test of the smooth spatial response with sharp wake arrivals

## Scope

The [proposed sharp-root comparison](../../brainstorming.md#proposed-sharp-root-comparison-and-its-first-event-test) admits a freely translating pair whose separation oscillates periodically between two distinct positive distances. At leader speed $2$, one such gap oscillates from $1.64312$ to $4.00737$ in $27.47702$ time units. Two ordinary arrivals from the leader supply the trailer's acceleration. No surface support or imposed response is needed. The centered strictly subwake mirror pair instead gains speed on every complete lobe. All numerical results use $c_f=K=\ell=1$.

The [mirror-axis instrument](../../../../../scripts/collinear-research/smooth-reception-axial.cpp) ends at its first wake-speed boundary. Separate event coordinates continue selected mirror cases, the translating-family instruments handle separated regular trajectories, and the two-path instruments test formation after simultaneous release.

## Independent controls recorded before target evolution

The initial compiled instrument passed its analytic controls on 2026-11-23. The maximum absolute error in affine-history root ages was zero across four probes and the largest absolute acceleration error was $1.74\times10^{-18}$. Its stationary-emitter first integral at $t=1$ with initial half-separation $0.75$ had a residual of $3.23\times 10^{-16}$. Cubic reconstruction, the stationary release acceleration, the excluded endpoint and synthetic turn and passage times passed their controls. The receipt is in the axial evidence directory at `.local-data/smooth-reception-flight-2026-11-23/axial/controls.tsv` relative to the checkout.

Before launching the contact-speed survey, its newly added contact initialization passed an affine outgoing lobe with $v=1/2$ and $t=1/8$. The exact delay is $1/12$ and the acceleration equals $-g(1/12)/(3/2)$, where $g(d)=d/(1+d^2)^{3/2}$. Both measured differences vanished at output precision.

The independently parameterized [emission-clock instrument](../../../../../scripts/collinear-research/smooth-reception-emission-lobe.cpp) passed a ballistic full-trajectory control before use on the smooth law. At $p=1/4$, it recovered $t=5s/3$ and $x=t/4$ with maximum measured absolute discrepancy $2.29\times10^{-14}$. The exact smooth-law contact derivatives $D'(0)=2$ and $[(1-v)^2]'(0)=0$ at $p=1/2$ also passed. This second instrument integrates in emission time rather than dividing the acceleration by a nearly vanishing source Jacobian at a marginal return.

The [post-wake instrument](../../../../../scripts/collinear-research/smooth-reception-axial-postwake.py) passed its initial known cases before target use. Synthetic affine histories recovered both source-clock inverses. At a manufactured parabolic fold with different accelerations on the two sides of wake speed, the two-root smooth-kernel coefficient differed from its closed form by $3.15\times10^{-13}$. The stationary exterior first integral drifted by $2.41\times10^{-13}$ during its independent ordinary-equation control. These results check the local clocks, fold weights and exterior result. They do not, by themselves, validate an entire evolved trajectory.

## A strictly separated translating breather

**Derived.** Take a leader with the complete history $\mathbf X_L(t)=Ut\,\mathbf e_x$, $U>1$, and an opposite-polarity trailer in the same direction with positive axial gap $D=Ut-X_{T,x}$. Initially choose all histories with axial velocities greater than one and with the leader ahead. Each member outruns every one of its own past wakes. The leader also outruns every wake of the trailer because $X_{L,x}(t)-X_{T,x}(s)>t-s$ for all $s<t$. Every trailer reception therefore comes from the leader.

On the axis the two positive simple wake ages are $\tau_l=D/(U-1)$ and $\tau_s=D/(U+1)$. The long hit comes from behind the trailer and the short hit comes from ahead. Their competing accelerations give

$$
D''=D\left(\frac{U-1}{[(U-1)^2+D^2]^{3/2}}-\frac{U+1}{[(U+1)^2+D^2]^{3/2}}\right).
$$

Set $a=(U-1)^{2/3}$ and $b=(U+1)^{2/3}$. The unique positive equilibrium is $D_*^2=ab(a+b)$. The right side is positive below $D_*$ and negative above it. The exact first integral is $E=(D')^2/2+V(D)$ with

$$
V(D)=\frac{U-1}{\sqrt{(U-1)^2+D^2}}-\frac{U+1}{\sqrt{(U+1)^2+D^2}}.
$$

Since $V(0)=V(\infty)=0$ and $V(D_*)<0$, every energy $V(D_*)<E<0$ yields two distinct positive turning gaps. When $\sqrt{2[E-V(D_*)]}<U-1$, the trailer's axial velocity remains greater than one throughout. The autonomous gap trajectory between the turns then extends periodically over the entire real line. It supplies its own consistent all-past history. In the laboratory the leader coasts and the trailer oscillates longitudinally while traveling with it. There is no imposed spring, surface support, coincidence convention, or self-root event on this family.

For the canonical inverse-square radial response the same two roots instead give $D''=-2/D^2$ in the same units and chart. The finite spatial response changes that prediction. More generally any strictly attractive positive profile that is linear at zero and inverse-square in the far field produces opposite signs for the near and far gap acceleration in this geometry. That sign change alone need not select the particular $D_*(U)$, periods, or uniqueness of the zero predicted here.

**Derived classification.** For two complete, freely evolving collinear histories, suppose the gap is strictly positive and periodic and neither member ever reaches either signed wake speed. If both members are strictly subwake, each receives one attraction toward the other, so the positive gap has strictly negative acceleration. If one is subwake and the other superwake, or if they are superwake in opposite directions, the relative velocity has one strict sign. None of these cases can sustain a nonconstant periodic gap. In the remaining case both members travel superwake in the same direction. The leader receives zero hits at every time and therefore must have an affine history. The pair then obeys precisely the conservative gap equation above. This exhausts nonconstant separated periodic gaps in those permanent speed sectors. Histories with coincidence or wake-speed events require their own analysis. The solution also lies freely on any fixed plane containing its axis and on a straight generator of a cylinder parallel to that axis.

### Three-dimensional perturbations

Write $\mathbf R=\mathbf X_T-Ut\mathbf e_x$, $D=-R_x$, and $\rho^2=R_y^2+R_z^2$. Inside $D>0$, $D^2>(U^2-1)\rho^2$, the two positive roots obey

$$
\tau_{l,s}=\frac{UD\mathbin{\pm}\sqrt{D^2-(U^2-1)\rho^2}}{U^2-1}.
$$

Implicit differentiation of $\tau=\|\mathbf R+U\tau\mathbf e_x\|$ gives $\nabla\tau=\mathbf n/(1-U n_x)$. The two signed source Jacobians have opposite signs. The complete trailer acceleration becomes $-\nabla V$ with

$$
V(\mathbf R)=\frac1{\sqrt{1+\tau_l^2}}-\frac1{\sqrt{1+\tau_s^2}}.
$$

The transverse acceleration is $-\mathbf R_\perp[g(\tau_l)+g(\tau_s)]/\sqrt{D^2-(U^2-1)\rho^2}$ where $g(r)=r/(1+r^2)^{3/2}$. Thus $V$ increases strictly with $\rho>0$ at fixed $D$. It tends to zero on the cone boundary, at its apex, and as $D\to\infty$. Negative-energy sublevel sets are compact and interior. The axial minimum is its unique global minimum. The conserved energy $\|\dot{\mathbf R}\|^2/2+V$ proves nonlinear confinement and stability of the relative equilibrium for a fixed affine leader. Changes in leader velocity produce absolute translation drift. Transverse stability of a specific finite-amplitude axial orbit is a further question about its Hill equation.

Before testing exact-orbit parameters, the [transverse Floquet instrument](../../../../../scripts/collinear-research/smooth-reception-translating-floquet.cpp) passed closed-form controls for a constant-frequency oscillator ($1.01\times10^{-13}$ for the fundamental's first diagonal entry), the time-reversed half-cycle construction ($8.69\times10^{-14}$ for the full trace), and the regular time-coordinate limits at both turning points.

Before independent direct trajectories, the [Euclidean retarded-row instrument](../../../../../scripts/collinear-research/smooth-reception-translating-direct.cpp) passed an oblique two-root fixture at $U=2$, $\mathbf R=(-2,1,0)$. The analytic wake ages $1,5/3$, absolute Jacobians $1,3/5$, and both vector acceleration components agreed within $3.34\times10^{-16}$. Both positive roots are located by bracketing the Euclidean distance equation at each kick. Its acceleration receives no input from the effective potential or the period instrument. The complete four source–receiver channels reduce rigorously to these two hits whenever the established ordering and axial-speed inequalities hold.

Before testing changed all-past histories, a [complete cubic-segment reception census](../../../../../scripts/collinear-research/smooth-reception-translating-history.py) recovered both ages and vector acceleration of the affine oblique fixture at output precision. A constructed curved emitter had a known root at $s=-1/2$ and the measured error was $2.23\times10^{-16}$. The advancing affine self and backward-to-forward channels returned zero positive-age roots.

![Derived gap acceleration, directly integrated oscillations, and transverse resonance samples for the translating pair](../../../../../content/assets/images/codex-generated/smooth-reception-translating-axial-breather.png)

### Measured periodic orbit and perturbations

Define $\beta=[E-V(D_*)]/\min[-V(D_*),(U-1)^2/2]$. At $U=2$ and $\beta=0.10$, the turning-point quadrature gives $D_*=2.5311721660$, $D_{\min}=1.6431157622$, $D_{\max}=4.0073738759$ and period $27.4770176592$. The leader travels at two, and the trailer travels at $2\pm0.2817316230$. A direct Euclidean-root integration followed 10,000 nominal periods at 1,024 time steps per period. Its maximum absolute energy discrepancy was $5.95\times10^{-11}$. The recovered outer turn differed from quadrature by less than $1.6\times10^{-9}$. Direct integrations at 256, 512 and 1,024 steps per period reduced the maximum energy discrepancy from $1.53\times10^{-8}$ to $9.51\times10^{-10}$ to $5.95\times10^{-11}$. Each acceleration evaluation independently brackets the two Euclidean roots. The nominal period sets the step size. The later turning times are measured from the velocity zeros.

With initial transverse position $(0.03,0.02)$ and transverse velocity $(0.005,0.01)$ added at the inner turn, 10,000 direct cycles remained in the negative-energy well. The maximum measured transverse displacement was $0.05854$. With only a $10^{-6}$ transverse displacement, the observed maximum was $1.484\times10^{-6}$ over 1,000 cycles. These are finite-time checks of two perturbations. The potential proves indefinite confinement under its energetic and causal hypotheses.

### Stability of each finite-amplitude axial cycle

On an axial periodic path the two transverse variational components each obey $y''+k_\perp(D(t))y=0$, with

$$
k_\perp(D)=\frac{(U-1)^2}{[(U-1)^2+D^2]^{3/2}}+\frac{(U+1)^2}{[(U+1)^2+D^2]^{3/2}}.
$$

The [parameter sweep](../../../../../scripts/collinear-research/smooth-reception-translating-grid.py) sampled $U=1.025,1.030,\ldots,6.000$ and $\beta=i/80$ for $1\leq i\leq79$. The two half-cycle resolutions used for the reported map were 1,024 and 4,096 equal turning-angle intervals. Of 78,684 cells, 177 had $|\operatorname{tr}M|-2>10^{-4}$ at the fine resolution, with the trace difference below 5% of that excess and half-cycle determinant defect below $10^{-7}$. These conditions select clearly resolved transverse growth at sampled points. The count gives no measure of all continuum instability bands.

For the $U=2$, $\beta=0.10$ example, the transverse trace is $0.3804007056$, so both transverse multipliers have unit modulus and the orbit is linearly transversely stable. An independent absolute-time integration of the variational equation by the history lane recovered $0.3804007056500$. At $U=1.885$, $\beta=0.9875$, the measured period is $654.12135229$ and the trace is $2.00479592285$, with independent absolute-time value $2.00479592286$. The predicted transverse amplification is $1.071692$ per period. In the direct two-root trajectory initialized with transverse displacement $10^{-7}$, an exponential fit over cycles 20–90 gave $1.07195$ at 16,384 steps per cycle and $1.07226$ at 8,192. The finer trajectory reached transverse displacement $1.405$ within 220 cycles while remaining bound. Linear transverse growth can therefore coexist with nonlinear confinement. The evidence does not establish nonlinear orbital stability of every finite-amplitude axial trajectory.

### Changed all-past histories

The finite-history instrument prescribed four cubic segments on $-4\leq t\leq0$ for each member and affine tails for $t<-4$. The seven signed perturbation scales were $0,10^{-4},10^{-3},0.01,-0.01,0.05,0.1$. After $t=0$, both members evolved freely. The cubic-cone census independently searched all four directed channels at 19 snapshots in each run. In every case the leader and both self channels contained zero positive-delay hits, and the trailer received two partner hits. The largest inferred subsequent gap bound was $4.01065$ and the smallest inferred permanent axial speed bound was $1.7178$.

These bounds follow from an explicit history test. Suppose the prescribed leader past has axial speed above one, its endpoint lies at the origin, and from release it coasts at $U>1$. For $s\leq0$, $X_{L,x}(s)\leq s$. For a candidate negative-energy future with maximum gap $D_{\max}(E)$, $X_{T,x}(t)-X_{L,x}(s)\geq Ut-D_{\max}(E)-s>t-s$ once $(U-1)t>D_{\max}(E)$. Earlier emissions then have no future reception. All seven measurements passed that inequality at $t=8$, had $E<0$, and satisfied $U-\sqrt{2[E-V(D_*)]}>1$. From each measured release state the known autonomous solution supplies a permanent admissible continuation under those inequalities. The initial pulse is prescribed past history. Formation during that pulse is a separate question.

## The centered pair

For a subwake mirror lobe orient $x>0$ after a contact, let $s(t)$ be the emission time of the unique partner reception, $D=t-s=x(t)+x(s)$, and $v=x'$. The complete history is subwake. There is no positive-delay self root and the unique partner source lies after the lobe's initial contact. The label accelerates as $v'=-g(D)/(1+v(s))<0$, so $v(s)>v(t)$. Since $D'=[v(t)+v(s)]/[1+v(s)]$,

$$
\frac{d}{dt}\left[\frac{v^2}{2}+\frac{1-(1+D^2)^{-1/2}}{2}\right]=\frac{g(D)[v(s)-v(t)]}{2[1+v(s)]}>0.
$$

At either contact $D=0$. Thus every complete regular returning lobe arrives with strictly more axial speed than it left with. A one-sign mirror trajectory is strictly concave toward contact, precluding a separated subwake periodic oscillation on a single side. No nonconstant subwake centered periodic mirror pair is possible. This exclusion concerns the exact subwake chart. It does not cover arbitrary superwake histories. At a transverse contact the same-time partner endpoint is excluded. The positive-delay root set is empty there, and $g(0)=0$ makes the two one-sided accelerations tend to zero when the speed stays strictly below one. The integral continuation carries velocity through contact continuously. It has no dwell, bounce or impulse.

Two distinct charts independently measured the mirror return. The reception-time chart solves one root per stage. The emission-time chart uses the independent variable $s$, the wake age $D=t-s$, and $b=(1-v(t))^2$, giving $D'=(1+v(s))/\sqrt b-1$ and $b'=2g(D)$. On a complete lobe, $C(0.1)=0.11474935$, $C(0.5)=0.74347144$ and $C(0.7)=0.96118172$. Three emission-step resolutions bracketed the first change from subwake return to an inward wake-speed event between initial contact speeds $0.7530621338$ and $0.7530621491$. These are sampled local brackets. They do not establish monotonicity of the full return map. At much larger initial contact speed the outgoing pair can separate indefinitely before turning. By the same increasing quantity, $v>0$ and $v^2>1/\sqrt{1+D^2}$ guarantee strictly positive outward speed thereafter. The refined samples bracketed a turnover-to-outward-escape transition between $0.9222663574$ and $0.9222664795$. A near-threshold integration ended at its finite horizon and was left unclassified.

### Through wake speed from a stationary past

For a centered release from $x(0)=3$ and stationary all-past histories, the post-wake instrument evolves the first finite-separation wake event, transverse coincidence, and subsequent two-source fold. The numerical continuation uses the finite positive outgoing acceleration magnitude selected by $B=a+(1+\sqrt{a/B})/a$, where $a$ is the incoming magnitude. At coincidence it evaluates every positive-delay root. The subsequent double partner root has an integrable one-sided inverse-square-root acceleration. The chosen solution is continuous in velocity through that integral and carries no velocity impulse. A finite pointwise acceleration at the double root is outside the sharp simple-root definition.

With incoming step $1/1024$, the instrument measured wake birth at $t=12.85095679$ and $x=0.02590485$, contact at $t=12.87603864$ with $v=-1.06616391$, and the fold at $t=12.87643684$ with $v=-1.06775399$. After the fold the surviving two roots reach the stationary past. Writing $z=-x$, $A=x(0)>0$, the exterior then has the exact first integral

$$
E_{\rm out}=\frac{(z')^2}{2}+\frac1{\sqrt{1+(z+A)^2}}-\frac1{\sqrt{1+(z-A)^2}}.
$$

At that entrance the measured value was $1.50745778$. Since the exterior potential is negative for $z>0$, this value leaves $z'>1$ for all subsequent time, keeps both roots in the stationary past, and gives limiting speed $\sqrt{2E_{\rm out}}=1.73635122$. This is a numerical entrance into an analytically escaping exterior for the specified continuation.

An [independent frozen-history impulse audit](../../../../../scripts/collinear-research/smooth-reception-postwake-integral.py) integrates over source times and uses the receiver-clock derivative. Its manufactured unequal-curvature fold matched an independent closed-root, receiver-time quadrature to $1.25\times10^{-16}$ before any evolved path was tested.

## Can an initially subwake pair form the translating breather?

The [two-path research instrument](../../../../../scripts/collinear-research/smooth-reception-two-path.cpp) permits different positions and velocities for the two members. It intersects every affine emission segment with each of the two receiver null clocks. It integrates the original kernel exactly over the overlap of two affine time panels and solves for the two self-consistent mean velocities on each step. The decreasing and increasing portions of each source clock are both searched. A loss of convergence or a downward crossing of wake speed stops that run. A weak numerical continuation remains subject to event-local admissibility and refinement.

Before target launches this instrument recovered held-pair impulses, both directed translating-pair impulses, an exact kernel average, and a constant-gap superwake solution. The maximum absolute error for the regular affine impulses was $2.17\times10^{-19}$. A manufactured unequal-curvature two-source fold gave absolute impulse errors $5.13\times10^{-7}$ and $1.71\times10^{-8}$ on 1,024 and 4,096 affine source panels, against an independent receiver-time quadrature. The constant-gap trajectory changed its relative gap by $8.89\times10^{-16}$ after 512 time steps.

Before the asymmetric search, six time-panel sizes reproduced the earlier two-sided stationary release with gap 6. At time step $1/8192$, the independent panel instrument placed the two wake births at $12.85095439$, coincidence at $12.87603890$, and both partner folds at $12.87643697$. The independently parameterized mirror values differ by $2.41\times10^{-6}$, $2.55\times10^{-7}$, and $1.34\times10^{-7}$, respectively. No event rule was inserted to obtain this comparison.

Before the independent [event-resolved formation calculation](../../../../../scripts/collinear-research/smooth-reception-formation-events.py), its separated affine wake and local parabolic birth-germ checks returned absolute errors of zero and $3.14\times10^{-16}$. Both directed inverses on a known quadratic emitter agreed within $2.00\times10^{-15}$. This calculation follows separate ordinary equations and continuous emission-clock inverses instead of the simultaneous affine-panel update.

Before applying its interval propagation, the binary64 outward-rounded [formation enclosure](../../../../../scripts/collinear-research/smooth-reception-formation-enclosure.cpp) checked enclosure of $1/3$, $\sqrt{2}$, the exact radial maximum $2/(3\sqrt3)$, the potential at 3, and a clock query spanning two overlapping certified source cells. It is compiled with floating-point contraction disabled. The input prefix and full source-cell bounds are a separate directed-ball calculation by the history lane.

A separate [complete root census](../../../../../scripts/collinear-research/smooth-reception-formation-census.py) inspected every cubic source cell and inverted each signed null clock. Before reading formation paths, it recovered exactly two positive ages on a translating affine pair (zero error), and both roots across a quadratic source-clock maximum strictly inside one cell (maximum error $2.23\times10^{-16}$).

**Computer-assisted formation result.** With the complete subwake pasts $x_A=0.995t$ and $x_B=6+0.995t$, the freely released pair crosses wake speed twice, exchanges order once, and approaches permanent translating longitudinal breathing. The [finite enclosure, event census, numerical controls and reproduction commands](subwake-formation-translating-breather-2026-11-23.md) give $E(15)\in[-0.253744,-0.242472]$. The [all-time root and energy bounds](smooth-capture-tail-2026-11-23.md) keep the outgoing gap between $0.8$ and $9$ and yield a nonconstant limiting periodic oscillation.

## Stationary mirror releases over a broad range

The reception-time instrument sampled 815 stationary mirror preparations with initial half-gap from $0.001$ to $100$. With step $1/2048$ and maximum reception time 30,000, 236 met the strict outward subwake escape inequality and 577 reached a first wake-speed boundary. The post-wake chart followed all 577 through a separated first self birth, coincidence, a finite-radius partner fold, and entry into an analytically escaping stationary exterior. Its inferred limiting outward speeds range from $1.71400$ to $1.79049$. The closest tested approach to simultaneous birth and coincidence occurred at initial half-gap $2.08$. At that mesh the first birth lies approximately $9.04\times10^{-6}$ from coincidence, and coincidence precedes the partner fold by $5.38\times 10^{-11}$ in absolute time. Evolving the postfold null-clock gap directly resolves the continuation without assigning a fold impulse. The outward limit for this measurement is $1.71744$. These are numerical entrances into exact escaping regions. The close event ordering and limiting speed have greater numerical sensitivity near the almost-simultaneous transition.

The other two half-gaps, $1.21$ and $1.215$, remained subwake through time 30,000. Their first measured contact speeds were respectively $0.9214051136$ and $0.9222188847$. An independent complete-lobe emission clock carried those speeds to a first wake approximately $40,770$ and $3,144,853$ time units after contact. The fine emission step was $1/2048$. Halving the previous step changed those times by about $0.03$ and $46$. The post-wake outcomes of those last two original full histories were not determined in this survey. The coarse reception-time comparison at step $1/512$ through time 5,000 gave 233 subwake escape entrances, 576 first wakes, and six horizon endpoints. The long outbound and return times show why a finite quiet interval can give a misleading impression of a centered breather.

The detailed local receipts are `axial/centered-release-screen-h2048.csv`, `axial/centered-postwake-h2048/summary.csv`, the separate near-coincidence continuation `axial/post-release-208-h2048.json`, and `axial/centered-long-lobes.csv` under `.local-data/smooth-reception-flight-2026-11-23/`. [Stationary screening](../../../../../scripts/collinear-research/smooth-reception-axial-sweep.py), [post-wake continuation](../../../../../scripts/collinear-research/smooth-reception-postwake-sweep.py), and [source-clock integration](../../../../../scripts/collinear-research/smooth-reception-emission-lobe.cpp) reproduce those three stages. The refined post-wake cohort receipt listed one unresolved clock evaluation at $2.08$ before the final direct-clock correction. Its separate receipt supplies the corrected result for that same initial case and step.

**Computer-assisted nonuniqueness result.** A tuned pair released from rest at opposite positions reaches coincidence exactly at its first wake-speed arrival. From that same history the selected equation admits at least four distinct continuous-velocity trajectories. Either member can emerge below or above wake speed. Two choices preserve mirror symmetry and two break it. [Stationary release and four continuations](stationary-simultaneous-contact-nonuniqueness-2026-11-23.md).
