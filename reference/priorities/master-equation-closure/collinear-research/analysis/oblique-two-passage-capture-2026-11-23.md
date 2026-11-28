# Capture from an oblique approach through two zero-age passages

**Derived with numerical interval enclosures.** Under `smooth-short-range/v1` with $K=c_f=1$, a member arriving from infinite separation with a nonzero asymptotic transverse velocity can pass a like-polarity member and remain bound to the oppositely polarized leader. In the explicit example, $A$ and $C$ have one polarity and $B$ has the other. First $B$ passes $A$ at $t=0$. Then $C$ passes $A$ at $t=3$. No finite-age reception fold is required. The new pair has bounded relative motion for all future time. Exact periodicity of its oblique motion has not been established. [Axial preparation and comparison](../../../../../scripts/collinear-research/smooth-collinear-triad-two-passages.py)

| Quantity | Bound |
|---|---:|
| $C$'s contact velocity at $t=3$ | $(29/8,1/64,0)$ |
| Contact direction to the common axis | $0.2469630^\circ$ |
| Ancient asymptotic $v_{C,x}$ | $4.04053$ to $4.04214$ |
| Ancient asymptotic $v_{C,y}$ | $-0.000031394$ to $-0.000029440$ |
| Ancient direction to the axis, laboratory frame | $0.00041730^\circ$ to $0.00044518^\circ$ |
| Ancient direction to the axis relative to $B$ | $0.0057741^\circ$ to $0.0061912^\circ$ |
| Outgoing $B,C$ pair integral | $-0.1901752151$ to $-0.1901752149$ |
| Outgoing $B,C$ longitudinal separation | Below $10.517$ |
| Speed of $A$'s recession along the axis relative to $B$, after $t=83$ | $1.12736$ to $1.35869$ |

Rotating the entire construction about the longitudinal axis carries it to every transverse azimuth, by Euclidean symmetry of the delayed reception law. The initial and final pair have different members. The full two-passage preparation specifies an exact spatial coincidence at each crossing. The angular example does not establish capture at nonzero impact parameter.

## Geometry through the two passages

Let $U=5/2$, $W=15/4$ and $V=29/8$. Before $t=0$, $A$ coasts at $U$ and $B$ approaches $A$ from behind on the known axial positive-energy branch. After their coincidence at the origin, $B$ coasts at $W$ and $A$ receives its two causal emissions. At $t=3$, $A$ has longitudinal lag $3.9839593368$ behind $B$. Set $X_C(3)=X_A(3)$ and $v_C(3)=(V,1/64,0)$. Integrating the rear member backwards determines its approach. After the coincidence, $C$ receives $B$, while $A$ receives $B$ and $C$. The longitudinal velocity of each member remains above one, so a member receives no positive-age hits from itself or any member behind it.

**Derived.** In the common plane write a directed ray as $X_r(t)-X_e(s)=d n$, $d=t-s>0$. Along a simple ray the source clock obeys

$$
\frac{ds}{dt}=\frac{1-n\cdot v_r}{1-n\cdot v_e}.
$$

The ray direction has transverse component $n_y=(y_r-y_e)/d$. Its longitudinal component is the tracked sign times $\sqrt{1-n_y^2}$. A finite interval calculation evolves the receiver, age, and source state at the emission, with the latter multiplied by the source clock derivative. When a source crosses the first passage in emission time, the calculation uses that clock itself as the independent variable to reach $s=0$. Both source paths pass through the exact origin there. The two switches occur at separate receiver times because the two directions differ. The longitudinal ordering during free motion, nonvanishing clock denominators, and forward emission clocks are checked on the finite intervals. [Validated ray calculation](../../../../../scripts/collinear-research/smooth-oblique-two-passages-enclosure.py)

At $T=3$ the two young ages vanish. Put $t=T+\delta\tau$, $\delta=\pm1$, and $d=\tau\lambda$. The source and receiver secant velocities from their common point at $T$ are $\bar v_e,\bar v_r$. With $a=|\bar v_e|^2-1$, $b=\delta\bar v_e\cdot(\bar v_r-\bar v_e)$ and $c=|\bar v_r-\bar v_e|^2$ the positive scaled ages solve

$$
a\lambda^2+2b\lambda+c=0.
$$

**Derived and enclosed.** On each side the discriminant is strictly positive, the two scaled ages stay separated and both transmitter factors stay separated from zero. The contribution of either young ray vanishes proportionally to $\tau$. In this cone of directions the derivative of the direction with respect to receiver position is at most a constant times $1/d$, and the smooth kernel supplies a factor of $d$. The combined spatial derivative is bounded. This gives a unique ordinary local continuation from the specified crossing velocity by the integral equation on each side. The enclosure uses a local acceleration bound of eight per Cartesian component. The secant bounds yield both age intervals and return strictly smaller acceleration bounds, closing the local continuation. The arriving ages are strictly positive away from $T$ and are excluded at $T$ itself.

To check completeness, take the computed negative-$n_x$ short ray of age $d_s$. Every positive-$n_x$ root has age greater than $d_s$, since the emitter's $x$ coordinate increases with emission time. Differencing the two emission positions gives

$$
|n_y|\leq \max\!\left(|n_{s,y}|,\sup|v_{e,y}|\right)=\eta
$$

at every such root. If $\sup|v_{e,y}|<1$ and $v_{e,x,\min}\sqrt{1-\eta^2}-\eta\sup|v_{e,y}|>1$, the transmitter factor is positive at every negative-$n_x$ root and negative at every positive-$n_x$ root. Each sign of $n_x$ occupies a single interval of possible ages. Two distinct simple crossings with the same crossing orientation on that interval would require another crossing of opposite orientation. Thus at most one of each type is possible. The finite tubes bound $|n_{s,y}|<0.65$ for the incoming axial sources and $<0.86$ for outgoing $C$. The latter has $v_{C,x}>3.566$ and $|v_{C,y}|<0.184$ whenever it can emit to $A$. At a positive age a zero-$n_x$ root is excluded by the same short-ray bound, since its age also exceeds $d_s$. These checks account for all positive-age arrivals in the supported construction.

## Infinite tails

**Derived.** The outgoing $B,C$ pair has a conserved integral $E=|v_C-We_x|^2/2+P$. If $D=Wt-x_C$ and $Y=y_C$, put $H=\sqrt{D^2-(W^2-1)Y^2}$, $d_l=(WD+H)/(W^2-1)$ and $d_s=(D^2+Y^2)/(WD+H)$. The primitive is $P=(1+d_l^2)^{-1/2}-(1+d_s^2)^{-1/2}$. At fixed $D$ it increases with $|Y|$, and it vanishes on the cone edge. On the axis $P\geq-2/D$, by integrating the derivative of $z/\sqrt{D^2+z^2}$ from $W-1$ to $W+1$. Negative $E$ keeps the motion inside the two-root cone, bounds $D$ by $-2/E$, and bounds the transverse speed by $\sqrt{2(E-P_{\min})}<0.184$. Longitudinal speed remains above wake speed. [Coasting-pair nonlinear bound](../../analysis/nonlinear-stability-translating-breather-2026-11-23.md)

For the incoming tail at $t=-131072$, $C$ is more than $38310$ behind $B$ and more than $202163$ behind $A$. The ancient $B$ speed is between $W$ and $3.750010$ from the axial positive-energy integral. For the outgoing tail at $t=83$, $A$ has lag $102.7833$ from $B$ and transverse coordinate $-7.3315$. In this second tail the first-exit box takes $1.08<D'_A<1.6$ and $-0.21<y'_A<0$. At its initial edge $A$ lies below the entire transverse range of $C$. Thus the repulsive $C$ rows push $A$ downwards, and the attractive $B$ rows push it upwards. Treating the signs separately makes the tail bound substantially sharper.

The [tail instrument](../../../../../scripts/collinear-research/smooth-oblique-capture-tails.py) bounds each Cartesian impulse directly. If the longitudinal separation grows at rate at least $g$ from $L$, a row with $|a|\leq C_2/(L+g u)^2$ has total impulse at most $C_2/(gL)$. If $|a_y|\leq C_3(Y_0+w u)/(L+g u)^3$, its integrated transverse magnitude is at most $C_3[Y_0/(2gL^2)+w/(2g^2L)]$. Here $u$ denotes nonnegative elapsed time on either tail. The constants follow from the cone normals. If $|n_y|\leq k(v-n_x)$ with $kv<1$, the positive and negative branches have $|n_x|\geq m_+$ and $|n_x|\geq m_-$ respectively, where

$$
m_\pm=\frac{\sqrt{1-k^2(v^2-1)}\,\pm k^2v}{1+k^2}.
$$

If the source has longitudinal speed at least $v_0$ and transverse speed at most $b$, then $|J_+|\geq v_0m_+-1-b\sqrt{1-m_+^2}$ and $|J_-|\geq1+v_0m_--b\sqrt{1-m_-^2}$. The ray ages are at least $L/(v-m_+)$ and $L/(v+1)$ on the two branches. For the ancient sources these bounds use their actual speed intervals. For the outgoing $C$ source write $x_C(s)=Ws-D_C(s)$, use $v=W$, and subtract the uniform $D_C$ cap from the receiver's lag. At the emission where the longitudinal coordinates coincide the transverse chord is shorter than the age since $kv<1$. This gives one root on each side, and the opposite signs of the two transmitter factors exclude extras.

The resulting velocity bounds improve the assumed first-exit boxes strictly on both tails. The old lateral velocity stays strictly negative and its acceleration is integrable, so the laboratory incoming direction is genuinely oblique at infinity. The outgoing third member keeps separating indefinitely. At the independent Cartesian terminal checks, all ten reported clock, coordinate and velocity values lay inside the validated intervals. [Independent direct Cartesian rays](../../../../../scripts/collinear-research/smooth-oblique-two-passages.py)

**Reproduction.** Run each script's `--controls` before the target. For the interval computation use `--transverse 0.015625 --branch past --end 131072 --order 14 --birth-bits 50` and `--transverse 0.015625 --branch future --end 80 --order 18 --birth-bits 64`. Pass the saved outputs as `--past` and `--future` to the tail instrument. The future endpoint is elapsed time 80 after the second crossing, hence $t=83$. For the separate Cartesian check use `--transverse 0.015625 --past 131072 --future 80 --tol 2e-12`. Receipts are under `.local-data/smooth-six-hour/pair/oblique/`. A finite-age uncounted ray, loss of a transmitter or clock sign, nonnegative outgoing pair energy, or an ancient transverse-velocity interval containing zero would defeat the corresponding claim.

## A second incoming angle and the wider screen

**Derived with numerical interval enclosures.** Contact transverse velocity $1/32$ also gives capture from infinity. The asymptotic incoming laboratory direction is $0.0080617^\circ$ to $0.0083468^\circ$ from the axis. Relative to the ancient $B$ velocity it is $0.10481^\circ$ to $0.10901^\circ$. The contact direction is $0.49392^\circ$. The outgoing $B,C$ integral is $-0.1898090041$, and the longitudinal lag is bounded by $10.538$. From $t=83$ onward, $A$'s longitudinal recession speed from $B$ remains between $1.20637$ and $1.23726$. Its transverse velocity remains between $-0.25734$ and $-0.21887$. Each bound applies at every transverse azimuth after rotating the entire assembly.

![Encounter trajectories and the captured member’s motion at transverse contact velocity 1/32](../../../../../content/assets/images/codex-generated/smooth-oblique-two-passage-capture.png)

The left panel shows the independent Cartesian trajectories from local encounter time $-24$ to $16$, clipped to the displayed spatial window. The right panel follows $C$ for 400 time units after the second passage. A white point marks that passage. The enclosures support persistent binding; the plotted footprint alone does not establish a periodic orbit. [Figure generator](../../../../../scripts/collinear-research/smooth-oblique-capture-figure.py)

The larger deflection benefits from keeping both signed sources when bounding the far impulse. Put $x=1/D_A$, $r=Y_A/D_A$ and $p=D'_A>0$. For a source at its emission with lag $Q$ and transverse coordinate $Z$, set $a=1-Qx$ and $b=r-Zx$. The normalized ages $\lambda=d/D_A$ follow the same coasting quadratic as above using $a,b$. The true transmitter factor differs from its coasting counterpart by at most the local bound on $|v_C-We_x|$. The [reciprocal-lag tail calculation](../../../../../scripts/collinear-research/smooth-oblique-capture-far-cone.py) splits the allowed $C$ positions by pair energy, and encloses each ray independently over those positions. It subtracts the $C$ rows from the $B$ rows before integrating the normalized Cartesian acceleration over $0\leq x\leq1/D_A(83)$. If the proposed velocity box bounds $y'_A/p$ by an interval $I$, then $r$ is enclosed by $(x/x_0)r_0+(1-x/x_0)I$. Across 64 reciprocal-lag intervals and 32 transverse-ratio intervals per slice, the integrated changes improve the entire proposed velocity box strictly. The value of each nonzero-age root is checked against a region whose short and long transmitter factors stay on opposite sides of zero. This proves the forward bound to infinite time.

For reproduction, use the same finite-arc commands with transverse velocity $0.03125$. Send the past receipt alone to the original tail instrument. Send the future receipt to the reciprocal-lag program with `--pmin 1.16 --pmax 1.30 --wmin -.28 --wmax -.18`. The retained receipts are `past32-final.json`, `future32-final.json`, `past32-tail.json` and `future32-tail-tight.json`.

**Measured.** The independent two-source Cartesian shooting instrument also screened larger specified contact angles with past endpoint $-131072$ and future endpoint $163$. The table gives the first trial points where its minimum cone residual rose through zero within the numerical resolution. For $1/16$, the calculation below independently verifies that the two outgoing rays disappear. The larger two speeds have screening measurements only. The long-time fate after the first fold is open in all three cases.

| Contact transverse speed | Incoming sweep | Outgoing sweep |
|---|---|---|
| $1/16$ | Ordinary from infinite past | Verified first finite-age $C\to A$ fold at $t=31.18998$, age $8.76568$ |
| $1/8$ | $B\to C$ trial at $t=-4.01562$, age $0.49511$ | $C\to A$ trial at $t=11.81038$, age $2.72782$ |
| $1/4$ | $B\to C$ trial at $t=0.54800$, age $0.94044$ | $C\to A$ trial at $t=6.56705$, age $1.21916$ |

## First finite-age fold at contact transverse speed 1/16

**Derived with interval enclosures.** At contact velocity $(29/8,1/16,0)$, the incoming history extends to infinite separation. The ancient laboratory velocity has $4.13721<v_{C,x}<4.13845$ and $-0.005256<v_{C,y}<-0.005120$. Its angle from the axis is $0.0708927^\circ$ to $0.0727820^\circ$ in the laboratory, or $0.75523^\circ$ to $0.77760^\circ$ relative to the ancient $B$. The two zero-age passages occur as above. The wider ancient ray bound $|n_y|<0.9625$ for the axial $B$ source suffices because $v_{B,x}\geq 15/4$ and $(15/4)\sqrt{1-0.9625^2}>1$. On the incoming ancient tail, the longitudinal gaps already exceed $50905$ to $B$ and $214758$ to $A$ at $t=-131072$. The impulse bounds enclose a genuine oblique approach.

The first finite-age change of reception count is the disappearance of both $C\to A$ receptions. Write $r=X_A(t)-X_C(s)$ and $F(t,s)=|r|^2-(t-s)^2$. The following enclosures hold for the continuous trajectories approaching the event.

| Quantity | Outward bound |
|---|---:|
| Reception time $t$ | $31.1899834327994$ to $31.1899834330322$ |
| Emission time $s$ | $22.4243007671$ to $22.4243007735$ |
| Age $t-s$ | $8.7656826593$ to $8.7656826659$ |
| Source curvature of the residual $F_{ss}$ | $24.56501$ to $24.56752$ |
| Reception-time derivative $F_t$ | $4.86518$ to $4.89920$ |
| Emitter acceleration $(a_{C,x},a_{C,y})$ | $(0.0097646799\ldots0.0097646805,\ 0.0040826473\ldots0.0040826475)$ |

The event is a double root in emission time, crossed transversely as reception time advances. Its age is strictly positive and both components of the emitter acceleration are positive. The two ordinary $B\to A$ arrivals persist at the event. A rule for continuing the full trajectories through the singular reception, and the final fate of all three members under such a rule, remain open here.

**Proof.** The $B,C$ integral encloses the emitting $C$ path in $3<Q<9$, $|Y_C|<1$, where $Q=Wt-x_C$. Subdividing this region bounds $|v_C-We_x|<0.224986$ and $|a_C|<0.105338$. Until $t=20$ the signed Cartesian ray branches keep distinct longitudinal signs. Farther along, their longitudinal signs can agree. Evolving the full chord $n_x=W+(Q-D_A)/d$, $n_y=(Y_A-Y_C)/d$ and tracking the sign of $1-n\cdot v_C$ follows each root even when its emission clock reverses. For any $C$ root, $d\leq (D_A-3)/(W-1)$. The same bound applies to $|r_x|$ between any two such roots because $x_C(s)$ increases throughout. With $|r_y|\leq |Y_A|+1$, the shell gives $F_{ss}=2(|v_C|^2-1-r\cdot a_C)>0$ on that entire intervening interval. Three distinct roots would contradict strict convexity. Emissions before the second passage cannot reach $A$ from $C$ after it, because the longitudinal displacement across their coincidence exceeds the elapsed time. This accounts for every $C$ arrival. The ordinary interval calculation follows the two roots through $t_0=31.1899834$. [Cartesian ray continuation](../../../../../scripts/collinear-research/smooth-oblique-curved-fold.py)

Let the two emission times at $t_0$ have gap $g$, with intervening minimum $H(t)=F(t,\sigma(t))$. On a local box the calculation verifies $0<m\leq F_{ss}\leq M$ and $0<h\leq F_t$. Comparing the function with the two extreme constant-curvature quadratics through its zeros gives $mg^2/8\leq-H(t_0)\leq Mg^2/8$. The derivative $H'=F_t$ has a positive lower bound, so the minimum reaches zero in finite time provided the trajectory stays inside the box. The bounds $|F_s|\geq m\sqrt{2(-H)/M}$ and $|1-n\cdot v_C|=|F_s|/(2d)$ make the sum of the two singular acceleration magnitudes at most $C/\sqrt{-H}$, where $C$ is bounded on the local box. Their accumulated velocity change up to the fold is at most $2C\sqrt{-H(t_0)}/h$. Adding the bounded $B$ contribution gives total velocity change less than $1.053\times10^{-5}$ against a box margin greater than $1.1438\times10^{-4}$. The enclosure for $\sigma'=2(v_A\cdot v_C-1)/F_{ss}$ keeps the minimum and both roots within the stated source domain. These strict bounds close the first-exit argument. Positive $F_t$ means the minimum crosses toward the side with zero roots. [Interval minimum and singular impulse calculation](../../../../../scripts/collinear-research/smooth-oblique-fold-minimum.py)

**Independent measurement.** A Cartesian delay search brackets the early and late roots on either side of the cone minimum directly and integrates receiver acceleration with DOP853. With relative tolerance $3\times10^{-13}$ its final accepted time was $31.189983432931093$, inside the independent interval event enclosure. Its stop reason was that the required step had fallen below floating-point spacing. At $t=31.1899$ direct reconstruction gives longitudinal ray components $0.28365$ and $0.28805$ with opposite transmitter factors. An implementation that fixes the sign of the longitudinal normal to the branch label would lose a regular ray before the fold. The interval event certificate depends on the real curved emitter path and the integrated singular acceleration up to the fold. The production affine-emitter step guard covers a different class.

**Reproduction.** Run the controls for the finite-arc and tail programs above, the Cartesian ray continuation, and the interval minimum. The two latter controls use an inclined Pythagorean chord and independently differentiated affine and constant-acceleration cone polynomials. Run the finite-arc program with `--transverse 0.0625 --branch past --end 131072 --order 16 --birth-bits 52` and pass its output to the incoming tail calculation. Run the Cartesian ray continuation with `--end 31.1899 --order 20 --birth-bits 64 --local-steps 20`, save the section, then use `--resume-section` with its path and `--end 31.1899834 --order 20`. Pass the final section to the minimum instrument with `--section`. For the independent measurement, use `--transverse 0.0625 --branch future --future 35 --tol 3e-13` with the original Cartesian delay search. The retained local receipts are `past16-candidate.json`, `past16-tail.json`, `fold16-section.json`, `fold16-section-tight.json`, `fold16-event-tight.json` and `fold16-direct-tight.json`. A third positive-age $C$ root, nonpositive curvature or minimum-crossing rate in the verified region, or failure of the integrated impulse to remain within its allowance would defeat this classification.
