# Periodic free motion on reflected meridians

**Derived with interval computation.** The selected weakened sharp-root equation admits nonrigid periodic assemblies whose motion occupies three laboratory dimensions. Every member traces a smooth, closed, star-shaped section in a fixed meridian plane. An explicit smooth torus can be drawn through all the sections of each assembly. The surfaces so constructed depend on the solution. Separate interval tests exclude every sphere, ellipsoid and standard circular ring torus, in any position and orientation, as an exact common surface for these histories. The periodic motions have a growing Floquet mode even within their meridian planes.

The numerical scenario selects $c_f=K=\ell=1$ and gives the following acceleration per strictly past simple reception, with $r=X_i(t)-X_j(t-d)$, $d=|r|$, $n=r/d$, $v_j=X_j'(t-d)$, $D=1-n\cdot v_j$ and polarities $q_i=\pm1$.

$$
A_{ij}=\frac{q_iq_j r}{(1+d^2)^{3/2}D}.
$$

The whole history remains uniformly subwake and strictly separated. Every distinct ordered pair has exactly one positive age. A self-history has none. The model includes no added normal, tangential or shape acceleration.

## Symmetry and acceleration equation

Let $m=6$ or 8 and $\epsilon=\pm1$. Set $e_j=(\cos(2\pi j/m),\sin(2\pi j/m),0)$, $j=0,\ldots,m-1$, $s=0,1$. For a $2\pi$-periodic two-component profile $x=(u,z)$ and angular frequency $\omega$, write

$$
X_{j,s}(t)=e_j u(\omega t+\pi s)+(-1)^j e_z z(\omega t+\pi s),
\qquad q_{j,s}=\epsilon^j(-1)^s.
$$

Rotation by $2\pi/m$ together with vertical reflection advances $j$. The half-period translation advances $s$. Under each such transformation the charges either all preserve sign or all reverse, so every pair product is invariant. Reflection about the representative meridian interchanges $j$ and $-j$ and cancels all azimuthal acceleration there. The complete Cartesian system therefore follows from the radial and vertical equations for $(0,0)$. The finite numerical release instrument independently evaluated every Cartesian member. [All-member check and free releases](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_free.py)

With $S=\theta+\pi s-\omega d$, write $U=E_j x'(S)$, $V=E_j x''(S)$ for the embedded source derivatives, $v=\omega U$, $a=\omega^2V$, $\nu=n\cdot v$ and $p=v-\nu n$. Let $L=1/D$, $g=q_iq_j(1+d^2)^{-3/2}$ and $\alpha=3d^2/(1+d^2)$. The two Cartesian derivative matrices are

$$
H=g\left[(I-\alpha nn^T)L+
\big((v-\alpha\nu n)n^T+np^T\big)L^2+
nn^T(|p|^2-d n\cdot a)L^3\right],
\qquad W=gd nn^TL^2.
$$

For a profile variation $h$ and frequency variation $\eta$, implicit differentiation of $d=|r|$ gives the per-hit variation

$$
\delta A=H[h_i-E_jh(S)+dU\eta]+W[\omega E_jh'(S)+(U-\omega dV)\eta].
$$

This form retains the change of both retarded position and retarded velocity. The normalized residual is the representative's $x''-\sum_j A_{ij}/\omega^2$ plus a phase gauge setting the first sine coefficient of $u$ to zero. Positive first cosine amplitude fixes the remaining orientation of time translation.

## Validated linear inverse and defect

Use normalized $L^2$ over phase and the Hilbert norm $\|(h,\eta)\|^2=|\eta|^2+|\bar h|^2+\|h''\|_2^2$. The isometric Fourier coordinates are $g_0=\bar h$ and $g_k=-k^2h_k$ otherwise. Cauchy–Schwarz gives $\|h\|_\infty,\|h'\|_\infty<2\|(h,\eta)\|$. On real waveforms the source-phase map is an orientation-preserving circle diffeomorphism with derivative between $(1-q)/(1+q)$ and its reciprocal for maximum physical speed $q<1$. Composition in $L^2$ thus costs at most $c=\sqrt{(1+q)/(1-q)}$.

An Arb calculation encloses all simple ages. A double root proposal receives interval Newton recentering and a rigorous real enclosure of radius $|d_0-|r(d_0)||/(1-q)$. The physical first-variation matrices and residual are then calculated with outward-rounded arithmetic at each phase. Independent static distance-two geometry supplies closed-form tests for the radial and transverse derivatives. A single signed Fourier mode checks the DFT orientation. These controls passed before the waveforms were evaluated. [Interval instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_certificate.py)

The finite phase grid certifies continuous Fourier coefficients as follows. For $|\Im\theta|\le\sigma$, enclose the continuation of each real root $d_0$ in $|d-d_0|\le5U_b\sigma$, where $U_b$ bounds $|x'|$ in $|\Im\theta|\le\beta=0.06$. The enclosed source phase stays in the latter strip since $\sigma(1+5\omega U_b)<\beta$. The chord displacement is at most $U_b\sigma(2+5\omega U_b)<0.16d_0$, with the lower bound on $d_0$ extended between nodes using $|d'|\le2\|x'\|_\infty/(1-q)$. The positive square root $\sqrt{r\cdot r}$ continues holomorphically in this disk and $\|r/\sqrt{r\cdot r}\|<1.44$. The complex fixed-point map carries the disk into itself and has derivative norm bounded by $1.44\omega U_b<1$. These estimates give a common strip sup bound $M$ on the residual and every projected derivative column. Each true Fourier coefficient of order $|k|<Q/2$ differs from the grid DFT by at most $2M e^{-\sigma Q/2}/(1-e^{-\sigma Q})$. The sum of squared true coefficients on $|k|\ge Q/2$ is bounded by $2M^2e^{-\sigma Q}/(1-e^{-2\sigma})$.

Let $P$ retain $|k|\le K$ and the scalar frequency or gauge, and let $Q_h=I-P$. For $J=DF(x_0,\omega_0)$, enclose $B=(PJP)^{-1}$ using a complex matrix that preserves real Fourier profiles. Write $b\ge\|B\|$, $e_1\ge\|Q_hJPB\|$. The computation encloses the latter product directly through the next 100 frequencies on either side. It bounds the rest by the measured squared Fourier tail plus the analytical alias and omitted-tail estimates. Put

$$
t=(2m-1)\left[\frac{H_*(1+c)}{\omega^2(K+1)^2}+\frac{W_*c}{\omega(K+1)}\right],
$$

where $H_*,W_*$ bound the real operator norms of the per-hit matrices. These bounds follow directly from the displayed formulas using $d(1+d^2)^{-3/2}<0.39$. Both $\|PJQ_h\|$ and $\|Q_hJQ_h-I\|$ are at most $t$. The high Schur complement differs from the identity by at most $t(1+e_1)<1$. If $F_0=F(x_0,\omega_0)$, the resulting estimates are

$$
\|J^{-1}\|\le b+\frac{(1+bt)(1+e_1)}{1-t(1+e_1)},\qquad
\|J^{-1}F_0\|\le\|BPF_0\|+\frac{(1+bt)(\|Q_hF_0\|+e_1\|PF_0\|)}{1-t(1+e_1)}.
$$

## Nonlinear existence and all-phase regularity

On a trial radius $r$ in this Hilbert norm write $U_0,V_0,T_0$ for the sup bounds on the first through third derivatives of the reference profile, $d_*$ for an upper bound on the chord length, and $\omega_*$ for the upper frequency. The following quantities bound changes per unit radius:

$$
a_d=\frac{4+d_*U_0}{1-q},\quad
a_S=d_*+\omega_*a_d,\quad
a_r=4+U_0a_S,\quad
a_n=2a_r/d_{\min}.
$$

The first inequality follows from contraction of the delay equation. The last uses the reference minimum age and $|u/|u|-v/|v||\le2|u-v|/|v|$. The speed difference is bounded in sup norm by $[U_0+2r+\omega_*(2+V_0a_S)]r$. The physical source-acceleration difference in $L^2$ is at most $[\omega_*^2(c+T_0a_S)+2\omega_*V_0]r$. This distinction matters because the arbitrary $H^2$ perturbation supplies only $L^2$ control on its second derivative.

Expanding the displayed expressions for $H,W$ bounds $\|H-H_0\|_2$ and $\|W-W_0\|_\infty$. The resulting products use the sup bound on the variation of position and the $L^2$ bound on the variation of acceleration. For the unit test function in $DF$, the required translated-derivative estimate is $\|h'(S)-h'(S_0)\|_2\le c\|S-S_0\|_\infty\|h''\|_2$. It follows by integrating along convex interpolations of the two phase maps, each with the same lower derivative bound. These estimates give $\|DF-J\|\le L_F r$ on the ball. The [nonlinear majorant](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_nonlinear.py) tabulates every product and both frequency-prefactor derivatives. The fixed map $z\mapsto z-J^{-1}F(z)$ contracts by $\kappa=\|J^{-1}\|L_F r<1$ and carries the ball into itself when $\|J^{-1}F_0\|+\kappa r<r$. The real symmetry is invariant under this map. The unique real solution is smooth by successive differentiation of the original acceleration and the separated simple-root equation.

## Instability of the exact histories

Write the Floquet perturbation as $e^{\lambda t}p(\omega t)$ with the same reflected meridian embeddings. In the validated spatial sector every meridian uses the same sign and the second sheet has the shifted periodic coefficient $p(\theta+\pi)$. The trial perturbation is free to change the orbital amplitude. At the source the factor $e^{-\lambda d}$ multiplies its profile, while its velocity includes both $\lambda p$ and $\omega p'$. The characteristic operator has terms $(\lambda+\omega\partial_\theta)^2p/\omega^2$ and the above delayed first variations, including the arrival-time change represented by $H$.

For each positive real candidate bracket, the same Fourier projections enclose the real finite determinant's sign at both endpoints. Uniformly throughout the bracket the high-high block differs from the identity by less than one. The endpoint high/low coupling is then switched continuously on, with invertibility certified by the same Schur estimates. Consequently the sign of the finite Schur complement at each endpoint equals the recorded finite determinant sign. The interval code separately bounds the change in the true-wave characteristic operator from the represented wave across the entire bracket. At each endpoint, its product with the endpoint inverse bound is less than one and the high block also stays invertible throughout that homotopy. Thus the signs carry over to the true wave. The two signs differ, so the continuous real Schur determinant vanishes somewhere inside the positive bracket. Each true orbit has an exponentially growing Cartesian perturbation. The zero exponent associated with time shift lies outside every bracket. Positive minimum ages and uniform simplicity give the differentiable eventually smoothing time map on consistent histories, so the same return-map instability argument used for the standing linear breather implies nonlinear orbital instability. [Characteristic certificate](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_instability.py) [Return-map argument](smooth-standing-five-member-breather-2026-11-23.md)

## Exactly which fixed surfaces contain the trajectories?

Let $c=(\bar u,\bar z)$ be the represented profile's center. Across the certified ball the angular derivative numerator $\det(x-c,x')$ keeps one sign. An interval phase grid and the derivative bound $|\partial_\theta\det(x-c,x')|\le\|x-c\|_\infty\|x''\|_\infty$ for the represented polynomial enclose this expression on all real phases. The error on the exact profile uses its $C^1$ enclosure. The least singular value of the ellipse formed by the first cosine and sine vectors exceeds the sum of all higher position harmonics plus the exact-wave error. The winding around $c$ is therefore exactly $+1$ or $-1$. Combined with the sign of the angular derivative, the section is a smooth simple star-shaped loop with positive radial function $s(\psi)$. Its maximum radius about its own center is less than $\bar u$.

A single smooth embedded laboratory torus containing every path follows constructively. For azimuth $\phi$, set $b(\phi)=\cos(m\phi/2)$, take the meridian center $(\bar u,b(\phi)\bar z)$ and set its positive radial function to

$$
s_\phi(\psi)=\tfrac12[(1+b(\phi))s(\psi)+(1-b(\phi))s(-\psi)].
$$

The varying section remains at positive cylindrical radius. The map tracing its polar graphs around laboratory azimuth is an embedding, with the required section or its vertical reflection at each particle azimuth. The dynamics uses none of this construction.

There is also a precise exclusion for the catalogue geometries. If an ellipsoid in any position or orientation contained every member's path, average its quadratic equation over the assembly's spatial symmetry. Rotation by $4\pi/m$ has order at least three and vertical reflection composed with rotation kills the vertical linear term. The averaged positive quadratic part is $a u^2+b z^2$ with $a,b>0$. Three enclosed profile phases violate the necessary collinearity of $(u^2,z^2)$. For a translated or tilted circular ring torus, the defining quartic has leading term $|X|^4$ and a cubic term proportional to $|X|^2 c\cdot X$. The cubic vanishes under the group average, and the remaining lower terms are a constant plus $a u^2+b z^2$. Four enclosed phases violate the necessary affine dependence of $(u^2,z^2,(u^2+z^2)^2)$. These tests exclude all choices of the centers and axes. Separate interval bounds enclose the maximum all-time thickness of a band about each explicitly fitted ring torus. [Geometry instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_geometry.py)


## Numerical enclosures and reproduction

The radius is in the normalized Hilbert norm above. A position or phase-velocity error is less than twice that radius. The bracket is for a genuine growing meridian mode of the full delayed equation.

| Family | Members | $\omega$ | Certificate radius | Contraction at most | Real growth bracket | Maximum fitted ring-torus error, tube percent |
|---|---:|---:|---:|---:|---|---|
| [3](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_waveform_3.json) | 12 | 1.4509414853 | 1e-26 | 5.07e-16 | (.012, .018) | 0.37775 |
| [4](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_waveform_4.json) | 12 | 1.4596873333 | 2e-18 | 4.77e-07 | (.009, .014) | 0.18787 |
| [13](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_waveform_13.json) | 16 | 1.2408046042 | 1e-12 | 0.000523 | (.05, .07) | 6.2534 |
| [14](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_waveform_14.json) | 16 | 1.3854294755 | 3e-12 | 0.00585 | (.035, .05) | 1.9895 |
| [15](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_waveform_15.json) | 16 | 1.4430546886 | 2e-21 | 1.47e-10 | (.0165, .024) | Fitted major radius below tube radius |
| [19](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_waveform_19.json) | 16 | 1.4679638595 | 2e-21 | 6.8e-09 | (.0044, .0061) | 0.031597 |

The six durable waveform files give all reference Fourier coefficients and frequencies. Run the linked certificate with those files and the following $(K,Q,\sigma)$ choices in the table order, namely $(28,8192,0.028)$, $(32,8192,0.022)$, $(24,4096,0.035)$, $(32,8192,0.023)$, $(32,8192,0.025)$ and $(36,12288,0.016)$. Precision was 128 bits except for family 19, which used 256 bits. The latter initially gave insufficient interval precision on one grid. The reported certificate uses a second age recentering. The preceding low-precision output alone does not pass the nonlinear existence test. The geometry instrument used 16,384 phases with intersample and true-wave bounds. Repeating the determinant signs, Schur bounds and self-map inequalities provides a direct falsifier for these certificates. [High-precision waveform proposal](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_polish.py) Family 19 existence (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/meridian-refined2-cert19.json`) Family 19 nonlinear bound (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/meridian-nonlinear19.json`) Family 19 stability (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/meridian-growing19.json`) Family 19 geometry (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/meridian-geometry19.json`)

## Growing perturbations cross each solution-defined torus

The meridian plane cuts the constructed torus in the actual profile. At each occupied azimuth its other surface tangent points along azimuth because $b'(2\pi j/m)=0$. A perturbation in the meridian plane therefore has normal displacement magnitude $|\det(x',p)|/|x'|$. This observable distinguishes motion off the torus from changes of phase or speed along its meridians.

A second infinite-dimensional interval Newton calculation solves $(T(\lambda)p, g_{a,k}-1)=0$ for the Floquet eigenfunction and exponent together. Here $T$ is the full characteristic operator restricted to the meridian representation, and one registered acceleration-coordinate Fourier coefficient fixes the complex scale of $p$. The added derivative column is $T'(\lambda)p$. The continuous residual, this new column and all profile columns use the same verified complex-strip DFT and high-mode Schur construction. The interval for the true underlying orbit is included. The derivative of the characteristic operator and its second derivative in the exponent are bounded directly using $d^j(1+d^2)^{-3/2}\le(1,0.39,0.39,1)_j$ for $j=0,1,2,3$. A Cauchy estimate in a complex disk of radius $0.02$ bounds the derivative of the true-base operator difference. Once the normalized mode is enclosed, a separate interval evaluation gives the following normal displacements at one representative phase for each family. The orbit state used for families 13 and 14 was further refined. Its Hilbert distance from the first center is below $6.94\times10^{-14}$ and $2.01\times10^{-13}$ respectively, within the original uniqueness balls. [Mode proposal](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_mode_polish.py) [Augmented certificate and normal projection](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_eigenfunction.py)

| Family | Growing exponent, real part | Bound on exponent and mode error | Absolute normal displacement exceeds | Witness phase divided by $2\pi$ |
|---|---:|---:|---:|---:|
| 3 | 0.01545386409 | 1.1e-15 | 0.6102 | 111/128 |
| 4 | 0.01153897888 | 1.8e-08 | 0.4389 | 33/128 |
| 13 | 0.06026180129 | 5.24e-13 | 0.9022 | 74/128 |
| 14 | 0.04179484399 | 1.29e-09 | 0.6709 | 25/128 |
| 15 | 0.01978937121 | 5.95e-12 | 0.9193 | 110/128 |
| 19 | 0.00519897959 | 2.53e-09 | 0.3587 | 24/128 |

The result gives a real growing perturbation with nonzero normal displacement by taking a suitable real part of the complex mode. The unstable local manifold of the return map contains states displaced normally at the witness phase. Following such a state backward on that manifold gives arbitrarily small initial perturbations that grow through the fixed torus. This conclusion applies separately to each of the six periodic assemblies. Sharpest near-torus case (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/meridian-true-mode-19.json`)
