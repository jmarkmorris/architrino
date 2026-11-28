# A freely evolving pair enters permanent longitudinal breathing from subwake histories

**Computer-assisted result.** Use the [smooth spatial response with sharp reception times](../../equation-variants/smooth-short-range/definition.md), with opposite polarities and $c_f=K=\ell=1$. Prescribe the complete histories $x_A(s)=0.995s$, $x_B(s)=6+0.995s$ for $s\le0$. Release both members at zero. They cross the wake speed separately, exchange their order once, and enter a permanent translating bound motion. Their separation approaches a nonconstant periodic function with two distinct positive turning gaps. These histories coast under preparation up to zero. All later accelerations come from the selected master-equation rows. A continuous velocity and locally integrable acceleration determine the event passage.

The proof joins an [outward-rounded first event and overtaking calculation](smooth-reception-delay-analysis-2026-11-23.md#independent-event-audit-of-formation-from-initially-subwake-histories), the finite interval enclosure below, and an [all-time trapping and phase argument](smooth-capture-tail-2026-11-23.md). The same interval argument covers the explicit rectangle of collinear initial gaps and drifts given below. Inputs displaced from the common axis need separate coverage.

## What happens at each reception

Let $W_i=x_i-t$, $H_i=x_i+t$ and $j=1-0.995=1/200$. A forward-normal arrival in one dimension equates the two $W$ coordinates, and a backward-normal arrival equates the two $H$ coordinates. The strictly past root counts below are valid in the open intervals between the indicated events. The counts include the complete remote histories.

| Event or interval | $A\leftarrow A$ | $A\leftarrow B$ | $B\leftarrow A$ | $B\leftarrow B$ |
| --- | ---: | ---: | ---: | ---: |
| Release through the first birth | 0 | 1 | 1 | 0 |
| First birth through overtaking | 1 | 1 | 1 | 0 |
| Overtaking through second birth | 1 | 1 | 3 | 0 |
| After the second birth | 1 | 1 | 3 | 1 |

The first self root appears when $A$ crosses speed one while accelerating. Its emitter time subsequently passes back through zero. At overtaking, two recent partner roots begin on $B$; the zero-age endpoint itself is excluded. Both emitters have nonsingular directed denominators there, and each new acceleration tends to zero as its age tends to zero. The older forward partner row on $B$ survives overtaking. The single partner row on $A$ switches orientation at contact. When $W_A=6$ it reaches $B$'s pre-release affine branch. $A$ then receives two forward rows from the remote past.

At its own upward crossing, $B$ acquires one forward self root with finite nonzero one-sided acceleration. The three partner arrivals are already present at that crossing. The [independently implemented source-time audit](../evidence/smooth-reception-subwake-capture-audit.py) measures their emission times as approximately $-1121.772$, $3.703618$ and $6.848937$. As the new self emitter time retreats through zero, $W_B$ reaches exactly 6. Thereafter four rows reach $B$ and two reach $A$. No finite-radius partner fold is traversed on this history. In particular, an old and a young forward receipt from the same partner coexist with one backward receipt.

The two independent interval instruments enclose the following physical times. The wider decimals in this table round the certified bounds outwards.

| Event | Time enclosure | Additional enclosure |
| --- | ---: | --- |
| First upward crossing of $A$ | $[0.10559165797,0.10559165831]$ | Incoming acceleration $[0.04735458848,0.04735458849]$, outgoing $[22.14123535,22.14123537]$ |
| Overtaking | $[3.9064360785,3.9064361901]$ | $v_A\in[2.83012398,2.83012406]$, $v_B\in[0.99445737608,0.99445737611]$ |
| Both of $A$'s sources in the affine past | $[3.9198425406,3.9198426537]$ | $W_A=6$, $v_A\in[2.35969211,2.35969226]$ |
| Upward crossing of $B$ | $[8.75329887,8.76486515]$ | $W_B\in[5.60814841,5.60970956]$, incoming acceleration $[0.03967742,0.03981082]$ |
| $B$'s self emitter enters its affine past | $[9.12753390,9.14554592]$ | $W_B=6$, $v_B\in[2.30612340,2.30811357]$ |

## Finite enclosure after overtaking

Write $f(r)=r/(1+r^2)^{3/2}$ and $g(r)=1/\sqrt{1+r^2}$. The first-stage source atlas supplies outward enclosures for the two clocks, time, and velocity over every relevant full emission interval on $A$. When both of $A$'s emitters have reached the affine past, its first integral is
$$
\frac{(v_A-0.995)^2}{2}+g(t+W_A/j)-g(t+(W_A-6)/j)=C_A.
$$
It encloses $v_A$ as a function of $(t,W_A)$. Extending the atlas with $W_A'=v_A-1$ checks $2.15<v_A<2.5$ throughout that extension. A recent forward source for $B$ solves $W_A(s_+)=W_B(t)$, and a recent backward source solves $H_A(s_-)=2t+W_B(t)$. For each interval query the [second-stage instrument](../../../../../scripts/collinear-research/smooth-reception-formation-enclosure.cpp) takes the hull over every full source cell whose certified clock bounds overlap the query. Checks on the first and last source levels establish coverage. The three-partner acceleration on $B$ is
$$
P(t,w)=-\frac{f(t+w/j)}j-\frac{f(t-s_+)}{v_A(s_+)-1}
       +\frac{f(t-s_-)}{1+v_A(s_-)},\qquad w=W_B(t).
$$

Between overtaking and $B$'s first wake, interval Picard steps enclose $w'=v_B-1$ and $v_B'=P$. The acceleration remains strictly positive on the full candidate bracket for the first zero of $v_B-1$. The leader moves faster than the trailer on every postcontact slab in this calculation. The complete affine past, the decreasing subwake clock on $B$, and the two monotone source clocks after $A$'s first birth fix the corresponding row counts. The precontact source slopes enter through the first-stage atlas and scalar evolution of $B$.

Let $b$ denote the actual second birth. On the newborn self branch use the emission coordinate $q=b-s_{\rm self}$, the receiver-time increment $\tau=t-b$, the receiver-clock increment $\gamma=W_B(t)-W_B(b)$, the incoming source factor $J(q)=1-v_B(b-q)$, and $Y=(v_B-1)^2$. The null equation gives $\gamma'=J$, and cancellation of the source Jacobian gives
$$
\tau'=\frac{J}{\sqrt Y},\qquad
Y'=2 f(q+\tau)+2J P(b+\tau,W_B(b)+\gamma).
$$
Here the prime denotes differentiation with respect to $q$. At the endpoint $q=0$, $J/q$ tends to the independently enclosed positive incoming acceleration $a$. If $C$ is the outgoing acceleration, the [local increasing-speed self-birth theorem](smooth-reception-delay-analysis-2026-11-23.md) supplies the regular germ. In variables $\zeta=\tau/q$ and $h=\sqrt{Y}/q$, its limiting trace satisfies
$$
h=\sqrt{aC},\qquad h^2=1+a^2+a/h,\qquad \zeta=a/h .
$$
The positive root is unique. The interval calculation places this trace strictly inside $0.018\le\zeta\le0.065$, $0.985\le h\le1.055$. For $0<q\le1/64$ the logarithmic-$q$ equations point inward on all four faces. The minimum positive face margin exceeds $0.01960$, and the maximum negative one is below $-0.02445$. The source factor $J/q$ is bounded by interval incoming accelerations on the corresponding known history. Integrating in $q$ beyond this rectangle checks every Picard tube through the uncertain endpoint $q=b$. The leader-trailer gap stays greater than $6.0401$ throughout the newborn chart.

The exact identity $W_B=6$ holds at $s_{\rm self}=0$. From there use $w=W_B$ as the independent variable. The evolution is
$$
\frac{dt}{dw}=Y^{-1/2},\qquad
\frac{dY}{dw}=2\left[P(t,w)+\frac{f(t+(w-6)/j)}j\right].
$$
The positive self row has the same kernel as each partner row. Every complete interval advances with $Y>0$, $W_A>W_B$, strictly past source coverage, and bounded denominators. The final time enclosure includes every candidate step through $t=15$ and advances completely beyond that time.

## Entrance to the permanent oscillation

Define $D=x_A-x_B$, $p=v_A-v_B$, $u=v_A$, $z=x_A-0.995t-6$, and $E=p^2/2+g(D/(u-1))-g(D/(u+1))$. The $1/32768$ enclosure gives the following outward bounds.

| Quantity | Certified interval or bound |
| --- | --- |
| $W_A(4)$, $W_A(7)$, $W_A(9.375)$ | $[6.09915,6.09922]$, $[9.60580,9.60587]$, $[12.37459,12.37465]$ |
| Maximum $W_B$ through $9.375$ | $<6.33893$ |
| Minimum $v_B$ between $9.375$ and $15$ | $>2.38330$ |
| $z(7)$ and $z(15)$ | $[3.64080,3.64087]$, $[13.00555,13.00562]$ |
| $W_A(15)$ and $W_B(15)$ | $[18.93055,18.93062]$, $[14.62417,14.70484]$ |
| $v_A(15)$ and $v_B(15)$ | $[2.16542659,2.16542676]$, $[2.56522817,2.58628426]$ |
| $D(15)$ and $p(15)$ | $[4.22572,4.30644]$, $[-0.42086,-0.39980]$ |
| $E(15)$ | $[-0.253744,-0.242472]$ |
| Limiting leader speed from $C_A$ | $[2.16532289383,2.16532305709]$ |

The first stage bounds $A$'s initial front by zero before its first crossing and makes it increasing thereafter. Thus $W_A(4)$ and $W_A(9.375)$ bound the corresponding early maxima. The front of $B$ decreases until its own birth and increases afterwards. The postbirth slabs also check the maxima directly. All hypotheses of the [permanent tail estimate](smooth-capture-tail-2026-11-23.md#sufficient-entrance-bounds) hold. That estimate bounds the total later energy change by $0.01612$, keeps the gap strictly inside $(0.8,9)$, and puts the limiting energy strictly above the potential minimum and below escape. The finite-time enclosure and infinite-time estimate concern the same prepared history and the same six signed causal contributions.

## Independent measurements and reproduction

The [two-path affine-panel calculation](../../../../../scripts/collinear-research/smooth-reception-two-path.cpp) evolves all four source-target channels together by integrating each overlapping source panel. A separate [event-time calculation](../../../../../scripts/collinear-research/smooth-reception-formation-events.py) follows explicit smooth segments and the newborn source clock. The latter locates the two births at $0.10559165814$ and $8.75934758669$, and overtaking at $3.90643613009$. At the second birth its outgoing acceleration is $26.18262688$. An independent event calculation in the [history audit](smooth-reception-delay-analysis-2026-11-23.md#independent-event-audit-of-formation-from-initially-subwake-histories) gives $8.75934751$ for the same birth. The [all-root reconstruction census](../../../../../scripts/collinear-research/smooth-reception-formation-census.py) also checks the count changes and the two different signs of the regular partner emissions. These are floating-point measurements. The mathematical certificate instead uses proofs of root coverage, outward enclosures and strict tail margins.

From the repository root use the shared Python environment. The first stage's independent controls enclose $\log 2$, the integral of $x^2$ and the harmonic initial-value problem. The second tests interval operations, the kernel maximum, the potential and an overlapping clock query. Run the controls before their targets. The exact compiler options below preserve the elementary-operation rounding used by the second instrument.

```sh
py="${AAA_VENV:-../.venv}/bin/python"
src=scripts/collinear-research
prefix=reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-capture-enclosure.py
raw=.local-data/smooth-reception-flight-2026-11-23
build=.tmp/smooth-reception-flight-2026-11-23/axial
mkdir -p "$raw/axial" "$raw/history" "$build"
"$py" "$prefix" known --output "$raw/history/capture-enclosure-known.json"
"$py" "$prefix" prefix --control "$raw/history/capture-enclosure-known.json" --output "$raw/history/capture-enclosure-tight.json" --bins 8192 --refine 6 --envelope "$raw/history/capture-enclosure-A-source-tight.json"
clang++ -O3 -ffp-contract=off -std=c++17 "$src/smooth-reception-formation-enclosure.cpp" -o "$build/enclosure"
"$build/enclosure" --controls
"$py" "$src/smooth-reception-formation-certificate.py" --entry "$raw/history/capture-enclosure-tight.json" --source "$raw/history/capture-enclosure-A-source-tight.json" --probe "$build/enclosure" --divisor 32768 --out "$raw/axial/formation-certificate-tight-32768.json"
```

The receipt identifies both first-stage inputs by SHA-256 and records the second-stage bounds. Retained independent cell widths of $1/8192$, $1/16384$, and $1/32768$ all pass the explicit entrance inequalities. Each C++ arithmetic operation in the interval field is followed by outward rounding, including square roots. All independent mesh-coordinate increments in the stated run are binary dyadic fractions. A missed monotonic root branch, an inconsistent first-stage atlas, an unbounded event trace, a failed Picard inclusion, or a failed tail entrance test invalidates the affected inference. The EOM solver's production support for these singular transitions is a separate question.

## An explicitly enclosed initial-data neighborhood

**Computer-assisted result for a continuum.** Take an initial gap $d_0\in[5.99999,6.00001]$ and common drift $W\in[0.99499999,0.99500001]$. All parameter pairs in the rectangle lead to permanent breathing. Its open interior has full widths $2\times10^{-5}$ in initial gap and $2\times10^{-8}$ in initial drift. The bounds come from a joint interval computation across the full rectangle. A finite grid can give independent measurements at its sample points.

The parameterized first stage encloses the first overtaking in $[3.90641248,3.90645980]$. It encloses the entry of $A$'s remaining recent partner root into the remote affine past in $[3.91981868,3.91986653]$. In the second stage $j=1-W$ and each of $W$ and $d_0$ ranges over the entire declared interval. The source query, ancient ages, first integral and exact trailer boundary $W_B=d_0$ all retain those uncertainties. In the final clock coordinate use $W_B-d_0$ as the dyadic independent variable. The second birth lies in $[8.75080,8.76718]$. At time 15, $D\in[4.21090,4.32050]$, $p\in[-0.42466,-0.39619]$, $E\in[-0.255667,-0.240398]$, $z>13.00529$, and the limiting leader speed lies in $[2.16530451,2.16534143]$. All front, ordering and source-count inequalities above pass.

The all-time estimate extends directly. Uniformly for $5.99\le d_0\le6.01$ and $0.00499\le j\le0.00501$, the old leader rows obey $|u'|\le 2jd_0/z^3<0.061/z^3$ for $z=x_A-Wt-d_0$. The old-row relative acceleration is at most $0.122/(z-D)^3$. The speed variation over an eight-unit sampled flight is bounded by $0.488/[3.4+1.15(t-15)]^3$. Inserting those constants into the [tail integration](smooth-capture-tail-2026-11-23.md#trapping-the-relative-motion) gives
$$
|E(t)-E(15)|\le
0.75\left[\frac{0.99(0.488)}{2(1.15)(3.4)^2}+\frac{0.122}{2(1.15)(12.85-9)^2}\right]
+\frac{0.46(0.061)}{2(1.15)(12.85)^2}<0.016386 .
$$
The boundary energy margin and speed margin remain strict. Both old intercepts have front less than 7, and the initial leader and trailer are separated by less than 6.01. The same causal-root exclusions and finite-age bounds hold for every point in the stated rectangle.

Use the first-stage command above with `--gap-half-width 0.00001 --drift-half-width 0.00000001` and the output names `capture-enclosure-rectangle-1.json` and `capture-enclosure-A-source-rectangle-1.json`. Pass those two files to the same certificate driver and write `formation-certificate-rectangle-1.json`. Both input files declare the same interval bounds. The driver verifies those declarations before loading the full source atlas.

A wider single interval takes $d_0\in[5.9999,6.0001]$ and $W\in[0.9949999,0.9950001]$. Its finite enclosure gives $E(15)\in[-0.274942,-0.216626]$, $D(15)\in[4.04578,4.46527]$, $p(15)\in[-0.46713,-0.35923]$, $z(7)>3.63972$, $z(15)>13.00301$, and $U_\infty\in[2.16514003,2.16550592]$. Use the tighter bootstrap $|p|<0.65$, $0.8<D<9.25$, $u>2.16$. The longest flight remains shorter than eight because $9.25/(2.16-1)<8$. The exact leader integral gives $u\ge U_\infty$ while its ancient-row chart remains in force. Using the measured *interval lower bounds* on $z(7)$ and $z(15)$ in the preceding exact estimate, replacing $0.75$ by $0.65$ and $9$ by $9.25$, gives an all-time energy allowance below $0.012827$. Thus $E\in[-0.287768,-0.203800]$. The outer-boundary potential at $u=2.16$ exceeds $-0.198848$, the inner boundary is also inaccessible, and the minimum exceeds $-0.368$. Both the speed and the energy bounds close. The two full widths of this verified rectangle are $0.0002$ and $0.0000002$. Its local receipts substitute `rectangle-10` for `rectangle-1` above, with both half-width arguments multiplied by ten.

## A second complete release farther below wake speed

**Computer-assisted result.** Prescribe $x_A(s)=0.95s$, $x_B(s)=6+0.95s$ for $s\le0$ and again release both members freely. The same event sequence occurs. The first member crosses the wake in $[1.07039276,1.07039311]$, overtakes at $[4.90060380,4.90061665]$, and receives exclusively from the two remote emitters after a time in $[5.08008842,5.08010299]$. The second member crosses the wake in $[12.06266740,12.09359455]$, with incoming acceleration in $[0.02093823,0.02110494]$, and its self emitter reaches the affine past in $[12.84807240,12.89434130]$. The validated future leader speed is $U_\infty\in[2.14569923,2.14571184]$.

At $T=22$ the directed $1/65536$ calculation encloses $D\in[5.81614,6.04318]$, $p\in[-0.48388,-0.43854]$, $z\in[20.58295,20.58321]$ and $E\in[-0.186279,-0.158372]$. The six-row geometry continues provided the relative displacement and speed stay inside $0.5<D<15.9$, $|p|<0.75$. The front bound at $T$ exceeds every earlier source front through $13.5$. Both positive front coordinates increase from that time, with the leader ahead. The leader front at time 8 exceeds the maximum earlier trailer front, and the leader is already in its two-ancient-row sector before time 8. Every recent age is less than $M=14$ because $15.9/(2.14-1)<14$. The leader's exact ancient first integral keeps $u>2.14$ as long as the root sector continues.

There is a sharper history estimate for this case. As $u$ decreases to $U_\infty$, the maximum departure-speed discrepancy across the two recent hits is at most $u(t-M)-u(t)$. Its entire integral is exactly
$$
J_M=\int_T^\infty [u(t-M)-u(t)]\,dt
=x_A(T)-x_A(T-M)-M U_\infty.
$$
The certificate encloses $J_{14}\in[0.02373253,0.02424595]$. Put $c=2(1-W)d_0=0.6$, $r=2.14-W$, $R=15.9$, $\kappa=1.155[(2.14-1)^{-2}+(2.14+1)^{-2}]$ and $b=0.385[(2.14-1)^{-1}+(2.14+1)^{-1}]$. The pointwise recent-row discrepancy is bounded by $\kappa[u(t-M)-u(t)]$. The leader and trailer have opposite signed ancient dipole accelerations because their preparation order has reversed. Their absolute magnitudes therefore both enter the upper bound on relative acceleration. The resulting estimate is
$$
|E(t)-E(T)|\le 0.75\left[\kappa J_{14}+\frac{c}{2r(z(T)-R)^2}+\frac{c}{2r z(T)^2}\right]+\frac{bc}{2r z(T)^2}<0.027634 .
$$
The global energy lies in $[-0.213912,-0.130738]$. Direct evaluation of $V_{2.14}$ at both gap boundaries puts the energy strictly below each boundary value. The minimum of $V_{2.14}$ exceeds $-0.38$, so the speed bound also closes. The limiting energy strictly exceeds $V_{2.18}(3)$ and therefore lies above the limiting well minimum. The same integrable phase argument yields permanent asymptotic breathing. Independent ordinary-root measurements resolve gaps near $0.89$ and $10.90$ late in this release. The rigorous gap guarantee remains the wider $(0.5,15.9)$.

The $0.95$ prefix uses the first-stage emission-time birth coordinates. Reproduce from the same controls with `--drift-center 0.95 --birth-coordinate emitter --bins 8192 --refine 6`, writing `capture-enclosure-w95.json` and `capture-enclosure-A-source-w95.json`. Run the second-stage driver with those files and `--divisor 65536`. The two corrected receipts are `axial/formation-certificate-w95-corrected-32768.json` and `axial/formation-certificate-w95-corrected-65536.json`. A prior preliminary receipt omitted the leader's ancient contribution from the energy budget. Only the corrected receipts and two-dipole estimate above support this conclusion.

The [exact decimal tiling instrument](../../../../../scripts/collinear-research/smooth-reception-formation-rectangle.py) extends the verified continuum to $5.999\le d_0\le6.001$, $0.994999\le W\le0.995001$. All 100 adjoining closed boxes passed with their respective first and second source inputs held fixed for the whole batch. Exact decimal endpoint equality makes their union the stated full rectangle. Across all boxes $E(15)\in[-0.275594,-0.215723]$, $E(t)\in[-0.288420,-0.202897]$ for $t\ge15$, and $U_\infty\in[2.16510285,2.16554307]$. To reproduce, run the tiling instrument's `--controls`, then specify `--prefix "$prefix" --probe "$build/enclosure" --gap-half-width .001 --drift-half-width .000001 --axis-tiles 10 --workers 5 --out "$raw/axial/formation-tiles-verified"`. It first freezes the two sources and the compiled interval instrument, reruns their known controls and records their hashes. The local `summary.json` enumerates every tile and its entrance receipt.
