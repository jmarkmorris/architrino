# Random velocities at release in a neutral periodic cube

With 128 members and speeds up to 5% of wake speed, the polarity pattern weakened and then exceeded its initial amplitude in all 16 matched releases. At a 20% cap the outcome after one wake crossing depended strongly on the incoming wakes. In a separate collection of twelve fresh quartets, the same two opposite-polarity pairs persisted throughout the last half of the run in nine cases with a 5% cap and six cases with a 20% cap.

## Preparation and comparison

The question is whether the polarity pattern and traveling pairs observed in the [cube released from rest](smooth-neutral-periodic-cube-2026-11-23.md) survive independent starting velocities. The [Smooth short-range reception](../../equation-variants/smooth-short-range/definition.md) variant, periodic wakes, zero-mean static field and equal polarity counts are the same. Wake speed, coupling and weakening length are one. The primary comparison uses the identical positions of the 16 earlier releases at each population in a cube of side 0.75.

For each member, an independent isotropic vector is drawn uniformly throughout the ball of radius $u$. Thus speed has distribution $\Pr(|\mathbf v|\le s)=(s/u)^3$ for $0\le s\le u$ and rms $u\sqrt{3/5}$. The velocity samples are independent of polarity and release positions. A given draw is rescaled for each choice of $u$, and the finite sample's mean velocity is retained. A persistent trajectory coordinate gives the position across any number of face crossings.

To specify the wakes already present, each member was held still until time $-D$, then prescribed its sampled velocity along a straight path to its release position at zero. It moved freely under the equation thereafter. The main comparison uses $D=0.75$, one crossing of the primary cube at wake speed. This describes the preparation history, including the velocity jump at its start. At fixed release position and velocity, changing $D$ can change the acceleration immediately after release.

Let $Z_\alpha(T)=\sum_j q_j\exp(2\pi i X_{j\alpha}(T)/L)$ be the signed mode in each cube-axis direction. The contrast $P(T)=\operatorname{Re}\sum_\alpha Z_\alpha(T)\overline{Z_\alpha(0)}/\sum_\alpha|Z_\alpha(0)|^2$ starts at one. Negative values indicate a pattern with reversed spatial phase. The [trajectory analysis](../../../../../scripts/lattice-research/smooth-periodic-cube-velocity-observables.py) also measures the mode magnitude irrespective of phase, the polarity of the nearest member by shortest periodic distance, and the identical quantities if every member had kept its release velocity throughout. Reaching a given time requires every member to remain within the research integrator's verified subwake domain. Outcomes at later times therefore carry their own count of eligible runs.

## Collective measurements

The 128-member runs with speed cap 0.05 repeated the weakening and rebound in every one of the 16 seeds. By $T=1.25$, their median projection was 2.525, compared with 2.840 from rest and 0.960 for the same draws on straight paths. At that time the mean fraction with a like-polarity nearest neighbor was 0.632, compared with 0.652 from rest and 0.485 in the straight-line replay. Thus random velocities of this size preserve both the box-scale pattern and a local signature.

| Members | Speed cap | Median contrast at one crossing ($T=0.75$) | Median contrast at $T=1.25$ | Runs at the latter time |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 0 | 0.657 | 1.114 | 16/16 |
| 64 | 0.05 | 0.669 | 1.100 | 16/16 |
| 64 | 0.20 | 0.886 | 0.688 | 16/16 |
| 64 | 0.40 | 1.336 | — | 0/16 |
| 128 | 0 | 0.522 | 2.840 | 16/16 |
| 128 | 0.05 | 0.587 | 2.525 | 16/16 |
| 128 | 0.10 | 0.762 | 1.547 | 13/16 |
| 128 | 0.20 | 1.405 | — | 0/16 |
| 128 | 0.40 | — | — | 0/16 |

The speed-0.10 endpoint summarizes only the surviving 13. All 16 reached $T=1.125$, when every projection exceeded one and the median was 2.164. At speed cap 0.20 the 128-member rebound occurred earlier, with 14 of 16 projections above one at the first wake crossing. The last accepted times ranged from 0.78125 to 1.1875. At speed cap 0.40 they ranged from 0.4375 to 0.6875. The guard limits late comparisons. It leaves open both later strengthening and later dispersal.

At 64 members and cap 0.20, all runs reached the original endpoint and only two recovered their original polarity contrast along its initial orientation. The median unsigned magnitude of the signed mode was nevertheless 1.162 times its initial magnitude, compared with the median projection of 0.688. Relative to the initial spatial pattern, the final modal amplitude and its orientation carry different information.

The response calculation predicted mean contrasts of 0.657 and 1.081 at the two observation times for 64 members and cap 0.05. The measured means were 0.675 and 1.100. At cap 0.20 it predicted 0.895 and 0.602, compared with 0.909 and 0.635 measured. For 128 members and cap 0.05 the predictions were 0.546 and 2.820, compared with 0.592 and 2.596 measured. At cap 0.20 and the first crossing the prediction was 1.314 and the measured mean was 1.430. These comparisons test the shape and timing of the averaged response at accessible times. The discrete histories remain the instruments for local neighbors and membership of pairs.

### Influence of wakes already in flight

The same 128 positions and velocities at cap 0.20 gave median contrast 1.405 at one crossing when the members had coasted for 0.75 beforehand. When those velocities were applied at release following a stationary past, the median at that same time was 0.504. All 16 matched histories contributed on both sides. In the immediate-launch preparation nine of 16 reached $T=1.25$. In the finite-coast preparation all 16 approached the speed limit earlier. For seed 201 the independently compared initial rms accelerations were 0.0806, 0.6465 and 0.6595 for coasting durations 0, 0.75 and 1.5. Wakes from before release therefore affect the outcome even when the complete instantaneous positions and velocities agree.

![Median polarity contrast through the last time shared by all 16 interacting starts, with a straight-line replay for comparison](../../../../../content/assets/images/codex-generated/smooth-periodic-cube-random-velocities.png)

The left panel uses the finite-coast preparation and labels each curve by its maximum initial speed as a percentage of wake speed. The right panel fixes that cap at 20%. Lines for interacting histories end at the last saved comparison time shared by all 16 seeds. Straight-line trajectories can be evaluated through the entire interval.

## Pairs and checkerboards

The separate [pair and checkerboard measurements](periodic-cube-moving-pairs-2026-11-24.md) also include a two-member comparison. Three binary releases at each of the four speed caps all reached $T=24$ with two or three gap minima. The midpoint acquired a net displacement of 0.017–0.097 at cap 0.01 and 0.668–2.814 at cap 0.40, whereas inversion symmetry fixes it in the rest release.

The [four-member comparison](../../../../../scripts/lattice-research/smooth-periodic-cube-moving-pairs.py) used twelve consecutive, unscreened position seeds, 701–712, in the side-two cube. Signs were fixed in the order $+,-,+,-$. At launch none had two disjoint opposite-polarity pairs that were mutual nearest neighbors. Every case reached $T=16$. In the table, retaining both means that the same two opposite-polarity pairs were mutual nearest neighbors at every saved frame from $T=8$ to $16$.

| Speed cap | Two pairs at $T=16$ | Retained both from $T=8$ to $16$ | Retained both on matched straight paths |
| ---: | ---: | ---: | ---: |
| 0 | 11/12 | 9/12 | 0/12 |
| 0.05 | 12/12 | 9/12 | 0/12 |
| 0.20 | 10/12 | 6/12 | 0/12 |

Two selected formations were extended on two time grids. At speed cap 0.05, position seed 707 formed pairs (0,3) and (1,2) by $T=0.625$. At cap 0.20, seed 701 formed (0,1) and (2,3) by $T=5.25$. Both retained their new partners through $T=32$ and had repeated gap minima. Seed 707 retained the pairing through $T=44$ on both meshes. Over the final four time units its two gaps ranged from 0.038 to 0.479, with an rms difference of 0.00066 between their simultaneous values. The pair centers traveled 3.32 and 3.08 in a cube of side two. Their relative trajectories also turn appreciably away from any single fixed line. This supplies a finite example of closely matched breathing after assembly from independently moving members. These are examples of finite formation with differing initial directions.

The previously identified four-member position set, seed 106, serves a different test. Its two pairs were already mutual nearest neighbors at release. Both persisted through $T=16$ in six of six random velocity draws at speed cap 0.01, six of six at 0.05, five of six at 0.20 and two of six at 0.40. All twelve runs at the two lowest caps also retained both pairs through $T=24$. In the cap-0.05 runs the median time difference between matched gap minima for the two pairs fell from 0.290–0.383 in the first ten time units to 0.018–0.034 in the next ten. In one cap-0.20 realization (velocity seed 303), both original pairs remained intact through $T=44$, with gaps below 0.044 throughout $24\le T\le44$. In the last four time units the perpendicular rms components were 4.5% and 3.3% of the respective rms gaps about their best fixed lines on the fine mesh. This is a compact, nearly linear finite episode. One cap-0.40 case exchanged both partners and the new pairing persisted over at least 12 further time units on both meshes. Finite near-alignment of gap minima establishes a repeatable behavior for these preparations. Its asymptotic persistence remains open.

For the lattice comparison, the members crossed their exact alternating checkerboard sites at release with independent velocities. The moving wakes and member velocities perturb the otherwise balanced stationary preparation. In four 64-member side-four draws at cap 0.05, the mean rms departure at $T=4$ was 0.221 lattice spacings, compared with 0.154 on matched straight-line paths. The normalized checkerboard intensity fell to 0.613, compared with 0.788 for straight motion. All four reached the speed guard at $T=5.375$–$5.625$. In the eight-member checkerboard the rms displacement was smaller than the straight-line value at $T=4$ (0.058 versus 0.079) and larger at $T=8$ (0.247 versus 0.157). Each comparison is confined to the tested size, speed distribution and time window.

## Straight-line reference and collective response

For independent velocities uniform throughout the ball, the mean straight-line contrast conditional on the release positions is $\Phi(k u T)$, where $k=2\pi/L$ and $\Phi(z)=3(\sin z-z\cos z)/z^3$ with $\Phi(0)=1$. This follows by integrating the single-coordinate characteristic function against the normalized cross-sectional area $3(1-x^2)/4$ on $[-1,1]$. At $T=1.25$ in the side-0.75 cube, the theoretical ballistic contrasts are 0.973, 0.625 and 0.050 for speed caps of 0.05, 0.20 and 0.40. Each numerical comparison uses the actual sampled paths as its own straight-line reference.

A uniform two-polarity continuum supplies a separate, approximate prediction. Follow each initially straight trajectory to first order in a small positional density mode. The displacement due to a field at an earlier time $s$ carries the integration weight $(T-s)$, and averaging over velocities multiplies that weight by $\Phi(ku(T-s))$. Let $B$ denote the coherent signed response, with prehistory $B(s)=\Phi(ku\min(|s|,D))$ for $s\le0$. Using the [delayed field-mode formula](smooth-periodic-cube-independent-fields-2026-11-24.md) gives, for total number density $n$,

$$
B(T)=\Phi(kuT)-4\pi nk\int_0^T(T-s)\Phi(ku(T-s))H(s)\,ds,
$$

$$
H(s)=K_1(k)B(-D)+\int_0^{s+D}\frac{a^3j_1(ka)}{(1+a^2)^{3/2}}[B(s-a)-B(-D)]\,da.
$$

The [response calculation](../../../../../scripts/lattice-research/smooth-periodic-cube-velocity-response.py) uses the independently specified speed distribution and density. Its controls recover the straight-line angular average and the earlier cold response. A finite random sample also has a signed velocity fluctuation independent of its initial signed positions, and can develop nonlinear coupling between modes. The linear calculation therefore supplies a comparison for the coherent component.

## Solver checks and limits

The [population runs](../../../../../scripts/lattice-research/smooth-periodic-cube-run.py) include 342 verified trajectories across populations 2 to 1,024, histories, speed caps and mesh refinements, with 9,361 complete frames. The separate two-member, quartet and checkerboard investigation contributed another 136 target trajectories including repeats for refinement and duration, for 478 in the two studies. At fixed side four, four of four two-member starts reached $T=8$ at each cap 0.05, 0.20 and 0.40. For four members those counts were four, four and two. At 8, 16 and 32 members every run stopped earlier. In the side-1.5 cube with 1,024 members, the last accepted times for the four seeds ranged from 0.15625–0.28125 at cap 0.05 to 0.09375–0.125 at cap 0.40. Those trajectories end before a signal has traveled the original 0.75 comparison wavelength.

The [research integrator](../../../../../scripts/lattice-research/smooth-periodic-cube.cpp) begins with the static periodic field at the ancient positions. Each eligible covering-space image receives the analytic straight-line row if its causal emission was during the coast, or the row from the integrated path if it was after release. The ancient field row is removed in both cases. An emission at the exact start of the imposed coast uses the stationary side of the finite acceleration jump. A pointwise check of that moving front gave a jump of $-0.383999999991$ against the analytic value $-48/125$. Controls with analytic moving-image ages and a shift of the time origin across the coast gave acceleration discrepancies below $10^{-14}$. The [independent field and moving-front checks](smooth-periodic-cube-coasting-controls-2026-11-24.md) include a separate pointwise field calculation that checked three receivers in the 128-member, cap-0.20, seed-201 run. At $T=0.5$ it included 6,938 pre-release coasting emissions and 483 free-evolution emissions. The largest acceleration-component difference across four verified frames at $D=0.75$ was below $7.4\times10^{-9}$ when spatial probe points lay on the same side of the launch front. One zero-velocity regression reproduced the earlier archived trajectory byte for byte.

In 28 finite-coast cases the primary time step $1/32$ and two refinements at $1/64$ and $1/128$ gave the same reached-or-stopped classification, while static cutoffs rose from 24 to 32 and 40. Across common frames the two finest meshes differed by up to 0.0103 in individual position and 0.0425 in velocity. For the four checked 128-member draws at cap 0.05, the largest change in the endpoint contrast between the two finest meshes was 0.005. At cap 0.20, the corresponding change at one crossing was at most 0.004. These checks support the measured population shifts at the quoted precision. Member-level nearest-neighbor identities can change under finer resolution when two gaps are close.

Launch manifests, complete trajectories, seed mappings, checks and refinement records are under `.local-data/smooth-six-hour/periodic-cube-velocity/`. The analytic straight-line controls, matched mode series, figure inputs and numerical response are under its `analysis/` directory. Longer-time conclusions at higher speeds require continuation beyond the present subwake solver or a preparation that remains in its domain.
