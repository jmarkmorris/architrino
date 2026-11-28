# Collective breathing after release of a cubic alternating lattice

The selected master-equation variant is `smooth-short-range/v1`, with coupling, reception length and wake speed all one. Sites initially occupy the infinite simple cubic lattice $am$, with polarity $p_m=(-1)^{m_1+m_2+m_3}$. Free evolution after a small staggered release can bring opposite neighbors together in face-centered-cubic arrays of neutral pairs. At spacing two, the measured pairs repeatedly pass through coincidence in phase. Other spatial modes grow strongly. The [initial checkerboard analysis](smooth-short-range-lattices-2026-11-24.md) derives the instability of the original, separated rest state.

## Complete prepared history and causal sum

Choose a Cartesian unit direction $e$. Translations by even-parity lattice offsets preserve the history. Reflection through the center of a nearest-neighbor bond interchanges polarities while preserving all products $p_i p_j$. Reflection in either transverse coordinate plane preserves each longitudinal acceleration. Hence $X_m(t)=am+p_m y(t)e$ is an invariant family for unique subwake evolution. Supply $y=0$ until $-L$, $y=v_0t(1+t/L)^2$ for $-L\leq t\leq0$, and then release, with $L=1/4$. A second preparation begins instead at $y=a/2$ with the same compact addition. No attachment, collision response, or surface constraint enters either evolution.

A computationally finite prescription for the infinite array follows directly at finite receiving time. Sum the full stationary checkerboard field at the displaced receiver by neutral cells or by Poisson summation of $\phi(r)=(1+r^2)^{-1/2}$. Its nonzero Fourier coefficients are $4\pi K_1(k)/k$ for odd reciprocal offsets $(\pi/a)(2n+1)$ coordinatewise, multiplied by density $a^{-3}$. The acceleration vector is minus its gradient. From this field remove the stationary pseudo-source for the receiver's own initial position. For each distinct source whose initial distance from the current receiver is less than $t+L$, subtract the old row and add its unique causal row from the actual history. The distance check uses the reception of the source's event at $-L$, after which a strictly subwake source has strictly ordered reception spheres at any fixed receiving position. The older, unaltered neutral-cell sum and the finitely many replacements define a unique field. In a preparation beginning from already coincident neutral pairs, the complete old field cancels pointwise.

The coincident partner of opposite polarity is a distinct member. At an isolated exact coincidence with both paths subwake there is no strictly past root of that partner, and the limiting row is zero because its numerator is the separation. The self row has no strictly past root anywhere in this sector. Every nonzero paired separation does carry the distinct partner row. The numerical instruments assign zero at the isolated coincidence, solve for the positive root on both sides, and permit passage through without velocity reset. The cubic-Hermite and Runge–Kutta calculations monitor the denominators within this chart. Discretization of the changing normal can affect phases and tiny residual amplitudes.

## What the free release did

The [causal history integrator](../../../../../scripts/lattice-research/smooth-bulk-retarded-release.cpp) evolves the single invariant coordinate, sums every nonstationary physical source, and uses the [Poisson coefficients](../../../../../scripts/lattice-research/smooth-bulk-static-reciprocal.py) for the older lattice. The coefficient instrument was first tested against a separate complete-neutral-cell spatial sum. The unchanged whole-past rest history returned zero displacement. The independent linearized history calculation also reproduces the initial growing rate of the separated reference state. The unit of time is the reception length divided by the wake speed.

| Initial spacing | Compact speed | Observation | Measured outcome |
|---:|---:|---:|---|
| 1 | 0.01 | $62<t\le82$ | $-1.35\times10^{-6}<y-1/2<1.93\times10^{-6}$ on the finer trace |
| 2 | 0.01 | $140<t\le160$ | $-0.199028<y-1<0.198961$ with peak sampled speed $0.30266$ |
| 2, already paired | 0.005 | $75<t\le95$ | $|y-1|<0.000100$ |
| 2, already paired | 0.05 | $75<t\le95$ | $|y-1|<0.00228$ |
| 2, already paired | 0.12 | $75<t\le95$ | Amplitude increasing through approximately $0.165$ |
| 2, already paired | 0.2, 0.3, 0.4 | $75<t\le95$ | Half-separation amplitudes between approximately $0.1987$ and $0.2008$ |

For the separated spacing-two release, halving the step from $1/32$ to $1/64$ changed the last twenty time units' sampled displacement extrema by less than $2.5\times10^{-5}$. On the finer trace the last three positive-oriented zero-crossing intervals were $4.43802$, $4.43908$, and $4.43919$. Each material pair's actual gap is $2|y-a/2|$ and reaches zero twice per coordinate period. The pair midpoint stays fixed in this invariant family by symmetry. The last tiny sign changes at spacing one have mesh-sensitive phase. These measurements establish finite-time behavior. They alone establish neither an asymptotic periodic attractor nor stability of all spatial disturbances.

![Measured pair motion and amplification of nonuniform lattice disturbances](../../../../../content/assets/images/codex-generated/smooth-lattice-collective-breathing.png)

## Exact spectrum of the fully paired rest state

At $y=a/2$ the pair centers form a translate of $\Lambda=a\{m\in\mathbb Z^3:\sum m_i\text{ even}\}$. Each pair contains members of both polarities at its center with zero velocity. The whole-past configuration is an exact stationary solution. Write a small displacement of the two members at center $j$ as $c_j\pm z_j$. In the first variation their center obeys $\ddot c_j=0$. At distinct centers the receiving-position variations cancel between the opposite sources, and the historical source variations add in the internal coordinate. The coincident opposite local row has derivative $-2z_j$ in this stationary reference. Defining
$$
 g(r)=(1+r^2)^{-3/2}, \quad H(d)=g(r)I-3(1+r^2)^{-5/2}dd^T, \quad f(r)=r g(r),
$$
the Bloch characteristic for $z_m=b\exp(st+iq\cdot m)$ is
$$
 D(s,q)=s^2 I+2I+2\sum_{d=am\in\Lambda\setminus\{0\}} e^{-sr}\cos(q\cdot m)[H(d)-s f(r)nn^T],\qquad n=d/r .
$$
It converges absolutely for $\Re s>0$. The local $2I$ can equivalently be included as the origin term of the tensor kernel. First differentiating the strictly positive-age remote rows and then taking the stationary zero-separation limit gives the same local linear map.

There is also an exact nonlinear class of changes which preserve the complete pairing. Supply identical subwake histories for both polarities at each center, allowing a finite number of centers arbitrary common spatial shifts and velocities, then continue each pair on its common affine trajectory. At every other receiver each positive/negative source pair has identical root times, normals and Jacobians, hence cancels exactly. A common strictly subwake path has no strictly past self or co-moving partner root. Every member therefore has zero acceleration. This family explains the free center equation. A local change of internal separation has different dynamics, as the spectra below show.

**Derived real-axis exclusion.** For $s>0$, $g(r)e^{-sr}$ is a positive superposition of $e^{-u r^2}$. The tensor inside the spatial sum is the Jacobian of $d\,g(r)e^{-sr}$. For each Gaussian, its Fourier transform after this derivative is a nonnegative scalar times $kk^T$. Poisson summation on the FCC lattice, including the Bloch shift, gives a positive semidefinite tensor. The positive $s^2 I$ makes $D(s,q)$ strictly positive definite. The paired rest array has no purely positive-real growing exponent at any wavevector. Growing oscillations are possible.

The [long-wave derivation](smooth-paired-lattice-longwave-2026-11-24.md) proves that every spacing nevertheless admits a growing oscillatory longitudinal change of internal pair separation. At physical axial wave number $k\downarrow0$ its exponent is $i c(a)k+\eta(a)k^2+o(k^2)$ with $c(a)>1$ and $\eta(a)>0$. A different, denser family has growth rate proportional to $a^{-3/5}$ as $a\downarrow0$.

**Computer-assisted complex roots.** The scalar homogeneous characteristic is $s^2+2+2\sum e^{-sr}[h(r)-sf(r)/3]$, $h=(1+r^2)^{-5/2}$. For a longitudinal axis wave, replace the two scalar shell weights by the exact sums of $g(1-3d_x^2/(1+r^2))\cos(q m_x)$ and $g d_x^2\cos(qm_x)/r$. The following right-half-plane disks have radius $2\times10^{-6}$ and each encloses exactly one complex root of the specified full infinite mode. Thus even the spacing-one arrangement approached by synchronized release is linearly unstable if other wavelengths are admitted.

| Spacing $a$ | Axis wavevector $q_x$ | Center of disk $s$ |
|---:|---:|---:|
| 1 | $\pi/2$ | $0.6638355445+1.2349351451i$ |
| 1.5 | $\pi$ | $0.3750001785+1.4153293119i$ |
| 2 | $\pi$ | $0.2401411244+1.2635818889i$ |
| 2.25 | $\pi$ | $0.1823006088+1.2117905936i$ |
| 2.25 | 0 | $0.02989333+1.60881051i$ |
| 2.5 | 0 | $0.07107530+1.55069621i$ |
| 3 | 0 | $0.10097262+1.46081342i$ |

The [complex shell enclosure](../../../../../scripts/lattice-research/smooth-paired-complex-enclosure.py) and [Bloch shell enclosure](../../../../../scripts/lattice-research/smooth-paired-bloch-enclosure.py) use 96-bit ball arithmetic. They sum to Euclidean shell radius $R$, bound the omitted terms by enclosing cubic shells with at most $26j^2$ members, and compare the center residual plus the absolute second-order remainder with the linear boundary lower bound. Rouché's theorem then gives the root count. For a longitudinal mode, the absolute majorants per physical site for the tensor, its first derivative and its second derivative are respectively $e^{-\Re(s)r}(2/r^3+|s|/r^2)$, $e^{-\Re(s)r}(3/r^2+|s|/r)$ and $e^{-\Re(s)r}(4/r+|s|)$. The factor two for paired sources is applied separately. Independent direct Cartesian summation confirmed the nontrivial oblique-frequency instrument on every site of a seven-radius ball. At these axial polarizations cubic reflection symmetry decouples the tested scalar from the other components.

## Periodic profiles in the synchronized sector

A separate [periodic residual calculation](../../../../../scripts/lattice-research/smooth-bulk-periodic-collocation.py) searches whole-past anti-periodic waves $z(t+T/2)=-z(t)$ for $z=y-a/2$. Its spatial summation is the outgoing Abel prescription for complete periodic material. The finite-time compact releases above use the original stationary-past sum without this additional limiting operation. Equality of the compact release's infinite-time limit with a particular whole-past periodic solution is open.

For a subwake continuous point trajectory, integrating a spatial source density at time $t-|r|$ against $r g(|r|)$ gives the original causal row by the delta-function Jacobian. At FCC reciprocal vector $K$, the signed density of the two members at $\pm z$ has coefficient $-2i\sin(K_x z)$ times the FCC center density $1/(2a^3)$. Split a smooth near weight $\chi=1-(1-e^{-r^2/\ell^2})^m$ from the far field. Sum its causal roots directly, including the changing side of the coincident partner. For each pair of reciprocal vectors with $K_x>0$ the far acceleration is obtained from
$$
 -\frac6{a^3}\sum_{K_x>0}\frac{K_x}{|K|^2}\cos(K_x z(t))\,\mathcal S^{\rm far}_{|K|}[\sin(K_x z)](t).
$$
The full multiplier is the temporal outgoing value of $S_s(k)=-(k/3)\partial_k\widehat{g(r)e^{-sr}}(k)$. The reciprocal vectors have the form $(\pi/a)n$ with the entries of $n$ all even or all odd. The $K_x=0$ modes have zero signed density. The density representation is useful here because the receiving denominator reappears by differentiation of the source delta in real space. Frequencies at a reciprocal emission threshold require separate analysis.

At $a=2$, two distinct periodic numerical candidates persist through spectral and [contact-aligned spline](../../../../../scripts/lattice-research/smooth-bulk-periodic-spline.py) refinements. The latest rows have 96 independent acceleration coefficients per half wave, 768 phase samples, $|K|\le36$, $m=5$ and $\ell=1.2$. The acceleration spline is integrated twice, pins $z(0)=z(\pi)=0$, and preserves position, velocity and acceleration across the antisymmetric join. Its known sinusoidal control was run before target use. The full Fourier multiplier was independently checked against the direct shell characteristic in the right half-plane and its linearization compared against the paired lattice characteristic.

| Candidate | Half-separation amplitude | Coordinate period | Maximum sampled acceleration residual | Root-mean-square residual |
|---|---:|---:|---:|---:|
| Larger | 0.199129 | 4.439725 | $8.1\times10^{-7}$ | $1.3\times10^{-7}$ |
| Smaller | 0.081479 | 3.918826 | $1.5\times10^{-7}$ | $1.3\times10^{-8}$ |

The [direct independent real-space instrument](../../../../../scripts/lattice-research/smooth-bulk-periodic-realspace.cpp) enumerated physical FCC sites and solved emission ages by fixed-point iteration, using a Gaussian weight $e^{-(r/R)^2}$. Its nonzero static-offset control converged independently to the exact static Poisson field. A [folded radial quadrature](../../../../../scripts/lattice-research/smooth-bulk-periodic-folded.py) using reciprocal cutoff 80 agreed with the direct sum at $R=48$ within $1.31\times10^{-5}$ for the larger profile and $1.69\times10^{-6}$ for the smaller. At $R=384$ it gives residuals $1.76\times10^{-4}$ and $4.65\times10^{-5}$. The sub-micro residuals in the table apply to the cutoff-36 equations only. Increasing the reciprocal cutoff resolves higher wave numbers near a temporal harmonic of the periodic source.

Both profiles have subwake peak speed (approximately $0.3021$ and $0.1331$). Their pointwise residuals are sampled and their spatial/frequency cutoffs are finite. A proven inverse and a uniform treatment of the infinitely many near-resonant temporal harmonics remain necessary for an exact existence claim. Only the larger period appears in the late release measurement above. A small prepared speed relaxing toward nearly paired rest and a larger one evolving toward the large-amplitude cycles are consistent with an intermediate threshold. These outcomes do not identify the smaller periodic candidate as its boundary.

### How the close partner changes the small-amplitude response

**Derived local contribution.** Put $z=A u(t)$ with $u,u',u''$ bounded. At the positive receiver the local opposite partner has signed chord $d=z(t)+z(t-R)$ and $R=|d|$. Its denominator is $1+\operatorname{sgn}(d)\dot z(t-R)$. A subwake history makes the sign of a nonzero chord equal to the sign of $z(t)$. Expansion of the same physical row used everywhere gives
$$
 -\frac{d}{(1+R^2)^{3/2}[1+\operatorname{sgn}(d)\dot z(t-R)]}
 =-2z+4|z|\dot z+O(A^{3}).
$$
The two equal contributions $2|z|\dot z$ come from source delay in the chord and from the reception Jacobian. The correction supplies positive cycle-averaged $\dot z$ times acceleration relative to the linear local term. Its existence does not require a special close-pair response rule.

**Formal branch and measured check.** The nonlocal FCC rows come in opposite spatial pairs and their functional is odd under $z\mapsto-z$. Their smooth expansion in a finite sum has no quadratic term. For a sinusoidal trial waveform the fundamental projection of the displayed quadratic term gives the formal equation $D(i\omega,0)=i16\omega A/(3\pi)+O(A^2)$ in the homogeneous optical sector. The [reciprocal characteristic](../../../../../scripts/lattice-research/smooth-paired-optical-spectrum.py) places a zero on the imaginary axis near $a_H=2.13476364$, $\omega_H=1.63990867$. Differentiating this balance gives $da/dA\simeq-2.7550$ and $d\omega/dA\simeq0.31695$. Thus a small-amplitude branch would enter smaller spacings. At $a=2.125,2.13,2.1325$ the predicted amplitudes $0.003544,0.001729,0.000822$ compare with six-harmonic collocation values $0.003621,0.001748,0.000826$. The sampled acceleration defects at those three points decreased from $4.45\times10^{-6}$ to $2.33\times10^{-7}$. This is a conditional harmonic balance and independent numerical comparison. It is not a theorem of periodic existence, stability or threshold capture in the infinite array.

## Disturbing the breathing array

The [full array supercell](../../../../../scripts/lattice-research/smooth-bulk-supercell.cpp) stores both transverse parity classes at each axial residue. It repeats these histories throughout the infinite array and includes all distinct causally received source images inside the causal front. There are no open edges and no shortest-image truncation. At $t=56$ of the separated $a=2$, $v_0=0.01$ release, alter the immediately preceding quarter-unit of history with the same smooth compact shape, adding velocity $\epsilon p_m\cos(qm_x)e$. The position change at release is zero. Thereafter all independent stored coordinates evolve freely. The norm below combines the Fourier amplitudes of polarity-even and polarity-odd displacements and velocities (absolute physical positions are measured relative to the site anchors). The original coherent oscillation has zero projection into these nonzero modes.

| Disturbance | Step | Added velocity $\epsilon$ | Norm at $t=92$ divided by initial norm |
|---|---:|---:|---:|
| Four-site axial period, $q=\pi/2$ | $1/32$ | $10^{-5}$ | 419.3 |
| Same wave stored in eight sites | $1/32$ | $10^{-5}$ | 419.3 |
| Four-site wave | $1/64$ | $10^{-6}$ | 386.8 |
| Eight-site third harmonic, $q=3\pi/4$ | $1/32$ | $10^{-7}$ | 32,122 |
| Eight-site fundamental, $q=\pi/4$ | $1/32$ | $10^{-5}$ | 2.85 |

The doubled representation of the same wave differs by less than $10^{-16}$ in nonzero-mode amplitude. In the finer run the $10^{-6}$ kick gave total modal norm $0.036$ by $t=118$. An independently differentiated [variational calculation](../../../../../scripts/lattice-research/smooth-bulk-sideband-variation.cpp) gives gains $429.1$ and $2.85$ at $t=92$ for the four- and eight-site fundamentals. For the eight-site third harmonic it predicts 32,413, compared with the full nonlinear gain of 32,122. These results indicate strong finite-time amplification outside the synchronized histories. Finite-time amplification of a prepared nonperiodic response does not itself supply a Floquet multiplier or a theorem of nonlinear instability of either whole-past periodic candidate.

The [single-site three-dimensional experiment](smooth-local-breathing-disturbance-2026-11-24.md) supplies an oblique perturbation to one member. Its quarter-duration first variation grows by a factor of 64 through time 76 on two meshes and by approximately 2,741 through time 88 on the coarser mesh. In a second preparation of duration $1/32$, no other member received a changed emission before release. With a velocity change of $0.002$, every original opposite pair still completed twelve common gap cycles through time 83 and remained mutual nearest neighbors through time 84. The gaps at time 84 ranged from $0.1155$ to $0.7183$, and 98.95 percent of the squared position/velocity disturbance norm lay in motion relative to the original pair midpoints. The perturbed pair repeatedly missed exact coincidence and changed winding direction. These measurements separate finite persistence of the gap oscillation from stability of its synchronized profile.

## Reproduction and falsifiers

The retained traces and enclosure receipts are under `.local-data/smooth-six-hour/lattice/`. The baseline examples are `bulk-late-a{1,2}-t{82,160}-h{.03125,.015625}.csv` using the corresponding spacing and horizon. The modal files begin `collective-m4-`, `collective-m8-`, and `collective-follow-`. The static disk receipts are `paired-bloch-arb.json` and `paired-complex-arb.json`. Periodic candidate coefficients are in `collective-spline-{strong,weak}-p96.json`. The C++ research tools build with `c++ -O3 -std=c++20`. Their usage messages specify the arguments. The Python scripts expose `--help` and known-case `--control` modes. Reversing the signs of the restoring and delayed terms changes the characteristic and fails the independent shell checks. A residual evaluation in complete real-space histories, a different joint spatial/temporal limiting prescription, or failure under spatial-mode refinement can overturn the periodic interpretations. All-time compact-release behavior, generic nonlinear outcomes after coherent breathing breaks up, and any stability of a finite sample with physical outer edges remain open.
