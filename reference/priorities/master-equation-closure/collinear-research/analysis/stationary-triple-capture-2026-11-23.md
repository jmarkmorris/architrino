# A pair can remain trapped while a third member recedes

Consider three architrinos initially stationary on a line with positions $0,3/16,95/16$ and polarities $(+,+,-)$. At time zero release them under the smooth short-range sharp-arrival variation with $K=c_f=\ell=1$. The [full spatial integrator](../../../../../scripts/collinear-research/smooth-spatial-formation.cpp) finds that member 1 goes to the right while members 2 and 0 depart together to the left. Member 2 leads and member 0 oscillates behind it. These are three freely evolved members with a stationary prescribed past. The following theorem gives checkable sufficient entrance conditions for that fate. A [separate interval integration](stationary-triple-prefix-2026-11-23.md) verifies the actual finite entrance and closes the all-time result for this stationary release.

## A complete outgoing ledger

Use the reflected coordinate $y=-x$, so the translating bound pair travels to the right. Write $L=2$, $B=0$ and $C=1$, $D=y_L-y_B$, $p=D'$, $u=y_L'$. The stationary source sites are $0,-3/16,-95/16$. Set $T=256$. The following strict inequalities suffice.

* On the early history $0\le s\le128$, every forward coordinate $y_i(s)-s<90$ and every backward coordinate $y_i(s)+s>-170$.
* On $[128,T]$, $y'_L,y'_B>1$, $y'_C<-1$, $y_L>y_B>y_C$. At time 236 the leader has $y_L>438$ and its speed exceeds 2.25 from there through $T$. At $T$, $y_L>487$, $y_C<-560$, $2.27<u<2.32$, and $-2.30<y'_C<-2.23$.
* At $T$, $0.45<D<24$, $|p|<0.77$ and $-0.125<E<-0.110$, with $E=p^2/2+V_u(D)$ and $V_u(D)=(u-1)/\sqrt{(u-1)^2+D^2}-(u+1)/\sqrt{(u+1)^2+D^2}$.

The rightward pair is ahead of every wake from the early interval. Its forward coordinate subsequently increases. The leftward member is beyond every early wake in the other direction and its backward coordinate decreases. Thus each member receives one ancient hit from each of the three resting sources, including itself. On the recent segments the leader and the leftward member receive no further hits. The trailing bound member also receives two leader hits of opposite normals, with ages $d_\sigma$ uniquely specified by $y_L(t)-y_L(t-d_\sigma)-\sigma d_\sigma=D(t)$. A longitudinal leader speed above 2.25 gives $d_\sigma<20$ for $D<24$. In particular the required source velocity is available on the stated buffer. On the leader alone the ancient-only count already holds from 236, since its forward coordinate then exceeds 90, later points on the forward trailer are behind it, and the leftward member's forward edge decreases on the late interval. The nine ancient rows and the two recent leader rows give eleven directed positive-delay arrivals. Wakes are never deleted at launch.

## An integrable bound on all later disturbances

Let $f(r)=r/(1+r^2)^{3/2}$. For any member outside the three stationary sites, the magnitude of the signed sum of its ancient rows is bounded by $1/d^2+2(95/16)/d^3$, where $d$ is its distance to the nearest old site. Pairing one positive and one negative source leaves a single $f$ and a difference of $f$ values. Use $f(r)\le1/r^2$ and $|f'(r)|\le2/r^3$. For $d>400$ the bound is below $1.04/d^2$.

Bootstrap $2.25<u<2.34$, $y'_C<-2.20$, $0.45<D<24$ and $|p|<0.77$. After $T$ the leader's distance to the old sources exceeds $487+2.25(t-T)$ and the trailer's exceeds $463+2.25(t-T)$. The leader's change of speed is bounded by $1.04/(2.25\cdot487)<0.001$. The leftward member's nearest old site is farther than $554+2.20(t-T)$ and its total speed change is below $0.001$. Both speed margins persist.

At either recent emission the difference between the leader's speed and its current value is below $\eta(t)=20(1.04)/[438+2.25(t-T)]^2$, using the leader bound from 236. The [two-normal comparison](smooth-capture-tail-2026-11-23.md#trapping-the-relative-motion) bounds the resulting relative acceleration error by $1.155[(1/1.25)^2+(1/3.25)^2]\eta<0.85\eta$. The sum of the two absolute ancient accelerations in the pair is bounded by $2.08/[463+2.25(t-T)]^2$. Finally $|\partial_u V_u|<0.427$. Integrating the derivative of $E$ now gives
$$
|E(t)-E(T)|\le0.77\left(\frac{0.85(20)(1.04)}{2.25(438)}
+\frac{2.08}{2.25(463)}\right)+\frac{0.427(1.04)}{2.25(487)}<0.01576.
$$

Thus $-0.14076<E<-0.09424$. The potential increases with $u$. At $u=2.25$ it exceeds $-0.050$ at $D=0.45$, exceeds $-0.083$ at $D=24$, and its minimum exceeds $-0.351$. Neither gap boundary can be reached and $|p|<0.72$. The trailer's forward velocity stays above one. This closes every geometric and velocity hypothesis. The limiting potential has minimum below $-0.32$, as seen near $D=3$ throughout the allowed speed range. Both speed and comparison energy tend to limits because their derivatives are integrable. The limiting relative energy is strictly between minimum and escape. Every time-translated limit lies on the corresponding regular periodic curve, so the gap continues to oscillate with distinct limiting turning points. This bound allows the phase to drift relative to a fixed periodic reference.

## An earlier entrance with larger admissible errors

The same conclusion follows from measurements at $T=95$ with wider tolerance on relative energy. Write $h=t-T$, use the same reflected coordinates, and assume all the following strict inequalities for the finite prefix.

* During $0\le s\le80$, every $y_i(s)-s<10$ and every $y_i(s)+s>-100$. On $[80,T]$ the order is $y_L>y_B>y_C$, both pair speeds exceed one, and $y_C'<-1$.
* On $[75,T]$ the leader receives only the three stationary-past rows, $y_L\ge70$ and $2.15<y'_L<2.45$. At $T$, $y_B-T>10$, $y_C+T<-100$, $y_L>113$, $y_C<-196$, $2.20<u<2.40$ and $-2.32<y_C'<-2.20$.
* At $T$, $0.22<D<19$, $|p|<0.85$ and $-0.17<E<-0.075$.

Bootstrap $2.15<u<2.45$, $y_C'<-2.10$, $0.22<D<38$ and $|p|<0.85$. The strict fronts exclude every early emission after $T$. The later order and speed signs leave the same eleven directed rows. To avoid assuming that a recent ray starts in an earlier uncontrolled region, its age satisfies $d\le\min(38,19+0.85h)/1.15$. Indeed, at the backward endpoint of that trial interval the integrated speed excess of the leader is already at least the gap. The trial emission time exceeds 78.47 for all $h\ge0$. The known $[75,T]$ buffer therefore suffices.

For either recent ray let $a(s)=u(s)-\sigma\in[m,M]$, $\sigma=\pm1$, and $\bar a=D/d$ its time average during the flight. The row magnitude is $f(D/\bar a)/a(t-d)$. Write $A$ for an upper bound on $|u'|$ during this flight. The difference between the terminal and emission speeds is at most $dA$ and the difference between the terminal and mean speeds is at most $dA/2$. For $f(z)=z/(1+z^2)^{3/2}$, $zf(z)<0.385$ and $|zf'(z)|\le2f(z)$. For any intermediate scale $z=D/a$, $d/z\le M/m$. First replacing the inverse emission speed, then differentiating $f(D/a)/a(t)$ with respect to its argument $a$, bounds the total discrepancy from $f(D/a(t))/a(t)$ by

$$
\frac{0.385(1+M/m)}{m^2}A.
$$

Summing the two coefficients gives less than 0.740. Every relevant ancient sum is bounded by $1.18/b^2$ at distance $b\ge70$ from its nearest stationary source. The trailer distance after $T$ exceeds $75+2.15h$, the leader exceeds $113+2.15h$, and the escaping third member has distance exceeding $190+2.10h$. Along either recent emitter interval, the least leader distance is bounded below by $\max(70,32.04+2.15h)$, using the maximum flight age and maximum leader speed. Integrating these inverse squares bounds the accumulated supremum of $A$ by 0.01210, the total absolute ancient acceleration in the bound pair by 0.01218 and the change in leader speed by 0.00486. The escaping member changes speed by less than 0.0030. For $|\partial_u V_u|<0.46$ this gives

$$
|E(t)-E(T)|<0.85[0.740(0.01210)+0.01218]+0.46(0.00486)<0.02021.
$$

Thus $-0.19021<E<-0.05479$. At the lower allowed leader speed the potential is greater than $-0.016$ at $D=0.22$, greater than $-0.053$ at $D=38$ and greater than $-0.368$ everywhere. Its value increases with $u$. The gap cannot exit and $|p|<0.792$. Both speeds and all front inequalities persist. At $D=3$ the potential is below $-0.319$ throughout the speed interval, keeping the limiting orbit strictly above its minimum. This proves permanent nonconstant oscillation whenever the finite prefix meets these conditions.

## What the simulations establish

The [stationary-triple survey](../../../../../scripts/collinear-research/smooth-three-rest.py) used every simple self and partner reception, integrated over finite receiver panels, and stopped at unresolved descending speed events. The independent controls were the analytic symmetric resting triple, an expanding like-polarity triangle, a stationary per-pair impulse, and the explicit integrated response when two finite-age roots are born at a moving-source tangency. At the dyadic initial positions above, steps $1/128,1/512,1/2048$ reach $T=256$. The two finest values of $u(T)$ were 2.29972 and 2.30155, and their energies were $-0.11566$ and $-0.11519$. The finest sampled histories give a maximum forward coordinate of 70.83 and a minimum backward coordinate of $-153.19$ through time 128. On the $1/512$ run, continued to 1024, the late pair gap ranged from 0.78 to 16.78 while the third member reached a separation above 4,500. Different meshes can accumulate substantial period error, particularly near the first event. A validated prefix through the entrance, including all singular passages, is needed to turn these numerical observations into an all-time theorem for this particular stationary release.
