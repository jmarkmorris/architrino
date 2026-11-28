# A freely translating lattice with no leading site

**Computer-assisted derivation.** A straight infinite train with alternating polarities, speed twice the wake speed and spacing $a=2.94627147879715\ldots$ travels rigidly in the smooth short-range reception equation. Every member is freely moving and receives from infinitely many members ahead of it. There is no front layer, edge or external holder. A repeating sideways disturbance with four sites per wavelength grows at a rate near 0.15745 per unit time in the linearized equation. A disturbance along the train grows as well. The spacing establishes a translating equilibrium; its collective instabilities limit what the equilibrium can explain about a freely released lattice.

## Acceleration balance

Set $c_f=K=\ell=1$, $x_j(t)=Ut+ja$, $q_j=(-1)^j$ and $U=2$. The site $j+n$ for $n>0$ gives exactly two strictly positive emission ages $d_{n\sigma}=na/(U-\sigma)$ for $\sigma=\pm1$. The site $j$ and every site behind it have no positive-age root. With $b_\sigma=U-\sigma$ and $f(d)=d/(1+d^2)^{3/2}$, the complete axial acceleration of each site is

$$
B(a)=\sum_{n=1}^\infty(-1)^n\sum_{\sigma=\pm1}\frac{\sigma f(d_{n\sigma})}{b_\sigma}.
$$

Each member's signed acceleration converges absolutely as $1/n^2$. Axial symmetry makes the two transverse components zero. The [infinite-series enclosure](../../../../../scripts/lattice-research/smooth-infinite-train-enclosure.py) brackets a zero of $B$, with positive derivative throughout its bracket. It sums 32 neighboring sites explicitly, then uses the convergent binomial expansion at large age, Hurwitz-zeta differences for the alternating powers and an absolute bound on the remainder. The spacing lies within $3.4\times10^{-28}$ of 2.946271478797150726190837262. This identifies a locally unique equilibrium at the specified speed.

## Stability of the complete receiving array

Write the displacement of site $j$ as the real part of $e^{st+ikj}$ times an axial or transverse constant vector. In the following expressions $P=e^{ikn-sd_{n\sigma}}$ evaluates the upstream perturbation at emission. Linearizing the unsquared axial emission clock gives $\delta d=(\delta x_{j+n}(t-d)-\delta x_j(t))/b_\sigma$. Including the derivative of the emitting velocity in the transmitter factor gives the axial characteristic equation. For a sideways displacement the ages remain fixed to first order and only the emission direction changes. The two transverse polarizations have the same equation.

$$
\begin{aligned}
s^2&=\sum_{n\ge1}(-1)^n\sum_\sigma\frac{\sigma}{b_\sigma^2}\{[f'(d_{n\sigma})-s f(d_{n\sigma})]P-f'(d_{n\sigma})\} &&\text{(axial)},\\
s^2&=\sum_{n\ge1}(-1)^n\sum_\sigma\frac{f(d_{n\sigma})}{b_\sigma d_{n\sigma}}(1-P) &&\text{(transverse)}.
\end{aligned}
$$

The following disks of radius 0.00002 each contain a characteristic root. Positive real part establishes oscillations whose amplitude grows exponentially in linear theory.

| Sites per wavelength | Polarization | Real part at disk center | Imaginary part at disk center |
| ---: | --- | ---: | ---: |
| 2 | Axial | 0.05019 | 0.23354 |
| 2 | Transverse | 0.10818 | 0.49648 |
| 4 | Axial | 0.07898 | 0.18880 |
| 4 | Transverse | 0.157454 | 0.303823 |

The [numerical spectrum](../../../../../scripts/lattice-research/smooth-infinite-translating-train.py) first compared its axial and transverse activation derivatives against independently perturbed Cartesian source clocks and their actual directed receptions. The [interval enclosure](../../../../../scripts/lattice-research/smooth-infinite-train-enclosure.py) controls every uncomputed delayed term beyond site 640 by an exponentially decreasing tail in the right half-plane. The constant terms use alternating power sums. An analytic contraction maps each closed disk into itself, with Lipschitz bound less than 0.0004 for all four. These are modes of the infinite train itself; a finite EOM packet with an exposed end has different acceleration balance.

**Measured nonlinear response.** A [four-site periodic Cartesian release](../../../../../scripts/lattice-research/smooth-infinite-train-release.cpp) begins with transverse offsets $10^{-5}(1,0,-1,0)$ and zero relative velocities, with a complete affine past at those offsets. The direct integrator solves the unsquared causal equation for both rays of every retained upstream source and evolves both axial and transverse motion. Subtraction of each nominal row retains the exact unperturbed infinite equilibrium. The changed rows are truncated, so this time integration measures a finite-resolution response. With 128, 256 and 1,024 sources and time steps of 1/32, 1/64 and 1/64, the sideways Fourier amplitude grew by factors 7,842.13, 7,842.10 and 7,842.10 through time 60. Fitting its log amplitude from time 32 to 60 gave rates between 0.1574517 and 0.1574518. A release 100 times smaller gave rate 0.1574537. For these perturbations the independently proved infinite-train mode predicts the early nonlinear motion. The eventual large-amplitude configuration is open.

**Reproduction.** Run each script first with <code>--controls</code>, and then with <code>--out FILE</code>. The frequency survey uses 49 phases, both polarizations and multiple starting exponents per phase. Its finite truncation helps locate roots. The four reported instabilities use the infinite-tail certificate. A nonzero residual throughout the spacing bracket, an undiscovered source root on the nominal train, or loss of the domain inclusion for a positive-real-part disk would invalidate its respective conclusion.

## Transverse growth from a localized disturbance

**Derived.** A single displaced site makes its immediate neighbor oscillate with linearly increasing amplitude in the transverse linearization. Write $K_{n\sigma}=f(d_{n\sigma})/(b_\sigma d_{n\sigma})$ and $S=\sum_{n,\sigma}(-1)^nK_{n\sigma}$. Prescribe a small constant sideways displacement $\varepsilon$ at site zero throughout the incoming history, with all other sites on their original lines. All sites ahead of zero keep zero displacement because their complete source sets lie ahead of them. The equation at zero reduces to $y_0''=Sy_0$, giving $y_0=\varepsilon\cos(\omega t)$ after release, where $\omega=\sqrt{-S}$. The nearest site behind it has this same natural frequency. After $t>\max_\sigma d_{1\sigma}$ its drive is $\varepsilon\operatorname{Re}(C e^{i\omega t})$, with $C=\sum_\sigma K_{1\sigma}e^{-i\omega d_{1\sigma}}$. Its displacement is a bounded sinusoid plus
$$
\varepsilon t\operatorname{Re}\!\left[\frac{C}{2i\omega}e^{i\omega t}\right].
$$
The [independent interval calculation](../../../../../scripts/collinear-research/smooth-collinear-infinite-train.py) gives $0.35666<\omega<0.35668$ and $0.20746<|C|/(2\omega)<0.20748$. This is growth at a fixed site following a bounded single-site history. It follows directly from the directional root set and equal frequencies of the sites.

**Computer-assisted derivation.** Spatially localized wave packets can also grow exponentially in the square-summed displacement norm. The independent calculation brackets the balance zero in $(2.94626,2.94628)$ using alternating-series bounds. For $k=\pi/2$, a direct sum through site 256 plus bounds on the infinite remainder gives one simple transverse characteristic root in the disk of radius $10^{-4}$ about $0.15745+0.30382i$. On the circle, the linear term of the Taylor expansion dominates the constant and the quadratic remainder by more than $7.59\times10^{-5}$. The derivative of the characteristic function with respect to real $k$ is at most $0.22502$ there. Rouché's inequality therefore persists for $|k-\pi/2|\le10^{-4}$. Superpose these modes with a smooth Fourier amplitude supported strictly inside that arc and their conjugates on the reflected arc to obtain a real, square-summable perturbation. Its complete linearized past decays, and Parseval's identity gives $\|y(t)\|_2\ge e^{0.15735t}\|y(0)\|_2$ for $t\ge0$. The two constructions concern different initial data. The single-site displacement is prescribed before release, while the wave packet solves the linearized history equation at all times. Neither calculation identifies the eventual nonlinear configuration.

For reproduction, run the independent instrument with `--controls` and then with `--out FILE`. The controls include an exact complex geometric series, discriminating positive and negative complex-disk tests, known separated reception weights, and an exactly resonant oscillator. The retained interval values are in `.local-data/smooth-six-hour/pair/infinite-train-wavepacket.json`. A cancellation of the first-neighbor drive or a characteristic zero leaving the stated disk would overturn the corresponding growth result.

## Changing the speed or spacing cannot stabilize a straight alternating train

**Derived for every $U>1$ and $a>0$ that satisfy axial acceleration balance.** Translate an infinite straight alternating train uniformly at speed $U$ and consider a transverse disturbance. Put $b_+=U-1$, $b_-=U+1$ and define the two positive transverse weights and their sum at site distance $d$ by

$$
k_\sigma(d)=\frac{b_\sigma^2}{(b_\sigma^2+d^2)^{3/2}},\qquad K(d)=k_+(d)+k_-(d).
$$

Every site has the same local coefficient $S=\sum_{n\ge1}(-1)^n K(na)<0$. The strict sign follows by pairing successive terms of this absolutely convergent series because $K$ is positive and strictly decreasing. Hold all upstream members at the equilibrium histories, which their free equations admit. Change only the transverse preparation of member zero so that after release it has a nonzero oscillation at $\omega=\sqrt{-S}$. At linear order its subsequent motion is exactly that harmonic because it has no active self or downstream receptions. Past preparations can be chosen bounded, continuously differentiable and supported at that one site.

After its two emissions from member zero are later than release, the site one spacing behind receives harmonic forcing with complex amplitude proportional to

$$
H(a)=k_+(a)e^{-i\omega a/b_+}+k_-(a)e^{-i\omega a/b_-}.
$$

If this is nonzero, that site is resonantly driven at its own natural frequency, giving a transverse term of amplitude proportional to elapsed time. Suppose instead the first-neighbor phasor vanishes. Cancellation requires equal magnitudes. The only distance at which the weights can have the same magnitude satisfies

$$
d^2=\frac{(b_+b_-)^{4/3}}{b_+^{2/3}+b_-^{2/3}}.
$$

Consequently the two magnitudes at $2a$ differ, and $H(2a)\ne0$. Once the first trailing site's finite startup transient is over, it follows a free harmonic at the same $\omega$ because its continuing first-neighbor forcing vanishes. Its contribution to the second trailing site then cancels by the very same first-neighbor phasor. The second site nevertheless receives nonzero resonant forcing directly from site zero through $H(2a)$. It has an unbounded linear response. Finite startup transients change the bounded homogeneous part in each of these arguments. They cannot cancel a sustained resonant term.

Thus one localized transverse perturbation produces secular growth at one of the first two trailing sites at **any** spacing and superwake speed where this alternating straight train is an equilibrium. This result concerns linear response, without a nonlinear growth-rate or breakup claim. The speed-two characteristic roots above establish the stronger exponential behavior at the specific verified spacing.

## Giving every site an independent velocity

**Derived for the full first variation.** Give each site an independent, centered transverse velocity with finite variance $\sigma_v^2>0$ at release. For instance, the velocities may be two equally likely signed multiples of a small fixed speed. The initial positions equal the translating equilibrium positions. Prepare each transverse displacement for $-\epsilon\le t\le0$ as its selected velocity times $\phi(t)=t(1+t/\epsilon)^2$, with $\epsilon=1/8$, and use the equilibrium further back. Both joins are continuously differentiable. No driving term acts after release. The same result applies to the transverse component of independent isotropic three-dimensional kicks at linear order.

The root near $s_*=0.15745+0.30382i$ at spatial wavenumber $k_*=\pi/2$ implies exponential growth in the root mean square **of differences between neighboring transverse positions**. In particular, if $R(t)$ is this root mean square, then
$$
\limsup_{t\to\infty}\frac{\log(R(t)/\sigma_v)}{t}\ge\operatorname{Re}s_*>0.15735 .
$$
This rules out a bounded mean-square relative motion for these random velocities. It does not assign a time of nonlinear breakup to any single realization.

To see that the random preparation excites the growing mode, put $c_{n\sigma}=(-1)^n f(d_{n\sigma})/(b_\sigma d_{n\sigma})$ and $S=\sum c_{n\sigma}$. With unit input velocity on site zero alone, write $h_m(t)$ for the transverse response $m$ spacings behind it. Positive delays give finite propagation, so only finitely many $h_m$ contribute at each finite time. Summing independent variances gives $R^2/\sigma_v^2=\sum_m|h_m-h_{m-1}|^2$, with missing terms zero. For spatial Fourier variable $k$ the time-Laplace equation of this difference has denominator and numerator
$$
D(s,k)=s^2-S+\sum_{n,\sigma}c_{n\sigma}e^{ikn-sd_{n\sigma}},\qquad
(e^{ik}-1)N(s,k),\qquad
N(s,k)=1-\sum_{n,\sigma}c_{n\sigma}e^{ikn}\int_0^{d_{n\sigma}} e^{-st}\phi(t-d_{n\sigma})\,dt .
$$
Changing the Fourier orientation conjugates the spatial convention and leaves the norm invariant. For $\operatorname{Re}s>0$ the history contribution to $|N-1|$ is bounded by $\epsilon^2\sum|c_{n\sigma}|<0.01$, since $\sum|c_{n\sigma}|\le10\zeta(3)/a^3$ and $\zeta(3)<1.5$. The numerator is bounded away from zero near $k_*$. If the asserted rate bound failed, the neighbor-response sequence would have a square-summable Laplace transform at $s_*$ by this assumed smaller exponential growth and the variance identity. Its Fourier transform would then be square integrable in $k$. But $D(s_*,k_*)=0$ and $|D(s_*,k)|\le C|k-k_*|$ locally, since the positive real part makes the differentiated series absolutely convergent. The quotient cannot be square integrable near $k_*$. This proves the stated lower rate without choosing a coordinated incoming wave.

**Measured.** The [physical-site response calculation](../../../../../scripts/lattice-research/smooth-infinite-train-random-velocities.py) sums all sites within the past causal cone and bounds the omitted series tail in the static local coefficient by $2\times10^{-15}$. For unit input velocity standard deviation the mesh-$1/128$ neighbor displacement responses were 29.889 at time 20, 668.84 at time 40, 15,438.6 at time 60 and 365,636 at time 80. Steps $1/32,1/64,1/128$ differed by less than $2\times10^{-5}$ in relative terms at time 80. Convolving the calculated response with 48 independent spatial samples of 2,048 signed velocities gave 365,064 there. These values are gains of the linearized equation. The earlier four-site nonlinear trajectory is a separate small-amplitude check.

The response instrument first recovers an exact local harmonic oscillator, an independently integrated forced first neighbor and a two-coefficient random-variance identity. Run it with `--controls`, then `--step .0078125 --end 80 --seed 815345 --out RECORD`. The recorded results are under `.local-data/smooth-six-hour/lattice/infinite-random-velocity-*`. A zero numerator at the enclosed root or a missing transverse-velocity term in the linearized reception equations would change the growth conclusion.
