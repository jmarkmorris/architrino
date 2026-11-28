# Alternating lattices under the smooth short-range master-equation variant

The scenario selects the official exploratory composition `smooth-short-range/v1` with coupling, wake speed and reception length all one. Members move freely in three-dimensional Euclidean space. Each strictly past, simple root contributes $p_i p_j\mathbf d/[(1+|\mathbf d|^2)^{3/2}|1-\mathbf n\cdot\mathbf v_j|]$, where $\mathbf d=\mathbf X_i(t)-\mathbf X_j(s)$, $\mathbf n=\mathbf d/|\mathbf d|$ and $t-s=|\mathbf d|$. All linearizations below are about an explicitly balanced history. The finite blocks generally have nonzero release acceleration and are evolved directly. Prepared histories need only supply consistent positions and velocities at release.

The [collective breathing experiment](smooth-collective-breathing-2026-11-24.md) follows this instability through free nonlinear release. It includes a second stationary arrangement of neutral doublets and a [localized three-dimensional disturbance](smooth-local-breathing-disturbance-2026-11-24.md) of the oscillating array.

## Infinite stationary cubic checkerboard

Let $\mathbf X_m=a m$, $m\in\mathbb Z^3$, $a>0$, $p_m=(-1)^{m_1+m_2+m_3}$. A cube of lattice offsets centered on each receiving member contains both members of every pair $m,-m$. Their acceleration contributions cancel exactly. The infinite stationary acceleration is zero under this symmetric exhaustion. The norms of its individual rows have divergent sum. Equivalently one can sum complete checkerboard cells of $2^3$ neighboring sites. Three finite differences of a smooth inverse-square vector decay as $O(r^{-5})$, making those cells absolutely summable away from the receiver. Changing the cell origin only changes the limiting sum by boundary cell fragments. A face has two tangential alternating differences and gives $O(R^2 R^{-4})$, an edge has one and gives $O(R R^{-3})$, and the finitely many remaining corners give $O(R^{-2})$ on a remote cubic boundary. This prescription agrees with symmetric exhaustion.

**Derived held-source response.** Set $r=a|m|$, $h(r)=(1+r^2)^{-5/2}$, $f(r)=r(1+r^2)^{-3/2}$, $\mathbf n=m/|m|$ and $H=(1+r^2)^{-3/2}I-3r^2h(r)\mathbf n\mathbf n^T$. The tensor $H$ is the derivative of a held-source row with respect to receiver displacement. Cubic symmetry gives total stiffness $AI$ with $A=\sum_{m\ne0}p_m h(r)$. Including the omitted center gives $1+A\in(0,1)$ because $h$ is a positive mixture of Gaussians, and each complete signed Gaussian sum is the cube of $\theta_4\in(0,1)$. Displacement of a single receiver with all emission paths held initially gives acceleration toward its reference site for every spacing. The collective dynamics must also account for perturbed emission.

**Derived collective response.** The full linearized row is $p_m[H(\mathbf u_i(t)-\mathbf u_j(t-r))+f(r)\mathbf n\mathbf n^T\dot{\mathbf u}_j(t-r)]$. Variation of the emission time multiplying the stationary source velocity vanishes here. The last term comes from differentiating the reception Jacobian. In a staggered mode $\mathbf u_i=p_i e^{\lambda t} b$, historical source terms acquire the same sign for every lattice offset. Their sums converge absolutely for $\lambda>0$. Cubic symmetry again gives a scalar equation
$$
 F(\lambda)=A-\lambda^2+\sum_{m\ne0}e^{-\lambda r}\left[-h(r)+\frac{\lambda}{3}f(r)\right]=0 .
$$

**Derived existence at every spacing.** As $\lambda\downarrow0$, the velocity sum tends to $4\pi/(3a^3)$. Indeed $f(r)=r^{-2}+O(r^{-4})$ at large $r$. The contribution of the difference after multiplication by $\lambda$ tends to zero. Writing $x=\lambda a m$ in the remaining sum gives the Riemann integral of $e^{-|x|}/|x|^2$. Contributions with $0<|x|<b$ are $O(b)$, using cubic shell counts, and the exponential tail gives uniform truncation at large $|x|$. Consequently
$$
 F(0+) = \frac{4\pi}{3a^3}-2\sum_{m:\,p_m=-1}h(a|m|)>0.
$$
For the strict inequality, write $\theta_3(t)=\sum_n e^{-tn^2}$, $\theta_4(t)=\sum_n(-1)^n e^{-tn^2}$ and $\theta_2(t)=\sum_n e^{-t(n+1/2)^2}$. Twice the odd-site Gaussian sum equals $\theta_3(t)^3-\theta_4(t)^3$. Poisson summation gives $(\pi/t)^{3/2}(\theta_3(\pi^2/t)^3-\theta_2(\pi^2/t)^3)$. Jacobi's identity $\theta_3^4=\theta_2^4+\theta_4^4$ and strict subadditivity of the three-quarter power give $\theta_3^3-\theta_2^3<\theta_4^3<1$. Mixing by the positive Gaussian representation of $h$ bounds twice the odd-site sum strictly below $a^{-3}\int_{\mathbb R^3}h(|x|)\,dx=4\pi/(3a^3)$. The right-hand limit excludes the operation of first setting $\lambda=0$ in every remote row.

**Derived uniqueness.** Let $Z,W$ be independent gamma variables of unit rate with shapes $3/2,1/2$. The completely monotone scalar $(1+r^2)^{-3/2}e^{-\lambda r}$ equals $\mathbb E[e^{-r^2(Z+\lambda^2/(4W))}]$. The divergence divided by three of $x$ times this scalar equals $[h(r)-\lambda f(r)/3]e^{-\lambda r}$. The Gaussian lattice sum of the divergence is
$$
 T(x)=\sum_{m\in\mathbb Z^3}(1-2x|m|^2/3)e^{-x|m|^2}
 =\left(\frac{\pi}{x}\right)^{3/2}\sum_{n\ne0}\frac{2\pi^2|n|^2}{3x}e^{-\pi^2|n|^2/x}.
$$
The direct series has strictly positive derivative for $x\ge5/2$ and the reciprocal series has strictly positive derivative for $x\le2\pi^2/5$. The ranges overlap and $T$ increases strictly from zero to one. For positive $\lambda$ the Gaussian mixture can be summed term by term, since the absolute majorants of its divergence terms are summable under exponential damping. Thus
$$
 F(\lambda)=1+A-\lambda^2-\mathbb E[T(a^2(Z+\lambda^2/(4W)))] .
$$
It decreases strictly to negative infinity, with $F'(\lambda)\le-2\lambda$ at positive $\lambda$ by smoothness of the exponentially convergent original sum. Every spacing has exactly one positive growth rate in this staggered, real-exponential sector. Complex roots, other wavevectors and nonlinear long-time behavior are separate questions.

### A spatially localized disturbance also excites growth

**Derived linear result.** A Bloch Fourier component with dimensionless wavevector $k\in[-\pi,\pi]^3$ has real symmetric characteristic matrix
$$
 D(s,k)=(s^2-A)I-B(s,k),\qquad B(s,k)=\sum_{m\ne0}p_m e^{-sr}\cos(k\cdot m)\big[-H+s f(r)\mathbf n\mathbf n^T\big].
$$
For real $s>0$ the series and its derivatives converge absolutely. At the staggered corner $Q=(\pi,\pi,\pi)$ one has $D(s,Q)=-F(s)I$. If $s_*$ is the positive root, $D_s(s_*,Q)$ is positive definite. For any sufficiently small $\delta>0$, on some open neighborhood of $Q$ the matrices $D(s_*-\delta,k)$ and $D(s_*+\delta,k)$ have opposite strict signs and $D_s$ is positive definite throughout. Every ordered eigenvalue crosses zero inside that interval. A whole-past staggered mode therefore has neighboring growing modes in a band of positive measure.

Release a single site with unit velocity in a Cartesian direction $b$. Prepare its displacement $b\psi(t)$ on $[-L,0]$, with $L<a$, $\psi(-L)=\psi'(-L)=\psi(0)=0$, $\psi'(0)=1$ and $\sup|\psi|=O(L)$, for example $\psi(t)=t(1+t/L)^2$. Every other site is undisturbed and the earlier history is stationary. First-order evolution exists for finite times by the method of steps, since the first delayed source is at age $a$ and only finitely many rows sample post-preparation times on each bounded interval. The receiver tensor is the finite scalar $AI$. In fact at each finite time the disturbed sites lie in the wake cone from the one-site preparation because each intersite delay equals the distance.

If the linearized displacement and velocity in $\ell^2(\mathbb Z^3)$ were bounded by $C e^{\sigma t}$ for some $\sigma<s_*$, their Laplace transforms would exist pointwise for almost every $k$ and all real $s>\max(0,\sigma)$. This follows by first using Fubini with any smaller rational positive exponential weight above $\sigma$, then continuity in $s$. The transformed equation is
$$
 D(s,k)\widehat u(s,k)=[I+\Psi(s) B(s,k)]b,\qquad \Psi(s)=\int_{-L}^0 e^{-st}\psi(t)\,dt .
$$
The initial unit velocity supplies the identity. Integration by parts for the past source velocity gives $s\Psi$ because both endpoint displacements vanish. The same identity holds simultaneously in $s$ for almost every $k$ by countability and continuity. At a real positive crossing in the band, projection onto any unit nullvector $z$ requires $[1+(s^2-A)\Psi(s)]\,z\cdot b=0$. Taking $L$ sufficiently small keeps the first factor strictly positive uniformly near $s_*$. The three Cartesian directions cannot all satisfy the second condition at the same nonzero nullvector. Cubic rotations make the three one-site launches equivalent in norm. Hence each violates every such exponential upper bound and its upper asymptotic growth exponent in the displacement-velocity norm is at least $s_*$. This is a linearized, finite-energy disturbance result. It does not identify a nonlinear saturated state or establish that a finite box reproduces the infinite growth rate.

### Numerical measurements

The [spectral instrument](../../../../../scripts/lattice-research/smooth-checkerboard-spectrum.py) evaluates the Gaussian mixture after subtracting the exactly transformed $s=0+$ alias sums. It uses $\widehat h(k)=4\pi |k|K_1(|k|)/3$, nonnegative reciprocal shell multiplicities and Gaussian quadrature. Its pre-target controls compared the Gaussian divergence kernel with direct sums on a $53^3$ cube and checked the first exact shell populations. For spacings $0.75$ through $8$ the independent original real-space characteristic residual at the measured roots was below $1.3\times10^{-13}$ with truncation at $sr\ge32$. The rates are measured floating-point values. The existence and uniqueness conclusion follows from the inequalities above.

| Spacing $a$ | Positive staggered rate $s_*$ | Held-source scalar $A$ |
|---:|---:|---:|
| 0.20 | 0.00000058104 | -0.99999996 |
| 0.25 | 0.000048055 | -0.99999550 |
| 0.35 | 0.00479254 | -0.999299995 |
| 0.50 | 0.06813624 | -0.97848349 |
| 0.75 | 0.24809263 | -0.80006627 |
| 1.00 | 0.35907885 | -0.53448809 |
| 1.50 | 0.39366927 | -0.19258606 |
| 2.00 | 0.34481600 | -0.07074463 |
| 3.00 | 0.24178487 | -0.01322667 |
| 4.00 | 0.17490937 | -0.00358088 |
| 6.00 | 0.10488994 | -0.00051980 |
| 8.00 | 0.07134938 | -0.00012771 |

The initial anti-alignment of source polarity and displacement is essential to this mode. A held-source test, a permanently stationary checkerboard or a short simulation at small spacing can all show a quiet center while the full linearized system admits growing disturbances.

### Dense and sparse limits

**Derived.** Write $S_\lambda=\mathbb E[T(a^2(Z+\lambda^2/(4W)))]$. Gaussian Poisson summation gives
$$
 1+A=a^{-3}\sum_{n\in\mathbb Z^3}\widehat h\left(\frac{2\pi}{a}\left|n+(1/2,1/2,1/2)\right|\right),\qquad S_{0+}=a^{-3}\sum_{n\ne0}\widehat h(2\pi|n|/a).
$$
The first formula has eight nearest reciprocal sites at radius $k_0=\pi\sqrt3/a$. The nearest radius in the second formula is $2\pi/a$. The positivity and exponential decay of $K_1$ give $F(0+)\sim(32\pi/3)a^{-3}\sqrt{\pi k_0/2}\,e^{-k_0}$ as $a\downarrow0$. Using $\sqrt W$ as the integration variable, then rescaling it by $a\lambda$, gives
$$
 \frac{S_\lambda-S_{0+}}{a\lambda}=\frac{2}{\sqrt\pi}\int_0^\infty e^{-(a\lambda v)^2}\,\mathbb E\left[T\left(a^2Z+\frac1{4v^2}\right)-T(a^2Z)\right]dv.
$$
The integrand is bounded by $\min(1,\sup|T'|/(4v^2))$. The derivative is bounded by the direct and reciprocal series at their respective endpoints. At the positive root $\lambda=s_*<\sqrt{1+A}$, dominated convergence gives the limit
$$
 C_0=\frac{2}{\sqrt\pi}\int_0^\infty T(1/(4v^2))\,dv=\frac{2}{3\pi^3}\sum_{n\ne0}|n|^{-4}.
$$
The last equality integrates the positive reciprocal Gaussian series term by term. Since $s_*/a\to0$, $s_*^2$ is negligible relative to $C_0a s_*$. Hence
$$
 s_*(a)\sim \frac{32\pi}{3C_0}\sqrt{\frac{\pi^2\sqrt3}{2}}\,a^{-9/2}e^{-\pi\sqrt3/a},\qquad a\downarrow0.
$$

At large spacing the original velocity sum uses $f(a|m|)=a^{-2}|m|^{-2}+O(a^{-4}|m|^{-4})$, while the two static sums are $O(a^{-5})$. Set $\mu=a s_*$. The bound $\sup_{\mu>0}\mu\sum_{m\ne0}e^{-\mu|m|}|m|^{-2}<\infty$ yields $s_*=O(a^{-3/2})$, hence $\mu\to0$. The same Riemann-sum limit used above gives
$$
 s_*(a)\sim\sqrt{4\pi/3}\,a^{-3/2},\qquad a\to\infty .
$$
Continuity of the simple positive root in $a$, positivity at finite spacing and vanishing at both endpoints imply that at least one finite spacing maximizes the staggered rate.

## Finite alternating squares and cubes

For $d=1,2,3$ put one member at $(a(t)/2)\sigma$ for each $\sigma\in\{-1,+1\}^d$ with polarity $\prod_i\sigma_i$. Embed the block in three-dimensional space and take $a$ as a signed side coordinate. Permutation and reflection symmetry preserve this subspace under the free law. Subwake motion gives one partner arrival per source, except that a coincident source at a common contact has no strictly past arrival. The member's own row has no strictly past root. Let $k$ be the number of coordinates flipped at a given source relative to the all-positive receiving corner. Write $a_s=a(s_k)$, $r_+=(a(t)+a_s)/2$, $r_-=(a(t)-a_s)/2$. Its age $R_k=t-s_k$ and denominator $J_k$ obey
$$
 R_k^2=k r_+^2+(d-k)r_-^2,\qquad J_k=1-\frac{a'(s_k)}{2R_k}[(d-k)r_--kr_+] .
$$
The exact scalar equation, with a zero contribution at coincidence, is
$$
 a''=2\sum_{k=1}^d(-1)^k\frac{\binom{d-1}{k-1}r_++\binom{d-1}{k}r_-}{(1+R_k^2)^{3/2}J_k}.
$$
These are the original per-hit rows counted by multiplicity. A subwake speed margin bounds the denominator away from zero. The causal age is Lipschitz with respect to the position history by the same margin. On uniformly bounded-acceleration histories, evaluating the emission velocity at this age is Lipschitz in position and velocity. In particular the map $q\mapsto q/(1-(q/|q|)\cdot v)$ extends by zero at the origin and remains Lipschitz uniformly for $|v|\le V<1$ by its bounded angular derivative. Integrating the equations for position and velocity over a short time gives a contraction on histories with a common velocity Lipschitz bound. This gives the regular subwake continuation used at contacts below.

**Derived stationary release.** At positive stationary side $a$ one has $r_+=a$, $r_-=0$ and
$$
 a''=2a\sum_{k=1}^{d}(-1)^k\binom{d-1}{k-1}(1+ka^2)^{-3/2}<0.
$$
The finite difference is negative by the positive Gaussian representation of $(1+x)^{-3/2}$: the integrand has factor $-e^{-z a^2}(1-e^{-z a^2})^{d-1}$. At small side the pair, square and cube begin with $-2a$, $-3a^3$ and $-(15/2)a^5$, respectively. The cube's fifth power follows from cancellation between seven actual partner receptions. No change to the single-hit response occurs.

**Derived moving expansion.** If $V=\sup|a'|$ is small, then $R_k\le\sqrt{k}|a|/(1-\sqrt d V/2)$ and $R_k\ge\sqrt{k}|a|/(1+\sqrt d V/2)$ since replacing $a_s$ by $a$ changes the chord by at most $\sqrt d V R_k/2$. Over such ages let $A_2$ bound the acceleration. Taylor expansion gives $a_s=a-\sqrt{k}|a|a'+O(|a|V^2+a^2 A_2)$ and $a'(s_k)=a'+O(|a|A_2)$. Expanding the grouped source numerator and denominator about their stationary values yields
$$
 a''=F_d(a)+S_d |a|a'+O(|a|V^2+a^2 A_2+|a|^3 V),\qquad
 S_d=\sum_{k=1}^d(-1)^k\sqrt{k}\left[\binom dk-3\binom{d-1}{k-1}\right],
$$
with $F_d$ the exact stationary release above. The numerator change contributes $(-1)^k\sqrt{k}[\binom{d-1}{k}-\binom{d-1}{k-1}]|a|a'$. The denominator contributes $-(-1)^k\sqrt{k}\binom{d-1}{k-1}|a|a'$. Their sum has $S_1=2$, $S_2=1-2\sqrt2$ and $S_3=2\sqrt3-3\sqrt2$. Before any acceleration expansion one also has $|a''-F_d(a)|\le C |a| V$ from the chord and denominator bounds. All constants can be uniform for fixed sufficiently small bounds on side and speed and $d\le3$.

### The small square undergoes indefinitely many shrinking crossings

**Derived within the exact square symmetry.** Let $\eta=2\sqrt2-1$. At a common contact prepare side speed $b>0$ with all paths subwake. For $t>0$ no precontact emission can arrive: for $s\le0$ the two distances to the contact site add to less than $t-s$. Thus the future near contact is determined by that speed alone. Set $a(t)=\epsilon Y(\epsilon t)$, $\epsilon=\sqrt b$. When $Y,Y'$ stay bounded on a fixed scaled-time interval, the unexpanded row bound gives $a''=O(\epsilon^3)$. On the initial segment one may use the affine past through contact, which cannot affect future acceleration. The moving expansion therefore gives
$$
 Y''=-3Y^3-\eta|Y|Y'+O(\epsilon^2),\qquad (Y,Y')(0)=(0,1).
$$
Finite-time continuous dependence, with a first-exit bound from a slightly larger compact box, gives uniform position and velocity convergence to the limiting ODE, including its next transverse zero. For positive $Y$ set $u=Y'/Y^2$. Then $du/d\tau=-Y(2u^2+\eta u+3)$ and
$$
 d\log Y=-\frac14 d\log(2u^2+\eta u+3)+\frac{\eta}{4}\frac{du}{2u^2+\eta u+3}.
$$
The positive quadratic has no real zeros. As $u$ decreases from $+\infty$ to $-\infty$, $Y\sqrt{|u|}$ has positive finite limits at both ends. The lobe time $\int|du|/[Y(2u^2+\eta u+3)]$ is finite, and the outgoing speed relative to the incoming speed is
$$
 q=\exp\left[-\frac{\pi\eta}{\sqrt{24-\eta^2}}\right]=0.2825641380\ldots .
$$
Thus the exact speed map $P(b)$ satisfies $P(b)/b\to q$ and the return interval is asymptotic to $T/\sqrt b$ for the fixed positive limiting lobe time $T$. Reflection gives the same map after either orientation. Every sufficiently small common launch returns infinitely often, with speeds decreasing geometrically, lobe amplitudes proportional to their square roots and return intervals increasing without bound. It follows that $a,a'\to0$. A square released from a sufficiently small held side enters this regime: scale by its initial side and start the same limiting equation at $(1,0)$. Integrating the descending half with $u$ from zero to $-\infty$ gives a finite, transverse first zero. This is damped breathing inside the exact symmetry, not a nonzero periodic orbit.

### The small cube approaches a point without crossing

**Derived within the exact cube symmetry.** Put $B=15/2$, $\eta=3\sqrt2-2\sqrt3>0$. Choose any $M>B/\eta$. For sufficiently small held side $a_0>0$, the strip $-M a^4\le v=a'\le0$ is forward invariant until a possible contact. To see this, consider the first prospective boundary exit. Throughout the past strip and original held history the global speed bound is $M a_0^4$. Every recent sampled side is between $a$ and $(1+O(a_0^4))a$, by the chord bound. Hence the recent velocities are $O(a^4)$ and the unexpanded bound gives $|a''|=O(a^5)$ throughout the needed short recent interval. These estimates apply across the release by using zero acceleration on its prepared side. The moving expansion now gives uniformly
$$
 v'=-Ba^5-\eta a v+O(a^7).
$$
At $v=0$ the derivative is negative. At $v=-Ma^4$, $(v+Ma^4)'=(M\eta-B)a^5+O(a^7)>0$. The bound $v\ge-Ma^4$ gives $a(t)\ge(a_0^{-3}+3Mt)^{-1/3}$ and excludes finite-time contact. The strict subwake bound and local continuation extend the trajectory to all positive times.

If $a$ tended to a positive limit, the finite total variation of $a$ and bounded $v'$ would give $v\to0$. Then the exact source delays and velocities would approach those of a stationary positive cube, so $v'\to F_3(a_\infty)<0$, a contradiction. Thus $a\to0$. For $w=-v/a^4$, one has $w'=a(B-\eta w)+O(a^3)$, with $w$ bounded. The integral of $a$ over time diverges by the lower bound. Changing time to $\int a\,dt$ gives $w\to B/\eta$, and consequently
$$
 a(t)\sim\left(\frac{3B}{\eta}t\right)^{-1/3},\qquad a'(t)\sim-\frac{B}{\eta}a(t)^4.
$$
This is monotone algebraic coalescence. At larger initial sides the same cube can cross and re-expand before slowing. Arbitrary perturbations outside the invariant square or cube subspace are not covered by the radial conclusions.

## Finite three-dimensional perturbations

**Measured with matched histories.** The [Cartesian EOM adapter](../../../../../scripts/lattice-research/smooth-finite-lattice-eom.py) compared the EOM solver's `smooth-short-range/v1` Cartesian output with an independently coded scalar-delay root found by Brent bisection/interpolation for each ordered pair. A closed-form isolated opposite pair at separation two passed first. Eighteen 2D and 3D stationary releases covered two through four sites per edge and spacings $1/2,1,2$. The largest per-component release discrepancy was below $10^{-15}$. In the $3^3$ block at spacing one, the center's acceleration is exactly zero by inversion symmetry. Mean radial components at face centers, edge centers and corners were about $-0.017239,-0.073617,-0.128748$. The spacing-one $4^3$ block begins with outward radial component $+0.007533$ at its central eight sites and inward $-0.172758$ at its corners. A finite checkerboard has a different release and a different spectrum from the balanced infinite reference.

For a returning pulse, one central member was moved by a compact cubic displacement of amplitude $1/128$ along the first axis, with two segments of duration $1/8$, and brought to rest before release. Matched release snapshots at eleven different pulse ages resolved the three different source radii $1,\sqrt2,\sqrt3$. At age $1$ only the radius-one shell changed, with maximum acceleration difference $0.00887$. At age $1.375$ the radius-$\sqrt2$ shell alone changed, by up to $0.01619$. At $1.6875$ the radius-$\sqrt3$ shell alone changed, by up to $0.01140$. At age $2$ all member accelerations agreed with the held preparation. An unreturned pulse or a continuously moving source has different causal coverage.

**Measured freely evolved blocks.** The [Cartesian trajectory instrument](../../../../../scripts/lattice-research/smooth-finite-lattice-trajectory.cpp) solves every subwake source root on a piecewise Hermite position history using safeguarded residual checks, and updates all member positions and velocities. Its analytic controls recovered an isolated moving member and the known initial acceleration of an opposite pair. A Bézier control bound checks the speed of every committed polynomial span. It stops before a span reaches $0.97$ and its output beyond that point is unavailable. The independent [complete-root panel instrument](../../../../../scripts/lattice-research/smooth-lattice-all-roots.cpp) uses the [spatial weak-integral implementation](../../../../../scripts/collinear-research/smooth-spatial-formation.cpp) to integrate all strictly past old and newborn branches over piecewise affine panels. Its controls include an analytic oblique fold, spatial rotation of that fold, agreement of tree search with brute force on a known archive and an isolated affine 3D launch.

Hold the spacing-one $3^3$ checkerboard with the center at the origin. The compact preparation moves only the center, with $b=(1,2,3)/(32\sqrt{14})$, $L=1/4$, displacement $b\,t(1+t/L)^2$ on $[-L,0]$, and zero displacement earlier. Thus the center is back at its resting *position* at release with *velocity* $b$. Compare an all-past affine path of that same center reaching the same position and velocity, stationary reference histories, and common all-past drift $b$ of every member. Relative to the matched stationary release, for the compact case the RMS position change was $0.01166$ at $t=3$ and $0.02942$ at $t=6$. The one-site affine preparation gave $0.01458$ and $0.05113$ and the common-drift release gave $0.04254$ and $0.06040$. These numbers use the original coordinate system and include any net translation. The compact perturbation's center shift at $t=6$ was $0.08825$, and its eight corners had RMS shift $0.03047$. At the same spacing in a $5^3$ block the $t=3$ corner RMS shift was about $7\times10^{-6}$; the $3^3$ corners already shifted by $0.00537$. Finite wake travel and moving open boundaries matter in these comparisons.

For the spacing-one 27-member compact release, the largest $t=6$ Cartesian position difference between the EOM solver and the independent Hermite instrument declined from $0.01707$ to $0.00861$ to about $0.0043$ at EOM steps $1/32,1/64,1/128$. The reported EOM runs were display-only. They corroborate a refined finite trajectory, with observed roughly first-order convergence of this published profile. No finite-block evolution in these experiments measures the infinite Bloch exponent directly.

### All-time dispersion from an explicit 27-member history

**Measured formation.** At spacing $1/2$ the same one-site compact preparation leads to a very different finite evolution. At $t=24$ the finest of the initial panel runs had minimum pair separation $16.65$, maximum separation $98.13$, and all 27 speeds in $[1.780,2.913]$. Separate complete-root runs at steps $1/64,1/128,1/256$ with ten-point quadrature continued through $t=72$. Finite-step integration across the many wake arrivals is numerical. The initially stationary comparison has simultaneous arrivals and panel iteration stopped near $t=4.48$ for some meshes. At spacings one and two the compactly disturbed block encountered downward wake-speed boundaries around $7.48$ and $11.41$, respectively. Those events stop these branch studies. They do not establish a unique subsequent trajectory.

The separate EOM solver comparison at spacing $1/2$ has an important time boundary. At $t=4.5$ its maximum Cartesian difference from the complete-root panel run fell through $0.06641$, $0.03163$, $0.01443$, $0.00702$, $0.00358$ as the step halved from $1/32$ to $1/512$. At $t=6$ the same five steps gave $0.752$, $1.467$, $0.370$, $0.832$, $0.403$, with no observed monotone convergence across the accumulated folds. At $t=12$ one EOM profile stopped for numerical resource exhaustion. These tests support the early evolution and do not independently establish the later numerical scattering from the original release.

**Derived tail and exact prepared-history witness.** At $T=64$, round the sampled positions and velocities of the spacing-$1/2$ compact run to integer multiples of $2^{-24}$ at every eighth of a time unit. Interpolate by cubic Hermite spans including the compact preparatory interval $[-1/4,0]$ and use the original 27 static sites at all earlier times. Release this exactly specified $C^1$ history from its terminal positions and velocities. This construction supplies a true master-equation initial *history*. It does not retrospectively turn the measured prefix into a validated solution from the original kick.

For every ordered receiver/source pair choose a rational vector $e_{ij}$ with $|e_{ij}|\le1$. For each nonself pair the [exact-integer certificate](../../../../../scripts/lattice-research/smooth-lattice-scattering-certificate.py) verifies
$$
 (X_i(T)-X_j(s))\cdot e_{ij}>T-s\quad(-1/4\le s\le T),\qquad
 v_i(T)\cdot e_{ij}>1+\delta,\quad (v_i(T)-v_j(T))\cdot e_{ij}>2\delta
$$
with $\delta=1/64$. For a self pair the first inequality holds on $s<T$, ending in equality at the simultaneous endpoint, and the receiver-speed bound still holds. Each source clock $e_{ij}\cdot X_j(s)-s$ is a cubic polynomial. Its four Bernstein controls bound it on a complete span. Every control was strictly below the terminal clock except for the final self endpoint. The strict neighboring control supplies strict interior inequality there as well.

Assume provisionally $|v_i(t)-v_i(T)|<\delta$ for each member. Projection then excludes every pulse-era and later source from the backward wake cone. Indeed for $T\le s\le t$, $i\ne j$,
$$
 e_{ij}\cdot(X_i(t)-X_j(s))-(t-s)
 =e_{ij}\cdot(X_i(T)-X_j(T))+\int_T^s e_{ij}\cdot(v_i-v_j)\,du+\int_s^t(e_{ij}\cdot v_i-1)\,du>0 .
$$
For $s<T$, use the certified earlier clock plus the positive last integral from $T$. For post-inlet self paths only that last positive integral is needed. The earlier static source at each site $x_j^0$ contributes exactly one root because its source time $t-|X_i(t)-x_j^0|$ lies before $-1/4$. Consequently the full acceleration reduces exactly to $p_i\sum_j p_j g(X_i-x_j^0)$ with $g(x)=x/(1+|x|^2)^{3/2}$. The static root from each member's own prepared past is included.

Here $\sum p_j=1$, $\sum p_jx_j^0=0$, $|x_j^0|<1$ and $\sum|x_j^0|^2=13.5$. Differentiating $g$ twice yields $\|D^2g(x)\|\le24/|x|^4$. Taylor's formula therefore gives
$$
 \left|\sum_j p_jg(X-x_j^0)\right|\le |X|^{-2}+162/(|X|-1)^4.
$$
For each receiver a dyadic unit-ball vector $u_i$ supplies $R_i=u_i\cdot X_i(T)>1$, $U_i=u_i\cdot v_i(T)>\delta$ and $|X_i(t)|\ge R_i+(U_i-\delta)(t-T)$. The all-time integral bound is
$$
 |v_i(t)-v_i(T)|\le\frac{1/R_i+54/(R_i-1)^3}{U_i-\delta}<\delta .
$$
The strict inequality closes the bootstrap. The ordinary static-field ODE is smooth on this chart and gives the unique continuation there. All 27 velocities converge. Every pair's projected separation increases at a strictly positive uniform rate so the limits are distinct; each trajectory has $X_i(t)=t v_{i,\infty}+O(\log t)$. The separating inequalities and velocity budget also persist under sufficiently small $C^1$ perturbations of the finite prepared spans with the same fixed stationary ancient sites, with the final self span controlled by its strict endpoint clock derivative. This gives an open set of dispersing prepared histories.

On the finest reconstructed history the certificate checked all 702 nonself directions and 27 self directions. Its least certified receiver margin above wake speed was $0.12906$, least nonself projected velocity difference $0.12909$, minimum radial position $107.71$, minimum radial speed $1.7904$, and maximum remaining all-time velocity change below $0.005257$. The other two reconstructed histories also passed independently. The receipts are `.local-data/smooth-six-hour/lattice/scattering-exact-h*.json`. A nonstatic causal root, a non-strict clock Bernstein control other than the stated self endpoint, or violation of the integrated velocity budget would falsify this tail conclusion. Fully enclosing the original free evolution through its many wake crossings remains open.

### Growth away from the exact square and cube symmetries

The shrinking blocks have unbounded linear gain in perturbations outside the invariant shape. The [variational derivation and independent Cartesian comparisons](smooth-block-symmetry-breaking-2026-11-24.md) identify a normal polarity dipole that grows as a power of time on the shrinking square and a dipole that grows at a stretched-exponential rate on the slowly coalescing cube. At held side $0.1$ an off-symmetry one-member speed of $10^{-4}$ in direction $(1,2,3)$ took the cube to diameter about $1.56$ by $t=21.5$ and the square to about $7.52$ by $t=132$ in the Cartesian subwake instrument. Roundoff alone eventually disrupts an unprojected exactly nominal cube calculation. Use the closed symmetry equations for the exact symmetric branch and genuinely perturbed Cartesian calculations to test its robustness.

The [directed interval shell checker](../../../../../scripts/lattice-research/smooth-checkerboard-enclosures.py) separately encloses the staggered exponent using exact integer shell populations, Arb arithmetic and analytic omitted-shell bounds. At $a=1$ it proves $0.35907883<s_*<0.35907887$; all six moderate-spacing brackets are in `.local-data/smooth-six-hour/lattice/spectrum-arb.json`.

## Figures and reproducibility

The [body-centered comparison](smooth-body-centered-lattice-2026-11-24.md) tests the same equation against a different three-dimensional architecture and includes equal-density rates.

![Staggered growth rates for two infinite lattices and the free finite-block trajectories.](../../../../../content/assets/images/codex-generated/smooth-lattice-staggered-and-finite-blocks.png)

![The freely evolving spacing-one finite lattice and changes from its matched held preparation.](../../../../../content/assets/images/codex-generated/smooth-lattice-local-pulse.png)

![Measured dispersion from the original compact pulse, with the separate exact prepared-history tail qualification.](../../../../../content/assets/images/codex-generated/smooth-lattice-27-member-dispersion.png)

All receipts and full trajectories are under `.local-data/smooth-six-hour/lattice/`. From the checkout root, use the shared Python environment and the freshly built `.tmp/eom-native-dev/eom_borg_shadow_cli`. The examples below give the isolated controls, the principal original-release calculation and the separate tail verification. A control pass precedes target measurements. The research executables can be placed in `.tmp/smooth-six-hour/lattice/`.

```bash
p="${AAA_VENV:-../.venv}/bin/python"
out=.local-data/smooth-six-hour/lattice
bin=.tmp/smooth-six-hour/lattice
src=scripts/lattice-research
mkdir -p "$out" "$bin"
"$p" "$src/smooth-finite-lattice-eom.py" --control --output "$out/eom-control.json"
"$p" "$src/smooth-finite-lattice-eom.py" --points 3 --dim 3 --spacing 1 --prep compact --speed .03125 --width .25 --end 6 --step .015625 --output "$out/free-engine-compact-t6-h.015625.json"
"$p" "$src/smooth-checkerboard-spectrum.py" --control --output "$out/spectrum-control.json"
"$p" "$src/smooth-checkerboard-enclosures.py" --control --output "$out/spectrum-arb-control.json"
"$p" "$src/smooth-checkerboard-enclosures.py" --output "$out/spectrum-arb.json"
c++ -O3 -std=c++17 "$src/smooth-lattice-all-roots.cpp" -o "$bin/allroots"
"$bin/allroots" --controls
"$bin/allroots" 3 3 .5 compact .03125 .00390625 72 10 .125 "$out/scatter-n3-a.5-compact-h.00390625.csv"
"$p" "$src/smooth-lattice-scattering-certificate.py" --control --receipt "$out/scattering-exact-control.json"
"$p" "$src/smooth-lattice-scattering-certificate.py" --input "$out/scatter-n3-a.5-compact-h.00390625.csv" --T 64 --receipt "$out/scattering-exact-h.00390625.json" --inlet "$out/scattering-inlet-h.00390625.npz"
```

The [figure script](../../../../../scripts/lattice-research/smooth-lattice-figures.mjs) generates these SVGs from the retained research traces. Rendering those files at their intrinsic dimensions using headless Chrome reproduces the cataloged PNG layout. The [trajectory reduction](../../../../../scripts/lattice-research/smooth-lattice-observables.py) provides matched baseline, shell and independent EOM comparisons. Its affine trajectory extraction and RMS control are available with `--control`. Historical coverage, finite boundary geometry and the state at which each conclusion starts are part of these records.
