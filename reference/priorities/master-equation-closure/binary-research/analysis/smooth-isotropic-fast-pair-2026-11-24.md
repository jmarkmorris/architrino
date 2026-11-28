# How often two fast random velocity directions give permanent winding

**Derived.** Release one positive and one negative member at distance $R$, both at three times the wake speed. Draw their velocity directions independently and uniformly on the sphere. Supply the two corresponding affine incoming histories and evolve freely from release. An exactly calculable fraction already occupies a permanently bound two-reception state. At $R=1/16$ the fraction is about one in 1.33 million. It rises to about one in 1,794 at $R=4.03163$, then decreases. This is the probability of one specific way of binding under the stated preparations. Later interactions from initially unbound states are outside the count. Initial separation by itself predicts neither prompt escape nor a compact pair.

![Permanent-winding fraction against separation for independent velocity directions and speeds](../../../../../content/assets/images/codex-generated/smooth-pair-winding-probability.png)

| Initial distance | Fraction in the permanent-winding sector | Measured count out of 67,108,864 |
| ---: | ---: | ---: |
| 1/16 | 0.000000753 | 48 |
| 1/4 | 0.00001190 | 792 |
| 1 | 0.00015810 | 10,455 |
| 2 | 0.00039872 | 26,635 |
| 4 | 0.00055736 | 37,310 |
| 8 | 0.00043503 | 29,117 |
| 16 | 0.00025025 | 16,695 |
| 64 | 0.00006559 | 4,401 |

**Measured paths.** In the first qualifying draw at distance 4, the two velocities made an angle of 8.84°. One member coasted while the other wound about its direction of flight. Over time 4,096 their sampled gap ranged from 3.989 to 10.779 and the trailer made about 138 turns. The first qualifying pair at distance 1/16 had a launch angle of only 0.07576°. Its gap reached 523.10 in the same time, during 3.16 turns in the opposite sense. The second example is loosely bound despite being released much closer. Conservation and the reception geometry establish all-time binding for both examples. The integrator only measures the stated finite paths.

## Solid angle of the binding sector

Fix the separation vector by rotational symmetry. For the putative leader let $U=3$, $A=U^2-1$, and $\mu$ be the cosine between its velocity and the displacement from trailer to leader. Its complete affine past supplies two strictly past arrivals precisely when $\mu>\sqrt A/U$. Their ages are

$$
d_{s,l}=\frac{R}{A}\left(U\mu\mp\sqrt{U^2\mu^2-A}\right).
$$

Set $g(d)=1/\sqrt{1+d^2}$, $V=g(d_l)-g(d_s)<0$ and let $\theta$ be the angle between the two release velocities. The trailer's relative energy is $E=U^2(1-\cos\theta)+V$. The two independent directions give independent uniform cosines $\mu,\cos\theta$ on $[-1,1]$. A negative energy has an immediate dynamical consequence. For $U=3$ the age ratio is at most two, hence $V>-1/2$ and the relative speed remains below one. The trailer's forward speed stays above two. It remains behind the affine leader throughout because the negative-energy sublevel stays bounded, away from coincidence and strictly inside the reception cone. Neither member has a self hit, and the leader cannot receive from the trailer, including its affine preparation. Except on a set of orientations of measure zero, axial angular momentum is nonzero. The bounded transverse radius then gives permanent winding. Exchanging the two labels gives a disjoint second sector.

The conditional probability of negative energy for a nominated leader in the cone is $-V/(2U^2)$. Multiplying by both direction probabilities and both label assignments gives the exact fraction

$$
P(R)=\frac{1}{2U^2}\int_{\sqrt A/U}^1[g(d_s)-g(d_l)]\,d\mu
=\frac{1}{4U^3 R}\left[-R^2\frac{\sqrt{1+d^2}}d-A\operatorname{asinh}(d)\right]_{R/(U+1)}^{R/(U-1)}.
$$

The second equality follows by using $\mu=(A d^2+R^2)/(2URd)$ on either age branch. For an exactly axial placement in the leader’s cone, the relative-direction allowance reaches 13.80° at the optimum distance and only 0.517° at distance 1/16. The optimum at 4.03163 weakening lengths supplies a scale-sensitive prediction of this research equation. At small gap $P(R)\sim R^2/(3U^3A^2)$, since the two potential terms approach one and their difference is quadratic in $R$. For $R\to\infty$ the fraction instead decays as a positive constant times $1/R$.

**Largest admissible angle.** At fixed $R$ the potential well is deepest when the placement is axial, since increasing $\mu$ increases the long age and decreases the short age. Write $a=(U-1)^{2/3}$ and $b=(U+1)^{2/3}$. The greatest well depth over all placements and gaps is $(b-a)/\sqrt{a^2+ab+b^2}$, attained at $R=\sqrt{ab(a+b)}$. This follows by differentiating the difference of the two axial inverse square roots. Consequently the angular separation of two equal-speed launches can never exceed 13.80346° in this binding sector at speed three. The largest angular allowance occurs at gap 4.05327; the largest solid-angle probability occurs at the slightly different gap below.

To see uniqueness of the maximum, put $z=R^2$, $X=z+A$ and $H=\sqrt{X^2+4z}$. Direct differentiation shows that the sign of $d(4U^3 R^2P')/dR$ is the sign of $A-z[2-X/(H+X)]$. This sign is positive for $z\le A/2$ and negative for $z\ge2A/3$. Between those bounds, $z/X^2$ increases strictly, so the subtracted term increases strictly. Thus $R^2P'$ first rises and then falls, starting at zero and approaching a strictly negative limit. Its unique zero at positive $R$ gives the maximum. Interval bisection puts it at $R=4.03163000722\ldots$ with $P=0.00055737856005\ldots$.

**Reproduction.** The [angular calculation and direct path instrument](../../../../../scripts/braid-program/smooth-isotropic-fast-pair.py) checks the formula against numerical solid-angle integration and checks the winding integrator on an independently known circle. Run <code>--controls</code> first, then <code>--count 67108864 --seed 881724 --out DRAW</code>. The same independent velocity draws are reused across gap values. The sampling code uses actual Cartesian normal vectors, separate from the scalar angular integral. Use <code>--trace DRAW --gap 4 --end 4096 --out PATH</code> or change the gap to 0.0625 for the second trajectory. Local records are under <code>.local-data/smooth-six-hour/pair/isotropic-speed-three*</code>. A missing reception along a predicted two-ray orbit, a false angular-momentum exclusion, or a mismatch with the independent solid-angle quadrature would change the corresponding claim.

## Independent speed magnitudes

Giving both members independent speed magnitudes as well as independent directions further suppresses very close winding launches. Draw each speed uniformly on $[2.5,3.5]$. With leader speed $U$, trailer speed $v$, and $L=\sqrt{-2V}$, their angular acceptance is now $[L^2-(U-v)^2]_+/(4Uv)$. The one-way dynamics remain consistent because $|V|<2/(U+1)$ throughout the two-ray cone, hence $U-\sqrt{4/(U+1)}>1$ over the selected band. Permanent winding follows for accepted directions except a zero-measure alignment.

**Derived scaling.** Given $U$, the contributing speed interval is $|U-v|<L$. For small $L$, averaging the angular acceptance over that interval gives $L^3/(3U^2)$ to leading order for the unit-width distribution, away from its endpoints. Endpoint truncation affects a set of $U$ of width $O(L)$ and leaves the leading integrated scaling unchanged. In a fixed nondegenerate direction inside the cone, $L$ is proportional to $R$ at small separation and to $1/\sqrt R$ at large separation. The coefficients are bounded uniformly across the compact speed band and angular domain, with zero contribution continuously at the cone boundary. The total probability therefore scales as $R^3$ near coincidence and as $R^{-3/2}$ far away. This extra speed-matching condition explains the stronger suppression compared with the equal-speed case.

**Measured and numerically integrated.** The [speed-band calculation](../../../../../scripts/braid-program/smooth-isotropic-speed-band.py) integrated over both speeds and the leader angle, and separately drew 67,108,864 independent Cartesian velocity pairs. At gap 4 the predicted fraction was 0.00039493 and 26,329 draws qualified. At gap 1/16 the predicted fraction was $3.50\times10^{-8}$, or 2.35 expected draws, and the sample contained zero. The computed peak was near gap 3.85 at about one in 2,529. Changing quadrature orders from 96 to 144 changed none of the tabulated probabilities by more than $2.1\times10^{-12}$. Run this script first with <code>--controls</code>, then with <code>--count 67108864 --seed 3178026 --out RECORD</code>.

## Reading a weakly bound launch in the EOM solver

**Measured.** At initial separation 1/16 the exact conserved relative energy of the sampled winding pair was $-0.000289385$. The [EOM comparison](../../../../../scripts/braid-program/smooth-isotropic-pair-eom.py) advanced its full Cartesian histories to time 32. Evaluating relative energy from the returned point states gave $+0.0018122$, $+0.0007594$ and $+0.0002345$ at steps 1/16, 1/32 and 1/64, then $-0.00002757$ and $-0.00015851$ at 1/128 and 1/256. The maximum coordinate discrepancy against independent integration of the two exact rows fell from 0.04326 to 0.002697 across those refinements. At separation four, the sampled pair retained a negative energy sign on all three tested steps from 1/16 to 1/64. Weak binding requires an energy error smaller than the binding margin to infer its sign from a numerical endpoint. The probability calculation uses the initial analytical criterion.

## How launch speed changes the preferred distance

For a common release speed $U>1$, let $M(U)$ be the deepest well over all separations and orientations as calculated above. Define $e_* = \min(0,(U-1)^2/2-M(U))$. A sufficient condition for permanent winding is $E<e_*$ with nonzero axial angular momentum. Indeed relative kinetic energy is bounded above by $E+M(U)$. The trailer’s velocity along the leader’s direction therefore stays above wake speed. Negative energy confines the trailer strictly behind the leader, inside its two-arrival cone. These projections exclude reverse and self arrivals, including the incoming affine histories. At speeds below the threshold this construction selects the part of the potential well deep enough to maintain all the required projections.

**Derived angular law.** With the same independent isotropic velocity directions, the sufficient fraction is
$$
P_*(R,U)=\frac{1}{2U^2}\int_{\sqrt{U^2-1}/U}^1
\big[G(d_s)-G(d_l)+e_*\big]_+\,d\mu .
$$
Here the subscript plus denotes the positive part. The extra margin in this initial-data test ceases to reduce the angular fraction at $U=1.91252256\ldots$, where $(U-1)^2/2=M(U)$. The left side increases strictly, while the right decreases strictly because the ratio $(U+1)/(U-1)$ of the axial ages decreases.

**Measured by numerical quadrature and an independent Cartesian sample.** Among the tested speeds the largest fraction was about one in 173, for speed 1.91252 and gap 2.35554. At a given speed, the distance below numerically maximizes this sufficient fraction. The same 8,388,608 independently drawn direction pairs were used at all five speeds. Every counted launch passes the all-time criterion. Other binding histories can exist.

| Common speed | Preferred separation | Predicted fraction | Count in the sample |
| ---: | ---: | ---: | ---: |
| 1.5 | 1.668 | 0.1862% | 15,513 |
| 1.8 | 2.171 | 0.4835% | 40,566 |
| 1.91252 | 2.356 | 0.5786% | 48,539 |
| 2 | 2.497 | 0.4564% | 38,350 |
| 3 | 4.032 | 0.05574% | 4,648 |

**How far apart can the velocity directions point?** Maximizing the energy allowance over gaps gives $U^2(1-\cos\theta)<\min(M(U),(U-1)^2/2)$. Below the crossover the allowable angle is bounded by $2\arcsin((U-1)/(2U))$, which increases with $U$. Above it the ratio $M(U)/U^2$ decreases. The supremum over this sufficient winding sector is therefore **27.60374°**, reached as a limit near gap 2.39128 and the crossover speed. A slight displacement off the axis permits nonzero axial angular momentum arbitrarily close to this bound.

**Measured path at 26.92°.** The first qualifying draw above 26.5° in the crossover-speed sample was draw 18,014, initially at gap 2.35554. Through time 32,768, direct integration of the Cartesian reception contributions measured 26.26 turns and seven returns to pericenters between 2.219 and 2.296. The eight apocenters lay between 189.60 and 189.80. Thus an apparent separation by roughly eighty times the initial gap was followed repeatedly by a close return. The conserved value is $E=-0.00988146\ldots$. Writing the current physical gap as $s$, the potential depth satisfies $G(d_s)-G(d_l)<1/d_s-1/d_l\le 2/s$ throughout the cone. The gap therefore stays below 202.41 for the entire future. The measured turning distances describe the stated interval. The same instrument first reproduced one exact circular turn and the known inward and outward turning times of a separate oscillator. To replay the path, use `--trace DRAWS --end 32768 --out PATH`.

![End and side views of the winding pair and its repeated close returns](../../../../../content/assets/images/codex-generated/smooth-wide-pair-return.png)

**High-speed scaling.** At gap $R=\lambda U$, use $k=\sqrt{U^2\mu^2-(U^2-1)}\in[0,1]$. Then $d\mu/dk\sim k/U^2$ and $d_{s,l}=\lambda(1\mp k/U+O(U^{-2}))$. Their potential difference is $2\lambda^2k/[U(1+\lambda^2)^{3/2}]+O(U^{-2})$, so the leading angular fraction is $\lambda^2/[3U^5(1+\lambda^2)^{3/2}]$. This profile peaks at $\lambda=\sqrt2$. Increasing the launch speed moves the preferred physical separation outward while narrowing the solid angle sharply. At speed 32 the numerical peak occurs at gap 45.236, close to $32\sqrt2$.

**Near wake speed.** Put $\delta=U-1$ and choose the axial optimum $R=\sqrt{ab(a+b)}\sim2^{2/3}\delta^{1/3}$ from the deepest-well calculation. At $\mu=1$ the available relative kinetic energy is $\delta^2/2$. Moving inward from this orientation decreases the well depth at rate asymptotic to $R^2/4+\delta/R\sim2^{1/3}\delta^{2/3}$ per unit $1-\mu$. The contributing range of $1-\mu$ is thus of order $\delta^{4/3}$. Integrating the leading triangular profile gives $P_*\sim\delta^{10/3}/(16\,2^{1/3})$ at this gap. This suppression concerns the identified one-way sector.

The [speed-dependent calculation](../../../../../scripts/braid-program/smooth-isotropic-drift.py) checks its rationalized ages, integral and speed-three peak against the original closed form. Run `--controls` first, then `--out RECORD` for the distance curve and `--sample 8388608 --seed 1927561 --out DRAWS` for the Cartesian check. The sample evaluates the actual vector directions against the two affine ages and energy ceiling.

The general EOM point solver also evolved the 26.92° example to time 32. At step 1/16 its endpoint energy was $+0.0046734$, reversing the exact negative sign. At 1/64 and 1/256 it gave $-0.0063898$ and $-0.0090172$. The maximum Cartesian coordinate errors against the independent retarded-row integration were 0.50918, 0.12362 and 0.03069 respectively. The earlier shared EOM comparison accepts `--example wide` with the direction sample as input.

## How many pairs never exchange a reception?

**Derived.** With the same complete affine preparations, the chance that neither member ever receives from the other after release is independent of their initial separation $R>0$. They then continue along their original straight lines and separate to infinity. This alternative is common. At speed three its probability is 60.6061%. At speed 1.91252 it is 38.6346%. At either speed, the remaining launches outside this straight-line class and the proven winding subset can have other outcomes.

Until the first mutual reception, both trajectories must coast. Write $\mathbf q(t)=\mathbf q_0+(\mathbf v_2-\mathbf v_1)t$. In relative coordinates the two reception cones have axes $-\mathbf v_1$ and $+\mathbf v_2$ and half-angle $\beta=\arcsin(1/U)$. Scaling $\mathbf q_0$ by a positive factor and scaling time by the same factor leaves the angular path of $\mathbf q$ unchanged. The initial separation can change when a first encounter occurs, although it cannot change whether the affine paths reach either cone.

Both cone axes make the same angle $\alpha$ with the relative velocity. Write $s=\cos\alpha=\sin(\theta/2)$, where $\theta$ is the opening between the release velocities. For independent directions $s$ has density $2s$ on $[0,1]$. If $\alpha<\beta$, the eventual relative direction lies inside both cones. Otherwise, the direction of $\mathbf q(t)$ travels along a fixed meridian toward the relative velocity. Choose its azimuth $\varphi$ relative to the transverse projection of the closer cone axis, reflected into $[0,\pi/2]$. That meridian intersects the cone for $\varphi<\varphi_*=\arcsin(\sin\beta/\sin\alpha)$. Its first intersection as measured from the relative-velocity axis has polar angle
$$
\gamma_-=
\operatorname{atan2}(\sin\alpha\cos\varphi,\cos\alpha)
-\arccos\!\left(\frac{\cos\beta}{\sqrt{\cos^2\alpha+\sin^2\alpha\cos^2\varphi}}\right).
$$
The ray encounters the cone if its initial polar angle exceeds $\gamma_-$. Averaging over the independent isotropic separation direction gives the conditional encounter probability $p(s)=(2/\pi)\int_0^{\varphi_*}(1+\cos\gamma_-)/2\,d\varphi$. The probability of perpetual mutual silence is $\int_0^{\cos\beta}2s[1-p(s)]\,ds$. The parallel, coeval and exact tangent cases have zero measure in this ensemble.

The [angular and Cartesian checks](../../../../../scripts/braid-program/smooth-isotropic-no-reception.py) use separate geometries. The Cartesian sampler maximizes each cone's quadratic over the entire eligible half-line. In 4,194,304 independent releases, 2,543,355 never exchanged a reception at speed three and 1,622,822 remained mutually reception-free at speed 1.91252. Run `--controls` first, then `--count 4194304 --seed 6921341 --out RECORD`. Permanent winding depends on the chosen weakening law. Perpetual mutual silence on these affine paths already follows from the wake geometry.
