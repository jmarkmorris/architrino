# Permanent breathing after the second forward self reception

Take the [universal smooth spatial response](../../equation-variants/smooth-short-range/definition.md) with sharp reception times and $K=c_f=\ell=1$. Two opposite members coast at $W=0.995$ for their entire prescribed past, with positions $x_0=Wt$ and $x_1=6+Wt$ for $t\le0$. The following all-time statement uses inequalities on the freely evolved history through $T=15$. The [validated finite prefix](subwake-formation-translating-breather-2026-11-23.md) verifies these inequalities on the actual solution, including both increasing-speed self receptions and the exchange of positions. In the outgoing geometry member 0 leads, having overtaken member 1. Write $D=x_0-x_1$, $p=\dot D$, $u=\dot x_0$, $j=1-W=0.005$, $z=x_0-Wt-6$, $f(r)=r/(1+r^2)^{3/2}$ and $g(r)=1/\sqrt{1+r^2}$. A forward front coordinate is $x_i(s)-s$.

## Sufficient entrance bounds

On $[0,4]$ the leader's front stays below 7. Its speed is above one on $[4,15]$ and above 2.15 on $[7,15]$, with $z(7)>3.4$ and front above 9 at time 7. The trailer's front is below 7 up to $9.375$ and both fronts are below 13 up to that time. From $9.375$ to 15 both speeds exceed one and the leader is ahead. At 15 the trailer's front exceeds 14, $z>12.85$, $2.16<u<2.18$, $0.8<D<9$ and $|p|<0.75$. Finally suppose
$$
-0.274<E(15)<-0.222,\qquad E=p^2/2+V_u(D),\qquad
V_u(D)=g(D/(u-1))-g(D/(u+1)).
$$

## Root counts and speed

For each receiver after time 15 both pre-release affine sources give a single forward-normal root. Their ages are $(x_i-Wt)/j$ and $(x_i-Wt-6)/j$, both older than time zero since both receiver fronts exceed 6. The bounded early fronts cannot reach either receiver from any $0\le s\le9.375$. Indeed $x_i(t)-t>x_k(s)-s$ already places the present receiver strictly ahead of the forward edge. On subsequent segments where both forward coordinates increase, a member cannot receive from its own past. The trailer cannot send a recent hit to the leader because it lies behind. The trailer receives two further simple hits from the recent leader, with source ages $d_\sigma$ given by
$$
x_0(t)-x_0(t-d_\sigma)-\sigma d_\sigma=D(t),\qquad \sigma=+1,-1 .
$$
These equations each have a strictly increasing left side with $d_\sigma$. With $u>2.15$ their solutions have age less than $M=8$ for $D<9$. A recent solution extending into $[7,9.375]$ would still be counted only once. Its existence in the last eight units and exclusion by early fronts together imply it lies after the excluded history. For the leader alone the two-ancient-root count already holds from time 7. Its front then exceeds every front before 4 on its own path and before 9.375 on the trailer's path. From 4 its own front increases, and from 9.375 the trailer's increasing front is strictly behind it. These arguments also exclude backward-normal hits whenever the receiver is ahead of the forward edge. Thus, with the bounds continued, the leader has two old rows and the trailer four rows. The two self rows enter with exactly the same response as the four partner rows.

The leader obeys
$$
\dot u=\{f((z+6)/j)-f(z/j)\}/j<0,\qquad
|\dot u|\le0.06/z^3 .
$$
The coefficient follows from $|f'(r)|\le2/r^3$ and the six-unit separation between old source sites. On a continuation with $u>2.15$, $z(t)\ge12.85+1.15(t-15)$ for $t\ge15$ and $z(t)\ge3.4+1.15(t-7)$ from 7. The total speed decrease after 15 is bounded by $0.06/(2\cdot1.15\cdot12.85^2)<0.00016$. This closes the assumed lower speed bound. Integrating with respect to $z$ also gives the independent first integral
$$
(U_\infty-W)^2=(u(15)-W)^2+2[g((z(15)+6)/j)-g(z(15)/j)] .
$$

## Trapping the relative motion

The two recent rows give $f(d_+)/(u(t-d_+)-1)-f(d_-)/(u(t-d_-)+1)$ in the relative acceleration. When the emitter speed equals its present value throughout each flight this equals $-\partial_D V_u$. For a varying speed, each flight samples a speed within
$$
\eta(t)=0.48/[3.4+1.15(t-15)]^3
$$
of the current value. Write $d_\sigma=D/(\overline u-\sigma)$, where $\overline u$ is the mean over that flight. Varying the mean in the numerator costs at most $0.770\eta/(2.15-\sigma)^2$, since $|r f'(r)|\le2f(r)<0.770$. Varying the emitter speed in the denominator costs at most $0.385\eta/(2.15-\sigma)^2$. Summing over both signs gives $0.99\eta$. The sum of the absolute old-row differences on the two members is bounded by $0.12/(z-D)^3$. Also $|\partial_u V_u|<0.46$, using $r f(r)\le2/(3\sqrt3)$. Consequently throughout the continuation,
$$
|E(t)-E(15)|\le0.75\left(\frac{0.99(0.48)}{2(1.15)(3.4)^2}+\frac{0.12}{2(1.15)(12.85-9)^2}\right)+\frac{0.46(0.06)}{2(1.15)(12.85)^2}<0.01612 .
$$

For every $D>0$ the potential increases with $u$ because the derivative of $a/\sqrt{a^2+D^2}$ with respect to $a$ decreases for $a>0$. At $u=2.15$ the potential exceeds $-0.149$ at $D=0.8$, exceeds $-0.204$ at $D=9$, and its exact axial minimum exceeds $-0.368$. On the continuation $E<-0.20588$, so neither endpoint is attainable and $|p|<0.57$. The trailer's speed stays above $2.15-0.57>1$. Its front therefore also keeps increasing. All bootstrap inequalities close with strict margins. Simple root inversion and the autonomous equation for the leader then continue the motion for all future time.

The speed and energy have limits, with tails $O(t^{-2})$. At $u=2.18$ one has $V_u(3)<-0.361$, whereas the limiting energy exceeds $-0.291$. The limit is strictly above the bottom of the well and strictly below escape. The relative motion approaches a periodic orbit with distinct turning points and a definite phase. Indeed the difference from the limiting conservative acceleration on this regular compact annulus is $O(t^{-2})$. Smooth energy and phase coordinates then give an integrable phase-rate error. Together with the validated prefix this proves permanent free breathing for the stated subwake preparation.

## Independent diagnostics

The [rational cubic envelope](../../../../../scripts/eom/smooth-formation-envelope.py), applied to a reconstructed numerical history, gives $z(7)>3.63$, $z(15)=13.00547$, $D(15)=4.26693$, $u(15)=2.16543$, $p(15)=-0.41020$ and $E(15)=-0.24819$. These values describe the reconstruction. The [outward-rounded enclosure](subwake-formation-translating-breather-2026-11-23.md) independently discharges the entrance hypotheses on the actual solution. The [finite superwake preparation](finite-coast-breather-2026-11-23.md) has a different ancient ledger and supplies a second all-time trapping example.
