# Persistent breathing and circulation after a skew preparation

Use the [smooth short-range sharp-root equation](../../equation-variants/smooth-short-range/definition.md) with $K=c_f=\ell=1$, two opposite polarities, $f(d)=d/(1+d^2)^{3/2}$ and $g(d)=(1+d^2)^{-1/2}$. There is a finite three-dimensional preparation after which the pair stays separated, its Euclidean gap continues to vary, and its relative azimuth makes infinitely many turns in the same direction. The result holds throughout a twelve-dimensional box of prepared terminal positions and velocities. A separate computer-assisted proof starts two skew affine paths freely at time zero. Following two self-wake births and one positive-age partner tangency, their actual trajectories enter a strictly trapped, circulating region at time 23. This second result requires only the two initial affine histories.

## A quantitative outgoing estimate

Let $A$ be the forward leader, $B$ the trailer, $\mathbf q=\mathbf X_B-\mathbf X_A$, $\mathbf U=\mathbf X_A'$, $u=|\mathbf U|$, and let $x$ denote the fixed forward projection. Assume both remote histories on $s\leq0$ are affine, with positions $\mathbf P_i$ at zero and subwake velocities $\mathbf w_i$. Let $T$ be the entrance time. At $T$ use the [two-root potential](../../analysis/translating-surface-orbits-2026-11-23.md) $V_{\mathbf U}(\mathbf q)=g(d_l)-g(d_s)$ and diagnostics

$$
E=\frac{|\mathbf q'|^2}{2}+V_{\mathbf U}(\mathbf q),\qquad J=(\mathbf q\times\mathbf q')\cdot\widehat{\mathbf U}.
$$

Consider an enlarged region where $E\leq-m<0$, $U_x\geq u_0>1$ and $u\leq u_1$. For the two tangent-line ages, $g(d_s)>m$ and $|\mathbf q|\leq(1+u)d_s$. Hence $|\mathbf q|\leq Q=(1+u_1)\sqrt{m^{-2}-1}$. Define $M=Q/(u_0-1)$. The largest relative speed $P=\sqrt{2[-m-\min V_{u_0}]}$ follows from the explicit axial minimum, the monotonic increase of the minimum with speed, and the positive transverse potential slope. Require $u_0-P>1$. A strictly trailing point in the cone of any $\mathbf U$ with $U_x>1$ is behind the leader also on the fixed $x$ axis.

Place the following conditions on the finite prefix. The forward fronts $x_i(s)-s$ up to an early time $S<T-M$ must lie strictly below the leader front at $T-M$ and the trailer front at $T$. Both projected speeds exceed one and the leader stays ahead on $[S,T]$. Both $U_x\geq u_0$ and $u\leq u_1$ hold throughout $[T-M,T]$. On that buffer either the leader obeys the two ancient rows of its equation, or its prescribed acceleration satisfies their upper bound below. These are whole-interval conditions. Receiver fronts then exclude the early history for all subsequent times, and projection excludes recent self and reverse partner rays. For a recent $A$ ray into $B$, positivity of the projected speed bounds its age by $M$ on the buffer and future. At age $M$ the forward displacement already exhausts the allowed gap, and any earlier source after $S$ recedes still faster than its wavefront. Each remote affine path supplies one root since its endpoint lies behind the receiver's forward front and its speed is uniformly below one.

Write

$$
C_o=\sum_i\frac{(1-w_{i,x})^2}{1-|\mathbf w_i|},\quad
Z=\min_i[x_A(T)-P_{i,x}-w_{i,x}T],\quad
k=u_0-\max_i w_{i,x},\quad
Z_b=Z-(u_1-\min_i w_{i,x})M.
$$

Require $Z_b>0$ and $Z>Q$. An old ray at receiver $\mathbf X$ has age at least $(X_x-P_{i,x}-w_{i,x}t)/(1-w_{i,x})$ and denominator at least $1-|\mathbf w_i|$. Thus the present leader acceleration is bounded by $C_o/[Z+k(t-T)]^2$. Its maximum over the previous $M$ units is bounded by $L(t)=C_o/[Z_b+k(t-T)]^2$. The trailer has the same old-row bound with $Z-Q$ instead of $Z$. Define the integrated bounds

$$
I_b=\frac{C_o}{kZ_b},\quad I_u=\frac{C_o}{kZ},\quad I_o=I_u+\frac{C_o}{k(Z-Q)},\quad L_*=\frac{C_o}{Z_b^2}.
$$

Here $I_b$ bounds the integral of $L$, $I_u$ bounds the total variation of $\mathbf U$, and $I_o$ bounds the total old-row contribution to relative acceleration, including both self rows. No cancellation between the distinct old velocities was assumed.

### Curved-emitter comparison on the recent rays

Write $B_0=2/(3\sqrt3)$, the common maximum of $f(d)$ and $d f(d)$. Since $\int_{d_s}^{d_l} f(d)\,dd\geq m$, their ratio obeys $d_l/d_s\geq\exp(m/B_0)$. At either affine root the absolute transmitter factor is $(u^2-1)(d_l-d_s)/(2d)$ and is at least

$$
j_0=\frac{u_0^2-1}{2}(1-e^{-m/B_0}).
$$

Choose $0<j<j_0$, put $N=1+u_1/j$, $\epsilon_*=M L_*$ and require $j_0-\epsilon_*(1+u_1N/2)>j$. Homotope the leader displacement over age $d$ from $\mathbf U d$ to its actual value $\mathbf U d+\mathbf b(d)$. Here $|\mathbf b|\leq L(t)d^2/2$, $|\mathbf b'|\leq L(t)d$, and the emitter speed along the homotopy is $\mathbf v_\lambda=\mathbf U+\lambda\mathbf b'$. All relevant ages stay within $M$ by the projected displacement. On a simple root whose transmitter factor exceeds $j$, differentiation in $\lambda$ gives $|d_\lambda'|\leq L(t)d^2/(2j)$ and $|\mathbf n_\lambda'|\leq L(t)dN/2$. Integrating the normal change and bounding the emitter endpoint drift by $\epsilon_*$ gives the required strict $j$ bound all along each branch. The proposed curvature bound $u_0^2-1-(Q+u_1M)L_*>0$ makes $|\mathbf q+\mathbf U d+\lambda\mathbf b(d)|^2-d^2$ strictly convex in $d$. Thus the two continued young roots exhaust the complete recent ledger. The negative onset value of the energy stays inside the open trailing cone where these affine starting roots exist.

For each ordinary row its total acceleration-vector change is at most $C_f L(t)$ with

$$
C_f=B_0\left[\frac1{j^2}+\frac{N}{2j}+\frac{1+u_1N/2+\epsilon_* /(2j)}{j^2}\right].
$$

Indeed, differentiate $f(d)\mathbf n/|1-\mathbf n\cdot\mathbf v_\lambda|$. For the first term use $d|f'(d)|\leq2f(d)$, and for all three use $d f(d)\leq B_0$. Differentiating the transmitter factor includes both the normal change and the emitter-velocity term bounded by $L(t)d[1+\epsilon_* /(2j)]$. Consequently $I_a=2C_f I_b+I_o$ bounds the integral of the discrepancy between the actual relative acceleration and $-\nabla V_{\mathbf U}$. The potential has $|\partial_{\mathbf U}V|\leq2B_0/j_0$ by differentiation of its two ages, so

$$
|E(t)-E(T)|\leq I_E=P I_a+2B_0 I_u/j_0.
$$

For the angular diagnostic, the recent vector has numerator proportional to $\mathbf q+\mathbf U d+\mathbf b(d)$. The component of $\mathbf q\times(\mathbf q+\mathbf U d)$ along $\mathbf U$ vanishes exactly. Only $\mathbf b$ contributes to this component. Summing both recent rows, adding the old rows, and differentiating the axis gives the stronger bound

$$
|J(t)-J(T)|\leq I_J=Q[B_0 I_b/j+I_o+P I_u/u_0].
$$

Require $E(T)+I_E<-m$, $U_x(T)-I_u>u_0$ and $u(T)+I_u<u_1$. The bootstrap closes with strict margins, and all six rows remain simple and covered. The integrable bounds give limits $E_\infty,\mathbf U_\infty,J_\infty$. Local continuation on bounded time intervals follows from the independent regular leader equation and its two recent rays into the trailer. If the limiting angular interval excludes zero, the angular diagnostic projected on the fixed limiting axis has the same nonzero limit. The projected cylindrical radius is then bounded below and $\dot\phi=[(\mathbf q\times\mathbf q')\cdot\widehat{\mathbf U}_\infty]/\rho^2$ eventually has fixed sign and a positive absolute lower bound. There are infinitely many one-direction revolutions.

Every possible constant-separation limiting affine orbit has constant polar angle, by the radial identity and analyticity argument in [the delay analysis](smooth-reception-delay-analysis-2026-11-23.md#all-time-trapping-and-persistent-variation-in-three-dimensions). At nonzero $J$ it is a circle, the unique meridional minimum of $V+J^2/(2\rho^2)$. An upper bound on that minimum follows from any trial $(D,\rho)$; a lower bound on $E_\infty$ above that trial excludes constant separation. Compactness of finite-time translates then gives a strictly positive variation of the gap on repeated intervals, independently of whether it has one exact period.

### A sharper bound using the actual ages

**Derived.** Let $d_l^c,d_s^c$ be the two actual delayed leader ages into the trailer. Put $V_c=g(d_l^c)-g(d_s^c)$, $E_c=|\mathbf q'|^2/2+V_c$. On a simple ray with source time $s_i=t-d_i$, signed transmitter factor $J_i=1-\mathbf n_i\cdot\mathbf V_A(s_i)$ and opposite-polarity vector $\mathbf a_i=-f(d_i)\mathbf n_i/|J_i|$,

$$
\dot d_i=\frac{\mathbf n_i\cdot(\mathbf V_B-\mathbf V_A(s_i))}{J_i}.
$$

The long ray has $J_l<0$ and the short ray has $J_s>0$. Direct differentiation eliminates the full recent acceleration against the two derivatives of $g$, leaving

$$
\dot E_c=\mathbf q'\cdot(\mathbf a_{B,\rm old}-\mathbf a_{A,\rm old})+
\sum_{i\in\{l,s\}}\mathbf a_i\cdot[\mathbf V_A(s_i)-\mathbf U].
$$

Each summand is bounded by $B_0 L(t)/j$ since $d_i f(d_i)\le B_0$. The change in $E_c$ after entrance is bounded by $P I_o+2B_0 I_b/j$. The displacement homotopy above gives $|V_c-V_{\mathbf U}|\le L(t)/j$, since $d^2 f(d)\le1$. Thus the limiting causal energy and limiting tangent-line energy coincide. When $E_c(T)$ is independently enclosed, the frozen-energy bootstrap holds if $E(T)<-m$ and $E_c(T)+P I_o+2B_0 I_b/j+L_*/j<-m$. With only the frozen entrance energy, allow a second $L_*/j$ at $T$. The [tail instrument](../evidence/smooth-reception-spatial-tail-enclosure.py) checked the signed identity against independently differentiated quadratic source-time formulas at two distinct positive ages of the curved emitter $X_A(s)=s^2/5+12s/5-23/5$.

At a fixed Euclidean radius $r$, the product $d_l d_s=r^2/(u^2-1)$ of the affine ages is fixed. Their ratio is largest on the rear axis, which minimizes $g(d_l)-g(d_s)$. The axial potential at a given $r$ increases with $u$. Thus $Q$ may be reduced to the outer solution of $V_{u_0}(-Q\mathbf e)=-m$. The inner solution $Q_{\min}$ on the other monotone branch also gives $|\mathbf q|\ge Q_{\min}$. The bound on $M$ decreases accordingly.

The two remote contributions to the leader may be compared as signed vectors. For a time $r\ge T-M$, set $a=T/r$ and write $\mathbf X_A(r)/r=a\mathbf X_A(T)/T+(1-a)\overline{\mathbf U}$. The mean velocity differs from $\mathbf U(T)$ by at most the initial individual-sum bound $I_u$ on the future and by at most $M L_*$ on the buffer. Let $\mathbf z=\mathbf X_A(r)/r-\mathbf P_i/r-\mathbf w_i$, $b=1-|\mathbf w_i|^2$, $h=(\mathbf z\cdot\mathbf w_i)^2+b|\mathbf z|^2$, and $D=(\mathbf z\cdot\mathbf w_i+\sqrt h)/b$. Then $d_i=rD$ and the outward geometry of the rescaled row $r^2\mathbf a_i$ is

$$
\frac{D^2\,[\mathbf w_i+\mathbf z/D]}{\sqrt h\,[r^{-2}+D^2]^{3/2}} .
$$

Subtract the old partner row from the old self row before bounding the norm. Interval subdivision of the compact ranges $0\le a\le1$ and $1\le a\le T/(T-M)$ bounds $r^2|\mathbf a_A|$ by $C_f^*$ on the future and by $C_b^*$ on the combined buffer and future. Use the smaller of the preceding individual bounds and $C_f^*/T$, $C_b^*/(T-M)$, $C_b^*/(T-M)^2$ respectively for $I_u,I_b,L_*$. This refinement assumes the leader obeys its two old rows on the buffer or coasts with zero curvature.

Inside the rear cone $D^2>(u^2-1)\rho^2$, hence $\rho<|\mathbf q|/u\le Q/u_0$. Both terms that arise from $(\mathbf q\times\mathbf a)\cdot\widehat{\mathbf U}$ can use $Q/u_0$ in place of $Q$ because only the transverse components of $\mathbf q$ and $\mathbf a$ contribute. The moving-axis term retains its original factor $Q$.

For the angular bound each individual ancient ray has $n_x\ge w_{i,x}$, and $\widehat U_x\ge u_0/u_1$. A common bound on $|\mathbf n_i\times\widehat{\mathbf U}|$ is $\beta=\min[1,\max_i\sqrt{1-w_{i,x}^2}+\sqrt{1-(u_0/u_1)^2}]$. If $I_{u,0}$ and $I_{b,0}$ denote the original bounds obtained by adding the individual magnitudes, their transverse replacements are $\min(I_u,\beta I_{u,0})$ and $\min(I_b,\beta I_{b,0})$. The trailer's individual old-row sum also receives $\beta$. Insert those separate transverse bounds in the angular inequality. The direction of a difference of two nearly parallel vectors need not be near either vector. These choices bound the net transverse acceleration both by its full magnitude and by the two separate projected magnitudes. They also apply to the curvature displacement and the derivative of the moving axis.

## Exact finite preparation

Take old positions $(0,0,0)$ and $(5.3125,0.4375,0)$ and old velocities $(0.98828125,0,0)$ and $(0.98046875,-0.0546875,-0.046875)$ for all $s\leq0$. The two affine lines are skew. At $T=64$ use the following centers, with independent half widths $0.01$ in every position coordinate and $0.0005$ in every velocity coordinate.

| Member | Position center | Velocity center |
| --- | --- | --- |
| $A$ | $(136.037,13.105,-6.3535)$ | $(2.10440,0.21417,-0.10482)$ |
| $B$ | $(127.311,11.31865,-4.46529)$ | $(2.20446,0.23687,-0.07894)$ |

Between times 16 and 64, prescribe the unique straight coasts ending at each chosen state with its chosen final velocity. On $[0,16]$ use the componentwise cubic Hermite interpolation matching the old and coast endpoints and velocities. Release both members under the equation at 64. The maximum of the cubic front is bounded by its four Bernstein control values. Over the entire twelve-dimensional box these values stay below $19.05981$ and the affine coast gap exceeds $8.70599$. The buffer leader curvature is zero. Taking $m=0.16$, $u_0=2.10$, $u_1=2.13$ gives $M<17.555$, $C_o<0.034306$, $j>0.5074$ and an allowed early front ceiling above $52.1898$.

**Derived with outward arithmetic.** The [three-dimensional tail instrument](../evidence/smooth-reception-spatial-tail-enclosure.py) gives $I_E<0.012577$ and $I_J<0.033224$, with

$$
-0.197454<E_\infty<-0.163898,\qquad
-0.085651<J_\infty<-0.005602,\qquad
2.11683<|\mathbf U_\infty|<2.11890 .
$$

At $(D,\rho)=(3,0.5)$ the limiting effective potential is below $-0.335310$ throughout the allowed $\mathbf U_\infty,J_\infty$ range. Its margin below the limiting energy exceeds $0.13785$. The entire family therefore breathes and circulates perpetually after its finite prescribed launch. This is an all-time motion under the one universal acceleration law after release. No surface constraint, orbital adjustment or independent angular response is involved.

## Independent sampled trajectories of the freely evolving pair

**Measured entrance, derived conditional future.** A separate full-history Cartesian instrument starts the same two skew lines freely at zero. The tail checker read its outputs and placed boxes of the same coordinate half widths around each measured terminal state. Its conditional results were as follows.

| Measured entrance time | Time step | Limiting energy enclosure | Limiting angular enclosure |
| ---: | ---: | ---: | ---: |
| 64 | $1/256$ | $[-0.197453,-0.163897]$ | $[-0.085650,-0.005602]$ |
| 320 | $1/8192$ | $[-0.188825,-0.172268]$ | $[-0.059655,-0.031616]$ |
| 1,200 | $1/2048$ | $[-0.187164,-0.173968]$ | $[-0.053526,-0.037746]$ |
| 8,192 | $1/1024$ | $[-0.184769,-0.176316]$ | $[-0.053153,-0.038117]$ |

The $T=64$ sampled early front was below $18.75$, the sampled projected speed of either member after 16 exceeded $1.56$, and each sampled ordering and buffer-speed margin passed. At $T=320,1200,8192$ the comparison uses $m=0.15$, $u_0=2$, $u_1=2.25$. These checks use grid histories. These later endpoint boxes quantify the numerical trajectory. The independent interval construction below verifies the entrance directly at time 23 and then continues analytically for all time.

## A free release from two skew lines

**Interval-supported free prefix.** The [independent vector-prefix instrument](../evidence/smooth-reception-skew-prefix.py) enclosed the first increasing wake of $A$ at $0.20808200750426170<t_b<0.20808200750426177$. The incoming speed derivative lies in $(0.056397372238,0.056397372240)$. Its outgoing acceleration is approximately $(18.7598219798,0.06020205185,0.01261743615)$. In its frame oriented along the event velocity $\mathbf e$, put $q=t_b-s$, $\tau=t-t_b$, $\mathbf W=\mathbf V_A(t)-\mathbf e$, $\mathbf B=\mathbf X_A(t)-\mathbf X_A(t_b)-\mathbf e\tau$, and $\mathbf X_A(t_b-q)=\mathbf X_A(t_b)-\mathbf e q+q^2\mathbf k(q)$. The known incoming velocity has $\mathbf V_A(t_b-q)=\mathbf e-q\mathbf l(q)$. For the new self ray, $\delta\mathbf n=(\mathbf B-q^2\mathbf k)/(\tau+q)$ and $\mathbf n=\mathbf e+\delta\mathbf n$. The two positive transmitter and receiver factors are exactly $S=q\mathbf n\cdot\mathbf l+|\delta\mathbf n|^2/2$ and $R=\mathbf n\cdot\mathbf W-|\delta\mathbf n|^2/2$. Thus $d\tau/dq=S/R$, $d\mathbf B/dq=\mathbf W S/R$, and $d\mathbf W/dq=[S\mathbf E+f(\tau+q)\mathbf n]/R$, where $\mathbf E$ is the ordinary partner acceleration. The computation advances $W_\parallel^2$ to retain the cancellation in $W_\parallel/R$. In logarithmic $q$, a checked inward rectangle encloses the first germ through $q=1/32768$. The incoming normalized derivatives through order seven and their interval remainder come from the old affine-source equations. Their divided functions $\mathbf k(q)$ and $\mathbf l(q)$ have derivative bounds through the corresponding lower orders by Taylor's theorem applied under their integral representations.

At $q=t_b$ the self source reaches zero, with $0.21955095023<t<0.21955095166$ and $1.2103012170<V_{A,x}<1.2103012185$. While both active $A$ emitters lie on the two distinct old affine histories, use $\mathbf p=\mathbf V_A-\mathbf w_A$ and $E_a=|\mathbf p|^2/2+g(d_A)-g(d_B)$. Its exact derivative in time is $f(d_B)\mathbf n_B\cdot(\mathbf w_A-\mathbf w_B)/(1-\mathbf n_B\cdot\mathbf w_B)$. Integration using $X_{A,x}-w_{A,x}t$ as the independent coordinate reconstructs the positive $p_x$ from $E_a$. The first reception by $A$ from the original $B$ site occurs in $[1.6614949262,1.6615009636]$, with $V_{A,x}$ in $[2.51305694,2.51305776]$. The finite prefixes through this point tested the other source ages and causal speed margins. The controlled receipts are `skew-prefix-known.json` and `skew-partner-1024.json`; use modes `known` and `partner` with `--bins 1024 --order 7`.

**Derived with outward arithmetic.** The first partner source returns through the original $B$ site at $3.6323110488<t<3.6323145262$. The highest positive $B$ emission time required during this interval is below $3.344073$. Independently, the forward projection excludes any young $A$ source at $B$ until after $3.5888046$, and $B$ remains below wake speed on its incoming extension. Thus the source used for $A$ agrees with the actual evolving $B$. On this interval the preceding $E_a$ derivative uses the actual source velocity $\mathbf V_B(s)$ in place of $\mathbf w_B$. Writing $\mathbf X_B(s)=\mathbf P_B+\mathbf w_Bs+\boldsymbol\delta(s)$ reduces the age equation to an affine age with site offset $\boldsymbol\delta(s)$. The derivative of its scalar residual stays away from zero by the subwake margin and the small interval bound on $|\boldsymbol\delta'|$. The outward Taylor calculation encloses the implicit source and its derivatives. Following the return, $A$ again receives both of its rows from the two remote histories while $B$ stays subwake and trails the leader. The positive and negative source switches each check their directional crossing through zero.

**First partner tangency.** For $G(t,s)=(t-s)^2-|\mathbf X_B(t)-\mathbf X_A(s)|^2$, the [outward fold instrument](../evidence/smooth-reception-skew-fold.py) obtains $3.8345923494145<t_f<3.8345923508111$, $3.6622100053912<s_f<3.6622100069764$, $0.17238234243<t_f-s_f<0.17238234543$, $-8.414629<G_{ss}<-8.414602$ and $0.20682254<G_t<0.20682257$. The early front excludes $A$ emissions before the source atlas. For each remaining emission, the subwake receiver moves strictly inside any wavefront after crossing it. Uniform absence followed by strictly positive $G$ for one fixed emission therefore brackets the first reception. An interval census of all candidate source cells and a strictly negative $G_{ss}$ across their hull establish a single interior maximizer. Interval Newton applied to $(G,G_s)$ narrows the result. The earlier $3.83454428$ reconstruction on a sampled trajectory is over $4.80\times10^{-5}$ below the true-history enclosure. The two calculations use different input histories. This resolves the discrepancy at the level of the event time, and gives a direct target for the sampled-path solver.

For the outgoing arc put $s_\pm=m\pm q$, $d_\pm=t-s_\pm$, and $b_\pm=1-\mathbf n_\pm\cdot\mathbf V_B$. Write $G_{ss}$ at the current $t,\mathbf X_B$ with source time $m+qz$. The weighted curvature

$$
k_\pm=\frac{1}{4d_\pm}\int_{-1}^1(1\pm z)(-G_{ss})\,dz
$$

equals $|1-\mathbf n_\pm\cdot\mathbf V_A(s_\pm)|/q$ for $q>0$, and remains positive and finite at the event. With $\lambda_\pm=b_\pm/k_\pm$, implicit differentiation gives $t'=2q/(\lambda_++\lambda_-)$, $m'=(\lambda_+-\lambda_-)/(\lambda_++\lambda_-)$ and $\mathbf X_B'=t'\mathbf V_B$, where primes here differentiate in $q$. The two newborn opposite-polarity rows give

$$
\mathbf V_B'=t'\mathbf a_{\rm old}-
\frac{2}{\lambda_++\lambda_-}
\left[\frac{f(d_+)\mathbf n_+}{k_+}+\frac{f(d_-)\mathbf n_-}{k_-}\right].
$$

These regular equations preserve both wake equalities. Indeed for the unconstrained residuals $C_\pm=G(t,m\pm q)$, integration by parts gives $C_\pm'=(C_+-C_-)(m'\pm1)/(2q)$. Consequently $(C_+-C_-)/q$ is constant and its initial limit is $2G_s(t_f,s_f)=0$. Both residuals stay zero. The finite outgoing derivative at $q=0$ is $-2 f(t_f-s_f)\mathbf n_f/(1-\mathbf n_f\cdot\mathbf V_B)$, despite the unbounded instantaneous acceleration. The ordinary existence theorem applies in $q$ since the delayed source neighborhood lies strictly inside the smooth old-row trajectory of $A$. Absolute continuity in reception time follows from $t'\asymp q$ and bounded $\mathbf V_B'$. The local root census and strictly negative curvature exclude other new arrivals. The same formula admits a continuation across the later smooth change in source acceleration derivative.

The source atlas used bins $16384$ and Taylor order seven at the initial wake. Run the vector-prefix instrument in mode `return --bins 16384 --order 7 --through 5`, supply `--atlas`, the existing control, and an output path. Run the fold instrument in `known` mode first, then `fold` with that atlas and the fold control. The independently specified affine test $\mathbf X_A(s)=(2s-4,1,0)$, $\mathbf X_B=0$ has $s_f=2-1/\sqrt{12}$, $t_f=2+\sqrt3/2$ and $G_{ss}=-6$. The instrument first enclosed those values and both outgoing signed impulse terms at $q=0,1/16,1/8$. An independently solvable stationary receiver also checks the integrated clocks $t=2+\sqrt{3+9q^2}/2$, $m=(8-t)/3$ and the root census across the tangency. The primary receipts are `skew-return-final-16384.json`, `skew-fold-known.json` and `skew-fold-final-16384.json`.

The Arb tail instrument first checked two analytically known ages on an axial path, the two ages of a noncollinear affine geometry, the independent energies and angular diagnostics, the curved-chord projected numerator $1/8$, and a known cubic Bernstein representation. From the repository root set `py="${AAA_VENV:-../.venv}/bin/python"`, `base=reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-spatial-tail-enclosure.py` and `out=.local-data/smooth-reception-flight-2026-11-23/history`. Run the known mode first, then the completely specified prepared family.

```bash
"$py" "$base" known --output "$out/skew-tail-known.json"
"$py" "$base" prepared --control "$out/skew-tail-known.json" --output "$out/skew-tail-exact-prepared.json" --energy-barrier .16 --minimum-leader-vx 2.10 --maximum-leader-speed 2.13
```

For the measured entrance replace `prepared` with `trace`, supply `--trace .local-data/smooth-reception-flight-2026-11-23/spatial/dyadic-h256-t64.csv`, and choose a separate output name. The raw enclosures are `skew-tail-64-16.json`, `skew-tail-320.json`, `skew-tail-1200.json` and `skew-tail-8192-fine.json`.

### Complete entrance through the second birth

**Computer-assisted.** The next table follows the freely evolving pair from the two complete affine histories given above. Coordinates, velocities and polarities stay attached to their original labels. The intervals refer to absolute times.

| Event | Enclosed time |
| --- | --- |
| First increasing wake, member $A$ | $[0.2080820075042616,0.2080820075042618]$ |
| New $A$ self source reaches release time | $[0.21955095094448,0.21955095094451]$ |
| $A$ first receives from the release site of $B$ | $[1.6614979452202,1.6614979452204]$ |
| This partner emission returns through release time | $[3.6323127860051,3.6323127862592]$ |
| First positive-age partner tangency at $B$ | $[3.8345923494145,3.8345923508111]$ |
| Increasing wake, member $B$ | $[9.7168272860,9.7179804966]$ |
| New $B$ self source reaches release time | $[10.2656144863,10.2678551664]$ |
| Entrance to the all-time trapping estimate | $23$ |

After the partner tangency, the [trailer instrument](../evidence/smooth-reception-skew-trailer.py) integrates absolute time with the two emitter clocks $s_l,s_s$ and three position and velocity coordinates. It retains the ancient $A$ row. Under the hypothesis that $B$ remains subwake there is one ancient $A$ ray and precisely two recent $A$ rays into $B$. The first fold proof establishes their count. A whole-slab census excludes any later $G=G_s=0$ on the stored $A$ source arc. The earlier $A$ front is below $2.3$ and the measured receiver-front lower bound is checked with interval arithmetic. The two particles stay distinct, and the subwake receiver history excludes its own positive-age self arrivals. Projected order from the first fold and the strictly superwake leader projection exclude all new reverse arrivals at $A$. Before that fold the subwake $B$ history and outward crossing of its release sphere already suffice. With these checks the seemingly independent old-row trajectory of $A$ is the actual solution on this whole interval.

At the second birth the incoming directional speed rate satisfies $0.0282220<\mathbf V_B\cdot\mathbf A_B<0.0283480$. Both young $A$ sources are regular. Their emission times are enclosed in $(3.28015,3.28021)$ and $(7.29165,7.29242)$. The [self-wake instrument](../evidence/smooth-reception-skew-second-wake.py) uses the emitter time $s=b-q$ and the local chart already derived for the first birth, with the entire incoming $B$ history as source. A strict inward rectangle at $q=0$ and the [increasing vector-wake result](smooth-reception-delay-analysis-2026-11-23.md#two-increasing-speed-events-in-three-dimensions) give an integral outgoing branch. For the unprojected onset equation, even if the trial normal is off the unit sphere, direct differentiation gives $[(q+\tau)(|\mathbf n|^2-1)]'=0$. The bounded limiting normal at $q=0$ forces this residual to vanish. The forward hemisphere therefore permits the exact projection $n_\parallel=\sqrt{1-|\mathbf n_\perp|^2}$ and the corresponding longitudinal displacement. The source and receiver factors $S,R$ remain positive all the way to $q=b$. The strictly positive outgoing velocity excess along $\mathbf V_B(b)$ precludes all postbirth self emitters, while the incoming $B$ history has speed below one and supplies the uniquely selected self row. When the source clock crosses the historical positive-age partner fold, the computation uses a uniform first-derivative integral enclosure. Elsewhere it also intersects a second-order Taylor enclosure when the source acceleration is bounded. No finite acceleration at the historical fold is assumed.

At the second self join $2.31259<V_{B,x}<2.31344$. Its $B$ source is at zero. Subsequently $B$ receives one ancient self, one ancient partner and two recent partner rows. The leader receives one ancient self and one ancient partner. Whole-slab checks exclude any additional partner folds, preserve projected ordering, and keep both source and receiver continuations on the same side of the original $B$ release cone. The leader and trailer satisfy $V_x>1$ throughout $[11,23]$. The early front is below $13.496313$ and $2.1048854<U_x\le |\mathbf U|<2.1190840$ on this interval. These strict bounds supply the actual finite history needed by the outgoing theorem.

The [regular interval instrument](../evidence/smooth-reception-skew-coast-enclosure.py) advances a center with a validated third-order Taylor step. It encloses the six-dimensional variational propagator with ordered time integrals of interval Jacobians. Source times are solved independently by opposite-sign interval Newton inclusions at every step. The recent-position Hessian follows from $\nabla d=\mathbf n/(1-\mathbf n\cdot\mathbf v_s)$ and the derivative of the actual source velocity. Initial variations and accumulated remainders are carried in distinct moving bases. A binary64 QR calculation proposes the second basis, whose representation and inverse are then enclosed in Arb. The bounded variational remainder uses no orthogonality approximation. Energy and angular diagnostics use the mean-value theorem in these same coordinates. This retains cancellations between position and velocity variation. Known cases cover harmonic transport and a projected linear functional, independent axial and transverse Hessian entries of a stationary row, and an exactly translating separated pair including both primitive energies.

### All-time bounds for the freely released pair

With $m=0.155$, $u_0=2.098$ and $u_1=2.13$, the full prefix at $T=23$ gives the bounds

$$
-0.198534<E(23)<-0.162245,\qquad -0.188828<E_c(23)<-0.171938,\qquad -0.053197<J(23)<-0.038044.
$$

The sharp potential sublevel yields $Q<12.328503$, $M<11.228145$ and $P<0.666587$. Its required earlier front ceiling exceeds $14.070027$. The maximum integrated angular departure is below $0.017638$. The all-time result is

$$
-0.194605<E_\infty<-0.166161,\qquad -0.070835<J_\infty<-0.0204065,\qquad
2.1178499<|\mathbf U_\infty|<2.1188301 .
$$

The inner axial crossing proves $|\mathbf q(t)|>0.78180815$ for every $t\ge23$. Moreover $|\widehat{\mathbf U}(t)-\widehat{\mathbf U}_\infty|\le I_u/u_0$, by integrating the angular speed of the leader axis. Changing to the fixed limiting axis costs at most $QP I_u/u_0$ in the angular numerator. The radius perpendicular to that fixed axis is at most $Q(1+I_u)/u_0$. From time 23 onward the fixed-axis angular numerator is below $-0.0184871$ and $\dot\phi<-0.00053485$. The pair turns in one direction throughout this part of the motion. A second run with second-self step $1/512$ and regular step $1/2048$ gives $-0.194280<E_\infty<-0.166487$, $-0.070507<J_\infty<-0.0207346$ and $\dot\phi<-0.00054434$. The two tail receipts are `skew-free-trap-diagnostics-1024.json` and `skew-free-trap-diagnostics-2048.json`.

The limiting effective potential evaluated at $(D,\rho)=(3,0.375)$ is below $-0.3416645$ throughout the allowed angular and speed ranges. The limiting energy lies above the meridional minimum by more than $0.1470599$. No constant-radius motion survives these bounds. The separation remains bounded and varies persistently, and the limiting-axis azimuth traverses infinitely many turns in the same direction. The strict trapping region and persistent variation are derived for the specified affine preparation. An exact temporal period and the detailed shape of its limiting orbit are undetermined. Any failure of the interval source census, the finite-history front inequality, the transmitter determinant lower bounds or the signed angular margin would overturn the corresponding conclusion.

The retained first-arc controls are described above. For the high-resolution source atlas use the prefix instrument in mode `return --bins 8192 --order 10 --germ-bits 22 --through 65 --late-bins 256`. The receipt is `skew-sharp-8192.json` and the atlas is `skew-A-sharp-8192.json`. For the subsequent exact launch use the following modes with independent controls for each instrument. Files named below are relative to `.local-data/smooth-reception-flight-2026-11-23/history/`.

| Instrument | Mode and data |
| --- | --- |
| [Fold](../evidence/smooth-reception-skew-fold.py) | `outgoing --bins 65536 --steps 2048`, `--atlas skew-A-sharp-8192.json`, `--history skew-B-fold-cells-65536-2048.json`, `--output skew-B-fold-65536-2048.json` |
| [Subwake trailer](../evidence/smooth-reception-skew-trailer.py) | `run --bins 2048` with the same atlas, `--entry skew-B-fold-65536-2048.json`, `--history skew-B-reg-65536-2048-2048.json`, `--output skew-B-birth-65536-2048-2048.json` |
| [Newborn self](../evidence/smooth-reception-skew-second-wake.py) | `run --germ-bits 16 --bins 1024 --until 10` with the same atlas, `--first` the fold receipt, `--event` the second birth receipt, `--fold-history` and `--regular-history` the two corresponding source-cell files, `--output skew-self-joined-1024.json` |
| [Regular trailer](../evidence/smooth-reception-skew-coast-enclosure.py) | `run --bins 1024 --targets 23` with the same atlas, `--entry skew-self-joined-1024.json`, `--output skew-correlated-1024.json` |
| [Tail](../evidence/smooth-reception-spatial-tail-enclosure.py) | `prefix --through 23 --energy-barrier .155 --minimum-leader-vx 2.098 --maximum-leader-speed 2.13 --sharp-geometry --prefix skew-correlated-1024.json --output skew-free-trap-projected-23.json` |

The free-prefix and tail evidence is an eventwise interval proof. The independent Cartesian weak-panel evolution exercises a different representation and checks the actual numerical trajectory over thousands of wake times. Varying the interval mesh checks numerical width and implementational sensitivity within the proof.

## Replacing the remote incoming histories

**Derived with checked strict margins.** Exact affine motion back to arbitrarily early times is unnecessary for this skew capture. Keep the stated two straight lines only on $[-H,0]$ where $H=10^{10}$. Before $-H$ either member may follow any $C^2$ curve with speed at most $\nu=0.995$, joined continuously in position and velocity. The older curves can differ arbitrarily far from the extrapolated straight lines. Both orbits have an integral continuation that stays bound, breathes and circulates. The deliberately large sufficient horizons below avoid any assumption about cancellation of the two unrelated old rows.

First set $T=10^7$. Up to time 23 a crude uniform bound on distance from either release site is $10^5$. Before either self source passes its release site the new self chord has a subwake emitter with $s\ge0$, so the receiver displacement from its release site is at most $s+(t-s)=t$. During the two-old-row arcs of $A$ either row contributes at most $2/(3\sqrt3)(1-\nu)^{-1}<77$. The first such arc starts with speed below $1.22$. The positive-time $B$ source on the intervening arc is subwake and within its elapsed time of its original site, giving $|X_A(t)-P_B|\le t$ there. The final old-only arc of $A$ starts before 3.633 with speed below 3 and position magnitude below 10. Before the second birth $B$ travels at subwake speed. During its own young self arc the preceding self-chord argument applies. After its self joins the old branch, either of the two positive-time $A$ rays bounds $|X_B(t)|$ by $\sup_{s\le t,\ s\ge0}|X_A(s)|+t$. These inequalities give the stated crude bound. After 23 the nominal leader speed is below 2.13 and relative speed below 0.667, so $|X_i(t)-P_j|<10^5+3T$ through $T$. For any $s\le-H$ the triangular inequality gives
$$
|X_i(t)-X_j(s)|\le 10^5+3T+\nu|s|<t+|s|.
$$
Thus every reception of the nominal solution through $T$ comes from the unchanged history. The nominal solution satisfies the equation on that entire interval for each allowed replacement.

Beyond $T$ both release sites remain behind the receivers' forward fronts. On a complete past of speed at most $\nu<1$, the old source residual is strictly monotone and tends to $+\infty$ as $s\to-\infty$. Hence each past supplies exactly one ray of age at least $t$. Its contribution is bounded by $1/[(1-\nu)t^2]$. With $C=2/(1-\nu)=400$, the outgoing theorem now uses
$$
I_u=C/T,\qquad I_b=C/(T-M),\qquad I_o=2C/T,\qquad L_*=C/(T-M)^2 .
$$
Use $m=0.14$, $u_0=2.08$, $u_1=2.15$ and the two axial barrier crossings. The energy change after $T$ is below $0.000124889$, and the angular change below $0.001764274$. The nominal prefix and the new tail thereby imply
$$
0.71405<|\mathbf q(t)|<13.77950\quad(t\ge T),\qquad
-0.205164<E_\infty<-0.1556160,\qquad -0.072599<J_\infty<-0.0186423 .
$$
The circular minimum is more than $0.09196$ below the limiting energy throughout the enlarged speed and angular ranges. The conclusion therefore includes persistent radial variation and infinitely many oriented turns. These bounds require no asymptotic velocity of the remotely substituted histories. The [tail instrument](../evidence/smooth-reception-spatial-tail-enclosure.py) first checked a stationary-source impulse from $T$ to infinity against $g(2T)/2$, then ran mode `remote` with `--prefix skew-free-trap-diagnostics-1024.json`, `--control skew-tail-known.json` and `--output skew-arbitrary-remote.json`. The common time $T$ and past duration $H$ are sufficient horizons in this proof. The first entrance of the unmodified trajectory remains time 23.

The same argument yields a qualitative neighborhood in the shape of the histories on $[-H,0]$. Take the $C^3$ norm on this finite interval with one-sided derivatives at zero, and retain the same uniform speed bound on both entire incoming curves. The free launch fixes only the starting positions and velocities, so its acceleration can change at release. On every closed ordinary arc the nominal roots are simple and the source histories have bounded one-sided derivatives. The two positive self births have regular partners and the unique spatial increasing-speed solution depends continuously on its incoming jet. The positive-age fold has a strictly superwake source arc, nonvanishing $G_t$, and the regular two-root half-width equations with the known prior leader motion. Its finite incoming and outgoing states depend continuously on sufficiently close histories. Every subsequent ordinary ray is simple, with uniformly positive age on compact subintervals after the last self join. Thus continuously close incoming paths give solutions close to the nominal one on each fixed time interval through $T$, and the earlier front exclusion remains strict. In particular the perturbed histories enter the outgoing region at $T$. The strict tail estimates persist under a sufficiently small change of that entrance. This establishes existence of a finite-history neighborhood in addition to the unrestricted changes before $-H$. It does not give a numerical radius in the function space.

## Explicit open set of free skew launches

**Computer-assisted.** Translate the initial $A$ position to the origin, rotate its nonzero incoming drift to the positive $x$ axis, and rotate around that axis until the initial $B$ offset has positive $y$ component and zero $z$ component. The following six remaining coordinates are independent. Impose the same half width $2^{-34}$ on each.

| Coordinate | Center |
| --- | ---: |
| $B_x(0)$ | $5.3125$ |
| $B_y(0)$ | $0.4375$ |
| $V_{A,x}(0)$ | $0.98828125$ |
| $V_{B,x}(0)$ | $0.98046875$ |
| $V_{B,y}(0)$ | $-0.0546875$ |
| $V_{B,z}(0)$ | $-0.046875$ |

Each history is the complete affine continuation of its own selected initial state before zero. The source and receiver equations enclose all six ranges simultaneously through both births, the positive-age partner fold and the ordinary entrance at time 23. The verified box gives $0.78180815<|\mathbf q(t)|<12.328503$ and $\dot\phi<-0.00052931$ about the corresponding fixed limiting axis for every $t\ge23$, with
$$
-0.194806<E_\infty<-0.165960,\qquad -0.071027<J_\infty<-0.0202152 .
$$
The exclusion margin above the circular minimum exceeds $0.14676$. The normalization depends smoothly on the original data because the leader drift and the transverse initial offset stay nonzero. Taking the preimage of the interior in the full twelve-coordinate data space gives an open set there. It contains generic perturbations of both original position vectors and both original velocity vectors. The half width describes a sufficient enclosure and gives no measurement of the furthest possible perturbation.

The [joint launch instrument](../evidence/smooth-reception-skew-box.py) first checked all 64 corners of a known six-dimensional interval and a one-ray test at both drift endpoints. It runs the six underlying instruments' controls before changing any launch coordinates. The confirmed run uses `run --bits 34 --germ-bits 22 --transport-prebirth` with the completed `known --directory skew-box-controls` and its own `--directory skew-box-34-sharp`. The stage manifest and exact declared input are in `skew-box-34-sharp/result.json` and its future bounds in `skew-box-34-sharp/tail.json`. A narrower box at $2^{-44}$ gave the same qualitative strict results. Earlier attempts using ordinary rectangular state transport accumulated more uncertainty near the second self birth. They do not establish a boundary of the physical basin.

## Finite, directly enclosed changes in separation

For the freely released dyadic pair, the following three local extrema occur on its actual history. The global trapping theorem above ensures continued breathing. These finite intervals quantify one large opening and closing and establish their orientation without assigning a period.

| Event | Absolute time | Euclidean separation |
| --- | ---: | ---: |
| Minimum before the positive-age partner fold | $(3.59816981489,3.59816981505)$ | $(0.16500128679,0.16500128690)$ |
| Maximum after the second self birth | $(9.8608918,9.8615244)$ | $(7.5547214,7.5557435)$ |
| Minimum after entry to trapping | $(26.5694446,26.5985287)$ | $(1.5188138,1.5235825)$ |

**Computer-assisted.** The incoming receiver remains on its single-old-row polynomial through the first window. On $[3.5,3.7]$ an interval evaluation of $H=\mathbf q\cdot\dot{\mathbf q}$ gives $H'>1.45359$ and opposite endpoint signs. Interval Newton applied to $H=0$ isolates the first listed minimum. At the turn $r''=H'/r>13.35645$. The analytic control is a straight flyby with closest approach at $t=2$, gap $1$, and gap curvature $4$. For the maximum the second-self instrument includes the entire outgoing singular germ with positive gap rate, checks the continuous physical rate on the remaining emission-clock slabs, and finds negative final rate. Whenever the rate enclosure can include zero it evaluates $r''=(|\dot{\mathbf q}|^2-(r')^2)/r+\widehat{\mathbf q}\cdot\ddot{\mathbf q}<-0.99723$. All zeros cross in the same direction, so exactly one occurs on this part of the motion. The instrument first checked the maximum of an independently specified quadratic trajectory. On $[26,27]$ the regular Cartesian enclosure gives $r''>0.20454$ with negative and positive endpoint rates. An interval time-to-zero Taylor bound isolates the last listed minimum. The regular instrument first checked the event bound against a quadratic with known minimum and the curvature formula against an independent nonradial motion.

The three receipts are `skew-incoming-radial.json`, `skew-cycle-maximum.json`, and the completed time-27 receipt `skew-cycle-minimum4096.json` under the history output owner. To reproduce the first use the fold instrument's `incoming-radial --bins 512` with `skew-A-sharp-8192.json` after its `known` mode. For the maximum use the second-self instrument with the same atlas, `--radial-turn --germ-bits 18 --bins 4096 --until 10`, the second birth in `skew-cycle-birth-8192.json`, and its two source-history files. For the last use the regular instrument with `--entry skew-cycle-self8192.json --bins 4096 --targets 12 23 26 27 --radial-window 26 27`. An attempted extension on the same directly propagated interval enclosure reached time 30 and then lost a required margin. The all-time result above uses the separate trapping argument from time 23.

For the entire explicit $2^{-34}$ release box and its neighboring rotations and translations, the early minimum lies in $(0.16500119,0.16500138)$ and the subsequent maximum in $(7.55214,7.55833)$. At time 23 the separation lies in $(2.47611,2.57396)$ with rate below $-0.4359297$. Hence every launch in this box opens by a factor greater than $45.7$ between these two extrema and closes by more than $4.97$ before entering the all-time region. The joint instrument ran its analytic controls in `skew-box-turns-controls` and then `turns --bits 34 --reuse-through-self skew-box-34-sharp` with a distinct destination. Its `skew-box-34-turns/result.json` records the three-stage interval proof. Failure of a root-count, curvature or endpoint-sign enclosure would invalidate the corresponding event conclusion.

![Measured free-pair separation and transverse projection, with three independently enclosed extrema](../../../../../content/assets/images/codex-generated/smooth-reception-skew-capture.png)

The Cartesian trace at step $1/8192$ makes about $10.95$ clockwise turns from time 23 to 320 when viewed along the measured final leader velocity. The proof of infinite winding uses the limiting axis and the signed interval bound above. The [figure instrument](../evidence/smooth-reception-skew-figure.py) checked a manufactured unit-radius helix with exactly two clockwise turns before reading this trace.
