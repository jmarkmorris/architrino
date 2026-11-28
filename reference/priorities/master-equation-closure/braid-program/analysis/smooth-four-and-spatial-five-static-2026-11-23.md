# Classification of four stationary members and of five spanning three dimensions

**Derived.** For the selected smooth sharp-root variant with $K=c_f=\ell=1$, the only equilibrium of four distinct members, up to Euclidean motion, permutation and reversal of all polarities, is an equilateral triangle of three like signs with the opposite sign at its center. Among five distinct members that span three dimensions, the only equilibrium is a regular tetrahedron of four like signs with the opposite sign at its center. Both are unstable to radial breathing and to other unrestricted perturbations. Four members with two signs of each polarity can be stationary only when the signed population cancels at every occupied point. The five-member statement concerns affine dimension three. It leaves lower-dimensional five-member equilibria open.

## A rank-one equilibrium stress

Write $G(d)=(1+d^2)^{-3/2}$ and $f(d)=dG(d)$. At stationary distinct positions every directed partner contributes $q_iq_jG(d_{ij})(X_i-X_j)$, with one simple reception of age $d_{ij}$. The symmetric matrix $S$ with off-diagonals $-q_iq_jG(d_{ij})$ and zero row sums annihilates each Cartesian coordinate column at equilibrium. If $N$ points are affinely independent this forces $S=0$, impossible off the diagonal. If their affine dimension is $N-2$, then $S$ has rank one. Write $S=c uu^T$. Multiplying three distinct off-diagonal equations shows $c<0$. The signs of $u_i$ then agree with $q_i$ up to a common reversal. After a common rescaling there are $p_i>0$ for which

$$
1+d_{ij}^2=p_i p_j\quad(i\ne j),\qquad u_i=q_i p_i^{-3/2},
\qquad \sum_i u_i=0,\qquad \sum_i u_i X_i=0.
$$

Since $\sum_j u_j d_{ij}^2$ is independent of $i$, define $y_i=p_i^{-1/2}$ and $P=\sum_j q_j y_j$. For one real constant $C$ the scalar restrictions are

$$
\sum_i q_i y_i^3=0,\qquad q_i(y_i-y_i^5)=P-C y_i^2.
$$

For any unequal $a,b$ within one polarity $q$, elimination of $C$ gives

$$
P=q\frac{ab}{a+b}\big[1+ab(a^2+ab+b^2)\big].
$$

Its absolute value is strictly increasing in each variable. Only one polarity can have unequal entries and it has at most two distinct values. For equal populations, the group with all entries equal maximizes its arithmetic sum at its fixed sum of cubes. This contradicts the displayed sign of $P$ for an unequal other group. If both are constant, the cubic sums give the same value $y$ in both, $P=0$, and the two sign equations give $y=1$, which would collapse all distances. Thus equal opposite populations are impossible in affine dimension $N-2$. When the populations differ, the minority group must be constant. If it varied, the constant majority would have strictly larger arithmetic sum than even the maximum permitted to the minority, contradicting the sign of the unequal pair.

Suppose the majority has unequal entries $tb$ and $b$ with multiplicities $m,l$, and the minority has constant $ub$ of multiplicity $k$. All three are positive. Put $S=mt^3+l$, $P_0=mt+l-ku$, $D=t^2(t^2+t+1)$ and $E=(t+1)S+k(t^4+t^3+t^2+t+1)$. The cubic sums require $ku^3=S$ and the unequal-pair relation gives $b^4=[P_0(t+1)-t]/D$. Subtracting the two majority scalar equations gives $Cb=[b^4(t^4+t^3+t^2+t+1)-1]/(t+1)$. Substitution into the minority equation now requires

$$
kD\big[(t+1)(u+P_0)+u^2\big]-[P_0(t+1)-t]u^2E=0.
$$

For the four possible multiplicities, eliminate $u$ by taking the polynomial resultant with $ku^3-S$. The table records the signs of *every* coefficient after removing the displayed power of $t$. Thus there is no positive root. These are exact integer identities. The executable checks the resultant sign convention on $u^2-t,u-2$ and verifies the closed-form unequal-pair identity before expanding the four targets. [Exact coefficient generator](../../../../../scripts/braid-program/smooth_surface_flight_20261123/static_affine_stress.py) Full integer coefficients (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/affine-stress-resultants.json`)

| Majority multiplicities $m,l$ | Minority $k$ | Extracted power of $t$ | Degree afterward | Coefficient signs |
|---|---|---|---|---|
| 1, 2 | 1 | 0 | 23 | All negative |
| 1, 3 | 1 | 0 | 23 | All negative |
| 2, 2 | 1 | 0 | 24 | All negative |
| 1, 2 | 2 | 3 | 21 | All positive |

It remains to consider constant $y$ in each group. Write $n>k$ for the group sizes, $\alpha=(n/k)^{1/3}$ and $p=y_+^{-2}$. The minority factor is $p/\alpha^2$. Each polarity group is an equidistant regular simplex. The affine relation puts their centroids at the same point. All cross distances are equal, so their centered linear spans are mutually orthogonal, as follows by subtracting four squared cross distances. With $c_j=(j-1)/(2j)$, their squared radii are $c_n(p^2-1)$ and $c_k(p^2/\alpha^4-1)$. Their sum must equal the squared cross distance $p^2/\alpha^2-1$. For $n=3,k=2$ this requires $p^2\in(1.46,1.47)$ whereas $\alpha^4>1.71$. The squared minority edge would be negative. For $k=1$ and $n=3,4$ the claimed centered regular simplex exists. Its vertex radius $s$ and edge $d_s$ satisfy

$$
d_s^2=\frac{2n}{n-1}s^2,\qquad nG(d_s)=G(s),\qquad
s^2=\frac{n^{2/3}-1}{2n/(n-1)-n^{2/3}}.
$$

Vector summation at each vertex and at the origin verifies the complete stationary equations. The resulting radii are approximately $1.08356409$ for the triangle and $3.21736158$ for the tetrahedron. A one-polarity population has positive outward radial acceleration at a noncoincident farthest site and cannot be stationary.

## Four collinear members and coincidences

Order four distinct positions on a line with gaps $a,b,c>0$ and $D=a+b+c$. For an equal-sign block followed by the opposite block, an inner member has all nonzero rows pointing the same way. For the ordering $+--+$ the endpoint and interior balances imply $f(D)=f(a)+f(b)+f(c)$, impossible since $f(d)/d$ strictly decreases. In the alternating ordering $+-+-$, the same equations imply

$$
f(a+b)=f(a)+f(D),\quad f(b+c)=f(c)+f(D),\quad
f(b)-f(a+b)=f(c),\quad f(b)-f(b+c)=f(a).
$$

The first two show $a,c<1/\sqrt2$, the location of the maximum of $f$. The last two then give $f(c)\le Ma$ and $f(a)\le Mc$ where $M=-\inf f'=2/(5/2)^{5/2}$. This contradicts $f(a)/a,f(c)/c>(2/3)^{3/2}>M$.

For three like signs and one minority, an outer minority cannot balance. Up to reversal the other ordering is $+-++$. Its required relations include

$$
f(a)=f(b)+f(b+c),\qquad f(b+c)=f(c)+f(D),\qquad f(a+b)=f(b)+f(c).
$$

They imply $b,c<1/\sqrt2$ and $b+c<1/\sqrt2$, since $f(b)+f(c)\le f(1/\sqrt2)$ and both ratios to the argument exceed $(2/3)^{3/2}$. Combining the equations gives $f(D)=f(a)-f(a+b)\le Mb$. On the other hand $(\log f)'\ge-1$, equivalent to $x(x-1)^2+1\ge0$. Hence $f(D)\ge e^{-(b+c)}f(a)>e^{-1/\sqrt2}(2/3)^{3/2}b>Mb$. This excludes every ordering of four distinct collinear members.

For four members with equal populations and coincidences, combine each occupied site's charges for its effect on other sites. Exact coincident stationary histories have no strictly past reception from each other. If only one or two sites have nonzero net charge, neutrality and the unique opposite-polarity row exclude two distinct nonzero sites. If three sites are nonzero, a noncollinear triple is affinely independent. In a collinear triple the two exterior charges must share a sign, with magnitudes $A,B$ and an opposite charge of magnitude $A+B$ between them. The endpoint equations require $(A+B)f(a)=Bf(a+b)$ and $(A+B)f(b)=Af(a+b)$, contradicting strict subadditivity of $f$. Sitewise neutrality conversely cancels all received rows, so it completely describes the degenerate neutral four-member statics.

## Delayed stability of the two equilibria

For a stationary hit at distance $d$, define $H=q_iq_jG(d)[I-3rr^T/(1+d^2)]$ and $W=q_iq_jG(d)rr^T/d$. The full Cartesian characteristic equation is

$$
\lambda^2 h_i=\sum_{j\ne i}\left[H_{ij}h_i+e^{-\lambda d_{ij}}(-H_{ij}+\lambda W_{ij})h_j\right].
$$

The regular triangle's planar sign symmetry splits its perturbations into one radial and one azimuthal scalar, two uniform vertical amplitudes, a vertical dipole with two copies, and a planar dipole with two copies of a three-amplitude block. In the latter block use representative ring displacements $a\cos\phi\,e_r+b\sin\phi\,e_\phi$ and a center displacement along the horizontal $x$-axis. Rotating these gives the second copy. For the tetrahedron choose vertices $(\pm1,\pm1,\pm1)/\sqrt3$ with an even number of minus signs. Every displacement of the four vertices has the form of a common translation plus a linear deformation. The scalar trace, three antisymmetric rotations and two traceless diagonal components decouple. For each Cartesian axis there is one three-amplitude block spanning ring translation, center translation and complementary symmetric shear. These subspaces span every Cartesian degree of freedom. The group action permutes or rotates equivalent copies.

The interval calculator projects the Cartesian matrices directly onto these bases. At $\lambda=0$ the only reported zeros are translations and rotations. Replacing one column by the symmetry vector and dividing it by $\lambda$ removes it exactly, using $(e^{-d\lambda}-1)/\lambda=-d\int_0^1e^{-sd\lambda}\,ds$. The deflated determinant is enclosed away from zero along the boundary of $[0,6]\times[-6,6]i$. The interval image of each certified edge subdivision belongs to a single open half-plane, giving its integer winding by adjacent half-plane transitions. For $\Re\lambda\ge0$ the full system implies $|\lambda|^2\le16+1.56|\lambda|$ from $\|H\|\le2$, $\|W\|<0.39$, and at most four partner hits. All nonnegative-real-part roots therefore fall in the enumerated rectangle. The deflated determinants also exclude further zeros on the imaginary axis. [Interval spectrum and controls](../../../../../scripts/braid-program/smooth_surface_flight_20261123/quartet_static.py)

| Triangle-plus-center subspace | Copies | Positive-real-part roots per copy | Simple zero per copy |
|---|---:|---:|---:|
| Radial | 1 | 2 | 0 |
| Azimuthal | 1 | 0 | 1 |
| Uniform vertical | 1 | 2 | 1 |
| Vertical dipole | 2 | 0 | 1 |
| Planar dipole | 2 | 3 | 1 |

The triangle has ten real growing dimensions and six Euclidean neutral dimensions. In particular its radial breathing has a conjugate exponent pair $0.1190892\pm0.4610110i$ and relative vertical motion has $0.1403633\pm0.9326669i$, each within $2\times10^{-6}$ per complex component. Triangle receipt (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/quartet-static-spectrum.json`)

| Tetrahedron-plus-center subspace | Copies | Positive-real-part roots per copy | Simple zero per copy |
|---|---:|---:|---:|
| Radial | 1 | 2 | 0 |
| Rotation | 3 | 0 | 1 |
| Traceless diagonal strain | 2 | 2 | 0 |
| Translation and shear | 3 | 3 | 1 |

The tetrahedron has fifteen real growing dimensions and six Euclidean neutral dimensions. Its symmetric radial exponent pair is $0.04437692\pm0.04324299i$ within $2\times10^{-6}$ per component. The subwake, positive-gap delayed initial-value problem is smooth on compatible histories near each equilibrium, so either radial growing pair already implies nonlinear instability. Tetrahedron receipt (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/tetrahedron-static-spectrum.json`)

A distinct stationary quartet outside the equilateral family, or a five-member static with affine dimension three outside the tetrahedral family, would contradict the classification. The algebraic tests isolate the scalar elimination at which a candidate must depart from the assumptions. Time-dependent configurations and histories with superwake motion use different hypotheses.
