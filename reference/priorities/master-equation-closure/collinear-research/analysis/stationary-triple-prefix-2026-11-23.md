# A stationary three-member release reaches permanent pair capture

Take the exact prepared sites $(0,3/16,95/16)$ with polarities $(+,+,-)$, stationary through time zero, under the [smooth spatial response](../../equation-variants/smooth-short-range/definition.md) in $c_f=K=\ell=1$ units. Denote the three members by $0,1,2$ in that order. This note uses the original coordinates in which member 1 starts moving right. **Computer-assisted result.** The directed interval integration reaches all the hypotheses for permanent pair confinement by time 95. All three members start from rest and receive only the selected equation’s acceleration contributions. The [all-time ternary tail](stationary-triple-capture-2026-11-23.md) uses reflected coordinates for the eventually left-moving pair.

## First wake, overtaking and partner fold

**Computer-assisted prefix.** The [directed interval instrument](../../../../../scripts/collinear-research/smooth-reception-ternary-enclosure.cpp) verifies that member 1 first reaches unit speed in $[3.66412075,3.66412088]$, at position $[2.04030470,2.04030486]$ with incoming acceleration in $[0.18054158,0.18056178]$. It starts receiving one forward self row. Member 1 then overtakes member 2 in $[5.15956,5.16036]$. Two positive-normal partner emissions from member 1 ultimately coalesce at member 2, near $t=6.276$, with finite receiver speed near $-0.647$. There is no impulse. The strictly past double root at the single event itself lies outside the ordinary sum. The locally integrated incoming rows and the ordinary outgoing rows determine this passage. The local receipt is `axial/ternary-first-fold-16384.log` in `.local-data/smooth-reception-flight-2026-11-23/`.

Before the first birth every distinct pair has one simple root and each self channel is empty. The directed source coordinate $C_n(s)=s-nx_j(s)$ increases for either sign. A measured step uses whole-source velocity and acceleration enclosures together with the exact receiver level $t-nx_i(t)$. Every overlapping source cell is tested. On a known slab the null equation sharpens its emission using the slope $1-nv_j$ and then its sampled speed using the bounded acceleration. Interval Picard inclusion gives enclosing position and velocity tubes. The second-order velocity and third-order position bounds use the bounded first derivative of each acceleration. An arrival emitted at the release corner is covered by the hull of the old zero acceleration and the new acceleration. These are outward arithmetic operations. Fixed clock steps are exact binary fractions.

Let $b$ be member 1's first birth, $w=x_1-t$, and $w_b=w(b)$. Parameterize its newborn self row by $q=b-s$. Define $J(q)=1-v_1(b-q)$, $\tau=t-b$, $\gamma=w-w_b$, and $P=v_1-1>0$. Then
$$
\gamma'=J,\qquad \tau'=J/P,\qquad (P^2)'=2f(q+\tau)+2J A_{\rm partner}.
$$
The [increasing-speed birth theorem](smooth-reception-delay-analysis-2026-11-23.md) supplies the positive local trace. A verified inward rectangle for $\tau/q$ and $P/q$ covers $0\le q\le1/256$. The identities obtained by integrating the equations for $\tau$ and $P^2$ give narrower interval averages inside that rectangle. Ordinary $q$ integration then continues through overtaking, including the changed normal on the smooth partner row received by member 1. The initially subwake paths of 0 and 2 can be enclosed independently to overtaking because their received emissions from 1 precede $b$. At contact member 1 is faster, so the crossing is transverse. For reception by member 1 after its crossing, the needed source on 2 moves backward into the precontact history. At $q=b$, member 1's self emitter reaches the stationary past, with $w=3/16$ exactly.

The partner fold admits a regular emission-coordinate equation. Write $q_c$ for member 1's self-source coordinate at overtaking. On member 2 between overtaking and the fold, its forward front is $w_2=w_b+\gamma(q)$ with $q$ *decreasing* from $q_c$ to zero. The two emissions from 1 are precisely $b-q$ and $b+\tau(q)$. Their source factors are $J(q)$ and $P(q)$. Let $A_{\rm reg}$ be the sum of the other two rows on receiver 2, a negative contribution from member 0 and a positive backward-normal contribution from 1. With $\theta=1-q/q_c$, the complete equations are
$$
\frac{dt}{d\theta}=\frac{q_cJ}{1-v_2},\quad
\frac{dv_2}{d\theta}=\frac{q_c}{1-v_2}
\left[J A_{\rm reg}-f(t-b+q)-\frac{J}{P}f(t-b-\tau)\right] .
$$
The two fold terms reinforce. The ratio $J/P$ is bounded by the already certified birth box at $q=0$, so this equation reaches the fold with continuous finite velocity. At the first mesh above the emitter-to-receiver flight at the fold lies in $(2.61,2.62)$. The receiver speed stays strictly subwake and the third member remains on the other side. Both positive-normal roots disappear together. The backward-normal partner row survives.

## Controls and reproduction

The exact controls preceded target use. They include both signs of affine-source inversion, the known stationary three-site acceleration and its first derivative, the radial derivative at unit age, and the two analytic source Jacobians of a split-parabolic emitter at and before its fold. The separate [spatial-panel solver](../../../../../scripts/collinear-research/smooth-spatial-formation.cpp) integrates all source panels by a different method; coarse trace interpolation across a birth can shift the apparent crossing substantially because the acceleration jumps.

```sh
source=scripts/collinear-research/smooth-reception-ternary-enclosure.cpp
probe=.tmp/smooth-reception-flight-2026-11-23/axial/ternary
mkdir -p .tmp/smooth-reception-flight-2026-11-23/axial
clang++ -O3 -std=c++17 -ffp-contract=off "$source" -o "$probe"
"$probe" --controls
"$probe" 8192 262144
"$probe" 16384 131072
```

## The second separated birth

Once member 1's fold has passed member 2, only its backward-normal ray still reaches 2. Before the next overtaking, member 0 also stays to the left of 2. Receiver 0's two emissions now depend on its coordinate $H_0=t+x_0$ through $H_1(s_1)=H_2(s_2)=H_0$. Its acceleration is $-f(t-s_1)/(1+v_1(s_1))+f(t-s_2)/(1+v_2(s_2))$. Throughout the required approach, its source from member 2 precedes the already enclosed first overtaking. The source from 1 uses the positive-time branch already enclosed above or its subwake predecessor. This makes an independent regular continuation for receiver 0 possible as long as 2 stays to its right. Continuing the same smooth equation past that eventual second crossing supplies a comparison history for locating the crossing. Only its precontact part enters the resulting physical source proof.

For receiver 2 use $k=t-x_2$, $Y=(1-v_2)^2$. The first fold gives the starting $k=-w_b$ exactly for that trajectory. The surviving rows have the complete equations
$$
\frac{dt}{dk}=Y^{-1/2},\qquad \frac{dY}{dk}=-2\left[-\frac{f(t-s_0)}{1-v_0(s_0)}+\frac{f(t-s_1)}{1+v_1(s_1)}\right],
$$
where $s_0-x_0(s_0)=k$ and $s_1+x_1(s_1)=2t-k$. The source on 0 now runs on the separately enclosed path. Interval propagation brackets $Y=4$, with a strictly positive derivative throughout the crossing bracket, while $x_2>x_0$. This is member 2's first inward wake and the second self birth of the triple. At early step $1/262144$ and later step $1/8192$, the second birth occurs in $[58.3353437,58.3354304]$, with $H_2\in[22.0421776,22.0421977]$ and incoming inward acceleration magnitude in $[0.00821577,0.00821606]$. The post-fold approach has gap greater than $8.19$ throughout.

## The two inward births and the final contact

Write $b$ for an inward birth and $P=-1-v>0$ after crossing. The emission coordinate is $q=b-s$. Its incoming positive Jacobian is $J=1+v(b-q)$. Write $\gamma=H(b)-H(t)$, $H(t)=t+x(t)$, and $\tau=t-b$. Reflection gives $\gamma'=J$, $\tau'=J/P$ and $(P^2)'=2f(q+\tau)+2J A_{\rm in}$, where $A_{\rm in}$ is the inward sum of the partner contributions. Each newborn chart starts from its own bounded trace rectangle. On member 2, the source path used for $J$ includes its past first partner fold. Its velocity is continuous there, so the integral chart passes through that source time with interval velocity bounds. The instrument uses derivative bounds only on cells with finite acceleration enclosures.

After the second birth, member 2 overtakes member 0 at $t_c\in[67.7446298,67.7450864]$. At this crossing $v_0\in[-0.9101810,-0.9101808]$ and $-1-v_2\in[1.8907788,1.8910506]$. Before overtaking, the ray from 0 has positive normal. After overtaking it has negative normal and its emission time $s$ recedes from $t_c$ toward the stationary past. This gives a regular chart through the pulse from the new near-contact row. Let $d=t-s$ and $J_0=1+v_0(s)$. Let $R$ be the sum of the two remaining inward contributions, one from the early branch of 2 and one from the increasing $H_1$ branch. Then
$$
\frac{dd}{d(-s)}=1+\frac{J_0}{P},\qquad
\frac{d(P^2)}{d(-s)}=2J_0R-2f(d),\qquad H_2(t)=H_0(s).
$$
The chart starts at $d=0$. The exact instantaneous partner root at that endpoint is excluded. The right limit of the row has $f(0)=0$ and introduces no impulse. The self row reaches member 2's stationary past in $[69.16436,69.16581]$. At $s=0$, $H_2=0$ and all three sources now lie in the stationary past. This occurs in $[73.69176,73.69563]$. For $\phi(x)=(1+x^2)^{-1/2}$ the ensuing first integral on the leftward branch is
$$
\frac{v_2^2}{2}-\phi(x_2)-\phi(x_2-3/16)+\phi(x_2-95/16).
$$
The limiting leftward speed lies in $[2.3003992,2.3011506]$. The escaping member 1 reaches its own three-ancient sector at $x_1-t=95/16$ with the oppositely signed stationary potential. Both reductions follow by direct differentiation of the three individual ancient rows.

Receiver 0 now has four partner rows. Let $s_{2,e}$ and $s_{2,y}$ be the early and young roots of $H_2(s)=H_0(t)$, let $s_{2,+}$ solve $s-x_2(s)=t-x_0(t)$, and let $s_1$ solve $H_1(s)=H_0(t)$. The ordinary acceleration from these partners is
$$
A_0^{\rm part}=
\frac{f(t-s_{2,e})}{1+v_2(s_{2,e})}
+\frac{f(t-s_{2,y})}{-1-v_2(s_{2,y})}
-\frac{f(t-s_{2,+})}{1-v_2(s_{2,+})}
-\frac{f(t-s_1)}{1+v_1(s_1)}.
$$
The early member-2 row is present before contact. The two young member-2 rows are born at contact. The two signs of the oriented source derivative on the backward-normal roots enter through their absolute values. The source from member 1 follows its globally increasing $H_1$ clock. Before the trailer's birth, $H_0$ stays below the source's later maximum because the verified old root is on member 2 before the first overtaking. The young root on the decreasing branch and the early root on the increasing branch thus coexist, and their source times are strictly past by the postcontact ordering. The forward clock $t-x_0$ rises from its contact value and remains below the current $t-x_2$, giving the unique positive-normal root. All overlapping emitter slabs are included in each inversion.

Receiver 0 reaches its inward self birth in $[79.01734,79.32533]$, while $H_0\in[8.94047,8.95969]$ and its incoming inward acceleration magnitude is in $[0.00781819,0.00826286]$. The newborn chart uses the already enclosed genuine 0 history through overtaking and this third birth. Its added self row reaches the stationary past at $H_0=0$, during $[85.16849,86.05153]$. For $z=-H_0>0$ the continuing equations are $dt/dz=1/P$ and $d(P^2)/dz=2[f(t+z)-A_0^{\rm part}]$. Before the third birth, $v_2<-1<v_0$ after overtaking, so separation increases. From the third birth to 95 each receiver cell is tested against every overlapping quarter-time leader enclosure. The entire interval has $x_0-x_2>12.49$. These checks fix the intended ordering in each source reduction.

## Validated entrance and permanent binding

Use the [tail theorem's reflected variables](stationary-triple-capture-2026-11-23.md#an-earlier-entrance-with-larger-admissible-errors). At time 95 the chart with early divisor 262144 and late divisor 8192 gives the following outward enclosures.

| Quantity | Outward enclosure |
| --- | --- |
| Leader position $y_L$ | $[122.80588,122.82691]$ |
| Trailer position $y_B$ | $[107.84313,109.98682]$ |
| Escaping position $y_C$ | $[-207.05596,-206.95922]$ |
| Escaping velocity $y'_C$ | $[-2.247616,-2.247612]$ |
| Gap $D$ | $[12.81907,14.98377]$ |
| Relative velocity $p$ | $[-0.308741,-0.145723]$ |
| Relative energy $E$ | $[-0.137219,-0.089544]$ |

The leader already has $t+x_2\in[-1.71030,-1.70427]$ at 75 and $[-8.24412,-8.23435]$ at 80. The trailer has $t+x_0\in[7.54098,8.18032]$ at 80. Each such coordinate increases up to its member's inward birth and decreases thereafter. For the escaper $t-x_1$ decreases after its outward birth and $x_1(80)\in[173.24845,173.34383]$. The remaining early coordinates have monotonicity fixed by the speed sectors. These inequalities clear the bounded early history, and the old leader integral supplies its speed buffer after 75. The terminal energy uses the actual interval states on each source-coordinate slab that can contain 95. This preserves the dependence of speed on separation. On this outer well segment the two partial derivatives of $V_u(D)$ are positive. The code checks the gap derivative's sign before using endpoint evaluations.

The two-divisor runs 8192/262144 and 16384/131072 both pass every entrance inequality. Their reproducible receipts in the ignored flight directory are axial/ternary-entrance-8192-262144.log and axial/ternary-entrance-16384-131072.log. Mesh agreement checks sensitivity. The enclosure proof uses directed slab integration, strict Picard inclusions, monotone source inverses and the stated birth and fold continuations. The separately authored spatial integrator supplies an independent numerical check. Combining this finite prefix with the tail theorem keeps the two members separated and bound for all subsequent times while the third recedes. Its integrable speed and energy errors leave a nonconstant limiting gap oscillation. An omitted directed root, an invalid event continuation, a failed enclosure assertion, or a gap in the tail estimates would invalidate that conclusion.
