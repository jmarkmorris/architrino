# A standing five-member linear breather in the smooth sharp-root comparison

## Existence and physical scope

For the proposed smooth sharp-root comparison at $K=c_f=\ell=1$, there is a free, nonconstant, periodic, collinear motion of five alternating members in a bounded interval of the *fixed laboratory frame*. The midpoint remains stationary. Each inner–outer pair on one side moves through a different excursion. The ordering is $+,-,+,-,+$. No confinement, return acceleration, root clipping or imposed future path enters the equation. This is an existence statement for the specified hypothetical law. A plane and any cylinder generator containing the line carry the motion. A regular sphere, oblate spheroid and ring torus contain no straight segment, so this particular motion does not demonstrate residence on those three surfaces.

The angular frequency is $1.0181876436907422$ to within $1.34\times10^{-11}$. The approximate period is $6.17095026257$. The inner and outer positive members have mean positions $0.11836$ and $0.57729$, with peak-to-peak excursions $0.21334$ and $0.42056$. Intermember separation changes periodically. Their excursions and differences from their nominal mean positions are much larger than the uniform position error bound of $2.5\times10^{-11}$. These units use the candidate weakening length as the length scale.

The existence certificate below is local in a space of entire periodic histories. Uniqueness is local to the indicated radius, phase convention, collinear histories, and exact midpoint inversion. It says nothing about attraction of released neighboring histories. The linear and nonlinear release evidence appears below. [Fourier coefficients](../../../../../scripts/braid-program/smooth_surface_flight_20261123/standing_five_waveform.json) [Arb certificate](../../../../../scripts/braid-program/smooth_surface_flight_20261123/chain_wave_certificate.py)

## Equation and frozen scenario

Write $x_{-i}=-x_i$ for $i=1,2$, set $x_0=0$, and let $q_i=(-1)^i$. All physical coordinates lie on one laboratory axis. The positive rows determine the negative rows by reflection and the midpoint row cancels in pairs. For any sufficiently close history the ordering and subwake speed persist. For each distinct ordered pair $i,j$ let $n=\operatorname{sign}(i-j)$, $\theta=\omega t$ and $S=\theta-\omega\tau$. The one strictly past partner root obeys

$$
\tau=n[x_i(\theta)-x_j(S)],\qquad D=1-n\omega x'_j(S).
$$

Indeed the signed distance function has derivative $D>0$ with respect to $\tau$ on this branch. The unsigned causal equation also increases strictly for subwake emission. It has a unique positive crossing since the paths are bounded and separated at reception. Its sign equals the present ordering by continuation from zero lag to the crossing. Strictly past self roots are excluded by the same strict speed bound. The acceleration at that root and its physical-time sum are

$$
a_{ij}=\frac{q_iq_j n\tau}{(1+\tau^2)^{3/2}D},\qquad A_i=\sum_{j\ne i} a_{ij}.
$$

The radial vector in this expression points from the retarded emitter to the receiver. The same function of retarded distance applies to every reception.

## Functional setting and phase

Use the normalized periodic norm $\|f\|_2^2=(2\pi)^{-1}\int_0^{2\pi}|f|^2\,d\theta$. The domain and range are $\mathcal H=(L^2_{\mathrm{per}})^2\times\mathbb R$ with the Hilbert direct-sum norm. For each periodic unknown $g_i$ define $x_i$ by its Fourier coefficients $x_{i,0}=g_{i,0}$ and $x_{i,k}=-g_{i,k}/k^2$ for $k\ne0$. Thus $x''_i=g_i-\overline g_i$, where the bar denotes its mean. Write $\mathcal I h=x(h)$ and $U h=(\mathcal I h)'$. Cauchy–Schwarz on the Fourier series gives $\|\mathcal I h\|_\infty<1.8\|h\|_2$ and $\|Uh\|_\infty<1.82\|h\|_2$ since the respective squared multipliers sum to $1+2\zeta(4)$ and $2\zeta(2)$. Define the phase-fixed zero problem

$$
F_i(g,\omega)=g_i-\overline g_i-A_i/\omega^2,\qquad
F_\phi=i(g_{1,1}-g_{1,-1})/\sqrt2.
$$

The scalar condition sets the first inner sine harmonic to zero. Its cosine is nonzero. Real functions have the usual conjugate-symmetric complex Fourier coefficients. The nonzero cosine also rules out a smaller fundamental period that divides $2\pi$.

These functionals are continuously differentiable in a sufficiently small neighborhood of the supplied waveform. The functions $x_i$ are $C^1$ and $x'_i$ have one weak derivative in $L^2$. The implicit equation defines $S$ continuously differentiably into $C^0$, since $D$ is bounded below. On the real axis the increasing lift obeys

$$
S'(\theta)=\frac{1-n\omega x'_i(\theta)}{1-n\omega x'_j(S)}.
$$

All nearby $S$ and the straight interpolants of any two such lifts have derivative bounded below by $(1-q)/(1+q)$ and above by its reciprocal for a common speed ceiling $q<1$. Therefore $\|f\circ S\|_2\le C\|f\|_2$ with $C=\sqrt{(1+q)/(1-q)}$. For $f\in H^1$, integration along the straight interpolant gives $\|f\circ S_1-f\circ S_0\|_2\le C\|S_1-S_0\|_\infty\|f'\|_2$. For $f\in L^2$, continuity of composition follows by smooth approximation and the same uniform norm bound. Applied to $x_j'$ these estimates justify differentiating the delayed velocity into $L^2$. One may first differentiate smooth functions and then approximate $x_j''$ in $L^2$ in the integral along the interpolant. The multiplier of the base acceleration is a continuous test displacement. This construction needs no pointwise bound on the acceleration of an arbitrary perturbed history.

Write $d=\tau$, $r=nd$, $u=x'_j(S)$, $b=\omega^2x''_j(S)$, $\rho=q_iq_j(1+d^2)^{-3/2}$ and $G=1-3d^2/(1+d^2)$. The displacement and physical-velocity coefficients of the axial derivative are

$$
H=\rho[G/D^2-rb/D^3],\qquad W=\rho d/D^2.
$$

For a variation $(h,\eta)=(\delta g,\delta\omega)$ set $p_i=\mathcal I h_i$, $v_i=Uh_i$. The full per-hit variation is

$$
\delta a_{ij}=H[p_i(\theta)-p_j(S)+du\eta]+W[\omega v_j(S)+u\eta-\omega x''_j(S)d\eta].
$$

In particular the fixed-shape frequency column uses $\partial_\omega a_{ij}=\rho[(G+1)du/D^2-d^2\omega x''_j(S)/D^3]$. The derivative of the normalized row also differentiates the factor $\omega^{-2}$.

## Validated Fourier inverse, including the unrepresented modes

Treat the finite decimal coefficient strings and frequency in the linked file as defining an exact trigonometric polynomial $x_*$ and frequency $w$. The proof uses Arb real and complex ball arithmetic with 104 bits. Binary64 proposes real retarded roots. Each proposed lag $d_0$ has independently enclosed error at most $|d_0-n[x_i(\theta)-x_j(\theta-wd_0)]|/(1-q)$. All entries used in the certificate are evaluated again on the resulting Arb interval. The trigonometric speed bound is below $0.270$ and the all-phase simultaneous adjacent gap exceeds $0.03717$, the latter using a uniform-grid Lipschitz cover.

The continuous projection bounds use complex analyticity. Summing the Fourier amplitudes times $e^{0.2|k|}$ and the corresponding derivative multipliers gives $|x_*|<0.88$, $|w x_*'|<0.36$, $|w^2 x_*''|<0.52$ on the strip of imaginary width $0.2$. For $|\operatorname{Im}\theta|\le0.08$, the map $S\mapsto\theta-wn(x_i(\theta)-x_j(S))$ preserves the closed strip $|\operatorname{Im}S|\le0.2$ because $0.08(1+0.36)+0.2(0.36)<0.2$. Its Lipschitz constant is at most $0.36$. Iteration supplies a holomorphic lift of the unique real root. Here $|d|<1.76$, $|\operatorname{Im}d|\le0.28/w$ and $\operatorname{Re}(1+d^2)\ge1-(0.28/w)^2>0$. The chosen square root therefore extends on the entire strip. In each projected derivative column the emitter exponential costs at most $e^{0.2|k|}$. The executable explicitly checks that $10^6$ bounds every field-column, frequency-column and normalized residual component on the strip for the selected truncation.

Let $P$ project onto both components with modes $|k|\le24$ and the scalar frequency or phase component. Let $Q=I-P$ and $J=DF(g_*,w)$. The complexified finite matrix $PJP$ has dimension 99. Its $k$th physical input displacement carries the factor $-1/k^2$ for $k\ne0$ and one for $k=0$. For a partner input, the delayed contribution to $J$ before the phase projection is $(H-ikwW)e^{ikS}/w^2$ times this displacement factor and its inversion sign. The local contribution is $-H e^{ik\theta}/w^2$ times that factor. The $g-\overline g$ derivative contributes an identity on nonzero modes.

For a function bounded by $M$ on a strip of width $s$, moving the integration line gives $|\widehat f_k|\le M e^{-s|k|}$. On a grid of size $N=2048$, the normalized discrete coefficient differs from the continuous coefficient by at most $2M e^{-s(N-|k|)}/(1-e^{-sN})$ for $|k|<N/2$. The omitted squared energy for $|k|\ge N/2$ is bounded by $2M^2e^{-sN}/(1-e^{-2s})$. Here $s=0.08$. Arb encloses each low coefficient using the alias bound, inverts the interval matrix, and bounds the Frobenius norm of its inverse. For every low column the script sums the squared high-mode coefficients through the last unaliased grid mode and adds the infinite tail. The resulting Hilbert–Schmidt bound controls $QJP$. Applying the same continuous projection estimate directly to $F$ bounds the residual in the full Hilbert norm.

For an arbitrary high-mode input, $\|\mathcal I h_i\|_2\le\|h_i\|_2/25^2$ and $\|Uh_i\|_2\le\|h_i\|_2/25$. The four incoming hits include at most three noncentral delayed perturbations. Real-axis bounds $|H|\le H_b=2/(1-q)^2+0.39\|w^2x_*''\|_\infty/(1-q)^3$ and $|W|\le W_b=0.39/(1-q)^2$ use $\sup_{d\ge0}d/(1+d^2)^{3/2}<0.39$. Consequently the high-input field contribution has full norm at most

$$
t=\sqrt2\left[\frac{4H_b(1+C)}{(25w)^2}+\frac{3W_bC}{25w}\right].
$$

In particular $\|PJQ\|\le t$ and $\|QJQ-I_Q\|\le t$. The measured enclosures are $b=\|(PJP)^{-1}\|<14.419$, $s_1=\|QJP\|<0.08442$ and $t<0.24390$. The high-space Schur complement differs from the identity by norm at most $t+s_1bt<0.541$. It is invertible on the whole infinite-dimensional high-mode space by a Neumann series. The block equations then give

$$
\|J^{-1}\|\le b+\frac{(1+bt)(1+s_1b)}{1-t-s_1bt}<36.225,\qquad \|F(g_*,w)\|_\mathcal H<3.614\times10^{-13}.
$$

## Nonlinear remainder and exact motion

Take a Hilbert ball of radius $r_0=10^{-8}$ about $(g_*,w)$ and write $e$ for the actual distance to its center. All inequalities in this section hold uniformly in this ball. The nominal position, physical speed, physical acceleration and third physical derivative are respectively below $0.82,0.27,0.36,0.66$. The perturbed frequency is in $(1,1.02)$ and the speed is below $0.28$. Each consistent lag is below $1.65$, $D\ge0.72$, $C<1.34$. The position changes by at most $1.8e$ per member, and the phase velocity by $1.82e$.

The lag equation gives $|d-d_*|<7e$, using two position deviations, the nominal phase speed below $0.27$ times $1.65e$, and division by $1-0.28$. Hence $\|S-S_*\|_\infty<9e$. With $u=x_j'(S)$ and $b=\omega^2x_j''(S)$ as above, the uniform bounds $\|u-u_*\|_\infty<5.2e$ and $\|D-D_*\|_\infty<6e$ follow from the nominal second-derivative bound. Composing the perturbed acceleration difference with $S$ costs at most $1.34$ in $L^2$. The nominal acceleration shifted by $S-S_*$ costs at most $9e$ times its nominal phase derivative. Including the frequency change gives $\|b-b_*\|_2<10e$ and $\|b/\omega-b_*/w\|_2<11e$.

The real kernel derivative bounds $|(1+d^2)^{-3/2}|'\le1$, $|G'|\le2$, $|G|\le2$ and $|(d(1+d^2)^{-3/2})'|\le1$ yield $\|H-H_*\|_2<200e$ and $\|W-W_*\|_\infty<30e$. For example, splitting $H=\rho G/D^2-\rho rb/D^3$ into its distance, denominator and acceleration variations gives the explicit upper bound

$$
\frac{4(7)}{0.72^2}+\frac{4(6)}{0.72^3}+\frac{7(0.36)}{0.72^3}+\frac{3(0.39)(0.36)(6)}{0.72^4}+\frac{0.39(10)}{0.72^3}<200
$$

in units of $e$. The same splitting gives $7/0.72^2+2(0.39)(6)/0.72^3<30$ for $W$. At the center, $|H_*|<5$, $|W_*|<0.76$.

For a unit test variation $(h,\eta)$, the first bracket multiplying $H$ in $\delta a_{ij}$ has sup norm below $4.1$. Its change has sup norm below $28e$, using $\|p'\|_\infty<1.82$. The second bracket has $L^2$ norm below $2.8$. Its change is below $43e$ using $\|v\circ S-v\circ S_*\|_2\le1.34(9e)\|v'\|_2$. The $H$ and $W$ terms together therefore change by less than $[200(4.1)+5(28)+30(2.8)+0.76(43)]e<1100e$ per hit. The base variation itself is less than $5(4.1)+0.76(2.8)<23$ per hit. The acceleration magnitude is below $0.39/0.72$ per hit, and its center-to-ball change is bounded by $[7/0.72+0.39(6)/0.72^2]e<15e$ per hit. Accounting for the factors $\omega^{-2}$ and $2\omega^{-3}$, the four hits in each of the two rows and their Hilbert direct sum gives the deliberately rounded estimate

$$
\|DF(g,\omega)-J\|\le 50000 e.
$$

The fixed operator $T(z)=z-J^{-1}F(z)$ has Lipschitz constant below $0.01812$ on the closed ball. Its center moves by less than $1.310\times10^{-11}$ and the whole image lies within $1.943\times10^{-10}$ of the center. Banach's contraction theorem gives a unique phase-fixed zero in the ball, within $1.34\times10^{-11}$ of its center. A zero initially obtained in $H^2$ satisfies $x''=A/\omega^2$ with continuous right-hand side. It is classical, and differentiating again bootstraps higher smoothness in the strict subwake, noncoincident chart. Separation, the root census, nonzero excursion and stationary midpoint all persist for the exact solution.

The interval statements take the finite decimals as supplied, the ball arithmetic and the inequalities above as inputs. An omitted root, an incorrect linearization, violation of the strip or composition bounds, a failed Schur or ball inequality, or a coding error in the certificate would invalidate the corresponding inference. The checked numerical rerun is separate from a formal proof-assistant verification. Local certificate receipt (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/chain-wave-existence-certificate.json`)

## Perturbations in the full Cartesian system

The periodic-motion search used harmonic collocation in the two independent positive coordinates. A separate absolute-distance root locator and complex Horner evaluation gave relative RMS acceleration residual $1.336\times10^{-12}$ on 61 offset phases for all five members. A free three-dimensional release instrument reproduced independently known constant-tangent and manufactured moving-row controls before using this waveform. It evaluates its future entirely from retarded Cartesian positions and velocities. A $10^{-5}$ generic perturbation, measured relative to the inner first-harmonic amplitude, reached a noncollinearity of one percent of that amplitude at $T=16.47$ and drove one labeled distance beyond its *whole nominal period range* by one percent at $T=24.62$ or $3.99$ periods. Reducing this kick to $10^{-6}$ gave $4.98$ periods for the latter test. A midpoint-preserving collinear kick also crosses the distance criterion. A shift in phase, translation or rotation cannot account for a distance outside the entire nominal range.

Fourier linearization of the retarded equations separates the axial channel and two equivalent transverse channels, each with even and odd member-exchange sectors. Harmonic degrees 20 and 32 gave the same following exponents to $2\times10^{-13}$ in these samples. The odd axial sector that preserves the stationary midpoint gave $0.2724673134+0.2415347584i$. The even axial sector gave $0.3498648101+0.3049499267i$. The even transverse sector gave $0.4314818255$ as well as $0.2674157258+0.3004305666i$. Direct releases prepared with the corresponding three largest sector mode histories followed their predicted linear perturbations to within $1.7\times10^{-4}$ of their growth-envelope amplitude over the recorded small-amplitude comparison window. This is a positive-mode search rather than a complete spectral count. [Floquet instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/chain_wave_floquet.py) [Full Cartesian release](../../../../../scripts/braid-program/smooth_surface_flight_20261123/chain_wave_free.py)

## Reproduction

From the checkout root, the following standalone commands use the supplied waveform, NumPy and python-flint from the project environment. The controls include exact Fourier coefficients, Parseval energy, an interval matrix inverse and a geometric series with known alias error. The first command is run and its pass recorded before the second. The existence calculation has no dependency on a compiled simulation library.

```bash
"${AAA_VENV:-../.venv}/bin/python" scripts/braid-program/smooth_surface_flight_20261123/chain_wave_certificate.py controls
"${AAA_VENV:-../.venv}/bin/python" scripts/braid-program/smooth_surface_flight_20261123/chain_wave_certificate.py certify
```

## A verified growing transverse mode of the exact orbit

A perpendicular perturbation has zero first-order delay variation. Write it as $e^{\lambda t}y_i(\omega t)$ and impose $y_{-i}=y_i$, permitting the midpoint to move independently. There are three independent waveforms. Set $v_i=(\lambda+\omega\partial_\theta)^2y_i$ and $y=\mathcal R_{\lambda,\omega}v$ with Fourier multiplier $(\lambda+ik\omega)^{-2}$. For real $0.3\le\lambda\le0.55$ this is well defined. The exact bounded operator on $(L^2_{\mathrm{per}})^3$ is

$$
M_\lambda v=v-\sum_{j\ne i} T_{ij}\big[y_i(\theta)-e^{-\lambda d_{ij}}y_j(S_{ij})\big],\qquad T_{ij}=\rho_{ij}/D_{ij},
$$

where the sum shown is the $i$th row. A nontrivial periodic nullvector produces both a growing Cartesian solution of the variational equation and a period multiplier $e^{\lambda(2\pi/\omega)}>1$. The two perpendicular laboratory coordinates supply two independent copies.

The existence bound transfers this test from the nominal Fourier curve to the exact periodic orbit. Let $e<1.34\times10^{-11}$ be their Hilbert distance. The previous estimates give $\|T-T_*\|_\infty<22e$ and $\|e^{-\lambda d}-e^{-\lambda d_*}\|_\infty<4e$. For a unit input, $\|y\|_2\le1/0.3^2$, $\|y'\|_2\le1$, and changing $\omega$ changes $\mathcal R$ by operator norm at most $2e$. The latter follows from $2|k|/|\lambda+ik\omega|^3\le 2$ for $k\ne0$. Using the composition estimates on $S$ and $S_*$, the difference between the two operators is bounded by $6000e<8.05\times10^{-8}$, uniformly on this real interval. Explicitly each edge contributes at most $[22(1+1.34)/0.3^2+(2+1.34(2)+4(1.34)/0.3^2+1.34(9))/0.72]e$ before taking four edges and the three-row norm.

In the finite block of harmonics $|k|\le K$, the nominal operator is enclosed by the same analytic-strip quadrature used for existence. The transverse coefficient bound on the strip is $|T|\le(1-|\operatorname{Im} d|^2)^{-3/2}/(1-\sup|w x_*'|)$. The retarded exponential is bounded by $e^{0.55\sup|d|}$. On high input modes the nominal field contribution is bounded by $t=4\sqrt3(1+C)/[(1-q)(w(K+1))^2]$. Thus the true high block is uniformly invertible on the whole rate interval whenever $t+\delta<1$, with $\delta=6000e$. At each endpoint compute $s=\|QM_{\lambda,*}P\|$ by continuous Fourier energy and let $b$ bound the inverse norm of the nominal finite block. The true low Schur complement differs from that finite block by at most

$$
\delta+\frac{(t+\delta)(s+\delta)}{1-t-\delta}.
$$

If $b$ times this bound is less than one, the straight homotopy preserves the sign of the low determinant. The complex Fourier block used by Arb is the complexification of the real periodic operator. Its determinant equals the real-basis determinant by similarity. The finite true Schur determinant varies continuously with real $\lambda$. Opposite verified signs thus prove the existence of a true Floquet exponent inside the interval, including every high harmonic and the exact base orbit.

At $K=16$ and 1,536 phase nodes, the determinants have opposite signs at $0.40$ and $0.46$. The respective sign-preservation factors are below $0.02312$ and $0.02430$. A transverse perturbation of the exact periodic solution therefore grows. The fixed-line breather is linearly unstable in unrestricted Cartesian histories. The associated eigenfunction cannot arise from a translation or a static rotation, both of which have unit multiplier. [Transverse Schur certificate](../../../../../scripts/braid-program/smooth_surface_flight_20261123/chain_wave_stability_certificate.py) Endpoint receipts (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/chain-wave-transverse-certificate-16-.40-.46.json`)

A second endpoint argument at $K=45$ encloses an exact positive exponent between $0.431465$ and $0.431500$. The measured real rate $0.4314818255$ lies inside this interval. Narrow interval certificate (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/chain-wave-transverse-certificate-45-.431465-.431500.json`)

**Orbital instability.** A two-unit history contains every arrival near the periodic solution because the positions remain inside a ball of radius less than $0.83$. Earlier pasts can be extended in the same bounded subwake neighborhood. Take positions and velocities as the first-order state. On compatible $C^1$ histories the strictly simple separated root makes the field continuously differentiable. Its history derivative evaluates perturbations only at the present and retarded arguments, so extends continuously to continuous perturbations with the joint continuity in history and perturbation required by the solution-manifold theorem. A local differentiable return map exists on a section transverse to the periodic phase. Its derivative is the variational period map modulo the unit phase direction. The above growing multipliers survive this quotient. The linear return map is compact: bounded variational histories give bounded first derivatives, and after a full delay the differentiated linear first-order equation also bounds second derivatives. The period exceeds twice the chosen history length, so the outgoing histories have equicontinuous first derivatives. Compactness on the section follows by Arzelà–Ascoli. [Walther, differentiability and return maps](https://doi.org/10.1023/B:JOTH.0000047253.23098.12)

For completeness, select a spectral circle of radius greater than one and below a growing multiplier, avoiding the spectrum of this compact derivative. The finite subspace outside the circle and its invariant complement admit equivalent norms with expansion on the former greater than the norm bound on the latter, and greater than one. In the cone where the complementary coordinate norm is at most the outer coordinate norm, the differentiable return map differs from its derivative by an arbitrarily small multiple of the full norm in a sufficiently small chart. The cone remains invariant and its outer coordinate grows by a factor greater than one until the orbit leaves that chart. Thus the solution is nonlinearly orbitally unstable among compatible unconstrained histories. This argument does not assert that every nearby history leaves, or count all unstable directions.

## Four verified Floquet eigenpairs

A second existence calculation uses 72 harmonics. Its continuous normalized defect is below $2.382\times10^{-16}$, and the distance from this refined center to its exact zero is below $9\times10^{-15}$. Direct Parseval evaluation gives distance below $2.582\times10^{-13}$ between the two nominal centers. Hence the refined exact zero lies inside the original uniqueness ball and is the same standing orbit. [Refined waveform](../../../../../scripts/braid-program/smooth_surface_flight_20261123/standing_five_waveform_refined.json) Refined existence receipt (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/chain-wave-existence-refined.json`)

For each reported mode, fix its nominal complex exponent $\lambda_0$ and use the refined frequency $w$. Write $y=\mathcal R v$ with the *fixed* multiplier $(\lambda_0+ikw)^{-2}$. The operator $M(\lambda)$ on the remaining Fourier input $v$ has inertial term $(\lambda+\omega\partial_\theta)^2 y$, local term $-\sum H y_i$, and delayed terms $e^{-\lambda d}[H y_j(S)-W(\lambda+\omega\partial_\theta)y_j(S)]$. For the transverse sector use $H=T,W=0$. For the axial sector $H,W$ are the displacement and physical-velocity coefficients derived above. Apply the appropriate even or odd sign to each reduced emitter. Normalize one nonzero coefficient of $v$ to one. A complex zero of $G(v,\lambda)=(M(\lambda)v,v_{\mathrm{pivot}}-1)$ is a genuine eigenpair of the full periodic delay equation.

At the nominal orbit, exponent and vector, the augmented derivative has columns $M(\lambda_0)$, the frequency column $M'(\lambda_0)v_*$, and the normalization row. The certificate encloses the finite projected inverse, the high image of every low column and the infinite complement by the same continuous Fourier procedure as the orbit certificate. For $d_s$ independent members in the sector, with $z_-=w(K+1)-|\operatorname{Im}\lambda_0|$, a valid high-input field bound is $\sqrt{d_s}4[H_b(1+C)/z_-^2+W_bC/z_-]$. At $\lambda_0$ the inertial term is exactly the identity in these coordinates. The Schur estimates bound the inverse on the whole complex Hilbert space, and a continuous residual norm also includes the normalization defect.

The change from the nominal coefficients to the exact orbit is controlled before certifying a mode. For all four centers $\operatorname{Re}\lambda_0>0.24$, $|\operatorname{Im}\lambda_0|<0.4$, and $|\lambda_0|<0.54$. On a radius-$0.04$ neighborhood of each center, enlarged by $2\times10^{-7}$ when needed, $|\lambda|<0.6$ and $\operatorname{Re}\lambda>0$. For a unit input, Fourier Cauchy–Schwarz and $|\lambda_0+ikw|\ge0.6|k|$ for $k\ne0$ give $\|y\|_\infty<20$, $\|y'\|_\infty<6$ and $\|y''\|_2<2.78$. The physical velocity test $(\lambda+\omega\partial)y$ has sup norm below 20 and phase derivative $L^2$ norm below 5. In this complex neighborhood $|e^{-\lambda d} |\le1$ and the two base orbits give exponential factors differing by at most $4.2e$, where $e<9\times10^{-15}$ is their Hilbert distance.

The resulting uniform bound $\|M_{\rm exact}(\lambda)-M_*(\lambda)\|\le70000e$ follows from the previous $200e$ and $30e$ coefficient variations. In the $H$ row the varying coefficient costs at most $200(40)e$. The base coefficient times the shifted or reweighted displacement costs at most $5[6(9)+20(4.2)]e$. In the $W$ row the varying coefficient costs at most $30(20)e$, and the shifted or reweighted velocity contributes at most $0.76[1.34(6)+1.34(9)(5)+4.2(1.34)(20)]e$. Multiply the sum by $4\sqrt3$ and include less than $10e$ from the inertial multiplier. Cauchy's formula then bounds the difference of the $\lambda$-derivatives by $70000e/0.04$ at the test centers.

On the exact base the operator derivatives have $\|M'\|<1800$ and $\|M''\|<3000$ in the tested small balls. These bounds follow by differentiating the inertial multiplier and the exponential, with $d<1.65$, $\|H\|_2<6$, $\|W\|_\infty<0.76$. Per edge the first derivative costs at most $6(1.65)(20)+0.76[1.65(20)+20]$, and the second at most $6(1.65)^2(20)+0.76[(1.65)^2(20)+2(1.65)(20)]$. The corresponding inertial bounds are 30 and 35. Multiplying the edge bounds by $4\sqrt3$ gives the stated totals.

Let $b$ bound the full augmented inverse at the nominal center and $v_*$ be the supplied normalized Fourier input. With $r=2\times10^{-7}$ and $\delta=70000e$, a fixed-Jacobian Newton map for the *exact* base has contraction constant bounded by

$$
b\left[\delta+\delta\|v_*\|/0.04+(3600+3000\|v_*\|)r\right].
$$

The center displacement includes the full nominal residual plus $\delta\|v_*\|$. Each of the following four distinct calculations maps its ball strictly into itself. The entries in the last column bound the distance in the combined normalized-mode and exponent norm.

| Sector | Nominal exponent | Harmonics in the inverse | Contraction below | Exponent error below |
|---|---:|---:|---:|---:|
| Axial, odd | $0.2724673134+0.2415347584i$ | 32 | $0.05222$ | $3.89\times10^{-8}$ |
| Axial, even | $0.3498648101+0.3049499267i$ | 40 | $0.05532$ | $3.47\times10^{-8}$ |
| Transverse, even | $0.4314818255$ | 20 | $0.03172$ | $2.37\times10^{-8}$ |
| Transverse, even | $0.2674157258+0.3004305666i$ | 20 | $0.02163$ | $1.28\times10^{-8}$ |

The odd axial pair alone proves instability among histories confined to the original line and preserving the stationary midpoint. The even axial pair supplies two more real dimensions. Each of the two transverse polarizations has the independently enclosed real exponent and the complex pair, giving **at least ten real unstable dimensions** in the unrestricted compatible histories. These positive-eigenvalue enclosures leave the rest of the spectrum open. [Certified eigenpair instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/chain_wave_mode_certificate.py) [Supplied Fourier modes](../../../../../scripts/braid-program/smooth_surface_flight_20261123/standing_five_growing_modes.json)

For each calculation run the following from the repository root, using its listed index and cutoff. Each run verifies the refined periodic center and its separation from the first center before checking the mode.

```bash
"${AAA_VENV:-../.venv}/bin/python" scripts/braid-program/smooth_surface_flight_20261123/chain_wave_mode_certificate.py controls
"${AAA_VENV:-../.venv}/bin/python" scripts/braid-program/smooth_surface_flight_20261123/chain_wave_mode_certificate.py certify --index 0 --degree 32
"${AAA_VENV:-../.venv}/bin/python" scripts/braid-program/smooth_surface_flight_20261123/chain_wave_mode_certificate.py certify --index 1 --degree 40
"${AAA_VENV:-../.venv}/bin/python" scripts/braid-program/smooth_surface_flight_20261123/chain_wave_mode_certificate.py certify --index 2 --degree 20
"${AAA_VENV:-../.venv}/bin/python" scripts/braid-program/smooth_surface_flight_20261123/chain_wave_mode_certificate.py certify --index 3 --degree 20
```
