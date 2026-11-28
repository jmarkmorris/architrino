# The opposite-polarity body-centered lattice

Place positive members at $a\mathbb Z^3$ and negative members at $a(\mathbb Z^3+(1/2,1/2,1/2))$, where $a$ is the conventional cubic cell edge. The two species have opposite polarities and equal number density. All histories are stationary. The selected composition is `smooth-short-range/v1` with coupling, wake speed and reception length all one. The body-centered lattice has eight opposite nearest neighbors at distance $\sqrt3a/2$, followed by six same-polarity neighbors at distance $a$. The comparable simple alternating lattice has six opposite nearest neighbors. We distinguish the infinite lattices from their free finite terminations.

## Exact bulk result

**Derived.** Both sublattices are closed under inversion through any receiving member, so every finite inversion-symmetric exhaustion has identically zero acceleration before release. Specifying symmetric summation matters because individual static rows have a nonintegrable inverse-square tail. We use the stated inversion-centered exhaustion throughout.

Use $p=\pm1$ for the sublattice character and $\Lambda$ for their union. Let $h=(1+r^2)^{-5/2}$ and $f=r(1+r^2)^{-3/2}$. Cubic permutations reduce the true linearized equation on a staggered displacement $u_m=p_m e^{s t}b$ to
$$
 F(s)=A-s^2+\sum_{m\in\Lambda\setminus\{0\}} e^{-s|m|}[-h(|m|)+s f(|m|)/3],
 \qquad A=\sum_{m\in\Lambda\setminus\{0\}}p_m h(|m|).
$$
The source velocity term again comes from the per-reception Jacobian, by the [full row variation](smooth-short-range-lattices-2026-11-24.md). Held-source stiffness is strictly negative: the signed Gaussian sum including the origin is $\theta_3(t)^3-\theta_2(t)^3$ in the convention $q=e^{-t}$. Jacobi's identity bounds this strictly between zero and $\theta_4(t)^3<1$. Mix it with the positive Gaussian representation of $h$ to obtain $-1<A<0$.

The right-hand limit at zero is
$$
 F(0+)=\frac{8\pi}{3a^3}-2\sum_{m\in\mathbb Z^3}h(a|m+(1/2,1/2,1/2)|)>0 .
$$
The continuum term is set by the total number density $2/a^3$, since all delayed velocity rows have the same sign on the staggered mode. For every Gaussian the body-center sum is the continuum integral times $\theta_4(\pi^2/t)^3<1$ by Poisson summation. Gaussian mixing gives the strict inequality. Thus cubic body-centering does not remove this collective positive exponent.

For uniqueness use the same positive Gaussian mixture as for the simple lattice. Replace $T(x)$ by the divergence Gaussian summed over the dimensionless body-centered sites. In its direct expression the shortest squared nonzero site length is $3/4$, so $T'(x)>0$ for $x\ge10/3$. The reciprocal lattice comprises $2\pi n$ with $n\in\mathbb Z^3$ and $\sum n_i$ even. Its shortest nonzero squared integer length is $2$, so the nonnegative reciprocal expression has strictly positive derivative for $x\le4\pi^2/5$. These ranges overlap. The characteristic therefore decreases strictly from $F(0+)>0$ to negative infinity, with exactly one positive real exponent in this staggered sector. Taking the body-centered array as a Bravais lattice and $p$ as its nontrivial character, the positive-measure-band and compact one-site preparation argument in the simple-lattice report also applies to this bulk system.

## Geometry and equal-density comparison

**Derived.** At high density, the shortest reciprocal vectors with odd index sum are six vectors with length $2\pi/a$. With $\widehat h(k)=4\pi k K_1(k)/3$, the included signed sum $1+A$ is $2a^{-3}\sum_{n:\sum n_i\ {\rm odd}}\widehat h(2\pi|n|/a)$. The zero-limit unsigned correction starts at reciprocal length $2\pi\sqrt2/a$ and is exponentially smaller. The same monotone-Gaussian integral as for the simple lattice gives
$$
 s_*(a)\sim \frac{16\pi^2}{C_B} a^{-9/2}e^{-2\pi/a},\quad
 C_B=\frac4{3\pi^3}\sum_{n\ne0:\sum n_i\ {\rm even}}|n|^{-4}.
$$
At low density $s_*\sim\sqrt{8\pi/3}\,a^{-3/2}$. In terms of mean density spacing $d=\rho^{-1/3}$, the conventional cell edge is $2^{1/3}d$. Thus the dense exponential factors are $e^{-\pi\sqrt3/d}$ for the alternating simple lattice and $e^{-2\pi/(2^{1/3}d)}$ for the body-centered lattice. The body-centered growth is asymptotically faster at equal high density. At equal low density the leading rates both approach $\sqrt{4\pi\rho/3}$.

**Measured.** The [Gaussian spectral instrument](../../../../../scripts/lattice-research/smooth-checkerboard-spectrum.py) checks the body-centered transform against explicit Gaussians on a $53^3$ simple cube together with its shifted copy. The original real-space radial shell sum independently evaluated the finite positive roots at moderate densities with residuals below $1.2\times10^{-13}$. These sample rates describe the staggered mode, not the fastest mode over every wavevector and complex frequency.

| Mean spacing $d$ | Simple alternating | Body-centered alternating |
|---:|---:|---:|
| 0.20 | 0.0000005810 | 0.0000042537 |
| 0.25 | 0.000048055 | 0.000226689 |
| 0.50 | 0.06813624 | 0.11964887 |
| 0.75 | 0.24809263 | 0.34284453 |
| 1.00 | 0.35907885 | 0.44683099 |
| 1.50 | 0.39366927 | 0.44100262 |
| 2.00 | 0.34481600 | 0.36836440 |
| 4.00 | 0.17490937 | 0.17735353 |
| 8.00 | 0.07134938 | 0.07140816 |

**Derived geometric criterion.** More generally take a rectangular primitive cell and place one opposite site at its body center. Reflection pairs give static balance and the full characteristic matrix is real symmetric at real $s$. Its trace divided by three has limit $4\pi\rho/3-2\sum_{\rm opposite}h(r)$, because the trace identities for the spatial Jacobian and the source velocity term do not require an isotropic lattice. The rectangular shifted Gaussian sum is the continuum integral times the product of three $\theta_4$ factors, hence this limit is strictly positive. Some eigenvalue is positive for small $s>0$ and every eigenvalue is negative at sufficiently large $s$. Continuity gives at least one growing real staggered polarization even for unequal rectangular aspect ratios. The proof does not imply uniqueness away from cubic symmetry. A different architecture with a nonpositive trace would require testing individual polarizations and other modes before a stability conclusion.

## Finite terminations

Two- and three-cell cubical samples contain 16 or 54 members, with one positive corner and one negative body-center site per conventional cell. They are neutral and have open boundaries. The [EOM solver snapshot script](../../../../../scripts/lattice-research/smooth-finite-lattice-eom.py) first checked an isolated opposite-body-diagonal pair against its known three acceleration components of magnitude $1/8$. Stationary release calculations at cell spacings $1/2,1,2$ compared every member's acceleration with an independently solved simple causal root. These finite corner/body-center terminations retain a boundary pattern that is absent in the infinite inversion-paired construction. Neither their release accelerations nor their net polarity supply a bulk stability verdict.
