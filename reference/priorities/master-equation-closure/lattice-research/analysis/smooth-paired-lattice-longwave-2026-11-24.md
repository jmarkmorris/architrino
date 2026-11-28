# Growing long waves of a neutral paired FCC lattice

**Derived for every spacing.** Consider a stationary FCC array $a\mathcal L$, $\mathcal L=\{m\in\mathbb Z^3:\sum m_j\text{ even}\}$, carrying a coincident opposite-polarity pair at each center. The selected `smooth-short-range/v1` parameters and wake speed are one. For every fixed $a>0$, all sufficiently small positive physical axial wave numbers $k$ admit a longitudinal internal oscillation with complex growth exponent
$$
 s(k)=i c(a) k+\eta(a) k^2+o(k^2),\qquad c(a)>1,\quad \eta(a)>0.
$$
This is a linear instability of an exact stationary infinite array. The phase speed $c(a)$ describes the phase of an already extended mode. Each emission still propagates at speed one. A separate dense-spacing family below grows on a much shorter time scale.

## The small-wave-number characteristic

The two members at a center have displacements $c_m\pm z_m$ in the first variation. The center coordinates obey $\ddot c_m=0$. For a Bloch displacement $z_m=e^{st+ikam_x} e_x$, the longitudinal characteristic is
$$
 D(s,k)=s^2+2\sum_{d\in a\mathcal L}e^{ikd_x} \partial_x\!\left[d_x g(|d|) e^{-s|d|}\right],\qquad g(r)=(1+r^2)^{-3/2}.
$$
The zero offset is included with derivative one. The exact reception Jacobian yields the derivative's term proportional to $-s$. This is the [full causal characteristic](smooth-collective-breathing-2026-11-24.md) for $\Re s>0$. Symmetry makes the axis longitudinal component independent of the transverse components. Define $\mathcal L^*=\mathbb Z^3\cup(\mathbb Z+1/2)^3$ with reciprocal vectors $G\in(2\pi/a)\mathcal L^*$. Poisson summation gives
$$
 a^3(D-s^2)=\sum_G \frac{(G_x+k)^2}{|G+ke_x|^2}\,T_s(|G+ke_x|),\qquad
 T_s(q)=4\pi\int_0^\infty r^2g(r)e^{-sr}\left[\frac{\sin qr}{qr}-\cos qr\right]dr .
$$
For fixed $s$ in the right half-plane the spatial transform is summable, as follows also from the derivative estimates below. At $s=0$ and $q>0$, $T_0(q)=4\pi q K_1(q)>0$.

Put $s=ku$ with $\Re u>0$ and $u$ bounded. In the $G=0$ term replace $g(r)$ by $r^{-3}$ and set $x=kr$. The resulting integral, after integration by parts, is
$$
 L(u)=4\pi[1-u\arctan(1/u)]=4\pi\int_0^1\frac{t^2}{u^2+t^2}\,dt.
$$
The replacement error is $O(k^2(1+|\log k|))$, uniformly up to $\Re u=0$. Indeed $|\sin x/x-\cos x|\le C\min(x^2,1)$, while $|r^2g(r)-r^{-1}|$ is bounded by $C/r$ below one and by $C/r^3$ above one. At $u=ic$, $c>1$, the last integral is regular.

For $G\ne0$ define
$$
 C=\sum_{G\ne0}\frac{G_x^2}{|G|^2}T_0(|G|),\qquad C_1=\sum_{G\ne0}\frac{G_x^2}{|G|^2}\left.\partial_s T_s(|G|)\right|_{s=0+}.
$$
Here $C>0$. At $s=0$ pairing $\pm G$ and differentiating the exponentially decaying series gives an $O(k^2)$ change from shifting the reciprocal lattice by $ke_x$. Its first derivative in $s$ has an absolutely convergent limit as $(s,k)\to(0,0)$ from $\Re s>0$. To see this, write $\partial_sT_s(q)$ as a sum of Laplace sine transforms of $A(r)=r^2g(r)$ divided by $q$ and cosine transforms of $B(r)=r^3g(r)$. Integrate the exponentials $e^{-(s\pm iq)r}$ by parts three times in the $A$ term and four in the $B$ term. At the origin $A,A'$ and $B,B',B''$ vanish. The final derivatives are integrable, so $|\partial_sT_s(q)|\le C' q^{-4}$ for $|s|<q/2$ and each transform is continuous to $s=0$ there. This supplies a summable majorant for the aliases uniformly in small $k$. Consequently
$$
 a^3D(ku,k)=C+L(u)+ku C_1+o(k)
$$
uniformly for bounded $u$ in the right half-plane near any fixed $ic$ with $c>1$.

## Strict sign of the delayed coefficient

For $x>0$ write
$$
 U(x)=\sum_{m\in\mathcal L}\left(1-\frac23x|m|^2\right)e^{-x|m|^2}.
$$
The direct derivative has positive sum for $x\ge5/4$ because the shortest nonzero squared length is two. The reciprocal expression is
$$
 U(x)=\tfrac12(\pi/x)^{3/2}\sum_{l\in\mathcal L^*\setminus\{0\}}\frac{2\pi^2|l|^2}{3x}e^{-\pi^2|l|^2/x}.
$$
Every term increases for $x<3\pi^2/10$ since $\min|l|^2=3/4$. These ranges overlap. Thus $U$ increases strictly from zero to one and $U'$ is bounded.

Let $Z,W$ be independent unit-rate gamma variables of shapes $3/2,1/2$. For positive real $s$ the Gaussian mixture $g(r)e^{-sr}=\mathbb E\exp[-r^2(Z+s^2/(4W))]$ gives
$$
 a^{-3}\sum_{G\ne0}\frac{G_x^2}{|G|^2}T_s(|G|)=2\mathbb E\, U\left(a^2 Z+\frac{a^2s^2}{4W}\right).
$$
At $k=0$ the zero reciprocal vector contributes zero for $s>0$ by integration of a spatial derivative. Taking the difference from the right limit at zero, substituting $\sqrt W=asv$, dividing by $s$ and using dominated convergence yields
$$
 C_1=\frac{4a^4}{\sqrt\pi}\int_0^\infty\mathbb E\left[U\left(a^2Z+\frac1{4v^2}\right)-U(a^2Z)\right]dv>0 .
$$
The integrand is majorized by $\min(1,\sup|U'|/(4v^2))$. This proof keeps the noncommuting zero-frequency and zero-wave-number limits separate.

## Location of the growing root

The real function $L(ic)=4\pi\int_0^1 t^2/(t^2-c^2)\,dt$ increases strictly from minus infinity to zero on $1<c<\infty$. There is exactly one $c>1$ for which $C+L(ic)=0$, and $L'(ic)=-i S$ with
$$
 S=8\pi c\int_0^1\frac{t^2}{(c^2-t^2)^2}\,dt>0.
$$
Set $u=ic+kv$. Then $a^3D(ku,k)/k=-i S v+icC_1+o(1)$ uniformly on closed disks lying in $\Re v>0$. The limiting linear polynomial has its sole zero at $\eta=cC_1/S>0$. On every sufficiently small fixed circle centered at $\eta$, Rouché's theorem gives one true zero for all sufficiently small positive $k$. Using successively smaller circles gives the stated expansion, entirely within the half-plane in which the original causal series converges absolutely.

The [separately implemented reciprocal characteristic](../../../../../scripts/lattice-research/smooth-paired-optical-spectrum.py) measured $(c,\eta)$ as approximately $(2.65236,4.88175)$ at spacing one and $(1.04090,0.04056)$ at spacing two. The [shifted reciprocal check](../../../../../scripts/lattice-research/smooth-paired-longwave-check.py) first passed against direct physical-space complex sums above and below the first emission threshold. At $a=2$ the measured $\Re s/k^2$ at $k=0.1,0.05,0.025,0.0125$ was $0.04854,0.04449,0.04250,0.04152$, approaching the derived $0.04056$. These coefficients describe $k\to0$. The [finite-wavelength enclosure](../../../../../scripts/lattice-research/smooth-paired-bloch-enclosure.py) independently establishes growing roots at readily resolvable wavelengths for the same spacings. A finite wave-number sample away from this asymptotic regime need not follow the low-frequency expansion. Measuring a positive real exponent without oscillation would contradict the positive-real-axis exclusion in the [paired-array analysis](smooth-collective-breathing-2026-11-24.md).

## A faster instability at high density

Set $\delta=a^{2/5}$, choose a dimensionless lattice wavevector $q=b\delta e_x$, and write $s=a^{-3/5}u$. With $x=\delta m$, the physical separation in a row is $a^{3/5}|x|$. Multiplication of its characteristic by $a^{6/5}=\delta^3$ gives a Riemann sum. The retained FCC centers have density one-half and the two source polarities give the factor two. Uniform exponential tails for $\Re u$ bounded below and the regular origin yield locally uniform convergence to the longitudinal entry of
$$
 u^2I+\int_{\mathbb R^3}e^{ibx_1}\nabla(xe^{-u|x|})\,d^3x .
$$
Its longitudinal value is $u^2+32\pi u b^2/(u^2+b^2)^3$ since $\widehat{e^{-u|x|}}(b)=8\pi u/(u^2+b^2)^2$. Choose $b=(8\sqrt2\pi)^{1/5}$. The root $u=b e^{i\pi/4}$ is simple by differentiation of $u(u^2+b^2)^3+32\pi b^2$. Rouché's theorem on a small disk gives a true growing root of the physical lattice for all sufficiently small $a$, with
$$
 \Re s\sim\frac{(8\sqrt2\pi)^{1/5}}{\sqrt2}\,a^{-3/5}.
$$
The direct Cartesian-shell characteristic gives scaled real/imaginary parts $(1.18895,1.33530)$ at $a=1/4$, $(1.41424,1.42346)$ at $a=1/32$ and $(1.43832,1.43966)$ at $a=1/128$, approaching the common predicted component $(8\sqrt2\pi)^{1/5}/\sqrt2$. The wavelength spans an increasing number of cells, proportional to $a^{-2/5}$. This dense-limit statement concerns the coincident-pair arrangement. The spatially separated checkerboard instead has an exponentially small growth rate in its maximally staggered sector.

## A single disturbed member can excite this instability

**Derived.** At fixed spacing choose a sufficiently small, positive longitudinal wave number from the theorem. Its growing root $s_0$ is simple as a complex scalar zero by the same degree-one Rouché count. The other two tensor eigenvalues stay positive in the small-$k$ limit near $s_0$: their zero reciprocal vector has zero transverse projection and their remaining aliases tend to $C/a^3>0$. The characteristic determinant therefore has a simple zero there. For each fixed $\Re s>0$ all spatial derivatives converge exponentially. By the implicit function theorem, a full three-dimensional neighborhood of that wavevector carries a continuous growing simple root $s(q)$ with $\Re s(q)>\Re s_0/2$. Its left nullvector has nonzero component along the original longitudinal direction.

Disturb only the positive member of one pair with the compact history $b\psi(t)$, $\psi(t)=t(1+t/L)^2$ for $-L\le t\le0$ and zero earlier. Take $b$ along the selected axis or any direction with a nonzero component along it. The relative and center coordinates of that pair each receive half the disturbance. Choose $L<\sqrt2a$, shorter than the smallest remote delay, and sufficiently small. For the relative spatial Fourier component, write
$$
 B(s,q)=-2\sum_{d\in a\mathcal L\setminus\{0\}}e^{-s|d|+iq\cdot d/a}[H(d)-s f(|d|)nn^T],
 \qquad D(s,q)=(s^2+2)I-B(s,q).
$$
Taking the time Laplace transform of the causal first variation gives
$$
 D(s,q)\widehat z(s,q)=\tfrac12[I+\Psi(s)B(s,q)]b,\qquad \Psi(s)=\int_{-L}^0e^{-st}\psi(t)dt .
$$
Integration by parts on the prepared velocity term has zero endpoint contributions because $\psi(-L)=\psi(0)=0$. In a bounded neighborhood of the root, $\Psi=O(L^2)$. The projection of the right side onto the left nullvector equals its nonzero projection of $b/2$ times $1+(s(q)^2+2)\Psi(s(q))$, which stays nonzero.

For completeness, the perturbed relative coordinates evolve by a linear local oscillator and finitely many changed remote delays on bounded intervals; the support at each time is inside the compact preparation's unit-speed wake cone. If their position/velocity spatial $\ell^2$ norm admitted an exponential upper bound with exponent $\sigma<\Re s_0/2$, the transform would exist for almost every $q$ for all complex $s$ with $\Re s>\max(\sigma,0)$. This follows from Fubini with a countable sequence of real exponential weights and analyticity in $s$. Real-time equations transform at almost every $q$ throughout that half-plane by analytic continuation from a countable set. Substitution of $s(q)$ on the open band gives the projection contradiction above. Thus every paired spacing admits a genuinely localized single-member perturbation whose linearized spatial norm has positive upper exponential growth rate. Its source-displacement preparation can be arbitrarily small by scaling. This all-time theorem refers to the stationary paired array. The [localized breathing experiment](smooth-local-breathing-disturbance-2026-11-24.md) uses a different, time-dependent reference and establishes finite-time growth.
