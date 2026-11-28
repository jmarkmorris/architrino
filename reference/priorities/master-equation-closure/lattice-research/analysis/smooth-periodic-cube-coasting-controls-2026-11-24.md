# Independent checks for a periodic release after finite coasting

The [periodic cube](smooth-neutral-periodic-cube-2026-11-23.md) uses `smooth-short-range/v1` with $c_f=K=\ell=1$ and zero spatial mean of the periodic field. A site released at $\mathbf x_j$ with velocity $\mathbf v_j$ was stationary at $\mathbf b_j=\mathbf x_j-D\mathbf v_j$ until $-D$, then traveled at prescribed constant velocity until zero. After release it evolves freely. All results here lie on the strictly subwake chart. A changed coast duration changes the incoming history while keeping the release positions and velocity vectors identical.

## Distinguishing three source histories

**Derived.** At a spacetime point $(\mathbf x,t)$ and source image $L\mathbf n$, the stationary-start front is the sphere $|\mathbf x-\mathbf b_j-L\mathbf n|=t+D$. Outside the sphere the stationary row remains valid. Inside it, an emission received from $-D<s\le0$ has age

$$
d=\frac{\mathbf R\cdot\mathbf v_j+\sqrt{(\mathbf R\cdot\mathbf v_j)^2+(1-|\mathbf v_j|^2)|\mathbf R|^2}}{1-|\mathbf v_j|^2},\qquad \mathbf R=\mathbf x-\mathbf x_j-t\mathbf v_j-L\mathbf n.
$$

The second condition for such a coast emission is $|\mathbf x-\mathbf x_j-L\mathbf n|\ge t$. Inside this release sphere the root is obtained from the generated positive-time history. The [independent instrument](../../../../../scripts/lattice-research/smooth-cube-coast-independent.py) combines the [Ewald stationary field](smooth-periodic-cube-independent-fields-2026-11-24.md) with these analytic ages and bisection on each positive-time cubic history. It differentiates the scalar age potential $g(d)=(1+d^2)^{-1/2}$ in receiver position. Both difference points must lie on the same side of every stationary-start sphere. The central same-time self row is excluded and its displaced frozen counterpart is removed.

The derivative of $|\mathbf x_i(t)-\mathbf b_j-L\mathbf n|-(t+D)$ at a moving receiver is $\mathbf u\cdot\mathbf v_i-1<0$. Each stationary-start front therefore crosses once. At a crossing of age $d$, the new minus old acceleration is

$$
q_i q_j\frac{d\mathbf u}{(1+d^2)^{3/2}}\left(\frac{1}{1-\mathbf u\cdot\mathbf v_j}-1\right).
$$

This finite jump follows from the prescribed earlier velocity change. Position and velocity stay continuous at the reception. The derivative on the front itself is one-sided. The main research program selects the stationary side at equality. In a manufactured $L=4$ case with emitter $(0.375,2,2)$ moving at $(0.5,0,0)$, negative receiver $(0.75,2,2)$ initially at rest, and $D=0.75$, the front arrives exactly at release. The difference of axial accelerations at $D=0.75\pm10^{-10}$ measured $-0.383999999991$, against the exact $-48/125$. At equality the value matched the stationary side. Three independently known affine ages and the previously verified stationary field controlled the age formula before its application to random cells.

## Random cell and moving mirror checks

**Measured point fields.** At $N=128,L=0.75$, velocity radius $0.2$, seed 201, three receivers per preparation were checked at $t=0,0.125,0.25,0.5$ on every-step paths. Each subset contained site zero, the fastest member at $0.5$, and the median-speed member. Maximum component differences against the main field were $1.88\times10^{-9}$ for $D=0$, $7.35\times10^{-9}$ for $D=0.75$ and $3.39\times10^{-9}$ for $D=1.5$. At $t=0.5$ the $D=0.75$ receivers collectively received 6,938 coast emissions and 483 evolved emissions, including 59 coast emissions from their own images. The corresponding $D=1.5$ counts were 30,025, 489 and 236. A fixed-width derivative stencil initially straddled some start fronts and returned errors up to $0.00737$. Restricting the stencil to one-quarter of the nearest front distance gave the reported comparisons. This tests the field operator on the recorded trajectories.

**Independently evolved pair.** For $L=4$, put the positive member at $(2.97,2,2)$ with velocity $(-0.08,0,0)$, and the negative member at $(1.03,2,2)$ with the opposite velocity. At $D=0.75$, independent scalar-potential integration gave the initially right member $x=1.07734214$, $v_x=0.01454673$, and $a_x=0.03688535$ at $t=8$. Its own evolved and coasting images changed the axial acceleration by $-0.14761418$ relative to retaining their stationary values at that point. The last independent refinement changed coordinates by at most $2.21\times10^{-7}$ and velocities by $1.50\times10^{-7}$ at common times. An initially tighter local fixed-point tolerance exceeded the numerical precision of repeated potential differences near crossing. The two finer completed integrations used a positional iteration tolerance of $10^{-9}$ and tested smaller time and spatial increments. On $1/16$-spaced frames the main integration at time steps $1/512$, $1/2048$ and $1/4096$ differed by at most $8.34\times10^{-5}$, $8.70\times10^{-6}$ and $4.13\times10^{-6}$ in position. At the finest step the maximum speed difference was $3.01\times10^{-6}$ and the maximum acceleration difference $7.72\times10^{-5}$.

The [front test](../../../../../scripts/lattice-research/smooth-cube-coast-fronts.py) enumerated 25 symmetry-grouped arrival times by $t=8$ on that path. The first partner front was independently predicted at $1.155182819$ with axial jump $-0.01663054591$. Extrapolating the directly computed accelerations to the event separately from either side gave $-0.01663054593$. The first partner image one cell away gave $-0.01224307222$ against $-0.01224307088$. An own-image front at $2.845505$ gave $-0.00512403422$ against $-0.00512400045$. These checks probe finite jumps away from, and across, a periodic face.

## Identical release data, three pasts

**Measured.** These are seed-201 comparisons with given velocity radius $0.2$. Every comparison uses the same released positions and individual velocity vectors. RMS is the square root of the member average of the squared Euclidean norm. The two velocity differences compare the coasting and instant-kick trajectories at $t=0.5$. The shared checkout's [matched replay source](../../../../../scripts/lattice-research/smooth-cube-coast-contrast.py) records the actual finite integration horizon for each preparation.

| $N$ | $L$ | Initial RMS acceleration, $D=0,0.75,1.5$ | RMS acceleration at $t=0.5$, same duration order | RMS velocity difference from $D=0$ for $D=0.75,1.5$ |
| ---: | ---: | --- | --- | --- |
| 8 | 4 | 0.34889, 0.33392, 0.32050 | 0.33764, 0.32082, 0.32213 | 0.02407, 0.03173 |
| 64 | 0.75 | 0.06746, 0.51640, 0.53775 | 0.29160, 0.39353, 0.44184 | 0.05883, 0.06309 |
| 128 | 0.75 | 0.08062, 0.64650, 0.65945 | 0.43881, 0.76945, 0.91597 | 0.12393, 0.14573 |

Halving the time step from $1/64$ to $1/128$ changed the reported RMS velocity differences by at most $0.000114$. The measured preparation effect depends on the geometry. These three releases do not establish population frequencies or long-time behavior.

## Reproduction and falsifiers

The three research sources are linked above. Run each instrument with `--controls` first. For the independent mirror use `--mirror .97 --speed -.08 --coast .75 --end 8 --span .015625 --delta .0000125 --out FILE`. For the dense point tests use the `--trajectory`, `--coast`, `--side`, `--times` and `--sites` options on every-step CSV files. The matched replay ran with `--step .015625` and `--step .0078125` on the `initial-N*-L*-V0.2-s201.csv` files. Receipts are in `.local-data/smooth-six-hour/periodic-cube-velocity/controls/`, including `front-jump-series.json`, `front-safe-128-D0.75.json`, `mirror-finest.json`, `finite-fronts.json`, `observed-fronts.json`, `contrast-h64.json` and `contrast-h128.json`. An unresolved discrepancy with both spatial derivative points strictly on the same side of every start sphere, or a finite one-sided jump inconsistent with the analytical transmitter change under continued refinement, would challenge the respective checks.
