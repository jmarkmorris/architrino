# Free surface motion at larger populations and with traveling phases

The selected variation uses every strictly past sharp root, with normalized wake speed, coefficient and weakening length equal to one. A simple arrival of age $d$ contributes $q_iq_j(\mathbf X_i-\mathbf X_j^{\rm em})/[(1+d^2)^{3/2}J]$, where $J=1-\mathbf n\cdot\mathbf v_j^{\rm em}$ for the uniformly subwake cases here. Every post-release acceleration below is the complete Cartesian row. The catalogue-surface preparations use a prescribed history only before release.

## Two larger periodic assemblies

Continuing the [six reflected-meridian solutions](smooth-meridian-periodic-assemblies-2026-11-23.md) through 264 starts in 22 azimuthal-population and polarity patterns yielded 20 coarse proper-torus candidates. Sixteen passed the degree-64 continuation and interior checks. All sixteen had a positive real exponent in two finite Fourier truncations. The all-harmonics existence and geometry proofs for the six smaller orbits extend to two larger ones. The two exact solutions have 32 and 48 members. Each site has one opposite pair, half a phase apart. Adjacent site heights are reflected, and the sites have a common cyclic polarity orientation. [Population continuation](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_population.py) [Free releases and finite spectra](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_population_stability.py)

| Quantity | 32 members | 48 members |
| --- | ---: | ---: |
| Frequency | 1.4075485991 | 1.4114825467 |
| First radial harmonic $A$ | 0.00074926007 | 0.00092072187 |
| Certified minimum arrival age | 0.00046416744 | 0.00035574648 |
| Certified physical speed upper bound | 0.001181 | 0.001347 |
| Bound on inverse of phase-fixed full derivative | $6.088\times10^8$ | $1.113\times10^9$ |
| Validated Hilbert radius | $10^{-26}$ | $10^{-24}$ |
| Contraction upper bound | $8.85\times10^{-11}$ | $3.29\times10^{-8}$ |
| Fitted standard torus major/tube radii | 9.2723941 / 5.8434401 | 15.6453207 / 10.2636362 |
| Enclosed all-time **maximum** tube miss, percent of tube radius | (0.0040016%, 0.0040044%) | (0.0017371%, 0.0017390%) |
| Generic release at $10^{-5}A$, first 1% tube miss, mesh $P/160$ | 216.40911 periods | 191.60516 periods |
| Same direction and threshold, mesh $P/320$ | 216.41072 periods | 191.60751 periods |

The four-phase affine determinants exclude every exact standard ring torus, sphere and ellipsoid in any pose for both exact orbits. Their closed star-shaped meridian sections define a smooth torus that does contain them. The 32- and 48-member solutions have rigorously positive real Floquet exponents in $(0.00057,0.00081)$ and $(0.00067,0.00093)$ respectively by opposite interval determinant signs, high-harmonic invertibility and transfer to each true orbit. A third 36-member fit was released at the same two resolutions and reached the one-percent band at 152.17469 and 152.17496 periods. Its periodic existence was not verified here. [32-member waveform](../../../../../scripts/braid-program/smooth_surface_flight_20261123/population_32_waveform.json) [48-member waveform](../../../../../scripts/braid-program/smooth_surface_flight_20261123/population_48_waveform.json) [Existence and geometry instruments](smooth-meridian-periodic-assemblies-2026-11-23.md)

The release histories in the table and figure start directly from the durable validated centers. Terms beyond harmonics 79 and 121 respectively contribute less than $7.3\times10^{-18}$ in summed position, velocity and acceleration amplitudes before binary64 rounding. Preparations from the earlier degree-64 discovery fits, which differ mainly in absolute site position by at most $3.47\times10^{-8}$ and $4.91\times10^{-8}$, independently give the same times to 0.002 period. For 48 members the finer run reaches 191.63206 periods with a second direction and 216.61647 after reducing the original amplitude tenfold.

The selected tube band is wide on the local scale of the pairs. For example, the 32-member perturbed history first exceeds its initial sampled orbit-envelope by $0.01A$, $0.1A$, $A$ and $5A$ after approximately 164.75, 185.25, 203.62 and 212.09 periods. These crossing times use forty archived samples per period. The one-percent tube-band test uses every accepted endpoint and gives about 216.41 periods. Two other perturbation directions give 223.27 and 242.42 periods. Reducing its amplitude tenfold in the original direction gives 243.81 periods. The perturbation is a mean-zero three-dimensional displacement mode in the prehistory with velocity and position made mutually compatible. [Trajectory and departure figure](../../../../../content/assets/images/codex-generated/smooth-reception-32-member-torus-release.png)

## How other sites maintain a periodic pair

For a designated opposite pair, write $B_i$ for acceleration received by member $i$ from the other sites. Let $w=v_1-v_2$, $f(d)=d/(1+d^2)^{3/2}$, $U(d)=1-(1+d^2)^{-1/2}$, $s_i=t-d_i$, $g_i=f(d_i)n_i/J_i$, and $H=|w|^2/4+[U(d_1)+U(d_2)]/2$. Differentiating the delay equation gives the exact identity

$$
H'=\tfrac12 w\cdot(B_1-B_2)+\tfrac12\sum_{i=1}^2 g_i\cdot\int_{s_i}^t[-g_j(u)+B_j(u)]\,du,\qquad j=3-i.
$$

When all speeds are below $1/\sqrt2$, the integral terms involving only $-g_j$ are strictly positive at any separated pair of arrivals. Indeed the two oppositely oriented, causally linked chords have positive scalar product after reversing the earlier chord under that speed bound. A periodic pair must therefore receive strictly negative time-averaged combined contributions from other sites in these terms. This rules out interpreting its periodic confinement as the response of a private pair alone.

Measured values from 512 phase samples and four-node quadrature over each private delay interval are below. Doubling the phase count from 256 gives the same reported precision. These diagnostics resolve contributions to a derived identity. Their quadrature is independent of the Hilbert-space proof of the orbit.

| Members | Mean private-pair term | Mean instantaneous other-site term | Mean delayed other-site term |
| --- | ---: | ---: | ---: |
| 16, case 19 | $+8.79057\times10^{-7}$ | $-9.47427\times10^{-7}$ | $+6.83706\times10^{-8}$ |
| 32 | $+1.90063\times10^{-9}$ | $-1.88277\times10^{-9}$ | $-1.78629\times10^{-11}$ |
| 48 | $+2.87135\times10^{-9}$ | $-2.86029\times10^{-9}$ | $-1.10603\times10^{-11}$ |

The largest measured absolute net cycle mean among these rows is below $3\times10^{-20}$. [Work decomposition](../../../../../scripts/braid-program/smooth_surface_flight_20261123/paired_work.py)

## Traveling phases in all three coordinates

A further 384 starts across 96 families allowed independent local radial, azimuthal and vertical harmonics, shared spin and an azimuth-dependent phase. Forty-six distinct high-order fits survived the proximity and geometry filters. A separately authored bisection-root Cartesian instrument found a positive real mode for each in a pair of finite Fourier truncations. The held-out normalized acceleration residuals range from approximately $3\times10^{-14}$ to $7.3\times10^{-6}$. Their existence and instability claims remain numerical. Six freely perturbed continuations crossed the one-percent tube band at about 93–222 preparation periods. The 20-member traveling fit with the longest measured interval gave 221.88419, 221.67373 and 221.68033 periods on three meshes. The corresponding finer-mesh crossing for a tenfold smaller perturbation was 250.79642 periods. [Three-coordinate search](../../../../../scripts/braid-program/smooth_surface_flight_20261123/twisted_meridian.py) [Independent variational instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/twisted_stability.py) [Free three-coordinate releases](../../../../../scripts/braid-program/smooth_surface_flight_20261123/twisted_release.py)

## Direct preparations on fixed catalogue surfaces

The prescribed-surface search independently varied two tangent directions, including traveling phase, shared spin and loop aspect. It screened 192 shape-and-symmetry families with four starts each, then continued up to degree seven. Every fit was tested against the free three-component required acceleration over every member. The best degree-seven held-out relative RMS errors were $9.26\times10^{-5}$ on a sphere, $7.55\times10^{-5}$ on an oblate spheroid and $8.27\times10^{-5}$ on a ring torus. These best histories approach the chosen lower local-amplitude bound $A=0.00035$. Their prescribed geometry is exact before release. These residuals provide no proof of an exact surface solution. [Surface fits](../../../../../scripts/braid-program/smooth_surface_flight_20261123/tangent_surface_branch.py)

An eight-member example has ring-torus radii $R=11.68762$, $r=0.663977R$, local displacement amplitude $A=0.00035001$, and four nearly horizontal pairs tracing small loops near the top of the torus. Each begins on the standard torus. After a mean-zero generic $10^{-5}A$ three-dimensional perturbation applied to the history, the first $0.01A$, $0.1A$, $A$ and $0.01r$ deviations occurred at 592.50, 1069.46, 1099.70 and 1105.61 preparation periods. Multiple positions and velocities were advanced by the independent Cartesian history integrator. The four actual projected relative angles completed 1104.4–1104.7 revolutions at the last threshold. Starting from the unperturbed prepared history gave the same coarse exit to 0.01 period. The planar control at fixed common height gave 885.95 periods before $0.01A$ and 1105.61 before $0.01r$. Removing the other three pairs from the original preparation gave 535.52 and 551.67 periods respectively. These controls identify two contributors to its long residence. Coupling roughly doubles the coarse duration and near-tangency suppresses motion normal to the tube. [Cartesian release and controls](../../../../../scripts/braid-program/smooth_surface_flight_20261123/tangent_surface_release.py)

The long-time integrator addresses its accepted cubic history using delay age relative to the current integration node. Subtracting neighboring large absolute timestamps previously lost fractional precision and stopped some runs near 200 periods. This correction is local to the research release executable. Static-arrival, moving-pair and full-vector independent release controls passed before the longer targets. The dense within-stage evaluation retains arrivals more recent than the last accepted mesh node. The prescribed-surface preparation uses analytic angle histories converted to Cartesian Fourier form, independently verifying both the initial Cartesian rows and off-grid sampled shape error. For an oblate surface the reported tolerance measures scaled ellipsoidal radius. For a standard torus it is the absolute discrepancy of meridional distance from its tube radius. [Research integration implementation](../../../../../scripts/braid-program/smooth_surface_flight_20261123/choreo_overlap.cpp) Local receipts and trajectories (local evidence at `.local-data/smooth-reception-flight-2026-11-23/surfaces/`)

## Distances traveled on the fitted tori

The members have fixed azimuth. Each traces one small loop around its own site in its meridian plane. The loop surrounds neither the central hole of the standard torus nor its tube center. The following bounds enclose arc length by differentiating the represented Fourier polynomial, applying periodic quadrature with a second-derivative error bound and transferring the exact orbit's uniform derivative enclosure. Coordinate and angular spans use all-phase derivative envelopes. [Arclength and excursion instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_excursion.py)

| Quantity for one complete period | 32 members | 48 members |
| --- | ---: | ---: |
| Actual arclength | 0.003514682–0.003514686 | 0.003921164–0.003921169 |
| Arclength / major circumference | 0.006033% | 0.003989% |
| Arclength / tube circumference | 0.009573% | 0.006081% |
| Peak-to-peak radial displacement | 0.00149850–0.00149915 | 0.00184143–0.00184217 |
| Peak-to-peak vertical displacement | 0.00075272–0.00075337 | 0.00049573–0.00049647 |
| Span of angle about the tube center | 0.00027559–0.00027571 radians | 0.00018252–0.00018260 radians |

For the 32-member solution an augmented interval solve further encloses the growing exponent at $0.000686332942932$ within $7.38\times10^{-13}$. Its normalized eigenfunction has a component strictly larger than 0.62663 in the normal direction of the orbit-defined torus at the registered phase. For the 48-member orbit the same augmented argument encloses $\lambda=0.000790529366662$ within $1.362\times10^{-10}$ and a normalized surface-normal displacement greater than 0.39760 at phase $36/128$. These certify departure normal to the constructed surfaces at linear order.

## Long residence and changing internal motion

A further 186 equal-amplitude eight-member preparations varied major radius over 31 values, local aspect and cyclic polarity near the top of a standard torus. Twelve selected preparations continued to 2,400 periods. Two of these reached the whole interval. Both subsequently left the one-percent tube band. At major radius 16.5, aspect parameter 0.72 and local amplitude 0.00035001, meshes $P/192$ and $P/384$ gave 2,591.04 and 2,591.02 preparation periods. The first deviations of 1% and 10% of the local amplitude occurred at 808.86 and 2,553.62 periods, respectively. The relative motion was already changing appreciably by period 34.65, when the same-time opposite-pair diagnostic $|v_+-v_-|^2/4+U(|X_+-X_-|)$ first varied by ten percent. This diagnostic measures local motion without relying on a fitted torus length. It uses the coeval separation and differs from the exact delayed $H$ in the work identity.

Another 216 preparations moved these local loops away from the top, including the inner and outer sides. The longest coarse-band residence among twelve selected long runs was 1,329.48 periods. It had major radius 14 and loop-center poloidal angle 1.3 radians. Its first $0.01A$ departure occurred after just 7.44 periods. These tolerance and pair-motion comparisons show why full geometry, local amplitude and elapsed paired revolutions must accompany any finite-band residence. [Fixed-amplitude scans and paired-motion diagnostic](../../../../../scripts/braid-program/smooth_surface_flight_20261123/ringtop_release.py)

## Planar traveling branches and their transverse instability

Starting from the long-lived nearly horizontal torus preparation produced another set of freely fitted periodic profiles in a rotating plane. The search varied eight site populations from three to sixteen, compatible charge patterns and traveling phases, with eight starts in each of 73 families. Degree-48 continuation gave 148 interior numerical fits and 135 geometrically distinct profiles after the stated parameter tolerances. The horizontal shape and spin are independent unknowns. An independent strictly subwake bisection-row test precedes the variational calculation. For ten profiles a real positive exponent was found directly in two Fourier truncations. Allowing complex exponents and all cyclic characters found an out-of-plane growing root in all 135. Each retained root was refined at degrees five and ten against the full exponential delay factors. These are measured stability indicators on the corresponding fits. None provided a candidate for stable planar residence. [Planar continuation](../../../../../scripts/braid-program/smooth_surface_flight_20261123/planar_traveling.py) [Transverse linearization](../../../../../scripts/braid-program/smooth_surface_flight_20261123/planar_normal.py) [Complex roots](../../../../../scripts/braid-program/smooth_surface_flight_20261123/planar_normal_complex.py)

The transverse equation has a reduced form because the base chords, velocities and accelerations all lie in one plane. A displacement normal to that plane changes neither an arrival age nor its Jacobian to first order. Thus
$$
\ddot z_i(t)=\sum_{j\ne i}\frac{q_iq_j}{J_{ij}(1+d_{ij}^2)^{3/2}}\,[z_i(t)-z_j(t-d_{ij})].
$$
This identity gives a separate analytic explanation for instability in the dilute limit.

### Dilute neutral polygon at zero pair amplitude

Fix $m\ge2$. Put a coincident opposite pair at each vertex of a regular polygon of radius $R$. Pointwise polarity cancellation makes this an exact stationary configuration. At a coincident opposite pair the strictly past partner row vanishes. Its first variation in $C^1$ history at this static state exists. The row has numerator equal to the coeval displacement plus $O(\|\delta X\|_{C^1}^2)$, its age is $O(\|\delta X\|_{C^1})$, and the Jacobian differs from one by $O(\|\delta X\|_{C^1})$. At exact coeval coincidence the linear numerator vanishes too. The derivative is therefore the continuous signed coeval difference. The separation remains positive between different sites.

Let $p_j$ be half the opposite members' normal difference at site $j$, multiplied by the polarity of the first member. The independent relative Fourier characters $l=0,\ldots,m-1$ then have exact normal characteristic equation
$$
D_l(z)=z^2+2+\sum_{j=1}^{m-1}2h_j\cos(2\pi lj/m)e^{-zd_j}=0,\qquad
d_j=2R\sin(\pi j/m),\quad h_j=(1+d_j^2)^{-3/2}.
$$
Site polarities disappear from this equation. At the particular 135 polygon radii from the numerical planar continuations, interval complex Newton tests enclose a positive-real-part root in at least one character at every radius. These are exact linear statements about the zero-amplitude configurations. [Interval characteristic roots](../../../../../scripts/braid-program/smooth_surface_flight_20261123/collapsed_planar_normal.py)

**Derived uniform dilute result.** For each fixed $m\ge2$, there is a radius beyond which every such regular polygon has an exponentially growing normal mode, including radii at which the leading delayed phase vanishes. Set $\omega=\sqrt2$, $C_{lj}=2h_j\cos(2\pi lj/m)$, $A_l=\sum_j C_{lj}e^{-i\omega d_j}$ and $L_l=\sum_j d_j C_{lj}e^{-i\omega d_j}$. For large $R$ there is a unique root $i\omega+\delta_l$ in an $O(R^{-3})$ disk around $i\omega$. Indeed the quadratic term is bounded away from zero on the unit-scaled disk boundary by a constant times $R^{-3}$, and choosing the disk constant sufficiently large dominates the $O(R^{-3})$ sum of exponential terms. Rouché's theorem gives one root. On this disk the first two derivatives of the exponential sum are $O(R^{-2})$ and $O(R^{-1})$, uniformly in character and the phases of the chords. Expansion and substitution give
$$
\delta_l=\frac{iA_l}{2\omega}+\frac{L_lA_l}{4\omega^2}-\frac{iA_l^2}{8\omega^3}+O(R^{-7}).
$$

To handle arbitrary phases, the leading real corrections $b_l=\Re(iA_l/(2\omega))$ sum to zero. They are the real discrete Fourier transform of the even sequence $h_j\sin(\omega d_j)/\omega$, with zero coefficient at site zero. Fourier inversion and the zero sum imply $\max_l b_l\ge c_m R^{-3}\max_j|\sin(\omega d_j)|$ for some positive constant depending only on $m$. If this last sine maximum exceeds $C_m R^{-2}$ with sufficiently large fixed $C_m$, at least one leading positive correction dominates the uniform $O(R^{-5})$ remainder. Otherwise every sine is $O(R^{-2})$. Orthogonality and the equality of the $j$ and $m-j$ chords give
$$
\frac1m\Re\sum_l L_l A_l=4\sum_{j=1}^{m-1} d_j h_j^2\cos(2\omega d_j).
$$
Every cosine in this last sum exceeds $1/2$ for sufficiently large $R$. The sum is therefore bounded below by a positive constant times $R^{-5}$, while $A_l^2=O(R^{-6})$. The first-order average vanishes. The average of $\Re\delta_l$ is strictly positive, so some character grows also in this near-resonant case. This proves the assertion for all sufficiently dilute regular polygons of fixed population. Extending this uniform statement to nonzero periodic motions at radii varying with amplitude requires a separate quantitative perturbation estimate.

### Why planar traveling loops do not give an exact catalogue torus by tangency

Suppose a planar set of full member trajectories has a rotational symmetry about a point in its plane of order at least five. Continuous rotational symmetry is included. If one member's distance from this point varies over a nontrivial interval, no sphere, ellipsoid or standard circular ring torus in any pose contains all those trajectories. To see this, restrict a defining polynomial for the proposed surface to a circle in the motion plane centered at the symmetry point. For an arbitrary sphere or ellipsoid the restriction has trigonometric degree at most two. The same bound holds for a ring torus, because its quartic part is the square of a squared Euclidean norm plus a constant, whose restriction before squaring is affine in sine and cosine on that circle. The remaining quadratic part has trigonometric degree at most two. Five distinct zeros force this restricted polynomial to vanish identically. Varying the radius now gives an entire planar annulus of zeros. Polynomial continuation would place the whole plane on the compact surface, a contradiction.

The same conclusion holds from a single planar relative-periodic trajectory whenever its advance angle per period has infinite order or finite order at least five. This geometric obstruction makes no dynamical approximation and uses any center and axis of the proposed catalogue surface. The nearly horizontal torus preparations above evade its planar premise by departing from their common tangent plane, and still eventually leave the tube.

## Physical and numerical departures

A second interval characteristic-sign calculation gives a positive real Floquet exponent in $(0.00067,0.00093)$ for the exact 48-member orbit. The low determinants have opposite signs, the high-harmonic bounds are below 0.288 at both ends, and the transfer to the true base history changes the preconditioned endpoint operators by less than $7.22\times10^{-11}$. The initial augmented eigenfunction audit used a complex rate disk of radius 0.02 and failed its nonlinear contraction estimate. The linear inverse, preconditioned defect and mode norm had already been enclosed. Rounding those three bounds conservatively outward to $1{,}988{,}811$, $1.564\times10^{-15}$ and $1.467$ and evaluating the nonlinear estimate on the smaller radius 0.001 gives a contraction bound 0.36021 and the normal bound above. The complete eigenfunction instrument now uses the smaller disk for reproducibility. [Validated continuation of the three linear bounds](../../../../../scripts/braid-program/smooth_surface_flight_20261123/meridian_48_normal_resume.py)

With no intentional perturbation, direct finite-precision releases of that same history first crossed a one-percent tube band at 339.42 and 332.45 periods on the two meshes. The analytical orbit remains near the torus indefinitely. Consequently a late departure in a single unperturbed numerical trace does not measure the lifetime of that exact solution.

The certified real mode supplies a lower bound on instability. Additional finite Fourier calculations in unrestricted Cartesian perturbation sectors find substantially faster oscillatory modes. One has $\lambda\approx0.01824858+0.01415330i$ in the 32-member zero-index sector. Another has $\lambda\approx0.02144864+0.00229033i$ in the 48-member alternating-site sector. In the latter case the time difference expected between identical linear perturbations differing tenfold is $\log(10)/\Re\lambda$, equivalent to 24.1 periods. The generic nonlinear releases gave 25.0 periods between their tube crossings. For these two faster numerical eigenvectors, the azimuthal component has unit norm after normalization and the combined meridional norm is below $4\times10^{-12}$. They are tangent to both the standard torus and the constructed torus at the occupied azimuths at first order. Their growth is relevant to generic deformation. Normal departures then require nonlinear transfer or a different growing mode. [Full delayed characteristic and direct-release comparison](../../../../../scripts/braid-program/smooth_surface_flight_20261123/population_growth.py)

A separate full Cartesian integration initialized with each fitted complex eigenfunction, using its physical initial velocity as well as position, followed the predicted signed displacement after all prehistory receptions had flushed. With initial scale $10^{-5}A$, the comparison window covered exponential amplitudes $2\times10^{-4}A$ to $0.005A$. The maximum full-vector discrepancy divided by the growing envelope was 2.63%, 0.373% and 0.109% on meshes $P/160$, $P/320$ and $P/640$ for 32 members. The corresponding 48-member values were 2.20%, 0.313% and 0.111%. These direct integrations ran for 90 and 77 periods and used the same universal row at every causal arrival. [Matched full-vector release instrument](../../../../../scripts/braid-program/smooth_surface_flight_20261123/population_matched.py)

## Reproduction of the two larger orbits

Both durable waveforms contain the complete decimal Fourier centers, their frequencies and the registered torus dimensions. From the repository root use the shared Python environment. The following is the 48-member sequence. For 32 members use the 32-member waveform, $K=48$, precision 256, strip height 0.026, nonlinear radius $10^{-26}$ and the instability bracket $(0.00057,0.00081)$. The existing surface-run libraries supply the Cartesian release binaries; the two interval proofs need only the shared math packages and research sources.

```bash
S=scripts/braid-program/smooth_surface_flight_20261123
D=.local-data/smooth-reception-flight-2026-11-23/surfaces
PY="${AAA_VENV:-../.venv}/bin/python"
"$PY" "$S/meridian_certificate.py" certificate --input "$S/population_48_waveform.json" --K 56 --Q 12288 --strip .020 --bits 320 --out "$D/population-cert-high-18.json"
"$PY" "$S/meridian_nonlinear.py" bound --input "$D/population-cert-high-18.json" --radius 1e-24 --out "$D/population-nonlinear-18.json"
"$PY" "$S/meridian_geometry.py" geometry --wave "$S/population_48_waveform.json" --radius 1e-24 --out "$D/population-geometry-18.json"
"$PY" "$S/meridian_excursion.py" measure --wave "$S/population_48_waveform.json" --geom "$D/population-geometry-18.json" --radius 1e-24 --Q 8192 --out "$D/population-excursion-18.json"
"$PY" "$S/meridian_instability.py" certificate --wave "$S/population_48_waveform.json" --cert "$D/population-cert-high-18.json" --radius 1e-24 --lo .00067 --hi .00093 --out "$D/population-growing-18.json"
"$PY" "$S/meridian_mode_polish.py" polish --input "$S/population_48_waveform.json" --out "$D/population-mode-18.json" --K 34 --degree 208 --Q 1024 --rate .00079053 --iterations 9
"$PY" "$S/meridian_eigenfunction.py" certify --wave "$S/population_48_waveform.json" --modefile "$D/population-mode-18.json" --base "$D/population-cert-high-18.json" --radius 1e-24 --K 56 --Q 12288 --out "$D/population-eigenfunction-18.json"
"$PY" "$S/meridian_population_stability.py" release --certified --relative --indices 17 18 --level 2 --workers 2 --epsilon 1e-5 --horizon 360
```
