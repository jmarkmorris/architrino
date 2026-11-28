# Nonlinear enclosure for the standing crossing quartet

The [independent exact-rational profile instrument](../evidence/crossing-quartet-independent-profile.py) passed an analytical triangular acceleration with slopes $\pm4$, a known quadratic primitive, and closed periodic seams before reading the target waveform.

## Profile and crossing orientation

The packed [standing waveform](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/crossing_quartet_waveform.json) gives the first three cubic Bernstein acceleration coefficients on each panel and takes the fourth from the next panel's first. Integration in rational Bernstein coefficients, subtracting the mean and choosing periodic integration constants as specified by the file, bounds the nominal position and its first three physical derivatives by $1.354195$, $0.099496$, $0.146369$, $0.286613$. Bernstein convexity also gives $x_*<-1.22515$ and $4.1430630799<T_*<4.1430630800$. The third derivative bound holds on each open panel. Common acceleration endpoints make it a global Lipschitz bound for the nominal acceleration.

Let $L_*(\theta)=x_*(\theta)-x_*(\theta+\pi)$. The same exact coefficient calculation yields $L_*>0.09080859$ on $[\pi/4,3\pi/4]$ and $\omega_*L_*'>0.13682089$ on $[0,\pi/4]$, $\omega_*L_*'<-0.13682089$ on $[3\pi/4,\pi]$. Thus every exact zero of the linear phase condition $x(0)-x(\pi)=0$ in the ball below has $L>0$ on $(0,\pi)$ and $L<0$ on $(\pi,2\pi)$. The distance perturbation costs at most $3.6e$, the phase derivative perturbation at most $3.64e$, and $L(\theta+\pi)=-L(\theta)$. Reflections stay separated because $x$ stays negative. This establishes the physical orientations on the phase section, including transverse crossings by the co-located pair. At an individual crossing the zero-age side has a continuous zero-amplitude limit. Strictly past self rows are absent at subwake speed.

## Nonlinear operator estimate

**Derived.** Let $z=(g,\omega)$, $x=\mathcal I g$ with $x_0=g_0$ and $x_k=-g_k/k^2$ for $k\ne0$. Use $L^2$ on the circle normalized by $1/(2\pi)$ and the Hilbert direct sum with the real frequency. Write $z_*$ for the nominal packed profile in these coordinates, $e=\|z-z_*\|\le10^{-7}$, and $D_z$ for the Fréchet derivative. For the single-component normalized residual
$$
 F=(g-\overline g-\omega^{-2}\sum A,\ x(0)-x(\pi))
$$
of the signed branch extension, one has
$$
 \|D_zF-D_{z_*}F\|<460e \qquad (0<e\le10^{-7}).
$$
At $e=0$ the difference vanishes. This is a uniform estimate relative to the nominal center. It suffices for a contraction using its fixed inverse.

Each of the three rows has a fixed normal $n=\pm1$ on each open half and polarity product $\sigma$. Absorb all member reflections and fixed phase shifts into the functions $x_i,x_j$. Set
$$
 d=n[x_i(\theta)-x_j(S)],\quad S=\theta-\omega d,\quad
 u=x'_j(S),\quad D=1-n\omega u,\quad A=\sigma n f(d)/D,\quad
 f(s)=s(1+s^2)^{-3/2}.
$$
The signed lift uniquely exists for all real test lags because the left side of the root equation has positive derivative and the profile is bounded. Distinct half-branch lifts can jump across a seam away from the phase section. On the phase section the sign matches the instantaneous ordering, so the subwake scalar root equation gives the unique nonnegative causal lag.

For a unit direction $(h,k)$ put $p=\mathcal I h$. Parseval and Cauchy–Schwarz give $\|p\|_\infty<1.8$, $\|p'\|_\infty<1.82$, $\|p''\|_2\le1$, $|k|\le1$. The profile bounds and ball radius give $1.51<\omega<1.52$, $|\omega x_j'|<.103$, $|x_j'|<.068$, $|d|<2.73$, $D>.897$. The nominal satisfies $|x_{j,*}''|<.075$ and $\operatorname{Lip}(x_{j,*}'')<.146$ in phase. Differentiating with respect to $\theta$ bounds the slope of each clock between $\kappa=(1-.103)/(1+.103)$ and $1/\kappa$. The same holds for the straight interpolant of two corresponding lifts. Each half's image has length at most $\pi/\kappa<2\pi$. Periodic change of variables on each half therefore gives
$$
 \|b\circ S\|_2\le C\|b\|_2,\qquad
 \|w\circ S-w\circ S_*\|_2\le C\|S-S_*\|_\infty\|w'\|_2,\qquad C=\sqrt{2/\kappa}<1.58 .
$$
The second estimate follows by integration along the straight interpolants for $w\in H^1$. Composition is strongly continuous for $b\in L^2$ by smooth approximation with the first bound. These estimates also justify differentiating into $L^2$ for $x_j'\in H^1$. In particular $D_z(x'_j(S))=p'_j(S)+x''_j(S)D_zS$ in a unit direction. To see the Fréchet remainder, integrate $x_j''$ along the interpolation from the old to the new lift. Its composition difference tends to zero in $L^2$ uniformly along the interpolation. The perturbation $p'_j$ moved by the new lift has error bounded by $C\|p''_j\|_2\|\Delta S\|_\infty$. The implicit real lag map is continuously differentiable into the bounded continuous functions on each closed half with its one-sided orientation. No bound on the pointwise acceleration of a general ball member is used.

Use dots for the unit-direction differential and $\Delta$ for a center-to-ball change. The identities
$$
 D\dot d=n[p_i-p_j(S)+du k],\qquad \dot S=-dk-\omega\dot d
$$
give $|\dot d|<4.24$, $|\dot S|<9.18$, and hence $|\Delta d|<4.24e$, $|\Delta S|<9.18e$. These imply $|\Delta u|<(1.82+.075(9.18))e<2.51e$ and $|\Delta D|<(.068+1.52(2.51))e<3.89e$. Differencing the preceding two test identities gives
$$
 |\Delta\dot d|<
 \frac{1.82(9.18)+4.24(.068)+2.73(2.51)+4.24(3.89)}{.897}e<46e,\qquad
 |\Delta\dot S|<[4.24+4.24+1.52(46)]e<79e.
$$

Put $b=x_j''(S)$ and $B=ku+\omega p_j'(S)+\omega b\dot S$. Pullback of the perturbed-minus-nominal acceleration costs $Ce$. Shifting the nominal acceleration costs at most $.146(9.18)e$. Thus $\|b\|_2<.0751$ and $\|\Delta b\|_2<[C+.146(9.18)]e$. The resulting bounds are $\|B\|_2<3.91$ and
$$
 \|\Delta B\|_2<
 [2.51+1.82+1.52C(9.18)+.0751(9.18)+1.52(9.18)(C+.146(9.18))+1.52(.075)(79)]e<80e.
$$

For real arguments $|f|<.39$, $|f'|\le1$ and $|f''|\le9$. The last follows from $f''=3s(2s^2-3)/(1+s^2)^{7/2}$. Since $\dot A=\sigma n f'(d)\dot d/D+\sigma f(d)B/D^2$, one obtains $|A|<.435$, $\|\dot A\|_2<6.63$ and $|\Delta A|<[4.24/.897+.39(3.89)/.897^2]e<6.62e$. The two parts of its derivative difference are bounded by
$$
 \|\Delta\dot A\|_2/e
 < \frac{9(4.24)^2+46}{.897}
 +\frac{4.24(3.89)+4.24(3.91)+.39(80)}{.897^2}
 +\frac{2(.39)(3.91)(3.89)}{.897^3}<330 .
$$
Differencing $\omega^{-2}\dot A-2k\omega^{-3}A$ gives less than $[330/1.51^2+2(6.63+6.62)/1.51^3+6(.435)/1.51^4]e<153e$ per hit. Summing three rows proves the stated bound. The phase and the inertial coordinate are linear. A failure of any enclosed profile or clock bound, an additional root, or a moving switch in the off-section signed extension would invalidate the corresponding argument.

## Transfer of the axial and transverse Floquet operators

**Derived.** Use the full complex four-member direct sum, $y_i=\mathcal I h_i$ for a unit input, and a physical time test displacement $e^{\lambda t}y_i(\omega t)$. For $|\lambda|<0.4$ with $\operatorname{Re}\lambda>0$, the physical-time axial variational operator changes in norm by less than $4400e$ between the packed center and the exact orbit. If the whole operator is divided by its own $\omega^2$ at each orbit, the bound is $2000e$. The corresponding bounds in one perpendicular coordinate are $1000e$ and $500e$. These estimates compare the operators using the same two prescribed normal halves. They hold for arbitrary test directions without imposing the standing symmetry. The full three-dimensional linear operator is the direct sum of the axial and two equal perpendicular operators.

For an edge put $E=e^{-\lambda d}$, $b=\omega^2x_j''(S)$, and define
$$
 H=\sigma[f'(d)/D^2-n f(d)b/D^3],\qquad
 W=\sigma f(d)/D^2,\qquad T=\sigma(1+d^2)^{-3/2}/D .
$$
Linearization of the signed root and transmitter denominator yields the axial row $HP+WC_1$ and transverse row $TP$, where
$$
 P=y_i-E y_j(S),\qquad C_1=E[\lambda y_j(S)+\omega y'_j(S)].
$$
The physical inertial term is $(\lambda+\omega\partial_\theta)^2y_i$. At a crossing only the one-sided coefficients enter the $L^2$ operator. For a spatial displacement the lag is Lipschitz in the input position by the strict speed ceiling. The ray numerator is the displacement itself times $(1+d^2)^{-3/2}$. The difference in unit directions satisfies $\max(d,d_*)|\Delta\mathbf n|\le2|\Delta\mathbf r|$ when both lag vectors are nonzero. This controls the factor $\Delta(1-\mathbf n\cdot\mathbf v)^{-1}$ multiplied by the vanishing numerator, including approach to contact. At a zero lag the same magnitude estimate follows directly. For the smooth exact base, its acceleration is bounded by the equation. On the crossing strips the perturbed-minus-base rows are therefore $O(\|\delta x\|_{C^1})$ uniformly. Their contribution to the difference quotient in $L^2$ is bounded by a constant times the square root of the strip length. On each fixed complement the rays stay simple and separated and the ordinary derivative applies. Shrinking the strips proves the physical $L^2$ linearization even allowing variation of the crossing phases or a transverse miss. This statement identifies the variational equation. Nonlinear orbital instability additionally requires control of the time return map.

Derived bounds on $b$ and the coefficients above follow from the preceding section. In particular $\|\Delta b\|_2<[1.52^2(C+.146(9.18))+.075(3.04)]e<7.1e$. With $m=.897$ this gives
$$
 \|\Delta H\|_2/e < \frac{9(4.24)}{m^2}
  +\frac{2(3.89)+4.24(.17)+.39(7.1)}{m^3}
  +\frac{3(.39)(.17)(3.89)}{m^4}<65 .
$$
Also $\|H_*\|_\infty<1.34$, $\|W_*\|_\infty<.49$, $\|\Delta W\|_\infty<[4.24/m^2+2(.39)(3.89)/m^3]e<9.5e$. For the transverse coefficient $\|T_*\|_\infty<1.12$ and $\|\Delta T\|_\infty<[1.5(4.24)/m+3.89/m^2]e<12e$, since the derivative of $(1+d^2)^{-3/2}$ has magnitude at most $1.5$.

The complex delay phase satisfies $|E|\le e^{.4(2.73)}<3$ and $|\Delta E|<.4(3)(4.24)e<5.1e$. This even covers any slightly negative signed lag in the packed test profile. For each member the unit test bounds give $|P|<7.2$ up to the harmless non-strict case, $|C_1|<10.47$. Composition along the two halves gives
$$
 \|\Delta P\|_\infty/e<1.8(5.1)+3(1.82)(9.18)<60,\qquad
 \|\Delta C_1\|_2/e<
 5.1[.4(1.8)+1.52(1.82)]
 +3[.4(1.82)(9.18)+1.82+1.52C(9.18)]<110.
$$
Thus every axial edge derivative changes by less than $[65(7.2)+1.34(60)+9.5(10.47)+.49(110)]e<705e$. Every transverse edge changes by less than $[12(7.2)+1.12(60)]e<154e$. The four-row norm costs at most $\sqrt4\,3=6$ times the per-edge bound. The physical inertial term changes by at most $[2(.4)(1.82)+3.04]e<4.5e$ in each diagonal component with its own input norm, and hence in the whole direct sum. This proves the physical bounds. The nominal axial and transverse edge outputs have norms below $1.34(7.2)+.49(10.47)<15$ and $1.12(7.2)<8.1$ respectively. Normalize the edges by $\omega^{-2}$ and add $2e/1.51^3$ times those nominal bounds. For the normalized inertial operator $(\partial_\theta+\lambda/\omega)^2$, the difference is at most $[2(.4)(1.82)/1.51^2+2(.4)^2(1.8)/1.51^3]e<e$. This yields the stated normalized bounds. At $e<2.94\times10^{-9}$ the larger physical-transfer bound is less than $1.294\times10^{-5}$.

## Conditional nonlinear consequence of a growing multiplier

**Derived implication.** Suppose the physical variational equation of the exact standing quartet has a period multiplier outside the closed unit circle. Then arbitrarily small, compatible subwake perturbations can leave a fixed neighborhood of its orbit, in the norm of positions and velocities on a finite history window. The claim also holds after allowing translation, rotation and phase of the standing configuration. This argument is conditional on the spectral calculation and supplies neither a multiplier nor its size.

Choose the memory length $r=3.5<T_*$. For sufficiently close finite motions the instantaneous largest distance is below $2.8$ and all speeds are below $0.15$. The unique root age is at most $2.8/(1-.15)<r$ by the chord estimate. Uniformly subwake histories before the memory window give no additional root. Use $C^1([-r,0];\mathbb R^{12})$ for displacement histories with the sup norms of position and velocity. In the nonlinear estimates restrict admissible histories to a uniform Lipschitz bound of $2$ on the physical velocity. It propagates while the motion stays in this tube, because the sum of three physical row magnitudes is at most $3(.39)/(1-.15)<2$. The exact orbit has ample margin. Its existence certificate and the normalized equation also imply continuous physical acceleration: each noncontact row is continuous, and a contact row tends uniformly to zero.

On this bounded-Lipschitz class the evolution given by the acceleration equation is unique until leaving the tube. Indeed two trial paths have a lag difference bounded by their position distance times $2/(1-.15)$, by monotonicity of the physical scalar lag in its age argument; here position distance denotes the largest component-vector displacement sup norm. Their lagged velocities differ by at most the velocity difference plus twice the lag difference. The bound $\max(d_1,d_2)|\mathbf n_1-\mathbf n_2|\le2|d_1\mathbf n_1-d_2\mathbf n_2|$ cancels the possible small chord in the transmitter denominator multiplied by $f(d)$. These estimates make the field uniformly Lipschitz in the $C^1$ norm on the stated class. Successive integral steps on a sufficiently short time interval are contractions in $C^1$ on the closed class of continued paths with bounded Lipschitz velocity. They preserve the starting position and velocity and the chosen ceiling. Iteration and Grönwall give $O(\varepsilon)$ changes in both position and velocity throughout one period for histories of initial $C^1$ distance $\varepsilon$ from the orbit.

Write $u$ for the nonlinear displacement change over this period, $L_t$ for the linearized physical row sum at the orbit. The following uniform integrated remainder is essential:
$$
 \sup_{0\le b\le T_*}
 \left|\int_0^b [A(X_*+u)(t)-A(X_*)(t)-L_t u],dt\right|
 =o(\varepsilon).
$$
To prove it, remove fixed small neighborhoods of the finitely many nominal contact times. On these neighborhoods the preceding uniform Lipschitz bound and the bounded one-sided linear coefficients give $O(\varepsilon)$ times the removed length. On each complementary closed interval all nominal and nearby source charts are regular. Write $s,s_*$ for the perturbed and nominal physical source times on one row. Their sup distance is $O(\varepsilon)$ and their derivatives differ by $O(\varepsilon)$ there. This follows from $s'=(1-\mathbf n\cdot\mathbf V_i)/(1-\mathbf n\cdot\mathbf V_j(s))$, the strictly positive denominators, and the strictly positive nominal age on the chosen interval. The constants may depend on the removed neighborhoods. Taylor expansion of the smooth row, using the continuous exact-orbit acceleration at $s_*$ and $\|u\|_{C^1}=O(\varepsilon)$, leaves just one potentially first-order composition remainder in addition to uniform $o(\varepsilon)$ terms. It has the form $B_*(t)[u'_j(s(t))-u'_j(s_*(t))]$ for a continuous matrix $B_*$. No uniform modulus of continuity of $u'_j/\varepsilon$ is assumed. Instead change the integration variable to the source time separately in its two terms. The two strictly increasing chart images have endpoints $O(\varepsilon)$ apart. On their common interval the weight $B_*(s^{-1})/(s'\circ s^{-1})$ differs uniformly by $o(1)$ from the nominal weight, using the lower clock slope, the $C^1$ closeness of the clocks and uniform continuity at the nominal clock. Multiplication by $\|u'_j\|_\infty=O(\varepsilon)$ gives $o(\varepsilon)$, uniformly in the upper integration endpoint. The unmatched endpoint intervals cost $O(\varepsilon^2)$. Shrink the removed neighborhoods after taking the upper limit as $\varepsilon\to0$. This proves the display for all admissible perturbations.

The variational solution with these initial histories satisfies the corresponding linear integral equation. Subtract that equation and apply Grönwall to the position and velocity sup norms. The fixed-period nonlinear map therefore has expansion $P(X_*+h)=X_*+Dh+o(\|h\|_{C^1})$ uniformly over the bounded-Lipschitz class, with $D$ the variational period map. It is enough that this expansion hold on the class of actual iterates. Given bounded $C^1$ linear inputs, the linearized acceleration is bounded through the period, including the one-sided bounded coefficients at crossings. Since $T_*>r$, $D$ maps their histories to bounded sets of $C^{1,1}$, hence is compact into $C^1$. In particular its finite-dimensional expanding spectral subspace consists of $C^{1,1}$ histories because $D$ is invertible there.

Choose a separating spectral circle of radius above one and below a modulus of a growing multiplier. The two real invariant subspaces have equivalent norms such that the expanding part grows by at least $a>1$ and the complementary part by at most $b<a$. In the cone where the complementary norm is at most the expanding norm, the uniform nonlinear remainder preserves the cone and gives growth by a fixed factor above one until the iterate leaves a fixed sufficiently small ball. Initial data $X_*+\varepsilon v$ with a real expanding direction $v$ lie in the admissible class for sufficiently small $\varepsilon$; earlier histories may be continued subwake with a smooth cutoff. If compatibility refers additionally to matching the one-sided acceleration at the prescribed initial time, start the argument one full period after release. That history consists entirely of physical evolution and its unstable projection equals $\varepsilon Dv+o(\varepsilon)$, in the same cone. Finally the finite-dimensional orbit of translated, rotated and phase-shifted histories consists of fixed points of $P$ and its tangent lies in the eigenvalue-one subspace. Its expanding projection is of smaller order than its distance from the base history. Thus taking a sufficiently small fixed exit radius in the cone also gives positive distance from this symmetry orbit. This proves the stated conditional instability in histories without a differentiable pointwise acceleration at a common crossing.

## How collinearity can break

**Derived.** At the standing phase $\theta=\pi/2$, all four release positions and velocities can agree *exactly* with the orbit, while an arbitrarily small sideways change in one member's earlier history produces an immediate loss of collinearity. Label the four members $0,1,2,3$ with axial positions $x(\theta),x(\theta+\pi),-x(\theta),-x(\theta+\pi)$. Change only the transverse coordinate of member 1, to $\varepsilon\psi(s)$ in the physical time before release. Let $\psi=1$ on $[-.16,-.07]$, vanish outside $(-.20,-.05)$, and join the plateaux with the cubic $3u^2-2u^3$ and its reverse after affine rescaling. Then $\|\psi'\|_\infty\le75$. Any $0<\varepsilon\le10^{-4}$ leaves every history subwake. The perturbed velocity remains Lipschitz, including the two ramp endpoints.

For the exact orbit the current distance $|x_0-x_1|$ lies between $.0908$ and $.130$, by the profile enclosures and the $2.94\times10^{-9}$ existence radius. The subwake chord inequality puts the contemporaneous unperturbed $1\to0$ age between $.0908/1.103$ and $.130/.897$. The history bump changes the lag by less than $.000113$ by the strict lower scalar clock slope. The new emission time therefore stays strictly on the unit plateau. Both $1\to2,3$ ages exceed $2.45/1.103>2.2$ and sample unmodified history exactly. There is no strictly past self row. At time zero, only member 0 has any transverse acceleration. Its value is
$$
 a_{0,\perp}=\frac{\varepsilon}{(1+d^2)^{3/2}D}>.87\varepsilon .
$$
The polarity product is negative and the ray's transverse displacement is $-\varepsilon$. The perturbed emitter's transverse velocity vanishes on the plateau. Hence the normal component of the second derivative of $(\mathbf X_0-\mathbf X_1)\times(\mathbf X_2-\mathbf X_1)$ has magnitude exceeding $2.45(.87)\varepsilon>2.12\varepsilon$. The area determinant and its first derivative vanish at release. It is strictly nonzero immediately afterward. A rotation or translation cannot change that fact. Histories lying exactly on one spatial line, including their velocities, remain on that line in this subwake tube by uniqueness and rotational symmetry.

A quantitative departure holds at the fixed time $t_0=1/128$. A first-exit bound on all four speed norms gives $|V|<.12$ throughout $[0,t_0]$, since the acceleration sum before such an exit is below $3(.39)/.88$ and the initial speed is below $.103$. The incoming cubic bump keeps its earlier speed below $.111$. The smallest instantaneous separation is at least $.0908-.24t_0$. Every lag is thus greater than $.079$ and comes from strictly negative time. Further, $1\to0$ has source time between $-(.130+.24t_0)/.88$ and $t_0-(.0908-.24t_0)/1.12$, strictly on the plateau. Opposite-side sources lie before the bump. Consequently the other three members retain their exact axial paths on this interval by ordinary uniqueness. Writing $y$ for member 0's transverse position, the three actual rows give $y''=\kappa_1\varepsilon+c(t)y$, where $\kappa_j=1/[(1+d_j^2)^{3/2}D_j]$. Here $.85<\kappa_1<1.14$ and $|c|<3/.88<3.42$. Integration twice yields $\|y\|_\infty\le(t_0^2/2)(1.14\varepsilon+3.42\|y\|_\infty)<.000035\varepsilon$, using the rearranged inequality for its final bound. Therefore $y''>.849\varepsilon$ throughout and $y(t_0)>2.58\times10^{-5}\varepsilon$. This is the distance from the exact line through the unmodified members.

**Computer-assisted shape of the growing mode.** For the reflection-even, positive half-shift transverse sector, the four real or complex sideways variations have the spatial components $(y(\theta),y(\theta+\pi),y(\theta),y(\theta+\pi))$ times $e^{\lambda t}$. The opposite points in each reflected pair therefore have equal lateral displacements. Collinearity to first order requires $y(\theta)=y(\theta+\pi)$ at every phase. In that case the two separated ends of one pair force the instantaneous linear tilt to vanish and the other pair must have the same translation. A nonzero odd Fourier component excludes every such history.

The [independent column-restriction instrument](../evidence/crossing-quartet-transverse-shape.py) first checked the full unit disk of a rectangular polynomial pencil with the two fixed diagonal entries $2,1$ and a deliberately omitted zero column. It then read the validated 33-mode transverse polynomial and its uniform Schur-complement error below $0.00065$ for $\lambda=0.05418+0.09166i+0.032z$, $|z|\le1$. These are inputs from the separate [periodic growth certificate](../../../../../scripts/braid-program/smooth_superwake_flight_20261123/crossing_quartet_growth.py). Retain all 33 output rows and form the 17 even and 16 odd low input columns. At each cell center $z_c$ the even matrix $A$ has the left inverse $R=(A^*A)^{-1}A^*$. On a square half-width $1/N$ a point of the disk has $|z-z_c|\le r=\sqrt2/N$. If the polynomial coefficients are $M_j$, its even-column slope bound on every such chord is $d_e=\sum_{j>0} j\|M_{j,e}\|_F(1+r)^{j-1}$. Thus $1/\|R\|_F-rd_e-.00065$ bounds the exact restricted Schur gain below. With $N=64$ that lower bound exceeds $.00281030$ throughout the disk. No nonzero nullvector can have only even harmonics. The inverted infinite high block excludes a nullvector with vanishing low coefficients.

More quantitatively, write $a,b$ for the even and odd low coordinates of a nullvector and put $B=M_o(z_c)$. Applying $R$ to its exact Schur equation gives
$$
 \frac{\|a\|_2}{\|b\|_2}\le
 \frac{\|RB\|_F+\|R\|_F(rd_o+.00065)}{1-\|R\|_F(rd_e+.00065)}<9.22242 .
$$
The exact high component has norm at most $0.020611/(1-0.015659)$ times the full low norm by the same growth certificate. At unit representative input norm $\|h\|_2=1$, the odd low norm exceeds $.1077760$. As $y_k=-h_k/k^2$ away from the mean and the largest retained odd $|k|$ is 15, the transverse difference satisfies $\|y(\theta)-y(\theta+\pi)\|_2>.0009580$. Each of the two perpendicular polarizations therefore supplies a genuine bending variation of the standing line. The two polarizations are related by spatial rotation. At first order the paired offsets in this sector still put the four instantaneous points in a common plane, which can change orientation. The receipt is `history/crossing-quartet-shape64.json` under the flight output owner.

## Cartesian measurements of the growing bend

The [free-release measurement](../evidence/crossing-quartet-transverse-release.py) starts all four members from a Fourier representation of the packed waveform at phase $\pi/2$, adding the real part of the transverse mode with a fixed complex phase. It uses the root of the nominal finite matrix polynomial, $\lambda\approx0.05417898+0.09166507i$. The Fourier coefficients are normalized by their absolute sum, so the entire incoming sideways displacement is bounded by the chosen $\varepsilon$, including the decaying factor toward the remote past. The future follows the [Cartesian sharp-root instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_overlap.cpp) without prescribing any path. Bending is measured by the RMS distance of all four instantaneous positions from their best straight line. It equals half the square root of the sum of squares of the two least singular values of their centered position matrix. The zero threshold concerns exact admissible histories and follows from the preceding proofs. The times below are finite, model-specific floating-point measurements.

| Upper bound on the incoming sideways disturbance | Periods to 1% of axial excursion in RMS bend | Periods to 10% |
| ---: | ---: | ---: |
| $10^{-5}$ | 23.38 | 33.48 |
| $10^{-7}$ | 43.09 | 53.19 |
| $10^{-9}$ | 64.35 | 74.46 |
| $10^{-11}$ | 84.09 | 94.18 |
| $10^{-13}$ | 105.33 | 115.45 |

The reference axial excursion is $0.12904216$ in normalized length. At the two largest disturbances the original Cartesian summation agreed across multiple time steps. At the three smallest, the table uses a permutation of the same three arrivals to retain the prepared reflection symmetry under binary rounding. For receivers $i=2,3$ visit emitting labels $(2,3,0,1)$ instead of $(0,1,2,3)$, still skipping $j=i$. Receivers 0 and 1 keep the original order. Each of the four receivers is advanced independently. The change only permutes floating-point additions of the physical rows. At $10^{-9}$ ordinary addition order gave first 1% reporting times between 58.99 and 63.27 periods as time meshes and shape truncations varied. Comparing the two summation orders at the same 8,192-step mesh and 256 shape harmonics changed that time from 62.27 to 64.35 periods. The earlier crossing indicates sensitivity to other unrestricted instabilities at this precision. The mirrored sum gave 64.3535 and 64.3544 periods at 2,048 and 8,192 steps per cycle. The $10^{-11}$ result ranged from 84.0931 to 84.0943 at 1,024, 4,096 and 8,192 steps, and the $10^{-13}$ result ranged from 105.3272 to 105.3282 at 2,048 and 8,192 steps. The smallest releases stayed subwake through all 126 measured periods. Each time is the first saved sample above the corresponding threshold. The one-hundredfold change in disturbance adds about twenty periods to the measured departure, close to $\log(100)/(T\operatorname{Re}\lambda)\approx20.52$. The unperturbed reflected release stayed collinear to $1.7\times10^{-16}$ through 105 periods. Later loss of a strict subwake speed bound terminates some other runs.

To reproduce, compile the Cartesian source as a shared library with `clang++ -O3 -std=c++17 -DRELATIVE_DELAY_SAMPLING -dynamiclib`. For the reflected-sum check copy the source to the task scratch directory, replacing its unique `int j=entry;` by `int j=(n==4 && i>=2) ? (entry+2)%4 : entry;`, and add its original source directory to the compiler include path. Run the Python release instrument with `--binary` pointing to that library and `--controls` first. The pre-target controls checked a free one-member tangent with both axial and transverse harmonics, the exactly balanced triple, and RMS distance from a rectangle to its central line. A second control checked all first-reception vectors of four stationary sites before comparing the summation orders. Supply `--source crossing_quartet_waveform.json`, `--columns crossing-quartet-transverse-columns.json`, `--epsilon`, `--mesh`, `--harmonics`, `--periods` and a new output path. Packed-shape harmonics varied from 96 to 384 in the ordinary runs, and from 128 to 256 in the reported mirrored refinements. Receipts under the local history owner start with `quartet-bend-`, `quartet-bend75-` or `quartet-bend-summation-`.
