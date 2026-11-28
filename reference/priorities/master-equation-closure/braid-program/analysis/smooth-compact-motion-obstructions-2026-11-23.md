# Obstructions to bounded free motion under smooth sharp-root reception

The scenario throughout is the proposed universal sharp-root comparison with $K=c_f=\ell=1$. No surface acceleration enters the equations. The one-polarity obstruction uses only positive radial scalar hit weights. The other results assume simple, strictly subwake histories and use the specified smooth radial kernel.

## An antipodal opposite pair cannot remain on a fixed sphere

**Derived at every radius.** Let an isolated opposite-polarity pair occupy $x(t)$ and $-x(t)$ on a laboratory sphere with fixed center at their inversion midpoint and radius $R>0$. The motion need not be planar, uniformly rotating or periodic. Both antipodal histories are strictly subwake with a common speed bound $q<1$. A single strictly past partner arrival yields

$$
x''(t)=-h(t)[x(t)+x(s)],\qquad s=t-\tau,\quad \tau=|x(t)+x(s)|,\quad h=\frac{1}{(1+\tau^2)^{3/2}D}>0.
$$

The angle $c$ between $x(t)$ and $x(s)$ satisfies $\tan(c/2)=|x(t)-x(s)|/|x(t)+x(s)|\le q$. Because $x\cdot x''=-|x'|^2$ on the sphere and $x(t)\cdot[x(t)+x(s)]=\tau^2/2$, the speed obeys $|x'|^2=h\tau^2/2>0$. The Euclidean curvature of the path, including arbitrary nonplanar motion, is at most

$$
\frac{|x''|}{|x'|^2}=\frac2\tau=\frac{1}{R\cos(c/2)}\le \frac{\sqrt{1+q^2}}R=\kappa_*.
$$

The arclength $L$ traveled from $s$ to $t$ is at most $q\tau\le2qR$. Hence $\kappa_* L\le2q\sqrt{1+q^2}<2\sqrt2<\pi$. Along a path of curvature at most $\kappa_*$, the angle between the current unit tangent $T(t)$ and a unit tangent arclength $u$ earlier is at most $\kappa_*u$. Integration against the earlier tangents gives

$$
T(t)\cdot[x(t)-x(s)]\ge\int_0^L\cos(\kappa_*u)\,du=\frac{\sin(\kappa_*L)}{\kappa_*}>0.
$$

The received acceleration thus increases the squared speed at every admissible event, since $x'\cdot x(t)=0$ and

$$
\frac{d}{dt}|x'(t)|^2=2h x'(t)\cdot[x(t)-x(s)]>0.
$$

There is a uniform finite-duration consequence. Put $d_-=2R/\sqrt{1+q^2}$, $h_-=[(1+4R^2)^{3/2}(1+q)]^{-1}$, $v_-^2=h_-d_-^2/2$, and $b=\sin(2\sqrt2)/(2\sqrt2)>0$. Then $\tau\ge d_-$, $h\ge h_-$, $|x'|\ge v_-$, and the tangent projection is at least $bL\ge b v_- d_-$. After the spherical history covers two maximum lags, squared speed increases at least $2h_- b v_-^2 d_-$ per unit time. An unforced solution segment with all positions on this sphere and speed bounded by $q$ therefore has duration at most $4R+q^2/(2h_- b v_-^2 d_-)$. The estimate is conservative. It rules out indefinite residence and any antipodal spherical breather in this chart.

For a fixed centered ellipsoid $x=Gy$, $|y|=1$, the transformed acceleration is still $y''=-h(y(t)+y(s))$. The same argument in the Euclidean $y$ coordinates holds with $q$ in the angle and arclength bounds replaced by $p=q\|G\|\|G^{-1}\|$. It applies whenever $2p\sqrt{1+p^2}<\pi$. For the application's oblate spheroid this gives $p=q/\text{flattening}$. Outside this sufficient range the proof supplies no sign. The theorem uses central antipodality and a fixed enclosing quadric, neither of which follows merely from having an opposite-polarity pair.

## One polarity and compact motion

**Derived for all simple roots and both speed regimes.** On a strictly convex fixed surface, the chord from any other point of the surface to a receiver has positive projection on the receiver's outward supporting normal. Any same-polarity simple hit consequently gives positive outward acceleration. A path remaining on the surface has nonpositive normal acceleration at the same point. A noncoincident homogeneous-polarity assembly therefore cannot remain on a strictly convex laboratory surface when a positive root is present.

More generally, suppose the compact union of an assembly's complete trajectories attains a farthest point $x$ from a fixed laboratory origin, as happens for periodic trajectories. Every past position $y$ satisfies $2x\cdot(x-y)=|x-y|^2+|x|^2-|y|^2\ge|x-y|^2$. Each positive-delay hit has $x\ne y$. If every member has one polarity, the second derivative of $|x|^2/2$ at that global maximum is $|x'|^2+x\cdot A>0$, a contradiction. Bounded distinct past histories have at least one partner root by continuity since the lag eventually exceeds the maximum chord. This argument allows all strictly positive simple self and partner hits including superwake ones. It does not assign a value at a multiple root. No separated periodic one-polarity motion is possible on any fixed compact surface, nonconvex or otherwise.

## Shrinking a fixed laboratory region

**Derived with fixed population $N$.** Let complete free trajectories stay in a ball of radius $R\le R_0\le1$ about a fixed lab center, and suppose a uniform physical speed ceiling $q<1$ holds for the entire family. Surface shape and periodicity are immaterial for the estimates. Shift the fixed center to zero, set $Y_i=X_i/R$, $U_i=Y_i'$, $q_i\in\{-1,1\}$, $Q=\sum_iq_i$ and $P=\sum_i q_iY_i$. All member paths are distinct at reception or lie in the continuous zero-hit limiting case where the displayed estimates hold. A positive partner lag $d$ is at most $2R$. The acceleration magnitude gives $|Y_i''|\le A=2(N-1)/(1-q)$. Since $|Y_i|\le1$ for all time, elementary one-sided Taylor estimates in the direction $Y_i'(t)$ give $|U_i|\le B=2\sqrt A$. In particular the common physical speed is $O(R)$ as $R\to0$. On a fixed sphere the sharper bound $B=\sqrt A$ follows immediately from the normal acceleration.

Write $r=Y_i(t)-Y_j(t)$ and $z=Y_i(t)-Y_j(t-d)$, so $d=R|z|$. The normalized field differs from its simultaneous linear term $r$ by at most $(4BR+12R^2)/(1-q)$ per unsigned hit. This bound uses $|z-r|\le2BR$, $|(1+d^2)^{-3/2}-1|\le6R^2$, $|D-1|\le BR$, and $|r|,|z|\le2$. Hence

$$
Y_i''=q_i(QY_i-P)+E_i,\qquad |E_i|\le C_1R,\qquad C_1=(N-1)(4B+12R_0)/(1-q).
$$

If $Q\ne0$, take any two members with the majority polarity. Their difference $Z=Y_i-Y_j$ obeys $Z''-|Q|Z=E_i-E_j$. Its bounded entire solution is convolution with $-e^{-\sqrt{|Q|}|t|}/(2\sqrt{|Q|})$. Therefore

$$
\sup_t|Y_i-Y_j|\le 2C_1R/|Q|.
$$

In physical units every pair of majority members is at distance $O(R^2)$. A nonneutral family with multiple majority members and a lower bound proportional to $R$ on all intermember separations cannot persist as $R\to0$. This is a dynamic bound for all fixed compact shapes.

For $Q=0$, every subsequential complete scaled limit satisfies $Y_i''=-q_iP$, by compactness in $C^1$ on bounded time intervals. The functions $q_iY_i-P/N$ have zero second derivative and are bounded on the whole line, so are constants. The limiting solution takes the explicit form

$$
Y_i=a_i+q_i U(t),\qquad U(t)=A_1\cos(\sqrt N\,t)+A_2\sin(\sqrt N\,t),\qquad \sum_iq_i a_i=0.
$$

On the unit sphere, the constant norm forces $a_i\cdot A_1=a_i\cdot A_2=0$, $A_1\cdot A_2=0$, and $|A_1|=|A_2|$ by comparing first and second Fourier harmonics. Any nonconstant limit then has equal circular excursions in parallel planes on at most two heights and two phases. This limiting motion is insufficient to make an exact oscillating small sphere. The first delay correction discriminates it.

## First retardation correction and sustained activity

For the neutral family define the positive semidefinite tensor

$$
L(r)=|r|I+\frac{rr^T}{|r|},\qquad L(0)=0.
$$

The first-order normalized expansion, with no lower bound on the instantaneous distance, is

$$
Y_i''=-q_iP+R\sum_{j\ne i}q_iq_j L(Y_i-Y_j)U_j+E_i^{(2)},\qquad
|E_i^{(2)}|\le (N-1)C_2R^2.
$$

One can take $C_2=[8+2/(1-q)]B^2+6A+12/(1-q)$. Indeed $|d-R|r||\le2BR^2$, and Taylor expansion in the emission time gives $|z-r-R|r|U_j|\le(2B^2+2A)R^2$. Let $J(r)=rr^T/|r|$ with $J(0)=0$. Its global Lipschitz bound $3$ follows by differentiating along a line and continuing through the origin. Thus replacing $RJ(z)U_j(t-d)$ by $RJ(r)U_j(t)$ costs at most $(6B^2+4A)R^2$. The remainder in expanding $D^{-1}$ costs $2B^2R^2/(1-q)$ and the radial profile contributes at most $12R^2/(1-q)$.

Put $w_i=q_iU_i$, $w=P'/N$ and $\epsilon_i=w_i-w$. The bounded primitive $q_iY_i-P/N$ has norm at most two and second derivative at most $2C_1R$. A one-sided Taylor bound yields $|\epsilon_i|\le 4\sqrt{C_1R}=g$. Differentiate the bounded scalar $\mathcal E=(\sum_i|U_i|^2+|P|^2)/2$. This scalar is an algebraic diagnostic derived from the leading equations. No energy conservation law is assumed. Its derivative obeys

$$
\mathcal E'=R\mathcal P+O(R^2),\qquad
\mathcal P=\sum_{i\ne j}w_i\cdot L(Y_i-Y_j)w_j.
$$

The remainder is bounded by $N(N-1)BC_2R^2$. If $D_s=\sum_{i\ne j}|Y_i-Y_j|$, the eigenvalues of $L(r)$ lie between $|r|$ and $2|r|$, so $\mathcal P\ge D_s(|w|^2/2-10g^2)$. Since $\mathcal E$ is bounded, taking long-time averages at each fixed $R$ gives $\limsup_{T\to\infty}\langle D_s|w|^2\rangle_T=O(R)$. Here and below constants depend only on $N,q,R_0$. With a uniform positive lower bound on $D_s$, each member therefore satisfies $\limsup\langle |Y_i'|^2\rangle_T=O(R)$. This requires only a lower bound on the summed distances, which is weaker than a separate lower bound on every pair.

The conclusion also has a separation-independent version. Neutrality gives $N|P|\le D_s$ by writing $NP=\sum_{ij} q_i(Y_i-Y_j)$. Consequently $\langle |P|\,|P'|^2\rangle_T$ has long-time upper limit $O(R)$. The equation $P''+NP=O(R)$ and differentiation of $|P|P\cdot P'$ give

$$
N\limsup\langle |P|^3\rangle_T
\le 2\limsup\langle |P|\,|P'|^2\rangle_T+O(R)=O(R).
$$

The differentiated expression extends continuously through $P=0$ because $p\mapsto |p|p$ is $C^1$. Hölder's inequality then bounds the long-time mean $|P|^2$ by $O(R^{2/3})$. Finally differentiating $P\cdot P'$ gives $\limsup\langle |P'|^2\rangle_T=O(R^{2/3})$. Since $U_i=q_i(w+\epsilon_i)$, the bound for every member is

$$
\limsup_{T\to\infty}\frac1T\int_0^T |X_i'(t)/R|^2\,dt=O(R^{2/3}).
$$

This excludes sustained order-one squared speed in the rescaled laboratory frame as the entire bounded neutral assembly shrinks, even if pairs nearly coincide. It permits slow motion, vanishing-amplitude oscillations, transient bursts and assemblies exceeding the uniform subwake chart. It also permits the finite-size five-member standing orbit proved separately.

As a direct check on the sign and scale of the retardation term, prescribe four distinct trajectories at the two allowed heights on a sphere with scaled circular excursion $0.62$ and angular speed $2=\sqrt4$. A direct absolute-distance root locator passed static and analytically constructed moving-hit controls first. For the prescribed limiting motion the exact normalized excess-power coefficient tends to the analytical value $29.57852594$. Measured values were $22.92455$ at $R=0.2$ and $29.57840$ at $R=0.00078125$. The positive coefficient prevents these prescribed circles from satisfying the finite-radius periodic equations. These are field evaluations of supplied paths, independent of the analytical obstruction. [Retarded field instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/small_sphere.py) Computed coefficients (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/small-sphere-work.json`)

## Resolved periodic clouds cannot move at arbitrarily small size

**Derived.** Fix $N\ge2$, $q<1$ and a dimensionless separation $\delta>0$. There is an $R_*(N,q,\delta)>0$ such that a nonconstant periodic free motion with speeds bounded by $q$, confined to a fixed laboratory ball of radius $R<R_*$, cannot keep all simultaneous intermember distances at least $\delta R$. The period and amplitude are unrestricted. For a fixed sphere of radius $R$ the earlier static neutral-shell obstruction also excludes a stationary neutral solution when $R\le\sqrt2$. For nonneutrality the majority-collapse bound already excludes this geometry for sufficiently small $R$. Consequently **no resolved periodic assembly, including a static one, survives on sufficiently small fixed spheres in this chart**. The threshold here is an existence bound. The proof does not estimate a sharp onset radius for a particular population.

It remains to prove the moving statement for neutrality. All constants in this section may depend on $N,q,\delta$ and the fixed upper radius, and are independent of the period and of the amplitude of the motion. Periodic norms and inner products use averages over one full period. Let $u=(\sum_i\|U_i\|_2^2)^{1/2}$. The goal is to rule out $u>0$ for sufficiently small $R$.

### The quadratic form for dipole-preserving velocities

For any fixed distinct $Y_i$ with minimum separation $\delta$, and any vector array $b_i$ satisfying $\sum b_i=0$, one has

$$
\sum_{ij}b_i\cdot L(Y_i-Y_j)b_j\le-\frac{\delta}{4\sqrt{\pi N}}\sum_i|b_i|^2.
$$

Indeed $L=\nabla^2(|r|^3/3)$. Twice integrating the defining Gaussian integral by parts gives

$$
\frac{|r|^3}{3}=\frac{1}{4\sqrt\pi}\int_0^\infty(e^{-t|r|^2}-1+t|r|^2)t^{-5/2}\,dt.
$$

After differentiating twice, the constant tensor from $t|r|^2$ cancels on the zero-sum array. The remaining Hessian Gaussian quadratic form is nonpositive for each $t$. The Fourier transform of the Gaussian is positive, and its Hessian contracts to a negative multiple of $|\sum_i(k\cdot b_i)e^{ik\cdot Y_i}|^2$ under the spatial Fourier integral. For $t\ge4N/\delta^2$ the diagonal Gaussian Hessians equal $-2t I$, while the sum of off-diagonal norms in each row is at most $2t(N-1)(1+8N)e^{-4N}\le t$. Here $(1+2s)e^{-s}$ decreases for $s\ge1/2$. Thus the Hessian form on this tail is at most $-t\sum|b_i|^2$. Integrating the tail establishes the stated coercive constant. This result concerns the first correction supplied by the delayed master equation.

The negative sign and its uniform coefficient were also checked independently on 420 sampled clouds of three through 24 members after exact controls for the two-point difference and a square. The smallest measured ratio of actual to proved coercivity was 6.47. For a prescribed dipole-free square motion, a separate retarded-root calculation gave first-order work divided by size approaching $-8-4\sqrt2=-13.65685\ldots$. These sampled checks concern the explicit quadratic form and selected histories. [Instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/signed_velocity_form.py) Numerical receipts (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/signed-velocity-form.json`)

### Period-independent relative error in delayed work

Set $s(t)=t-d(t)$. From the exact propagation root $s'=(1-Rn\cdot U_i)/(1-Rn\cdot U_j(s))$ is bounded above and below by positive constants depending only on $q$. The maps $t-\theta d(t)$, $0\le\theta\le1$, satisfy the same bounds. Thus composition on the periodic $L^2$ space has uniformly bounded norm, and $\|f\circ s-f\|_2\le C R\|f'\|_2$ by integrating along the interpolants. This estimate includes periods shorter than the maximum delay. Differentiability here follows from the smooth separated simple-root chart.

The exact normalized row is a sum of $\sigma b_R(z)z/D$ with $b_R(z)=(1+R^2|z|^2)^{-3/2}$, $z=Y_i-Y_j(s)$ and $D=1-Rn\cdot U_j(s)$. In differentiating this row, $z'=U_i-s'U_j(s)$. The potentially singular derivative $n'=(I-nn^T)z'/|z|$ always appears with the factor $z$. This gives the period-independent bounds

$$
\|U''\|_2\le C(u+R\|U'\|_2),\qquad
\|U'\|_2^2=-\langle U,U''\rangle\le C u(u+R\|U'\|_2).
$$

Here vector-array norms sum over all members. The quadratic inequality yields $\|U'\|_2\le C u$. Subtracting the derivative of the simultaneous *linear* rows $-q_iP$ gives the sharper relation $\|U_i''+q_iP'\|_2\le CRu$. To see this, the simultaneous difference derivative $U_i-U_j$ differs from $z'$ by $O_{L^2}(R[u+\|U'\|_2])$, since $|s'-1|\le CR$ and composition costs $O(R\|U'\|_2)$. The factor $b_R/D-1$ is $O(R)$. Its derivative times $z$ costs at most $CR(u+\|U'\|_2)$ by the displayed normal-vector cancellation.

Now retain the exact simultaneous smooth field $F_i^0=\sum_jq_iq_j b_R(r)r$ with $r=Y_i-Y_j$. It is the $i$th gradient of the scalar $-\sum_{i<j}q_iq_j/[R^2\sqrt{1+R^2|Y_i-Y_j|^2}]$. It does zero net work on a periodic history. The relative first-order delay expansion is

$$
\left\|Y_i''-F_i^0-R\sum_{j\ne i}q_iq_jL(r)U_j\right\|_2\le C R^2 u.
$$

For detail, $z-r=\int_{s(t)}^t U_j(a)\,da$ has norm $O(Ru)$. Taylor's integral remainder gives $\|z-r-dU_j(t)\|_2\le CR^2\|U_j'\|_2$ by the bounded-norm interpolants. Since $|d-R|r||\le R|z-r|$ and $U_j$ is bounded, $d$ may be replaced by $R|r|$ at the same cost. In $z/D$ the first denominator correction is $RJ(z)U_j(s)$, $J(z)=zz^T/|z|$. Its replacement by $RJ(r)U_j(t)$ costs $O(R^2u)$ by the Lipschitz bound on $J$ and the shift bound on $U_j$. The remaining denominator terms cost $O(R^2u)$ since one velocity can be bounded uniformly and the other in $L^2$. The variation $b_R(z)-b_R(r)$ is $O_{L^2}(R^3u)$, and multiplying the first-order term by $b_R(r)-1=O(R^2)$ has the same bound. This proves the relative estimate even when the motion amplitude tends rapidly to zero.

Consequently the exact periodic work identity satisfies

$$
|\langle\mathcal P\rangle|\le CRu^2.
$$

In particular, if the signed dipole $P$ is exactly constant, then $\sum w_i=0$ at each instant, and the strict negative form above implies $u=0$ at all sufficiently small $R$. The following argument removes the constant-dipole restriction.

### Separation of the collective and internal motions

Define $E_b=(|P'|^2+N|P|^2)/2$. Summing the first delay expansion with weights $q_i$ gives $P''+NP=R\sum_{ij}L(r)(w+\epsilon_j)+O(R^2)$ uniformly. The summed distances have a positive uniform lower bound, $L(r)\succeq |r|I$, and $\epsilon_j=O(\sqrt R)$ in sup norm. Therefore $E_b'\ge cR|P'|^2-CR^2$ with $c>0$. Also $|P''+NP|\le CR$. On an interval of fixed length $T_0=2\pi/\sqrt N$, variation of constants bounds the difference of $P'$ from the free harmonic motion with the same initial data by $CR$. The harmonic comparison has exactly $T_0E_b(t)$ integrated squared velocity. Thus

$$
E_b(t+T_0)\ge (1+c_1R)E_b(t)-C_1'R^2.
$$

Boundedness under forward iteration forces $\sup_t E_b(t)\le C R$. This strengthens the mean estimate to $\sup_i\|U_i\|_\infty\le C\sqrt R$ for resolved entire motions.

On a periodic trajectory the derivative bounds above imply

$$
\|P'''+NP'\|_2\le CRu,\qquad
\|\epsilon_j''\|_2\le CRu,\qquad
\|\epsilon_j'\|_2\le C\sqrt R\,u.
$$

The last bound follows by integrating $-\epsilon_j\cdot\epsilon_j''$ and using $\|\epsilon_j\|_2\le C u$. For each $L_{ij}=L(Y_i-Y_j)$, $\|L_{ij}'\|_\infty\le C\sqrt R$ by the new sup estimate. Pair $P'''+NP'$ with $L_{ij}\epsilon_j$, integrate the third-derivative term by parts once, and use $\|P''\|_2\le C u$. This yields

$$
|\langle P', L_{ij}\epsilon_j\rangle|\le C\sqrt R\,u^2 .
$$

It remains to bound the simultaneous radial-profile correction in the dipole energy. Write $F_s=\sum_iq_i F_i^0+NP$ and $\Delta=P''+NP-F_s$. Differentiation of the simultaneous profile gives $\|F_s'\|_2\le CR^2u$, while the relative delay estimate gives $\|\Delta\|_2\le CRu$. Periodicity yields $\langle P'''+NP',F_s\rangle=\langle F_s'+\Delta',F_s\rangle=-\langle\Delta,F_s'\rangle$. Also $\langle P''',F_s\rangle=-\langle P'',F_s'\rangle$. Consequently $|\langle P',F_s\rangle|\le CR^2u^2$. This step controls even small-amplitude motion about a configuration with a nonzero constant simultaneous field.

The period average of $E_b'$ is zero. Insert the above estimate on $F_s$, the relative delay expansion, and the collective/internal cross estimate. The positive collective term satisfies $\sum_{ij}\langle P',L_{ij}w\rangle\ge c\|P'\|_2^2$ with $c>0$. It follows that $\|P'\|_2^2\le C\sqrt R\,u^2$. In the complete quadratic work, the collective term and both collective/internal terms now have magnitude at most $C\sqrt R\,u^2$. The two cross sums agree by symmetry of $L_{ij}=L_{ji}$. At each instant $\sum\epsilon_i=0$ and $\sum_i\|\epsilon_i\|_2^2=u^2-\|P'\|_2^2/N$. Strict negativity on this subspace gives

$$
\langle\mathcal P\rangle\le-\frac{\delta}{4\sqrt{\pi N}}u^2+C\sqrt R\,u^2.
$$

For sufficiently small $R$ this contradicts $|\langle\mathcal P\rangle|\le CRu^2$ unless $u=0$. This closes the claimed exclusion. A family allowing coalescence on the scale $R$, unbounded laboratory translation, increasing population, or approach to a wake-speed caustic is outside its uniform hypotheses.

### Neutral static assemblies in arbitrary small balls

A separate argument removes the spherical geometry assumption for neutral statics. For fixed finite charges, define the energy including the constant diagonal terms by $E(X)=\sum_{ij}q_iq_j(1+|X_i-X_j|^2)^{-1/2}$. The strict Gaussian-mixture representation $u(d)=\pi^{-1/2}\int_0^\infty t^{-1/2}e^{-t}e^{-td^2}\,dt$ gives $E\ge0$. Equality implies the signed measure $\sum q_i\delta_{X_i}$ is zero, since the Gaussian's Fourier transform is everywhere positive and distinct point evaluations are linearly independent.

The static equations are precisely the critical-point conditions for $E$. Both $E$ and these equations are semialgebraic. For instance introduce positive auxiliaries $a_{ij}$ with $a_{ij}^2(1+|X_i-X_j|^2)=1$ and write the acceleration using $a_{ij}^3$. A semialgebraic set has finitely many connected components, each joined by semialgebraic paths with a finite smooth subdivision. Along each such path of critical points, $E$ is constant. Thus for fixed $N$ and signs, the set of critical energy values is finite. If neutral configurations fit into balls of radii tending to zero, their energies tend uniformly to $(\sum q_i)^2=0$. Positive critical values cannot accumulate there. Hence sufficiently small neutral static assemblies consist only of coincident sitewise polarity cancellations. Distinct-member neutral equilibria are excluded at that scale on *any* fixed shape, even without a lower bound on the gaps divided by $R$. Together with the moving result this excludes every resolved periodic assembly, moving or stationary, in sufficiently small fixed laboratory balls. [Semialgebraic components, Theorem 2.23](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf) [Differentiable semialgebraic triangulations](https://arxiv.org/abs/1505.03970)

## Planar antipodal pairs of arbitrary shape and frequency

**Derived.** A centrally antipodal isolated opposite pair has no nontrivial periodic planar motion at any radius or amplitude while uniformly subwake. The fixed-sphere theorem already covers nonplanar spherical paths. This independent result permits arbitrary variation of radius in a fixed plane. Put the inversion center at zero. Write $x_s=x(s)$, $x=x(t)$, $d=t-s=|x+x_s|$, $n=(x+x_s)/d$ and $x''=-h(x+x_s)$ with positive $h$. On a periodic motion avoiding zero, write $x=r(\cos\theta,\sin\theta)$ using a continuous angular lift. The angular momentum expression here is the geometric quantity $J=r^2\theta'=x\times x'$, with the planar scalar cross product. Direct differentiation gives $J'=h r r_s\sin(\theta(t)-\theta(s))$.

To control the lifted angle, both endpoints $x_s,x$ lie in the open half-plane with normal $n$. Indeed $|x-x_s|<|x+x_s|$ implies their mutual dot product is positive. The full path between them also stays in that open half-plane. If it reached the dividing line, the sum of the two straight chord lengths to the touching point would be at least the distance between $x$ and the reflection of $x_s$ in that line. The latter distance is at least $d$, as its normal component is exactly $d$. But the total available arclength is at most $qd<d$. Thus the continuous angular increment is in $(-\pi,\pi)$ and $\sin(\theta-\theta_s)$ equals a positive factor times $\theta-\theta_s$.

Use the increasing angular time $\eta=\int_0^t r^{-2}\,dt$. The retarded map becomes $\sigma(\eta)<\eta$, and the angle equation takes the form $\theta_{\eta\eta}=a(\eta)[\theta(\eta)-\theta(\sigma(\eta))]$ with $a>0$. The lift of a periodic path has $\theta=b\eta+w(\eta)$ with periodic $w$. If $b>0$, at a global maximum of $w$ the right side is positive while the left side is nonpositive. If $b<0$, use a minimum. If $b=0$ let $y=\max\theta-\theta\ge0$. Then $y''\le a y$ and $y=y'=0$ at a maximum of $\theta$. Integrating this inequality twice and using $y\ge0$ forces $y$ to vanish locally and then everywhere. Constant angle and strictly inward acceleration cannot give a separated periodic motion.

If the two members meet at the midpoint, the strictly increasing emission map takes the coincidence time to itself. All subsequent partner receptions use only the history *after* coincidence. The displacement perpendicular to the velocity at coincidence has zero initial position and velocity and obeys $x_\perp''=-h(x_\perp+x_{\perp,s})$. Since $h$ is bounded on this chart, a running-supremum Gronwall estimate keeps that component zero. The future is collinear. In one dimension, on every excursion of fixed sign the retarded emission stays in the same excursion and the acceleration points inward. With $f(d)=d(1+d^2)^{-3/2}$, $D=1+n v(s)$ and $F'=f$, direct differentiation yields

$$
\frac{d}{dt}\left[\frac{|v(t)|^2}{2}+\frac{F(d)}{2}\right]=\frac{f(d)n[v(s)-v(t)]}{2D}>0
$$

away from coincidence. It follows that a collinear subwake antipodal pair cannot repeat either. This one-dimensional work identity was also derived independently in the axial-history investigation.

## An integrated speed bound under fixed midpoint inversion

For a three-dimensional centrally inverted opposite pair the previous work identity uses $d_t=t-s_t=|x(t)+x(s_t)|$, $n_t=[x(t)+x(s_t)]/d_t$, $D_t=1+n_t\cdot v(s_t)$ and $F(d)=1-(1+d^2)^{-1/2}$. Its derivative is $f(d_t)n_t\cdot[v(s_t)-v(t)]/(2D_t)$. The velocity difference is an integral of the positive earlier direction $n_u$. Fix $t$, write $d=d_t$, let $s_t\le u\le t$, and set $d'=u-s_u$, $r=x(t)+x(s_t)$ and $b=x(u)+x(s_u)$. The emission map is increasing, so $s_u\le s_t$. With a uniform speed ceiling $q$, $|r-b|\le q[(t-u)+(s_t-s_u)]$. In terms of $e=(t-u)/d$, $z=d'/d$ this gives
$$
1-\frac{2qe}{1+q}\le z\le1+\frac{2qe}{1-q},\qquad
\hat r\cdot\hat b\ge C(q,e,z)=\frac{1+z^2-q^2(2e+z-1)^2}{2z}.
$$

For $q<1/\sqrt2$ even the endpoint-independent estimate $\hat r\cdot\hat b\ge1-2q^2$ is positive. Integration extends the speed ceiling for the selected profile. Since $f(zd)/f(d)$ lies between $\min(z,z^{-2})$ and $\max(z,z^{-2})$ and $1-q\le D_j\le1+q$, a valid lower bound for the dimensionless integrand is the minimum of $C z/(1\pm q)$ and $C z^{-2}/(1\pm q)$ over the displayed $z$ interval. Call this bound $B(q,e)$. For fixed feasible $z$, $2e+z-1\ge0$, so $C$ decreases as $e$ rises. The feasible interval expands. Hence $B$ is nonincreasing, and right-endpoint Riemann sums give valid lower bounds on its integral.

The scalar minimizations are analytic. Put $b_0=2e-1$, $a=1-q^2$, $b_1=-2q^2b_0$ and $c=1-q^2b_0^2$. Then $Cz=(az^2+b_1z+c)/2$ and $Cz^{-2}=(az^2+b_1z+c)/(2z^3)$. The first is quadratic. The second needs only the endpoints and the smaller positive derivative root, when present, of $az^2+2b_1z+3c=0$. At rational $q=389/500=0.778$, 8,192 endpoint slices with Arb-enclosed minima give $\int_0^1 B(q,e)\,de>0.00036834$. Therefore $n_t\cdot[v(s_t)-v(t)]\ge0.00036834\,d f(d)>0$ whenever the gap is nonzero, proving strict growth of the midpoint-inverted work observable. On a bounded nontrivial periodic path this is impossible. The bounded-observable escape argument also applies to permanently speed-bounded midpoint-inverted histories. For two arbitrary histories the two directions use different member labels at the endpoints and only $|r-b|\le q(d+d')$ follows from this construction. That gives the separately established $q<1/\sqrt2$ result. The larger $0.778$ bound specifically requires fixed midpoint inversion. [Certified integral](../../../../../scripts/braid-program/smooth_surface_flight_20261123/pair_work_cone.py) Rational-speed receipts (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/pair-integrated-chord-bound.json`)

For arbitrary opposite pairs, the angular sign threshold in this particular work argument is sharp. Take any $1/\sqrt2<q_0<Q<1$. Prepare two parallel affine pasts, separated by $L$ perpendicular to their common velocity of magnitude $q_0$, and evolve the free equation. On a future interval of length $3L/(1-Q)$, bootstrap speeds $\le Q$ and simultaneous separation $\ge L/2$. These imply delayed distances $d\ge L/[2(1+Q)]$, $D\ge1-Q$, and accelerations bounded by $4(1+Q)^2/[(1-Q)L^2]$. Thus the departures from the affine velocities and positions are $O(L^{-1})$ and $O(1)$, uniformly on this interval. For sufficiently large $L$ these estimates improve the assumed speed and separation bounds and establish them throughout. Each opposite directed age is then $L/\sqrt{1-q_0^2}+O(1)$. At $t=2L/(1-Q)$ the entire recent interval needed in the velocity difference has evolved freely. In units of $L$, its two oppositely ordered, consistently oriented chords converge uniformly to $(1,q_0/\sqrt{1-q_0^2},0)$ and $(1,-q_0/\sqrt{1-q_0^2},0)$. Their normalized scalar product tends to $1-2q_0^2<0$. Therefore the unrestricted-pair work derivative is strictly negative there for large finite $L$. A global escape theorem above $1/\sqrt2$ for arbitrary histories would require another argument.
