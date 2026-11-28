# Symmetry-breaking perturbations of freely shrinking checkerboard blocks

The [finite block reduction](smooth-short-range-lattices-2026-11-24.md) gives a small square with infinitely many shrinking crossings, and a small cube with monotone side $a(t)\sim L t^{-1/3}$, $L=[(3\sqrt2-2\sqrt3)/(45/2)]^{1/3}$. This note tests their full spatial variational equations. The selected composition is `smooth-short-range/v1` at unit coupling, wake speed and reception length. The reference is a true time-dependent solution in each case. All paths remain strictly subwake on the reference histories.

## Square

**Derived linear instability.** Label the four planar vertices by $\sigma\in\{\pm1\}^2$ and use an out-of-plane displacement $u_\sigma^z=p_\sigma b(t)$. Neither chord length nor reception Jacobian varies to first order on a nonzero planar chord: the reference normal and velocity are planar. Distinct source labels differ in $k$ signs. With the exact ages $R_k(t)$ and denominators $J_k(t)$ of the unperturbed square, the closed variational equation is
$$
 b''=\sum_{k=1}^2\binom2k\frac{(-1)^k b(t)-b(t-R_k)}{(1+R_k^2)^{3/2}J_k}.
$$
At an isolated common crossing the first variation is obtained by integrating the equations. The uniform subwake margin gives Lipschitz dependence of the row on bounded-acceleration histories, including zero chord by continuous extension of the spatial row. Thus difference quotients are bounded on compact time intervals and converge away from the isolated crossings, where their values are immaterial to the integral equation. Commutation with a reflection in the original plane keeps all first-order in-plane coordinates zero.

Let $A$ denote the amplitude scale of a lobe. The bounds from the nonlinear reduction are $|a|=O(A)$, $|a'|=O(A^2)$ and duration $O(A^{-1})$, with $A$ contracting asymptotically by $\sqrt q<1$. Taylor expansion in the short delay gives
$$
 b''+4b=D|a| b'+O(A^2)E,\qquad D=2+\sqrt2,\quad E=\sqrt{4b^2+b'^2}.
$$
For this estimate one can start with $b=1,b'=0$ on the prepared past. All recent phase norms stay within a factor two of the current norm if the initial side is sufficiently small. Indeed, the exact linear row gives $|(b,b')'|\le C\sup_{[t-r,t]}|(b,b')|$ for a common maximum delay $r=O(a_0)$. Starting from the constant history, at a first prospective violation on $[t-2r,t]$, logarithmic phase-norm variation across this window is at most $4Cr$ using the pre-exit bound, strictly below $\log2$. The phase norm cannot hit zero on that cone. This bounds the Taylor remainders by the stated current norm, also across a transition between lobes (neighboring small lobe scales are uniformly comparable).

Write $G=bb'/E^2$. The optical equation yields $G'=(b'^2-4b^2)/E^2+O(A)$. Therefore
$$
 (\log E)'=\frac D2|a|+\frac D2 |a|G'+O(A^2).
$$
The $O(A^2)$ errors integrate absolutely across the geometrically shrinking lobes. Integration by parts of $|a|G'$ also has an integrable remainder because $G$ is bounded and $a$ has finite total variation. It follows that $\log E-(D/2)\int_0^t |a|\,ds$ has a finite limit.

For the limiting scaled lobe, $u=Y'/Y^2$ gives $\int Y\,d\tau=\int_{-\infty}^\infty du/(2u^2+\eta u+3)=2\pi/\sqrt{24-\eta^2}$, where $\eta=2\sqrt2-1$. The exact integrals per lobe tend to this constant by the uniform lobe limit. Correspondingly the logarithm of the elapsed time divided by the lobe count tends to $-(1/2)\log q=\pi\eta/(2\sqrt{24-\eta^2})$. The phase envelope obeys
$$
 E(t)=t^{\,2(2+\sqrt2)/(2\sqrt2-1)+o(1)}.
$$
The instantaneous displacement oscillates. The growing quantity is the position-velocity norm of a vertical perturbation of the true shrinking square.

## Cube

**Derived linear instability.** In the signed symmetry representation polarized along axis one take
$$
 u_\sigma=(p_\sigma b,\,\sigma_3 c,\,\sigma_2 c).
$$
Reflections in the three coordinate axes and interchange of axes two and three preserve this subspace of the full variation. At the positive corner, for a nonempty flipped coordinate set with incidence vector $m\in\{0,1\}^3$, put $k=|m|^2$, $e_j=1-2m_j$, $p=(-1)^k$, $n=m/\sqrt k$. The receiving variation has embedding $T(b,c)=(b,c,c)$, and the emitting variation has embedding $pQ(b,c)=p(b,e_1e_2c,e_1e_3c)$. Below retain components one and two after summing; the third equals the second.

The moving cube has $a'=O(a^4)$ and $a''=O(a^5)$. Each actual chord differs from $am$ by $O(a^5)$, its age from $a\sqrt{k}$ by $O(a^5)$ and its denominator from one by $O(a^4)$. For a general row with source velocity $v_s$, acceleration $A_s$, displacement $d$, radius $R$, normal $n$, write $w=u_i-u_j(s)$. Exact first variation gives
$$
 \delta s=-n\cdot w/J,\quad \delta d=w-v_s\delta s,\quad
 \delta n=(I-nn^T)\delta d/R,\quad
 \delta J^{-1}=J^{-2}[v_s\cdot\delta n+n\cdot(u'_j(s)+A_s\delta s)].
$$
Hence the nondelayed position coefficients to frozen order $a^2$ are $M_0+a^2M_2$, and the leading velocity coefficient is $aD$, with
$$
 M_0=\sum_m(pT-Q)=\begin{pmatrix}-8&0\\0&0\end{pmatrix},\quad
 M_2=\sum_m[-3kI/2-3mm^T](pT-Q)=\begin{pmatrix}30&12\\6&0\end{pmatrix},\quad
 D=\sum_m\sqrt k(I+nn^T)Q.
$$
In particular $D_{11}=\frac43(3+3\sqrt2+\sqrt3)=11.9662553\ldots$, $D_{12}=2(1/\sqrt2+1/\sqrt3)$, $D_{21}=D_{12}/2$ and $D_{22}=-1.2345690\ldots<0$. The definitions by seven finite summands fix each coefficient without fitted response parameters.

Here are remainder details for the growing solution, needed because the $c$ direction has zero frequency at side zero. On a short recent window write $U=(b,c)$ and let $H_b=\sqrt{8b^2+b'^2}$. Freezing the exact row above gives errors bounded by $C[a^4\sup|U|+a^5\sup|U'|]$. Taylor expansion of the delayed displacements and velocities gives an additional $C[a^2\sup|U''|+a^3\sup|U'|]$, with static Taylor error $C a^4|U|$. A bound before the acceleration expansion is $|U''|\le C(\sup|b|+a^2\sup|c|+a\sup|U'|)$ using the two leading static coefficients and $|U(t)-U(t-R)|\le R\sup|U'|$. All suprema involve at most a fixed finite number of consecutive windows of size $O(a)$, on which the side is comparable to its current value.

Put $w=c'-aD_{21}b$ and let $H=H_b\exp[-(D_{11}/2)a b b'/H_b^2]$. Start with $b=1$ and $b'=c=c'=0$ on the held past. On a prospective forward cone $|c|\le M H$, $|w|\le M' aH$, with $H$ nondecreasing so far, the recent bounds give $\sup|U''|\le(C_0+O_{M,M'}(a))H$. Here and below $C_0$ can be chosen independently of the cone constants. The same estimate applies at startup using the held prehistory. The $b$ equation then gives
$$
 b''+8b=aD_{11}b'+O_{M,M'}(a^2 H),\qquad
 (\log H)'=(D_{11}/2)a+O_{M,M'}(a^2).
$$
The second identity follows by differentiating the displayed phase correction exactly as for the square, with $a'=O(a^4)$. Since $(M_2)_{22}=0$, the $c$ equation gives
$$
 |w'-aD_{22}w|\le[C_0+O_{M,M'}(a)]a^2 H .
$$
In this last estimate the only static term of order $a^2$ is $6a^2 b$; the delay acceleration remainder's leading bound also involves only $H$. Choose $g=D_{11}/4$, first take $M'$ large compared to $D_{21}$ and $C_0/(g-D_{22})$, then take $M$ large compared to $(M'+2D_{21})/g$. For sufficiently small held $a_0$ one has $(\log H)'>ga$, and at an upper boundary $|w|=M'aH$ the derivative of $|w|-M'aH$ is strictly negative because $|a'|=O(a^4)$. At $|c|=M H$ use $|c'|\le(M'+2D_{21})a H$. Thus no first exit is possible. The strict growth bound also closes the nondecreasing-$H$ condition, and $H_b>0$ persists throughout.

Consequently
$$
 \log H_b(t)\sim \tfrac12 D_{11}\int_0^t a(s)\,ds\sim\tfrac34 D_{11} L t^{2/3}.
$$
The cube has an unbounded spatial dipole variation even while the exact signed side decreases monotonically. This variational statement controls the early amplification of sufficiently small disturbances on finite intervals.

## Independent checks and nonlinear qualification

The [variational instrument](../../../../../scripts/lattice-research/smooth-block-transverse-variation.cpp) solves the exact moving-chord variation along the symmetric reference. Its analytic starting control was $b''=-4(1+a^2)^{-3/2}$ for a transverse square deformation on a held square. The separately authored [Cartesian root integrator](../../../../../scripts/lattice-research/smooth-finite-lattice-trajectory.cpp) evolved positively and negatively perturbed block histories with fixed perturbations $10^{-6}$ and $10^{-7}$. Over $0\le t\le10$, step $1/256$, initial side $0.1$, the maximum central-difference discrepancy relative to the maximum dipole displacement in the variational trace was $2.1\times10^{-11}$ for the square and $1.9\times10^{-8}$ for the cube at the smaller perturbation. The cube discrepancy was about 100 times larger at $10^{-6}$ as expected for a central difference. On $600\le t\le1200$ the measured square ratio $\Delta\log H_b/\int|a|$ was $1.7068$–$1.7069$, against the asymptotic $1.7071068$. The measured cube ratio was $5.86$–$5.88$, against the asymptotic $5.98313$. These are linear trajectories and can acquire large norms without representing finite-amplitude motion.

**Derived loss of uniform nonlinear stability over late preparation epochs.** At an arbitrarily late epoch the reference square or cube is arbitrarily close to a stationary coincident cluster in position and velocity. Over one time unit of prepared history, smoothly bring each chosen opposite-polarity pair onto a common affine path and give distinct pairs distinct arbitrarily small velocities. Keep these matched pair paths for a further unit before release. The interpolation can differ by arbitrarily little in position and velocity from the late reference because both its side and rate tend to zero. Earlier prepared positions stay in a fixed small ball, so their old emissions have overtaken every receiver by release, and continue to do so because the proposed future velocities are strictly subwake. Later sources in each coincident opposite pair cancel exactly at other receivers, and co-moving partners never receive a strictly past signal from their own common subwake line. The resulting freely moving doublets separate linearly forever. This disproves uniform nonlinear stability over arbitrary late restart times even under small histories. A claim of Lyapunov instability for every perturbation neighborhood of one fixed original release is stronger and is not proved by that restart construction.
