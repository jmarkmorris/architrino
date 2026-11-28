# Four free members prepared on two Villarceau circles

Four distinct members can wind for many periods on a single fixed ring torus under the [smooth short-range variant](../../equation-variants/smooth-short-range/definition.md) with $K=c_f=\ell=1$. At major radius $3\times10^{-8}$, a deliberately chosen phase dependence in the four preparation rates extended a measured first 1% tube-radius departure from 14,197 to 16,026 nominal periods. Every one of the four members actually travelled more than 16,025 azimuthal and poloidal turns. This finite residence applies to a specified coherent preparation with no surface support after release. It gives no permanent stability at fixed size.

## Geometry and preparation

Write the major radius as $\epsilon$ and the tube radius as $b\epsilon$, $0<b<1$. Embed planar coordinates by $E(x,y)=(\sqrt{1-b^2}x,y,bx)$. In the scaled plane set $C=(0,b)$ and $u(\theta)=(\cos\theta,\sin\theta)$. The two circles $\epsilon E(aC+u(\theta))$, indexed by $a=\pm1$, lie on the same fixed torus. Indeed the cylindrical radius in scaled units is $1+ab\sin\theta$, so its squared displacement from the major circle is $b^2$. The circles have opposite poloidal winding. The simultaneous four launch sites $aC+\sigma u(\phi)$, with polarity $\sigma=\pm1$, are distinct for $0<b<1$. Each sign has the same velocity on both circles in the leading rotating solution.

The measured comparison uses $b=1/2$, $\phi=0$ and a base angular rate of 2. In path order $(a,\sigma)=(+,+),(+,-),(-,+),(-,-)$, add to each constant-rate angle the phase modulation

$$
\eta_i\epsilon[\mu\sin(2t)+\cos(2t)-1],\qquad \eta=(1,-1,-1,1).
$$

Take the antipodal angle offset $\pi$ for each negative member. The two preparations have the same sites at release. They have distinct prehistory rates for $\mu=0$ and $\mu=-0.2146771$. Thus the comparison varies the complete source history as well as its launch derivative. After release the interaction alone decides the Cartesian acceleration. Both configurations make many turns and eventually leave the fixed torus band.

## Derivation of the launch correction

In scaled lengths $y=X/\epsilon$ the zeroth-order neutral four-member equation has the solution $y_{a\sigma}=aC+\sigma Y$, $Y=u(2t+\phi)$. Its collective oscillator obeys $Y''+4Y=0$. Expanding simple subwake delays to first order yields a correction involving $B(z)=z|z|$ and its derivative $L(z)=|z|I+zz^T/|z|$, with $L(0)=0$. This follows directly from solving $d=\epsilon|y_i(t)-y_j(t-d)|$ once and expanding the transmitter factor. For the symmetric four-member paths the center equation takes the form

$$
C''=\epsilon\left[\frac{dH}{dt}-(L(2Y)+L(2C))C'\right]+O(\epsilon^2),\qquad H=\frac{B(2C+2Y)+B(2C-2Y)}4.
$$

Writing angular average around the circle as $\langle\cdot\rangle$, the center's linear-in-time displacement per $\epsilon t$ at launch is

$$
c=2\mu(-\sin\phi,\cos\phi)+\langle H\rangle-H(\phi).
$$

At $b=1/2$ and $\phi=0$ the equal-rate center drift is $(0,0.42935418)$. Selecting $\mu=-0.21467709$ cancels this leading center drift. A second, collective contribution persists. With $w=2(-\sin\theta,\cos\theta)$, the leading driven oscillator term is

$$
F(\theta)=\left[L(2Y)+L(2C)+\tfrac12L(2C+2Y)+\tfrac12L(2C-2Y)\right]w.
$$

The resonant displacement per $\epsilon t$ is $f(\theta)=[\sin\theta\langle F\cos\theta\rangle-\cos\theta\langle F\sin\theta\rangle]/2$. For fractional tube error, project $E(ac+\sigma f)$ onto the tube normal, divide by $b$, and maximize the absolute value over all phases and four members. The [quadrature](../../../../../scripts/braid-program/smooth_sphere_six_hour_20261123/villarceau_drift.py) gives 7.4112 for equal launch rates and 6.5525 after tuning. At narrow band width $\delta$, the corresponding first-order prediction in nominal turns is $\delta/(\pi\epsilon M)$, where $M$ is this maximum. At $\epsilon=3\times10^{-8}$ and $\delta=0.01$ this predicts 14,317 and 16,193 turns. A fixed nonzero band introduces higher-order changes in the secular response. The [neutral collective energy derivation](smooth-six-latitude-sphere-windings-2026-11-23.md) also applies with the collective coefficient 4 for this four-member family in the bounded torus band. For sufficiently small radii it ensures eventual departure on a time scale of order $1/\epsilon$.

## Measured windings

The [Cartesian delay solver](../../../../../scripts/braid-program/smooth_sphere_six_hour_20261123/villarceau.py) used the true curved, variable-speed prehistories and then free dense-history Runge–Kutta evolution. The fixed torus entered only its stop and angular diagnostics after release. Controls checked the exact analytic torus equation, differentiated a variable-rate angular path, released a single member onto its tangent line, and independently inverted the two-member circular partner age. At the smallest tuned example the maximum represented speed bound stayed below $6.04\times10^{-8}$ and the minimum transmitter Jacobian exceeded $0.99999993$. The smallest measured chord between any two simultaneous members exceeded $0.99999\epsilon$.

| Major radius | Steps per nominal period | Equal launch rates, first exit | Tuned rates, first exit |
| ---: | ---: | ---: | ---: |
| $10^{-5}$ | 512 | 42.736 | 48.234 |
| $3\times10^{-8}$ | 512 | 14,197.25 | 16,025.75 |

At the smallest tuned radius a 256-step mesh gave 16,066.25 nominal periods. With 512 steps the least absolute unwrapped azimuth was 16,025.667 turns, and the least absolute unwrapped poloidal angle was 16,025.750 turns. The nominal period is $\pi$ in normalized time, independent of the major radius. The 790 initial rate/phase/mesh records and 224 additional [targeted comparisons](../../../../../scripts/braid-program/smooth_sphere_six_hour_20261123/villarceau_scaling.py) sample both coherent and mismatched preparations. The observed gain concerns the specified aspect ratio, phase and rate-change pattern. Its direct falsifier is the fixed-geometry tube error on a more accurate causal release of the same four histories. Phase and rate records (local evidence at `.local-data/smooth-six-hour/spheres/villarceau`) · Targeted refinements (local evidence at `.local-data/smooth-six-hour/spheres/villarceau-optimized`)

![Four free paths on two Villarceau circles and the effect of phase-dependent rates on tube departure](../../../../../content/assets/images/codex-generated/smooth-four-variable-rate-villarceau-windings.png)
