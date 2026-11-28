# A finite neutral four-layer checkerboard translating freely

A connected cluster of **136 members**, 68 of each polarity, can translate at speed 2 with fixed relative positions under the [smooth short-range equation](../../equation-variants/smooth-short-range/definition.md), $c_f=K=\ell=1$. It spans four distinct longitudinal planes and two transverse dimensions. Its complete reception geometry has **1,110 directed emitting–receiving pairs** and **2,220 strictly past simple arrivals** at every instant. A terminal member receives 238 arrivals, with contributions from all three upstream planes. The two terminal members can each receive an independent small three-dimensional velocity disturbance and stay confined forever while the other 134 free members follow their undisturbed paths. Independent disturbances to the coasting front plane can shear the cluster. Thus its positive rear curvature and the stability of the entire rigid shape have different answers.

## Construction and complete root geometry

Let the four planes have increasing lags $D_0=0<D_1<D_2<D_3$ behind the front plane. On sheet $k$ put sites

$$
X_{k,j,m}(t)=(2t-D_k,aj,am),\qquad q_{k,j,m}=(-1)^{k+j+m},\qquad (j,m)\in\mathbb Z^2,
$$

with transverse spacing $a=1.5$. Polarity alternates along all three grid directions. First take the complete affine histories of the infinite sheets. A source on a preceding sheet at lag difference $d=D_k-D_l>0$ and transverse distance $s$ supplies exactly two positive ages

$$
\tau_\pm=\frac{2d\pm\sqrt{d^2-3s^2}}{3}
$$

whenever $3s^2<d^2$, and none for $3s^2>d^2$. A source abreast of or behind the receiver supplies no positive age, including the receiver's own affine history. The equality case is absent from the interval-checked construction. Each receiving member can consequently see only a finite number of upstream sites. At open cone margin there is no tangent arrival and no distant summation prescription is necessary.

In the translating coordinates of a receiver write $D$ for its lag and $Y,Z$ for its lateral displacements. For an upstream source whose nominal coordinates are $(D_l,y,z)$ let $V(d,s)=(1+\tau_+^2)^{-1/2}-(1+\tau_-^2)^{-1/2}$, with $d=D-D_l$, $s=\sqrt{(Y-y)^2+(Z-z)^2}$. On the two-root chart, the vector sum of its two received contributions equals minus the gradient of $-q_iq_jV$ in $(D,Y,Z)$. This compares the actual per-hit Cartesian accelerations with a scalar antiderivative for affine sources. It adds no response rule. Summing over the finite visible set gives a potential $W_k$. Reflection in the two transverse coordinate planes makes both transverse derivatives zero at the centered site, and quarter-turn symmetry makes its transverse Hessian isotropic. Every site in one sheet has the same signed relative environment.

The [outward-rounded calculation](../../../../../scripts/lattice-research/smooth-moving-four-layers.py) brackets each successive zero of $\partial_D W_k$ with opposite strict endpoint signs while all previous equilibrium coordinates remain in their certified intervals. It verifies positive derivative on the initial bracket, encloses its zero, and checks every cone discriminant on the indicated perturbation boxes. The entries below are rounded. Each listed eigenvalue is positive and the last two are equal.

| Receiving sheet | Absolute lag $D_k$ | Upstream source counts, front to back | Axial Hessian eigenvalue | Each transverse eigenvalue |
| ---: | ---: | --- | ---: | ---: |
| 1 | 11.222450841626074 | 61 | 0.356599449 | 0.533295739 |
| 2 | 12.898278341668903 | 69, 1 | 0.106435783 | 0.261034680 |
| 3 | 15.229041777149327 | 109, 9, 1 | 2.051367868 | 3.351211546 |

The thickest full lag enclosure has radius below $10^{-38}$. For an independent check the numerical instrument bracketed each root on both sides of the cone polynomial's minimum, summed its actual signed vector contributions, and took Cartesian finite differences. In the three rows above the maximum residual component was below $8\times10^{-16}$ and the largest absolute Hessian entry discrepancy below $2.7\times10^{-9}$. The smallest measured $|1-n\cdot V_{\rm emit}|$ at the nominal final member was $0.14588$. Before these cases, the instrument recovered both closed-form ages and the signed axial row for a single speed-two leader at lag 3, and the previously derived [nine-source bilayer](smooth-moving-bilayer-2026-11-23.md). Interval and direct-row receipts (local evidence at `.local-data/smooth-six-hour/lattice/four-layers/certificates.json`)

## Removing all but 136 members

Retain the two terminal sites with transverse indices $(0,0)$ and $(1,0)$. For each retained site include every upstream site visible to it. Repeat from sheet 3 to sheet 1. There are only three possible ancestral steps and each source list is finite. By construction every retained receiver has its complete original incoming set. Omitted sites do not accelerate any retained member, and re-evaluating the free equation therefore gives exactly the same translating paths. The two terminal members share upstream sources, so the underlying reception graph is connected. Reflection $j\mapsto1-j$ preserves this retained graph and reverses its polarity. It fixes no site and proves exact neutrality in each of the four planes separately.

| Sheet, front to back | Members retained | Positive / negative | Directed incoming pairs |
| ---: | ---: | ---: | ---: |
| 0 | 120 | 60 / 60 | 0 |
| 1 | 12 | 6 / 6 | 732 |
| 2 | 2 | 1 / 1 | 140 |
| 3 | 2 | 1 / 1 | 238 |
| **Total** | **136** | **68 / 68** | **1,110** |

The longitudinal thickness is 15.2290, about 10.15 transverse spacings. The integer indices of every retained member are in the certificate (local evidence at `.local-data/smooth-six-hour/lattice/four-layers/certificates.json`). This construction distinguishes a genuine finite free solution from a finite patch whose omitted exterior changes its accelerations.

## Which disturbances remain bounded?

When all upstream paths stay affine, the receiver's autonomous comoving equation is $u''=-\nabla W_k(u)$, where $u$ denotes its three-component displacement. The two-arrival expressions are differentiable on the checked cone cell. A second, explicit interval Hessian calculation gives lower bounds on the entire coordinate cube of half-width $b$. For its enclosed ball the boundary value exceeds the central minimum by at least $\lambda b^2/2$. A member starting at its center with relative speed below $b\sqrt\lambda$ cannot reach that boundary. The conserved quantity here follows directly by differentiating $|u'|^2/2+W_k(u)$.

| Sheet | Half-width $b$ | Uniform lower eigenvalue, rounded down | Guaranteed central launch speed, rounded down |
| ---: | ---: | ---: | ---: |
| 1 | 0.002 | 0.17229 | 0.0008301 |
| 2 | 0.010 | 0.04923 | 0.002218 |
| 3 | 0.002 | 0.23833 | 0.0009764 |

For the two terminal sites these bounds hold for independent disturbances simultaneously. The disturbed longitudinal velocities stay above one by the same energy inequality. A terminal emission cannot reach an upstream receiver while the lag order is preserved. Between terminal sites, a possible positive age would satisfy $h\le2b$ by longitudinal projection, whereas the transverse gap is at least $a-2b>2b$. The same reasoning forbids self hits by the strict forward projected speed. An affine incoming prefix from a perturbed launch velocity also has no terminal-to-terminal hit: for a past emission its longitudinal difference gives $h\le b/(1-v)$ and its lateral gap exceeds $a-b-vh$ for relative speed bound $v<0.0009765$. Thus the full source census and both energy inequalities persist. Displaced launches with sufficiently small total relative energy also qualify on compatible incoming histories.

There is a separate linear result when the front paths remain affine but **all three receiving planes** can be disturbed. The complete linearization is triangular in sheet order. Each receiver has its own three-component oscillator, and variations in an upstream site enter only through delayed positions and velocities at fixed equilibrium ages. The coefficients are constant, since every equilibrium source is affine and every separation and root is fixed. There is no within-sheet coupling. The square roots of the two distinct Hessian eigenvalues on each sheet are its two intrinsic frequencies. The three pairs of frequencies are spectrally disjoint, as established by their enclosures in the first table. After the finite input histories have flushed, the first receiving layer contains just its own two frequencies. Each next layer receives bounded sinusoidal terms at the earlier frequencies, and solving its inhomogeneous oscillator adds only its own distinct frequencies. Induction gives bounded linear response for all these layers with fixed fronts, including velocity disturbances of the middle sheets. Nonlinear confinement of all three simultaneously disturbed receiving planes remains open.

The whole free array with unrestricted front disturbances fails Lyapunov stability of the rigid shape. For as long as all histories stay in small position and velocity neighborhoods of the reference, no rear or same-plane source can reach a front member. For the same-plane case the putative age is at most twice the allowed position deviation and the transverse spacing exceeds that bound. A uniformly forward velocity excludes a front member's strictly past self hits. Give one front member an arbitrarily small extra transverse velocity directed away from its neighbor, allowing a smooth small preparation change ending with this velocity. Its acceleration is zero until some member leaves the chosen neighborhood. A neighboring undisturbed leader likewise continues straight. Their separation changes linearly and eventually exceeds any fixed small spacing tolerance. This also measures shear after quotienting out common translation and rotation. It does not establish a nonlinear instability of the rear layers when the front histories are fixed.

## Free evolution with the EOM solver

The ordinary EOM point profile evolved all 136 members, without an imposed surface or copied upstream paths. At the rounded equilibrium it followed rigid translation through one time unit, step 0.05, with maximum displacement from the nominal paths below $1.69\times10^{-11}$. A second trial gave one terminal member relative velocity $(0.00012085,-0.00024170,0.00028198)$ in lag and transverse coordinates. An independent free integration of its 238 signed vector arrivals supplied the reference. Through time 2 the EOM maximum terminal trajectory discrepancy was $1.93\times10^{-5}$ at step 0.1 and $9.23\times10^{-6}$ at step 0.05. At the finer mesh the disturbed member moved 0.0002261 from its nominal site and the maximum departure of every other member was below $4.64\times10^{-11}$. The EOM results have ordinary point grade. The all-time terminal trapping statement follows from interval curvature and the causal geometry. EOM and independent trajectory records (local evidence at `.local-data/smooth-six-hour/lattice/four-layers/eom.json`)

## Four uniform layers with alternating polarity

If the sign is required to be uniform within each infinite sheet, choose $q_{k,j,m}=(-1)^k$ and $a=2.5$. This stack is neutral per four-member column. The same certified calculation gives $D_1=8.050498495985$, $D_2=15.577860964507$, $D_3=18.892790274116$. The respective lists of active source counts are $(9)$, $(37,9)$ and $(61,21,1)$. The respective axial and transverse eigenvalue pairs are $(0.065856,0.165965)$, $(0.046294,0.098292)$ and $(0.032941,0.130728)$. All are positive. The strictly positive terminal cube bound here is $0.01520$ on half-width 0.002. Like the alternating checkerboard it is four free layers with genuine interlayer receptions. The 136-member neutral cut above uses alternating transverse signs to enforce exact finite neutrality. Uniform-sheet enclosure in the same receipt (local evidence at `.local-data/smooth-six-hour/lattice/four-layers/certificates.json`)
