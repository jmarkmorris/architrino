# Master Equation

This chapter answers the first dynamics question: given [architrinos](../foundations/architrino.md)—primitive pointlike entities carrying polarity—moving in [absolute time](../foundations/absolute-time.md) through the [Euclidean void](../foundations/euclidean-void.md), what exactly makes one of them accelerate? The answer is the delayed, receiver-local law used throughout the dynamics branch. It defines what counts as a causal hit, how path history selects the active emission events, and how those hits sum into the acceleration of the receiver.

The [Architrino](../foundations/architrino.md) chapter supplies the complete primitive-entity ontology; this chapter begins where ontology becomes motion. A causal wake is not a vague field surrounding a transmitter; it is the expanding path-history record emitted by an architrino. A causal hit occurs when one such wake intersects a receiver event. At that intersection, the receiver samples a line-of-action acceleration contribution whose magnitude is set by the density of emitted causal surfaces at the receiver event.

The chapter is long because it plays several roles at once: foundational law, theorem spine, analytic benchmark source, and numerical reference. The opening establishes the causal geometry and canonical equation. Later sections develop the delay differential equation form, self-hit structure, analytic regimes, and the energy-symmetry-conservation interface needed by binaries, Noether braids, effective geometry, and quantum closure.

## Foundations and Causal Geometry

### Purpose and Scope

This document presents the **Master Equation of Motion (EOM)** governing the lawful evolution of all architrinos in the Euclidean void and absolute time. It is the microscopic dynamics input for later closure programs: assemblies, effective continuum descriptions, observer-level geometry, quantum behavior, and gravity must be recovered from this law only after the corresponding assembly, coarse-graining, and validation burdens are met. The chapter keeps $c_f$ explicit in formulas; setting $c_f=1$ is a nondimensional convention, not a change in the causal law.

Proper time $\tau$ does not exist at this layer. The EOM is integrated exclusively over absolute substrate time. For one causal hit, $T_t$ is the transmitter emission time and $T_r$ is the receiver reception time, with $T_t<T_r$. Bare $T$ remains the generic absolute-time parameter only where the discussion is not distinguishing the two events. Clock readouts, time-dilation language, and effective metric comparisons belong only to later observer-inference chapters after the assembly dynamics have supplied a branch-certified period record.

In the many-body indexed formulas below, receiver index $i$ occupies role $r$ and transmitter index $j$ occupies role $t$ on each ordered hit. Thus $\mathbf X_i(T_r)=\mathbf X_r(T_r)$ and $\mathbf X_j(T_t)=\mathbf X_t(T_t)$. The role notation prevents the generic indices from hiding which event supplies each position and velocity.

The Master EOM is:

- **Deterministic when well posed**: A complete admissible history determines a locally unique future wherever an applicable existence-and-uniqueness theorem has been established for the Master Equation. A local theorem for an auxiliary finite-width model proves uniqueness for that model; transferring it to the Master Equation requires a separate convergence and uniqueness argument.
- **Non-Markovian**: Depends on full path history, not just instantaneous state.
- **Event-local at the receiver**: Only delayed causal intersections at the receiver event contribute to acceleration (no action-at-a-distance).
- **Causal**: Each emitted wake propagates at the finite field speed $c_f$; a direct hit samples an earlier emission event.
- **Self-consistent**: Includes self-interaction (self-hit) when same-transmitter causal roots exist; super-field-speed interval history is proved necessary for simple nontrivial self-hit roots, but is not sufficient by itself.

The level distinction used throughout the chapter is:

| Level | What is asserted here | What is not asserted here |
| --- | --- | --- |
| Substrate ontology | Architrinos move in absolute time through the Euclidean void and emit causal wakes. | No fundamental spacetime metric, continuum field substance, or observer reconstruction is assumed. |
| Dynamics | Acceleration is the receiver-local sum over delayed causal-root hits. | A plotted orbit or numerical residual is not a proof unless its branch chart is certified. |
| Effective description | Potentials, fields, one-forms, metrics, and wave functions may be reconstructed after coarse-graining. | Predictive usefulness does not make effective variables part of the substrate ontology. |
| Inference and observation | A receiver or observer may infer transmitter configurations from hit records and assembly responses. | Inference does not determine the full ontic history unless the missing path-history data are supplied. |

**Claim grading.** Explicit evidence statements use the grades **derived**, **measured**, **inferred**, and **guessed**. The Master Equation itself is a postulate rather than an evidence grade. Conditional assumptions, numerical certification scope, remaining proof burdens, and falsifiers are stated separately where they matter.

### Overview and Key Principle

#### The Central Idea

**Receiver-local relevance principle:**

> The only substrate-level contributions to $\mathbf A_r(T_r)$ are causal wake intersections at the receiver event.

At reception time $T_r$, the acceleration of receiver $r$ at position $\mathbf X_r(T_r)$ depends only on causal wake surfaces that intersect that reception site.

- **Substrate event**: $\mathbf X_r(T_r)$ coincides with an expanding causal wake surface emitted by a transmitter at a past time $T_t<T_r$.
- **Path-history input**: the transmitter path determines which emission times solve the causal constraint.
- **Effective reconstruction**: a potential or field value away from the receiver is useful only after one has declared a continuum or diagnostic representation.
- **Inference layer**: transmitter identity, distance, and emission velocity may be reconstructed from additional records, but they are not directly supplied by a single hit.

This is an **event-local delayed interaction rule**: the acceleration is evaluated at the receiver event, but depends on path history through the delayed causal roots.

In the absence of any causal hits, an architrino follows inertial motion: straight-line, constant-velocity trajectories in the fixed Euclidean background.

Operationally, the expanding causal wake is also the theory's minimal bridge between time and space. Absolute time orders emissions, Euclidean distance sets the propagation delay, and the receiver event is where those two inputs are rejoined into one physical interaction. The wake law is therefore not just an acceleration prescription; it is the mechanism that turns temporal ordering plus spatial separation into concrete dynamics.

#### Abstract Form

**Postulated substrate law.** The Master Equation of Motion at abstract level is:

$$
\boxed{
\frac{d^2 \mathbf X_r}{dT_r^2}
=
\sum_{t\ne r}\mathbf A_{r\leftarrow t}(\text{causal history})
+\mathbf A_{r\leftarrow r}(\text{self-hit})
}
$$

[View →](../../../../equation-mapping.html#corpus-equation-75a00188d24fee33)

where:

- $\mathbf A_{r\leftarrow t}(\text{causal history})$: sum of all per-hit accelerations from transmitter $t\ne r$ arriving at receiver $r$ at $T_r$
- $\mathbf A_{r\leftarrow r}(\text{self-hit})$: sum of all self-hit acceleration contributions when the same architrino occupies both causal roles

(The per-hit acceleration $\mathbf A_{r\leftarrow t}(T_r;T_t)$ is defined below in canonical form. The substrate law is acceleration-first; $\mu_{\text{arch}}$ appears later only as an optional coefficient in kinetic and action bookkeeping.)

**Key insight:** Both terms have the same functional form: a radial inverse-square law weighted by the transmitter-side density of emitted causal surfaces. They differ only in whether transmitter and receiver are the same persistent architrino. The transmitter-side factor sets both root legality and transmitter-emission density. The receiver-side factor controls how a root is replayed as reception time advances; it does not multiply the instantaneous acceleration.

#### Path-History Sum and Integral Representation

The Master EOM is most naturally understood as a **path-history branch sum**: all of the physical content resides in the retained paths of the transmitters, and the causal constraint selects the emission events whose wakes reach the receiver event.

In integral form, the same branch-sum law can be written as

$$
\frac{d^2 \mathbf X_r}{dT_r^2}
= \sum_t \kappa\,\sigma_{tr}\,|q_tq_r|
\int_{-\infty}^{T_r}\mathrm dT_t\;
\frac{\hat{\mathbf r}_t(T_r;T_t)}{r_t^2(T_r;T_t)}
c_f\,\delta\!\Big(g_{r\leftarrow t}(T_r;T_t)\Big)
$$

[View →](../../../../equation-mapping.html#corpus-equation-af53a2180046cc0a)

where

- $\mathbf r_t(T_r;T_t)=\mathbf X_r(T_r)-\mathbf X_t(T_t)$ and $r_t=\|\mathbf r_t\|$,
- $\hat{\mathbf r}_t=\mathbf r_t/r_t$,
- $g_{r\leftarrow t}(T_r;T_t)=r_t(T_r;T_t)-c_f(T_r-T_t)$,
- $\partial_{T_t}g_{r\leftarrow t}=c_f-\hat{\mathbf r}_t\cdot\mathbf V_t(T_t)=D_t$,
- $\delta(\cdot)$ enforces the causal constraint $g_{r\leftarrow t}=0$, and
- $\sigma_{tr}=\operatorname{sign}(q_tq_r)$ encodes attraction or repulsion.

The causal delta collapses with the standard transmitter-side root Jacobian, so the transmitter-time part of the integral evaluates to
$$
\int_{-\infty}^{T_r}\mathrm dT_t\;
\! f(T_t)\,\delta\!\big(g_{r\leftarrow t}(T_r;T_t)\big)
=
\sum_{T_t\in\mathcal C_{r\leftarrow t}(T_r)}
\frac{f(T_t)}
{\left|\partial_{T_t}g_{r\leftarrow t}(T_r;T_t)\right|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-305293da3aebce0b)

provided the active roots are simple. This transmitter-time collapse supplies the root-selection denominator. The retained branch record must also track how the receiver path crosses the same emitted wake sequence, because that controls root playback as reception time changes. For a simple branch $T_t=T_{t,\ell}(T_r)$, define
$$
D_t
\equiv
c_f-\hat{\mathbf r}_t(T_r;T_{t,\ell})\cdot\mathbf V_t(T_{t,\ell}),
\qquad
D_r
\equiv
c_f-\hat{\mathbf r}_t(T_r;T_{t,\ell})\cdot\mathbf V_r(T_r)
$$

[View →](../../../../equation-mapping.html#corpus-equation-0595b52cd764e9d3)

and
$$
m_{r\leftarrow t}
\equiv
\frac{D_r}{D_t},
\qquad
W_{r\leftarrow t}^{\mathrm{acc}}
\equiv
\frac{c_f}{|D_t|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-7a571cb8d4cf8ebc)

Here $m_{r\leftarrow t}=dT_{t,\ell}/dT_r=D_r/D_t$ is the signed root-playback derivative, while $W_{r\leftarrow t}^{\mathrm{acc}}$ is the dimensionless transmitter-side acceleration weight. Receiver velocity changes root playback and future geometry, but it does not change the strength of a causal surface that has already arrived. Acceleration at the reception event depends on the receiver's current position and the transmitter's retained emission history, with no contribution from noncausal points on that path. The transmitter's present position at $T_r$ is not part of the arriving-hit geometry.

For a certified branch chart, simplicity is recorded as a transversality floor:
$$
\left|
\partial_{T_t}g_{r\leftarrow t}(T_r;T_t)
\right|
=
\left|
c_f-\hat{\mathbf r}_t(T_r;T_t)\cdot\mathbf V_t(T_t)
\right|
\ge
\kappa_{\mathrm{hit}}>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-3a792928c9153685)

Failure of the chosen positive floor means that this chart's certified bound no longer applies. A root with nonzero transmitter derivative can remain simple and admit another justified regular chart. A zero derivative is a distinct singular event requiring the applicable fold or higher-singularity treatment. In special geometries the floor can be computed rather than declared; the principal circular partner branch derives $\kappa_{\mathrm{hit}}^{\mathrm{bin}}=c_f(1+\beta_f\sin(\phi/2)) > c_f$ in [Binary Dynamics](binary-dynamics.md#principal-partner-root-certificate), where Binary Dynamics uses $\phi/2=\xi$ for the circular delay angle used below.

#### Autonomous Emission-Labeled Wake Transport

The regular-domain causal-wake geometry has a self-contained present-time state realization. For each transmitter $t$ and emission time $T_e\le T$, retain one emitted surface label
$$
\mathsf w_{t,e}(T)
=
\left(
t,T_e,\mathbf C_{t,e},R_{t,e}(T),c_fq_t\,dT_e
\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-482745af2025f5d4)

with emission boundary data
$$
\mathbf C_{t,e}(T_e)=\mathbf X_t(T_e),
\qquad
R_{t,e}(T_e)=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-6f2ab64749f3bcda)

and free absolute-time update
$$
\frac{d\mathbf C_{t,e}}{dT}=\mathbf0,
\qquad
\frac{dR_{t,e}}{dT}=c_f,
\qquad
\frac{d(c_fq_t\,dT_e)}{dT}=0.
$$

[View →](../../../../equation-mapping.html#corpus-equation-e110a2303b56c12a)

Each instant of emission creates a labeled expanding sphere centered at the transmitter's emission site. Its center remains fixed in the Euclidean void while its radius grows by $c_f$ times its age. This autonomous kinematic state reads neither the later transmitter path nor a future receiver path.

The surface measure is conserved during free propagation. With the conventional static-transmitter normalization absorbed into the emission measure, its uniform area density is
$$
\varrho_{t,e}^{\mathrm{surf}}(T)
=
\frac{c_fq_t\,dT_e}{4\pi R_{t,e}^2(T)}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-e9dd8680264972d5)

The inverse-square factor is the dilution of a fixed signed emission measure over an expanding spherical area. When a labeled surface portion leaves a finite spatial window, its kinematic boundary record preserves that outgoing portion. This geometric export alone specifies no energy or momentum flux.

For a direction $\boldsymbol\omega\in S^2$, a point on the emitted surface is
$$
\mathbf Y_{t,e}(T,\boldsymbol\omega)
=
\mathbf C_{t,e}
+
c_f(T-T_e)\boldsymbol\omega.
$$

[View →](../../../../equation-mapping.html#corpus-equation-c9cd01bbbbc0f9df)

Consequently every surface element has absolute speed $c_f$, and a receiver at $\mathbf X_r(T_r)$ intersects the surface only when
$$
\left\|
\mathbf X_r(T_r)-\mathbf C_{t,e}
\right\|
=
c_f(T_r-T_e).
$$

[View →](../../../../equation-mapping.html#corpus-equation-7f9d661e443bfd5a)

At a noncoincident intersection, the outward surface normal is
$$
\boldsymbol\omega_{\mathsf h}
=
\frac{
\mathbf X_r(T_r)-\mathbf X_t(T_e)
}{
\left\|
\mathbf X_r(T_r)-\mathbf X_t(T_e)
\right\|
}
=
\hat{\mathbf r}_t.
$$

[View →](../../../../equation-mapping.html#corpus-equation-78c541d435a0c862)

The wake geometry fixes the outward normal at the hit. The canonical Master Equation makes the acceleration contribution linear in the arriving signed wake density and parallel to the normal, outward for like polarities and inward for opposite polarities. The inverse-square dependence enters this response through the uniform surface density.

The transparent regular-domain reception rule leaves the kinematic wake surface unchanged and adds the receiver-local acceleration contribution
$$
\mathbf A_r(T_r)
=
\sum_t
\kappa\sigma_{tr}|q_tq_r|c_f
\int_{-\infty}^{T_r}
\frac{\hat{\mathbf r}_t}{r_t^2}
\delta\!\left(
r_t-c_f(T_r-T_e)
\right)
dT_e.
$$

[View →](../../../../equation-mapping.html#corpus-equation-bfc3be319e4c9962)

At fixed $T_r$, differentiating the support function with respect to $T_e$ gives
$$
\frac{\partial}{\partial T_e}
\left[
r_t-c_f(T_r-T_e)
\right]
=
c_f-\mathbf V_t(T_e)\cdot\hat{\mathbf r}_t
=
D_t.
$$

[View →](../../../../equation-mapping.html#corpus-equation-ea30f41aee8f06e5)

The coarea collapse therefore yields
$$
c_f
\int dT_e\,
f(T_e)\,
\delta\!\left(
r_t-c_f(T_r-T_e)
\right)
=
\sum_{T_e\in\mathcal C_{r\leftarrow t}(T_r)}
\frac{c_f\,f(T_e)}{|D_t|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-59ab4cff34d44a58)

Constant emission time is pushed through the moving transmitter's sequence of sphere centers. Where successive spheres bunch together, the receiver encounters a larger surface density. That geometric conversion produces the canonical acceleration weight $c_f/|D_t|$; receiver velocity is unnecessary because reception time was held fixed during the collapse.

The same geometry distinguishes two ways of interpreting an inertially extrapolated direction. A direction aimed at
$$
\mathbf X_t(T_e)+\mathbf V_t(T_e)(T_r-T_e)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2513ee184a5d4797)

generally differs from the normal to the emitted surface. Moving the surface center to that extrapolated point would give surface-element velocity
$$
\mathbf V_t(T_e)+c_f\boldsymbol\omega,
$$

[View →](../../../../equation-mapping.html#corpus-equation-2a51cd4638a4142e)

whose magnitude is not generally $c_f$. It would define a different propagation law and a different causal support. For a smoothly accelerated transmitter, fixed-reception collapse of that moving-center family has denominator
$$
c_f
-
(T_r-T_e)
\mathbf A_t(T_e)\cdot
\hat{\mathbf r}_{\mathrm{ext}},
$$

[View →](../../../../equation-mapping.html#corpus-equation-d19cae1158dad716)

not the canonical transmitter-velocity denominator.

Changing only the acceleration direction changes the reception law while preserving the original wake arrivals. Moving the center changes the propagation law, the arrival times and their weight.

> Claim grade: derived for the regular-domain state reduction from fixed-speed causal-surface propagation, constant emission measure, and receiver-local surface-normal response; measured for the finite-difference and mollified-quadrature checks performed by the [causal-wake update-law instrument](../../../../scripts/equation-mapping/derive-causal-wake-update-law.mjs). Falsifier: a fixed-speed independently evolving wake whose local normal is the extrapolated direction would refute the directional conclusion; failure of the quadrature to converge to $c_f/|D_t|$ on a certified simple root would refute the measured weight reduction.

A self-consistent motion of an infinite cubic lattice with alternating polarities shows where the canonical reception law reaches its limit. Members at neighboring sites move in opposite directions along a common axis. They reach wake speed together, while still separated and with finite acceleration along each member's velocity.

The obstruction arises in continuing the motion. Consider any continuation in which every member stays within one third of a lattice spacing of its own site. The combined acceleration from other members stays bounded when summed in the prescribed blocks of eight. At the arrival it still points forward. Continuing with continuous velocity would therefore bring each member into its own arbitrarily young wakes. Their forward acceleration has a divergent time integral, which rules out a continuation with continuous velocity that satisfies the ordinary acceleration equation by integration. The canonical equation supplies no outgoing motion in this class. Changing the response to these self-hits defines a separate variation of the Master Equation. Deriving conserved energy, momentum and angular momentum for wake transport and reception remains a separate question.

#### Caustic Transit and Finite Impulse

The branch expression with $W_{ij}^{\mathrm{acc}}$ should not be interpreted as a permission to pin an architrino at an infinite pointwise acceleration. At a simple delay-map caustic, the branch chart fails, but the time-integrated velocity change can remain finite.

Let $T_t$ denote the transmitter emission-time variable near a degenerate root $(T_{r,\ast},T_{t,\ast})$, and assume the local delay map has the nondegenerate fold form
$$
g(T_r,T_t)
=
\alpha(T_t-T_{t,\ast})^2
+
\lambda(T_r-T_{r,\ast})
+
O\!\left(|T_t-T_{t,\ast}|^3+|T_r-T_{r,\ast}|\,|T_t-T_{t,\ast}|+|T_r-T_{r,\ast}|^2\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-368263439ea5b1fc)

with $\alpha>0$, $\lambda>0$, and $r_{ij}\ge r_{\min}>0$ on the local support. For $T_r<T_{r,\ast}$ the two simple roots satisfy
$$
T_{t,\pm}(T_r)
=
T_{t,\ast}
\pm
\sqrt{\frac{\lambda}{\alpha}(T_{r,\ast}-T_r)}
+
O(T_{r,\ast}-T_r)
$$

[View →](../../../../equation-mapping.html#corpus-equation-dd0b300381789070)

and the Jacobian factor scales as
$$
\left|\partial_{T_t} g(T_r,T_{t,\pm}(T_r))\right|
=
2\sqrt{\alpha\lambda}\sqrt{T_{r,\ast}-T_r}
+
O(T_{r,\ast}-T_r)
$$

[View →](../../../../equation-mapping.html#corpus-equation-53b644c6a299d5f9)

Thus each branch contribution has at worst the local bound
$$
\left\|
\mathbf A_{ij,\pm}(T_r)
\right\|
\le
\frac{C}{\sqrt{T_{r,\ast}-T_r}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-6076a1b1e8af0576)

where $C$ absorbs the bounded numerator, $r_{\min}^{-2}$, polarity factor, and coupling. The mechanical impulse through the caustic window is finite:
$$
\int_{T_{r,\ast}-\varepsilon}^{T_{r,\ast}}
\left\|
\mathbf A_{ij,+}(T_r)
+
\mathbf A_{ij,-}(T_r)
\right\|dT_r
\le
4C\sqrt{\varepsilon}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9ceb7d590bafa754)

The same conclusion holds for a finite-order algebraic caustic $g\sim (T_t-T_{t,\ast})^m-\lambda(T_r-T_{r,\ast})$ with finite $m > 1$: the transmitter-side weight scales like $|T_r-T_{r,\ast}|^{-(m-1)/m}$, whose exponent remains below one, so the branch strength is locally integrable in reception time when separation stays positive. A persistent interval with $D_t=0$, a cusp with no finite-order normal form, or a simultaneous collision-floor failure is not covered by this impulse lemma and must remain in the regularized chart. The regularized prescription is therefore to integrate the acceleration through a certified ordinary caustic transit and retain the finite $\Delta\mathbf V$; the state is not held exactly on $D_t=0$ as an infinite-acceleration constraint.

The singular set should be routed by stratum, not by the single phrase "small denominator." Let
$$
\Sigma_{ij}
=
\{(T_r,T_t,\lambda): g(T_r,T_t;\lambda)=0,\ \partial_{T_t} g(T_r,T_t;\lambda)=0\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-556dc1a80dd8f272)

inside a declared one- or multi-parameter branch family. The finite-impulse lemma covers the fold stratum $\Sigma^1$, where $\partial_{T_tT_t}g\ne0$ and the control parameter crosses the fold transversely. Cusp and higher strata, such as $\Sigma^{1,1}$, require extra degeneracy conditions and are not ordinary acceleration contributions. They may merge or split more than one opposite-sign root pair at once, so their ledger transition is not certified by the generic $\Delta N=\pm2,\ \Delta D=0$ fold law until a separate regularized normal form is supplied. Thus $\Sigma^1$ admits a finite-impulse account plus transition metadata, while $\Sigma^{1,1}$ or deeper requires a singular-stratum chart before acceptance.

The word "set" in $\mathcal{C}_{ij}(T_r)$ should therefore be read as a root set extracted from a continuous path-history integral, not as a replacement for that history. The transmitter path is continuous data. In the zero-width causal-wake limit the delta constraint collapses the received contribution to the emission times in $\mathcal{C}_{ij}(T_r)$; with $\eta > 0$ mollification, the received contribution comes from finite-width neighborhoods of those roots. A single transmitter can contribute more than one root at the same receiver event when its worldline crosses the receiver's backward causal surface more than once, especially in curved or super-field-speed history. The same bookkeeping applies to nontrivial self-history roots when $j=i$.

Writing
$$
D_{t,ij}(T_r;T_t)
\equiv
c_f-\hat{\mathbf{r}}_{ij}(T_r;T_t)\cdot\mathbf V_j(T_t),
\qquad
D_{r,ij}(T_r;T_t)
\equiv
c_f-\hat{\mathbf{r}}_{ij}(T_r;T_t)\cdot\mathbf V_i(T_r)
$$

[View →](../../../../equation-mapping.html#corpus-equation-bbfe7b5baa03d91b)

and
$$
J_{ij}^{t}(T_r;T_t)
\equiv
\frac{D_{t,ij}(T_r;T_t)}{c_f},
\qquad
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\equiv
\frac{c_f}{|D_{t,ij}(T_r;T_t)|},
$$

[View →](../../../../equation-mapping.html#corpus-equation-4b86652c66695619)

one obtains the exact branch-resolved form
$$
\frac{d^2 \mathbf X_i}{dT_r^2}
=
\sum_j \sum_{T_t\in\mathcal{C}_{ij}(T_r)}
\kappa\,\sigma_{ij}\,
\frac{|q_i q_j|}
{r_{ij}^2(T_r;T_t)}
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\hat{\mathbf{r}}_{ij}(T_r;T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-d24e3cf4e2542956)

Since $\partial_{T_t}g_{ij}(T_r;T_t)=D_{t,ij}(T_r;T_t)=c_fJ_{ij}^{t}(T_r;T_t)$, the transmitter-time collapse supplies the transmitter-side weight. The numerator $c_f$ fixes the static-transmitter normalization and may instead be absorbed into $\kappa$ if that convention is stated consistently. Receiver motion remains in the root-playback derivative $D_r/D_t$, but not in the instantaneous acceleration weight.

Numerical implementations discretize this representation by sampling candidate emission times and solving for the active roots. The familiar “sum over spherical wake surfaces” is therefore a numerical realization of the same branch-selection rule, not a separate physical mechanism.

**Simple-root transport lemma.** Let
$$
F_{ij}(T_r,S)=\|\mathbf X_i(T_r)-\mathbf X_j(S)\|-c_f(T_r-S)
$$

[View →](../../../../equation-mapping.html#corpus-equation-16d7c6cb60da06cd)

Here $S$ is a local placeholder for the branch's emission-time root as reception time varies; it is not a third physical time coordinate. On the physical branch, $S(T_r)=T_t$. Suppose $F_{ij}(T_r,S(T_r))=0$ on an interval where the active root is simple. Then $S(T_r)$ is differentiable and
$$
\frac{dS}{dT_r}
=
\frac{c_f-\hat{\mathbf{r}}_{ij}(T_r;S)\cdot\mathbf V_i(T_r)}
{c_f-\hat{\mathbf{r}}_{ij}(T_r;S)\cdot\mathbf V_j(S)}
=
\frac{1-\hat{\mathbf{r}}_{ij}\cdot\mathbf V_i/c_f}{J^t_{ij}(T_r;S)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-2210b5fda86298f6)

Thus a simple causal root moves continuously with receiver time as long as the denominator stays away from zero. Simulations should track this root-transport residual alongside the root residual and the $J$ floor; failure of the transport equation is a branch-chart failure, not an ordinary acceleration fluctuation.

#### Transmitter-Side Roots, Acceleration Weight, and Action Residual

For a retained causal-root record $(i,j,T_r,T_t)$, keep the transmitter-side root floor, transmitter-side acceleration weight, signed root playback, and action residual as separate equations.

**Transmitter-side root floor.** The transmitter, meaning the emitting architrino on this causal hit, enters the root-selection denominator through the delay-map Jacobian
$$
J_{ij}^{t}(T_r;T_t)
=
1-\frac{\hat{\mathbf r}_{ij}(T_r;T_t)\cdot\mathbf V_j(T_t)}{c_f},
\qquad
D_{t,ij}(T_r;T_t)
=
c_fJ_{ij}^{t}(T_r;T_t).
$$

[View →](../../../../equation-mapping.html#corpus-equation-d42a83b347215419)

Only the transmitter velocity projection along $\hat{\mathbf r}_{ij}$ appears in this transversality floor. Tangential transmitter motion still matters through the transmitter path, active root set, separation vector, and inactive-root gaps, but it is not a second instantaneous multiplier.

**Signed root playback.** The receiver velocity controls how the same causal root moves as reception time advances:
$$
\frac{dT_{t,\ell}}{dT_r}
=
\frac{1-\hat{\mathbf r}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_i(T_r)/c_f}
{1-\hat{\mathbf r}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_j(T_{t,\ell})/c_f}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-cd7f0580078f72e2)

This ratio is a transport quantity, not an acceleration multiplier. The acceleration weight is
$$
W_{ij}^{\mathrm{acc}}(T_r;T_{t,\ell})
=
\frac{c_f}
{\left|c_f-\hat{\mathbf r}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_j(T_{t,\ell})\right|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-e184c087ad1f1a17)

A chart that changes only receiver velocity at a fixed reception event does not change this arriving contribution. It changes root playback, later receiver positions, and therefore future causal records.

**Action residual.** The variational-action question adds an independent proof burden. The receiver-coordinate diagnostic on a regularized action chart is
$$
\mathbf A_i(T)
=
\sum_j\kappa\,\sigma_{ij}|q_iq_j|
\left(
\mathbf A_{ij,\mathrm{scale}}^{(\eta)}(T)
+
\mathbf C_{ij}^{(\eta)}(T)
\right),
$$

[View →](../../../../equation-mapping.html#corpus-equation-dd7f386ae1fe4597)

Matching its scale term to the canonical receiver contribution requires
$$
\lim_{\eta\to0^+}
\int_W
\left\|
\sum_j\kappa\,\sigma_{ij}|q_iq_j|
\mathbf C_{ij}^{(\eta)}(T)
\right\|dT
=
0
$$

[View →](../../../../equation-mapping.html#corpus-equation-50c56746487803bc)

with the same branch floors and boundary convention used by the branch chart. If this residual is retained rather than cancelled, it must close as a wake-history term in the same energy, momentum, and angular-momentum account. This residual condition does not alter the transmitter-side law. It is a necessary receiver-side test, alongside the transmitter variation, self-history extension, normalization, and boundary conditions developed in [Candidate Nonlocal Lagrangian and Its Variation Obstruction](#candidate-nonlocal-lagrangian-and-its-variation-obstruction) after the same transmitter-side floors, acceleration weights, signed root-playback records, and boundary convention have been declared.

#### Branch-Chart Closure Object

A local master-equation closure claim should be attached to an explicit branch-chart object, not just to a plotted orbit or a small acceleration residual. For a branch chart on a section $\mathcal{S}$, define
$$
\mathfrak{B}(\Gamma,\mathcal{S};h,\eta,\epsilon_c)
=
\left(
\mathcal{R}^{\mathrm{act}},
\mathcal{G}^{\mathrm{inact}},
\nu_J,
\nu_{\mathrm{rec}},
h_{\mathrm{mem}},
\mathcal{R}_{\mathrm{return}},
\lambda_{\mathrm{sec}}
\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-79bfe606baa33963)

Here $\mathcal{R}^{\mathrm{act}}$ is the active causal-root set retained by the chart, $\mathcal{G}^{\mathrm{inact}}$ is the collection of inactive branch-gap functions, $\nu_J$ is the active-root transmitter-side Jacobian floor, $\nu_{\mathrm{rec}}$ is the retained transmitter-side acceleration-weight floor or certified bounded interval for $W_{ij}^{\mathrm{acc}}$, $h_{\mathrm{mem}}$ is the required memory depth, $\mathcal{R}_{\mathrm{return}}$ is the return residual on the section, and $\lambda_{\mathrm{sec}}$ is the transverse section-stability margin.

The object is acceptable only when
$$
\nu_J>0,
\qquad
0<\nu_{\mathrm{rec}}<\infty,
\qquad
\inf_{\mathcal{G}^{\mathrm{inact}}} g_a^{ij}>0,
\qquad
0<h_{\mathrm{mem}}<h<\infty,
\qquad
\|\mathcal{R}_{\mathrm{return}}\|\le\epsilon_{\mathrm{return}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-111bdb2c7947a5f1)

and the section return is stable, for example
$$
\rho\!\left(M_{\mathcal{S}}\vert_{E_\perp}\right)
\le
1-\lambda_{\mathrm{sec}},
\qquad
\lambda_{\mathrm{sec}}>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-6119732fdc47af84)

The branch record identifies active roots, separates inactive roots by positive gaps, and specifies the required history depth. Its section-stability condition is a separate requirement: small transverse return errors must be trapped rather than amplified.

The record $\mathfrak{B}(\Gamma,\mathcal S;h,\eta,\epsilon_c)$ supports reconstruction on a local history neighborhood. Naming roots alone is insufficient: the stated map from retained history and section coordinates to branch data must have a controlled inverse onto its image, with conditioning governed by the root, memory, and section margins. This reconstruction requirement is distinct from any global gluing theorem.

**Local replayability lemma.** If a candidate history supplies $\mathfrak{B}(\Gamma,\mathcal{S};h,\eta,\epsilon_c)$ with positive active-root floors, positive inactive gaps, finite memory, bounded return residual, and stable section monodromy, then the history may support a local Master Equation claim on that section. The lemma does not prove global closure, eliminate all folds, control the $\eta\to0$ limit, or certify unrelated histories. It establishes only that the branch chart is more than a numerical trace: it is a locally replayable causal-root record.

#### State-Dependent Delay Compatibility

A branch-chart closure object must also be compatible with the delayed history space that generates the active roots. Fix a retained history tube
$$
\mathcal{U}_{\mathfrak{B}}
\subset
C^1\!\left([-h,0],(\mathbb{R}^3)^N\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-35bf8fa182646e31)

around the returned history segment. For each active branch record $\ell$, write its emission offset as $\theta_\ell(\phi)\in[-h,0)$ for a history $\phi\in\mathcal{U}_{\mathfrak{B}}$, and define
$$
F_\ell(\phi,\theta)
=
\left\|
\phi_i(0)-\phi_j(\theta)
\right\|
-c_f(0-\theta)
$$

[View →](../../../../equation-mapping.html#corpus-equation-8afd9ee7338379b2)

The branch chart is history-compatible on $\mathcal{U}_{\mathfrak{B}}$ only if
$$
F_\ell(\phi,\theta_\ell(\phi))=0,
\qquad
\left|\partial_\theta F_\ell(\phi,\theta_\ell(\phi))\right|
\ge c_f\nu_J>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-e439e87c3594cee5)

and if every inactive complement remains separated by the declared positive gap. Under these conditions the implicit-function theorem gives $C^1$ dependence of $\theta_\ell$ on the retained history, so the branch acceleration, root-transport residual, transmitter-side acceleration-weight record, and wake-history Noether increments are functionals on one local history chart rather than pointwise records that only happen to close at one evaluation time. This is the reconstruction-regularity content of the branch chart: the root reconstruction has an inverse bound controlled by the transversality floor, schematically $\|D\theta_\ell\|\lesssim (c_f\nu_J)^{-1}$ times the history-evaluation norm, until a fold or chart boundary is reached.

This compatibility condition is a theorem-target requirement, not a new acceleration law. It says that an accepted branch chart must define a locally replayable delayed functional system: nearby retained histories must keep the same root identities, positive transmitter-side Jacobian floor, bounded transmitter-side acceleration-weight record, inactive gaps, and finite memory depth until a declared fold, branch transition, or chart boundary is reached.

#### Local-To-Global Branch-Chart Gluing Target

Local branch records must agree wherever their history neighborhoods overlap before they can describe one global history. For an open history or parameter neighborhood $U$, define the candidate set of records
$$
\mathcal{F}_{\mathrm{root}}(U)
=
\{\text{admissible branch charts on }U\text{ with the declared regularization data}\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-e220dba094df61be)

A record on $U$ restricts to $V\subset U$ by restricting its active roots, inactive gaps, memory data, and endpoint convention. Restriction to $U$ is the identity, and successive restrictions to smaller neighborhoods agree with direct restriction. The implicit-function theorem supplies local root dependence while the roots remain simple; it does not by itself prove existence of a global record.

The gluing target is concrete: records on $U_\alpha$ and $U_\beta$ must agree on their overlap, including branch labels, signed roots, boundaries, and wake-history charges. If labels differ, explicit relabeling maps $p_{\alpha\beta}$ must identify the same records. On a triple overlap, consistency requires $p_{\alpha\gamma}=p_{\beta\gamma}\circ p_{\alpha\beta}$. Failure of this equality prevents those chosen identifications from defining one global record. A sheaf formulation would additionally require local identity and unique gluing; a cohomological obstruction would require specified coefficient or transition structure and an equivalence relation. None of those additional constructions is asserted by this set-valued definition. The present target is agreement and gluing of the actual branch data.

#### Auxiliary Dual-Mollified Regulator for Proof and Computation

The postulated Master Equation is the causal-root law stated in [The Master Equation (Canonical Form)](#the-master-equation-canonical-form). It is defined on admitted positive-separation roots. The finite-regulator family below is not a second Master Equation and does not alter that postulate. It is an auxiliary evaluation route for finite-width causal surfaces, certified fold or caustic neighborhoods, and regulator-convergence tests. Its authority is conditional on recovering the canonical law on a common regular domain.

The memory horizon limits the retained past:
$$
h>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-dcbd8ac754c16aa6)

The causal-wake-surface width controls smoothing in the distance gap:
$$
\eta>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-ea0b685d8b374df3)

The core scale controls the auxiliary spatial denominator near zero separation:
$$
\epsilon_c>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-effa7b083d300eed)

Define
$$
\mathbf r_{ij}(T_r,T_t)
\equiv
\mathbf X_i(T_r)-\mathbf X_j(T_t),
\qquad
r_{ij}(T_r,T_t)\equiv \|\mathbf r_{ij}(T_r,T_t)\|
$$

[View →](../../../../equation-mapping.html#corpus-equation-55c1bbf23f546444)

and, away from the zero vector,
$$
\widehat{\mathbf r}_{ij}(T_r,T_t)
\equiv
\frac{\mathbf r_{ij}(T_r,T_t)}{r_{ij}(T_r,T_t)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-b77e33b0c3477625)

The auxiliary dual-mollified finite-memory regulator is
$$
\boxed{
\frac{d^2\mathbf X_i}{dT_r^2}
=
\kappa
\sum_j \sigma_{ij}|q_iq_j|
\int_{T_r-h}^{T_r}
\frac{\mathbf r_{ij}(T_r,T_t)}
{\left(r_{ij}^2(T_r,T_t)+\epsilon_c^2\right)^{3/2}}
c_f
\delta_\eta\!\big(r_{ij}(T_r,T_t)-c_f(T_r-T_t)\big)\,dT_t
}
$$

[View →](../../../../equation-mapping.html#corpus-equation-f3d38778f6559850)

At fixed $\epsilon_c>0$, the softened vector kernel multiplying $\delta_\eta$ has the continuous value $\mathbf 0$ at $\mathbf r_{ij}=\mathbf 0$. This is only a pointwise value of the auxiliary regulator. It does not admit the zero-delay diagonal as an ordinary causal hit, define a coincidence response, establish a null action, or select a post-coincidence continuation.

The sign convention remains
$$
\sigma_{ij}=\mathrm{sign}(q_iq_j)
$$

[View →](../../../../equation-mapping.html#corpus-equation-8c826175966057e0)

This is the convention used in the exact branch law. For equal-magnitude charges
$$
|q_i|=\epsilon
$$

[View →](../../../../equation-mapping.html#corpus-equation-dfc085e6ddee2fc8)

the factor
$$
|q_iq_j|
$$

[View →](../../../../equation-mapping.html#corpus-equation-41fbffa3e9379ff3)

reduces to
$$
\epsilon^2
$$

[View →](../../../../equation-mapping.html#corpus-equation-454720b62ed063d2)

This equation is the reference regulator for certification work on the dual-mollified problem. The causal-surface mollifier
$$
\delta_\eta
$$

[View →](../../../../equation-mapping.html#corpus-equation-23c6c3ffa2f7dec7)

selects causal surfaces with finite width, while
$$
\epsilon_c
$$

[View →](../../../../equation-mapping.html#corpus-equation-e14381ea291259b2)

smoothly regularizes the near-collision inverse-square amplitude. The factor $c_f$ supplies the static-transmitter normalization. On a finite simple-root chart, collapse of the causal-surface delta function gives
$$
\int
\frac{\mathbf r_{ij}}
{\left(r_{ij}^2+\epsilon_c^2\right)^{3/2}}
c_f\,\delta(g_{ij})\,dT_t
=
\sum_{T_t\in\mathcal C_{ij}(T_r)}
\frac{\mathbf r_{ij}}
{\left(r_{ij}^2+\epsilon_c^2\right)^{3/2}}
\frac{c_f}{|D_{t,ij}|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9d56381b92186eaf)

Denote the regulated right-hand side above by $\mathbf A_i^{(\eta,\epsilon_c)}(T_r)$. For a fixed retained history on a compact chart with a finite complete set of isolated simple roots, $r_{ij}\ge d>0$, and $|D_{t,ij}|\ge\nu_t>0$, the required two-stage recovery statement is
$$
\lim_{\epsilon_c\to0^+}
\lim_{\eta\to0^+}
\mathbf A_i^{(\eta,\epsilon_c)}(T_r)
=
\sum_j\sum_{T_t\in\mathcal C_{ij}(T_r)}
\kappa\,\sigma_{ij}|q_iq_j|
\frac{c_f}{|D_{t,ij}|}
\frac{\widehat{\mathbf r}_{ij}}{r_{ij}^2}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-2760b9055d10f80c)

First shrink the artificial wake thickness while the roots remain isolated, then remove the artificial core scale while every separation remains positive. The result must be the canonical causal-root sum. This statement supplies no limit at coincidence.

Branch-resolved formulas are the authoritative law on their admitted regular domain, while the auxiliary integral supplies a controlled route through finite-width or singular-chart calculations. It must not replace the canonical definition or be used to assign a value at a causal fold, caustic transit, coordinate coincidence, or chart boundary without the corresponding convergence and event certificates.

The two regulators quarantine different singular loci. The width $\eta$ regularizes the causal-surface collapse, branch folds, and caustic-transit impulse; the core scale $\epsilon_c$ regularizes the coincidence or diagonal collision locus. A theorem may refine them together for computation, but a claim about removing the regulators must state which of $\eta\to0^+$ and $\epsilon_c\to0^+$ is being taken, and why the other singular locus remains controlled during that limit.

Coordinate coincidence does not prescribe annihilation or a contact interaction. Equality $\mathbf X_i(T)=\mathbf X_j(T)$ on one absolute-time slice is distinct from zero separation between an earlier emission and its receiver event. Positive-delay roots can still have positive separation when the current coordinates agree. Whether a lawful history can reach and continue through that configuration depends on the complete causal-root contributions and an applicable continuation result. Identity, polarity, velocity, and retained wake history remain necessary data; choosing $\eta$ and $\epsilon_c$ does not itself determine a continuation of the Master Equation. Where evolution under the Master Equation is well posed, relabeling identical like-polarity histories preserves the acceleration record, while different histories can produce different later accelerations. If causal separation, root transversality, or convergence fails, the next Master Equation update remains unresolved.

#### Finite-Regulator Pathology Quarantine Theorem Target

The classical point-transceiver pathologies are not closed by the causal-root formula alone. The theorem target is finite-$\eta$, branch-chart local, and conditional on one regularized action and energy convention. Fix a finite architrino set, a finite window $W=[T_a,T_b]$, a memory depth $h < \infty$, a causal-surface width $\eta > 0$, a core scale $\epsilon_c > 0$, and a branch chart
$$
\mathfrak{B}(\Gamma,\mathcal{S};h,\eta,\epsilon_c)
$$

[View →](../../../../equation-mapping.html#corpus-equation-1bb64bcad800fc98)

whose retained records are generated by the auxiliary dual-mollified regulator above.

The admissibility assumptions are:

1. The evolution is causal in absolute time: every acceleration contribution is generated from $T_t<T_r$, and the self-coincident endpoint is excluded by the $H(0)=0$ convention. A declared core regulator does not override that exclusion.
2. The retained chart has finite memory, positive inactive-root gaps, a declared transmitter-side acceleration-weight interval, and either a positive active-root transmitter-side Jacobian floor $\nu_J > 0$ or an explicitly declared finite-order caustic transit integrated with the auxiliary dual-mollified regulator.
3. The active support stays away from an unregularized collision: either $r_{ij,\ell}\ge d > 0$ on the retained records or the same $\epsilon_c$ cutoff is used in the acceleration, action, and energy records.
4. The specified regularized functional and compatible initial history satisfy an applicable existence, uniqueness, and continuation theorem on the retained history domain, including its extension and boundary hypotheses. Local Lipschitz continuity alone is not the complete state-dependent-delay application.
5. The same regularized action or compatible realized-trajectory reconstruction supplies the acceleration contribution, wake-history energy, momentum, and angular-momentum records. Endpoint leakage, omitted branch records, and period-cut terms must appear as residuals rather than hidden corrections.

Under these assumptions, a finite-$\eta$ theorem should prove the following local conclusions.

- **Divergent self-energy is quarantined.** There is no accepted instantaneous self-kick, no unregularized $r=0$ self-root inside the chart, and every retained self-hit contribution is bounded by the declared $d$, $\epsilon_c$, $\eta$, $\nu_J$, and transmitter-side acceleration-weight data. Any remaining divergence is therefore a failure of the branch floor, core convention, memory window, or $\eta\to0^+$ convergence claim, not an accepted finite-$\eta$ state. A coincident same-transmitter root birth is not an accepted transition under this theorem target.
- **Runaway solution branches are quarantined.** If the same action-level bookkeeping gives
  $$
  E_{\text{tot}}^{(\eta)}(T)=K_{\mu}(T)+E_{\text{wake}}^{(\eta)}(T),
  \qquad
  E_{\text{wake}}^{(\eta)}(T)\ge U_{\min}^{(\eta)}>-\infty,
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-70e5563432f1625a)

  then $K_{\mu}(T)$ remains bounded on $W$. A branch with $V_{\max}\to\infty$ must therefore leave the admissible class by driving the interaction charge downward without bound, losing a floor, or breaking the declared action-energy residual.
- **Pre-acceleration is excluded at finite $\eta$.** The acceleration at $T$ is a functional of the retained history segment $[T-h,T)$, together with the current receiver event, and contains no future state. A proposed action repair is admissible only when its endpoint convention contributes a wake-history boundary term or a vanishing residual, not a future-boundary acceleration selection rule.
- **Caustic and Jacobian blow-up are quarantined.** Simple-root charts require $\nu_J > 0$. The present auxiliary theorem target studies finite-order caustics through its declared regulator. A continuation claim for the Master Equation requires a finite accepted impulse, complete event data, and existence and uniqueness in the stated solution class. Exact singular analysis or another controlled approximation may establish those facts; no particular smoothing method is mandatory. Persistent $J=0$, cusp behavior outside the admitted normal form, simultaneous collision-floor failure, or regulator-dependent limiting observables remain outside this target's accepted continuation domain.
- **Deterministic multistability concerns different complete states.** If an applicable uniqueness theorem supplies one regularized post-transit history from complete initial and boundary data, different charts of that same history do not represent different futures. An incomplete record can admit several complete states whose individually unique evolutions enter different basins. Basin weights then require a measure on those states; the number of charts alone supplies no weights. Two inequivalent futures from identical complete data would instead contradict the stated uniqueness hypothesis.

The theorem's failure boundary is the union of the following conditions:
$$
\partial\mathcal{A}_\eta
=
\{\nu_J=0\}
\cup
\{r_{ij,\ell}=d\}
\cup
\{\inf \mathcal{G}^{\mathrm{inact}}=0\}
\cup
\{h_{\mathrm{mem}}\ge h\}
\cup
\{E_{\text{wake}}^{(\eta)}\downarrow-\infty\}
\cup
\{\text{non-vanishing action or boundary residual}\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4210435ee5145eb1)

The first component is refined as
$$
\{\nu_J=0\}
=
\Sigma_{\mathrm{transit}}
\sqcup
\Sigma_{\mathrm{bif}}^{\mathrm{multi}}
\sqcup
\Sigma_{\mathrm{sing}}^{\mathrm{fail}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-881fed3da323b266)

where $\Sigma_{\mathrm{transit}}$ denotes a certified finite post-transit history, $\Sigma_{\mathrm{bif}}^{\mathrm{multi}}$ denotes a record-limited family arising from different compatible complete states, and $\Sigma_{\mathrm{sing}}^{\mathrm{fail}}$ lacks an accepted finite continuation. This is a proposed classification for the declared auxiliary model, not a proved partition of the Master Equation dynamics. A unique continuation at fixed regulator values becomes a Master Equation result only after existence and uniqueness in the corresponding zero-width and core-removal limits have been established. In particular, regulator-dependent limits cannot select a physical continuation by convention.

The residuals required by this theorem target are the root residual, root-transport residual, active transmitter-side Jacobian floor, transmitter-side acceleration-weight interval, inactive-gap residual, finite-memory residual, return residual, finite-window energy residual $\mathcal{R}_E$, momentum residual $\mathcal{R}_P$, angular-momentum residual $\mathcal{R}_J$, Euler residual of the same action, endpoint or period-cut leakage, transition-observable residuals across $\eta$ refinement, and the symplectic residual $\mathcal{R}_{\Omega}$ when the branch is represented by a reduced Hamiltonian chart. The theorem is finite-$\eta$ only; any zero-width or infinite-system statement requires the separate convergence boundary stated in the regularization analysis.

---

#### Regularized Action-Energy Diagnostic

For computation with finite causal-wake-surface width $\eta>0$, an energy diagnostic must use the same time-normalized scalar kernel as the nonlocal action. When one wants a quadratic kinetic bookkeeping proxy, use a single universal conversion constant $\mu_{\text{arch}}$ rather than particle-specific substrate masses:
$$
E_{\text{tot}}^{(\eta)}(T_r)
= \sum_i \frac{1}{2} \mu_{\text{arch}} \left\|\mathbf V_i(T_r)\right\|^2
+ E_{\text{wake}}^{(\eta)}(T_r)
$$

[View →](../../../../equation-mapping.html#corpus-equation-d23960f9834532ff)

with
$$
E_{\text{wake}}^{(\eta)}(T_r)
=
\frac{1}{2}\sum_{i,j}
\mu_{\text{arch}}\kappa\,\sigma_{ij}\,|q_i q_j|
\int_{T_r-h}^{T_r} dT_t\;
\frac{\delta_\eta\!\big(\tilde g_{ij}(T_r,T_t)\big)}
{r_{ij}(T_r;T_t)}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-12f8bf7b83ad6932)

Here $h$ bounds the retained causal memory. For the zero-width diagnostic, integrating the delta function on a simple causal root produces the transmitter-side factor once:
$$
E_{\text{wake}}^{\mathrm{sharp}}(T_r)
=
\frac{1}{2}\sum_{i,j}
\sum_{T_t\in\mathcal C_{ij}(T_r)}
\mu_{\text{arch}}\kappa\,\sigma_{ij}|q_iq_j|
\frac{W_{ij}^{\mathrm{acc}}(T_r;T_t)}{r_{ij}(T_r;T_t)}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-4bcbf1dfc357b683)

The ordered sum and factor $1/2$ count each pair once. The positive sign is required by the declared polarity convention: for a static like-polarity pair, outward acceleration must lower a positive interaction charge. An inverse-square expression would mix an acceleration density with an energy kernel, have dimensions of acceleration rather than energy, and insert the root weight before a delta collapse that generates it.

The energy row uses a $1/r$ action kernel. Its delta function supplies the moving-transmitter weight during root evaluation; that weight is not inserted by hand a second time.

This expression remains a diagnostic unless it is derived from the same time-translation-invariant action regularization as the acceleration and boundary charge. If the auxiliary dual-mollified regulator uses a core cutoff $\epsilon_c$, the energy diagnostic must carry the same cutoff convention. The theorem-level nonlocal charge remains an independently derived boundary-functional target, as described in [Action-Level Wake-Energy Functional at a Time Boundary](#action-level-wake-energy-functional-at-a-time-boundary); that subsection supplies a candidate statistic, not a derived charge.

### Causal Interaction Set (The Geometry of Delay)

#### Definition of Causal Emission Times

For a receiver at position $\mathbf X_i(T_r)$ and a transmitter with worldline $\mathbf X_j(T')$, the **causal emission times** $\mathcal{C}_{ij}(T_r)$ are all past times $T_t<T_r$ such that a causal wake surface emitted by transmitter $j$ at $T_t$ arrives at receiver $i$ at reception time $T_r$.

**Causal constraint:**

$$
\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-40566c3998a7df11)

where $c_f$ is the field speed (set to 1 in natural units).

**Notation:**

$$
\mathcal{C}_{ij}(T_r) = \Big\{ T_t<T_r \;\Big|\; \|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t) \Big\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9be0b9d55788940e)

#### Causal-Time Map and Root Topology

For fixed reception time $T_r$, define the causal-time map

$$
f_{T_r}^{(ij)}(T_t)
\equiv
T_t + \frac{1}{c_f}\,\|\mathbf X_i(T_r)-\mathbf X_j(T_t)\|,
\qquad
F_{T_r}^{(ij)}(T_t)\equiv f_{T_r}^{(ij)}(T_t)-T_r
$$

[View →](../../../../equation-mapping.html#corpus-equation-dc56c98295267df5)

Then causal emission times are exactly the roots:

$$
T_t\in \mathcal{C}_{ij}(T_r)\quad \Longleftrightarrow\quad F_{T_r}^{(ij)}(T_t)=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-21bb33201b0a74f3)

Operationally, this is the branchwise transmitter-to-receiver reading of the dynamics. The transmitter path supplies a path-history map $T_t\mapsto(\mathbf X_t(T_t),\mathbf V_t(T_t))$, while the receiver supplies the event data $(\mathbf X_r(T_r),\mathbf V_r(T_r),T_r)$. Solving $F_{T_r}^{(r\leftarrow t)}(T_t)=0$ selects exactly those transmitter-history points whose causal wake surfaces are received at that event. Each selected root therefore maps one transmitter-history branch into one receiver-local line of action; the delay-map Jacobian below records how the uniform transmitter emission-time measure is mapped into a compressed or dilated received causal wake-surface density. When multiple roots exist, the causal-root ledger is the bookkeeping of these simultaneous transmitter-to-receiver branch matches.

The one-dimensional delay-map Jacobian is

$$
\frac{dF_{T_r}^{(ij)}}{dT_t}
=
1-\frac{\hat{\mathbf{r}}_{ij}(T_r;T_t)\cdot \mathbf V_j(T_t)}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-3b1deef7883a2a0c)

On a bounded history interval $I_{T_r}$ (e.g., simulation memory window), define:

- Unsigned retained-root count: $N_{ij}(T_r)\equiv \#(\mathcal{C}_{ij}(T_r)\cap I_{T_r})$,
- Signed Brouwer degree:
  $$
  D_{ij}(T_r)\equiv \deg(F_{T_r}^{(ij)},I_{T_r},0)=\sum_{T_t\in\mathcal{C}_{ij}(T_r)\cap I_{T_r}} \mathrm{sign}\!\left(\frac{dF_{T_r}^{(ij)}}{dT_t}\Big|_{T_t}\right)
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-51f0fbdd4e87a082)

#### Delay-Map Theorem Pack (Formalized)

Fix a bounded history interval $I_{T_r}=[a,b]\subset(-\infty,T_r)$ and define regularity conditions:

- **(R1) Boundary regularity:** $0\notin F_{T_r}^{(ij)}(\partial I_{T_r})$ (no root crossing at $a$ or $b$).
- **(R2) Simple roots:** if $F_{T_r}^{(ij)}(T_t)=0$, then $\frac{dF_{T_r}^{(ij)}}{dT_t}(T_t)\neq 0$.

**Theorem 1 (Degree invariance on regular families).**  
For any continuous deformation of worldlines/parameters that preserves (R1)-(R2), the signed degree $D_{ij}(T_r)=\deg(F_{T_r}^{(ij)},I_{T_r},0)$ is invariant.

*Proof sketch:* In 1D, $D_{ij}$ is the oriented count of simple roots. Under a regular homotopy, roots move continuously and cannot appear/disappear in the interior without becoming critical, and cannot enter/leave through the boundary by (R1). Hence the oriented count is constant.

**Proposition 2 (Sub-$c_f$ monotonic single-hit regime).**  
If there exists $V_*<c_f$ such that $\|\mathbf V_j(T_t)\|\le V_*$ for all $T_t\in I_{T_r}$, then
$$
\frac{dF_{T_r}^{(ij)}}{dT_t}
\ge
1-\frac{V_*}{c_f}
>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-dca4e58866f6fcd4)

so $F_{T_r}^{(ij)}$ is strictly increasing on $I_{T_r}$. Therefore it has at most one root. If additionally $F_{T_r}^{(ij)}(a)<0<F_{T_r}^{(ij)}(b)$, then exactly one root exists and
$$
N_{ij}(T_r)=1,\qquad D_{ij}(T_r)=+1
$$

[View →](../../../../equation-mapping.html#corpus-equation-05747f79bc1f6d66)

*Proof sketch:* Strict positivity of the Jacobian gives monotonicity, hence injectivity. Existence under endpoint sign change follows by the intermediate value theorem.

This proposition is retained-interval local. It controls roots whose emission times lie inside the declared interval $I_{T_r}$; it does not remove older path-history roots emitted outside $I_{T_r}$, including self-hit candidates from an earlier super-field-speed interval that remain inside a longer memory window. If the model retains such persistent-memory roots, the speed bound must be checked on the enlarged interval that contains their emission times.

**Proposition 3 (Fold criterion and even-jump law).**  
In a one-parameter family $F^{(ij)}(T_t;\lambda)$ (with $\lambda$ a control parameter, e.g. receiver time or orbit parameter), interior root-count changes can occur only at singular roots:
$$
F^{(ij)}(T_t;\lambda)=0,\qquad \partial_{T_t}F^{(ij)}(T_t;\lambda)=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-88e7364c43151f37)

For generic folds ($\partial_{T_tT_t}F\neq0$, $\partial_\lambda F\neq0$), one root pair is created/annihilated, so
$$
\Delta N_{ij}=\pm2,\qquad \Delta D_{ij}=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-cbbbb347b54ded36)

between regular intervals.

*Proof sketch:* Local normal form near a generic fold is equivalent to $u^2\pm\mu=0$, yielding either 0 or 2 simple roots. The two roots carry opposite Jacobian signs, so the degree is unchanged.

This delay-map theorem pack supplies a local root-geometry reference: regular charts with no boundary crossings preserve signed degree. Interior branch creation or annihilation requires a singular root; the ordinary fold law applies only with the stated nonzero second derivative and transverse unfolding. For example, $F(u;\lambda)=u^3-\lambda u$ changes from one to three simple roots across $\lambda=0$, where $F_{uu}=0$. This is a higher degeneracy, not an ordinary fold, although the signed degree remains one.

#### Signed Causal-Root Grading

For a receiver-transmitter pair $(i,j)$ on a regular retained interval, split the simple active roots by Jacobian sign. Take their formal real spans, with one basis vector per retained root:
$$
C_+^{ij}(T_r)
=
\mathrm{span}\{T_{t,\ell}\in\mathcal{C}_{ij}(T_r)\cap I_{T_r}: \partial_{T_t}F_{T_r}^{(ij)}(T_{t,\ell})>0\},
\qquad
C_-^{ij}(T_r)
=
\mathrm{span}\{T_{t,\ell}\in\mathcal{C}_{ij}(T_r)\cap I_{T_r}: \partial_{T_t}F_{T_r}^{(ij)}(T_{t,\ell})<0\}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-72f3566651f719fc)

Then
$$
N_{ij}=\dim C_+^{ij}+\dim C_-^{ij},
\qquad
D_{ij}=\dim C_+^{ij}-\dim C_-^{ij}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-c515304de375d5a6)

These spaces define a signed grading. At a generic fold, one positive and one negative basis element appear or disappear, preserving $D_{ij}$ while changing $N_{ij}$ by two. This proves the signed-count identity directly. A chain complex would additionally require a specified differential and its compatibility with transitions; no nontrivial differential or homology invariant is defined here.

An admissible retained record therefore reports the signed grading $(C_+^{ij},C_-^{ij})$, not only raw hit counts. The binary and Noether braid ledgers $N_s$ and $M_p$ are admissible topological labels only after their self-hit and partner-hit entries inherit this signed-root grading, together with the phase-return degree data used by the [assembly topological charge](../noether-braid/noether-braid-topological-charge.md) and resonance-lock chapters.

**Proposition 4 (forward partner-root starvation under field-speed group motion).** Let a candidate translating branch have constant group velocity $u\hat{\mathbf e}$ on the retained interval, with $u\ge0$ and $\|\hat{\mathbf e}\|=1$. Write two partner constituents as
$$
\mathbf X_i(T_r)=uT_r\,\hat{\mathbf e}+\boldsymbol{\rho}_i(T_r),
\qquad
\mathbf X_j(T_t)=uT_t\,\hat{\mathbf e}+\boldsymbol{\rho}_j(T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2206a9de3966492f)

where $i$ is the receiver and $j\ne i$ is the transmitter. Suppose the retained partner root is forward-directed in the co-moving branch chart:
$$
d_{\parallel}(T_r,T_t)
\equiv
\hat{\mathbf e}\cdot
\left(
\boldsymbol{\rho}_i(T_r)-\boldsymbol{\rho}_j(T_t)
\right)
\ge d_{\min}>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-c027c645fa87d2bc)

For any positive-delay candidate root with $\Delta=T_r-T_t>0$,
$$
c_f\Delta
=
\left\|
u\Delta\,\hat{\mathbf e}
+
\boldsymbol{\rho}_i(T_r)-\boldsymbol{\rho}_j(T_t)
\right\|
\ge
u\Delta+d_{\min}
$$

[View →](../../../../equation-mapping.html#corpus-equation-ebb39a0314171b1f)

Hence
$$
\left(c_f-u\right)\Delta\ge d_{\min}
$$

[View →](../../../../equation-mapping.html#corpus-equation-93201c7ee4341273)

If $u\ge c_f$, no such forward partner root exists. If $u<c_f$, any such root has the lower delay bound
$$
\Delta\ge\frac{d_{\min}}{c_f-u}
$$

[View →](../../../../equation-mapping.html#corpus-equation-b948067065fbbbd2)

so the required memory depth diverges as $u\to c_f^-$.

On a declared smooth chasing-root history with $r\sim c_fd_{\min}/(c_f-u)$ and $D_t\sim c_f-u$, the same root's canonical acceleration weight has the conditional companion scaling

$$
\frac{1}{r^2}\frac{c_f}{|D_t|}
\sim
\frac{c_f-u}{c_fd_{\min}^2}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-e6202f75e82e7133)

Thus the retained forward contribution decays linearly in the gap on that simple-root chart even as its delay diverges. A finite retained window can nevertheless delete the row abruptly when the root crosses the history boundary. Neither statement determines the branch period or licenses unbounded physical memory; a simultaneous Jacobian-floor loss falsifies the smooth-decay estimate.

The forward root can become very old and very weak at the same time. A finite history boundary can still remove it suddenly, and neither fact fixes the orbit period.

This is a kinematic starvation result, not an acceleration-balance approximation. It says that a forward structural partner root cannot be retained at or above field-speed group speed because the causal wake cannot catch the leading receiver. A bound assembly branch that requires at least one such forward partner root for structural closure therefore cannot preserve the same causal-root ledger for sustained group speed $u\ge c_f$. The proposition does not impose a speed cap on a single architrino, on internal curved self-hit motion, or on history-supported super-field-speed components; it applies to center translation of an internally bound branch whose leading-side partner closure is part of the retained ledger.

With finite retained memory $h$ and internal branch period $P_{\mathrm{int}}$, the same obstruction has a graded scale:
$$
\Lambda_{\mathrm{starv}}
=
\frac{\Delta_{\mathrm{fwd}}}{P_{\mathrm{int}}}
\ge
\frac{d_{\min}}{(c_f-u)P_{\mathrm{int}}}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-59c6a20d48d728d3)

Retaining the forward root requires $\Delta_{\mathrm{fwd}}<h$. The delay lower bound therefore gives the necessary speed condition
$$
u<u_{\mathrm{crit}}
\equiv
c_f-\frac{d_{\min}}{h}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-b3d1eaa2840f3e77)

This speed condition is not sufficient for retention. With $c_f=1$, a stationary pair separated by $(1,3,0)$ has forward projection $d_{\min}=1$ but delay $\sqrt{10}$. For $h=2$, its speed $u=0$ satisfies the bound while the root lies outside memory. Equality with the delay bound requires the special collinear geometry and a sharp longitudinal bound. At or above $u_{\mathrm{crit}}$, a branch that requires the forward root cannot retain that same root within the declared history depth; a different assembly organization must replace it or the branch fails that requirement.

This is not the same event as the interior fold law of Proposition 3. A generic interior fold creates or removes one positive and one negative generator and therefore preserves the signed degree $D_{ij}$. Forward-root starvation is a memory-boundary event: a generator leaves the retained interval $[T_r-h,T_r)$ because its required delay has crossed the available history depth. The finite-window signed degree $D_{ij}^{(h)}$ may therefore change unless a replacement generator enters through the boundary or the branch chart is reorganized by the Noether sea. The retained branch ledger records this as boundary-exit degree bookkeeping, not as a $\Delta N=\pm2,\Delta D=0$ fold.

#### Separator Taxonomy

Three distinct events affect a retained branch description; only some destroy its simple-root continuation. They have different degeneracy conditions, different velocity arguments, and different ledger consequences, and a proof program that keys its arc partition to a single "field-speed separator" will conflate them.

| Event | Condition | Velocity that appears | Root ledger | Branch strength | Certificate route |
| --- | --- | --- | --- | --- | --- |
| **Transmitter-side singular root** | $D_{t,ij}=0$, i.e. $\mathbf V_j(T_t)\cdot\hat{\mathbf r}_{ij}=c_f$ | transmitter, at emission time | at an ordinary fold with transverse unfolding: $\Delta N_{ij}=\pm2$, $\Delta D_{ij}=0$ | the simple-root weight is singular | finite-order caustic normal form; higher degeneracies require their own analysis |
| **Receiver-side stationary playback** | $D_{r,ij}=0$, i.e. $\mathbf V_i(T_r)\cdot\hat{\mathbf r}_{ij}=c_f$ | receiver, at reception time | unchanged while $D_t\ne0$ and no boundary is crossed | acceleration remains finite | playback reverses only if $D_r/D_t$ changes sign; the simple-root chart can continue |
| **Memory-boundary exit** | $T_r-T_{t,\ell}\to h$ | either, through the delay | $\Delta N_{ij}=\pm1$ possible; $D_{ij}^{(h)}$ may change | finite | boundary-exit degree bookkeeping (Proposition 4); *not* a fold |

Two consequences follow immediately.

First, $\|\mathbf V_i(T_r)\|=c_f$ is by itself none of these. It is a receiver-side stationary playback point only for branches whose line of action is aligned with the receiver's motion, and it is a transmitter-side singular root only for the transmitter, at emission time, on the branches it emitted; an ordinary fold also requires the stated genericity conditions. A reduction that identifies the two manufactures a caustic at $\|\mathbf V_i\|=c_f$ that the exact law does not have. Locally affine branch tables are candidate generators; they may not be used to locate separators.

Second, a closed-cycle parity ledger cannot be written over folds alone. On a cycle, $\sum_\Sigma\Delta N_{ij}=0$ and $\sum_\Sigma\Delta D_{ij}=0$ hold only after boundary-exit events are counted in the same sum, and those events carry odd unsigned jumps. Requiring every local jump to be even is a sufficient test only on charts certified free of memory-boundary exit.

#### Single-Hit Regime

When the transmitter is strictly sub-field-speed over the entire declared retained interval $I_{T_r}$, Proposition 2 makes the delay map strictly monotone there:

$$
\frac{dF_{T_r}^{(ij)}}{dT_t}
\ge
1-\frac{\|\mathbf V_j(T_t)\|}{c_f}
>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-747a69a140a72222)

Thus $f_{T_r}^{(ij)}$ is invertible onto its image, and at most one retained root exists. With the additional endpoint bracket $F(a)<0<F(b)$, the retained causal set is a singleton:

$$
N_{ij}(T_r)=1,\qquad D_{ij}(T_r)=+1
$$

[View →](../../../../equation-mapping.html#corpus-equation-05747f79bc1f6d66-2)

**Existence and uniqueness are separate.** A stationary transmitter at zero and a receiver at distance two, with $c_f=1$ and $T_r=0$, give $F(T_t)=T_t+2$. There is no root in $[-1,-0.1]$, although the full history has the simple root $T_t=-2$. The monotonicity result controls the selected interval, not omitted older emissions.

#### Multi-Hit Regime

In the **super-field-speed regime** ($\|\mathbf V_j\| > c_f$ at some past times), the delay map can fold when $\hat{\mathbf{r}}_{ij}\cdot\mathbf V_j > c_f$, i.e. when $dF_{T_r}^{(ij)}/dT_t$ changes sign. Then $\mathcal{C}_{ij}(T_r)$ can contain multiple solutions:

$$
\mathcal{C}_{ij}(T_r) = \{T_{t,1}, T_{t,2}, \ldots, T_{t,m}\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9e79798a9d8a0acb)

Fold bifurcations create/annihilate roots in pairs. The signed degree $D_{ij}$ stays topologically fixed between folds, while the unsigned branch count $N_{ij}$ jumps by even integers.

Any assembly-level use of a folded root-count transition must define its persistent indices, action partition, and frequency-lock map in the owning assembly chapter. The even-jump theorem alone supplies none of those additional identifications.

**Intuition:** If the transmitter outruns its own emissions, it can emit multiple wake surfaces that later converge and intersect the same receiver location simultaneously (or nearly so, within regularization width $\eta$).

**Example:** In uniform circular motion at $\|\mathbf V\| > c_f$, a receiver can be hit by wake surfaces from multiple points on the transmitter's orbit (different "winding numbers" $m$ due to self-hit dynamics).

#### Self-Hit Regime

When $j = i$ (transmitter and receiver are the same architrino), the causal set $\mathcal{C}_{ii}(T_r)$ represents **self-hits**: times when architrino $i$ intersects its own past emissions.

**Self-hit condition:**

$$
\|\mathbf X_i(T_r) - \mathbf X_i(T_t)\| = c_f(T_r-T_t), \quad T_t<T_r
$$

[View →](../../../../equation-mapping.html#corpus-equation-4273f40d2eb5fbd1)

This equation nominates a same-transmitter causal root. It becomes an admitted self-hit contribution only on a retained branch chart: the coincident $T_t=T_r$ branch is excluded by the $H(0)=0$ convention, the root has positive separation or explicit regularization data, the transversality/Jacobian floor is positive, the same-record transmitter-side acceleration weight $W_{ii}^{\mathrm{acc}}$ is retained on its floor or certified bounded interval $\nu_{\mathrm{rec}}$, the active-root count is controlled, inactive-root gaps and finite memory are certified, and the stability/action ledger entries required by the claimed assembly branch close.

**Interval-speed lemma.** Let $\Delta=T_r-T_t>0$ and suppose $\mathbf X_i$ is absolutely continuous on $[T_t,T_r]$. If
$$
\|\mathbf X_i(T_r)-\mathbf X_i(T_t)\|=c_f\Delta
$$

[View →](../../../../equation-mapping.html#corpus-equation-674845092ada584f)

then
$$
\frac{1}{\Delta}\int_{T_t}^{T_r}\|\mathbf V_i(T')\|\,dT'\ge c_f
$$

[View →](../../../../equation-mapping.html#corpus-equation-69077d54dbd77ab3)

This follows immediately from the triangle inequality. Therefore strict sub-field-speed motion on the whole interval forbids a nontrivial self-hit. A simple noncoincident self-hit requires super-field-speed motion somewhere along the interval, except for the degenerate straight field-speed case where the causal branch is tangent and the simple-root Jacobian condition fails.

**Critical requirements for self-hit:**

1. **Nontrivial causal intersection**: the past and present positions must satisfy the self-hit equality with positive elapsed time and separation. Curvature is not necessary: changing speed along a straight spatial line can give a simple root, as the example in [Self-Hit Condition](#self-hit-condition) demonstrates.
2. **Super-field-speed interval history**: along the interval from emission to reception, the architrino must have exceeded $c_f$ somewhere, unless the branch is the degenerate straight field-speed case excluded by the simple-root assumptions.
3. **Regular branch admissibility**: the same-transmitter root must be retained on a branch chart with a positive transversality/Jacobian floor, a retained same-record transmitter-side acceleration-weight interval ($W_{ii}^{\mathrm{acc}}$ on its floor or certified bounded interval $\nu_{\mathrm{rec}}$), controlled distance or regularization data, inactive-root gaps, finite memory, and the stability/action ledger entries required by the claimed assembly branch.

**Key clarification:**

- **Self-hits can be plural**: $\mathcal{C}_{ii}(T_r)$ can contain multiple emission times (e.g., multiple winding numbers in circular motion).
- **Persistent memory**: Once an architrino has exceeded $\|\mathbf V\| > c_f$ in its past, it can **later slow down** to $\|\mathbf V\| < c_f$ and **still receive self-hits** from wake surfaces emitted during the super-field-speed phase. The self-hit regime is **not** instantaneously tied to current velocity; it depends on **path history**.

**Implication:** Self-hit is a **non-Markovian memory effect**. The current contribution depends on which retained past emissions satisfy the self-hit equality and branch conditions. Having exceeded $c_f$ is a necessary interval-history condition for a simple noncoincident root, not sufficient evidence that a self-hit exists.

#### Geometric Interpretation

**Visualize the causal constraint as:**

- Receiver at $\mathbf X_i(T_r)$ "now"
- Transmitter path $\{\mathbf X_j(T'): T' < T_r\}$ in the past
 - Field-speed causal wake surface: the expanding causal wake surface at radius $c_f(T_r-T_t)$ centered at $\mathbf X_j(T_t)$
 - **Causal emission times**: where this wake surface **intersects** the receiver's current location

For each $T_t \in \mathcal{C}_{ij}(T_r)$, draw a line from $\mathbf X_j(T_t)$ to $\mathbf X_i(T_r)$; this is the **line of action** $\hat{\mathbf{r}}_{ij}$ for the acceleration.

This geometry should be read in terms of the transmitter path, the expanding causal wake surfaces centered on past emission points, and the receiver event at which one or more of those surfaces are intersected.

#### Reduced Translating-Loop Delay Checkpoint

To obtain a nontrivial analytic checkpoint from the same causal constraint, consider a translating phase-locked two-leg internal loop, with one leg parallel to motion and one transverse. Let the loop center translate with speed $v$ through the Euclidean void while every wake still propagates at the primitive field speed $c_f$. Define
$$
\beta_f \equiv \frac{v}{c_f},\qquad C(v)\equiv \frac{L_\parallel(v)}{L_0}
$$

[View →](../../../../equation-mapping.html#corpus-equation-1d109b3c1b2f5af4)

with rest bond length $L_0$.

Parallel round-trip delay:
$$
T_\parallel(v)=\frac{L_\parallel}{c_f-v}+\frac{L_\parallel}{c_f+v}
=\frac{2L_0}{c_f}\frac{C(v)}{1-\beta_f^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-53a762e22989f890)

Transverse one-way delay satisfies
$$
c_f^2\Delta_\perp^2=L_0^2+v^2\Delta_\perp^2
\;\Rightarrow\;
\Delta_\perp=\frac{L_0}{c_f\sqrt{1-\beta_f^2}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-ac4bf841da4f49f6)

so
$$
T_\perp(v)=2\Delta_\perp=\frac{2L_0}{c_f}\frac{1}{\sqrt{1-\beta_f^2}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-624a9b6b9f99b08d)

If internal phase locking is operationally isotropic (no orientation-dependent clock leakage),
$$
T_\parallel(v)=T_\perp(v)
$$

[View →](../../../../equation-mapping.html#corpus-equation-7d6ad6b97e5ca473)

then necessarily
$$
C(v)=\sqrt{1-\beta_f^2},\qquad
P_{\mathrm{cyc}}(v)=\frac{P_0}{\sqrt{1-\beta_f^2}},
\quad
P_0=\frac{2L_0}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-c785b382c51c06c8)

Here $P_0$ is the reference cycle period of the same declared clock branch. $P_q$ is the cycle period of clock branch $q$.

This gives a purely substrate-level period-stretch checkpoint. It says only that preserving the same internal phase closure while the receiver translates forces the physical period $P_{\mathrm{cyc}}$ to increase in absolute time unless the longitudinal leg shortens. The unresolved step is proving the same absolute-period scaling for the complete multi-hit state-dependent-delay Noether braid dynamics without reducing to a two-leg closure model.

The forward parallel leg carries the same starvation constraint as Proposition 4 with $d_{\min}$ replaced by the leading longitudinal leg length $L_\parallel$. Let $h_b^{\mathrm{lock}}(v)$ be the retained-history depth measured on the locked moving branch, distinct from the generic analysis horizon $h$. The two-leg checkpoint is admissible as a retained-record model only in the starvation-free regime
$$
v<c_f-\frac{L_\parallel}{h_b^{\mathrm{lock}}(v)}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-0d70f47d976124de)

Above that scale, the checkpoint no longer tracks the same causal-root ledger: the full Noether braid proof must show a ledger reorganization, a sea-mediated replacement record, or a declared failure of the translating-loop reduction.

The two-leg loop is only a checkpoint. It has two phase points and one chosen orientation relative to the absolute motion. A real assembly has an effective internal phase distribution over a finite three-dimensional volume, and operational isotropy has to hold for all loop orientations at once. The closure target is therefore a full oblate-envelope-to-sphere reduction in the internal orthogonal-axis three-binary phase space, not just the equality
$$
T_\parallel=T_\perp
$$

[View →](../../../../equation-mapping.html#corpus-equation-b1a0039d9faefcac)

for one leg pair.

Equality of the parallel and transverse delays is a necessary directional consistency check for isotropy. It does not determine the delay at intermediate orientations or its angular average. In spherical-harmonic language, the $\ell=0$ component is obtained by averaging a specified full angular delay record; the two-leg checkpoint does not perform that projection. Directional variation resides in the higher angular components, including the $\ell=2$ quadrupole anisotropy, denoted schematically by $Q_A$ for assembly $A$. A retained Lorentz or clock-universality claim must show that $Q_A$ and any other contributing anisotropic components are either cancelled by the full three-dimensional branch ledger or bounded below the applicable anisotropy ceilings; otherwise the two-leg period result is only an orientation-specific delay identity.

Accelerated motion requires a transport law for the internal phase distribution through the Noether sea. For a stable branch with rest size $L_0$, group speed $v(T)$, and acceleration magnitude $a(T)$, the dimensionless small parameter is $aL_0/c_f^2$. A quadratic correction is a guessed transport ansatz, not a derived consequence of the inertial loop identity:
$$
P_q[v(T),a(T)]
=
P_q[v(T),0]\,
\left(
1+
O\!\left(\frac{a^2L_0^2}{c_f^4}\right)
\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-3a2d23af3d6800e0)

Every term is evaluated in absolute time. The dimensionless ratio fixes the units, but a transport derivation must determine whether the leading correction is quadratic, linear, or depends on further history variables. Observer-inference chapters can translate a derived period response into clock and metric language; the dimensional ansatz alone supplies no such response.

---

## Master Equation and DDE Formulation

### The Master Equation (Canonical Form)

**Authority statement.** The equations in this section are the postulated Master Equation. They govern admitted causal roots at positive separation. The earlier [auxiliary dual-mollified regulator](#auxiliary-dual-mollified-regulator-for-proof-and-computation) is a proof and computational route only: it must recover this law on a common regular domain, and it supplies no ordinary zero-delay hit or coincidence law.

This section states the equation of motion. A softened computation is acceptable only as a tested approximation or singular-chart instrument subordinate to it.

#### Per-Hit Acceleration

For each causal emission time $T_t \in \mathcal{C}_{ij}(T_r)$, define:

**Separation vector and distance:**

$$
\mathbf{r}_{ij}(T_r;T_t) = \mathbf X_i(T_r) - \mathbf X_j(T_t), \quad r_{ij} = \|\mathbf{r}_{ij}\|
$$

[View →](../../../../equation-mapping.html#corpus-equation-69c0c455388f6b18)

**Unit direction (line of action):**

$$
\hat{\mathbf{r}}_{ij} = \frac{\mathbf{r}_{ij}}{r_{ij}} = \frac{\mathbf X_i(T_r) - \mathbf X_j(T_t)}{\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-73dfe9cbc1ad61da)

**Polarity sign factor:**

$$
\sigma_{ij} = \mathrm{sign}(q_i q_j) = \begin{cases}
+1 & \text{like polarities (repel)} \\
-1 & \text{unlike polarities (attract)}
\end{cases}
$$

[View →](../../../../equation-mapping.html#corpus-equation-56bc503645e1eed1)

**Transmitter-side factor, transmitter-side weight, and signed root playback:**

$$
D_{t,ij}(T_r;T_t)
\equiv
c_f-\mathbf V_j(T_t)\cdot \hat{\mathbf{r}}_{ij}(T_r;T_t),
\qquad
D_{r,ij}(T_r;T_t)
\equiv
c_f-\mathbf V_i(T_r)\cdot \hat{\mathbf{r}}_{ij}(T_r;T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2d334dc49ca4e16c)

$$
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\equiv
\frac{c_f}{|D_{t,ij}(T_r;T_t)|},
\qquad
m_{ij}(T_r;T_t)
\equiv
\frac{D_{r,ij}(T_r;T_t)}{D_{t,ij}(T_r;T_t)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-7ddcf6e568f3d9c1)

**Per-hit acceleration contribution:**

$$
\mathbf A_{ij}(T_r;T_t)
=
\kappa \, \sigma_{ij} \,
\frac{|q_i q_j|}{r_{ij}^2}
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\, \hat{\mathbf{r}}_{ij}
$$

[View →](../../../../equation-mapping.html#causal-wake-per-hit-law)

The optional coefficient $\mu_{\text{arch}}$ is used below only to convert acceleration power into the derivative of a quadratic kinetic proxy. It is universal bookkeeping, not particle-specific inertial mass.

where:

- $\kappa$: universal coupling constant
- $q_i, q_j$: intrinsic polarities of receiver and transmitter ($\pm \epsilon$ for electrinos/positrinos)
- $r_{ij}$: distance from emission point to reception point
- $\hat{\mathbf{r}}_{ij}$: radial direction from emission to reception
- $D_{t,ij}$: transmitter-side factor controlling root transversality and emitted-wake compression/dilation
- $D_{r,ij}$: receiver-side factor used in signed root playback
- $W_{ij}^{\mathrm{acc}}$: dimensionless transmitter-side acceleration weight
- $m_{ij}$: signed rate at which the active emission root changes with reception time

**Note on interaction structure:** The per-hit acceleration $\mathbf A_{ij}(T_r;T_t)$ is **radial in direction**: it points along the line of action $\hat{\mathbf{r}}_{ij}$ from the transmitter's past position to the receiver's current position. There are **no velocity-dependent cross-product terms** in the fundamental interaction kernel. The acceleration magnitude is the inverse-square density multiplied by the transmitter-side acceleration weight. Receiver velocity is absent from the instantaneous multiplier.

**Implication for emergent velocity dependence**: Any observer-level velocity-dependent response must arise from delayed geometry, root playback, wake-state evolution, and superposition of radial hits, not from an intrinsic receiver-velocity multiplier or cross-product term in the fundamental law.

**Fixed-hit acceleration-order boundary.** At one fixed causal hit, the canonical multiplier reads the transmitter position and velocity at $T_t$, the receiver position at $T_r$, and the polarity and coupling data. It does not read transmitter acceleration or any higher transmitter derivative. This derived statement is local to one evaluated hit. A retained sequence of hits can still encode changing transmitter velocity, root timing, and line of action, so it may carry information about an accelerated history.

Acceleration is absent as a separate input field at one hit, but an accelerated path can still change the later sequence of hits.

This boundary proves neither absence nor presence of radiation. The inverse-square acceleration falloff alone does not determine an energy flux at infinity because the wake-energy current and its constitutive relation have not yet been derived. Likewise, the canonical law contains no primitive instantaneous acceleration-derivative self-term, but delayed self-hits, assembly recoil, wake-state exchange, and photon emission remain possible effective reaction channels. A contrary per-hit code path that reads transmitter acceleration would falsify the fixed-hit statement; a derived wake-energy current with a nonzero far-boundary limit would establish radiative transport without changing it.

#### Total Acceleration (Sum Over All Causal Hits)

The total acceleration on receiver $i$ at reception time $T_r$ is the **vector sum** over:

1. All transmitters $j \neq i$ (partner hits)
2. All causal emission times $T_t \in \mathcal{C}_{ij}(T_r)$ for each transmitter
3. Self-hits ($j = i$), if any exist

**Master Equation of Motion (Canonical Form):**

$$
\boxed{
\frac{d^2 \mathbf X_i}{dT_r^2}
=
\sum_{j} \sum_{T_t \in \mathcal{C}_{ij}(T_r)}
\kappa \, \sigma_{ij} \,
\frac{|q_i q_j|}{r_{ij}^2}
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\, \hat{\mathbf{r}}_{ij}
}
$$

[View →](../../../../equation-mapping.html#causal-wake-master-equation)

This boxed causal-root sum is the authoritative Master Equation. No $\epsilon_c$ factor belongs to its regular-domain acceleration kernel. A calculation that introduces $\epsilon_c$ must label it as auxiliary regularization, retain the same polarity and transmitter-side acceleration weight, and demonstrate convergence to this equation wherever it claims canonical Master Equation evidence.

Core softening may help a proof or solver cross a difficult numerical region, but it cannot silently change the law being tested.

where:

- Outer sum: over all transmitters $j$ (including $j = i$ for self-hits)
- Inner sum: over all causal emission times $T_t \in \mathcal{C}_{ij}(T_r)$
- Each term: radial inverse-square acceleration with sign $\sigma_{ij}$ and transmitter-side acceleration weight $W_{ij}^{\mathrm{acc}}$

**Explicit separation of partner and self-hit terms:**

$$
\frac{d^2 \mathbf X_i}{dT_r^2}
=
\underbrace{\sum_{j \neq i} \sum_{T_t \in \mathcal{C}_{ij}(T_r)} \kappa \, \sigma_{ij} \, \frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t) \, \hat{\mathbf{r}}_{ij}}_{\text{Partner hits}} + \underbrace{\sum_{T_t \in \mathcal{C}_{ii}(T_r)} \kappa \, \sigma_{ii} \, \frac{|q_i q_i|}{r_{ii}^2}W_{ii}^{\mathrm{acc}}(T_r;T_t) \, \hat{\mathbf{r}}_{ii}}_{\text{Self-hits}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-5a044e245f07a102)

**Note:** $\sigma_{ii} = +1$ (like polarities repel), so self-hits are always **repulsive**.

This sum can be viewed as a **path-history branch sum**: each emission time in $\mathcal{C}_{ij}(T_r)$ marks where the receiver's worldline crosses the causal wake surface emitted at $T_t$. The integral representation above is simply the distributional encoding of this branch-selection rule.

#### Conventions and Exclusions

**Heaviside Convention ($H(0) = 0$):**

The emission at $T_t = T_r$ (instantaneous self-acceleration) is **excluded**. Formally, this is enforced by writing:

$$
\mathcal{C}_{ij}(T_r) = \Big\{ T_t<T_r \;\Big|\; \|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t) \Big\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9be0b9d55788940e-2)

(Strict inequality $T_t<T_r$; no $T_t = T_r$ allowed.)

**Physical justification:** The causal wake surface at the instant of emission ($r=0$, $\Delta=0$) has not yet expanded; it cannot produce self-acceleration on the transmitter at that same event. This endpoint exclusion does not certify a finite transition when a nontrivial same-transmitter root is born from that endpoint.

**No accepted $r = 0$ causal roots:**

Because $r = c_f(T_r-T_t)$, $r = 0$ implies $\Delta = T_r-T_t = 0$. This case is excluded by $H(0) = 0$. A coincident same-transmitter birth, simultaneous core/transmitter-side-factor failure, or regulator-dependent continuation remains uncertified and must fail closed.

This also fixes the status of later short-distance regularizations. A finite core cutoff or core mollifier is not a hard exclusion sphere, an elastic contact collision, or a primitive rule saying that causal wakes are blocked by or transmitted through an opaque core. It is a declared mathematical control on the near-origin amplitude inside a regularized branch chart. In the canonical branch law, a transmitter contribution is admitted by the causal-root constraint, polarity sign $\sigma_{ij}$, separation or regularization data, transmitter-side transversality and transmitter-side control, active-root count, and the required stability/action/event accounts. A polarity-dependent short-distance kernel would therefore be an additional model term that must be derived and validated; it cannot be inserted as an unproved like-versus-opposite collision or opacity rule.

#### Superposition and Local Wake Geometry

**Postulated vector superposition.** On one declared regular branch chart at a receiver event, let $\mathcal B$ be the finite set of admitted causal-root rows. The Master EOM states that the receiver-local acceleration is the linear sum

$$
\mathbf A_{\mathrm{total}}(T;\mathbf X_r)
=
\sum_{b\in\mathcal B}\mathbf A_b(T;\mathbf X_r).
$$

[View →](../../../../equation-mapping.html#corpus-equation-a1b34ca188cb9037)

Each admitted wake intersection contributes one acceleration vector, and the receiver adds those vectors. This vector sum is the postulated substrate rule. It does not require a scalar wake landscape.

**Moving-single-root scalar representative (derived on one regular chart).** Fix the reception time, a retained transmitter history, and a connected receiver chart $U$ on which one selected causal root $s_b(\mathbf X_r)$ is unique and differentiable. For the canonical row, write

$$
\begin{aligned}
\mathbf R_b
&=\mathbf X_r-\mathbf X_{t(b)}(s_b),
&r_b&=\|\mathbf R_b\|,
&\mathbf n_b&=\frac{\mathbf R_b}{r_b},\\
D_b
&=c_f-\mathbf n_b\cdot\mathbf V_{t(b)}(s_b),
&C_b&=\kappa\,\sigma_b|q_rq_{t(b)}|,
\end{aligned}
$$

[View →](../../../../equation-mapping.html#corpus-equation-f320108876777c46)

with $r_b\ge r_{\min}>0$ and $|D_b|\ge D_{\min}>0$ throughout $U$.

This is one admitted moving-source row with a smoothly tracked past emission event. The chart excludes sources, folds, coincidences, and singular self roots by keeping both the separation and transmitter factor away from zero.

Differentiating the causal constraint $r_b-c_f(T-s_b)=0$ with respect to the receiver position gives

$$
0
=
d\!\left[r_b-c_f(T-s_b)\right]
=
\mathbf n_b\cdot d\mathbf X_r+D_b\,ds_b,
\qquad
\nabla_{\mathbf X_r}s_b
=
-\frac{\mathbf n_b}{D_b},
\qquad
\nabla_{\mathbf X_r}r_b
=
\frac{c_f}{D_b}\mathbf n_b.
$$

[View →](../../../../equation-mapping.html#corpus-equation-0d1e584019eb76b1)

Moving the receiver changes both its separation from the retained source point and the emission time selected by the causal equation. These two effects combine into the signed factor $1/D_b$.

The sign $\epsilon_b=\operatorname{sgn}(D_b)$ is constant on the connected regular chart. Therefore the receiver-local scalar

$$
\Phi_b
=
C_b\frac{\epsilon_b}{r_b}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4c68e6145352e9dc)

satisfies

$$
-\nabla_{\mathbf X_r}\Phi_b
=
C_b\frac{c_f}{r_b^2|D_b|}\mathbf n_b
=
\mathbf A_b.
$$

[View →](../../../../equation-mapping.html#corpus-equation-193390fd300cb6a5)

The branch sign converts the signed derivative of $1/r_b$ into the absolute transmitter-side weight in the canonical acceleration ledger. This is an exact local rewrite of the existing row, not a new response based on slope or curvature.

> Claim grade: derived for the identity on one connected regular moving-simple-root chart; measured for the circular-history check in normalized units with $c_f=1$. The [moving-simple-root scalar-gradient instrument](../../../../scripts/equation-mapping/verify-moving-single-root-scalar-gradient.mjs) solves the roots afresh, computes the scalar gradient by finite differences, and compares it with the canonical ledger vector on the unchanged root record. Across five step refinements, the largest component residual was $2.12\times10^{-12}$; a raw $1/r_b^2$ scalar left a residual of $0.513$ because its radial scaling is wrong. Falsifier: a nonzero scalar-gradient-versus-ledger residual on any certified regular point would refute the local representation; failure to reproduce the stated residuals on the same circular-history domain would refute the measurement.

**Finite-ledger scalar-superposition theorem (conditional derivation).** Fix the retained histories, root selections, regularization, and boundary convention of that chart. If every row $b\in\mathcal B$ has a differentiable receiver-local scalar representative $\Phi_b$ on the same chart satisfying

$$
\mathbf A_b
=
-\nabla_{\mathbf X_r}\Phi_b,
$$

[View →](../../../../equation-mapping.html#corpus-equation-2837fc9fb586113c)

The condition says that moving the receiver within this one regular chart changes a scalar $\Phi_b$ in exactly the way needed to reproduce row $b$'s acceleration. The theorem assumes that per-row identity; it does not derive the identity from vector superposition.

Define the finite superposed scalar by

$$
\Phi_{\mathcal B}
=
\sum_{b\in\mathcal B}\Phi_b.
$$

[View →](../../../../equation-mapping.html#corpus-equation-379c9faa834280a0)

$\Phi_{\mathcal B}$ is only the sum of the valid row scalars on the shared chart. No scalar from a different retained history, root convention, regularization, or boundary prescription can be inserted into this sum.

Linearity of the receiver gradient then gives

$$
\mathbf A_{\mathrm{total}}
=
\sum_{b\in\mathcal B}\mathbf A_b
=
-\nabla_{\mathbf X_r}\Phi_{\mathcal B}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-fdd480956fb47265)

Once every admitted acceleration contribution is already the negative gradient of its own valid scalar, adding the scalars reproduces the same complete vector ledger. This is a conditional derivation for a finite regular chart, not a proof that one global scalar exists. The preceding moving-single-root theorem discharges the per-row premise for canonical rows that share its fixed-history, fixed-sign regular chart. A row with a different kernel, regularization, or boundary rule still requires its own matching scalar derivation.

Where $\nabla_{\mathbf X_r}\Phi_{\mathcal B}\ne\mathbf0$, the local level-set normal, acceleration direction, and acceleration magnitude obey

$$
\widehat{\mathbf n}_{\Phi}
=
\frac{\nabla_{\mathbf X_r}\Phi_{\mathcal B}}
{\|\nabla_{\mathbf X_r}\Phi_{\mathcal B}\|},
\qquad
\frac{\mathbf A_{\mathrm{total}}}
{\|\mathbf A_{\mathrm{total}}\|}
=
-\widehat{\mathbf n}_{\Phi},
\qquad
\|\mathbf A_{\mathrm{total}}\|
=
\|\nabla_{\mathbf X_r}\Phi_{\mathcal B}\|.
$$

[View →](../../../../equation-mapping.html#corpus-equation-42e56943d45030f7)

The normalized gradient gives only the local normal direction, the minus sign selects the acceleration direction, and the unnormalized gradient retains the acceleration magnitude. Direction alone is not the complete acceleration vector.

At a cancellation point, and under a small receiver displacement away from a regular point, the same representation gives

$$
\nabla_{\mathbf X_r}\Phi_{\mathcal B}=\mathbf0
\Longrightarrow
\mathbf A_{\mathrm{total}}=\mathbf0,
\qquad
\nabla_{\mathbf X_r}\mathbf A_{\mathrm{total}}
=
-\nabla_{\mathbf X_r}^{2}\Phi_{\mathcal B}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-636bd7314a06b248)

When the row accelerations cancel, the gradient vanishes, so there is no preferred level-set normal and the net acceleration is zero. The Hessian, which is the matrix of second scalar derivatives, and related curvature data describe how the acceleration changes after displacement. They are not extra instantaneous acceleration contributions.

Finite induction over added architrinos is an intuitive corollary, not the proof: after the retained histories and regular branch chart are fixed, one may start with one admitted row and add the rows associated with each further label. This reasoning does not transfer directly to self-consistently evolved $N$-architrino solutions, because adding an architrino may change every previous trajectory, causal root, transmitter-side weight, and branch identity.

Adding another fixed ledger entry preserves a finite sum. Adding a new moving architrino to the dynamical system can rebuild the ledger itself, so the old induction hypotheses must be proved again on the new histories.

The characteristic-tail construction in the receiver-gradient discussion supplies an exact receiver-gradient identity for its declared regularized kernel, retained-history conditions, and regular branch chart. It is therefore an example of the kind of per-row identity that the conditional theorem can use only where its normalization, polarity, root selection, regularization, history depth, and boundary convention match the ledger row. It does not by itself establish an exact action, a conservation account, an independently evolving causal-wake state, a globally defined scalar, or a singular self-inclusive continuation.

The characteristic-tail calculation proves one controlled local gradient equality. It does not turn that local equality into a complete history law, boundary law, or universe-wide scalar.

A raw $1/r^2$ wake-intensity scalar is not the required representative: its receiver gradient has inverse-cube radial scaling rather than the canonical inverse-square acceleration scaling. A bare $1/r$ scalar is also not a universal delayed-wake solution: root-constrained differentiation carries a signed transmitter factor, and the direct scalar action route leaves the derivative-of-constraint residual derived later in this chapter. A displayed wake-intensity scalar or display-only color transfer is therefore not a physical potential. None of these scalar constructions licenses an additional slope, curvature, or Hessian response in the Master EOM.

A picture of wake intensity can be useful without being the scalar whose gradient equals the acceleration ledger. Differentiating the wrong scalar gives the wrong acceleration, and differentiating any display a second time would add a response that the Master Equation does not contain.

The finite theorem has no implication by itself for action, energy, momentum, angular momentum, conservation, stability, retention, or physical realization. Each such claim requires its own Architrino-native derivation and boundary account.

Rewriting the same finite acceleration sum as a scalar gradient does not create new dynamics or new conserved quantities.

**Open theorem target: global extension.** Define the complete acceleration one-form on a regular receiver domain by

$$
\omega_{\mathcal B}
\equiv
-\mathbf A_{\mathrm{total}}\cdot d\mathbf X_r.
$$

[View →](../../../../equation-mapping.html#corpus-equation-c551a5c6b1a6bb3a)

$\omega_{\mathcal B}$ records the component of the negative total acceleration along each possible receiver displacement. If a scalar exists, this one-form must equal the scalar differential $d\Phi_{\mathcal B}$.

A global extension must prove local closedness $d\omega_{\mathcal B}=0$ on every certified regular receiver domain, check closed-loop integrals and the agreement of scalar charts on overlaps, and keep sources, folds, coincidences, and self-diagonal events as quarantined boundaries unless an accepted prescription covers them. For a countable or continuum Noether-sea limit, it must also justify

$$
\nabla_{\mathbf X_r}
\int \Phi_b\,d\mu(b)
=
\int \nabla_{\mathbf X_r}\Phi_b\,d\mu(b)
$$

[View →](../../../../equation-mapping.html#corpus-equation-8966e69eb713fa6d)

using declared lower-distance and Jacobian bounds together with an integrable summability bound on the source-history measure $\mu$.

Local scalar pieces become one global scalar only if they have no circulation, match wherever their charts overlap, and never cross an untreated singularity. An infinite sea adds another burden: differentiating the combined history must be provably interchangeable with summing or integrating its individual rows.

The scalar representation is falsified on its claimed domain by any one of the following operator-checkable results:

- nonzero curl of the complete acceleration on a certified regular chart;
- a nonzero integral of the acceleration around an admissible closed receiver loop;
- failure of local scalar representatives to agree, up to their allowed chart constants, on overlaps;
- a certified nonzero residual $\mathbf A_{\mathrm{ledger}}+ \nabla_{\mathbf X_r}\Phi_{\mathcal B}$ when the scalar gradient and unchanged causal-root ledger are computed independently; or
- failure of the declared distance, Jacobian, or summability bound needed for the countable or continuum source limit.

Any one of these checks shows that the proposed scalar description does not reproduce or extend the acceleration ledger on the stated domain. It does not overturn the postulated vector superposition rule, which remains the substrate law even when a scalar representation fails.

**Consequence:** The problem of $N$ interacting architrinos reduces to solving $N$ coupled delay differential equations (DDEs), one per architrino, with each depending on the retained history of all transmitters and on the certified active causal-root records.

Each architrino's next acceleration depends on the stored past paths that supply its currently admitted wake intersections. The equations are coupled because changing one path can change the later root ledger seen by the others.

---

### Terms and Conventions (Detailed Breakdown)

#### Direction and Sign

**Direction of $\hat{\mathbf{r}}_{ij}$:**

$\hat{\mathbf{r}}_{ij}$ points **from the transmitter's historical position** $\mathbf X_j(T_t)$ **to the receiver's current position** $\mathbf X_i(T_r)$.

**Sign of the acceleration:**

- **Like polarities** ($\sigma_{ij} = +1$): acceleration along $+\hat{\mathbf{r}}_{ij}$ (repulsion; pushes receiver away from emission point)
- **Unlike polarities** ($\sigma_{ij} = -1$): acceleration along $-\hat{\mathbf{r}}_{ij}$ (attraction; pulls receiver toward emission point)

**Two-body checks (stationary transmitters):**

- Electrino + Electrino (like polarities): repulsion
- Positrino + Positrino (like polarities): repulsion
- Electrino + Positrino (unlike polarities): attraction
- For stationary pair geometry, swapping transmitter and receiver reverses the line-of-action unit vector and leaves the acceleration magnitude unchanged, so the two acceleration contributions are equal and opposite. This static statement does not extend to delayed moving histories; see [Exact Fixed Point-Cloud Residual](#exact-fixed-point-cloud-residual).

#### Scaling and Normalization

**The $1/r^2$ factor:**

Reflects the **surface density** of potential on the causal wake surface. As that surface grows, the potential spreads over area $4\pi r^2$, so the density at any point scales as $1/r^2$.

**The transmitter-side acceleration weight $W_{ij}^{\mathrm{acc}}$:**

**Continuous uniform-emission rule (declared premise).** Each architrino emits its causal wake at every absolute emission time $T_t$ in its worldline domain. Uniformity means that the emitted wake measure is proportional to the absolute-time measure,
$$
\mathrm d\mu_{\mathrm{em},j}(T_t)
=
\lambda_{\mathrm{em}}\,\mathrm dT_t,
\qquad
\lambda_{\mathrm{em}}>0
\ \text{constant}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9f6a7736c5f24601)

This density is independent of the transmitter's state of motion. In the normalization used here, $\lambda_{\mathrm{em}}$ is absorbed into $\kappa$, so the path-history integral uses $\mathrm dT_t$ directly. The causal surfaces are continuously indexed by $T_t$; an equal-$\Delta T$ sequence is only a numerical discretization of this continuum, not the substrate emission law. This emission measure is inherited from the transceiver postulate in [Architrino: Constant-Time Emission Measure](../foundations/architrino.md#constant-time-emission-measure-postulate), its canonical home, and is a declared conditionality of the canonical boxed law above, not a derived result of this chapter.

Under the continuous uniform-emission rule stated above, transmitter motion maps the uniform $\mathrm dT_t$ measure onto a history-dependent family of expanding causal surfaces. Along a simple branch, surfaces with nearby emission labels $T_t$ and $T_t+\mathrm dT_t$ have local normal separation $\lvert D_t\rvert\,\mathrm dT_t$, where $D_t=c_f-\hat{\mathbf r}_{ij}\cdot\mathbf V_j(T_t)$. The received causal-surface density per unit local normal distance is therefore proportional to $\lambda_{\mathrm{em}}/\lvert D_t\rvert$. At fixed local line direction, increasing the transmitter velocity projection toward the receiver increases this density while the projection remains below $c_f$; a negative projection lowers it relative to a stationary transmitter. Above $c_f$, increasing that projection instead increases $|D_t|$ and decreases the per-root density. The simple-root expression does not apply at $D_t=0$. After static-transmitter normalization, the geometric acceleration weight is
$$
W_{ij}^{\mathrm{acc}}
=
\frac{c_f}
{\left|c_f-\hat{\mathbf r}_{ij}\cdot\mathbf V_j(T_t)\right|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-0462dd6bc9619562)

**Absorption of geometric constants into $\kappa$:**

All geometric normalization factors (for example, $1/(4\pi)$ from spherical surface area) are absorbed into the coupling constant $\kappa$ by convention. The canonical per-hit law is therefore written with an explicit inverse-square factor together with the dimensionless transmitter-side acceleration weight $W_{ij}^{\mathrm{acc}}$.

**Dimensional analysis:**

$$
[\kappa] = \frac{[\text{Length}]^3}{[\text{Time}]^2 [\text{Polarity}]^2}, \quad [\mathbf A] = \frac{[\text{Length}]}{[\text{Time}]^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-0bdc9dc9cb68a65d)

The quadratic kinetic bookkeeping coefficient has whatever units make $\mu_{\text{arch}}\|\mathbf V\|^2$ an energy. In normalized units with $c_f=1$, $[\text{Length}]=[\text{Time}]$, and $\kappa$ has dimensions of $[\text{Length}]/[\text{Polarity}]^2$.

#### Receiver Kinematics (Radial vs Orthogonal Components)

At a given hit $(T_r;T_t)$, decompose the receiver's velocity into components parallel and orthogonal to the line of action $\hat{\mathbf{r}}_{ij}$:

$$
\mathbf V_i(T_r) = V_r \hat{\mathbf{r}}_{ij} + \mathbf V_\perp
$$

[View →](../../../../equation-mapping.html#corpus-equation-ac2348b607a55bbe)

where:

- $V_r = \mathbf V_i(T_r) \cdot \hat{\mathbf{r}}_{ij}$ (radial component; positive = moving away from emission point)
- $\mathbf V_\perp = \mathbf V_i(T_r) - V_r \hat{\mathbf{r}}_{ij}$ (orthogonal component)

**Instantaneous effect of the hit:**

Because $\mathbf A_{ij}(T_r;T_t) \parallel \hat{\mathbf{r}}_{ij}$, its instantaneous effect satisfies:

$$
\frac{d}{dT_r}\mathbf V_\perp\Big|_{\text{hit}} = \mathbf{0}, \quad \frac{d}{dT_r}V_r\Big|_{\text{hit}} = \mathbf A_{ij} \cdot \hat{\mathbf{r}}_{ij} = \kappa \, \sigma_{ij} \, \frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-f6fece95bc9e32ef)

A hit changes only the along-the-line velocity component at that instant; sideways motion is unaffected instantaneously. Over time, the changing radial motion alters the trajectory and therefore the subsequent orthogonal component.

**Translating-assembly deformation requirement:** The receiver kinematics described here must mechanically produce the moving-assembly deformation, branch-period stretch, and two-way signal-synchronization records that later observer-inference chapters consume. If Noether braids do not squash along the direction of motion and do not preserve one retained causal-root ledger while translating through the Noether sea, the downstream recovery program fails at the dynamics layer.

#### Work and Power

The **instantaneous power** (rate of kinetic energy change) from a single hit is:

$$
\frac{dE_k}{dT_r}\Big|_{\text{hit}} = \mu_{\text{arch}}\mathbf A_{ij}\cdot\mathbf V_i = \big(\mu_{\text{arch}} \mathbf A_{ij} \cdot \hat{\mathbf{r}}_{ij}\big) V_r = \mu_{\text{arch}}\,\kappa \, \sigma_{ij} \, \frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t) \, V_r
$$

[View →](../../../../equation-mapping.html#corpus-equation-d46b0d492e8dd8bf)

**Key insight:** There is **no instantaneous work** on the orthogonal component. Power depends only on the radial velocity $V_r$.

**Receiver displacement and successive-hit distance.** With the emission point held fixed, inward receiver displacement decreases separation and outward displacement increases it. Along a tracked simple causal root, the emission point also changes. Differentiating $r_{ij}=c_f(T_r-T_t)$ gives $dr_{ij}/dT_r=c_f(1-D_{r,ij}/D_{t,ij})$. Thus receiver radial velocity alone does not determine whether successive-hit separation grows or shrinks, even infinitesimally. The inverse-square factor increases when this total separation decreases; the full contribution also depends on the transmitter weight and line of action.

#### Moving Transceiver Geometry and Received Branch Strength

**Critical modeling note:**

- **Emission rule**: continuous and uniform in absolute time, as stated above
- **Spatial deposition**: velocity dependent because the surface indexed by $T_t$ is centered at the historical position $\mathbf X_j(T_t)$

The **emitted potential pattern in space** is velocity dependent because a moving transmitter centers the continuously indexed causal surfaces at different historical positions. On a simple root, the resulting transmitter-side weight is

$$
W_{ij}^{\mathrm{acc}}
=
\frac{c_f}
{\left|c_f-\hat{\mathbf r}_{ij}\cdot\mathbf V_j(T_t)\right|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-0462dd6bc9619562-2)

The receiver's instantaneous velocity is absent from this weight. Receiver motion still matters in three causal ways:

1. the receiver's current position selects the arriving root, separation, and line of action;
2. the signed derivative $D_r/D_t$ controls how that root is replayed as reception time advances;
3. acceleration changes the receiver's later path and therefore changes future transmissions and receptions.

For a uniformly moving transmitter and a fixed receiver, let

$$
\mathbf X_j(T_t)=\mathbf X_{j,0}+\mathbf V_{j,0}T_t,
\qquad
\beta_f=\frac{\|\mathbf V_{j,0}\|}{c_f},
\qquad
\cos\theta=
\frac{\mathbf V_{j,0}\cdot\hat{\mathbf r}_{ij}}
{\|\mathbf V_{j,0}\|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-fadd809f0c4b7cd4)

Then

$$
W_{ij}^{\mathrm{acc}}
=
\frac{1}{|1-\beta_f\cos\theta|},
$$

[View →](../../../../equation-mapping.html#corpus-equation-45facc4ba4712e59)

so, for $0\le\beta_f<1$, transmitter motion compresses the emitted surface density in forward directions and dilates it in trailing directions. For super-field-speed motion, the absolute denominator governs each retained branch, and a forward direction need not have greater weight than the stationary normalization. This is a transmitter-history effect, not a receiver-cadence multiplier and not an imported observer-level field law.

**Proposition 5 (exact transverse projection for a uniformly translating point cloud; derived).** Let two architrinos translate with the same constant velocity $\mathbf V=V\hat{\mathbf e}$, where $V=\|\mathbf V\|$ and $0\leq\beta_f=V/c_f<1$. At a reception time $T_r$, write their instantaneous ordered separation as
$$
\mathbf s
\equiv
\mathbf X_i(T_r)-\mathbf X_j(T_r)
=
d\hat{\mathbf n},
\qquad
\hat{\mathbf n}\cdot\hat{\mathbf e}=\cos\psi,
\qquad
d>0.
$$

[View →](../../../../equation-mapping.html#corpus-equation-a8a42914c7c81076)

Define
$$
\alpha(\beta_f,\psi)
\equiv
\sqrt{1-\beta_f^2\sin^2\psi},
\qquad
p(\beta_f,\psi)
\equiv
\alpha-\beta_f\cos\psi.
$$

[View →](../../../../equation-mapping.html#corpus-equation-1bcccdc91b71f160)

For the unique positive-delay partner root, let $y\equiv c_f(T_r-T_t)/d$. Uniform translation of the fixed point cloud and the causal-root constraint give
$$
\left\|
\hat{\mathbf n}+\beta_f y\hat{\mathbf e}
\right\|
=y,
\qquad
(1-\beta_f^2)y^2-2\beta_f\cos\psi\,y-1=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-4f1c75a1190b08da)

and therefore
$$
y
=
\frac{\alpha+\beta_f\cos\psi}{1-\beta_f^2}
=
\frac{1}{p}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-b3fab26714621246)

The arriving separation, line of action, transmitter-side factor, and acceleration weight are consequently
$$
r_{ij}=dy,
\qquad
\hat{\mathbf r}_{ij}
=
p\hat{\mathbf n}+\beta_f\hat{\mathbf e},
\qquad
D_{t,ij}=c_f\alpha p,
\qquad
W_{ij}^{\mathrm{acc}}=\frac{1}{\alpha p}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-ac614e7edb3064ed)

Substitution into the canonical per-hit law gives the exact general-orientation acceleration
$$
\boxed{
\mathbf A_{ij}
=
\kappa\,\sigma_{ij}\,
\frac{|q_iq_j|}{d^2}
\frac{
p^2\hat{\mathbf n}
+
\beta_f p\hat{\mathbf e}
}{\alpha}
}
$$

[View →](../../../../equation-mapping.html#corpus-equation-1d0a250393a3309a)

and, with $\hat{\mathbf n}_{\perp} \equiv \hat{\mathbf n}-(\hat{\mathbf n}\cdot\hat{\mathbf e})\hat{\mathbf e}$, its transverse projection is
$$
\boxed{
\mathbf A_{ij,\perp}
=
\kappa\,\sigma_{ij}\,
\frac{|q_iq_j|}{d^2}
\frac{p^2}{\alpha}
\hat{\mathbf n}_{\perp},
\qquad
\left\|\mathbf A_{ij,\perp}\right\|
=
\kappa\,
\frac{|q_iq_j|}{d^2}
\frac{
\sin\psi\,
\left(
\sqrt{1-\beta_f^2\sin^2\psi}
-\beta_f\cos\psi
\right)^2
}{
\sqrt{1-\beta_f^2\sin^2\psi}
}
}
$$

[View →](../../../../equation-mapping.html#corpus-equation-a12eb2b4ab9f67ce)

For perpendicular instantaneous separation, $\psi=\pi/2$, define
$$
\gamma_f
\equiv
\frac{1}{\sqrt{1-\beta_f^2}}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-801fb5600024ad12)

Here $\gamma_f$ is only an abbreviation produced by the Euclidean causal-root algebra; no relativistic transformation or observer-level law has entered the derivation. In this configuration $\alpha=p=1/\gamma_f$, so
$$
\boxed{
\mathbf A_{ij}
=
\kappa\,\sigma_{ij}\,
\frac{|q_iq_j|}{d^2}
\left(
\beta_f\hat{\mathbf e}
+
\frac{1}{\gamma_f}\hat{\mathbf n}
\right),
\qquad
\left\|\mathbf A_{ij,\perp}\right\|
=
\kappa\,
\frac{|q_iq_j|}{\gamma_f d^2}
}
$$

[View →](../../../../equation-mapping.html#corpus-equation-d963470881ff9f6b)

with no expansion or truncation in $\beta_f$. The general-orientation formula depends explicitly on $\psi$, so the $1/\gamma_f$ result is not an orientation-independent identity. Perpendicular separation is the only fixed orientation for which the displayed equality holds identically in $\beta_f$; isolated $\beta_f$-dependent angles may equal the same numerical value but do not extend the identity to a general orientation.

This proposition is derived from the canonical per-hit acceleration, the causal-root constraint, uniform translation of the fixed point cloud, and the declared uniform absolute-time emission measure that supplies $W_{ij}^{\mathrm{acc}}$. Its scope is one ordered partner hit with $0\leq\beta_f<1$ and nonzero instantaneous separation. The independent reference is the closed-form perpendicular projection $\kappa|q_iq_j|/(\gamma_f d^2)$; numerical evaluation can check the algebra but does not establish the proposition.

**Scope boundary and explicit non-claims.**

**Full-vector non-claim.** The full perpendicular-configuration vector does not reproduce the observer-level two-body comparison target. It retains the longitudinal component
$$
\mathbf A_{ij,\parallel}
=
\kappa\,\sigma_{ij}\,
\frac{|q_iq_j|}{d^2}
\beta_f\hat{\mathbf e}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9b2b5c6be243b416)

which is first order in $\beta_f$. Reversing the ordered transverse separation reverses the transverse component but leaves this longitudinal component unchanged.

**Parallel-separation non-claim.** For instantaneous separation parallel to the translation, the trailing receiver has magnitude $\kappa|q_iq_j|(1+\beta_f)/d^2$ and the leading receiver has magnitude $\kappa|q_iq_j|(1-\beta_f)/d^2$. The observer-level comparison target instead assigns $\kappa|q_iq_j|(1-\beta_f^2)/d^2$ to both. The symmetric part is therefore already wrong at order $\beta_f^2$.

**Fixed-point-cloud constant-group-velocity non-claim.** The perpendicular pair sum is nonzero:
$$
\mathbf A_{ij}+\mathbf A_{ji}
=
2\kappa\,\sigma_{ij}\,
\frac{|q_iq_j|}{d^2}
\beta_f\hat{\mathbf e}
$$

[View →](../../../../equation-mapping.html#corpus-equation-56fc877d86d46f7c)

Thus a two-member configuration with fixed perpendicular separation cannot keep the assumed common constant velocity under the canonical partner-hit law. This is an acceleration statement, not a primitive mechanical-momentum claim.

**Covariance and recovery non-claim.** The result does not establish Lorentz covariance of the substrate law, an observer-level two-body law, a translating assembly branch, or a common clock-ruler-momentum response.

The result is therefore one exactly recovered projection obtained without relativistic input. It shows that the canonical transmitter-side acceleration weight contains the required geometric factor on this branch, while the longitudinal residual and pair sum sharpen the separate question of what is missing from the line of action. The fixed-point-cloud translation geometry does not by itself identify the transmitter-side origin uniquely: because $\mathbf V_i=\mathbf V_j$ here, replacing $D_t$ by $D_r$ leaves the weight unchanged. The transmitter-side attribution instead comes from the uniform-emission causal-surface-density derivation above.

**Falsifiers and attribution check.**

1. In normalized units $c_f=1$ with $\kappa=|q_iq_j|=d=1$, the perpendicular projection must equal $\sqrt{1-\beta_f^2}$. At $\beta_f=0.9$ and $0.99$ it must be, respectively, approximately $0.4358898944$ and $0.1410673598$. Any departure at any order overturns the exact projection claim.
2. At any $\beta_f>0$, direct evaluation of the full perpendicular vector must retain a longitudinal component of signed magnitude $\kappa\sigma_{ij}|q_iq_j|\beta_f/d^2$. A vanishing component contradicts the proposition and indicates an incorrect evaluator.
3. Replacing transmitter velocity by the other member's velocity inside the weight on this fixed point-cloud branch must leave the result unchanged because the velocities are equal. That outcome overturns any claim that this projection alone uniquely identifies a transmitter-side weight, but it does not overturn the projection algebra. A discriminating check must instead hold the arriving root and transmitter state fixed while varying $\mathbf V_i$, or use $\mathbf V_i\ne\mathbf V_j$. The canonical per-hit strength must remain unchanged; dependence on $\mathbf V_i$ falsifies the transmitter-side-only acceleration weight.

#### Exact Fixed Point-Cloud Residual

This calculation is a deliberately restricted negative control. Assume $\mathbf X_i(T)=\mathbf R_i+\mathbf U T$ for every member, so every internal velocity relative to the group center vanishes and every pair distance is constant. Candidate braids do not satisfy those assumptions: their members orbit internally and their pair distances generally vary with time.

This subsection tests whether a frozen point cloud can move at constant group velocity without deforming. It does not test an orbiting assembly.

The perpendicular example is one orientation of the resulting general three-dimensional formula. Let an instantaneous unordered pair have unit separation $\hat{\mathbf n}_{ij}$, common constant group velocity $\mathbf V=\beta_f c_f\hat{\mathbf e}$, and signed inverse-square coefficient
$$
w_{ij}
\equiv
\sigma_{ij}\frac{|q_iq_j|}{d_{ij}^{2}}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-1b624786be42d0fe)

Adding the two ordered canonical partner hits gives
$$
\boxed{
\mathbf A_{ij}+\mathbf A_{ji}
=
2\kappa\beta_f w_{ij}
\left[
\hat{\mathbf e}
-2(\hat{\mathbf n}_{ij}\cdot\hat{\mathbf e})\hat{\mathbf n}_{ij}
\right].
}
$$

[View →](../../../../equation-mapping.html#corpus-equation-7778eab0a578ac7c)

This expression is exact only for the fixed-point-cloud common-translation ansatz and does not assume that the pair lies in a selected plane.

Delayed partner hits do not usually cancel when the whole pair is assigned one common velocity. Their leftover depends only on the group-velocity direction and the pair's instantaneous direction and signed strength.

This is not repaired by replacing the velocity sum with a polarity-weighted one. Like-polarity weighting preserves the common-mode residual; for an unlike-polarity pair it instead leaves a nonzero separation-direction component. More generally, a universal differentiable mechanical map $\sum_i f(\mathbf V_i)$ has local rate $D f(\mathbf V)\sum_i\mathbf A_i$ on a common-group-velocity state, so any nondegenerate local response inherits the obstruction. The theory has not derived $f$, and the quadratic $K_\mu$ map remains a bookkeeping convention.

The acceleration test does not depend on a mass or momentum definition. A future kinetic account can change the conservation ledger, but it cannot make an assumed constant velocity constant when its calculated time derivative is nonzero.

For an $N$-member fixed point cloud, define the signed second-moment operator
$$
W\equiv\sum_{i<j}w_{ij},
\qquad
\mathsf M\equiv
\sum_{i<j}w_{ij}\hat{\mathbf n}_{ij}\hat{\mathbf n}_{ij}^{\mathsf T},
\qquad
\mathsf K\equiv W\mathsf I-2\mathsf M.
$$

[View →](../../../../equation-mapping.html#corpus-equation-9c71a04e44640980)

The total common-mode acceleration residual is
$$
\boxed{
\sum_i\mathbf A_i
=
2\kappa\beta_f\,\mathsf K\hat{\mathbf e}.
}
$$

[View →](../../../../equation-mapping.html#corpus-equation-d2effc73c80f5993)

Therefore the exact null condition for a declared group-velocity direction is
$$
\mathsf K\hat{\mathbf e}=\mathbf0,
\qquad\text{equivalently}\qquad
\mathsf M\hat{\mathbf e}=\frac{W}{2}\hat{\mathbf e}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-b6ba1702f161d2ba)

Cancellation is a signed directional-balance condition, not merely a head count or a visual symmetry claim.

In a plane containing the group-velocity direction, write $\hat{\mathbf n}_{ij}=(\cos\psi_{ij},\sin\psi_{ij},0)$ in that plane. The null condition becomes the vanishing signed second harmonic
$$
\sum_{i<j}w_{ij}e^{2\mathrm i\psi_{ij}}=0.
$$

[View →](../../../../equation-mapping.html#corpus-equation-daf1c5952b5aca0e)

A regular triangle and regular square satisfy this planar condition for equal like-polarity weights. An alternating-polarity square also satisfies it because its edge and diagonal direction orbits cancel separately. By contrast, rotational symmetry about the group-velocity axis only removes transverse components in three dimensions; it does not by itself impose the required polar second moment. For example, an equal-weight regular tetrahedron has $\mathsf M=(W/3)\mathsf I$, hence $\mathsf K=(W/3)\mathsf I$ and no nonzero group-velocity direction null.

Threefold symmetry is sufficient only in the appropriate planar second-harmonic setting. A three-dimensional object can look highly symmetric and still retain a common-group-velocity residual.

If the fixed point cloud has an eigenmode $\mathsf K\hat{\mathbf e}=\lambda\hat{\mathbf e}$ and $\mathbf U=N^{-1}\sum_i\mathbf V_i$, then the local common-mode estimate is
$$
\frac{d\mathbf U}{dT}
=
\frac{2\kappa\lambda}{Nc_f}\mathbf U,
\qquad
\tau_{\mathrm{drift}}
=
\frac{Nc_f}{2\kappa|\lambda|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-5668d5c837b947bd)

Writing $\kappa|\lambda|/N=C_g a_{\mathrm{int}}$ and $t_{\mathrm{dyn}}=v_{\mathrm{int}}/a_{\mathrm{int}}$ gives
$$
\frac{\tau_{\mathrm{drift}}}{t_{\mathrm{dyn}}}
=
\frac{c_f}{2C_gv_{\mathrm{int}}}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-fd4d478b0c1fc3f1)

Within this fixed point-cloud ansatz, the often-used $c_f/v_{\mathrm{int}}$ scaling is therefore only an order-of-magnitude statement with a geometry coefficient; comparison with a full cycle adds the cycle's own numerical factor. A time-dependent internal geometry requires a return-map or Floquet calculation rather than this frozen exponential estimate.

A nonzero residual forbids indefinite translation of that fixed point cloud, but it does not by itself say whether visible deformation takes one cycle or many.

The independent reference for the pair formula is direct closed-form addition of the two ordered roots in Proposition 5. The separately implemented [fixed point-cloud residual analyzer](../../../../scripts/equation-mapping/analyze-fixed-point-cloud-residual.mjs) checks the matrix identity, planar nulls, and the tetrahedral negative control. It is not a Borg-catalog evaluator. Sampling a prescribed orbit at frozen phases while discarding its internal velocities does not evaluate that orbit's history and supplies no necessary condition for a moving assembly.

The point-cloud analyzer checks the algebra above and nothing more. It cannot pass or fail an orbiting candidate.

#### Relative-Periodic Moving-Assembly Test

A translating orbiting assembly must be tested on its actual moving history. For constant group speed $u$ along $\hat{\mathbf e}$, write a candidate branch as
$$
\mathbf X_a^{(u)}(T)
=
uT\hat{\mathbf e}+\boldsymbol\xi_a^{(u)}(T).
$$

[View →](../../../../equation-mapping.html#corpus-equation-0fcc62bcc9218026)

The internal orbit may change with $u$; it is not required to remain an undeformed copy of the rest orbit. Relative-periodic closure requires a period $P_u$ and an allowed member permutation $\pi$ such that
$$
\boldsymbol\xi_a^{(u)}(T+P_u)
=
\boldsymbol\xi_{\pi(a)}^{(u)}(T),
\qquad
\dot{\boldsymbol\xi}_a^{(u)}(T+P_u)
=
\dot{\boldsymbol\xi}_{\pi(a)}^{(u)}(T).
$$

[View →](../../../../equation-mapping.html#corpus-equation-21740688be1b2c54)

After one cycle, the assembly may have moved as a whole and identical members may have exchanged roles, but the complete internal position and velocity pattern must return.

The pair distances are periodic under the same relabeling, not constant:
$$
d_{ab}(T+P_u)
=
d_{\pi(a)\pi(b)}(T).
$$

[View →](../../../../equation-mapping.html#corpus-equation-799ba33d1006de93)

The branch must satisfy the full master-equation residual on the evolved history,
$$
\mathbf R_a^{(u)}(T_r)
\equiv
\ddot{\mathbf X}_a^{(u)}(T_r)
-
\sum_j\sum_{T_t\in\mathcal C_{aj}(T_r)}
\mathbf A_{aj}(T_r;T_t)
=
\mathbf0.
$$

[View →](../../../../equation-mapping.html#corpus-equation-95f106e15319ebdc)

Orbital acceleration and every delayed hit remain in the test. A snapshot-only cancellation cannot substitute for this equation.

The delayed ledger must close with the orbit. Each retained root must map as
$$
(a,j,T,T_t)
\longmapsto
(\pi^{-1}(a),\pi^{-1}(j),T+P_u,T_t+P_u),
$$

[View →](../../../../equation-mapping.html#corpus-equation-4882dbbe09f516e2)

The inverse permutation follows from the declared convention: $\boldsymbol\xi_{\pi^{-1}(a)}^{(u)}(T+P_u)=\boldsymbol\xi_a^{(u)}(T)$. Applying this relabeling to both events preserves their separation and delay under the common translation. The map must preserve root identity, multiplicity, $D_t$, acceleration weight, inactive intervals, finite-memory contents, and event conventions. Acceptance then requires an EOM-solver evolution record, the full position-velocity return residual modulo translation and permutation, the master-equation residual along the orbit, and the applicable stability or Floquet certificate.

A successful moving assembly is a repeated solution of the complete delayed dynamics, not a sequence of geometrically attractive pictures.

Prescribed-geometry records may be checked for closure of their declared chart, but that is an integrity check only. Because they were not produced by the EOM solver, they cannot establish or refute existence or stability of a relative-periodic moving branch.

For a small-group-speed continuation from a rest branch, the useful first-order expansion is
$$
\boldsymbol\xi^{(u)}
=
\boldsymbol\xi^{(0)}
+u\boldsymbol\chi
+O(u^2).
$$

[View →](../../../../equation-mapping.html#corpus-equation-bcaef920d8bfc163)

Substitution into the full delayed equation gives a periodic correction problem of the form
$$
\mathcal L\boldsymbol\chi
=
-\mathbf B_{\hat{\mathbf e}},
$$

[View →](../../../../equation-mapping.html#corpus-equation-de4fdd27013b912e)

after the neutral translation, phase, and allowed relabeling modes are fixed. Here $\mathcal L$ is the full delayed linearization about the rest branch and $\mathbf B_{\hat{\mathbf e}}$ is the constant-group-velocity defect.

The first question is whether the internal orbit can deform slightly so that all delayed accelerations still close. Setting the first-order deformation to zero tests an undeformed translating copy of the rest orbit. The fixed point-cloud restriction additionally sets all internal velocities to zero, so its residual is not a necessary condition for an orbiting moving branch.

> Claim grade: derived for the relative-periodic conditions as necessary acceptance conditions, not for the existence of any branch. Falsifier: a genuine relative-periodic solution of the full Master Equation that fails one of these conditions would refute its necessity; failure of a frozen point-cloud overlay does not.

#### Restricted Transmitter-History Cancellation Family

The canonical law's perpendicular projection differs from the commonly used observer-level two-body comparison target in its longitudinal component. A constant rescaling of $\kappa$ cannot reconcile the two forms because their relative gap varies as $\gamma_f^2$.

That mismatch does not prove that receiver velocity is mathematically necessary. Define the inertially extrapolated separation at a causal hit,
$$
\mathbf s_{ij}
\equiv
\mathbf r_{ij}
-\mathbf V_j(T_t)(T_r-T_t),
$$

[View →](../../../../equation-mapping.html#corpus-equation-ce840aa6df8507de)

and consider the transmitter-history-only candidate family
$$
\mathbf A_{ij}^{H}
=
\kappa\sigma_{ij}|q_iq_j|\,
H(b_j^2,\zeta_{ij}^2)
\frac{\mathbf s_{ij}}{\|\mathbf s_{ij}\|^3},
$$

[View →](../../../../equation-mapping.html#corpus-equation-c25271f8247ac86b)

where
$$
b_j^2=\frac{\|\mathbf V_j(T_t)\|^2}{c_f^2},
\qquad
\zeta_{ij}
=
\frac{\mathbf V_j(T_t)\cdot\mathbf s_{ij}}
{c_f\|\mathbf s_{ij}\|},
\qquad
H(b^2,0)=\sqrt{1-b^2}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-59e8ecc06367f929)

For fixed-point-cloud common translation, reversing the pair sends $\mathbf s_{ij}\mapsto-\mathbf s_{ij}$ while leaving the two scalar arguments unchanged. The pair therefore cancels exactly, receiver velocity remains absent, and the declared transverse target is recovered. The simplest member uses $H=\sqrt{1-b^2}$.

The three requested algebraic properties can coexist without adding receiver velocity. The price is a different line of action and a different transmitter weight.

This family is guessed, not derived. It is not the canonical law, does not follow from the current uniform-emission surface-density argument, and has not been obtained from the accepted scalar action scaffold. It changes both the emission-site line of action and the root-density weight. The live closure question is therefore whether an Architrino-native wake construction derives one such member while preserving the accepted causal and conservation obligations. Deriving the canonical emission-site line of action and uniform emission measure from that family would falsify the stated incompatibility; showing that every admissible transmitter-history action reduces to the canonical residual would eliminate the family.

At kernel-class comparison level, a scalar causal kernel $\delta(\tilde g)/r$ supplies only a scalar root Jacobian, whereas a vector-current direct-action comparison contains an additional velocity-contraction numerator. Replacing that contraction by a constant is therefore a plausible structural source of the missing cancellation terms. This is an inferred comparison, not a derivation: causal-only time asymmetry and unresolved variation residuals can also contribute. A complete variation that closes the fixed-point-cloud residual without such a contraction would overturn this diagnosis.

#### Receiver Turning Is Not an Acceleration Singularity

The receiver-side factor

$$
D_{r,ij}
=
c_f-\hat{\mathbf r}_{ij}\cdot\mathbf V_i(T_r)
$$

[View →](../../../../equation-mapping.html#corpus-equation-63b0e9a497cd90c5)

appears in the signed root-playback derivative

$$
\frac{dT_{t,\ell}}{dT_r}
=
\frac{D_{r,ij}}{D_{t,ij}}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-446bd08d1ec02117)

When $D_{r,ij}=0$, the tracked emission time has a stationary point as a function of reception time. The causal root does not disappear, and its acceleration does not go silent. A static transmitter with $D_t=c_f$ supplies $W^{\mathrm{acc}}=1$ whether the receiver is stationary, momentarily satisfies $D_r=0$, or has $D_r<0$.

This cleanly separates two events:

- $D_t=0$ is a transmitter-side fold or higher singularity and requires the declared fold or singular-event route.
- For $D_t\ne0$, $D_r=0$ makes the tracked emission time stationary. Playback reverses only if $D_r/D_t$ changes sign; vanishing alone does not imply reversal. This event is not an acceleration pole or zero and does not by itself invalidate the simple-root chart.

There is therefore no receiver-velocity resistance tensor and no primitive field-speed barrier in the Master Equation. Any effective damping, velocity-dependent assembly response, or observer-level magnetic-like behavior must be derived from delayed multi-branch geometry and wake-state evolution rather than inserted as an instantaneous receiver multiplier.

---

### Delay Differential Equation (DDE) Formulation

#### State Vector and Evolution

Define the **state vector** for architrino $i$:

$$
\mathsf Z_i(T) = \begin{pmatrix} \mathbf X_i(T) \\ \mathbf V_i(T) \end{pmatrix} \in \mathbb{R}^6
$$

[View →](../../../../equation-mapping.html#corpus-equation-de59930e803903fd)

The Master EOM is a **second-order history-dependent equation** in $\mathbf X_i$, or equivalently a **first-order delayed system** in $\mathsf Z_i$. The instantaneous vector alone is not the full evolution state; the acceleration also requires the admitted transmitter histories:

$$
\frac{d\mathsf Z_i}{dT} = \begin{pmatrix} \mathbf V_i(T) \\ \mathbf A_i(T) \end{pmatrix}
$$

[View →](../../../../equation-mapping.html#corpus-equation-571a29cc12708e85)

At a receiver evaluation event, set the generic evolution parameter to $T=T_r$. The branch-resolved acceleration is then

$$
\mathbf A_i(T_r)
=
\sum_{j} \sum_{T_t \in \mathcal{C}_{ij}(T_r)}
\kappa \, \sigma_{ij} \,
\frac{|q_i q_j|}{r_{ij}^2}
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\, \hat{\mathbf{r}}_{ij}
$$

[View →](../../../../equation-mapping.html#corpus-equation-90ef81ce19629159)

#### Causal Functional Form

The acceleration $\mathbf A_i(T_r)$ depends on the **history** of all worldlines $\{\mathbf X_j(T') : T' < T_r\}$ through the implicit causal constraint:

$$
\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-40566c3998a7df11-2)

This makes the system a **delay differential equation (DDE)** with **state-dependent delays** (the delay $\Delta_j = T_r-T_t$ is not constant; it depends on the solution itself).

**Functional notation:**

$$
\frac{d\mathsf Z_i}{dT} = \mathcal{F}\Big[\mathsf Z_i(T), \{\mathsf Z_j(\cdot)\}_{j}, T\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-b9175fdad3255977)

where $\mathcal{F}$ is a **causal functional**: it depends on the current state $\mathsf Z_i(T)$ and the past states $\{\mathsf Z_j(T') : T' < T\}$ of all architrinos (including $i$ itself for self-hits).

#### Mollified Causal-Wake Regularization

The ideal model uses **surface-delta causal wake surfaces** in the emission-time integral. On a simple branch with a distance floor and a Jacobian floor, the delta collapses to a continuous reception-time branch contribution weighted by the transmitter-side acceleration weight; singular or impulse-like behavior arises only when branches hit collision support, lose transversality, accumulate, or are sampled as unresolved numerical events. One may treat the singular limit as a measure-valued branch law, or regularize by replacing the surface delta with a narrow wake surface of thickness $\eta > 0$:

$$
\delta(r - c_f\Delta) \longrightarrow \delta_\eta(r - c_f\Delta) = \frac{1}{\sqrt{2\pi}\,\eta} \exp\!\Big(-\frac{(r - c_f\Delta)^2}{2\eta^2}\Big)
$$

[View →](../../../../equation-mapping.html#corpus-equation-b6e1afdb2502e398)

while preserving total emission $q$.

**Effect:** On a controlled positive-separation history neighborhood, regularization can yield continuous acceleration diagnostics. A joined classical solution additionally requires a well-defined evolution functional, compatible initial history, and an applicable existence theorem; finite root count and a Jacobian floor alone do not establish those conditions.

**In the super-field-speed regime** ($\|\mathbf V_a\| > c_f$), multiple self-roots can occur; summing over all causal times with an integrable regularization gives a finite contribution only while the active-root count, separation floor, Jacobian floor, and transmitter-side acceleration weight remain controlled.

**Convergence requirement:** As $\eta \to 0$, numerical solutions must converge to a well-defined limit. If a theorem or simulation also introduces the auxiliary short-distance core regulator $\epsilon_c$, it must separately demonstrate the $\epsilon_c\to0^+$ recovery of the canonical positive-separation kernel and declare whether the regulated amplitude remains polarity-blind apart from $\sigma_{ij}|q_i q_j|$. A polarity-dependent regulated kernel is a new closure claim and must preserve the same causal-root, symmetry, and event-ledger checks before it can be used in an assembly or blackbody argument. No regulator value at $r=0$ defines an ordinary causal hit or coincidence response.

#### Conditional Well-Posedness for the Auxiliary Finite-Width Model

To state the existence-and-uniqueness target for the finite-$\eta$ regularization precisely, write the dynamics as a state-dependent delay system in first-order form:
$$
\frac{d\mathbf Y}{dT}=\mathcal{G}(\mathbf Y_T),\qquad
\mathbf Y_T(\theta)=\mathbf Y(T+\theta),\ \theta\in[-h,0]
$$

[View →](../../../../equation-mapping.html#corpus-equation-6b991106182a29cd)

Let $\mathcal{H}=C^1([-h,0],\mathbb{R}^{6N})$ be the ambient history space. The position and stored velocity components must satisfy $\partial_\theta\phi_X=\phi_V$ on a physical history. Root extraction uses the implicit-function theorem in the differentiability class
$$
C^1
$$

[View →](../../../../equation-mapping.html#corpus-equation-54616ce70f194ece)

A formulation based on bounded weak derivatives instead uses a space such as
$$
W^{1,\infty}([-h,0],\mathbb{R}^{6N})
$$

[View →](../../../../equation-mapping.html#corpus-equation-bd14516c5e69a043)

An absolutely continuous history formulation requires its own theorem and join convention. These choices are not interchangeable merely because they encode the same causal-root equation.

**Assumptions (regularized regime):**

- **(W1) Kernel regularity:** $\delta_\eta$ is $C^1$, bounded, and integrable.
- **(W2) Uniform branch finiteness:** on the considered history neighborhood, each pair $(i,j)$ has at most $B_{ij}<\infty$ active causal branches.
- **(W3) Root transversality:** for every active branch $\Delta_{ij,\ell}$,
  $$
  \left|\partial_\Delta g_{ij}(\Delta,\phi)\right|\ge \nu>0,
  \qquad
  g_{ij}(\Delta,\phi)=\|\phi_i(0)-\phi_j(-\Delta)\|-c_f\Delta
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-0f2702a3c4737cdc)

- **(W4) Distance floor on the branch support:** $\|\phi_i(0)-\phi_j(-\Delta_{ij,\ell}(\phi))\|\ge d_{\min}>0$.
- **(W5) Bounded charges/couplings:** $\kappa$, $|q_i|$ finite.

**Compatible-history theorem target.** Let $\mathcal U\subset\mathcal H$ be the admissible history neighborhood of a specified evolution functional $\mathcal G$. A joined $C^1$ solution must have initial history in $\mathcal M=\{\phi\in\mathcal U:\phi'(0)=\mathcal G(\phi)\}$. This condition equates the derivative from the prescribed past with the derivative demanded by forward evolution. For two distinct stationary unlike histories, the past velocity derivative is zero while the endpoint partner acceleration is nonzero, illustrating why an arbitrary smooth history does not qualify.

Assume in addition that $\mathcal G$ satisfies the differentiability, extension, and local existence hypotheses of an applicable solution-manifold theorem on this compatible domain, with controlled memory endpoints and inactive roots. Then the intended conclusion is that every $\phi^0\in\mathcal M$ has a unique local solution for some $\Delta T>0$:
$$
\mathbf{Y}\in C^1([T_{\mathrm{init}}-h,T_{\mathrm{init}}+\Delta T),\mathbb{R}^{6N}),\qquad \mathbf{Y}_{T_{\mathrm{init}}}=\phi^0
$$

[View →](../../../../equation-mapping.html#corpus-equation-895203daa899cb12)

Under the same applicable theorem the solution has a unique maximal continuation. The following bounds are necessary components of the proposed continuation argument on each finite interval:
$$
\sup_{T<T^\ast}\|\mathbf V(T)\|<\infty,\quad
\inf_{T<T^\ast,\ i,j,\ell} r_{ij,\ell}(T)>0,\quad
\inf_{T<T^\ast,\ i,j,\ell}|\partial_\Delta g_{ij,\ell}(T)|>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-df9ae82933b9f65d)

and
$$
\sup_{T<T^\ast,\ i,j}B^{\mathrm{active}}_{ij}(T)<\infty
$$

[View →](../../../../equation-mapping.html#corpus-equation-77834eb14ccd82e8)

To conclude $T_{\max}=\infty$, these bounds must keep the history inside the continuation domain of that theorem, with endpoint, inactive-root, and functional regularity bounds controlled as well. The displayed bounds alone are not a proved global criterion. Here $r_{ij,\ell}(T)$ denotes the transmitter-receiver distance on branch $\ell$. The active-root count is denoted by
$$
B^{\mathrm{active}}_{ij}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-4bf994e3495eadaf)

The count refers to the receiver-transmitter pair
$$
(i,j)
$$

[View →](../../../../equation-mapping.html#corpus-equation-6f90e0f43a7344fc)

Only emission times inside the declared memory horizon are counted at reception time
$$
T
$$

[View →](../../../../equation-mapping.html#corpus-equation-fea9020f3f30fc8d)

**Reduction to the external well-posedness hypotheses.**

1. On a neighborhood with fixed root membership and controlled memory boundaries, (W3) makes each active delay branch simple; the Implicit Function Theorem gives $\Delta_{ij,\ell}(\phi)\in C^1$ on a neighborhood of $\phi^0$.
2. Each per-branch acceleration term is a composition of $C^1$ maps (evaluation, subtraction, norm, mollifier, and unit-direction projection). By (W4), denominators stay away from zero; by (W5), coefficients are bounded. Hence each branch term is locally Lipschitz in $\phi$.
3. For an explicitly specified root-resolved functional, (W2) bounds the finite sum of branch terms. This does not by itself justify replacing the full finite-width integral by that sum. A Gaussian mollifier has noncompact support, so its integral samples more than the root locations; positive-distance or fixed-core bounds and integral regularity must cover that full support.
4. The initial history must lie in the compatible domain $\mathcal M$. State-dependent-delay existence and uniqueness theory on Banach spaces is the intended framework; the solution-manifold results of [Walther (2003)](https://doi.org/10.1016/j.jde.2003.07.001), for example, impose differentiability and extension conditions that have not been verified here.
5. If an applicable theorem covers this functional and history space, its continuation criterion would reduce finite-time breakdown to leaving every bounded subset of the admissible set, including unbounded speed, vanishing separation on active support, transversality loss or root accumulation, and unbounded active branch-count growth.

This argument identifies a theorem scheme, not a verified application to the auxiliary finite-width functional. The actual functional, its compatible domain, support estimates, extension properties, and continuation bounds must be established together. Local uniqueness and global continuation remain inferred targets. The ideal $\eta\to0$ surface-delta limit additionally requires separate control of singular branches and root accumulation.

> Claim grade: derived for the necessary endpoint compatibility; inferred for applicability of the local existence and continuation scheme to the declared model. Falsifier: incompatible one-sided derivatives reject a proposed joined $C^1$ solution; failure of the functional's extension or existence hypotheses, or distinct local solutions from the same compatible history, rejects the respective application claim.

#### Finite-Continuation Criterion for Global Comparisons

The compatible-history well-posedness target supplies a conditional comparison framework for [General Relativity](../spacetime/general-relativity.md#global-continuation-and-cosmic-censorship-comparison) and [Singularity Resolution](../spacetime/singularity-resolution.md#cauchy-horizon-comparison-pressure). The finite-width family below is an auxiliary example. Its size does not establish continuation of the Master Equation or determine a unique global spacetime from observer records. Transfer to the Master Equation requires convergence of the complete evolved histories and boundary data, together with existence and uniqueness in the claimed limiting solution class.

For a compact subsystem $\Omega$ and window $W=[T_i,T_f]$, fix one complete initial history $\mathbf Y_{T_i}$ and boundary wake record $\mathcal{B}_{\partial\Omega}|_W$ for the declared auxiliary functional. Let $\mathcal{A}_{\Omega,W}^{(\eta)}$ contain its admissible branch charts satisfying (W1)-(W5), the compatible-history and functional-domain conditions, and the required memory and support bounds on $W$. The associated family of final histories is
$$
\mathfrak{S}_{\Omega,W}^{\mathrm{ME},\eta}
=
\left\{
\mathbf{Y}_{T_f}^{a}
:
a\in\mathcal{A}_{\Omega,W}^{(\eta)},
\ \mathbf{Y}_{T_f}^{a}
\text{ is generated by the declared auxiliary functional from }
\left(\mathbf{Y}_{T_i},\mathcal{B}_{\partial\Omega}|_W\right)
\right\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-d60d8e392bd6977c)

The notation $\mathrm{ME},\eta$ identifies the auxiliary family associated with the Master Equation recovery target; it does not identify its members as Master Equation solutions. A necessary finiteness condition for this comparison is
$$
0<\left|\mathfrak{S}_{\Omega,W}^{\mathrm{ME},\eta}\right|<\infty
$$

[View →](../../../../equation-mapping.html#corpus-equation-548a520d042a52a9)

with every element carrying its complete causal-root record, declared energy diagnostic or exact charge, and boundary wake data. Under an applicable existence-and-uniqueness theorem for the fixed complete data, the family must contain exactly one final history. Finiteness alone is weaker, and none of these auxiliary-model conditions certifies continuation of the Master Equation.

The cardinality is itself a structural diagnostic:

- $\left|\mathfrak{S}_{\Omega,W}^{\mathrm{ME},\eta}\right|=0$ means no final history is represented by the admitted construction; distinguishing nonexistence from an incomplete chart construction requires a separate argument.
- $\left|\mathfrak{S}_{\Omega,W}^{\mathrm{ME},\eta}\right|=1$ means that construction supplies one final history. Uniqueness of the entire intervening evolution still requires the applicable theorem; distinct trajectories can in principle end with the same finite history segment.
- $2\le\left|\mathfrak{S}_{\Omega,W}^{\mathrm{ME},\eta}\right|<\infty$ means inequivalent final histories arise from the same stipulated complete data. This would contradict an applicable uniqueness theorem; it is not deterministic multistability.
- $\left|\mathfrak{S}_{\Omega,W}^{\mathrm{ME},\eta}\right|=\infty$ likewise fails the stated finite-family target. Cardinality alone does not identify the cause as root accumulation, noncompactness, or a gluing obstruction.

When a family member is represented by its entire compatible branch record over $W$, the proposed gluing notation is
$$
\mathfrak{S}_{\Omega,W}^{\mathrm{ME},\eta}
\subset
H^0(W;\mathcal{F}_{\mathrm{root}})
$$

[View →](../../../../equation-mapping.html#corpus-equation-210bb933126c8c9e)

after the initial and boundary data and auxiliary functional have been fixed. Interpreting $H^0$ as a space of sections requires the restriction and gluing structure described earlier; a failed construction alone does not establish a nonzero cohomology class. For record-limited comparisons, form a separate family by varying complete initial and boundary data over all states consistent with the observer's record. Several members of that family can reflect different deterministic basins without assigning several futures to one complete state. An observer quotient and basin weights require their own equivalence relation and measure. These constructions remain conditional mathematical comparisons until their recovery of the Master Equation is established.

## Operational Principles, Self-Interaction, and Examples

### Core Principles (Operational Summary)

#### Superposition

**Statement:** The canonical acceleration contributions superpose linearly. Where the local scalar representatives and common regular chart established in [Superposition and Local Wake Geometry](#superposition-and-local-wake-geometry) exist, their scalar sum is

$$
\Phi_{\text{net}}(\mathbf X, T) = \sum_{i} \Phi_i(\mathbf X, T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-0656af3bfbbee2de)

For a finite set of those scalar representatives, gradient linearity reproduces the acceleration sum. An infinite scalar sum additionally needs convergence and interchange of the gradient with summation; neither follows from the displayed notation. The canonical total acceleration is the **vector sum** of the admitted causal contributions at the receiver event.

**Operational implication:** Every architrino is continuously immersed in the superposed wakes of all others (and, when the same-transmitter root condition permits, its own). Each causal contribution carries $1/r^2$ distance weighting and the transmitter-side acceleration weight $W^{\mathrm{acc}}$. A finite retained sum still needs bounds on its omitted contributions before it can approximate the complete law; cancellation and shielding require quantitative control.

Inverse-square dilution alone is not a global convergence theorem. For an infinite transmitter family, a branch chart must declare a summation or continuum prescription under which
$$
\lim_{R\to\infty}
\sum_{j:\|\mathbf X_j\|<R}
\sum_{T_t\in\mathcal{C}_{ij}(T_r)}
\mathbf A_{ij}(T_r;T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-7e2f11f4fb23e401)

exists under the declared prescription. Neutrality, angular cancellation and shielding must supply bounds sufficient to establish that limit. A screened kernel, finite horizon or subtraction must be identified as an exact reformulation with its required boundary account, a controlled approximation, or an auxiliary comparison. None establishes the complete-law limit merely by being named. Individual inverse-square falloff alone does not define the infinite acceleration sum.

#### Velocity Dependence

**Statement:** The dynamics are **delayed** and **radial in direction**. The received acceleration magnitude is modulated by the transmitter-side acceleration weight $W_{ij}^{\mathrm{acc}}$. Transmitter motion controls this factor. Receiver motion controls signed root playback and affects the kinetic-rate diagnostic through its radial velocity, but it does not multiply the arriving acceleration.

**Self-interaction requirement:** Self-hit requires super-field-speed interval history: the worldline must exceed $c_f$ somewhere along a nontrivial emission-to-reception interval, except for the degenerate field-speed tangent case excluded by the simple-root branch condition. Curvature alone is insufficient if $\|\mathbf V_a\| < c_f$ everywhere on the relevant interval.

**Persistent memory:** Once an architrino has exceeded $\|\mathbf V\| > c_f$ in its past and emitted wake surfaces, it can **later slow down** to $\|\mathbf V\| < c_f$ and **still receive self-hits** from those earlier emissions. The self-hit regime is **not instantaneously tied to current velocity**; it is a **path-history memory effect**.

#### Causality and Locality

**Direct wake support:** A wake emitted at event $A=(T_A,\mathbf X_A)$ can reach $B=(T_B,\mathbf X_B)$ only on its expanding surface:

$$
T_B > T_A \quad \text{and} \quad \|\mathbf X_B - \mathbf X_A\| = c_f(T_B - T_A)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2d525134c862a100)

The surface is fixed by the emission event and wake speed. If a relay consists entirely of wake-propagation legs, the triangle inequality puts its endpoint inside the filled cone $\|\mathbf X_B-\mathbf X_A\|\le c_f(T_B-T_A)$. A general inherited influence also involves the intervening architrino histories and later emission sites. Since architrino speed is not universally bounded by $c_f$, direct surface support alone proves no filled-cone bound for those histories or for an operational signal. Such a bound requires a separate dynamical and observer-channel derivation.

**No instantaneous direct interaction:** Every positive-separation causal hit has positive elapsed emission-to-reception time. Each emitted wake propagates at $c_f$.

**Event-locality at the receiver:** The Master EOM is evaluated **at the receiver event**: only the causal wake surfaces intersecting $\mathbf X_i(T_r)$ contribute to the acceleration there and then. However, it is **path-history dependent**: the active branches depend on the **entire past worldline** of all transmitters.

---

### Self-Interaction (Self-Hit Dynamics)

#### Self-Hit Condition

An architrino $i$ experiences self-hit at reception time $T_r$ if there exists $T_t<T_r$ such that:

$$
\|\mathbf X_i(T_r) - \mathbf X_i(T_t)\| = c_f(T_r-T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-baa274dff3803dde)

**Geometric interpretation:** The architrino's current position $\mathbf X_i(T_r)$ lies on the causal wake surface emitted from its past position $\mathbf X_i(T_t)$.

**Requirements:**

1. **Emission-to-reception geometry**: The chord displacement must satisfy the self-hit equality above. Spatial curvature is not required. Constant-velocity straight motion has no noncoincident root when its speed differs from $c_f$; at speed $c_f$ it gives the degenerate riding case rather than an isolated simple root. Variable-speed straight motion can satisfy the equality at an isolated simple root.
2. **Super-field-speed interval history**: the speed must exceed $c_f$ somewhere on the interval from emission to reception, except for the degenerate straight field-speed riding case excluded by the branch Jacobian condition.

For a derived geometric counterexample to a curvature requirement, take the prescribed path $\mathbf X(T)=((T+T^2)/2,0,0)$ in units with $c_f=1$, on an interval containing $[0,1]$ and lying above $T=-1/2$. Its velocity is $(1/2+T,0,0)$ and its acceleration is $(1,0,0)$, so its spatial path is regular and straight. At $T_r=1$ and $T_t=0$, both displacement and delay equal one. With reception fixed, the root function is $F(1,s)=\|\mathbf X(1)-\mathbf X(s)\|-(1-s)=s(1-s)/2$ near $s=0$, and $\partial_sF(1,0)=1/2\ne0$. This proves that straight accelerated histories can have noncoincident simple self-hit roots. It does not establish that this prescribed path is realized by the full master equation; that requires acceleration balance with the complete interacting history.

#### Multiple Self-Hits (Plural)

**Key insight:** An architrino can experience **multiple self-hits simultaneously** (or within a regularization window $\eta$).

**Mechanism:** In curved motion at super-field-speed, the worldline may intersect **multiple past causal wake surfaces** at the same reception time $T_r$. Each intersection corresponds to a distinct emission time $T_{t,k} \in \mathcal{C}_{ii}(T_r)$.

**Example:** In uniform circular motion at speed $\|\mathbf V\| > c_f$, an architrino can be hit by wake surfaces from multiple points on its own orbit, corresponding to different "winding numbers" $m = 0, 1, 2, \ldots$ (see Maximum-Curvature Orbit).

**Sum over all self-hit roots:**

$$
\mathbf{A}_{ii}(\text{self-hit})
=
\sum_{T_t \in \mathcal{C}_{ii}(T_r)}
\kappa \, \sigma_{ii} \,
\frac{|q_i q_i|}{r_{ii}^2}
W_{ii}^{\mathrm{acc}}(T_r;T_t)
\, \hat{\mathbf{r}}_{ii}
$$

[View →](../../../../equation-mapping.html#corpus-equation-77a4f0ea28904251)

where $\sigma_{ii} = +1$ (like polarities repel), so each self-hit contributes an **outward** (repulsive) acceleration.

#### Persistent Memory (Self-Hit After Slowing Down)

**Critical clarification:**

Self-hit is **not** instantaneously tied to current velocity. An architrino that has **previously** exceeded $\|\mathbf V\| > c_f$ and emitted wake surfaces can **later slow down** to $\|\mathbf V\| < c_f$ and **still receive self-hits** from those earlier emissions.

**Scenario:**

1. At time $T_1$: Architrino accelerates to $\|\mathbf V\| > c_f$ and emits wake surfaces while in super-field-speed regime.
2. At time $T_2 > T_1$: Architrino slows down to $\|\mathbf V\| < c_f$ (e.g., due to partner attraction or external acceleration contributions).
3. At time $T_3 > T_2$: The architrino's trajectory curves such that it intersects one of the wake surfaces emitted at $T_1$ (when $\|\mathbf V\| > c_f$).

**Result:** Self-hit occurs at $T_3$ even though current velocity $\|\mathbf V(T_3)\| < c_f$.

**Implication:** Self-hit is a **path-history memory effect**. Its contribution to the architrino's current acceleration depends on which past emissions satisfy the self-hit equality and the applicable branch conditions, not just on its instantaneous state. Curvature is part of the scenario above, not a general requirement.

**Non-Markovian nature:** Knowing $\mathbf X_i(T_r)$ and $\mathbf V_i(T_r)$ is insufficient to determine $\mathbf A_i(T_r)$. The **full past worldline** $\{\mathbf X_i(T') : T' < T_r\}$ is needed to identify all causal self-hit times $T_t \in \mathcal{C}_{ii}(T_r)$.

#### Self-Hit as an Outward Barrier Mechanism

**Role in binary formation:** Self-hit provides a **repulsive radial contribution** that opposes the attractive pull of opposite-polarity partners. On the uniform circular chart, this contribution is always outward, so it cannot furnish the centripetal acceleration needed to maintain the circle. Whether it contributes to a lower radial boundary depends on the complete partner, self, and boundary balance rather than on the radial sign alone. This competition defines:

- **Maximum-curvature candidates**: the circular toy model identifies where a minimum-radius barrier must be analyzed.
- **Transmitter-side fold boundary**: $D_t=0$ is a transmitter-side pole. Ordinary folds require finite-impulse certification; coincident same-transmitter birth and undeclared higher singularities fail closed.
- **A closure test, not a closure proof**: the same transmitter-side acceleration weight multiplies tangential as well as radial projections, so a transmitter-side null branch does not by itself prove vanishing tangential power or an exact locked orbit.

**Self-hit root existence is field-speed gated.** On any stored interval with $\|\mathbf V_i\|\le c_f-\sigma$ for $\sigma>0$, the exact bound $\|\mathbf X_i(T_r)-\mathbf X_i(T_t)\|\le(c_f-\sigma)(T_r-T_t)<c_f(T_r-T_t)$ forbids a nontrivial same-transmitter causal root. Therefore a candidate self-hit orbit must reach field speed somewhere in its retained history. This is a root-existence condition, not a damping theorem or a proof of binding. Under the transmitter-side law the receiver-velocity resistance term does not exist; stabilization, if present, must be demonstrated by the full delayed branch geometry, singular-event routing, and conserved wake-state accounts.

**Candidate connection to quantum behavior.** Non-Markovian memory and deterministic-but-complex self-hit dynamics are proposed as substrate ingredients for effective quantum-like behavior, not as a derivation of the quantum formalism:

- effective guidance by self-interference and causal-wake history,
- discrete stable states as attractors in phase space,
- measurement uncertainty as receiver-level informational ambiguity.

> Claim grade: guessed for the proposed connection. Falsifier: a derived coarse-graining in which the retained self-hit history cannot reproduce the required guidance, discrete-state, or receiver-inference structures would reject this mechanism; matching any one qualitative analogy would not establish the others.

An important open problem is to map the phase-space attractor landscape for self-hit binaries, including basin size for maximum-curvature orbits, escape conditions, and the existence of secondary attractors such as long-lived elliptical families.

### Worked Examples (Analytic Baselines)

#### Stationary Opposite Charges (Radial Fall)

**Setup:**
- Two architrinos: Electrino at $\mathbf X_1(T)$, Positrino at $\mathbf X_2(T)$
- Initial conditions: Both at rest, separated by distance $d_0$
- Restrict the calculation to an interval on which the entire retained history is sub-field-speed, excluding self-hits. Initial separation alone does not guarantee this condition.

**Symmetry:** With opposite polarities and symmetric retained histories, both accelerate toward their common midpoint. Write $\mathbf X_1(T)=-x(T)\mathbf e$ and $\mathbf X_2(T)=x(T)\mathbf e$, with $x>0$ on the interval.

**Equations:** The simultaneous separation is $r(T_r)=2x(T_r)$. The separation consumed by a partner hit is instead $r_p(T_r)=x(T_r)+x(T_t)$, where $r_p=c_f(T_r-T_t)$. When each receiver has the same single retained partner branch, symmetry gives

$$
\frac{d^2r}{dT^2}
=
-\frac{2\kappa \epsilon^2}{r_p^2}
W_p^{\mathrm{acc}}
\quad
\text{on the retained branch}
$$

[View →](../../../../equation-mapping.html#corpus-equation-f76f00bdf41efe4e)

The factor of two adds the equal inward accelerations. Replacing $r_p(T)$ by $r(T)$ is a separate slow-history approximation requiring $|x(T_t)-x(T)|\ll r(T)$; replacing $W_p^{\mathrm{acc}}$ by one additionally requires small transmitter speed compared with $c_f$. Neither approximation follows from the initial separation.

**Solution structure:** The slow, single-branch calibration has the same quadrature structure as Keplerian radial fall. An accepted branch must keep the same-record $D_t$, $D_r$, and $W^{\mathrm{acc}}$ record.

**Scope:** The partner contribution is attractive on this symmetric chart. Continue this reduction only while its single-root and interval-speed assumptions hold; it supplies no global sub-field-speed or collision conclusion.

#### Sub-Field-Speed Circular Orbit

**Setup:**
- Two opposite polarities in symmetric circular orbit at radius $R$, speed $v < c_f$
- No self-hits (sub-field-speed regime)

**Partner contribution:** The circular transmitter-side geometry nominates an inward radial diagnostic and a tangential-sign diagnostic. In the canonical Master EOM, those records are not acceleration verdicts until the same partner branch emits $D_t$, $D_r$, and $W^{\mathrm{acc}}$.

**Result:** The transmitter-side circular sign record is an orientation diagnostic, not the proof. The exact receiver-side calculation later in this chapter supplies the canonical weighted acceleration and proves that the principal partner branch cannot be a constant-speed circle because its tangential acceleration is strictly positive. Stability of a broader multi-root or medium-coupled branch remains a separate question.



#### Maximum-Curvature Orbit (Self-Hit Barrier)

**Setup:**
- A candidate opposite-polarity branch reaches super-field-speed curved history after a non-circular contraction, capture, or forced branch transition
- Self-hits activate → repulsive outward acceleration

**Geometric definition (Null Separatrix):** For an active causal root $T_t \in \mathcal{C}_{ii}(T_r)$ on the self-hit branch, define

$$
J_{ii}(T_r;T_t)\equiv 1-\frac{\mathbf V_i(T_t)\cdot \hat{\mathbf{r}}_{ii}(T_r;T_t)}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-cdcbaeed1328ec5f)

The maximum-curvature binary (MCB) boundary is the Jacobian-degenerate set

$$
J_{ii}(T_r;T_t)=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-2f93531dee60f25e)

with approach from the declared side $J_{ii}>0$. This is loss of transversality in the emission-time root equation: its derivative with respect to $T_t$ vanishes at fixed reception. Tangency of the receiver to a fixed past-emission wake instead requires $D_{r,ii}=0$. The two conditions coincide on the uniform-circular root chart discussed below, but not on a general curved history.

**Why this is a hard wall in the exact theory:** In the exact branch-resolved acceleration, the self-hit contribution carries the factor

$$
\frac{W_{ii}^{\mathrm{acc}}(T_r;T_t)}{r_{ii}^2(T_r;T_t)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-864cdc4c73133e01)

On a generic off-circular branch, $D_{t,ii}\to0$ makes the ideal branch-resolved pointwise response diverge whenever the remaining geometry stays regular. On a uniform-circular chart, $D_{r,ii}=D_{t,ii}$, so a degenerate root also has vanishing reception derivative. A fold of the circular root equation in its speed parameter is not thereby a reception-transverse caustic transit; at a fixed threshold speed the degeneracy persists under time translation. The finite-impulse result in [Caustic Transit and Finite Impulse](#caustic-transit-and-finite-impulse) applies only when the actual evolving history satisfies its nondegenerate reception-unfolding and positive-separation assumptions. Other approaches, including persistent circular tangency and coincident endpoint birth, require a separately defined regularization and a proved finite accepted transition. No divergent simple-root value defines a state pinned at infinite acceleration.

This transmitter-side fold is therefore an **amplitude pole** for the self branch. It is not, by itself, a theorem of circular closure. The same transmitter-side acceleration weight multiplies every projection of the self-hit acceleration, including the tangential component, so contact with $D_{t,ii}=0$ requires a certified event treatment and does not by itself establish a periodic orbit or zero net cycle-averaged kinetic-rate change.

**Operational characterization of MCB:**
- A candidate inner branch approaches the declared Jacobian boundary. Finite impulses across it require certification for the actual evolving history; neither circular parameter-fold geometry nor finite regularization alone establishes that transition.
- The minimum radius $R_{\min}$ is the smallest orbit radius compatible with $J_{ii}\ge 0$ on active roots.
- Tangential power must be controlled separately; near-zero cycle-average power is an additional closure condition, not a consequence of $J_{ii}=0$ alone.

**Significance:**
- Nominates a candidate inner scale $R_{\min}$; it does not define a fundamental length until one retained bound branch is certified
- Supplies an outward null-separatrix barrier candidate against $r\to0$ collapse, subject to a finite accepted transition rule at the singular event
- Supplies one geometric ingredient in candidate stable assemblies such as Noether braids without acting as their centripetal binder

**Status split (analytic vs numeric):**
- **Derived:** Existence of the Jacobian-null boundary and the outward sign of every circular self-hit radial projection.
- **Measured on the unregularized circular simple-root chart:** Algebraic partner-plus-self acceleration-balance candidates exist, but they are not retained or stable branch records.
- **Numeric still required:** A common finite singular-event convention, retained-history persistence, basin size, return-map stability, and long-time capture probability for realistic multi-body assemblies.

### Informational Ambiguity at the Receiver

#### Limited Information Per Hit

From the perspective of the receiving architrino, the information carried by an intersecting causal wake surface is **limited**. The receiver only knows:

1. The **net strength** of the potential at the point of intersection, represented by the acceleration magnitude $\|\mathbf A\|$ on the retained hit record.
2. The **unoriented line of action** through its current position (the line along which the acceleration points).

The receiver does **not** have direct knowledge of:
- The transmitter's identity (which architrino $j$?)
- The transmitter's precise distance $r_{ij}$ (without additional assumptions)
- The transmitter's velocity at emission $\mathbf V_j(T_t)$

#### Ambiguity: Electrino vs Positrino on Opposite Sides

A particularly important ambiguity: the receiver cannot distinguish between:

- A **negative potential** due to an Electrino (polarity $-\epsilon$) on one side of the line of action, and
- A **positive potential** due to a Positrino (polarity $+\epsilon$) on the **opposite side** of the same line,

if the resulting radial acceleration is the same.

**Example:** An acceleration **towards** a point along the line of action could be interpreted as:
- Attraction to a Positrino at that point, **or**
- Repulsion from an Electrino located at the diametrically opposite point on the same line.

#### Rest-Frame Recast (Useful Inference Device)

One finite, nonzero per-hit acceleration can be matched at one reception event by a stationary surrogate transmitter ($\|\mathbf V\|=0$) on the same unoriented line of action. For fixed coupling $\kappa>0$ and fixed nonzero transmitter and receiver polarities $q_t,q_r$, its acceleration weight is $W_s^{\mathrm{acc}}=1$. The measured magnitude therefore fixes its separation to $r_s=\sqrt{\kappa|q_tq_r|/\|\mathbf A_{\mathrm{hit}}\|}$, where $\mathbf A_{\mathrm{hit}}$ is the single contribution being matched; the polarity product fixes which side of the receiver gives the required direction. For an actual hit at separation $r$ with finite positive weight $W^{\mathrm{acc}}$, this is $r_s=r/\sqrt{W^{\mathrm{acc}}}$. Its emission time is then fixed by the causal condition, $T_{t,s}=T_r-r_s/c_f$. Separation and emission time cannot be chosen independently while preserving that magnitude and the same coupling and polarities.

The surrogate uses the same per-hit acceleration law, with the actual transmitter's weight absorbed into the surrogate separation. It matches this instantaneous acceleration vector, not the actual transmitter weight, trajectory, potential record or later response. Allowing different unknown transmitter velocities and histories still leaves the actual transmitter distance undetermined; the uniquely fixed distance within the stationary-surrogate class is not a measurement of that transmitter distance.

This construction is an inference device for comparing configurations consistent with one finite hit. It does not apply directly to a divergent singular hit or establish a dynamically realized replacement history.

#### Superposition Complicates Inference

The ambiguity is compounded by **superposition**: The net potential at any instant is the sum of all intersecting expanding causal wake surfaces. A measured potential along a single radial can be the consequence of a **complex confluence of wakes** from many different transmitters located along that line of action, arriving from both directions.

**Consequence:** The receiver experiences a **deterministic acceleration** (given full microstate knowledge, as known to the $\mathbb{U}_{\text{now}}$ universe-state perspective), but has **incomplete local information** about the transmitter configuration.

#### Connection to Quantum Measurement Uncertainty

This limited, unoriented, and transmitter-ambiguous information at the hit level is a candidate bridge to effective quantum-like behavior and measurement uncertainty from deterministic micro-dynamics. The bridge remains a closure target until the coarse-grained state map and record-formation dynamics are derived:

- **Wave function transition**: $\psi$ may be interpreted as a coarse-grained representation of the wake-defined potential landscape only after a density/phase map has been supplied.
- **Measurement interaction**: an outcome is a record formed by assembly interactions and causal-hit history, not by adding a fundamental collapse postulate at this level.
- **Uncertainty**: the native candidate mechanism is informational ambiguity at the receiver plus unresolved microstate sensitivity, not ontic randomness.

## Parameters and Numerical Implementation

### Parameter Definitions

The parameters of the Master Equation are:

| **Parameter** | **Symbol** | **Working convention** | **Dimensional** | **Comment** |
|:--------------|:-----------|:----------------------|:----------------|:------------|
| Wake speed | $c_f$ | Set to 1 in numerical instantiations; retained symbolically in derivations | $\mathrm{L}\,\mathrm{T}^{-1}$ | Propagation speed in the causal constraint |
| Coupling constant | $\kappa$ | Universal coupling parameter | $\mathrm{L}^3\,\mathrm{T}^{-2}\,\mathrm{Q}^{-2}$ | Controls the strength of the inverse-square interaction |
| Architrino polarity unit | $\epsilon$ | $\lvert e \rvert / 6$ | $\mathrm{Q}$ | Fundamental polarity magnitude |

The numerical convention $c_f=1$ fixes the relation between length and time units. The coupling $\kappa$ sets the acceleration scale, and $\epsilon$ sets the polarity magnitude. Auxiliary calculations may also introduce a causal-surface width $\eta$ and spatial core scale $\epsilon_c$, both with dimensions of length, and a history depth $h$ with dimensions of time. These are approximation or proof conventions, not additional parameters of the postulated law. Claims about the Master Equation require the corresponding regulator limits and proof that omitted history contributes nothing or a controlled error.

### Numerical Implementation Notes

#### Delay Root-Finding Algorithms

At each reception step $T_r$, the numerical integrator must solve the **implicit causal constraint** for each transmitter $j$:

$$
\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t), \quad T_t<T_r
$$

[View →](../../../../equation-mapping.html#corpus-equation-d3bb81527b84a791)

**Algorithm (schematic):**

1. For each transmitter $j$, search the history buffer $\{\mathbf X_j(T') : T' < T_r\}$ for all $T_t$ satisfying the constraint.
2. Use **bisection** or **Newton-Raphson** to refine roots to tolerance $\epsilon_{\text{root}}$.
3. If multiple roots exist (multi-hit regime), enumerate all; sum their contributions.
4. If no roots exist (transmitter too far away or not yet causal), skip transmitter $j$ at this time step.

**Efficiency:** Use **history binning** or **spatial hashing** to avoid exhaustive search over all past times.

##### Spatial Hashing for History Buffers

**Search cost:** A direct scan over $N$ receivers, $N$ transmitters, and $M$ retained samples per transmitter requires $O(N^2M)$ sample checks before root refinement. Its practical cost depends on the history representation, tolerances, hardware, and root geometry; no fixed particle-count limit follows from this operation count.

**Spatial indexing:** A hash grid can reduce the number of history samples visited when the queried neighborhoods have controlled occupancy. It must index retained emission positions, since current transmitter positions do not locate older wake centers. If many retained samples occupy every queried neighborhood, the scan can still approach the direct-search cost. An expected complexity bound requires an explicit occupancy and history model; performance claims require measured wall time at fixed accuracy.

**Implementation notes:**
- Partition spatial domain into cubic cells of side length $\Delta_{\text{cell}} \approx c_f T_{\text{history,max}}$
- Bin retained emission positions with their transmitter identities and emission times into cells
- For receiver at $\mathbf X_i(T)$, only search cells within causal radius $r_{\text{max}} = c_f T_{\text{history}}$
- Update hash grid incrementally (not from scratch each step)


#### Time-Stepping Schemes for DDEs

The Master EOM is a **state-dependent DDE** (delay depends on the solution itself). Standard ODE integrators (e.g., RK4) must be adapted:

**Recommended methods:**

- **Fixed-point iteration** with predictor-corrector (for implicit delays)
- **Adaptive time-stepping** (small $\Delta T$ when roots are close or numerous)
- **Event detection** for exact root crossings (optional; improves accuracy when evaluating individual causal hits)

**Resolution and stability:** For a fixed emission event the gap $g(T_r,T_t)=r(T_r,T_t)-c_f(T_r-T_t)$ satisfies $\partial_{T_r}g=-D_r$. Away from a stationary crossing, its local width is traversed on the scale $\eta/|D_r|$, so resolving a finite-width contribution requires steps small relative to that scale or an event treatment that resolves the crossing independently. At $D_r=0$, higher derivatives determine the local traversal scale. For example, with $c_f=1$, a receiver approaching a stationary emission center at speed ten has $|D_r|=11$; the rule $\Delta T_r<\eta/c_f$ alone can miss the crossing. Emission-time quadrature similarly needs control of $D_t$ and singular-root neighborhoods. These are resolution conditions, not an integrator-stability theorem; convergence and stability must be checked for the chosen history interpolation, quadrature, and time-stepping method.

#### Emission-to-Receiver Provenance Tracking

**For debugging and interpretation:**

At each hit, log:
- Transmitter ID $j$
- Emission time $T_t$
- Emission position $\mathbf X_j(T_t)$
- Reception time $T_r$
- Reception position $\mathbf X_i(T_r)$
- Per-hit acceleration contribution $\mathbf A_{ij}(T_r;T_t)$

**Use cases:**

- Visualize causal cones and causal wake surfaces
- Identify self-hit events and winding numbers
- Trace energy transfer pathways
- Validate superposition (sum of logged accelerations = total acceleration?)

## Analytic Regimes and Remaining Derivations

### Summary and Key Takeaways

#### What This Document Establishes

The **Master Equation of Motion** is the deterministic law governing the evolution of all architrinos:

$$
\frac{d^2 \mathbf X_i}{dT_r^2}
=
\sum_{j} \sum_{T_t \in \mathcal{C}_{ij}(T_r)}
\kappa \, \sigma_{ij} \,
\frac{|q_i q_j|}{r_{ij}^2}
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\, \hat{\mathbf{r}}_{ij}
$$

[View →](../../../../equation-mapping.html#corpus-equation-12b8c03c2ee11dd1)

**Key features:**

1. **Event-local at the receiver**: Only intersecting delayed causal wake surfaces contribute (no action-at-a-distance).
2. **Non-Markovian**: Depends on full path history (self-hit memory).
3. **Superposition**: Linear sum over all transmitters and causal roots.
4. **Self-hit**: Repulsive same-transmitter interaction when $\mathcal{C}_{ii}(T_r)$ is nonempty with a valid transversality floor and a retained transmitter-side acceleration weight; super-field-speed interval history is proved necessary for simple nontrivial roots and can persist as memory after slowing down.
5. **Radial line of action with transmitter-side weighting**: No magnetic or velocity-cross-product terms; all per-hit accelerations point along $\hat{\mathbf{r}}_{ij}$, with magnitude modulated by $W_{ij}^{\mathrm{acc}}=c_f/|D_{t,ij}|$.

#### Implications for Emergent Phenomena

The equation supplies the microscopic input for later emergence claims, but it does not by itself prove those claims. The status split is:

- **Binary stabilization**: supported by self-hit barriers and circular/spiral benchmarks; exact stable branches still require certified branch charts and tangential-power closure.
- **Noether braids and particle assemblies**: downstream assembly claims that must be derived from multi-body causal-root locking and hierarchy averaging.
- **Quantum behavior**: an effective closure target based on non-Markovian memory, attractor basins, and receiver-level informational ambiguity.
- **Observer-level geometry and gravity**: effective descriptions that must be recovered from Noether sea constitutive response and clock/ruler closure, not inserted into the substrate law.
- **Cosmology**: an effective observer-side program tied to Noether sea evolution, transport, and clock-rate comparison; the Euclidean void itself is not claimed to expand.

---

### Fully general case (arbitrary N, arbitrary trajectories)

The master EOM is a coupled system of **state‑dependent delay differential equations** with:

- non-linear dependence on all worldlines,
- implicit causal roots defined by  
  $\|\mathbf X_i(T_r)-\mathbf X_j(T_t)\| = c_f (T_r-T_t)$,
- potentially **multiple roots** per pair (multi‑hit, self‑hit),
- non-smooth behavior in the $\eta \to 0$ limit.

In PDE/DDE theory, systems of this type almost never admit closed‑form analytic solutions except in toy limits.

- **Claim:** There is no expectation of general analytic solutions for arbitrary N and trajectories.
- The tractable analytic targets are:
  - Existence/uniqueness theorems in broad classes,
  - qualitative theory (invariants, attractors, bifurcations),
  - asymptotic approximations (multipole / far‑field, continuum limits),
  - special highly symmetric exact solutions.

This status is not exceptional: even Newtonian N‑body gravity is analytically intractable in the generic case, and the Master EOM adds state-dependent delays and self-hit branch structure.

---

### Ideal / symmetric cases where analytic work is realistic

The most tractable cases are the highly symmetric regimes in which closed forms or controlled approximations remain plausible.

#### Static / quasi-static limit (Coulomb analogue)

Assumptions:

- All particles move slowly: $\|\mathbf V_j\| \ll c_f$,
- Configuration changes on timescales long compared to light‑crossing time across the system,
- No self‑hits (sub‑$c_f$ everywhere, weak curvature).

Then:

- For each pair $(i,j)$, the causal root is essentially unique and very close to the current quasi-static causal emission time.
- Acceleration and velocity corrections in the past-emission position are neglected at leading order.

The leading-order recovery target is:

- A **Coulomb‑like 1/r^2 law** between quasi‑static sources,
- The usual Kepler‑like two‑body dynamics.

Analytic status:

- Two‑body problem in this limit: solvable exactly (ellipses, etc.).
- N‑body: same qualitative status as Newtonian gravity/electrostatics—no closed form in general, but standard perturbation methods apply.

This is the basic consistency-check regime of the theory.

---

#### Two-body, 1D radial motion (head-on, no angular momentum)

Setup:

- Two opposite polarities on a line, starting at rest, moving directly toward each other,
- Symmetry: center-of-mass at rest, only radial variable $r(T)$,
- Speeds sub-$c_f$ so no self-hit.

Then:

- Causal delay gives a small correction that can be treated perturbatively in the slow regime.
- To zeroth order, the reduced equation is:
  $$
  \frac{d^2 r}{dT^2} = -\frac{2\kappa \epsilon^2}{r^2}
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-6686eebbecb0c417)

  which has an exact analytic solution for $r(T)$ (same mathematics as Kepler fall-to-center).

The reduction permits the following steps:

- Write the exact integral for $T(r)$, and invert in special cases.
- Then treat causal delay as a small parameter $\epsilon_\mathrm{delay} \sim r/c_f T$ and develop a systematic expansion.

The reduced problem is analytic up to standard quadratures, with causal-delay corrections available as a systematic perturbation series.

This slow-motion reduction supplies no continuation through coincidence or a self-root birth. Those events require the complete delayed equation in an admitted solution class. A finite trajectory of a softened auxiliary equation establishes only that model's behavior; recovering a passage, rebound, or recurrence under the Master Equation requires a separate limit and uniqueness result for the complete histories.

---

#### Sub-Field-Speed Two-Body Uniform Circular Orbit

Consider the symmetric opposite-polarity circular ansatz
$$
\mathbf X_1(T)=R(\cos\omega T,\sin\omega T,0),
\qquad
\mathbf X_2(T)=-\mathbf X_1(T),
\qquad
\beta_f\equiv \frac{v}{c_f}=\frac{\omega R}{c_f}\in(0,1)
$$

[View →](../../../../equation-mapping.html#corpus-equation-72b39c8fee9daa24)

Fix receiver $1$ at reception time $T_r$ and let the unique partner emission time be $T_t=T_r-\Delta$, with
$$
\xi\equiv \frac{\omega\Delta}{2}\in\left(0,\frac{\pi}{2}\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-4f5945bf534e7ed5)

Write $\mathbf{e}_r(T_r)=(\cos\omega T_r,\sin\omega T_r,0)$ and $\mathbf{e}_\theta(T_r)=(-\sin\omega T_r,\cos\omega T_r,0)$ for the receiver polar frame.

#### Proposition (Unique partner branch and exact delay equation)

In the symmetric sub-$c_f$ circular ansatz, the partner branch is unique and its delay angle $\xi$ is the unique solution of
$$
\cos\xi=\frac{\xi}{\beta_f},
\qquad
0<\xi<\frac{\pi}{2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-b1d4848f1b734df9)

**Proof.** The partner separation is
$$
\mathbf{r}_{12}(T_r;T_t)
=
\mathbf X_1(T_r)-\mathbf X_2(T_t)
=
R\big(\mathbf{e}_r(T_r)+\mathbf{e}_r(T_r-\Delta)\big)
$$

[View →](../../../../equation-mapping.html#corpus-equation-fdeb59abb334a594)

so
$$
r_{12}(T_r;T_t)=2R\cos\frac{\omega\Delta}{2}=2R\cos\xi
$$

[View →](../../../../equation-mapping.html#corpus-equation-a0ff21e01ad6554f)

The causal condition $r_{12}=c_f\Delta$ therefore becomes
$$
2R\cos\xi=c_f\frac{2\xi}{\omega}
$$

[View →](../../../../equation-mapping.html#corpus-equation-714d033f2af4f39e)

hence $\cos\xi=\xi/\beta_f$. Define $h_{\beta_f}(\xi)=\cos\xi-\xi/\beta_f$ on $[0,\pi/2]$. Then
$$
h_{\beta_f}(0)=1>0,
\qquad
h_{\beta_f}\!\left(\frac{\pi}{2}\right)=-\frac{\pi}{2\beta_f}<0,
\qquad
h_{\beta_f}'(\xi)=-\sin\xi-\frac{1}{\beta_f}<0
$$

[View →](../../../../equation-mapping.html#corpus-equation-375864eec50b12d1)

So $h_{\beta_f}$ is strictly decreasing and has exactly one root on $(0,\pi/2)$. $\square$

#### Lemma (Circular root-playback identity)

On every nondegenerate root of the uniform circular partner and self-hit charts, the receiver-side factor equals the transmitter-side factor:
$$
D_r=D_t.
$$

[View →](../../../../equation-mapping.html#corpus-equation-cca1f75acb52bbee)

For the partner branch below, both transmitter and receiver velocity projections onto $\hat{\mathbf r}_{12}$ equal $-v\sin\xi$. For a uniform circular self root, the same rotational symmetry makes the transmitter and receiver projections equal on the same signed chord sheet. Thus the signed playback derivative is one, but the acceleration weight remains
$$
W^{\mathrm{acc}}=\frac{c_f}{|D_t|}=\frac{1}{|J^t|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-6b2d48f2d39ccb09)

Root playback and acceleration strength do not cancel one another.

#### Proposition (Exact partner-only circular receiver-side decomposition)

For the unique partner branch above,
$$
\hat{\mathbf{r}}_{12}
=
\cos\xi\,\mathbf{e}_r(T)-\sin\xi\,\mathbf{e}_\theta(T),
\qquad
r_{12}=2R\cos\xi,
\qquad
J_{12}^{t}=1+\beta_f\sin\xi,
\qquad
W_{12}^{\mathrm{acc}}=\frac{1}{1+\beta_f\sin\xi}
$$

[View →](../../../../equation-mapping.html#corpus-equation-6be01316b043d538)

Since the charges are opposite, the partner acceleration on receiver $1$ is
$$
\mathbf A_{12}
=
-\frac{\kappa |q_1q_2|}{4R^2\cos^2\xi}
\frac{1}{1+\beta_f\sin\xi}
\left(
\cos\xi\,\mathbf{e}_r(T)-\sin\xi\,\mathbf{e}_\theta(T)
\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-fe7254e0a9fa1325)

Therefore the exact radial and tangential components are
$$
a_r^{(\mathrm{part})}
=
-\frac{\kappa |q_1q_2|}
{4R^2\cos\xi\,(1+\beta_f\sin\xi)}<0
$$

[View →](../../../../equation-mapping.html#corpus-equation-2d0a7a6768b194a0)

$$
a_\theta^{(\mathrm{part})}
=
\frac{\kappa |q_1q_2|\,\sin\xi}
{4R^2\cos^2\xi\,(1+\beta_f\sin\xi)}
>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-433daa8cd3c7afac)

**Proof.** Using
$$
\mathbf{e}_r(T-\Delta)=\cos(2\xi)\,\mathbf{e}_r(T)-\sin(2\xi)\,\mathbf{e}_\theta(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-3e5b43d41414eed8)

one finds
$$
\mathbf{r}_{12}
=
R\big(\mathbf{e}_r(T)+\mathbf{e}_r(T-\Delta)\big)
=
2R\cos\xi\left(\cos\xi\,\mathbf{e}_r(T)-\sin\xi\,\mathbf{e}_\theta(T)\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2a09150c83a20afb)

which gives the stated $r_{12}$ and $\hat{\mathbf{r}}_{12}$. The transmitter velocity at emission is
$$
\mathbf V_2(T_t)
=
-v\,\mathbf{e}_\theta(T-\Delta)
$$

[View →](../../../../equation-mapping.html#corpus-equation-1aba8313d232592a)

and
$$
\mathbf{e}_\theta(T-\Delta)\cdot\hat{\mathbf{r}}_{12}=\sin\xi
$$

[View →](../../../../equation-mapping.html#corpus-equation-de4c138b26be7a5b)

so
$$
\mathbf V_2(T_t)\cdot\hat{\mathbf{r}}_{12}=-v\sin\xi,
\qquad
J_{12}^{t}=1-\frac{\mathbf V_2(T_t)\cdot\hat{\mathbf{r}}_{12}}{c_f}=1+\beta_f\sin\xi
$$

[View →](../../../../equation-mapping.html#corpus-equation-403fead705cd58eb)

The receiver velocity is $\mathbf V_1(T)=v\mathbf e_\theta(T)$, and
$$
\mathbf V_1(T)\cdot\hat{\mathbf r}_{12}=-v\sin\xi.
$$

[View →](../../../../equation-mapping.html#corpus-equation-cf9cd42b9c09c4f1)

Therefore $D_r=D_t=c_f(1+\beta_f\sin\xi)$ and $W_{12}^{\mathrm{acc}}=(1+\beta_f\sin\xi)^{-1}$ on this uniform circular branch. Because $\sigma_{12}=-1$ for opposite polarities, the canonical branch acceleration is $-\kappa|q_1q_2|\hat{\mathbf{r}}_{12}/[r_{12}^2(1+\beta_f\sin\xi)]$, and projecting onto $\mathbf{e}_r(T)$ and $\mathbf{e}_\theta(T)$ yields the stated components. Since $\xi\in(0,\pi/2)$, every denominator is positive and $\sin\xi>0$, proving the sign claims. $\square$

#### Corollary (Tangential positivity and circular nonexistence)

Within the isolated partner-only circular ansatz, the tangential power is strictly positive:
$$
\mathbf A_{12}\cdot\mathbf V_1(T)=v\,a_\theta^{(\mathrm{part})}>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-ea17bde5cab587ad)

Therefore the isolated opposite-polarity binary cannot realize an exact constant-speed circle within this sub-field-speed, principal-partner ansatz.

**Interpretation.** These are the exact transmitter-side partner-only circular formulas needed elsewhere in the chapter. They show that the delayed partner branch supplies inward radial pull, but it also drives the motion forward along $\mathbf{e}_\theta$. The transmitter-side denominator rescales both projections without changing their signs. Any tightening history must be certified on a non-circular branch or by an explicit finite-window conserved-account closure.

---

#### Super-Field-Speed Single-Architrino Uniform Circular Self-Hit

This is the key toy model for self‑hit/maximum curvature.

Take:

- One architrino on a circle of radius $R$, angular speed $\omega$, velocity $v = \omega R > c_f$.
- Partner acceleration contributions are omitted to isolate pure self-hit geometry.

Then causal condition:

$$
\big\|\mathbf X(T) - \mathbf X(T_t)\big\|
= 2R\left|\sin\frac{\omega (T_r-T_t)}{2}\right|
= c_f (T_r-T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-7068a77891fbecbe)

Let $\Delta = T_r-T_t > 0$. Then:

$$
2R\left|\sin\frac{\omega \Delta}{2}\right| = c_f \Delta
$$

[View →](../../../../equation-mapping.html#corpus-equation-ab50da214438c373)

Introduce the dimensionless variables
$$
\beta_f=\frac{v}{c_f}=\frac{\omega R}{c_f},
\qquad
\xi=\frac{\omega \Delta}{2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-935b7ec9ca41568a)

Then the circular self-hit condition becomes
$$
\left|\sin\xi\right|=\frac{\xi}{\beta_f},
\qquad 0<\xi\le\beta_f
$$

[View →](../../../../equation-mapping.html#corpus-equation-caaedd3110ac60e9)

For fixed $\beta_f>1$, the admissible self-hit set is therefore **finite**, not infinite: roots are exactly the intersections of $\left|\sin\xi\right|$ with the line $\xi/\beta_f$ in $0<\xi\le\beta_f$. Each sine half-wave is strictly concave after taking its absolute value and has at most two positive intersections with the line, so only finitely many roots occur. The endpoint $\xi=\beta_f$ is included when $|\sin\beta_f|=1$; for example, $\beta_f=\pi/2$ gives a noncoincident root with separation $2R$ and $J=1$. Dropping the absolute value restricts the calculation to the positive-sine sheets and omits physical roots on alternating half-windings.

The principal branch turns on at $\beta_f=1$. Writing $\beta_f=1+\mu$ with $\mu>0$ small, the smallest root obeys
$$
\xi_0 \sim \sqrt{6\mu},
\qquad
\Delta_0 \sim \frac{2\sqrt{6\mu}}{\omega},
\qquad
r_0=c_f\Delta_0\sim 2R\sqrt{6\mu}
$$

[View →](../../../../equation-mapping.html#corpus-equation-a171d1c27affaece)

The associated circular transmitter-side Jacobian diagnostic is
$$
J_n
=
1-\frac{\mathbf V(T-\Delta_n)\cdot\hat{\mathbf{r}}_n}{c_f}
=
1-\beta_f\operatorname{sgn}(\sin\xi_n)\cos\xi_n
=
1-\xi_n\cot\xi_n
$$

[View →](../../../../equation-mapping.html#corpus-equation-f8e5991668be6a70)

On the principal branch,
$$
J_0 \sim 2\mu
$$

[View →](../../../../equation-mapping.html#corpus-equation-b238d35188b14339)

The transmitter-side coarea diagnostic therefore scales like
$$
\frac{1}{r_0^2|J_0|}
\sim
\frac{1}{48R^2\,\mu^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-6ba64c728c0f9dc0)

This is also the canonical transmitter-side scaling on the nondegenerate side of the uniform circular chart, because $W_0^{\mathrm{acc}}=1/|J_0|$. Thus the principal self-root amplitude scales as $O(\mu^{-2})$ near its coincident endpoint birth. The endpoint exclusion alone does not make that transition finite; it remains a failed singular event until one regularized treatment certifies a finite accepted impulse and the corresponding conserved accounts.

Higher branches are also tractable. For the circular root function
$$
g_{\beta_f,s}(\xi)\equiv s\sin\xi-\frac{\xi}{\beta_f},\qquad s=\operatorname{sgn}(\sin\xi)
$$

[View →](../../../../equation-mapping.html#corpus-equation-e92d1f3302a66cdd)

new admissible roots can appear only at interior tangencies satisfying
$$
g_{\beta_f,s}(\xi)=0,
\qquad
g_{\beta_f,s}'(\xi)=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-768dda4ec2f623ad)

Eliminating $\beta_f$ gives the tangency equation
$$
\tan\xi = \xi
$$

[View →](../../../../equation-mapping.html#corpus-equation-e7d9e9566129f08d)

and the corresponding threshold speed is
$$
\beta_f^\star = s\sec\xi^\star=|\sec\xi^\star|
$$

[View →](../../../../equation-mapping.html#corpus-equation-71f6a502702f36ca)

At every such tangency,
$$
J^\star = 1-\beta_f^\star s\cos\xi^\star = 0
$$

[View →](../../../../equation-mapping.html#corpus-equation-b3db123d26853a19)

Thus every higher-winding interior branch birth occurs on a Jacobian-null boundary. The principal branch instead emerges from the excluded coincident endpoint at $\beta_f=1$; neither statement licenses evaluating a singular birth with the simple-root formula.

> **Proposition (Signed higher-winding circular branch birth).** The circular distance equation should be read branchwise as
> $$
> g_{\beta_f,s}(\xi)\equiv s\sin\xi-\frac{\xi}{\beta_f}=0,
> \qquad
> s=\operatorname{sign}(\sin\xi)\in\{+1,-1\}.
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-9fde524d2e04ec58)
>
> For each higher half-winding $n\ge 1$, set
> $$
> I_n=\left(n\pi,\left(n+\frac{1}{2}\right)\pi\right),
> \qquad
> s_n=(-1)^n,
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-1bd1b458d4df8410)
>
> and let $\xi_n^\star\in I_n$ be the unique positive solution of
> $$
> \tan\xi_n^\star=\xi_n^\star.
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-e8acc8226da06dbd)
>
> The signed branch-birth speed is
> $$
> \beta_n^\star
> =
> s_n\sec\xi_n^\star
> =
> |\sec\xi_n^\star|
> =
> \sqrt{1+(\xi_n^\star)^2}.
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-6956c72d0eca2d44)
>
> If
> $$
> a_n=\left(n+\frac{1}{2}\right)\pi,
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-59fe7430f5c0ed9e)
>
> then
> $$
> \xi_n^\star=a_n-\frac{1}{a_n}+O(a_n^{-3}),
> \qquad
> \beta_n^\star=a_n-\frac{1}{2a_n}+O(a_n^{-3}).
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-5cbad85fdee8bdaa)
>
> For $\beta_f=\beta_n^\star+\mu$ with $0<\mu\ll 1$, the two newly active roots satisfy
> $$
> \xi_{n,\pm}(\beta_f)
> =
> \xi_n^\star
> \pm
> \sqrt{\frac{2\mu}{\beta_n^\star}}
> +O(\mu),
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-4bd37897d39af357)
>
> and their transmitter-side Jacobians have opposite signs:
> $$
> J_{n,\pm}
> =
> 1-\beta_f s_n\cos\xi_{n,\pm}
> =
> \pm\,\xi_n^\star
> \sqrt{\frac{2\mu}{\beta_n^\star}}
> +O(\mu).
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-4c11c3efca576f80)
>
> Thus a higher-winding fold creates a signed root pair on a Jacobian-null boundary. Since $r_{n,\pm}\to 2R\xi_n^\star/\beta_n^\star\neq0$, the transmitter-side diagnostic part of the branch kernel scales as
> $$
> \frac{1}{r_{n,\pm}^2|J_{n,\pm}|}
> =
> O(\mu^{-1/2}).
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-268dd099077af803)
>
> The transmitter-side root derivative is:
> $$
> g_{\beta_f,s_n}'(\xi_{n,\pm})
> =
> s_n\cos\xi_{n,\pm}-\frac{1}{\beta_f}
> =
> -\frac{J_{n,\pm}}{\beta_f},
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-0b3537df58b39163)
>
> The statistic defined in [Causal Action Functional](causal-action-functional.md#core-functional-definitions) sums the magnitudes of the received contributions. Each contribution already contains the root weight $W^{\mathrm{acc}}=c_f/|D_t|=1/|J^t|$. Multiplying by $|g_{\beta_f,s_n}'|^{-1}$ again would count the same root-selection factor twice. Because the chord length tends to a positive value while $|J^t|$ decreases in proportion to $\sqrt{\mu}$, each contribution grows as $O(\mu^{-1/2})$.
>
> This result compares uniform circles at different speeds. It does not describe how quickly an evolving trajectory approaches a root birth, so it does not establish whether the contribution has a finite integral over reception time. The statistic is also distinct from a variational action, whose defining integral and measure require their own analysis. Neither the statistic nor the acceleration receives an additional signed root-playback factor.

> Circular self-hit counts remain linearly bounded in $\beta_f$. A one-sign subchart has
> $$
> N_{\text{self}}^{(+)}(\beta_f)=\frac{\beta_f}{\pi}+O(1),
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-863203b676e23cf9)
>
> The full $|\sin\xi|$ chart includes both signs and has $N_{\mathrm{self}}(\beta_f)=2\beta_f/\pi+O(1)$. The coefficient changes because each higher sine half-wave, rather than only the positive half-waves, can contribute two roots.

> **Benchmark Proposition (Circular branch-count bound).** In the symmetric circular benchmark, if the speed ratio obeys
> $$
> |\beta_f(T)|\le \beta_{\max}<\infty
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-66b62f4a0667b726)
>
> uniformly, then the active circular self-hit count is uniformly bounded:
> $$
> N_{\mathrm{self}}(T)
> \le
> \frac{2\beta_{\max}}{\pi}+C_{\mathrm{circ}},
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-d7075f59d87f4e1f)
>
> where
> $$
> C_{\mathrm{circ}}
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-711e4bc86f951bbd)
>
> can be taken to be $2$. The first half-wave contributes at most one positive root and every subsequent half-wave intersecting $0<\xi\le\beta_f$ contributes at most two. The number of intersecting half-waves is at most $\lfloor\beta_f/\pi\rfloor+1$, giving $N_{\mathrm{self}}\le2\lfloor\beta_f/\pi\rfloor+1\le2\beta_f/\pi+1$ whenever roots exist; the stated constant also covers empty-root cases. This is a derived bound for the prescribed uniform circular equation, not for a nonuniform history whose instantaneous speed is merely bounded. The general continuation criterion still requires branch-count control for its own trajectory class, together with separation, transversality, and history-boundary control. Bounded speed alone does not provide that theorem.

This circular benchmark already:

- Gives us analytic control of the causal roots (as solutions of a simple scalar transcendental),
- Lets us write the transmitter-side self-acceleration target as
  $$
  \mathbf A_\text{self}(T) =
  \sum_n \kappa \frac{q^2}{r_n^2}W_{n}^{\mathrm{acc}}\hat{\mathbf{r}}_n
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-4c42d36557705a15)

  with $r_n = c_f \Delta_n$, $W_{n}^{\mathrm{acc}}=1/|J_n|$ on nondegenerate uniform circular roots, and directions that can be written explicitly in terms of the phase difference.

The benchmark does not provide an elementary closed-form sum, but it gives the following controlled inputs:

- the root geometry is explicitly analyzable,
- At high speed the number of admissible roots grows only linearly with $\beta_f$ because all roots lie in $0<\xi\le\beta_f$,
- Large‑$n$ roots admit asymptotic expansions,
- the canonical self-acceleration series can be studied away from circular root-map degeneracies,
- and the asymptotic radial/tangential components can be recomputed as functions of $v/c_f$.

Near a circular transmitter-side degeneracy, $D_r$ approaches zero with $D_t$, so the signed root-playback derivative stays equal to $1$ on the nondegenerate roots. The acceleration weight $W_n^{\mathrm{acc}}=c_f/|D_t|$ instead grows without bound as the simple-root chart approaches $D_t=0$. The pointwise simple-root formula does not continue through the birth event; only an accepted finite transition rule could replace it there.

This is therefore a root-transversality and branch-birth statement, not a closure theorem. A circular self branch born on $D_t=0$ marks a chart boundary. Its signed root-playback derivative remains one on the nondegenerate circular roots, while its receiver-evaluated branch acceleration diverges as the transmitter Jacobian vanishes. The pointwise simple-root formula does not define the birth event itself. Any locked-orbit claim must still control the signed radial and tangential sums on a retained branch chart.

The circular benchmark is therefore useful for:

- deriving a condition for equilibrium between self‑repulsion and an imposed centripetal requirement,
- defining $R_\text{min}(v)$ and in particular the extremal radius / speed.

The same circular chart also gives a branchwise acceleration decomposition. On the positive-sine self-hit subchart, every active root satisfies
$$
\sin\xi=\frac{\xi}{\beta_f},
\qquad
r=2R\sin\xi=2R\frac{\xi}{\beta_f},
\qquad
J=1-\beta_f\cos\xi=1-\xi\cot\xi
$$

[View →](../../../../equation-mapping.html#corpus-equation-188199d4b3e7c81e)

Resolving the line-of-action direction into the instantaneous circular frame gives
$$
\hat{\mathbf{r}}(\xi)=\sin\xi\,\mathbf{e}_r+\cos\xi\,\mathbf{e}_\theta
$$

[View →](../../../../equation-mapping.html#corpus-equation-b4e31683228d4263)

With
$$
C=\frac{\kappa q^2}{4R^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-c5b91b300948a7b5)

and uniform-circular transmitter-side acceleration weight
$$
W_s^{\mathrm{acc}}(\xi)=\frac{c_f}{|D_t(\xi)|}=\frac{1}{|J(\xi)|},
$$

[View →](../../../../equation-mapping.html#corpus-equation-13c9cbae710dd5dd)

the branchwise self-hit projections are therefore
$$
a_r(\xi)=C\frac{\beta_f}{\xi|J(\xi)|},
\qquad
a_\theta(\xi)=C\frac{\beta_f^2\cos\xi}{\xi^2|J(\xi)|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-6d35860891c97a79)

Thus the radial projection is outward on every active self root, while the tangential projection is controlled entirely by the sign of $\cos\xi$.

> **Proposition (Circular self-hit radial sign and principal tangential threshold).** On every nondegenerate root of the full uniform-circular self-hit equation, the radial projection is strictly outward. On the principal root $\xi_0\in(0,\pi)$, the tangential projection is forward for $1<\beta_f<\pi/2$, zero at $\beta_f=\pi/2$, and backward for $\beta_f>\pi/2$.
>
> **Proof.** On the full signed chart, let
> $$
> s_\xi=\operatorname{sign}(\sin\xi)
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-abc9d0c7fcfb621b)
>
> so
> $$
> \hat{\mathbf r}(\xi)
> =
> |\sin\xi|\,\mathbf e_r+s_\xi\cos\xi\,\mathbf e_\theta
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-484a0f5847f8fa29)
>
> The canonical multiplier $C/(\sin^2\xi\,|J|)$ is positive away from a fold. Therefore the radial coefficient is proportional to $|\sin\xi|>0$, while the tangential sign is $\operatorname{sign}(s_\xi\cos\xi)$. On the principal branch $s_\xi=+1$ and
> $$
> \beta_f=\frac{\xi_0}{\sin\xi_0}
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-a1edf960321b7a3d)
>
> is strictly increasing on $(0,\pi)$ because $\sin\xi_0-\xi_0\cos\xi_0>0$. The tangential sign changes only at $\xi_0=\pi/2$, where the root equation gives
> $$
> \beta_f=\frac{\pi/2}{\sin(\pi/2)}=\frac{\pi}{2}
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-8c009bde02192ca0)
>
> This proves both statements. $\square$

The threshold $\beta_f=\pi/2$ is exact for the principal root of this uniform-circular chart with the present emission-point-to-reception-point line of action. It is not a speed-only theorem for a non-circular history, a multi-architrino assembly, or a kernel whose line of action is defined from another point.

Here “tangential power” means the kinematic rate $\mathbf A\cdot\mathbf V=v\,a_\theta$ on the circular chart, so it has the same sign as $a_\theta$. Converting that rate into the quadratic assembly-level energy bookkeeping uses $\mu_{\text{arch}}\mathbf A\cdot\mathbf V$ and does not assign physical mass to an architrino.

The branch sheets have the following one-sign structure:

| Sheet | Root status for $\sin\xi=\xi/\beta_f$ | Radial projection | Tangential projection |
| --- | --- | --- | --- |
| Negative sine lobes | No roots, because $\xi/\beta_f>0$ | Inactive | Inactive |
| First positive lobe | One nonzero root for $\beta_f>1$ | Outward | Forward for $\cos\xi>0$, backward for $\cos\xi<0$ |
| Higher positive left sheets | One root after birth from a Jacobian-null fold | Outward | Forward |
| Higher positive right sheets | Paired root after the same birth | Outward | Backward |

Away from fold neighborhoods, substituting the canonical transmitter-side weight $W_s^{\mathrm{acc}}=1/|J|$ gives the formal large-$\beta_f$ sums
$$
A_{r,\mathrm{src}}^{\mathrm{diag}}(\beta_f)
=
\frac{C}{\pi}\log\beta_f+O(C)
$$

[View →](../../../../equation-mapping.html#corpus-equation-0e346dceb745708d)

and
$$
A_{\theta,\mathrm{src}}^{\mathrm{diag}}(\beta_f)
=
-\frac{C\beta_f}{12}+O(C\log\beta_f)
$$

[View →](../../../../equation-mapping.html#corpus-equation-5da8fca0c916985c)

The corresponding absolute tangential activity is
$$
\sum_{\xi_n}|a_{\theta,\mathrm{src}}^{\mathrm{diag}}(\xi_n)|
=
\frac{C\beta_f}{6}+O(C\log\beta_f)
$$

[View →](../../../../equation-mapping.html#corpus-equation-8b1b77533dc41262)

These are formal simple-root transmitter-side sums, not accepted global acceleration certificates, because their treatment of fold neighborhoods and coincident branch births is incomplete. The signed tangential constants must be recomputed with the same regulated event convention before any cancellation estimate is accepted.

The full signed $|\sin\xi|$ circular chart uses $s=\operatorname{sign}(\sin\xi)$ and
$$
s\sin\xi=\frac{\xi}{\beta_f},
\qquad
J=1-\beta_f s\cos\xi,
\qquad
\hat{\mathbf{r}}(\xi)=|\sin\xi|\,\mathbf{e}_r+s\cos\xi\,\mathbf{e}_\theta
$$

[View →](../../../../equation-mapping.html#corpus-equation-05b1617dca4d0fe5)

Thus the full signed-chart projections, including the canonical transmitter-side weight, are
$$
a_r^{|\sin|}(\xi)=C\frac{\beta_f}{\xi|J(\xi)|},
\qquad
a_\theta^{|\sin|}(\xi)=C\frac{\beta_f^2s\cos\xi}{\xi^2|J(\xi)|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-d451bacb40a64361)

The radial contribution is still outward on every active self root. The tangential contribution is forward on each left sheet and backward on each right sheet, independent of the sine-lobe sign. Pure circular self-hit is therefore not tangentially neutral branchwise; it supplies outward radial support and signed forward/backward tangential activity that must be summed on the retained receiver-side ledger, without by itself proving or disproving full binary closure.

The complete root census follows from the absolute-value equation, not from the positive-sine subchart alone. In each higher lobe $\xi\in(n\pi,(n+1)\pi)$, $n\ge1$, a pair is born when
$$
\tan\xi_n^\star=\xi_n^\star,
\qquad
\beta_{f,n}^\star
=
\sqrt{1+(\xi_n^\star)^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-02336e43b9fa72c9)

The first two pair-birth speeds are
$$
\beta_{f,1}^\star\approx4.6033388488,
\qquad
\beta_{f,2}^\star\approx7.7897057675
$$

[View →](../../../../equation-mapping.html#corpus-equation-4433362582bfe60b)

At $\beta_f=8$, the five self-hit delay angles $\phi=2\xi$ are approximately
$$
319.2409^\circ,\quad
413.6433^\circ,\quad
632.7112^\circ,\quad
859.1794^\circ,\quad
911.8419^\circ
$$

[View →](../../../../equation-mapping.html#corpus-equation-a63159e1cf54b435)

The three-angle positive-sine census omits the two roots at $413.6433^\circ$ and $632.7112^\circ$. The additional pairs can reverse the sign of the summed self tangential contribution: on the formal simple-root chart, the first post-birth reversal occurs at $\beta_f\approx4.6914503106$, with analogous reversals after later births. Because every pair is born at $J=0$, these sign reversals are branch-chart measurements rather than accepted finite-event dynamics.

The independently executable [circular self-hit and binary analyzer](../../../../scripts/equation-mapping/analyze-circular-self-hit-binary.mjs) enumerates each monotone half-lobe, checks every root against the Euclidean chord residual, and evaluates acceleration from the position and velocity vectors rather than replaying the scalar component formulas. In units $\kappa|q^2|/R^2$ with outward radial sign positive, its scan over $1<\beta_f<20$ gives two distinct results:

1. With the principal partner root plus every physical self root, the tangential total has no zero; its measured minimum is approximately $0.2389668633$ at $\beta_f\approx1.7972747766$. The radial total crosses from outward to inward at $\beta_f\approx1.8471246228$, so that crossing is real but has no exact relation to $\pi/2$.
2. With every physical partner root and every physical self root, the simple-root circular ledger does have simultaneous tangential-zero and inward-radial points. The first occurs at
   $$
   \beta_f\approx3.0703566254,
   \qquad
   A_{\mathrm{tan}}\approx0,
   \qquad
   A_{\mathrm{rad}}\approx-0.8196069638
   $$

   [View →](../../../../equation-mapping.html#corpus-equation-ea7f82246f7ddeb6)

   and the radial equation selects $R/R_*\approx0.0869416735$. The partner-root Jacobian floor at this point is approximately $0.7071$.

These are measured algebraic facts of the unregularized uniform-circular simple-root chart, not retained-branch or stability results. The null result for the restricted principal-partner ledger is not a theorem on $(1,\infty)$, while the first full-ledger result establishes a numerical zero of the prescribed algebraic ledger inside the searched interval. Acceptance as a circular MCB requires the same finite singular-event convention for the folds that created the older roots, a retained-history certificate, wake-boundary closure, and a stable return map.

The line-of-action sensitivity can be recomputed without changing the causal-root measure. In the counterfactual inertially extrapolated construction, retain the actual roots, emission-site distance, and canonical transmitter-side acceleration weight, but replace the acceleration direction by
$$
\hat{\mathbf d}_{\mathrm{ext}}
=
\frac{\mathbf d_{\mathrm{ext}}}{\|\mathbf d_{\mathrm{ext}}\|},
\qquad
\mathbf d_{\mathrm{ext}}
=
\mathbf X_r(T_r)
-
\left[
\mathbf X_t(T_t)+\mathbf V_t(T_t)(T_r-T_t)
\right]
$$

[View →](../../../../equation-mapping.html#corpus-equation-8fc18133e8bb0aef)

For a circular self root with receiver at $(R,0)$ and delay half-angle $\xi$, its dimensionless extrapolated separation is
$$
\frac{\mathbf d_{\mathrm{ext}}^{\mathrm{self}}}{R}
=
\left(
1-\cos 2\xi-2\xi\sin 2\xi,
\;
\sin 2\xi-2\xi\cos 2\xi
\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-80adace57e20a127)

This closed form is the independent directional reference used by the executable check.

The full branchwise recomputation changes the existence verdict for that counterfactual. At the first three canonical emission-site candidates $\beta_f\approx3.0703566254$, $6.2184549634$, and $9.3764360282$, the extrapolated-direction radial coefficients are respectively $+0.1986630540$, $+0.1969175233$, and $+0.1881554019$, while the tangential coefficients are $-0.3350989817$, $-0.1271086141$, and $-0.0742863069$. Each row is outward and tangentially unbalanced. The counterfactual ledger develops replacement tangential zeros near $\beta_f\approx3.2253960989$, $6.2226379612$, and $9.3769260902$, but their radial coefficients remain outward. A scan through $1<\beta_f<20$ finds six tangential zeros and no simultaneous inward-radial point.

> Claim grade: measured for the stated counterfactual ledger. The reported residuals depend on the chosen line of action. In the [regular wake-transport derivation](#autonomous-emission-labeled-wake-transport), fixed-speed propagation determines the normal and the density of arriving surfaces. The canonical reception law uses that normal as its acceleration axis and weights the contribution linearly by density. Changing only the direction alters the response on the same roots. Moving the center also changes the roots and their weights. Recomputing the counterfactual ledger on those same canonical roots would refute the measurement if it gave a different residual pattern.

The equilibrium test precedes every stability test. Because all extrapolated-direction tangential zeros in the searched domain have outward radial acceleration, none is a circular equilibrium and no linearized delay spectrum about those rows is meaningful. The stability result is therefore not applicable after acceleration-balance failure; it is not a measured instability.

Falsifiers are direct. A negative canonical self-hit radial projection on any admissible circular root refutes the radial-sign proposition. Failure of the principal tangential term to change sign between $\beta_f=1.5$ and $\beta_f=1.65$ refutes the threshold result. A missed root with chord residual below the declared tolerance refutes the census. Recomputing the complete canonical ledger without the algebraic zero near $\beta_f=3.07036$ refutes the canonical measurement. Finding an extrapolated-direction tangential zero with negative radial coefficient inside $1<\beta_f<20$ refutes the counterfactual nonexistence measurement.

#### High-Speed-Ratio Partner and Self Circular Residual Status

The receiver-side partner branch has a clean high-speed asymptotic form. Let $\xi_p(\beta_f)$ solve
$$
\cos\xi_p=\frac{\xi_p}{\beta_f},
\qquad
0<\xi_p<\frac{\pi}{2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-78b7b3688a7645d2)

and set
$$
C=\frac{\kappa q^2}{4R^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-c5b91b300948a7b5-2)

Then
$$
\xi_p=\frac{\pi}{2}-\frac{\pi}{2\beta_f}+O(\beta_f^{-2})
$$

[View →](../../../../equation-mapping.html#corpus-equation-9ea553489defe825)

so the partner projections satisfy
$$
a_{\theta}^{(\mathrm{part})}
=
\frac{4C}{\pi^2}\beta_f+O(C),
\qquad
a_{r}^{(\mathrm{part})}
=
-\frac{2C}{\pi}+O(C\beta_f^{-1})
$$

[View →](../../../../equation-mapping.html#corpus-equation-ae29b84dc61b68ec)

The older residual constants
$$
C\left(\frac{4}{\pi^2}-\frac{1}{12}\right)\beta_f,
\qquad
\frac{C}{\pi}\log\beta_f-\frac{2C}{\pi},
\qquad
\frac{4C}{\pi^2}\beta_f,
\qquad
\frac{2C}{\pi}\log\beta_f-\frac{2C}{\pi}
$$

[View →](../../../../equation-mapping.html#corpus-equation-d76edda03c5a0739)

belong to the formal simple-root transmitter-side chart. They remain useful for comparing root families, but they do not certify a global acceleration residual or a large-$\beta_f$ circular exclusion until fold neighborhoods and coincident births share one accepted event convention. The complete unregularized simple-root sum has now been recomputed over $1<\beta_f<20$: the restricted principal-partner ledger stays tangentially positive, while the full partner-plus-self ledger has algebraic zeros after older partner-root births. The regulated chart must still be recomputed before either pattern is accepted as retained dynamics.

Thus the equal-magnitude bare circular chart remains an obstruction benchmark, not a closed no-go theorem. A retained constant-radius exclusion still requires positive transmitter-side floors, inactive gaps, finite memory depth, the receiver-side branch records, and signed radial/tangential residual closure on the same branch chart.

The circular self-hit and partner-hit formulas are kernel benchmarks. They are not the Noether braid model. The Noether braid model is the six-body branch chart containing self, partner, and inter-binary causal roots, with hierarchy averaging only where justified by separated scales and certified branch data.

---

#### Maximum-curvature binary (declared indexed-binary idealization)

For a declared **two‑body** maximum-curvature orbit of binary $a$:

- Two charges on roughly circular orbits about their COM,
- Both potentially with self‑hit,
- Plus partner acceleration contributions with causal delay.

Analytic expectations:

- An *exact closed form* is very unlikely.
- But:

  - A controlled circular ansatz can be constructed:
    - Assume perfectly circular orbits with fixed $R$, $\omega$,
    - Compute partner acceleration including causal delay (as in [Sub-Field-Speed Circular Orbit](#sub-field-speed-circular-orbit)),
    - Compute self-acceleration (as in [Self-Interaction (Self-Hit Dynamics)](#self-interaction-self-hit-dynamics)),
    - Demand that time-averaged radial acceleration gives exactly $\omega^2 R$,
    - Demand that time-averaged tangential acceleration vanish.

  - That gives us a **pair of algebraic conditions** in $R$ and $\omega$ (or equivalently $R$ and $v$).
  - Solving those algebraic conditions (perhaps numerically) defines a maximum‑curvature solution family.

However, the circular benchmark still exposes a serious certification burden in the bare two-body kernel. The principal partner branch contributes positive tangential acceleration, but older signed partner sheets can contribute negatively. The self sector gives outward radial support while its tangential projection changes sign by sheet. On the current unregularized simple-root chart, the complete partner-plus-self sum does vanish at discrete algebraic points, beginning near $\beta_f=3.07036$, where the net radial acceleration is inward. Exact constant-speed circular algebraic balance is therefore not excluded. No stable or retained circular branch follows until the fold-born roots share one accepted singular-event convention and pass the branch-history, wake-boundary, and return-map requirements.

This sharpens the maximum-curvature program into a concrete fork:

- the measured simple-root algebraic cancellations survive the finite-event and retained-history completion, after which stability still requires a separate delay-operator proof, or
- the cancellations disappear under that completion. The tested inertially extrapolated direction already removes them and supplies no replacement equilibrium on $1<\beta_f<20$, but it can decide the canonical branch only if a wake-state derivation promotes that direction and its accompanying weight.

- Analytically: the existence question reduces to algebraic conditions and asymptotic expansions, and the bare circular ansatz identifies the partner-positive/self-signed tangential balance that any closure certificate must satisfy.
- Dynamically: the stability question remains separate from the algebraic construction and requires numerical analysis of attractivity versus fine-tuned orbit families.

No stability verdict follows from the present algebraic record. Existence of a circular or maximum-curvature solution would only solve the acceleration-balance conditions
$$
\overline A_{\mathrm{rad}}(R,v)=-\omega^2R,
\qquad
\overline A_{\mathrm{tan}}(R,v)=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-7705ed04455d82e7)

Stability is a different question: linearizing the delayed dynamics about the candidate orbit gives a delay operator
$$
L(\lambda)
$$

[View →](../../../../equation-mapping.html#corpus-equation-4392713c122d5694)

and the characteristic equation
$$
\det(\lambda I-L(\lambda))=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-ac2c8b20ba373624)

Any root with
$$
\operatorname{Re}\lambda>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-8afcf893e20afec5)

is an unstable mode.

> **Target Proposition (MCB transverse stability diagnostic).** For any candidate bare two-body maximum-curvature binary, compute the linearized delay operator on radial and tangential perturbations. The null-separatrix self-hit wall may block the radial collapse channel but cannot supply centripetal acceleration on the circular chart. The complete unregularized circular partner-plus-self ledger has measured algebraic cancellation points, while the restricted principal-partner ledger remains tangentially positive on $1<\beta_f<20$. Thus a bare MCB should be treated as an uncertified organizing orbit in
> $$
> (R,v)
> $$

> [View →](../../../../equation-mapping.html#corpus-equation-5bde4838410ecdfd)
>
> space until the net signed tangential balance and transverse eigenvalues are certified.

A bare MCB remains a candidate component or limiting scaffold until its complete history satisfies acceleration balance and its perturbations are analyzed. Additional locking structure changes the assembly problem; its necessity cannot be deduced from an instability that has not been established. The restricted partner-circle result is nonexistence within that constant-speed ansatz, not a stability verdict about an equilibrium.

The resulting status would be an analytic scaffold with a numerical stability check, not a closed-form certification.

---

#### Symmetric delayed spiral (advanced non-circular benchmark)

The circular obstruction makes a non-circular benchmark worthwhile. A workable first ansatz is the symmetric logarithmic spiral
$$
r(\theta)=R_0 e^{-a\theta},
\qquad
T(\theta)=\frac{\theta}{\Omega},
\qquad
\mathbf X_1(\theta)=r(\theta)\,\mathbf{e}_r(\theta),
\qquad
\mathbf X_2(\theta)=-r(\theta)\,\mathbf{e}_r(\theta)
$$

[View →](../../../../equation-mapping.html#corpus-equation-108a9263a03f9300)

with fixed pitch $a>0$ and constant angular rate $\Omega>0$.

The variable-pitch extension replaces the constant pitch by
$$
p(\theta)\equiv-\frac{r'(\theta)}{r(\theta)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-5d3610d686990f75)

At a transmitter angle $\theta_0=\theta-\Delta$, write
$$
p_0\equiv p(\theta-\Delta),
\qquad
\omega_0\equiv \dot\theta(\theta-\Delta),
\qquad
\rho\equiv \frac{r(\theta-\Delta)}{r(\theta)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-d2d3ef285781bc29)

The logarithmic benchmark is the special case $p(\theta)=a$, $\omega_0=\Omega$, and $\rho=e^{a\Delta}$. This extension is useful because a true minimum-radius event requires
$$
\dot r=0,
\qquad
\ddot r\ge 0
$$

[View →](../../../../equation-mapping.html#corpus-equation-2e4f9bc54d352a5c)

which in the pitch variable means
$$
p(\theta_\ast)=0,
\qquad
p'(\theta_\ast)\le 0
$$

[View →](../../../../equation-mapping.html#corpus-equation-2224b8fe08acbee6)

when $\dot\theta(\theta_\ast)\ne0$.

For a receiver event at angle $\theta$ and a partner emission at $\theta_0=\theta-\Delta$ with $\Delta>0$, define
$$
\Lambda_p(\theta,\Delta)\equiv \sqrt{1+\rho^2+2\rho\cos\Delta}
$$

[View →](../../../../equation-mapping.html#corpus-equation-6ad006deccd53df1)

Then
$$
\mathbf{r}_{12}(\theta;\theta_0)
=
r(\theta)\Big[(1+\rho\cos\Delta)\mathbf{e}_r(\theta)-\rho\sin\Delta\,\mathbf{e}_\theta(\theta)\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-949e0c7fd22fa079)

so the exact delayed-hit condition is
$$
r(\theta)\,\Lambda_p(\theta,\Delta)=c_f\,(T(\theta)-T(\theta-\Delta))
$$

[View →](../../../../equation-mapping.html#corpus-equation-bd4e39f3d1dacb33)

For constant angular rate this reduces to
$$
\Lambda_p(\theta,\Delta)=\frac{\Delta}{b(\theta)},
\qquad
b(\theta)\equiv \frac{\Omega r(\theta)}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-ae1bfb2daf45a500)

which is the non-circular analogue of the complete circular partner equation $|\cos\xi|=\xi/\beta_f$, with $\xi=\Delta/2$. On the principal partner sheet, $0<\Delta<\pi$, the cosine is positive.

For $r>0$ and $\dot\theta>0$, the receiver oriented tangent-normal frame for the variable-pitch spiral is
$$
\hat{\mathbf{T}}
=
\frac{-p\,\mathbf{e}_r(\theta)+\mathbf{e}_\theta(\theta)}{\sqrt{1+p^2}},
\qquad
\hat{\mathbf{N}}
=
\frac{-\mathbf{e}_r(\theta)-p\,\mathbf{e}_\theta(\theta)}{\sqrt{1+p^2}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-7236f16ff7fc1049)

where $p=p(\theta)$ and $\hat{\mathbf{N}}$ points inward in the circular limit. This is an orthonormal tangent and oriented normal. The normal is the Frenet principal normal, the direction in which the unit tangent turns, when $1+p^2+p'>0$, where the prime denotes an angular derivative. It is opposite to the principal normal when that quantity is negative; at zero curvature the principal normal is undefined. These orientation distinctions leave the displayed projection algebra unchanged. Using the branch unit vector
$$
\hat{\mathbf{r}}_{12}
=
\frac{(1+\rho\cos\Delta)\mathbf{e}_r(\theta)-\rho\sin\Delta\,\mathbf{e}_\theta(\theta)}
{\Lambda_p}
$$

[View →](../../../../equation-mapping.html#corpus-equation-013a5593a000c8ca)

the partner transmitter-velocity projection entering the Jacobian is
$$
\mathbf V_2(\theta-\Delta)\cdot\hat{\mathbf{r}}_{12}
=
\frac{r(\theta)\rho\,\omega_0}{\Lambda_p}
\Big[p_0(\cos\Delta+\rho)-\sin\Delta\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-e4cb31a4c839e07b)

Hence
$$
J_{12}
=
1+
\frac{r(\theta)\rho\,\omega_0}{c_f\,\Lambda_p}
\Big[\sin\Delta-p_0(\cos\Delta+\rho)\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-0192f990113be677)

For a uniform circular history, $p_0=0$, $\rho=1$, and $\omega_0=\omega$, the positive chord length gives $J_{12}=1+\beta_f\operatorname{sign}(\cos(\Delta/2))\sin(\Delta/2)$. On the principal partner sheet $0<\Delta<\pi$, this reduces to $J_{12}=1+\beta_f\sin(\Delta/2)$. Wrapped sheets retain the cosine sign; zero-chord roots are excluded.

##### Closed Transmitter-Side Spiral Factors

For acceleration contributions the transmitter-side factor fixes the transmitter-side weight. Define the current and transmitter-event dimensionless tangential speeds
$$
b\equiv\frac{r(\theta)\dot\theta(\theta)}{c_f},
\qquad
b_0\equiv\frac{r(\theta)\rho\omega_0}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-42394b04a1973e00)

Then the transmitter-side and receiver-side factors on the same retained partner root are available in closed form:
$$
\frac{D_{t,p}}{c_f}
=
1+
\frac{b_0}{\Lambda_p}
\Big[\sin\Delta-p_0(\cos\Delta+\rho)\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-43e9524d36eecb97)

$$
\frac{D_{r,p}}{c_f}
=
1+
\frac{b}{\Lambda_p}
\Big[p(1+\rho\cos\Delta)+\rho\sin\Delta\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-f9df71a7451c03c5)

Hence the exact partner acceleration weight is
$$
W_p^{\mathrm{acc}}(\theta,\Delta)
=
\frac{1}{\left|
1+\dfrac{b_0}{\Lambda_p}
\big[\sin\Delta-p_0(\cos\Delta+\rho)\big]
\right|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-80e47ebf46f47d03)

This expression is algebraic once a delayed root $\Delta$ is known. The receiver-side expression remains useful for signed root playback but does not enter this weight. On the principal uniform circular partner sheet, $0<\Delta<\pi$, $W_p^{\mathrm{acc}}=(1+\beta_f\sin(\Delta/2))^{-1}$. Other noncoincident simple circular roots use $W_p^{\mathrm{acc}}=|1+\beta_f\operatorname{sign}(\cos(\Delta/2))\sin(\Delta/2)|^{-1}$.

For opposite polarities, the branch acceleration is
$$
\mathbf A_{12}
=
-\kappa |q_1q_2|
\frac{W_p^{\mathrm{acc}}(\theta,\Delta)}{r(\theta)^2\Lambda_p^2}\,
\hat{\mathbf{r}}_{12}
$$

[View →](../../../../equation-mapping.html#corpus-equation-dfe30a522a7d6e68)

Projecting onto the variable-pitch oriented tangent-normal frame gives
$$
a_T^{p}
=
\kappa |q_1q_2|
\frac{W_p^{\mathrm{acc}}(\theta,\Delta)}
{r(\theta)^2\Lambda_p^3\sqrt{1+p^2}}
\Big[p(1+\rho\cos\Delta)+\rho\sin\Delta\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-09853c1b012d2aa7)

$$
a_N^{p}
=
\kappa |q_1q_2|
\frac{W_p^{\mathrm{acc}}(\theta,\Delta)}
{r(\theta)^2\Lambda_p^3\sqrt{1+p^2}}
\Big[1+\rho\cos\Delta-p\rho\sin\Delta\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-fdbec97de6ed7228)

The partner tangential numerator is therefore
$$
S_T^{p}(\theta,\Delta)
\equiv
p(1+\rho\cos\Delta)+\rho\sin\Delta
$$

[View →](../../../../equation-mapping.html#corpus-equation-e259fa03ad44e071)

The missing self-branch analogue uses
$$
\Lambda_s(\theta,\Delta)\equiv \sqrt{1+\rho^2-2\rho\cos\Delta}
$$

[View →](../../../../equation-mapping.html#corpus-equation-be4cedd98961cc03)

$$
\hat{\mathbf{r}}_{11}
=
\frac{(1-\rho\cos\Delta)\mathbf{e}_r(\theta)+\rho\sin\Delta\,\mathbf{e}_\theta(\theta)}
{\Lambda_s}
$$

[View →](../../../../equation-mapping.html#corpus-equation-16d5ba6f5d10dcca)

The self-hit delay equation is
$$
r(\theta)\,\Lambda_s(\theta,\Delta)=c_f\,(T(\theta)-T(\theta-\Delta))
$$

[View →](../../../../equation-mapping.html#corpus-equation-cb17f04dd810f2ea)

and the self-branch Jacobian is
$$
J_{11}
=
1-
\frac{r(\theta)\rho\,\omega_0}{c_f\,\Lambda_s}
\Big[\sin\Delta+p_0(\rho-\cos\Delta)\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-11f291c20b7a12ad)

For a uniform circular history, the complete noncoincident self-hit formula is $J_{11}=1-\beta_f\operatorname{sign}(\sin(\Delta/2))\cos(\Delta/2)$. On sheets with $\sin(\Delta/2)>0$, it reduces to $J_{11}=1-\beta_f\cos(\Delta/2)$.

The receiver projection on the same self line of action gives the companion closed-form records
$$
\frac{D_{t,s}}{c_f}
=
1-
\frac{b_0}{\Lambda_s}
\Big[\sin\Delta+p_0(\rho-\cos\Delta)\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-3b7a0d14a827ab06)

$$
\frac{D_{r,s}}{c_f}
=
1-
\frac{b}{\Lambda_s}
\Big[-p(1-\rho\cos\Delta)+\rho\sin\Delta\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-ef757d1a4540afd8)

and therefore
$$
W_s^{\mathrm{acc}}(\theta,\Delta)
=
\frac{1}{\left|
1-\dfrac{b_0}{\Lambda_s}
\big[\sin\Delta+p_0(\rho-\cos\Delta)\big]
\right|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-37e3915d3da027a5)

The uniform circular limit again gives $D_{r,s}=D_{t,s}$ for root playback, while $W_s^{\mathrm{acc}}=1/|J_{11}|$. Thus the transmitter-side calculation requires evaluating the transmitter-side denominator on the retained root intervals and recording $D_r/D_t$ separately for continuation.

For self-hit, $\sigma_{11}=+1$, so
$$
\mathbf A_{11}
=
\frac{\kappa q_1^2}{r(\theta)^2\Lambda_s^2}\,
W_{11}^{\mathrm{acc}}\,
\hat{\mathbf{r}}_{11}
$$

[View →](../../../../equation-mapping.html#corpus-equation-b5ed53276d5537b5)

The self-branch tangential projection is
$$
a_T^{s}
=
\frac{\kappa q_1^2 W_{11}^{\mathrm{acc}}}{r(\theta)^2\Lambda_s^3 \sqrt{1+p^2}}
\Big[-p(1-\rho\cos\Delta)+\rho\sin\Delta\Big]
$$

[View →](../../../../equation-mapping.html#corpus-equation-633657fc9e4d3dcf)

so
$$
S_T^{s}(\theta,\Delta)
\equiv
-p(1-\rho\cos\Delta)+\rho\sin\Delta
$$

[View →](../../../../equation-mapping.html#corpus-equation-270c9791c2befac7)

##### Closed Spiral-Direction Flow

The physical question is whether the binary's radius is shrinking or growing. The delayed acceleration does two different jobs, and they must be kept separate. Its radial part changes the inward or outward motion. Its azimuthal part changes the rotation rate and angular momentum. A forward azimuthal push can spin the binary up while the radius is still shrinking, so the torque sign alone does not answer the spiral-direction question.

The geometry separates those jobs into two dimensionless sums. $B_r$ is the net outward-radial contribution, while $B_\theta$ is the net forward-azimuthal contribution. For an equal-magnitude opposite-polarity binary, let $q^2=|q_1q_2|=q_1^2$, and define
$$
B_r
\equiv
-\sum_{\mathrm{part}}
\frac{W_p^{\mathrm{acc}}(1+\rho_p\cos\Delta_p)}{\Lambda_p^3}
+\sum_{\mathrm{self}}
\frac{W_s^{\mathrm{acc}}(1-\rho_s\cos\Delta_s)}{\Lambda_s^3}
$$

[View →](../../../../equation-mapping.html#corpus-equation-19ba27eb71eefd2f)

$$
B_\theta
\equiv
\sum_{\mathrm{part}}
\frac{W_p^{\mathrm{acc}}\rho_p\sin\Delta_p}{\Lambda_p^3}
+\sum_{\mathrm{self}}
\frac{W_s^{\mathrm{acc}}\rho_s\sin\Delta_s}{\Lambda_s^3}
$$

[View →](../../../../equation-mapping.html#corpus-equation-f44191dcfaf0c965)

With $\omega=\dot\theta$, the exact polar equations are
$$
\ddot r-r\omega^2
=
\frac{\kappa q^2}{r^2}B_r,
\qquad
r\dot\omega+2\dot r\,\omega
=
\frac{\kappa q^2}{r^2}B_\theta
$$

[View →](../../../../equation-mapping.html#corpus-equation-c8a375e92a68b25c)

and the angular-momentum record is
$$
\frac{d}{dT}(r^2\omega)
=
\frac{\kappa q^2}{r}B_\theta
$$

[View →](../../../../equation-mapping.html#corpus-equation-d936b10b2fdaae96)

Thus $B_\theta>0$ means that the wakes are adding angular momentum. It does not mean that the binary is moving outward. Radial direction is carried separately by the changing radius.

The signed logarithmic-spiral pitch packages the radial direction into one dimensionless number; it is a tightness variable, not the axial distance-per-turn pitch of a translating helix:
$$
p\equiv-\frac{\dot r}{r\omega},
\qquad
\Gamma\equiv\frac{r^3\omega^2}{\kappa q^2}>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-a7b89af580862c6c)

for $\omega>0$. The sign convention is simple: $p>0$ means that the radius shrinks as the binary turns, while $p<0$ means that the radius grows. Direct substitution into the polar equations gives the closed receiver-side pitch flow
$$
\frac{dp}{d\theta}
=
-(1+p^2)-\frac{B_r+pB_\theta}{\Gamma}
$$

[View →](../../../../equation-mapping.html#corpus-equation-35fb61035227a12b)

$$
\frac{d}{d\theta}\log\omega
=
2p+\frac{B_\theta}{\Gamma}
$$

[View →](../../../../equation-mapping.html#corpus-equation-5f96c566b59b1c43)

together with $d\log r/d\theta=-p$. These identities are exact on any smooth retained spiral chart. The complicated path-history information is confined to the delayed roots inside $B_r$ and $B_\theta$. Once those roots are known, the equations directly evolve the spiral direction.

At a radial turning point, the binary is momentarily neither moving inward nor outward, so $p=0$. The direction after that instant is decided by one balance:
$$
\left.\frac{dp}{d\theta}\right|_{p=0}
=
-\frac{\Gamma+B_r}{\Gamma}
$$

[View →](../../../../equation-mapping.html#corpus-equation-d26c98e1dcd53bf3)

Therefore
$$
\Gamma+B_r>0
\quad\Longleftrightarrow\quad
\text{minimum radius followed by outward motion}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9f8207a7bf1fd9d2)

while
$$
\Gamma+B_r<0
\quad\Longleftrightarrow\quad
\text{maximum radius followed by inward motion}
$$

[View →](../../../../equation-mapping.html#corpus-equation-38b4dc36e8f1e8ab)

In words, $\Gamma$ is the outward centrifugal requirement and $B_r$ is the signed radial wake contribution. If their sum is positive, the radius has reached a minimum and rebounds outward. If their sum is negative, the radius has reached a maximum and turns inward. The equality case is radially tangent and requires the next derivative. This is the closed-form in-versus-out decision rule.

The simplest proposed spiral assumes that its tightness and angular rate never change. In symbols, its signed pitch is constant, $p=p_\star$, and its angular rate is constant. Under those assumptions, the two compatibility conditions reduce to
$$
B_r=(p_\star^2-1)\Gamma,
\qquad
B_\theta=-2p_\star\Gamma
$$

[View →](../../../../equation-mapping.html#corpus-equation-35e8fed3b9f47cd6)

or, after eliminating the positive scale $\Gamma$,
$$
(p_\star^2-1)B_\theta+2p_\star B_r=0,
\qquad
\Gamma=-\frac{B_\theta}{2p_\star}
$$

[View →](../../../../equation-mapping.html#corpus-equation-a3c36a5aa138dcb3)

for $p_\star\ne0$. The immediate conclusion is that a constant-rate inward spiral requires a net backward azimuthal contribution, $B_\theta<0$. The principal partner root instead contributes forward, with $B_\theta>0$. That single delayed partner wake therefore cannot produce the proposed constant-rate inward spiral by itself. Older signed roots, self roots, or a changing angular rate would have to alter the balance.

The stronger result concerns three assumptions taken together:

- the spiral keeps the same tightness;
- the angular rate stays constant;
- only the single principal partner root is active.

With no active self root, constant signed pitch gives
$$
\rho=e^{p_\star\Delta},
\qquad
\Lambda_p^2=1+\rho^2+2\rho\cos\Delta,
\qquad
b=\frac{\Delta}{\Lambda_p}
$$

[View →](../../../../equation-mapping.html#corpus-equation-fb3bbf2f5619904f)

and the branch-strength factor cancels from the pitch-compatibility equation. The remaining necessary condition is
$$
(p_\star^2-1)\rho\sin\Delta
-2p_\star(1+\rho\cos\Delta)
=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-5699e8a9c553c6e9)

For fixed $p_\star\ne0$, the left-hand side is analytic in $\Delta$ and is not identically zero; its continuation to $\Delta=0$ has value $-4p_\star$. Its zeros on a retained principal interval are therefore isolated. A continuous single-root history satisfying the compatibility equation must keep $\Delta$ constant. The delay equation then keeps $b$ constant, and constant angular rate keeps $r$ constant, contradicting $p_\star\ne0$. Hence:

> **Proposition (single-principal-partner logarithmic-spiral no-go).** No exact nonzero constant-pitch, constant-angular-rate logarithmic spiral, inward or outward, exists over an open interval of the strictly sub-field, single-principal-partner receiver-side chart.

The proposition does not say that binaries cannot spiral. It says that the simple logarithmic picture is too rigid: a real spiral cannot preserve both its tightness and its angular rate while responding only to one delayed partner wake. At least one feature must evolve. The spiral can change tightness, change angular rate, acquire another delayed root, cross into the self-hit regime, or receive multi-body contributions.

The tangent projection used below is the same information in the oriented frame:
$$
B_T
=
\frac{-pB_r+B_\theta}{\sqrt{1+p^2}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4f628aa4c8decf73)

so the displayed tangential sum is the tangent projection of the same polar acceleration record.

The circular obstruction yields a branch-chart test. A non-circular spiral can beat the isolated circular tangential obstruction only if the certified active roots satisfy a negative weighted tangential sum on enough of the controlled cycle:
$$
\sum_{\mathrm{part}}
|q_1q_2|\frac{W_p^{\mathrm{acc}}S_T^p}{\Lambda_p^3}
+
\sum_{\mathrm{self}}
q_1^2\frac{W_s^{\mathrm{acc}}S_T^s}{\Lambda_s^3}
<0
$$

[View →](../../../../equation-mapping.html#corpus-equation-16f86b0b9423db1e)

after the common positive factors are removed. Algebraic sign allowance is not enough; the delayed-root equations must actually admit those roots with positive transmitter-side floors, transmitter-side acceleration-weight intervals, and finite memory depth.

At a minimum-radius event $\theta_\ast$, the pitch condition gives $p(\theta_\ast)=0$. Therefore both tangential numerators reduce locally to
$$
S_T^p(\theta_\ast,\Delta)=S_T^s(\theta_\ast,\Delta)=\rho\sin\Delta
$$

[View →](../../../../equation-mapping.html#corpus-equation-4fb5e4955e01a138)

Principal roots with $0<\Delta<\pi$ still carry the same positive tangential sign as the circular benchmark. The only bare-kernel escape routes are therefore:

1. admissible older or wrapped roots with $\sin\Delta<0$ and enough transmitter-side acceleration weight;
2. off-turn variable-pitch intervals where the $p$-terms dominate the positive principal branches;
3. additional medium, Noether braid, or multi-body structure outside the isolated two-body spiral ansatz.

The radial turn condition is equally explicit. Since
$$
\ddot r=a_r+r\dot\theta^2
$$

[View →](../../../../equation-mapping.html#corpus-equation-a4967f8769e5eccb)

at a point with $\dot r=0$, a minimum-radius turn requires
$$
r_\ast\dot\theta_\ast^2
-
\sum_{\mathrm{part}}
\frac{\kappa |q_1q_2|\,W_p^{\mathrm{acc}}(1+\rho_p\cos\Delta_p)}
{r_\ast^2\Lambda_{p}^3}
+
\sum_{\mathrm{self}}
\frac{\kappa q_1^2\,W_s^{\mathrm{acc}}(1-\rho_s\cos\Delta_s)}
{r_\ast^2\Lambda_{s}^3}
>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-dc4642a647ac1ef1)

This is a theorem target, not a closure proof. It supplies the concrete falsification criterion: enumerate the admissible partner and self roots on a variable-pitch candidate, certify their transmitter-side floors and same-record transmitter-side acceleration-weight intervals, and test both the radial turn inequality and the weighted tangential sum. If all admissible roots keep the weighted tangential sum nonnegative on every candidate turn corridor, the bare isolated spiral does not beat the circular obstruction.

For a retained chart at a turn center, the radial record can be normalized by the common acceleration factor, but that normalization separates the branch sum from the independent acceleration ratio. In the equal-magnitude opposite-polarity case, one may write
$$
\Gamma_{\mathrm{rs}}\equiv\frac{r_\ast^3\Omega^2}{\kappa q_1^2},
\qquad
B_r^{\mathrm{rec}}(\theta_\ast)
=
-\sum_{\mathrm{part}}
\frac{W_p^{\mathrm{acc}}(1+\rho_p\cos\Delta_p)}{\Lambda_p^3}
+
\sum_{\mathrm{self}}
\frac{W_s^{\mathrm{acc}}(1-\rho_s\cos\Delta_s)}{\Lambda_s^3}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4a62dd1d1f94411a)

so the normalized turn record is
$$
\Gamma_{\mathrm{rs}}+B_r^{\mathrm{rec}}(\theta_\ast)>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-7e81d09e5a25186a)

The subscript $\mathrm{rs}$ identifies this retained-spiral benchmark. The retained branch chart must emit same-record $D_t$, $D_r$, transmitter-side acceleration weights, and signed root-playback records before $B_r^{\mathrm{rec}}$ exists as acceleration evidence. It does not determine $\Gamma_{\mathrm{rs}}$ from $b_\ast=\Omega r_\ast/c_f$, from the delayed-root offsets, or from a branch-sum threshold. A branch certificate must therefore either supply an independently derived acceleration-ratio interval after the transmitter-side branch sum exists or report the radial result as blocked.

A symbolic retained-chart example illustrates the dependence on missing history data. Set $c_f=1$, choose $a_{\mathrm{rs}}=0.204$ and $b_\ast=7/2$, and let $I_\ast=[-\pi/6,\pi/6]$. At the turn center impose $r(0)=r_\ast>0$, $r'(0)=0$, and $r''(0)/r_\ast=a_{\mathrm{rs}}$, where primes denote angular derivatives; take the radial curve to be locally even and $C^3$ at the turn, so $r'''(0)=0$. The symbol $C_{\mathrm{rs}}$ stands for a further, as yet unspecified, complete history record: a positive radial curve and time law over the retained past, three partner-root tubes $P_1,P_2,P_3$, one self-root tube $S_1$, their same-record weights and playback factors, and inactive-gap and memory bounds. The scalar choices do not determine that record or prove that exactly four admissible tubes exist. Expressions involving $C_{\mathrm{rs}}$ below are conditional identities or balance targets for supplied data, not computed values or a populated benchmark.

If the same turn-center radial curve is allowed a variable angular rate, with $\omega_\ast=\dot\theta(0)>0$ satisfying $\omega_\ast r_\ast=b_\ast c_f$ and $\alpha_\ast=\ddot\theta(0)$, then $r'(0)=0$ and the local kinematic targets become
$$
B_r^{\mathrm{rec}}(C_{\mathrm{rs}};0)=(a_{\mathrm{rs}}-1)\Gamma_\ast,
\qquad
B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)=\Gamma_\ast\frac{\alpha_\ast}{\omega_\ast^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-f0498f4190026df9)

where $\Gamma_\ast=r_\ast^3\omega_\ast^2/(\kappa q_1^2)$. This supplies only a local angular-deceleration target for a variable-angular-rate continuation. It does not by itself close such a continuation, because the delayed roots and transmitter-side acceleration weights must be recomputed for the nonconstant time law.

The stronger invariant form of the target is the angular slope of the time law,
$$
\left.
\frac{d}{d\theta}\log\dot\theta
\right|_{\theta=0}
=
\frac{\ddot\theta(0)}{\dot\theta(0)^2}
=
\frac{B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)}{\Gamma_\ast}
$$

[View →](../../../../equation-mapping.html#corpus-equation-988261ee2d2261a5)

However, the delayed roots are controlled by a finite-memory integral, not by this local slope alone. If
$$
H(\Delta)
=
\omega_\ast
\int_{-\Delta}^{0}
\frac{d\phi}{\dot\theta(\phi)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-464243499eb81a52)

then the turn-center root equation is $\Lambda_{P/S}(0,\Delta)=H(\Delta)/b_\ast$. Retaining a constant-rate root at the same offset would require $H(\Delta_\alpha)=\Delta_\alpha$, or
$$
\int_{-\Delta_\alpha}^{0}
\left(
\frac{\omega_\ast}{\dot\theta(\phi)}-1
\right)d\phi=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-8e855eed3479e35a)

Thus the variable-rate retained-spiral continuation is a finite-memory time-law problem: the local angular-deceleration target must be reconciled with inverse-rate averages over the delayed branch intervals and with the same-box transmitter-side acceleration contributions. Simple one-parameter extensions of the local slope are not evidence unless they preserve the retained roots and recompute $W^{\mathrm{acc}}=c_f/|D_t|$ on the resulting branch record.

This finite-memory condition is nevertheless not an algebraic no-go at the turn center. In past-lag coordinates $x=-\phi$, define
$$
q(x)=\frac{\omega_\ast}{\dot\theta(-x)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-b00973eeb1571d03)

A retained-root profile must satisfy both moment and endpoint constraints at each supplied retained delay:
$$
\int_0^{\Delta_\alpha}\bigl(q(x)-1\bigr)\,dx=0,
\qquad
q(\Delta_\alpha)=1
$$

[View →](../../../../equation-mapping.html#corpus-equation-c566a3d2eedd9d35)

For a supplied record with $B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)<0$, the local target gives $q'(0)=B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)/\Gamma_\ast<0$. Any positive profile satisfying the stated moment constraints must then compensate its initial dip below one by rising above one before the first retained delay. The moment and endpoint constraints alone do not construct such a profile or verify the full root inventory and acceleration balance.

The first off-center transport record is also fixed at the turn center. If $q_\theta(u)=\dot\theta(\theta)/\dot\theta(\theta-u)$ and $H(\theta,\Delta)=\int_0^\Delta q_\theta(u)\,du$, then the retained endpoint constraints imply
$$
\left.\partial_\theta H(\theta,\Delta_\alpha)\right|_{\theta=0}
=
k_\ast\Delta_\alpha,
\qquad
k_\ast=\frac{B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)}{\Gamma_\ast}
$$

[View →](../../../../equation-mapping.html#corpus-equation-ef5c2e83cc82ea19)

Since $b'(\theta)/b(\theta)=k_\ast$ at the turn center, the first $\theta$-derivative of $H/b$ cancels at the retained endpoints. Thus the retained-memory witness inherits the constant-chart first-order root-transport identity at $\theta=0$. This is still only a branch-chart existence target, not an orbit certificate: the active roots, inactive gaps, transmitter-speed Jacobians, finite-memory depth, generalized root-transport residuals, and acceleration-balance records still have to be recomputed on a finite $\theta$ interval for the chosen nonconstant time law.

To test the proposed motion over a finite angular interval around the turn, write
$$
Q(\theta)=\frac{\omega_\ast}{\dot\theta(\theta)},
\qquad
\sigma(\theta)=\frac{r(\theta)}{r_\ast},
\qquad
K_Q(\theta,\Delta)=\int_{\theta-\Delta}^{\theta}Q(\phi)\,d\phi
$$

[View →](../../../../equation-mapping.html#corpus-equation-f5947a51ac67a630)

Then the transported retained-root equation is
$$
F_{\alpha,Q}(\theta,\Delta)
=
\Lambda_\alpha(\theta,\Delta)
-
\frac{K_Q(\theta,\Delta)}{b_\ast\sigma(\theta)}=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-ef987fae310066ce)

At each retained endpoint, $K_Q(0,\Delta_\alpha)=\Delta_\alpha$ and $\partial_\theta K_Q(0,\Delta_\alpha)=0$, so the first memory drift begins at second order in $\theta$. The branch-chart certificate must bound that drift while satisfying the tangential transport equation for $Q$ and the radial residual on the same active root ledger.

The radial test compares the acceleration supplied by the delayed interactions with the acceleration required by the proposed path. Their dimensionless difference is
$$
\mathcal R_R^{\mathrm{tr}}(\theta)
=B_r^{\mathrm{rec}}(C_{\mathrm{rs}};\theta)
-\Gamma(\theta)\left[
\frac{r''(\theta)}{r(\theta)}-1
+\frac{r'(\theta)}{r(\theta)}k(\theta)
\right]
$$

[View →](../../../../equation-mapping.html#corpus-equation-cdcf492380b52365)

Here $B_r^{\mathrm{rec}}$ is the radial acceleration sum evaluated on the tracked roots of the supplied history $C_{\mathrm{rs}}$. The angular rate is $\omega=\dot\theta$, its logarithmic angular derivative is $k=d\log\omega/d\theta$, and $\Gamma=r^3\omega^2/(\kappa q_1^2)$ sets the acceleration normalization. Primes denote angular derivatives along this same history, including the movement of its delayed roots. The bracket follows from the radial kinematic acceleration $\ddot r-r\omega^2=\omega^2(r''-r+r'k)$. Thus a vanishing residual means that the supplied and required radial accelerations agree.

The derivative of this residual tests whether that agreement persists to first order just after the turn. At the stated even turn, $r'=r'''=0$ and $r''/r=a_{\mathrm{rs}}$. The bracket then equals $a_{\mathrm{rs}}-1$, its derivative is $a_{\mathrm{rs}}k$, and $\Gamma'=2k\Gamma$. Differentiating their product gives $(3a_{\mathrm{rs}}-2)\Gamma k$. Using the center tangential balance $\Gamma k=B_\theta^{\mathrm{rec}}$ therefore gives
$$
\left(\mathcal R_R^{\mathrm{tr}}\right)'_+(0)
=
\left(B_r^{\mathrm{rec}}(C_{\mathrm{rs}};\theta)\right)'_+(0)-(3a_{\mathrm{rs}}-2)B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)
$$

[View →](../../../../equation-mapping.html#corpus-equation-bfda6cac91258e09)

The subscript $+$ means that the derivative is taken from positive $\theta$. Its value depends on transmitter-history slopes that the endpoint and integral constraints above do not fully determine. A sampled nonzero value therefore identifies a possible failure of the chosen profile; it does not rule out every positive $C^2$ variable-rate continuation.

One possible construction varies the slopes of the positive inverse-rate profile while preserving its endpoint values, integral constraints, center slope, and declared smooth tail. Each choice requires a fresh calculation of the residual derivative and the complete root set. No supplied history here achieves a zero derivative with exactly three partner roots and one self root. Even that local agreement would still require positive time rate, complete root coverage, nonzero transmitter Jacobians, sufficient history coverage, and acceleration balance throughout a finite angular interval.

---

### Effective Continuum Limits

Another class of analytic work appears only after coarse-graining the microscopic DDE:

#### Homogeneous, isotropic Noether Sea

Assume:

- Very large number of architrinos,
- Statistically homogeneous and isotropic distribution,
- Global neutrality.

Then, at coarse‑grained level:

- Conditional on a declared convergent summation prescription for the infinite-transmitter wake sum (the convergence burden stated under Superposition above), symmetry dictates the net acceleration on a test architrino at rest is zero.
- Small perturbations can be analyzed by linearizing around the homogeneous background.

The targets are to:

- derive an effective wave equation for small perturbations in density or potential diagnostics,
- show that disturbances propagate at an emergent channel speed tied to $c_f$ and medium response,
- recover Maxwell-like or acoustic-like behavior as effective continuum behavior.

These are field-theory-style analytic solutions (plane waves, Green's functions) of the **coarse-grained** equations, not of the micro DDEs. They are useful only when the continuum variables are explicitly derived from the master equation by a declared coarse-graining limit.

This regime is analytically tractable and important for:

- Emergent electromagnetism,
- Emergent metric propagation (gravitational‑wave analogues),
- Stability of the Noether sea itself.

---

### Analytic footholds and remaining targets

Several analytic checks provide footholds for the remaining closure targets. Root-existence, inactive-gap, and transmitter-side transversality records remain usable as topology inputs; radial/tangential acceleration balance, action, power, and finite-window conservation records must be recomputed with $W_{ij}^{\mathrm{acc}}$ before they can be accepted.

1. **Partner-only circular orbit with causal delay ($v<c_f$)** has explicit radial and tangential components, including the positive tangential-drive obstruction for a bare constant-speed circle.
2. **Uniform circular self-hit ($v>c_f$)** has principal-root onset asymptotics, signed higher-winding branch birth, branchwise radial/tangential projections, transmitter-side diagnostic large-$\beta_f$ estimates, and a same-record acceleration-recomputation target for accepted sums.
3. **Variable-pitch spiral retained-chart benchmarks** expose both branch-chart records and prescribed-history compatibility records. The fixed retained-spiral constant-$\Omega$ history has active-root, inactive-gap, transmitter-side Jacobian-floor, finite-memory, and root-transport records, but its acceleration-balance and outward-constant records require transmitter-side acceleration-weight intervals on the same branch cells before they can act as closure evidence. The retained spiral is therefore a prescribed-history diagnostic, not an acceleration-balance no-go, until the retained chart is recomputed with $W_{ij}^{\mathrm{acc}}$.

The remaining analytic targets are sharper:

1. build the maximum-curvature branch certificate from active roots, inactive gaps, transmitter-side Jacobian floors, transmitter-side acceleration-weight intervals, finite memory, root transport, returned-section residuals, radial/tangential balance, and the independent acceleration-ratio record;
2. coarse-grain the master equation around a homogeneous Noether sea and extract the linear response and dispersion relation $\omega(k)$;
3. prove which regularized energy diagnostic is actually induced by a symmetry-preserving action-level regularization.

These targets keep the bridge between the formal law and the broader closure program mathematical: a branch chart, a conserved charge, or a response equation must be supplied before a stability or mass claim is accepted.

---

### Analytic Summary

- **General N‑body analytic solution:** No general closed-form solution is supplied; the law has state-dependent delays and self-hit multiplicity.
- **Idealized / symmetric cases:** Explicit geometric reductions and diagnostic checks are available for one-dimensional radial two-body histories, sub-$c_f$ circular partner geometry, uniform circular self-hit geometry, and algebraic maximum-curvature conditions. These checks do not by themselves establish retained EOM solutions.
- **Effective continuum target:** Derive the Noether sea response equation and its wave solutions from a declared coarse-graining limit.

---

## Energy, Symmetry, and Conservation

### Energy, Lagrangian, and Hamiltonian Structure of the Architrino Dynamics

This section explains how **energy** and **variational structure** are treated in $\mathbb{A}\mathbb{A}\mathbb{A}$, given the Master Equation of Motion:

$$
\frac{d^2 \mathbf X_i}{dT_r^2} =
\sum_{j} \sum_{T_t \in \mathcal{C}_{ij}(T_r)}
\kappa\,\sigma_{ij}\,\frac{|q_i q_j|}{r_{ij}^2(T_r;T_t)}W_{ij}^{\mathrm{acc}}(T_r;T_t)\,\hat{\mathbf{r}}_{ij}(T_r;T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-0621e106fd2aab22)

where each contribution comes from a **causal wake intersection** at reception time $T_r$ between receiver $i$ and a wake emitted by transmitter $j$ at emission time $T_t$. The set $\mathcal{C}_{ij}(T_r)$ encodes all such emission times selected by the causal constraint

$$
\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f (T_r-T_t),\quad T_t<T_r
$$

[View →](../../../../equation-mapping.html#corpus-equation-6eea64077b62a67b)

Once any internal binary reaches the $v>c_f$ regime at some stage in its curved history, **self‑hit** becomes a live branch candidate and must be checked explicitly in realistic energy accounting. Completed assemblies cannot be assigned a “no self-hit” energy record merely from current sub-field-speed motion; the retained path history must show that same-transmitter roots are absent or inactive with a certified branch gap.

The discussion has four parts:

1. Aggregate kinetic energy for a finite, isolated set of architrinos,
2. An action-level nonlocal Noether energy charge compatible with path‑history dynamics,
3. A nonlocal Lagrangian scaffold whose variations reproduce the Master Equation only when the constraint residual closes,
4. A corresponding Hamiltonian or total-energy target, with every exchange assigned to its reception event and retained wake-history boundary.

---

#### Aggregate Kinetic Energy

Using **absolute time** $T$ and Euclidean 3‑space, define for each architrino $i$:

- Position $\mathbf X_i(T)$,
- Velocity $\mathbf V_i(T) = d\mathbf X_i/dT$,
- Optional universal bookkeeping constant $\mu_{\text{arch}}$ when a quadratic kinetic proxy is desired.

No continuous field is assigned primitive energy. The quadratic architrino term and the delayed interaction term below are candidate bookkeeping quantities whose authority depends on the stated action and boundary derivation.

**Definition (Quadratic kinetic bookkeeping proxy).** For a finite isolated set of architrinos $\{i=1,\dots,N\}$,

$$
K_{\mu}(T) \equiv \sum_{i=1}^N \frac{1}{2} \mu_{\text{arch}} \|\mathbf V_i(T)\|^2
$$

[View →](../../../../equation-mapping.html#corpus-equation-f73f92c13a69d1c8)

Remarks:

- This is a bookkeeping choice for analysis, numerics, and Noether-style energy accounting. The substrate law itself remains acceleration-first.
- Because $\mu_{\text{arch}}$ is universal bookkeeping, it can be absorbed into the kinetic/action unit convention if desired.
- For an isotropic assembly response at nonzero group speed, one candidate effective mass is
  $$
  M_\text{assembly} = \frac{1}{V_\text{CM}} \frac{d}{dV_\text{CM}} \left(\text{total kinetic + interaction energy of internal motion}\right)
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-d5bdca4a9a935f44)

  where $V_\text{CM}$ is the group speed in the chosen response-center convention. This definition is conditional on differentiability, isotropy, and an independently derived assembly-energy function; it is not a primitive mass assignment.

On a certified effective assembly chart, the candidate kinetic bookkeeping may be separated into:

- **Internal kinetic bookkeeping** of bound assemblies, which may contribute to an effective rest-energy and inertia map,
- **Center‑of‑mass kinetic energy** of assemblies relative to the Noether sea.

---

#### Candidate Action-Level Nonlocal Noether Energy

With finite-speed causal wakes and path-history dependence, an instantaneous position-only potential is not fundamental. Time-translation symmetry of a symmetry-preserving nonlocal action model supplies the corresponding nonlocal Noether charge. The formulas in this subsection therefore belong to the action-derived delayed model, not to every regularized implementation of the Master Equation.

For any auxiliary regularization, finiteness of the acceleration functional does not establish a conserved Noether charge. The chosen regularization must be generated by a time-translation-invariant action, and its boundary charge must be retained. Transferring that conservation statement to the Master Equation also requires recovery of the canonical acceleration law and control of the charge and boundary terms in the same limit.

##### Energy exchange per causal hit

Consider a single contribution to the acceleration of receiver $i$ at reception time $T_r$ from a causal hit emitted by transmitter $j$ at time $T_t\in\mathcal{C}_{ij}(T_r)$. The acceleration contribution is:

$$
\mathbf A_{ij}(T_r;T_t)
= \kappa\,\sigma_{ij}\,\frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t)\,\hat{\mathbf{r}}_{ij}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9017a0da7576866e)

The instantaneous power delivered to architrino $i$ by this hit is:

$$ 
P_{ij}(T_r;T_t)
= \mu_{\text{arch}}\,\mathbf A_{ij}\cdot \mathbf V_i
= \mu_{\text{arch}}\,\kappa\,\sigma_{ij}\,\frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t)\, V_{r,ij}
$$

[View →](../../../../equation-mapping.html#corpus-equation-7b9d7e7ccfa78f68)

where $V_{r,ij} = \mathbf V_i(T_r)\cdot \hat{\mathbf{r}}_{ij}$ is the radial component of the receiver’s velocity along the line of action. This is the **only instant** when the interaction can change the kinetic energy of $i$. Between hits, $\mathbf A_{ij}$ from this specific emission is zero.

Summing over all contributing transmitters and all causal emission times at a given $T_r$,

$$
\frac{dK_{\mu}}{dT_r}(T_r)
= \sum_i \sum_j \sum_{T_t \in \mathcal{C}_{ij}(T_r)} P_{ij}(T_r;T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2c1a52de384aa249)

with $j=i$ included for self-hit.

##### Action-Level Wake-Energy Functional at a Time Boundary

An interaction statistic can have the correct static normalization without providing a conserved energy. The example below shows this distinction for the candidate nonlocal action, whose interaction kernel is $\mathcal{K}_{ij}(T_1,T_t)$:

$$
\mathcal{K}_{ij}(T_1,T_t)
=
\mu_{\text{arch}}\kappa\,\sigma_{ij}\,|q_i q_j|\,
\Theta(T_1-T_t)\,
\frac{\delta\!\big(\tilde g_{ij}(T_1,T_t)\big)}{r_{ij}(T_1,T_t)},
\qquad
\tilde g_{ij}(T_1,T_t)=T_1-T_t-\frac{r_{ij}(T_1,T_t)}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-0dadf64cd91414f7)

The tilde marks this as the time-normalized action constraint. The length-valued Master Equation constraint remains $g_{ij}=r_{ij}-c_f(T_r-T_t)$. Because $[\delta(\tilde g)]=T^{-1}$, the prefactor $\mu_{\text{arch}}\kappa$ gives this kernel the required energy-per-time dimension. A $\kappa/c_f$ prefactor would not.

Define the interaction statistic $E_{\mathrm{stat}}$ and add it to the quadratic kinetic bookkeeping quantity $K_\mu$ to form the diagnostic $E_{\mathrm{diag}}$:

$$
E_{\mathrm{diag}}(T)=K_{\mu}(T)+E_{\mathrm{stat}}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2d00bde3ebf3177a)

with

$$
E_{\mathrm{stat}}(T)
=
-\frac{1}{2}\sum_{i,j}
\int_{-\infty}^{T} dT_t
\int_{T}^{\infty} dT_1\,
\partial_{T_1}\mathcal{K}_{ij}(T_1,T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-60df624ac580a2e5)

The outer minus sign follows the action convention $-\tfrac12\sum S_{ij}$. The derivative includes the dependence of the kernel on the worldlines, not just its explicit time arguments. Self terms exclude the zero-delay coincidence $T_1=T_t$; including them in an action also requires a specified self-history extension and its boundary treatment.

Although the integral includes future reception times, integrating its derivative over $T_1$ leaves only the kernel at the current reception time when the upper-time boundary vanishes:
$$
E_{\mathrm{stat}}(T)
=\frac12\sum_{i,j}\int_{-\infty}^{T}\mathcal K_{ij}(T,s)\,ds
$$

[View →](../../../../equation-mapping.html#corpus-equation-7e64838ff3e5ec87)

Here $s$ is the emission time. This reduction uses the derivative of the composed two-time kernel, interpreted distributionally for the sharp delta or with a compatible smooth regularization. It shows that the statistic is half the sum of the ordered interaction contributions received at $T$.

First consider a stationary pair with $\mathbf X_1=R\mathbf e_x$ and $\mathbf X_2=0$, where $R>0$ and $\mathbf e_x$ is a fixed unit vector. Set $c_f=1$ and write $C=\mu_{\mathrm{arch}}\kappa\sigma_{12}|q_1q_2|\ne0$. Both delayed roots have delay $R$ and unit transmitter Jacobian, so each ordered contribution is $C/R$ and $E_{\mathrm{stat}}=C/R$. The static sign and normalization are correct, including the positive sign for like polarities.

Now move only member 1 during a short interval around $T=R$, leaving the incoming emission history near $s=0$ unchanged. An explicit smooth path is $\mathbf X_1(T)=[R+\varepsilon y(T)]\mathbf e_x$, with $y(T)=(T-R)\chi(T-R)$, while $\mathbf X_2(T)=0$. The cutoff $\chi(u)$ equals one near $u=0$ and vanishes for $|u|\ge R/4$. At $T=R$, member 1 is again at $R\mathbf e_x$ but has velocity $\varepsilon\mathbf e_x$. Choose the speed parameter $\varepsilon$ small enough to keep the complete paths below wake speed and the pair separated. There are then no self roots, and both partner roots remain simple.

Near this reception time, the contribution received by member 1 is $C/[R+\varepsilon y(T)]$. The contribution received by member 2 remains $C/R$, because its incoming emission history is unchanged. Only one half of the ordered sum therefore changes.

Variation of the complete action includes member 1 both as receiver and as transmitter. At the static pair those two appearances each supply half of the same radial acceleration, giving $\mathbf A_{1,\mathrm{act}}^{(0)}=C\mathbf e_x/(\mu_{\mathrm{arch}}R^2)$; the superscript $0$ denotes the unperturbed static history. The terms from differentiating the delta constraint integrate to zero there because separation and direction are constant. Consequently the two rates at $T=R$ are
$$
\begin{aligned}
E_{\mathrm{stat}}'(R)&=-\frac{C\varepsilon}{2R^2}+O(\varepsilon^2)\\
-\sum_i\mu_{\mathrm{arch}}\mathbf V_i(R)\cdot\mathbf A_{i,\mathrm{act}}(R)
&=-\frac{C\varepsilon}{R^2}+O(\varepsilon^2)
\end{aligned}
$$

[View →](../../../../equation-mapping.html#corpus-equation-075c984d641f8e7e)

The first line is the statistic's rate of change; the second is the interaction-energy rate required to balance the action-derived kinetic power. Their leading terms differ by a factor of two. This is a derived counterexample to a general balance for $E_{\mathrm{stat}}$, using a prescribed path rather than an EOM solution. A valid charge formula must pass this test with the same action and boundary convention; the discrepancy does not rule out a different conserved history functional.

Denote the interaction part of such an independently derived conserved quantity by $E_{\mathrm{Noether}}$. Its derivation must include both receiver and transmitter variations and all boundary contributions. With that derivation and zero boundary flux, time-translation symmetry gives the conditional conservation statement associated with [Noether (1918)](https://eudml.org/doc/59024):

$$
\frac{d}{dT}\Big(K_{\mu}(T)+E_{\mathrm{Noether}}(T)\Big)=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-d18167db9d725e17)

No such charge is derived here. There is also a separate obstacle to transferring an action's conserved quantity to the Master Equation: the scalar action below produces additional acceleration terms when its causal constraint is varied. Its evolution law therefore differs from the canonical law on generic branches.

For a symmetry-preserving regularization with width $\eta$, compare the acceleration of a supplied path with the acceleration required by the action:
$$
\mathbf{R}_{A,i}^{(\eta)}(T)
=
\mathbf A_i(T)
-
\mathbf A_{i,\mathrm{act}}^{(\eta)}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-4452811dbf16959b)

Here $\mathbf A_i$ is the path's acceleration and $\mathbf A_{i,\mathrm{act}}^{(\eta)}$ is the full action-derived acceleration, including terms from variation of the causal constraint. Their difference $\mathbf R_{A,i}^{(\eta)}$ is the acceleration residual. Write $\mathcal B_E^{(\eta)}$ for energy flux through finite history-window endpoints, period cuts, and excluded self-coincidence boundaries. Once the action-derived charge $E_{\mathrm{Noether}}^{(\eta)}$ has been obtained with that same boundary convention, its required balance is
$$
\frac{d}{dT}
\left(
K_{\mu}(T)+E_{\mathrm{Noether}}^{(\eta)}(T)
\right)
=
\sum_i\mu_{\text{arch}}\mathbf V_i(T)\cdot\mathbf{R}_{A,i}^{(\eta)}(T)
+
\mathcal{B}_{E}^{(\eta)}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-5504bf1156900600)

For a path satisfying the action-derived equation, $\mathbf R_{A,i}^{(\eta)}=\mathbf0$. If the boundary flux also vanishes, the derived total energy is conserved. A nonzero acceleration residual means that the supplied path does not satisfy that equation; it does not identify the cause. A failure of the complete energy-balance identity requires a separate check of the charge derivation, boundary flux, root regularity, and regularization. Neither diagnostic alone singles out a missing constraint-variation term or loss of history coverage.

##### Trajectory work-integral reconstruction

For direct trajectory evaluation, one may reconstruct a compatible interaction contribution through the accumulated power exchange along the realized trajectory:

$$
U(T)=U_\ast-\int_{T_\ast}^{T}\sum_i \mu_{\text{arch}}\,\mathbf A_i(T')\cdot\mathbf V_i(T')\,dT'
$$

[View →](../../../../equation-mapping.html#corpus-equation-57c967684d4bb221)

This work-integral form is a practical trajectory-level reconstruction when the same action-derived acceleration law and boundary convention are used. It should not be treated as an independent off-shell Noether functional; outside the symmetry-preserving action model it is a diagnostic bookkeeping quantity rather than a proved conserved charge.

For a separated, slowly varying partner history with controlled delay corrections, the candidate reception-time statistic has an approximate instantaneous pair form

$$
E_{\mathrm{stat}}(T)\approx\sum_{i<j}U_{ij}\big(\mathbf X_i(T),\mathbf X_j(T)\big)
$$

[View →](../../../../equation-mapping.html#corpus-equation-81b824130cd58e2d)

with leading $1/r_{ij}$ behavior. Self-hit contributions and delay corrections require their own root and limit analysis. This approximation does not establish an action-derived charge. Elsewhere in this chapter, $E_{\mathrm{wake}}$ in conditional conservation and no-runaway targets denotes an independently derived interaction charge, not the statistic $E_{\mathrm{stat}}$ displayed here.

---

#### Candidate Nonlocal Lagrangian and Its Variation Obstruction

**Transmitter-side action target.** A scalar-action scaffold is closure-relevant only if its variation produces the transmitter-side target $W_{ij}^{\mathrm{acc}}\hat{\mathbf r}_{ij}/r_{ij}^2$ on the retained branch chart with $W_{ij}^{\mathrm{acc}}=c_f/|D_{t,ij}|$. The signed playback factor $D_r/D_t$ is retained for root continuation but is not multiplied into the acceleration or action target.

To connect with variational methods and with later continuum approximations, it is useful to examine a **candidate action** for the delayed dynamics. Because the interactions depend on path history via causal wakes, the action is necessarily nonlocal in time.

##### Candidate causal-delay Fokker-type interaction term

For the focused scalar causal-locus statistic (definitions, theorem spine, and circular branch-count benchmark), see [Causal Action Functional](causal-action-functional.md#core-functional-definitions). That chapter's scalar action-counting functional is not an acceleration/action record unless it is rebuilt with $W_{ij}^{\mathrm{acc}}/r^2$. It is not automatically identical to the candidate Fokker-type variational action below, whose $1/r$ causal kernel must be tested against the transmitter-side branch law after variation.

Let the worldline of architrino $i$ be $\mathbf X_i(T)$. For the action-scaffold discussion, the same universal bookkeeping constant may be inserted in the quadratic kinetic term:
$$
S[\{\mathbf X_i\}]
=
\sum_i \int dT\, \frac{1}{2} \mu_{\text{arch}} \|\mathbf V_i(T)\|^2
\;-\;
\frac{1}{2}\sum_{i\neq j} S_{ij}
$$

[View →](../../../../equation-mapping.html#corpus-equation-b30e84035612b9cc)

with interaction contributions

$$
S_{ij}
=
\mu_{\text{arch}}\kappa\,\sigma_{ij}\,|q_i q_j|
\int dT \int dT'\,
\Theta(T-T')\,
\frac{\delta\!\big(\tilde g_{ij}(T,T')\big)}{r_{ij}(T,T')}
$$

[View →](../../../../equation-mapping.html#corpus-equation-435966228b999426)

where

$$
\tilde g_{ij}(T,T') \equiv T-T' - \frac{r_{ij}(T,T')}{c_f},
\qquad
r_{ij}(T,T') = \|\mathbf X_i(T) - \mathbf X_j(T')\|
$$

[View →](../../../../equation-mapping.html#corpus-equation-f8c1a92690e78153)

Key points:

- $\Theta(T-T')$ enforces the purely past-causal branch ($T' \le T$).
- $\delta(\tilde g_{ij})$ restricts support to the characteristic causal surface $r_{ij}=c_f(T-T')$.
- The action scaffold contains no fundamental mollifier: $\eta$ is a regularization parameter used to test branch limits.

At a receiver event $T=T_r$, integrating out the delta via the delay-map Jacobian gives the branch-resolved form:

$$
\delta\!\big(\tilde g_{ij}(T_r,T')\big)
=
\sum_{T_t\in\mathcal{C}_{ij}(T_r)}
\frac{\delta(T'-T_t)}
{\left|\partial_{T'} \tilde g_{ij}(T_r,T_t)\right|},
\qquad
\partial_{T'} \tilde g_{ij}
= -1 + \frac{\hat{\mathbf{r}}_{ij}(T_r;T_t)\cdot \mathbf V_j(T_t)}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-19dec4b883fdd690)

Hence

$$
S_{ij}
=
\mu_{\text{arch}}\kappa\,\sigma_{ij}\,|q_i q_j|
\int dT_r\,
\sum_{T_t\in\mathcal{C}_{ij}(T_r)}
\frac{1}
{r_{ij}(T_r;T_t)\,\left|1-\hat{\mathbf{r}}_{ij}(T_r;T_t)\cdot\mathbf V_j(T_t)/c_f\right|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9c4613d6732d44bc)

This branch-resolved form is written per reception time after the transmitter-time delta has been integrated out. On a retained smooth root $T_t=T_{t,\ell}(T_r)$, the causal constraint also gives
$$
\frac{dT_{t,\ell}}{dT_r}
=
\frac{c_f-\hat{\mathbf{r}}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_i(T_r)}
{c_f-\hat{\mathbf{r}}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_j(T_{t,\ell})}
$$

[View →](../../../../equation-mapping.html#corpus-equation-b732278055678125)

This derivative is required for root continuation and change-of-reception-time calculations. It does not create a second acceleration weight. An action, wake-history state, or conservation account that uses $D_r$ as an instantaneous strength must therefore be recomputed. Records may retain $D_r/D_t$ as playback evidence while using $c_f/|D_t|$ for acceleration.

The ordered pair sum has two distinct variations. At an absolute path time $T_0$, varying $\mathbf X_i(T_0)$ changes its receiver appearances in $S_{ij}$ and its transmitter appearances in $S_{ji}$. The latter involve reception times $T>T_0$: the condition $T>T'$ in each pair integral does not remove those terms from the full path variation. The factor $1/2$ applies to the complete ordered sum, not to an independently isolated receiver derivative. The displayed $i\ne j$ action also has no self-history term; reproducing the self-inclusive master law requires an explicit self-history extension with the zero-delay diagonal excluded and its boundaries specified.

The calculation below isolates the receiver derivative. It provides a necessary ingredient for the candidate action, while the transmitter derivative, self-history sector, and common endpoint convention remain part of the full variational problem.

##### Variation and line-of-action acceleration law

This subsection is the bridge from the causal-hit rule to an action-style account. The physical rule has already said what a receiver feels: delayed line-of-action hits with transmitter-side acceleration weight. The variation below asks whether the same rule can be obtained from one regularized action ledger, so that acceleration, power, and conservation bookkeeping come from the same functional rather than from separate matching rules.

The branch law targeted by the action-level variation is

$$
\frac{d\mathbf V_i}{dT_r}(T_r)
= \sum_j \mathbf A_{ij}(T_r)
$$

[View →](../../../../equation-mapping.html#corpus-equation-9f367793f632319d)

and the branch-resolved acceleration is

$$
\mathbf A_{ij}(T_r)
=
\kappa\,\sigma_{ij}\,|q_i q_j|
\sum_{T_t\in\mathcal{C}_{ij}(T_r)}
\frac{W_{ij}^{\mathrm{acc}}(T_r;T_t)\,\hat{\mathbf{r}}_{ij}(T_r;T_t)}
{r_{ij}^2(T_r;T_t)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-117bd06c7fd26525)

The inverse-square factor follows in the theorem sketch from the variation of the scale-invariant kernel. On a simple-root chart, the interaction density is
$$
\frac{1}{r_{ij}}\delta(\tilde g_{ij}),
\qquad
\tilde g_{ij}=T-T'-\frac{r_{ij}}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-1b27699733d185de)

Varying the receiver position gives
$$
\delta r_{ij}
=
\hat{\mathbf r}_{ij}\cdot \delta\mathbf X_i,
\qquad
\delta\!\left(\frac{1}{r_{ij}}\right)
=
-\frac{\hat{\mathbf r}_{ij}\cdot\delta\mathbf X_i}{r_{ij}^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-33ef3e908420c696)

The variation of
$$
\delta(\tilde g_{ij})
$$

[View →](../../../../equation-mapping.html#corpus-equation-bccd888e51f32192)

is the remaining distributional part of the receiver-coordinate calculation. After integration by parts on the root-selected chart and its declared boundary terms are accounted for, the target branch-resolved term is proportional to
$$
\frac{W_{ij}^{\mathrm{acc}}\hat{\mathbf r}_{ij}}{r_{ij}^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-8f15a71d51f06f07)

This $1/r^2$ scaling is not an added ansatz in the accepted proof route: it is the pull-back expected from a scale-invariant causal-cone constraint in 3D when varying a $1/r$ Fokker kernel. The full proof now also requires deriving the transmitter-side acceleration weight and controlling the derivative-of-delta term under the same symmetry-preserving regularization.

The derivative-of-delta term has a useful exact reduction on any transversal branch. Since
$$
\partial_{T'}\tilde g_{ij}(T,T')
=
-J_{ij}(T;T')
$$

[View →](../../../../equation-mapping.html#corpus-equation-fed3a1a9df8db3ab)

one has
$$
\delta_\eta'(\tilde g_{ij})
=
-
\frac{1}{J_{ij}}
\partial_{T'}\delta_\eta(\tilde g_{ij})
$$

[View →](../../../../equation-mapping.html#corpus-equation-4c24e108d6723d7e)

Thus the root-constraint variation can be integrated by parts in the transmitter time $T'$:
$$
\int dT'\,
\Theta(T-T')
\frac{\delta_\eta'(\tilde g_{ij})}{c_f r_{ij}}
\hat{\mathbf r}_{ij}
=
\mathcal{B}_{ij}^{(\eta)}(T)
+
\int dT'\,
\delta_\eta(\tilde g_{ij})
\partial_{T'}
\left[
\Theta(T-T')
\frac{\hat{\mathbf r}_{ij}}{c_f r_{ij}J_{ij}}
\right]
$$

[View →](../../../../equation-mapping.html#corpus-equation-d8f6b59162992504)

The first term is an endpoint or excluded-coincidence contribution; the second is the root-chart interior derivative that must be accounted for before the pure scalar kernel can be claimed to derive any branch-resolved acceleration law. Therefore the action proof does not license dropping $\delta_\eta'(\tilde g_{ij})$ by fiat. It requires the symmetry-preserving regularization to make this interior derivative vanish, become a boundary/transmitter-side contribution under the allowed variations, or be cancelled by an explicit counterterm. In the canonical Master EOM the branch-resolved target is $W_{ij}^{\mathrm{acc}}\hat{\mathbf r}_{ij}/r_{ij}^2$, so this residual must be rebuilt inside the receiver-side proof rather than reused as closure evidence.

In the zero-width positive-delay transmitter-time-collapse limit,
$$
\int dT'\,
\delta_\eta(\tilde g_{ij})
\partial_{T'}
\left[
\Theta(T-T')
\frac{\hat{\mathbf r}_{ij}}{c_f r_{ij}J_{ij}}
\right]
\longrightarrow
\frac{1}{|J_{ij}(T_r;T_t)|}
\left.
\partial_{T'}
\left[
\frac{\hat{\mathbf r}_{ij}(T,T')}{c_f r_{ij}(T,T')J_{ij}(T;T')}
\right]
\right|_{T'=T_t}
$$

[View →](../../../../equation-mapping.html#corpus-equation-0d9279e12f2c4bb6)

Thus the scalar $1/r$ causal kernel produces the inverse-square scale term as a receiver-side proof ingredient only if the admitted branch also satisfies the residual-vanishing condition
$$
\left.
\partial_{T'}
\left[
\frac{\hat{\mathbf r}_{ij}(T,T')}{r_{ij}(T,T')J_{ij}(T;T')}
\right]
\right|_{T'=T_t}
=
\mathbf{0}
$$

[View →](../../../../equation-mapping.html#corpus-equation-ce436b797741bc7b)

or if the action is supplemented by an explicit regularized counterterm whose receiver Euler derivative cancels this residual interior vector. Such a counterterm must come from an invariant action-level mechanism, not from fitting the already accepted acceleration law. Under the transmitter-side law this is not a completed derivation; it is a warning that the pure scalar $1/r$ Fokker-type action is only a partial variational scaffold until the $W_{ij}^{\mathrm{acc}}$ target is derived.

Equivalently, define the direct scale term
$$
\mathbf{A}_{ij,\mathrm{scale}}^{(\eta)}(T)
=
\int_{-\infty}^{T}dT'\,
\frac{\hat{\mathbf r}_{ij}(T,T')}{r_{ij}^2(T,T')}\,
\delta_\eta(\tilde g_{ij}(T,T'))
$$

[View →](../../../../equation-mapping.html#corpus-equation-14a237bb05dafa2f)

and the constraint residual
$$
\mathbf{C}_{ij}^{(\eta)}(T)
=
\mathbf{C}_{ij,r}^{(\eta)}(T)
+
\mathbf{C}_{ij,\mathrm{bdry}}^{(\eta)}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-25b443fd8296d4f9)

where $\mathbf{C}_{ij,r}^{(\eta)}$ is the receiver-side interior derivative displayed above and $\mathbf{C}_{ij,\mathrm{bdry}}^{(\eta)}$ is its declared boundary contribution. On a regularized chart the receiver-coordinate action diagnostic has the form
$$
\mathbf A_i(T)
=
\sum_j\kappa\,\sigma_{ij}|q_iq_j|
\left(
\mathbf{A}_{ij,\mathrm{scale}}^{(\eta)}(T)
+
\mathbf{C}_{ij}^{(\eta)}(T)
\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-276afc963dbc08d9)

The canonical branch law is recovered on a tested window $W$ in the weak simple-root limit only if
$$
\lim_{\eta\to0^+}
\int_W
\left\|
\sum_j\kappa\,\sigma_{ij}|q_iq_j|
\mathbf{C}_{ij}^{(\eta)}(T)
\right\|dT
=
0
$$

[View →](../../../../equation-mapping.html#corpus-equation-414c7089deb84134)

with the same branch floors and boundary convention used to define the action. This windowed residual condition is one necessary receiver-side obligation. An exact action derivation also requires the transmitter variation, admitted self-history terms, ordered-pair normalization, and common boundary convention.

**Decision (pure scalar action).** The pure scalar $1/r$ Fokker-type scaffold remains unpromoted because its receiver-coordinate variation leaves the local derivative-of-delta residual above.

Equivalently, on an admissible branch with $r_{ij}>0$ and $|J_{ij}|>J_{\min}>0$,
$$
\left.
\partial_{T'}
\left[
\frac{\hat{\mathbf r}_{ij}(T,T')}
{r_{ij}(T,T')J_{ij}(T;T')}
\right]
\right|_{T'=T_t}
\ne
\mathbf{0}
$$

[View →](../../../../equation-mapping.html#corpus-equation-8c1b3cd3b6a70c21)

is a certificate that the pure scalar scaffold leaves a nonzero receiver-acceleration residual on that branch. This falsifies the universal claim "the scalar $1/r$ action by itself is the exact action for the Master EOM." It does not falsify the transmitter-side Master Equation or the possibility of a later causal wake-state action. It means the action proof must close the residual, retained-history update, and conserved accounts without reintroducing receiver velocity into the arriving acceleration.

**No-go scaffold (same-support local scalar counterterm).** The clean local scalar counterterm route is closed under the following restricted assumptions: the added term has the same causal-surface support as the $1/r$ kernel, uses only $\tilde g_{ij}$, $r_{ij}$, and $J_{ij}$ on the existing branch chart, introduces no new variables, adds no off-surface support, and is not fitted after the acceleration law is already known. Suppressing the common coupling and sign factors, the allowed branch-pair form is
$$
S_{\mathrm{ct},ij}^{(\eta)}
=
\int dT\,dT'\,
\Theta(T-T')\,
a(r_{ij},J_{ij})\,\delta_\eta(\tilde g_{ij})
$$

[View →](../../../../equation-mapping.html#corpus-equation-e0e658a8d1699088)

For receiver variation,
$$
\delta r_{ij}
=
\hat{\mathbf r}_{ij}\cdot\delta\mathbf X_i,
\qquad
\delta \tilde g_{ij}
=
-\frac{1}{c_f}\hat{\mathbf r}_{ij}\cdot\delta\mathbf X_i
$$

[View →](../../../../equation-mapping.html#corpus-equation-d2f3846e22a3675c)

Before any optional $J_{ij}$-variation is included, the radial part of the counterterm variation contains
$$
\delta_{\mathbf X_i}S_{\mathrm{ct},ij}^{(\eta)}
\supset
\left[
\partial_{r_{ij}}a\,\delta_\eta(\tilde g_{ij})
-
\frac{a}{c_f}\delta_\eta'(\tilde g_{ij})
\right]
\hat{\mathbf r}_{ij}\cdot\delta\mathbf X_i
$$

[View →](../../../../equation-mapping.html#corpus-equation-5d01ce803adcf4f0)

The optional $J_{ij}$-dependence can add transverse and transmitter-velocity terms, but it does not remove the scalar radial coefficient that must cancel the original derivative-of-delta residual. Cancelling that coefficient for all admitted receiver variations requires
$$
a(r_{ij},J_{ij})
=
-\frac{1}{r_{ij}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-d7c49dd7c2a624a8)

This choice necessarily adds
$$
\partial_{r_{ij}}a\,\delta_\eta(\tilde g_{ij})
=
\frac{\delta_\eta(\tilde g_{ij})}{r_{ij}^{2}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-f1daf17135613a3f)

which changes the accepted inverse-square scale term. Any further same-support scalar correction that removes this scale change reintroduces a derivative-of-delta coefficient. A $\tilde g_{ij}$-antiderivative of $\delta_\eta(\tilde g_{ij})$ would move support away from the causal wake surface and is outside the assumptions. Therefore no same-support local scalar counterterm built only from $\tilde g_{ij}$, $r_{ij}$, and $J_{ij}$ is admissible under this restricted route.

The obstruction also survives a finite local delta-jet extension. Let
$$
K_{\mathrm{ct}}^{(\eta)}(r,g)
=
\sum_{n=0}^{N}a_n(r)\delta_\eta^{(n)}(g),
\qquad
D_{ij}
\equiv
\partial_r-\frac{1}{c_f}\partial_g
$$

[View →](../../../../equation-mapping.html#corpus-equation-773c385331edc063)

The direct kernel $K_0^{(\eta)}=\delta_\eta(g)/r$ has
$$
D_{ij}K_0^{(\eta)}
=
-\frac{\delta_\eta(g)}{r^2}
-\frac{\delta_\eta'(g)}{c_f r}
$$

[View →](../../../../equation-mapping.html#corpus-equation-68406e61d45abeaf)

Cancelling only the derivative-of-constraint residual would require
$$
D_{ij}K_{\mathrm{ct}}^{(\eta)}
=
\frac{\delta_\eta'(g)}{c_f r}
$$

[View →](../../../../equation-mapping.html#corpus-equation-ec01240ded674123)

without adding another $\delta_\eta(g)/r^2$ scale term. For $N\ge1$, the highest derivative coefficient is $-a_N(r)\delta_\eta^{(N+1)}(g)/c_f$, so $a_N=0$; descending through the jet order forces $a_n=0$ for every $n\ge1$. The remaining $N=0$ case requires $a_0(r)=-1/r$, but then $\partial_r a_0=1/r^2$, so the counterterm again changes the inverse-square scale term it was supposed to preserve.

The conclusion is narrow but decisive for local repairs: no finite same-support local scalar or delta-jet counterterm cancels the scalar-kernel residual while leaving the canonical branch strength intact. A receiver-gradient construction that preserves the inverse-square term must leave the finite same-support delta-jet class, for example by integrating along the $(r,g)$ characteristic. An exact action requires a separate complete derivation.

The terminal common-center inter-layer chart gives a concrete obstruction to the remaining per-branch stationarity route. In that specialization, stationarity of $\hat{\mathbf r}/(rJ)$ forces the transmitter tangent to be parallel to the transmitter-receiver separation. The scalar part then reduces to $\rho_\delta(1-\rho_\delta)=0$, where $\rho_\delta$ denotes the branch value of $\partial_\delta\rho_b$: the first factor collapses a positive-delay branch when the transmitter speed is nonzero, and the second factor is $J=0$, a grazing branch excluded by the Jacobian floor. Thus terminal inter-layer charts should not expect the scalar scaffold to close by per-branch stationarity. The remaining local target is branch-summed residual closure for a scalar scaffold or a different action candidate derived from Architrino primitives.

For the transmitter-side branch target, the branch-summed residual target is the vanishing of the signed receiver-side interior Euler derivative after the direct inverse-square term is removed:
$$
\sum_{b:\,o_b=i}
\kappa\,
\operatorname{sign}(q_{j_b}q_i)
\left|q_{j_b}q_i\right|
\mathbf{C}_{b}^{(0)}(T)
=
\mathbf{0}
$$

[View →](../../../../equation-mapping.html#corpus-equation-865333152053c61a)

with the same positive-delay, Jacobian-floor, and boundary convention used by the branch chart. This is not the Master EOM acceleration residual and not the Noether conservation ledger. It is the additional condition needed for the scalar action scaffold to have no leftover interior Euler derivative on that receiver. If the signed sum is nonzero, the scalar action candidate fails on that chart; the residual does not become a new acceleration term.

**Characteristic-tail receiver-gradient identity.** The receiver-coordinate counterterm equation can be integrated along the characteristic operator
$$
D_{ij}
\equiv
\partial_r-\frac{1}{c_f}\partial_g,
\qquad
u
\equiv
g+\frac{r}{c_f},
\qquad
D_{ij}u=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-c7253662ea006f9f)

For a compactly supported regularizer and a declared depth $h_+>0$ with $\delta_\eta(-h_+)=0$, define
$$
K_{\mathrm{eff},h_+}^{(\eta)}(r,g)
=
\int_{-h_+}^{g}
\frac{\delta_\eta(s)}
{c_f(u-s)^2}
ds
$$

[View →](../../../../equation-mapping.html#corpus-equation-4985c07c2c46c679)

The infinite-depth form replaces the lower limit by $-\infty$ when the integral converges. Because $D_{ij}$ preserves $u$ and moves the upper limit at rate $-1/c_f$,
$$
D_{ij}K_{\mathrm{eff},h_+}^{(\eta)}
=
-
\frac{\delta_\eta(g)}
{c_f^2(u-g)^2}
=
-
\frac{\delta_\eta(g)}{r^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-78d8ceb7e0c482a1)

This is the useful characteristic-tail result: a controlled history integral has exactly the desired inverse-square receiver gradient without the derivative-of-constraint term of the direct $1/r$ kernel.

The identity is a receiver-coordinate construction. It does not by itself define an action principle, an independently evolving causal-wake state, a Noether boundary charge, or a modification of the Master EOM. Any action or conservation construction must be derived separately from Architrino primitives and must reproduce the same retained motion and boundary records.

Thus:

- The scalar $1/r$ action above is a nonlocal variational scaffold for the delayed dynamics under the stated branch and regularization assumptions,
- An exact action derivation requires the complete variation, endpoint convention, and symmetry charges to reproduce the same Master EOM and retained boundary records,
- A finite same-support local scalar or delta-jet counterterm has been ruled out because it cancels the derivative residual only by disturbing the inverse-square scale term,
- The characteristic-tail integral above is retained as an exact receiver-gradient identity, not as an accepted action or conservation kernel,
- Without such closure, the pure scalar action is falsified as the universal exact action for the Master EOM and should be treated as a diagnostic scaffold,
- Any $\delta_\eta$ replacement must preserve the symmetries that supply the Noether charges if conservation claims are to remain exact.

---

#### Trajectory Work Reconstruction and Total-Energy Target

Given the kinetic energy definition, the next object separates a realized-trajectory identity from a genuine Noether charge.

##### General structure

Along any realized trajectory, define the diagnostic reconstruction

$$
H_U[\{\mathbf X_i(\cdot)\},\{\mathbf V_i(\cdot)\}; T]
\equiv
K_{\mu}(T) + U(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-74e0837897bee063)

with $U(T)$ reconstructed along the realized trajectory by:

$$
U(T) = U_\ast - \int_{T_\ast}^{T} \sum_i \mu_{\text{arch}}\,\mathbf A_i(T')\cdot \mathbf V_i(T')\,dT'
$$

[View →](../../../../equation-mapping.html#corpus-equation-023f35ee976ad5b6)

where $U_\ast$ is a fixed reference and $\mathbf A_i$ is the actual acceleration given by the Master Equation (including self‑hit and partner contributions). Then:

$$
\frac{dH_U}{dT} = \frac{dK_{\mu}}{dT} + \frac{dU}{dT}
= \sum_i \mu_{\text{arch}}\,\mathbf A_i\cdot\mathbf V_i
- \sum_i \mu_{\text{arch}}\,\mathbf A_i\cdot\mathbf V_i
= 0
$$

[View →](../../../../equation-mapping.html#corpus-equation-0ec95eb1076a0a18)

This constancy is true by construction and is not independent conservation evidence. The reconstruction is not a local function only of $(\mathbf X_i(T),\mathbf P_i(T))$, but neither does it become an off-shell Noether charge merely by retaining history.

The theorem-grade total-energy target is instead
$$
E_{\text{tot}}(T)=K_\mu(T)+E_{\text{wake}}(T),
$$

[View →](../../../../equation-mapping.html#corpus-equation-d7349125df7d1009)

where $E_{\text{wake}}$ must arise as the boundary charge of the same symmetry-preserving delayed action whose interior variation reproduces the Master EOM. Only that derivation, together with closed boundary flux, promotes conservation beyond the trajectory identity $dH_U/dT=0$.

##### Local canonical form in effective limits

In regimes where:

- Internal binaries occupy certified, approximately periodic branches with controlled internal-energy diagnostics,
- Wake travel times across the system are short compared to dynamical timescales of the center‑of‑mass motion of assemblies,
- Self‑hit contributions can be compressed into the declared effective internal-energy and inertia map,

the reduced description may introduce **effective assemblies** with:

- Effective masses $M_A$,
- Positions $\mathbf{X}_A$,
- Momenta $\mathbf{P}_A = M_A\,d\mathbf X_A/dT$,
- An approximate instantaneous interaction potential $U_\text{eff}(\{\mathbf{X}_A\})$,

and write a **local canonical Hamiltonian**:

$$
H_\text{eff}(\{\mathbf{X}_A\},\{\mathbf{P}_A\})
=
\sum_A \frac{\|\mathbf{P}_A\|^2}{2M_A} + U_\text{eff}(\{\mathbf{X}_A\})
$$

[View →](../../../../equation-mapping.html#corpus-equation-f722f412d236b2c7)

which:

- Approximates the full history-aware energy functional when assemblies are well separated and slowly varying,
- Recovers familiar particle‑mechanics structure for many emergent phenomena (orbital motion, scattering, bound states) without ever attributing energy to a continuous field.

---

#### Summary

- The quadratic **kinetic scalar** is an optional architrino-level bookkeeping proxy, not a quantity fixed by the Master Equation. Its relation to assembly rest energy or inertia must be derived on a certified assembly branch.
- **Interaction energy** is not primitive as an instantaneous position function; it is encoded in the nonlocal causal charge $E_{\text{wake}}$ and may be reconstructed from the work-integral form $U$.
- A **nonlocal variational scaffold** is available as a candidate. Cancelling the receiver-coordinate constraint residual is necessary for the displayed receiver calculation to match its target; an exact action derivation must additionally account for the transmitter variation, the admitted self-history sector, the ordered-pair normalization, and the common boundary convention. No such full derivation is established here.
- The theorem-grade **total-energy target** is an action-derived history charge $K_\mu+E_{\text{wake}}$; the realized-trajectory quantity $K_\mu+U$ is only a diagnostic identity. If a generating action and controlled coarse-graining are derived, the history charge may reduce to a canonical $H_\text{eff}=\sum \mathbf P^2/(2M)+U_\text{eff}$ for effective assemblies, with no separate substrate field-energy ontology.

Candidate energy accounting is assigned to architrino motion, received causal-wake interactions, and retained history-boundary terms. The action-derived conserved charge would be $K_{\mu}(T)+E_{\text{wake}}(T)$; the work-integral reconstruction $K_{\mu}(T)+U(T)$ is constant only by construction along realized trajectories after the same boundary convention and acceleration law have been declared.

---

### Symmetry, Conservation, and Lyapunov Functionals

#### Introduction

The Master Equation is a state-dependent delay system: acceleration at time $T$ depends on the path-history segment over $[T-h,T]$. In this setting, conservation laws are not functions of the instantaneous state $(\mathbf X,\mathbf V)$ alone. Instead, they are **functionals on path history** that track "in-flight" wake contributions.

The comparison to delay-equation theory should therefore be read literally but narrowly. A finite-propagation two-body law is not an ordinary present-state ODE: a valid update needs a retained history segment, the active causal-root ledger, and the same receiver/transmitter branch records used by the acceleration law. In standard terminology, a reduced chart whose delayed dependencies reach only positions and velocities resembles a state-dependent delay differential equation, while a chart that retains delayed accelerations or highest-derivative constraints is closer to a neutral delay differential equation. That classification is only a mathematical comparison; the native burden remains the same-record causal-root, $D_t$, $D_r$, $W^{\mathrm{acc}}$, and wake-history ledger.

This section makes the symmetry group explicit and states the corresponding conserved functionals for isolated systems with $\eta > 0$.

#### Fundamental Symmetry Group

**Definition (Fundamental symmetry group).** The substrate and interaction kernel are invariant under
$$
G_{\text{fund}} = E(3) \times \mathbb{R}_{\text{time}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-0dd5e8e5d11a752f)

where $E(3)=\mathbb{R}^3 \rtimes O(3)$ acts by spatial translations and rotations, and $\mathbb{R}_{\text{time}}$ acts by time translation.

**Theorem (Invariance of the Master Equation).** If $\mathbf X(T)$ is a solution, then:

1. **Time translation:** $\mathbf Y(T)=\mathbf X(T+T_{\mathrm{shift}})$ is a solution for any $T_{\mathrm{shift}} \in \mathbb{R}$.
2. **Spatial isometry:** $\mathbf Y(T)=R\mathbf X(T)+\mathbf b$ is a solution for any $R\in O(3)$ and $\mathbf b\in\mathbb{R}^3$.

*Proof sketch.* The causal constraint depends only on Euclidean distances and time differences. Both are invariant under $G_{\text{fund}}$. The line-of-action vector $\hat{\mathbf{r}}_{ij}$ transforms covariantly under rotations, so the per-hit acceleration retains the same form.

This symmetry statement applies to the background, the interaction kernel, and the transformed full histories. It does not license arbitrary architrino flips or permutations after provenance has been assigned. Let $H_i^T$ denote the path-history/provenance record of architrino $i$ up to time $T$. A label permutation $P$ is an exact symmetry only on the restricted histories for which
$$
H_{P(i)}^T
=
P(H_i^T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-40278c47924a9c80)

for every $i$, with the same transformation also preserving all causal-root relations $\mathcal{C}_{ij}(T_r)$. For generic states this condition fails, so effective indistinguishability must be treated as coarse-grained observer bookkeeping rather than substrate identity.

#### Generalized Momentum and Angular Momentum

The delayed theory separates ordinary mechanical motion from the causal-wake history that is still in flight. For an action-derived delayed model with translation and rotation symmetry, the full Noether charges are history functionals: the particle-only quantities need not be conserved by themselves, but the particle-plus-wake totals are. In regularized or numerical variants, the same expressions should be treated as conserved diagnostics only when the chosen regularization preserves those symmetries.

**Definition (Mechanical momentum).**
$$
\mathbf{P}_{\text{mech}}(T) = \sum_i \mu_{\text{arch}} \mathbf V_i(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-fd6a611390bec855)

This is the mechanical momentum of the optional quadratic kinetic proxy. On a general primitive kinetic-scalar chart, each $\mu_{\text{arch}}\mathbf V_i$ is replaced by the declared conjugate momentum $\mathbf p_i=P(\|\mathbf V_i\|)\hat{\mathbf V}_i$, with $P'(s)=K'(s)/s$ as specified in [Energy](energy.md#kinetic-energy-and-momentum-of-a-single-architrino). Energy also owns the near-zero assumptions and the kinetic-Lagrangian reconstruction for a general $K$. The action-derived charges displayed here use the quadratic bookkeeping proxy; a general kinetic chart requires that reconstructed kinetic Lagrangian and a complete revariation of the delayed action. Neither construction assigns primitive mass to an architrino, and no general conservation claim follows by substitution alone.

Because the accelerations are delayed, $d\mathbf{P}_{\text{mech}}/dT$ is generally nonzero.

**Definition (Wake momentum functional).** For an isolated system, define
$$
\mathbf{P}_{\text{wake}}(T) = \mathbf{P}_{\text{wake}}(T_\ast) - \int_{T_\ast}^{T} \sum_i \mu_{\text{arch}}\mathbf A_i(T')\,dT'
$$

[View →](../../../../equation-mapping.html#corpus-equation-92e4ca1e090913fd)

where $\mathbf A_i$ is supplied by the Master Equation and $\mu_{\text{arch}}$ belongs only to the quadratic momentum proxy.

**Validation condition (total momentum).**
$$
\mathbf{P}_{\text{tot}}(T) \equiv \mathbf{P}_{\text{mech}}(T) + \mathbf{P}_{\text{wake}}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-f9ded81301c3aab8)

is constant in time for isolated solutions of the symmetry-preserving nonlocal action. With the integral definition above, constancy along one realized trajectory is true by construction; independent conservation evidence requires $\mathbf P_{\text{wake}}$ to be derived as the spatial-translation boundary charge of that same action. For working regularized models it remains a validation condition.

**Definition (Mechanical angular momentum).**
$$
\mathbf{L}_{\text{mech}}(T) = \sum_i \mathbf X_i(T) \times \mu_{\text{arch}} \mathbf V_i(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-7447bf33b2bd3cef)

**Definition (Wake angular momentum functional).**
$$
\mathbf{L}_{\text{wake}}(T) = \mathbf{L}_{\text{wake}}(T_\ast) - \int_{T_\ast}^{T} \sum_i \mathbf X_i(T')\times \mu_{\text{arch}}\mathbf A_i(T')\,dT'
$$

[View →](../../../../equation-mapping.html#corpus-equation-fcee7e82042c41df)

**Conservation target (total angular momentum).**
$$
\mathbf{L}_{\text{tot}}(T) \equiv \mathbf{L}_{\text{mech}}(T) + \mathbf{L}_{\text{wake}}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-7bd7f724990f8ce8)

is the angular-momentum decomposition associated with rotational invariance of the nonlocal causal action. For isolated solutions of the symmetry-preserving action model it is conserved. For working regularized models, conservation of $\mathbf{L}_{\text{tot}}$ is a validation condition rather than an automatic consequence.

**Remark.** These definitions mirror the energy decomposition used earlier: the apparent "missing" momentum and angular momentum are assigned to in-flight causal-wake geometry. The total quantities are therefore functionals of the path history, not functions of the instantaneous particle state alone.

#### Energy Functional and No-Runaway Criterion

If a time-translation-invariant action generates the equation and its boundary charge is retained, the associated conserved history functional has the form
$$
E_{\text{tot}}(T) = K_{\mu}(T) + E_{\text{wake}}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-6e4c87345302dc6a)

where $K_{\mu}$ is the quadratic kinetic bookkeeping proxy and $E_{\text{wake}}$ denotes the exact nonlocal interaction charge. In direct trajectory evaluation, $U$ may be used as a compatible reconstruction up to a constant offset when it is derived from the same action-level acceleration law and boundary convention.

This statement would be exact for a valid action-based delayed theory. The displayed scalar action is not yet such a theory because its variation does not reproduce the canonical Master Equation on generic branches. For an auxiliary regularized model, the expression is a history-aware bookkeeping candidate unless its own generating action and boundary charge are supplied; even then, a separate recovery argument is required before the charge can be attributed to the Master Equation.

There is an important independence limit. If $E_{\text{wake}}$ or $U$ is defined only by integrating the same realized acceleration power $-\sum_i\mu_{\text{arch}}\mathbf A_i\cdot\mathbf V_i$, then constancy of $K_\mu+E_{\text{wake}}$ is true by construction. That reconstruction cannot independently detect a persistent same-sign tangential acceleration: it merely books the kinetic change into the opposite wake entry. An independent no-runaway or circular-closure test therefore needs the action-derived time-translation boundary charge, or another separately derived finite-window wake account, rather than the work integral alone.

**Lemma (Bounded work rate under regularization).** If $\eta>0$ and the mollified kernel bounds the total acceleration by $A_{\max}(\eta)$ on the declared finite branch set, then
$$
\bigg|\frac{dK_{\mu}}{dT}\bigg| \le \sum_i \mu_{\text{arch}}\|\mathbf A_i\|\,\|\mathbf V_i\|
\le N\,\mu_{\text{arch}}A_{\max}(\eta)\,V_{\max}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-43a9adac0a00528d)

**Theorem target (No-runaway criterion).** For an isolated system with fixed $\eta>0$, suppose a generating action supplies a conserved charge $E_{\mathrm{tot}}=K_\mu+E_{\mathrm{wake}}$ and $E_{\mathrm{wake}}$ is bounded below on the admissible history class. Then $K_\mu\le E_{\mathrm{tot}}-\inf E_{\mathrm{wake}}$, so the quadratic kinetic proxy remains bounded wherever the solution exists. This conclusion cannot be obtained independently from $U$ when $U$ is defined by integrating the same realized power, because $K_\mu+U$ is constant by definition.

The target excludes runaway only after both the independent conserved charge and its lower bound are proved. A finite separation floor may help bound a local kernel, but it does not by itself prove a lower bound for the complete nonlocal boundary charge.

#### Simulation Diagnostics (Symmetry and Conservation)

In addition to the convergence checks in [Numerical Implementation Notes](#numerical-implementation-notes), track these candidate functionals in any isolated run:

- **Total-energy diagnostic**: monitor $H_{\text{tot}}(T)=K_{\mu}(T)+E_{\text{wake}}(T)$ when an independently derived wake charge is available. A declared reconstruction $K_\mu+U$ checks arithmetic consistency but not conservation independently.
- **Total-momentum target**: monitor $\|\mathbf P_{\text{tot}}(T)-\mathbf P_{\text{tot}}(T_{\mathrm{init}})\|$ only after the wake term and boundary convention are declared.
- **Total-angular-momentum target**: monitor the analogous history-inclusive residual; in planar runs, monitor axis drift only when $\mathbf L_{\text{tot}}\ne\mathbf0$.
- **Binary symmetry defect** (for symmetric initial data):
$$
\Delta_{\text{sym}}(T)=\|\mathbf X_1(T)+\mathbf X_2(T)\|
$$

[View →](../../../../equation-mapping.html#corpus-equation-8f14a30e289f615b)

A secular drift indicates numerical asymmetry or a symmetry-breaking perturbation.

These diagnostics operationalize the symmetry constraints and provide early warning of numerical artifacts or model inconsistencies.

#### Closure Interface: Coarse-Graining Gate to Effective Quantum Envelope

For integration with the quantum recovery program, the Master Equation provides the microscopic criterion:
$$
\frac{d^2\mathbf X_i}{dT_r^2}=\text{delayed causal-hit sum over }\mathcal{C}_{ij}(T_r)
$$

[View →](../../../../equation-mapping.html#corpus-equation-43f75583f580d9cf)

The required next reduction is a controlled map to mesoscopic density dynamics:
$$
f(T,\mathbf X,\mathbf V)
\Longrightarrow
(\rho,\mathbf{u},S)
\Longrightarrow
\psi=\sqrt{\rho}\,e^{iS/\hbar_{\mathrm{eff}}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4846742902c81c7b)

Closure condition for this interface:
- the same coarse-graining window that preserves validated dynamical invariants must recover the effective Schrödinger limit in the non-relativistic, weak-field, fixed-particle-number regime;
- residual non-Markovian terms must be explicitly retained as correction operators, not absorbed into uncontrolled fitting.

**Return-map symplectic residual for an action-derived branch.** When a replayable branch chart admits an action-derived reduced Hamiltonian description, the section return map must preserve the reduced symplectic structure. Let $z=(Q^a,\Pi_a)$ be local reduced coordinates after the retained root constraints and section condition have been solved, let
$$
\mathcal{P}_{\mathcal{S}}:z_n\mapsto z_{n+1},
\qquad
M_{\mathcal{S}}=D\mathcal{P}_{\mathcal{S}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-01e9e734e2bb48b2)

and let $\Omega_{\mathcal{S}}$ be the pulled-back symplectic matrix on the reduced section. Define
$$
\mathcal{R}_{\Omega}
\equiv
\left\|
M_{\mathcal{S}}^{T}\Omega_{\mathcal{S}}M_{\mathcal{S}}
-
\Omega_{\mathcal{S}}
\right\|,
\qquad
\mathcal{R}_{\mathrm{vol}}
\equiv
\left|\det M_{\mathcal{S}}-1\right|
$$

[View →](../../../../equation-mapping.html#corpus-equation-ef487038526ffcc4)

For an exact finite-dimensional Hamiltonian reduction, $\mathcal{R}_{\Omega}=0$ and therefore $\mathcal{R}_{\mathrm{vol}}=0$. For the delayed Master EOM these are not automatic consequences of a small orbit residual: they are closure diagnostics for the claim that the retained branch chart has captured the missing path-history degrees of freedom well enough to behave like a canonical return map. A nonzero $\mathcal{R}_{\Omega}$ means at least one of the following remains unresolved: omitted causal-root records, window-boundary wake flux, an action-level residual, or a reduction that is not actually Hamiltonian. Thus a local master-equation closure claim still uses $\mathfrak{B}(\Gamma,\mathcal{S};h,\eta,\epsilon_c)$ as defined above, while the stronger Hamiltonian claim must additionally report $\mathcal{R}_{\Omega}\le\epsilon_{\Omega}$.

**Standard charged-particle comparison target.** In ordinary electromagnetic mechanics, a charged particle can be described by
$$
L_{\mathrm{EM}}
=
\frac{1}{2}m\,\gamma_{ij}^{\mathrm{eff}}
\frac{dx_{\mathrm{eff}}^i}{dt_{\mathrm{eff}}}
\frac{dx_{\mathrm{eff}}^j}{dt_{\mathrm{eff}}}
-e\phi_{\mathrm{eff}}(x_{\mathrm{eff}}^i,t_{\mathrm{eff}})
+e\,\frac{dx_{\mathrm{eff}}^i}{dt_{\mathrm{eff}}}A_i^{\mathrm{eff}}(x_{\mathrm{eff}}^i,t_{\mathrm{eff}}),
\qquad
p_{i,\mathrm{can,eff}}
=
m\gamma_{ij}^{\mathrm{eff}}\frac{dx_{\mathrm{eff}}^j}{dt_{\mathrm{eff}}}+eA_i^{\mathrm{eff}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-992724fa24beb261)

The velocity-coupled one-form shifts canonical momentum and yields the effective Lorentz-force law. Under
$$
\phi_{\mathrm{eff}}\mapsto\phi_{\mathrm{eff}}-\partial_{t_{\mathrm{eff}}}\chi,
\qquad
A_i^{\mathrm{eff}}\mapsto A_i^{\mathrm{eff}}+\partial_{x_{\mathrm{eff}}^i}\chi
$$

[View →](../../../../equation-mapping.html#corpus-equation-0b37b69f05a1c86e)

the Lagrangian changes only by $e\,d\chi/dt_{\mathrm{eff}}$, so the effective equations are unchanged. In $\mathbb{A}\mathbb{A}\mathbb{A}$ this is a comparison structure, not substrate ontology: the primitive kernel still contains only radial causal hits. The corresponding closure target is to extract an assembly-level effective one-form
$$
\mathcal{A}_{\mathrm{eff}}
=
A_a^{\mathrm{eff}}(Q,t_{\mathrm{eff}})\,dQ^a-\phi_{\mathrm{eff}}(Q,t_{\mathrm{eff}})\,dt_{\mathrm{eff}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-71f7095a28149cb9)

from coarse-grained causal-root geometry, then show that the observer-level residual
$$
\mathcal{R}_{\mathrm{EM}}(W)
=
\int_W
\left\|
\mu_A a_{A,\mathrm{eff}}^i(t_{\mathrm{eff}})
-
e_A\left(
E_{\mathrm{eff}}^i(x_{A,\mathrm{eff}}^i,t_{\mathrm{eff}})
+
\epsilon^i{}_{jk}V_{A,\mathrm{eff}}^j(t_{\mathrm{eff}})B_{\mathrm{eff}}^k(x_{A,\mathrm{eff}}^i,t_{\mathrm{eff}})
\right)
\right\|dt_{\mathrm{eff}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-c39fcffaa291e22b)

vanishes in the stated approximation while the underlying branch ledger remains a sum of line-of-action contributions. Failure of this residual is a magnetic-emergence failure, not evidence for inserting an intrinsic cross-product term into the Master EOM.

**Constrained branch-multiplier formulation.** A constrained action is an active evidence record only if its branch kernel carries transmitter-side acceleration weight. On a fixed retained branch chart, the causal roots may still be represented as constrained variables rather than solved away immediately. Let $T_{t,ij,\ell}(T)$ be the emission time assigned to retained record $\ell$ and define
$$
G_{ij,\ell}(T)
\equiv
r_{ij,\ell}(T)-c_f\big(T-T_{t,ij,\ell}(T)\big),
\qquad
r_{ij,\ell}(T)
=
\left\|
\mathbf X_i(T)-\mathbf X_j(T_{t,ij,\ell}(T))
\right\|
$$

[View →](../../../../equation-mapping.html#corpus-equation-ff08ef4ba61b108d)

The transmitter-side target uses
$$
\mathcal{K}_{ij,\ell}^{\mathrm{rec},\eta}(T)
\equiv
\frac{w_{ij,\ell}^{(\eta)}(T)\,W_{ij,\ell}^{\mathrm{acc}}(T)}
{r_{ij,\ell}(T)},
\qquad
W_{ij,\ell}^{\mathrm{acc}}(T)
=
\frac{c_f}{|D_{t,ij,\ell}(T)|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-9237adce6961b195)

where $D_t=c_f-\hat{\mathbf r}\cdot\mathbf V_j(T_t)$. The receiver-side quantity $D_r=c_f-\hat{\mathbf r}\cdot\mathbf V_i(T)$ remains in signed root playback, not in this action-kernel target. A branch-reduced constrained scaffold on a window $W$ must therefore be recomputed in the form
$$
S_{\mathfrak{B}}^{(\eta)}
=
\int_W
\left[
\sum_i\frac{1}{2}\mu_{\text{arch}}\|\mathbf V_i(T)\|^2
-
\sum_{(i,j,\ell)\in\mathcal{R}^{\mathrm{act}}}
\tilde\alpha_{ij}
\mathcal{K}_{ij,\ell}^{\mathrm{rec},\eta}(T)
+
\sum_{(i,j,\ell)\in\mathcal{R}^{\mathrm{act}}}
\lambda_{ij,\ell}(T)G_{ij,\ell}(T)
\right]dT
$$

[View →](../../../../equation-mapping.html#corpus-equation-66e5b9df2fda295e)

where $\tilde\alpha_{ij}$ carries the coupling and polarity convention, $w_{ij,\ell}^{(\eta)}$ carries the retained mollified branch and cutoff convention, and $\lambda_{ij,\ell}$ is a Lagrange multiplier for the causal-root constraint. Variation with respect to $\lambda_{ij,\ell}$ enforces $G_{ij,\ell}=0$. Variation with respect to the root variable gives the branch-record equation
$$
0
=
\partial_{T_{t,ij,\ell}}
\left[
-
\tilde\alpha_{ij}
\mathcal{K}_{ij,\ell}^{\mathrm{rec},\eta}
+
\lambda_{ij,\ell}G_{ij,\ell}
\right]
$$

[View →](../../../../equation-mapping.html#corpus-equation-a9afcdaaaa62df44)

provided the record has no explicit $dT_{t,ij,\ell}/dT$ dependence after the chosen reduction. Variation with respect to the receiver position exposes the constraint contribution
$$
\delta_{\mathbf X_i}
\int_W\lambda_{ij,\ell}G_{ij,\ell}\,dT
=
\int_W
\lambda_{ij,\ell}(T)\,
\hat{\mathbf r}_{ij,\ell}(T)\cdot\delta\mathbf X_i(T)\,dT
$$

[View →](../../../../equation-mapping.html#corpus-equation-3c0ff3816b3ca015)

Thus the multiplier term is not a new substrate acceleration. It is the finite-dimensional record of the work required to keep the retained branch record on the causal-root surface while the surrounding path history is varied. The unconstrained branch action is recovered only when these multiplier contributions are either solved into the same invariant action-level counterterm used above, converted into legitimate boundary wake-history terms, or shown to vanish in the branch-summed residual:
$$
\mathcal{R}_{\lambda,i}(W)
\equiv
\int_W
\left\|
\sum_{\ell:\,o_\ell=i}
\lambda_\ell(T)\hat{\mathbf r}_\ell(T)
-
\sum_j\kappa\,\sigma_{ij}|q_iq_j|
\mathbf{C}_{ij}^{(\eta)}(T)
\right\|dT
\longrightarrow0
$$

[View →](../../../../equation-mapping.html#corpus-equation-476c1f32e3d8c447)

Here $o_\ell$ denotes the receiver index of branch record $\ell$. This is the delayed-action analogue of ordinary holonomic constraint handling: one may solve constraints into generalized coordinates, or retain them with multipliers, but the multiplier ledger must not be hidden inside a claimed exact acceleration law.

**Noether history-functional balance target.** Let $S_{\mathfrak{B}}^{(\eta)}$ be a symmetry-preserving regularized action on a retained branch chart, and let a one-parameter transformation have infinitesimal generator $\boldsymbol{\xi}_i(T)$ on each worldline. If the action changes only by endpoint terms,
$$
\delta_{\xi}S_{\mathfrak{B}}^{(\eta)}
=
\left[
B_{\xi}^{(\eta)}(T)
\right]_{T_a}^{T_b}
$$

[View →](../../../../equation-mapping.html#corpus-equation-c27b169c168184bc)

after the retained causal-root constraints, endpoint convention, and excluded self-coincidence convention are applied, then the corresponding history charge at a cut $T_\ast$ has the form
$$
Q_{\xi}^{(\eta)}(T_\ast)
=
\sum_i
\mu_{\text{arch}}\mathbf V_i(T_\ast)\cdot\boldsymbol{\xi}_i(T_\ast)
+
Q_{\xi,\mathrm{wake}}^{(\eta)}(T_\ast)
-
B_{\xi}^{(\eta)}(T_\ast)
$$

[View →](../../../../equation-mapping.html#corpus-equation-0153fbafc16b3371)

Its finite-window balance is
$$
\frac{dQ_{\xi}^{(\eta)}}{dT}
=
\sum_i
\mu_{\text{arch}}\boldsymbol{\xi}_i(T)\cdot
\mathbf{R}_{A,i}^{(\eta)}(T)
+
\mathcal{B}_{\xi}^{(\eta)}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-ff4727403c877a68)

where $\mathbf{R}_{A,i}^{(\eta)}$ is the acceleration residual of the same action and $\mathcal{B}_{\xi}^{(\eta)}$ collects leakage through finite memory endpoints, period cuts, omitted branch records, and non-characteristic tail endpoints. Exact conservation follows only when both terms vanish. Time translation, spatial translation, and rotation are the special cases that produce energy, momentum, and angular momentum above. This is the delayed version of the standard symmetry-to-conservation statement, with the crucial difference that the conserved object is a particle-plus-wake history functional rather than an equal-time particle function.

## References

- William Rowan Hamilton, “On a General Method in Dynamics,” *Philosophical Transactions of the Royal Society of London* 124 (1834): 247–308, [doi:10.1098/rstl.1834.0017](https://doi.org/10.1098/rstl.1834.0017).
- Emmy Noether, “Invariante Variationsprobleme,” *Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257, [original publication](https://eudml.org/doc/59024).
- Hans-Otto Walther, “The solution manifold and $C^1$-smoothness for differential equations with state-dependent delay,” *Journal of Differential Equations* 195 (2003): 46–65, [doi:10.1016/j.jde.2003.07.001](https://doi.org/10.1016/j.jde.2003.07.001).
