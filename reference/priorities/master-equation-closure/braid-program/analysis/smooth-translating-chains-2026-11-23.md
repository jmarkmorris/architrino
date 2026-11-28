# Free translating chains and their collective breathing modes

A finite line of alternating polarities can translate freely at any speed above wake speed under [smooth short-range reception](../../equation-variants/smooth-short-range/definition.md). The member at the front receives nothing. Every member behind it receives two wakes from each member ahead. Their accelerations balance at particular spacings. Changing a spacing at the front therefore affects the whole line behind it, while a displacement of the last member leaves its predecessors undisturbed.

## Existence for every finite population

**Derived.** Choose $K=c_f=\ell=1$, a speed $U>1$, charges $q_j=(-1)^j$, and complete affine histories $x_j(t)=Ut-z_j$, with $0=z_0<z_1<\cdots$. There are no positive-delay self receptions. A source behind a receiver cannot reach it because their longitudinal separation exceeds every strictly past wake radius. For a source ahead by $d>0$, the two radii are $d/(U-1)$ and $d/(U+1)$. Summing the two ordinary transmitter-weighted acceleration vectors gives the signed axial acceleration $q_iq_j h(d)$, where

$$
h(d)=d\left[\frac{U-1}{((U-1)^2+d^2)^{3/2}}-\frac{U+1}{((U+1)^2+d^2)^{3/2}}\right].
$$

Suppose $n$ members already balance. Define $S(d)=\sum_{j<n}q_j h(z_{n-1}+d-z_j)$. The acceleration of the prospective next member is $q_n S(d)$. By the equilibrium of the former last member and $h(0)=0$, $S(0)=0$. Choose each new root at a crossing with $q_n S'(d)\ge0$. To see why this choice can be continued, observe that $q_{n-1} S'(0)$ equals $h'(0)>0$ plus the nonnegative axial stiffness at the previous crossing. Thus $q_{n-1}S(d)>0$ just beyond zero. This argument starts with a single unaccelerated leader of stiffness zero.

At large $d$, $h(d)=-2d^{-2}+O(d^{-4})$. For odd $n$ the total upstream charge is $+1$ and $q_{n-1}=+1$, so $q_{n-1}S(d)<0$ eventually. For even $n$ the total charge vanishes, but $\sum_{j<n}q_j(z_{n-1}-z_j)=\sum_{k<n/2}(z_{2k+1}-z_{2k})>0$. The leading term of $S(d)$ is then four times this sum divided by $d^3$, and $q_{n-1}=-1$. In both cases the continuous real analytic function crosses from positive to negative somewhere at a strictly positive spacing. At such a crossing its derivative is nonpositive, hence $q_n S'(d)\ge0$. Induction constructs an exact freely translating collection for every finite $n$. This proof supplies existence and permits more than one choice of spacing.

For a small receiver displacement along the line, its displacement coordinate changes $d$ with the opposite sign. The squared axial frequency with upstream histories held on their exact motions is consequently $q_n S'(d)$. The squared transverse frequency is

$$
- q_n\sum_{j<n}q_j\,t(z_n-z_j),\qquad
t(d)=\sum_{b\in\{U-1,U+1\}}\frac{b^2}{(b^2+d^2)^{3/2}}.
$$

Here the two emission times change only at second order in a sideways receiver displacement, and the two normal components both point in the displacement direction before multiplying by polarity. The nearest source has opposite polarity. Because $t$ is positive and strictly decreasing with distance, the alternating transverse sum has strictly positive stiffness. Each sign-changing axial crossing is also a strict axial minimum of the effective potential acting on the last member. This remains true at a higher odd-order crossing, for which the linear axial stiffness vanishes. In a neighborhood of the line the transverse Hessian remains positive. Summing the known [two-arrival potentials](../../analysis/translating-surface-orbits-2026-11-23.md#the-two-arrivals) gives a conserved relative energy for a last member with affine predecessors. Its strict minimum confines sufficiently small changes in all three position and velocity components of that member. Choosing the neighborhood small maintains longitudinal speed above one and keeps every upstream two-arrival cone open. This last-member stability statement holds with the predecessors coasting.

## A collective periodic family

**Derived, with finite interval checks at $U=2$.** Give the second member a sufficiently small axial oscillation about its strictly stable gap. It has a period $P$ tending to $2\pi/\omega_1$, where $\omega_1$ is its linear axial frequency. Once the upstream members execute spatially translated $P$-periodic paths, a downstream member satisfies a periodically driven ordinary differential equation in its comoving position. Indeed the incoming emission times solve $x_i(t)-x_j(s)=\pm(t-s)$. Each source clock $x_j(s)\mp s$ increases strictly, so the emission time depends smoothly and uniquely on reception time and on the receiver position on each branch. The source velocities are evaluated at those times. The acceleration contains no receiver velocity. The longitudinal ordering and speed margins keep the reverse and self directions empty. Thus this construction uses the complete histories of all the members as solutions of the same equation.

At zero amplitude the derivative of the downstream return map is the oscillator rotation through $2\pi\omega_i/\omega_1$ in scaled axial position and velocity. If the ratio is not an integer, the identity minus this derivative is invertible. The implicit function theorem gives a nearby $P$-periodic trajectory. Applying this step downstream constructs a collective translating periodic family. The second member ensures that the collection genuinely breathes. The theorem proves a positive amplitude neighborhood for each finite verified chain. The neighborhood can shrink with its length.

Longitudinal and transverse linear perturbations separate on this axial family. With upstream perturbations set to zero, each receiver polarization satisfies a scalar Hill equation without a first-derivative term. Its two-dimensional evolution has determinant one. At the zero-amplitude limit the trace is twice the cosine of its frequency times $P$. If this trace lies strictly between $-2$ and $2$, both multipliers stay on the unit circle at sufficiently small amplitude. The full periodic variational system is triangular in path order. The diagonal delay-history operators add only transient shifts of finite duration beyond the two ordinary oscillator coordinates. Couplings from perturbed upstream histories can produce large downstream response, yet introduce no new positive exponential growth rate for a fixed finite chain when its diagonal blocks have none. The leader is ballistic. The axial second-member block has the usual phase and energy directions of the one-dimensional conservative oscillator. Growth proportional to elapsed time and nonlinear sensitivity of the full chain remain possible.

At $U=2$ the [interval calculation](../../../../../scripts/braid-program/smooth-train-certificate.py) brackets each successive equilibrium using opposite endpoint signs for all previously enclosed positions. It encloses both squared frequencies as positive, verifies distinct frequencies within each direction and excludes every half-integer downstream ratio to the second member's axial frequency, for populations through 48. The two-member transverse ratio also avoids half-integers. These checks establish the finite small-amplitude existence and linear exponential-stability statements just given. They supply neither a uniform amplitude in population nor nonlinear stability of the entire chain.

## The infinite translating line

**Derived.** In a two-sided infinite equally spaced alternating line at speed $U>1$, every interior member has axial acceleration $\sum_{k\ge1}(-1)^k h(ka)$ for spacing $a>0$. The upstream sum converges absolutely. At large spacing it is $2\eta(2)/a^2+O(a^{-4})>0$, with $\eta(s)=\sum_{k\ge1}(-1)^{k-1}/k^s$. At small spacing its value is $-ah'(0)/4+O(a^2)$. To obtain the latter estimate, apply $2\sum_{k\ge0}(-1)^k b_k=b_0+\sum_{k\ge0}(-1)^k(b_k-b_{k+1})$ three times to $b_k=h(ka)$. The absolute sum of third differences is $O(a^2)$ because $h'''$ is integrable. The value $b_0=0$ and the first difference give the stated linear term. The opposite signs prove that at least one spacing permits exact translation at every $U>1$.

At $U=2$ an outward-rounded sign bracket gives one spacing $a=2.94627147879715\ldots$. The six-member finite line at this speed instead has successive gaps approximately $2.53117,3.41371,2.72876,3.14949,2.82208$. Equilibrium of the infinite line alone gives no stability conclusion.

**Linear instability, interval checked.** A transverse perturbation $y_i(t)=e^{\lambda t+i\theta i}$ changes the two source ages only at second order. For each $k$th predecessor write $d=ka$, $b\in\{U-1,U+1\}$, $\tau=d/b$ and $w_b=b^2/(b^2+d^2)^{3/2}$. The perturbed acceleration is the sum of $(-1)^k w_b[y_i(t)-y_{i-k}(t-\tau)]$. Hence

$$
F(\lambda)=\lambda^2-\sum_{k,b}(-1)^k w_b+\sum_{k,b}(-1)^k w_b e^{-\lambda\tau-ik\theta}=0 .
$$

At $U=2$ the interval calculation proves a complex root within $10^{-6}$ of $0.15745356-0.30382289i$ for $\theta=\pi/2$. At $\theta=\pi$ it proves a root within the same radius of $0.10817707+0.49647992i$. Both perturbations grow while oscillating. For each disc, Rouché's theorem compares $F$ with $F'(z)(\lambda-z)$ about the stated center $z$. The check bounds $|F(z)|+\sup|F''|r^2/2$ strictly below $|F'(z)|r$, including the infinite sums and the uncertainty in equilibrium spacing. The static sums separate the first source and expand the rest in a convergent binomial series. For delayed terms on the disc, the tail is bounded by a geometric series with quotient $\exp[-(\Re z-r)a/3]$. The growing periodic modes apply to the infinite line with coherent spatial disturbances. The finite-chain result applies to its separate nonuniform boundary preparation. A bound uniform in length would have to control how a disturbance travels from member to member.

Reproduce the [interval checks](../../../../../scripts/braid-program/smooth-train-certificate.py) with the project Python interpreter using `--controls` first and then `--out <receipt.json>`. Failure of a sign bracket, a frequency exclusion or a Rouché inequality invalidates the corresponding numerical certificate.

## How strongly a lateral disturbance travels down a finite line

**Derived, with interval bounds for 48 members.** Excite the second member at its transverse frequency $\omega$, with the leader coasting. In the linear equations, denote the complex response amplitudes by $A_i$, numbering the leader 0. For $i\ge2$, $d=z_i-z_j$ is the distance to an earlier member and $k_i$ is the transverse stiffness. Then

$$
 (k_i-\omega^2)A_i=-\sum_{1\le j<i}(-1)^{i+j}A_j\sum_{b\in\{1,3\}}\frac{b^2 e^{-i\omega d/b}}{(d^2+b^2)^{3/2}}.
$$

This particular oscillatory solution has $A_0=0$, $A_1=1$. The certified unequal frequencies make each division legitimate. The [interval recurrence](../../../../../scripts/braid-program/smooth-train-certificate.py) bounds the magnitudes at the 4th, 6th, 8th, 16th and 48th members near 4.38, 20.52, 99.52, 61,796 and $1.12\times10^{16}$ respectively. These numbers are linear response relative to the second member. A finite-amplitude displacement this large would leave the neighborhood where the equation was linearized.

**Measured.** In a separate eight-member free EOM release, a sideways shift of the second member by 0.005 gave maximum lateral displacements of approximately 0.00517 at member two, 0.883 at six and 1.46 at seven through time 48 at step $1/64$. This initial-value disturbance includes the homogeneous frequencies in addition to the driven solution. The downstream excursion limits the physical interpretation of the finite chain's small-amplitude stability.

## Direct free evolution from a periodic history

**Measured.** At $U=2$ with a nominal 0.002 axial displacement of the second member, the [periodic boundary-value calculation](../../../../../scripts/braid-program/smooth-train-periodic.py) gives period 24.30245051. In the six-member chain the five successive gaps change peak-to-peak by roughly 0.00400, 0.00575, 0.01303, 0.02128 and 0.04520. The EOM solver evolves each member from a cubic reconstruction of the computed past. It receives neither prescribed future motion nor an oscillator term. Over one period the largest six-member position discrepancy from the periodic solution was 0.000607, 0.000301 and 0.000150 at steps $1/16$, $1/32$ and $1/64$. Over eight periods the four-member discrepancy reached 0.001211 at $1/16$ and 0.000576 at $1/32$. This comparison measures finite-step error and covers the sampled time windows. The local existence argument above supplies the all-time result.
