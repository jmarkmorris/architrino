# Dynamics

## Master Equation

This chapter answers the first dynamics question: given [architrinos](../../../../markdown/aaa/foundations/architrino.md)—primitive pointlike entities carrying polarity—moving in [absolute time](../../../../markdown/aaa/foundations/absolute-time.md) through the [Euclidean void](../../../../markdown/aaa/foundations/euclidean-void.md), what exactly makes one of them accelerate? The answer is the delayed, receiver-local law used throughout the dynamics branch. It defines what counts as a causal hit, how path history selects the active emission events, and how those hits sum into the acceleration of the receiver.

The [Architrino](../../../../markdown/aaa/foundations/architrino.md) chapter supplies the complete primitive-entity ontology; this chapter begins where ontology becomes motion. A causal wake is not a vague field surrounding a transmitter; it is the expanding path-history record emitted by an architrino. A causal hit occurs when one such wake intersects a receiver event. At that intersection, the receiver samples a line-of-action acceleration contribution whose magnitude is set by the density of emitted causal surfaces at the receiver event.

The chapter is long because it plays several roles at once: foundational law, theorem spine, analytic benchmark source, and numerical reference. The opening establishes the causal geometry and canonical equation. Later sections develop the delay differential equation form, self-hit structure, analytic regimes, and the energy-symmetry-conservation interface needed by binaries, Noether braids, effective geometry, and quantum closure.

### Foundations and Causal Geometry

#### Purpose and Scope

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

#### Overview and Key Principle

##### The Central Idea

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

##### Abstract Form

**Postulated substrate law.** The Master Equation of Motion at abstract level is:

$$
\boxed{
\frac{d^2 \mathbf X_r}{dT_r^2}
=
\sum_{t\ne r}\mathbf A_{r\leftarrow t}(\text{causal history})
+\mathbf A_{r\leftarrow r}(\text{self-hit})
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-75a00188d24fee33)

where:

- $\mathbf A_{r\leftarrow t}(\text{causal history})$: sum of all per-hit accelerations from transmitter $t\ne r$ arriving at receiver $r$ at $T_r$
- $\mathbf A_{r\leftarrow r}(\text{self-hit})$: sum of all self-hit acceleration contributions when the same architrino occupies both causal roles

(The per-hit acceleration $\mathbf A_{r\leftarrow t}(T_r;T_t)$ is defined below in canonical form. The substrate law is acceleration-first; $\mu_{\text{arch}}$ appears later only as an optional coefficient in kinetic and action bookkeeping.)

**Key insight:** Both terms have the same functional form: a radial inverse-square law weighted by the transmitter-side density of emitted causal surfaces. They differ only in whether transmitter and receiver are the same persistent architrino. The transmitter-side factor sets both root legality and transmitter-emission density. The receiver-side factor controls how a root is replayed as reception time advances; it does not multiply the instantaneous acceleration.

##### Path-History Sum and Integral Representation

The Master EOM is most naturally understood as a **path-history branch sum**: all of the physical content resides in the retained paths of the transmitters, and the causal constraint selects the emission events whose wakes reach the receiver event.

In integral form, the same branch-sum law can be written as

$$
\frac{d^2 \mathbf X_r}{dT_r^2}
= \sum_t \kappa\,\sigma_{tr}\,|q_tq_r|
\int_{-\infty}^{T_r}\mathrm dT_t\;
\frac{\hat{\mathbf r}_t(T_r;T_t)}{r_t^2(T_r;T_t)}
c_f\,\delta\!\Big(g_{r\leftarrow t}(T_r;T_t)\Big)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-af53a2180046cc0a)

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

[View →](../../../../../equation-mapping.html#corpus-equation-305293da3aebce0b)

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

[View →](../../../../../equation-mapping.html#corpus-equation-0595b52cd764e9d3)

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

[View →](../../../../../equation-mapping.html#corpus-equation-7a571cb8d4cf8ebc)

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

[View →](../../../../../equation-mapping.html#corpus-equation-3a792928c9153685)

Failure of the chosen positive floor means that this chart's certified bound no longer applies. A root with nonzero transmitter derivative can remain simple and admit another justified regular chart. A zero derivative is a distinct singular event requiring the applicable fold or higher-singularity treatment. In special geometries the floor can be computed rather than declared; the principal circular partner branch derives $\kappa_{\mathrm{hit}}^{\mathrm{bin}}=c_f(1+\beta_f\sin(\phi/2)) > c_f$ in [Binary Dynamics](../../../../markdown/aaa/dynamics/binary-dynamics.md#principal-partner-root-certificate), where Binary Dynamics uses $\phi/2=\xi$ for the circular delay angle used below.

##### Autonomous Emission-Labeled Wake Transport

The regular-domain causal-wake geometry has a self-contained present-time state realization. For each transmitter $t$ and emission time $T_e\le T$, retain one emitted surface label
$$
\mathsf w_{t,e}(T)
=
\left(
t,T_e,\mathbf C_{t,e},R_{t,e}(T),c_fq_t\,dT_e
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-482745af2025f5d4)

with emission boundary data
$$
\mathbf C_{t,e}(T_e)=\mathbf X_t(T_e),
\qquad
R_{t,e}(T_e)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6f2ab64749f3bcda)

and free absolute-time update
$$
\frac{d\mathbf C_{t,e}}{dT}=\mathbf0,
\qquad
\frac{dR_{t,e}}{dT}=c_f,
\qquad
\frac{d(c_fq_t\,dT_e)}{dT}=0.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e110a2303b56c12a)

Each instant of emission creates a labeled expanding sphere centered at the transmitter's emission site. Its center remains fixed in the Euclidean void while its radius grows by $c_f$ times its age. This autonomous kinematic state reads neither the later transmitter path nor a future receiver path.

The surface measure is conserved during free propagation. With the conventional static-transmitter normalization absorbed into the emission measure, its uniform area density is
$$
\varrho_{t,e}^{\mathrm{surf}}(T)
=
\frac{c_fq_t\,dT_e}{4\pi R_{t,e}^2(T)}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e9dd8680264972d5)

The inverse-square factor is the dilution of a fixed signed emission measure over an expanding spherical area. When a labeled surface portion leaves a finite spatial window, its kinematic boundary record preserves that outgoing portion. This geometric export alone specifies no energy or momentum flux.

For a direction $\boldsymbol\omega\in S^2$, a point on the emitted surface is
$$
\mathbf Y_{t,e}(T,\boldsymbol\omega)
=
\mathbf C_{t,e}
+
c_f(T-T_e)\boldsymbol\omega.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c9cd01bbbbc0f9df)

Consequently every surface element has absolute speed $c_f$, and a receiver at $\mathbf X_r(T_r)$ intersects the surface only when
$$
\left\|
\mathbf X_r(T_r)-\mathbf C_{t,e}
\right\|
=
c_f(T_r-T_e).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7f9d661e443bfd5a)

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

[View →](../../../../../equation-mapping.html#corpus-equation-78c541d435a0c862)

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

[View →](../../../../../equation-mapping.html#corpus-equation-bfc3be319e4c9962)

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

[View →](../../../../../equation-mapping.html#corpus-equation-ea30f41aee8f06e5)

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

[View →](../../../../../equation-mapping.html#corpus-equation-59ab4cff34d44a58)

Constant emission time is pushed through the moving transmitter's sequence of sphere centers. Where successive spheres bunch together, the receiver encounters a larger surface density. That geometric conversion produces the canonical acceleration weight $c_f/|D_t|$; receiver velocity is unnecessary because reception time was held fixed during the collapse.

The same geometry distinguishes two ways of interpreting an inertially extrapolated direction. A direction aimed at
$$
\mathbf X_t(T_e)+\mathbf V_t(T_e)(T_r-T_e)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2513ee184a5d4797)

generally differs from the normal to the emitted surface. Moving the surface center to that extrapolated point would give surface-element velocity
$$
\mathbf V_t(T_e)+c_f\boldsymbol\omega,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2a51cd4638a4142e)

whose magnitude is not generally $c_f$. It would define a different propagation law and a different causal support. For a smoothly accelerated transmitter, fixed-reception collapse of that moving-center family has denominator
$$
c_f
-
(T_r-T_e)
\mathbf A_t(T_e)\cdot
\hat{\mathbf r}_{\mathrm{ext}},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d19cae1158dad716)

not the canonical transmitter-velocity denominator.

Changing only the acceleration direction changes the reception law while preserving the original wake arrivals. Moving the center changes the propagation law, the arrival times and their weight.

> Claim grade: derived for the regular-domain state reduction from fixed-speed causal-surface propagation, constant emission measure, and receiver-local surface-normal response; measured for the finite-difference and mollified-quadrature checks performed by the [causal-wake update-law instrument](../../../../../scripts/equation-mapping/derive-causal-wake-update-law.mjs). Falsifier: a fixed-speed independently evolving wake whose local normal is the extrapolated direction would refute the directional conclusion; failure of the quadrature to converge to $c_f/|D_t|$ on a certified simple root would refute the measured weight reduction.

A self-consistent motion of an infinite cubic lattice with alternating polarities shows where the canonical reception law reaches its limit. Members at neighboring sites move in opposite directions along a common axis. They reach wake speed together, while still separated and with finite acceleration along each member's velocity.

The obstruction arises in continuing the motion. Consider any continuation in which every member stays within one third of a lattice spacing of its own site. The combined acceleration from other members stays bounded when summed in the prescribed blocks of eight. At the arrival it still points forward. Continuing with continuous velocity would therefore bring each member into its own arbitrarily young wakes. Their forward acceleration has a divergent time integral, which rules out a continuation with continuous velocity that satisfies the ordinary acceleration equation by integration. The canonical equation supplies no outgoing motion in this class. Changing the response to these self-hits defines a separate variation of the Master Equation. Deriving conserved energy, momentum and angular momentum for wake transport and reception remains a separate question.

##### Caustic Transit and Finite Impulse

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

[View →](../../../../../equation-mapping.html#corpus-equation-368263439ea5b1fc)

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

[View →](../../../../../equation-mapping.html#corpus-equation-dd0b300381789070)

and the Jacobian factor scales as
$$
\left|\partial_{T_t} g(T_r,T_{t,\pm}(T_r))\right|
=
2\sqrt{\alpha\lambda}\sqrt{T_{r,\ast}-T_r}
+
O(T_{r,\ast}-T_r)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-53b644c6a299d5f9)

Thus each branch contribution has at worst the local bound
$$
\left\|
\mathbf A_{ij,\pm}(T_r)
\right\|
\le
\frac{C}{\sqrt{T_{r,\ast}-T_r}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6076a1b1e8af0576)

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

[View →](../../../../../equation-mapping.html#corpus-equation-9ceb7d590bafa754)

The same conclusion holds for a finite-order algebraic caustic $g\sim (T_t-T_{t,\ast})^m-\lambda(T_r-T_{r,\ast})$ with finite $m > 1$: the transmitter-side weight scales like $|T_r-T_{r,\ast}|^{-(m-1)/m}$, whose exponent remains below one, so the branch strength is locally integrable in reception time when separation stays positive. A persistent interval with $D_t=0$, a cusp with no finite-order normal form, or a simultaneous collision-floor failure is not covered by this impulse lemma and must remain in the regularized chart. The regularized prescription is therefore to integrate the acceleration through a certified ordinary caustic transit and retain the finite $\Delta\mathbf V$; the state is not held exactly on $D_t=0$ as an infinite-acceleration constraint.

The singular set should be routed by stratum, not by the single phrase "small denominator." Let
$$
\Sigma_{ij}
=
\{(T_r,T_t,\lambda): g(T_r,T_t;\lambda)=0,\ \partial_{T_t} g(T_r,T_t;\lambda)=0\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-556dc1a80dd8f272)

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

[View →](../../../../../equation-mapping.html#corpus-equation-bbfe7b5baa03d91b)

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

[View →](../../../../../equation-mapping.html#corpus-equation-4b86652c66695619)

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

[View →](../../../../../equation-mapping.html#corpus-equation-d24e3cf4e2542956)

Since $\partial_{T_t}g_{ij}(T_r;T_t)=D_{t,ij}(T_r;T_t)=c_fJ_{ij}^{t}(T_r;T_t)$, the transmitter-time collapse supplies the transmitter-side weight. The numerator $c_f$ fixes the static-transmitter normalization and may instead be absorbed into $\kappa$ if that convention is stated consistently. Receiver motion remains in the root-playback derivative $D_r/D_t$, but not in the instantaneous acceleration weight.

Numerical implementations discretize this representation by sampling candidate emission times and solving for the active roots. The familiar “sum over spherical wake surfaces” is therefore a numerical realization of the same branch-selection rule, not a separate physical mechanism.

**Simple-root transport lemma.** Let
$$
F_{ij}(T_r,S)=\|\mathbf X_i(T_r)-\mathbf X_j(S)\|-c_f(T_r-S)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-16d7c6cb60da06cd)

Here $S$ is a local placeholder for the branch's emission-time root as reception time varies; it is not a third physical time coordinate. On the physical branch, $S(T_r)=T_t$. Suppose $F_{ij}(T_r,S(T_r))=0$ on an interval where the active root is simple. Then $S(T_r)$ is differentiable and
$$
\frac{dS}{dT_r}
=
\frac{c_f-\hat{\mathbf{r}}_{ij}(T_r;S)\cdot\mathbf V_i(T_r)}
{c_f-\hat{\mathbf{r}}_{ij}(T_r;S)\cdot\mathbf V_j(S)}
=
\frac{1-\hat{\mathbf{r}}_{ij}\cdot\mathbf V_i/c_f}{J^t_{ij}(T_r;S)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2210b5fda86298f6)

Thus a simple causal root moves continuously with receiver time as long as the denominator stays away from zero. Simulations should track this root-transport residual alongside the root residual and the $J$ floor; failure of the transport equation is a branch-chart failure, not an ordinary acceleration fluctuation.

##### Transmitter-Side Roots, Acceleration Weight, and Action Residual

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

[View →](../../../../../equation-mapping.html#corpus-equation-d42a83b347215419)

Only the transmitter velocity projection along $\hat{\mathbf r}_{ij}$ appears in this transversality floor. Tangential transmitter motion still matters through the transmitter path, active root set, separation vector, and inactive-root gaps, but it is not a second instantaneous multiplier.

**Signed root playback.** The receiver velocity controls how the same causal root moves as reception time advances:
$$
\frac{dT_{t,\ell}}{dT_r}
=
\frac{1-\hat{\mathbf r}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_i(T_r)/c_f}
{1-\hat{\mathbf r}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_j(T_{t,\ell})/c_f}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cd7f0580078f72e2)

This ratio is a transport quantity, not an acceleration multiplier. The acceleration weight is
$$
W_{ij}^{\mathrm{acc}}(T_r;T_{t,\ell})
=
\frac{c_f}
{\left|c_f-\hat{\mathbf r}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_j(T_{t,\ell})\right|}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e184c087ad1f1a17)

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

[View →](../../../../../equation-mapping.html#corpus-equation-dd7f386ae1fe4597)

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

[View →](../../../../../equation-mapping.html#corpus-equation-50c56746487803bc)

with the same branch floors and boundary convention used by the branch chart. If this residual is retained rather than cancelled, it must close as a wake-history term in the same energy, momentum, and angular-momentum account. This residual condition does not alter the transmitter-side law. It is a necessary receiver-side test, alongside the transmitter variation, self-history extension, normalization, and boundary conditions developed in [Candidate Nonlocal Lagrangian and Its Variation Obstruction](#candidate-nonlocal-lagrangian-and-its-variation-obstruction) after the same transmitter-side floors, acceleration weights, signed root-playback records, and boundary convention have been declared.

##### Branch-Chart Closure Object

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

[View →](../../../../../equation-mapping.html#corpus-equation-79bfe606baa33963)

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

[View →](../../../../../equation-mapping.html#corpus-equation-111bdb2c7947a5f1)

and the section return is stable, for example
$$
\rho\!\left(M_{\mathcal{S}}\vert_{E_\perp}\right)
\le
1-\lambda_{\mathrm{sec}},
\qquad
\lambda_{\mathrm{sec}}>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6119732fdc47af84)

The branch record identifies active roots, separates inactive roots by positive gaps, and specifies the required history depth. Its section-stability condition is a separate requirement: small transverse return errors must be trapped rather than amplified.

The record $\mathfrak{B}(\Gamma,\mathcal S;h,\eta,\epsilon_c)$ supports reconstruction on a local history neighborhood. Naming roots alone is insufficient: the stated map from retained history and section coordinates to branch data must have a controlled inverse onto its image, with conditioning governed by the root, memory, and section margins. This reconstruction requirement is distinct from any global gluing theorem.

**Local replayability lemma.** If a candidate history supplies $\mathfrak{B}(\Gamma,\mathcal{S};h,\eta,\epsilon_c)$ with positive active-root floors, positive inactive gaps, finite memory, bounded return residual, and stable section monodromy, then the history may support a local Master Equation claim on that section. The lemma does not prove global closure, eliminate all folds, control the $\eta\to0$ limit, or certify unrelated histories. It establishes only that the branch chart is more than a numerical trace: it is a locally replayable causal-root record.

##### State-Dependent Delay Compatibility

A branch-chart closure object must also be compatible with the delayed history space that generates the active roots. Fix a retained history tube
$$
\mathcal{U}_{\mathfrak{B}}
\subset
C^1\!\left([-h,0],(\mathbb{R}^3)^N\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-35bf8fa182646e31)

around the returned history segment. For each active branch record $\ell$, write its emission offset as $\theta_\ell(\phi)\in[-h,0)$ for a history $\phi\in\mathcal{U}_{\mathfrak{B}}$, and define
$$
F_\ell(\phi,\theta)
=
\left\|
\phi_i(0)-\phi_j(\theta)
\right\|
-c_f(0-\theta)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8afd9ee7338379b2)

The branch chart is history-compatible on $\mathcal{U}_{\mathfrak{B}}$ only if
$$
F_\ell(\phi,\theta_\ell(\phi))=0,
\qquad
\left|\partial_\theta F_\ell(\phi,\theta_\ell(\phi))\right|
\ge c_f\nu_J>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e439e87c3594cee5)

and if every inactive complement remains separated by the declared positive gap. Under these conditions the implicit-function theorem gives $C^1$ dependence of $\theta_\ell$ on the retained history, so the branch acceleration, root-transport residual, transmitter-side acceleration-weight record, and wake-history Noether increments are functionals on one local history chart rather than pointwise records that only happen to close at one evaluation time. This is the reconstruction-regularity content of the branch chart: the root reconstruction has an inverse bound controlled by the transversality floor, schematically $\|D\theta_\ell\|\lesssim (c_f\nu_J)^{-1}$ times the history-evaluation norm, until a fold or chart boundary is reached.

This compatibility condition is a theorem-target requirement, not a new acceleration law. It says that an accepted branch chart must define a locally replayable delayed functional system: nearby retained histories must keep the same root identities, positive transmitter-side Jacobian floor, bounded transmitter-side acceleration-weight record, inactive gaps, and finite memory depth until a declared fold, branch transition, or chart boundary is reached.

##### Local-To-Global Branch-Chart Gluing Target

Local branch records must agree wherever their history neighborhoods overlap before they can describe one global history. For an open history or parameter neighborhood $U$, define the candidate set of records
$$
\mathcal{F}_{\mathrm{root}}(U)
=
\{\text{admissible branch charts on }U\text{ with the declared regularization data}\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e220dba094df61be)

A record on $U$ restricts to $V\subset U$ by restricting its active roots, inactive gaps, memory data, and endpoint convention. Restriction to $U$ is the identity, and successive restrictions to smaller neighborhoods agree with direct restriction. The implicit-function theorem supplies local root dependence while the roots remain simple; it does not by itself prove existence of a global record.

The gluing target is concrete: records on $U_\alpha$ and $U_\beta$ must agree on their overlap, including branch labels, signed roots, boundaries, and wake-history charges. If labels differ, explicit relabeling maps $p_{\alpha\beta}$ must identify the same records. On a triple overlap, consistency requires $p_{\alpha\gamma}=p_{\beta\gamma}\circ p_{\alpha\beta}$. Failure of this equality prevents those chosen identifications from defining one global record. A sheaf formulation would additionally require local identity and unique gluing; a cohomological obstruction would require specified coefficient or transition structure and an equivalence relation. None of those additional constructions is asserted by this set-valued definition. The present target is agreement and gluing of the actual branch data.

##### Auxiliary Dual-Mollified Regulator for Proof and Computation

The postulated Master Equation is the causal-root law stated in [The Master Equation (Canonical Form)](#the-master-equation-canonical-form). It is defined on admitted positive-separation roots. The finite-regulator family below is not a second Master Equation and does not alter that postulate. It is an auxiliary evaluation route for finite-width causal surfaces, certified fold or caustic neighborhoods, and regulator-convergence tests. Its authority is conditional on recovering the canonical law on a common regular domain.

The memory horizon limits the retained past:
$$
h>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dcbd8ac754c16aa6)

The causal-wake-surface width controls smoothing in the distance gap:
$$
\eta>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ea0b685d8b374df3)

The core scale controls the auxiliary spatial denominator near zero separation:
$$
\epsilon_c>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-effa7b083d300eed)

Define
$$
\mathbf r_{ij}(T_r,T_t)
\equiv
\mathbf X_i(T_r)-\mathbf X_j(T_t),
\qquad
r_{ij}(T_r,T_t)\equiv \|\mathbf r_{ij}(T_r,T_t)\|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-55c1bbf23f546444)

and, away from the zero vector,
$$
\widehat{\mathbf r}_{ij}(T_r,T_t)
\equiv
\frac{\mathbf r_{ij}(T_r,T_t)}{r_{ij}(T_r,T_t)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b77e33b0c3477625)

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

[View →](../../../../../equation-mapping.html#corpus-equation-f3d38778f6559850)

At fixed $\epsilon_c>0$, the softened vector kernel multiplying $\delta_\eta$ has the continuous value $\mathbf 0$ at $\mathbf r_{ij}=\mathbf 0$. This is only a pointwise value of the auxiliary regulator. It does not admit the zero-delay diagonal as an ordinary causal hit, define a coincidence response, establish a null action, or select a post-coincidence continuation.

The sign convention remains
$$
\sigma_{ij}=\mathrm{sign}(q_iq_j)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8c826175966057e0)

This is the convention used in the exact branch law. For equal-magnitude charges
$$
|q_i|=\epsilon
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dfc085e6ddee2fc8)

the factor
$$
|q_iq_j|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-41fbffa3e9379ff3)

reduces to
$$
\epsilon^2
$$

[View →](../../../../../equation-mapping.html#corpus-equation-454720b62ed063d2)

This equation is the reference regulator for certification work on the dual-mollified problem. The causal-surface mollifier
$$
\delta_\eta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-23c6c3ffa2f7dec7)

selects causal surfaces with finite width, while
$$
\epsilon_c
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e14381ea291259b2)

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

[View →](../../../../../equation-mapping.html#corpus-equation-9d56381b92186eaf)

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

[View →](../../../../../equation-mapping.html#corpus-equation-2760b9055d10f80c)

First shrink the artificial wake thickness while the roots remain isolated, then remove the artificial core scale while every separation remains positive. The result must be the canonical causal-root sum. This statement supplies no limit at coincidence.

Branch-resolved formulas are the authoritative law on their admitted regular domain, while the auxiliary integral supplies a controlled route through finite-width or singular-chart calculations. It must not replace the canonical definition or be used to assign a value at a causal fold, caustic transit, coordinate coincidence, or chart boundary without the corresponding convergence and event certificates.

The two regulators quarantine different singular loci. The width $\eta$ regularizes the causal-surface collapse, branch folds, and caustic-transit impulse; the core scale $\epsilon_c$ regularizes the coincidence or diagonal collision locus. A theorem may refine them together for computation, but a claim about removing the regulators must state which of $\eta\to0^+$ and $\epsilon_c\to0^+$ is being taken, and why the other singular locus remains controlled during that limit.

Coordinate coincidence does not prescribe annihilation or a contact interaction. Equality $\mathbf X_i(T)=\mathbf X_j(T)$ on one absolute-time slice is distinct from zero separation between an earlier emission and its receiver event. Positive-delay roots can still have positive separation when the current coordinates agree. Whether a lawful history can reach and continue through that configuration depends on the complete causal-root contributions and an applicable continuation result. Identity, polarity, velocity, and retained wake history remain necessary data; choosing $\eta$ and $\epsilon_c$ does not itself determine a continuation of the Master Equation. Where evolution under the Master Equation is well posed, relabeling identical like-polarity histories preserves the acceleration record, while different histories can produce different later accelerations. If causal separation, root transversality, or convergence fails, the next Master Equation update remains unresolved.

##### Finite-Regulator Pathology Quarantine Theorem Target

The classical point-transceiver pathologies are not closed by the causal-root formula alone. The theorem target is finite-$\eta$, branch-chart local, and conditional on one regularized action and energy convention. Fix a finite architrino set, a finite window $W=[T_a,T_b]$, a memory depth $h < \infty$, a causal-surface width $\eta > 0$, a core scale $\epsilon_c > 0$, and a branch chart
$$
\mathfrak{B}(\Gamma,\mathcal{S};h,\eta,\epsilon_c)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1bb64bcad800fc98)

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

  [View →](../../../../../equation-mapping.html#corpus-equation-70e5563432f1625a)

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

[View →](../../../../../equation-mapping.html#corpus-equation-4210435ee5145eb1)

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

[View →](../../../../../equation-mapping.html#corpus-equation-881fed3da323b266)

where $\Sigma_{\mathrm{transit}}$ denotes a certified finite post-transit history, $\Sigma_{\mathrm{bif}}^{\mathrm{multi}}$ denotes a record-limited family arising from different compatible complete states, and $\Sigma_{\mathrm{sing}}^{\mathrm{fail}}$ lacks an accepted finite continuation. This is a proposed classification for the declared auxiliary model, not a proved partition of the Master Equation dynamics. A unique continuation at fixed regulator values becomes a Master Equation result only after existence and uniqueness in the corresponding zero-width and core-removal limits have been established. In particular, regulator-dependent limits cannot select a physical continuation by convention.

The residuals required by this theorem target are the root residual, root-transport residual, active transmitter-side Jacobian floor, transmitter-side acceleration-weight interval, inactive-gap residual, finite-memory residual, return residual, finite-window energy residual $\mathcal{R}_E$, momentum residual $\mathcal{R}_P$, angular-momentum residual $\mathcal{R}_J$, Euler residual of the same action, endpoint or period-cut leakage, transition-observable residuals across $\eta$ refinement, and the symplectic residual $\mathcal{R}_{\Omega}$ when the branch is represented by a reduced Hamiltonian chart. The theorem is finite-$\eta$ only; any zero-width or infinite-system statement requires the separate convergence boundary stated in the regularization analysis.

---

##### Regularized Action-Energy Diagnostic

For computation with finite causal-wake-surface width $\eta>0$, an energy diagnostic must use the same time-normalized scalar kernel as the nonlocal action. When one wants a quadratic kinetic bookkeeping proxy, use a single universal conversion constant $\mu_{\text{arch}}$ rather than particle-specific substrate masses:
$$
E_{\text{tot}}^{(\eta)}(T_r)
= \sum_i \frac{1}{2} \mu_{\text{arch}} \left\|\mathbf V_i(T_r)\right\|^2
+ E_{\text{wake}}^{(\eta)}(T_r)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d23960f9834532ff)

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

[View →](../../../../../equation-mapping.html#corpus-equation-12f8bf7b83ad6932)

Here $h$ bounds the retained causal memory. For the zero-width diagnostic, integrating the delta function on a simple causal root produces the transmitter-side factor once:
$$
E_{\text{wake}}^{\mathrm{sharp}}(T_r)
=
\frac{1}{2}\sum_{i,j}
\sum_{T_t\in\mathcal C_{ij}(T_r)}
\mu_{\text{arch}}\kappa\,\sigma_{ij}|q_iq_j|
\frac{W_{ij}^{\mathrm{acc}}(T_r;T_t)}{r_{ij}(T_r;T_t)}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4bcbf1dfc357b683)

The ordered sum and factor $1/2$ count each pair once. The positive sign is required by the declared polarity convention: for a static like-polarity pair, outward acceleration must lower a positive interaction charge. An inverse-square expression would mix an acceleration density with an energy kernel, have dimensions of acceleration rather than energy, and insert the root weight before a delta collapse that generates it.

The energy row uses a $1/r$ action kernel. Its delta function supplies the moving-transmitter weight during root evaluation; that weight is not inserted by hand a second time.

This expression remains a diagnostic unless it is derived from the same time-translation-invariant action regularization as the acceleration and boundary charge. If the auxiliary dual-mollified regulator uses a core cutoff $\epsilon_c$, the energy diagnostic must carry the same cutoff convention. The theorem-level nonlocal charge remains an independently derived boundary-functional target, as described in [Action-Level Wake-Energy Functional at a Time Boundary](#action-level-wake-energy-functional-at-a-time-boundary); that subsection supplies a candidate statistic, not a derived charge.

#### Causal Interaction Set (The Geometry of Delay)

##### Definition of Causal Emission Times

For a receiver at position $\mathbf X_i(T_r)$ and a transmitter with worldline $\mathbf X_j(T')$, the **causal emission times** $\mathcal{C}_{ij}(T_r)$ are all past times $T_t<T_r$ such that a causal wake surface emitted by transmitter $j$ at $T_t$ arrives at receiver $i$ at reception time $T_r$.

**Causal constraint:**

$$
\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-40566c3998a7df11)

where $c_f$ is the field speed (set to 1 in natural units).

**Notation:**

$$
\mathcal{C}_{ij}(T_r) = \Big\{ T_t<T_r \;\Big|\; \|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t) \Big\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9be0b9d55788940e)

##### Causal-Time Map and Root Topology

For fixed reception time $T_r$, define the causal-time map

$$
f_{T_r}^{(ij)}(T_t)
\equiv
T_t + \frac{1}{c_f}\,\|\mathbf X_i(T_r)-\mathbf X_j(T_t)\|,
\qquad
F_{T_r}^{(ij)}(T_t)\equiv f_{T_r}^{(ij)}(T_t)-T_r
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dc56c98295267df5)

Then causal emission times are exactly the roots:

$$
T_t\in \mathcal{C}_{ij}(T_r)\quad \Longleftrightarrow\quad F_{T_r}^{(ij)}(T_t)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-21bb33201b0a74f3)

Operationally, this is the branchwise transmitter-to-receiver reading of the dynamics. The transmitter path supplies a path-history map $T_t\mapsto(\mathbf X_t(T_t),\mathbf V_t(T_t))$, while the receiver supplies the event data $(\mathbf X_r(T_r),\mathbf V_r(T_r),T_r)$. Solving $F_{T_r}^{(r\leftarrow t)}(T_t)=0$ selects exactly those transmitter-history points whose causal wake surfaces are received at that event. Each selected root therefore maps one transmitter-history branch into one receiver-local line of action; the delay-map Jacobian below records how the uniform transmitter emission-time measure is mapped into a compressed or dilated received causal wake-surface density. When multiple roots exist, the causal-root ledger is the bookkeeping of these simultaneous transmitter-to-receiver branch matches.

The one-dimensional delay-map Jacobian is

$$
\frac{dF_{T_r}^{(ij)}}{dT_t}
=
1-\frac{\hat{\mathbf{r}}_{ij}(T_r;T_t)\cdot \mathbf V_j(T_t)}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3b1deef7883a2a0c)

On a bounded history interval $I_{T_r}$ (e.g., simulation memory window), define:

- Unsigned retained-root count: $N_{ij}(T_r)\equiv \#(\mathcal{C}_{ij}(T_r)\cap I_{T_r})$,
- Signed Brouwer degree:
  $$
  D_{ij}(T_r)\equiv \deg(F_{T_r}^{(ij)},I_{T_r},0)=\sum_{T_t\in\mathcal{C}_{ij}(T_r)\cap I_{T_r}} \mathrm{sign}\!\left(\frac{dF_{T_r}^{(ij)}}{dT_t}\Big|_{T_t}\right)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-51f0fbdd4e87a082)

##### Delay-Map Theorem Pack (Formalized)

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

[View →](../../../../../equation-mapping.html#corpus-equation-dca4e58866f6fcd4)

so $F_{T_r}^{(ij)}$ is strictly increasing on $I_{T_r}$. Therefore it has at most one root. If additionally $F_{T_r}^{(ij)}(a)<0<F_{T_r}^{(ij)}(b)$, then exactly one root exists and
$$
N_{ij}(T_r)=1,\qquad D_{ij}(T_r)=+1
$$

[View →](../../../../../equation-mapping.html#corpus-equation-05747f79bc1f6d66)

*Proof sketch:* Strict positivity of the Jacobian gives monotonicity, hence injectivity. Existence under endpoint sign change follows by the intermediate value theorem.

This proposition is retained-interval local. It controls roots whose emission times lie inside the declared interval $I_{T_r}$; it does not remove older path-history roots emitted outside $I_{T_r}$, including self-hit candidates from an earlier super-field-speed interval that remain inside a longer memory window. If the model retains such persistent-memory roots, the speed bound must be checked on the enlarged interval that contains their emission times.

**Proposition 3 (Fold criterion and even-jump law).**
In a one-parameter family $F^{(ij)}(T_t;\lambda)$ (with $\lambda$ a control parameter, e.g. receiver time or orbit parameter), interior root-count changes can occur only at singular roots:
$$
F^{(ij)}(T_t;\lambda)=0,\qquad \partial_{T_t}F^{(ij)}(T_t;\lambda)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-88e7364c43151f37)

For generic folds ($\partial_{T_tT_t}F\neq0$, $\partial_\lambda F\neq0$), one root pair is created/annihilated, so
$$
\Delta N_{ij}=\pm2,\qquad \Delta D_{ij}=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cbbbb347b54ded36)

between regular intervals.

*Proof sketch:* Local normal form near a generic fold is equivalent to $u^2\pm\mu=0$, yielding either 0 or 2 simple roots. The two roots carry opposite Jacobian signs, so the degree is unchanged.

This delay-map theorem pack supplies a local root-geometry reference: regular charts with no boundary crossings preserve signed degree. Interior branch creation or annihilation requires a singular root; the ordinary fold law applies only with the stated nonzero second derivative and transverse unfolding. For example, $F(u;\lambda)=u^3-\lambda u$ changes from one to three simple roots across $\lambda=0$, where $F_{uu}=0$. This is a higher degeneracy, not an ordinary fold, although the signed degree remains one.

##### Signed Causal-Root Grading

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

[View →](../../../../../equation-mapping.html#corpus-equation-72f3566651f719fc)

Then
$$
N_{ij}=\dim C_+^{ij}+\dim C_-^{ij},
\qquad
D_{ij}=\dim C_+^{ij}-\dim C_-^{ij}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c515304de375d5a6)

These spaces define a signed grading. At a generic fold, one positive and one negative basis element appear or disappear, preserving $D_{ij}$ while changing $N_{ij}$ by two. This proves the signed-count identity directly. A chain complex would additionally require a specified differential and its compatibility with transitions; no nontrivial differential or homology invariant is defined here.

An admissible retained record therefore reports the signed grading $(C_+^{ij},C_-^{ij})$, not only raw hit counts. The binary and Noether braid ledgers $N_s$ and $M_p$ are admissible topological labels only after their self-hit and partner-hit entries inherit this signed-root grading, together with the phase-return degree data used by the [assembly topological charge](../../../../markdown/aaa/noether-braid/noether-braid-topological-charge.md) and resonance-lock chapters.

**Proposition 4 (forward partner-root starvation under field-speed group motion).** Let a candidate translating branch have constant group velocity $u\hat{\mathbf e}$ on the retained interval, with $u\ge0$ and $\|\hat{\mathbf e}\|=1$. Write two partner constituents as
$$
\mathbf X_i(T_r)=uT_r\,\hat{\mathbf e}+\boldsymbol{\rho}_i(T_r),
\qquad
\mathbf X_j(T_t)=uT_t\,\hat{\mathbf e}+\boldsymbol{\rho}_j(T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2206a9de3966492f)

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

[View →](../../../../../equation-mapping.html#corpus-equation-c027c645fa87d2bc)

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

[View →](../../../../../equation-mapping.html#corpus-equation-ebb39a0314171b1f)

Hence
$$
\left(c_f-u\right)\Delta\ge d_{\min}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-93201c7ee4341273)

If $u\ge c_f$, no such forward partner root exists. If $u<c_f$, any such root has the lower delay bound
$$
\Delta\ge\frac{d_{\min}}{c_f-u}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b948067065fbbbd2)

so the required memory depth diverges as $u\to c_f^-$.

On a declared smooth chasing-root history with $r\sim c_fd_{\min}/(c_f-u)$ and $D_t\sim c_f-u$, the same root's canonical acceleration weight has the conditional companion scaling

$$
\frac{1}{r^2}\frac{c_f}{|D_t|}
\sim
\frac{c_f-u}{c_fd_{\min}^2}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e6202f75e82e7133)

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

[View →](../../../../../equation-mapping.html#corpus-equation-59c6a20d48d728d3)

Retaining the forward root requires $\Delta_{\mathrm{fwd}}<h$. The delay lower bound therefore gives the necessary speed condition
$$
u<u_{\mathrm{crit}}
\equiv
c_f-\frac{d_{\min}}{h}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b3d1eaa2840f3e77)

This speed condition is not sufficient for retention. With $c_f=1$, a stationary pair separated by $(1,3,0)$ has forward projection $d_{\min}=1$ but delay $\sqrt{10}$. For $h=2$, its speed $u=0$ satisfies the bound while the root lies outside memory. Equality with the delay bound requires the special collinear geometry and a sharp longitudinal bound. At or above $u_{\mathrm{crit}}$, a branch that requires the forward root cannot retain that same root within the declared history depth; a different assembly organization must replace it or the branch fails that requirement.

This is not the same event as the interior fold law of Proposition 3. A generic interior fold creates or removes one positive and one negative generator and therefore preserves the signed degree $D_{ij}$. Forward-root starvation is a memory-boundary event: a generator leaves the retained interval $[T_r-h,T_r)$ because its required delay has crossed the available history depth. The finite-window signed degree $D_{ij}^{(h)}$ may therefore change unless a replacement generator enters through the boundary or the branch chart is reorganized by the Noether sea. The retained branch ledger records this as boundary-exit degree bookkeeping, not as a $\Delta N=\pm2,\Delta D=0$ fold.

##### Separator Taxonomy

Three distinct events affect a retained branch description; only some destroy its simple-root continuation. They have different degeneracy conditions, different velocity arguments, and different ledger consequences, and a proof program that keys its arc partition to a single "field-speed separator" will conflate them.

| Event | Condition | Velocity that appears | Root ledger | Branch strength | Certificate route |
| --- | --- | --- | --- | --- | --- |
| **Transmitter-side singular root** | $D_{t,ij}=0$, i.e. $\mathbf V_j(T_t)\cdot\hat{\mathbf r}_{ij}=c_f$ | transmitter, at emission time | at an ordinary fold with transverse unfolding: $\Delta N_{ij}=\pm2$, $\Delta D_{ij}=0$ | the simple-root weight is singular | finite-order caustic normal form; higher degeneracies require their own analysis |
| **Receiver-side stationary playback** | $D_{r,ij}=0$, i.e. $\mathbf V_i(T_r)\cdot\hat{\mathbf r}_{ij}=c_f$ | receiver, at reception time | unchanged while $D_t\ne0$ and no boundary is crossed | acceleration remains finite | playback reverses only if $D_r/D_t$ changes sign; the simple-root chart can continue |
| **Memory-boundary exit** | $T_r-T_{t,\ell}\to h$ | either, through the delay | $\Delta N_{ij}=\pm1$ possible; $D_{ij}^{(h)}$ may change | finite | boundary-exit degree bookkeeping (Proposition 4); *not* a fold |

Two consequences follow immediately.

First, $\|\mathbf V_i(T_r)\|=c_f$ is by itself none of these. It is a receiver-side stationary playback point only for branches whose line of action is aligned with the receiver's motion, and it is a transmitter-side singular root only for the transmitter, at emission time, on the branches it emitted; an ordinary fold also requires the stated genericity conditions. A reduction that identifies the two manufactures a caustic at $\|\mathbf V_i\|=c_f$ that the exact law does not have. Locally affine branch tables are candidate generators; they may not be used to locate separators.

Second, a closed-cycle parity ledger cannot be written over folds alone. On a cycle, $\sum_\Sigma\Delta N_{ij}=0$ and $\sum_\Sigma\Delta D_{ij}=0$ hold only after boundary-exit events are counted in the same sum, and those events carry odd unsigned jumps. Requiring every local jump to be even is a sufficient test only on charts certified free of memory-boundary exit.

##### Single-Hit Regime

When the transmitter is strictly sub-field-speed over the entire declared retained interval $I_{T_r}$, Proposition 2 makes the delay map strictly monotone there:

$$
\frac{dF_{T_r}^{(ij)}}{dT_t}
\ge
1-\frac{\|\mathbf V_j(T_t)\|}{c_f}
>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-747a69a140a72222)

Thus $f_{T_r}^{(ij)}$ is invertible onto its image, and at most one retained root exists. With the additional endpoint bracket $F(a)<0<F(b)$, the retained causal set is a singleton:

$$
N_{ij}(T_r)=1,\qquad D_{ij}(T_r)=+1
$$

[View →](../../../../../equation-mapping.html#corpus-equation-05747f79bc1f6d66-2)

**Existence and uniqueness are separate.** A stationary transmitter at zero and a receiver at distance two, with $c_f=1$ and $T_r=0$, give $F(T_t)=T_t+2$. There is no root in $[-1,-0.1]$, although the full history has the simple root $T_t=-2$. The monotonicity result controls the selected interval, not omitted older emissions.

##### Multi-Hit Regime

In the **super-field-speed regime** ($\|\mathbf V_j\| > c_f$ at some past times), the delay map can fold when $\hat{\mathbf{r}}_{ij}\cdot\mathbf V_j > c_f$, i.e. when $dF_{T_r}^{(ij)}/dT_t$ changes sign. Then $\mathcal{C}_{ij}(T_r)$ can contain multiple solutions:

$$
\mathcal{C}_{ij}(T_r) = \{T_{t,1}, T_{t,2}, \ldots, T_{t,m}\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9e79798a9d8a0acb)

Fold bifurcations create/annihilate roots in pairs. The signed degree $D_{ij}$ stays topologically fixed between folds, while the unsigned branch count $N_{ij}$ jumps by even integers.

Any assembly-level use of a folded root-count transition must define its persistent indices, action partition, and frequency-lock map in the owning assembly chapter. The even-jump theorem alone supplies none of those additional identifications.

**Intuition:** If the transmitter outruns its own emissions, it can emit multiple wake surfaces that later converge and intersect the same receiver location simultaneously (or nearly so, within regularization width $\eta$).

**Example:** In uniform circular motion at $\|\mathbf V\| > c_f$, a receiver can be hit by wake surfaces from multiple points on the transmitter's orbit (different "winding numbers" $m$ due to self-hit dynamics).

##### Self-Hit Regime

When $j = i$ (transmitter and receiver are the same architrino), the causal set $\mathcal{C}_{ii}(T_r)$ represents **self-hits**: times when architrino $i$ intersects its own past emissions.

**Self-hit condition:**

$$
\|\mathbf X_i(T_r) - \mathbf X_i(T_t)\| = c_f(T_r-T_t), \quad T_t<T_r
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4273f40d2eb5fbd1)

This equation nominates a same-transmitter causal root. It becomes an admitted self-hit contribution only on a retained branch chart: the coincident $T_t=T_r$ branch is excluded by the $H(0)=0$ convention, the root has positive separation or explicit regularization data, the transversality/Jacobian floor is positive, the same-record transmitter-side acceleration weight $W_{ii}^{\mathrm{acc}}$ is retained on its floor or certified bounded interval $\nu_{\mathrm{rec}}$, the active-root count is controlled, inactive-root gaps and finite memory are certified, and the stability/action ledger entries required by the claimed assembly branch close.

**Interval-speed lemma.** Let $\Delta=T_r-T_t>0$ and suppose $\mathbf X_i$ is absolutely continuous on $[T_t,T_r]$. If
$$
\|\mathbf X_i(T_r)-\mathbf X_i(T_t)\|=c_f\Delta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-674845092ada584f)

then
$$
\frac{1}{\Delta}\int_{T_t}^{T_r}\|\mathbf V_i(T')\|\,dT'\ge c_f
$$

[View →](../../../../../equation-mapping.html#corpus-equation-69077d54dbd77ab3)

This follows immediately from the triangle inequality. Therefore strict sub-field-speed motion on the whole interval forbids a nontrivial self-hit. A simple noncoincident self-hit requires super-field-speed motion somewhere along the interval, except for the degenerate straight field-speed case where the causal branch is tangent and the simple-root Jacobian condition fails.

**Critical requirements for self-hit:**

1. **Nontrivial causal intersection**: the past and present positions must satisfy the self-hit equality with positive elapsed time and separation. Curvature is not necessary: changing speed along a straight spatial line can give a simple root, as the example in [Self-Hit Condition](#self-hit-condition) demonstrates.
2. **Super-field-speed interval history**: along the interval from emission to reception, the architrino must have exceeded $c_f$ somewhere, unless the branch is the degenerate straight field-speed case excluded by the simple-root assumptions.
3. **Regular branch admissibility**: the same-transmitter root must be retained on a branch chart with a positive transversality/Jacobian floor, a retained same-record transmitter-side acceleration-weight interval ($W_{ii}^{\mathrm{acc}}$ on its floor or certified bounded interval $\nu_{\mathrm{rec}}$), controlled distance or regularization data, inactive-root gaps, finite memory, and the stability/action ledger entries required by the claimed assembly branch.

**Key clarification:**

- **Self-hits can be plural**: $\mathcal{C}_{ii}(T_r)$ can contain multiple emission times (e.g., multiple winding numbers in circular motion).
- **Persistent memory**: Once an architrino has exceeded $\|\mathbf V\| > c_f$ in its past, it can **later slow down** to $\|\mathbf V\| < c_f$ and **still receive self-hits** from wake surfaces emitted during the super-field-speed phase. The self-hit regime is **not** instantaneously tied to current velocity; it depends on **path history**.

**Implication:** Self-hit is a **non-Markovian memory effect**. The current contribution depends on which retained past emissions satisfy the self-hit equality and branch conditions. Having exceeded $c_f$ is a necessary interval-history condition for a simple noncoincident root, not sufficient evidence that a self-hit exists.

##### Geometric Interpretation

**Visualize the causal constraint as:**

- Receiver at $\mathbf X_i(T_r)$ "now"
- Transmitter path $\{\mathbf X_j(T'): T' < T_r\}$ in the past
 - Field-speed causal wake surface: the expanding causal wake surface at radius $c_f(T_r-T_t)$ centered at $\mathbf X_j(T_t)$
 - **Causal emission times**: where this wake surface **intersects** the receiver's current location

For each $T_t \in \mathcal{C}_{ij}(T_r)$, draw a line from $\mathbf X_j(T_t)$ to $\mathbf X_i(T_r)$; this is the **line of action** $\hat{\mathbf{r}}_{ij}$ for the acceleration.

This geometry should be read in terms of the transmitter path, the expanding causal wake surfaces centered on past emission points, and the receiver event at which one or more of those surfaces are intersected.

##### Reduced Translating-Loop Delay Checkpoint

To obtain a nontrivial analytic checkpoint from the same causal constraint, consider a translating phase-locked two-leg internal loop, with one leg parallel to motion and one transverse. Let the loop center translate with speed $v$ through the Euclidean void while every wake still propagates at the primitive field speed $c_f$. Define
$$
\beta_f \equiv \frac{v}{c_f},\qquad C(v)\equiv \frac{L_\parallel(v)}{L_0}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1d109b3c1b2f5af4)

with rest bond length $L_0$.

Parallel round-trip delay:
$$
T_\parallel(v)=\frac{L_\parallel}{c_f-v}+\frac{L_\parallel}{c_f+v}
=\frac{2L_0}{c_f}\frac{C(v)}{1-\beta_f^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-53a762e22989f890)

Transverse one-way delay satisfies
$$
c_f^2\Delta_\perp^2=L_0^2+v^2\Delta_\perp^2
\;\Rightarrow\;
\Delta_\perp=\frac{L_0}{c_f\sqrt{1-\beta_f^2}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ac4bf841da4f49f6)

so
$$
T_\perp(v)=2\Delta_\perp=\frac{2L_0}{c_f}\frac{1}{\sqrt{1-\beta_f^2}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-624a9b6b9f99b08d)

If internal phase locking is operationally isotropic (no orientation-dependent clock leakage),
$$
T_\parallel(v)=T_\perp(v)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7d6ad6b97e5ca473)

then necessarily
$$
C(v)=\sqrt{1-\beta_f^2},\qquad
P_{\mathrm{cyc}}(v)=\frac{P_0}{\sqrt{1-\beta_f^2}},
\quad
P_0=\frac{2L_0}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c785b382c51c06c8)

Here $P_0$ is the reference cycle period of the same declared clock branch. $P_q$ is the cycle period of clock branch $q$.

This gives a purely substrate-level period-stretch checkpoint. It says only that preserving the same internal phase closure while the receiver translates forces the physical period $P_{\mathrm{cyc}}$ to increase in absolute time unless the longitudinal leg shortens. The unresolved step is proving the same absolute-period scaling for the complete multi-hit state-dependent-delay Noether braid dynamics without reducing to a two-leg closure model.

The forward parallel leg carries the same starvation constraint as Proposition 4 with $d_{\min}$ replaced by the leading longitudinal leg length $L_\parallel$. Let $h_b^{\mathrm{lock}}(v)$ be the retained-history depth measured on the locked moving branch, distinct from the generic analysis horizon $h$. The two-leg checkpoint is admissible as a retained-record model only in the starvation-free regime
$$
v<c_f-\frac{L_\parallel}{h_b^{\mathrm{lock}}(v)}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0d70f47d976124de)

Above that scale, the checkpoint no longer tracks the same causal-root ledger: the full Noether braid proof must show a ledger reorganization, a sea-mediated replacement record, or a declared failure of the translating-loop reduction.

The two-leg loop is only a checkpoint. It has two phase points and one chosen orientation relative to the absolute motion. A real assembly has an effective internal phase distribution over a finite three-dimensional volume, and operational isotropy has to hold for all loop orientations at once. The closure target is therefore a full oblate-envelope-to-sphere reduction in the internal orthogonal-axis three-binary phase space, not just the equality
$$
T_\parallel=T_\perp
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b1a0039d9faefcac)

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

[View →](../../../../../equation-mapping.html#corpus-equation-3a2d23af3d6800e0)

Every term is evaluated in absolute time. The dimensionless ratio fixes the units, but a transport derivation must determine whether the leading correction is quadratic, linear, or depends on further history variables. Observer-inference chapters can translate a derived period response into clock and metric language; the dimensional ansatz alone supplies no such response.

---

### Master Equation and DDE Formulation

#### The Master Equation (Canonical Form)

**Authority statement.** The equations in this section are the postulated Master Equation. They govern admitted causal roots at positive separation. The earlier [auxiliary dual-mollified regulator](#auxiliary-dual-mollified-regulator-for-proof-and-computation) is a proof and computational route only: it must recover this law on a common regular domain, and it supplies no ordinary zero-delay hit or coincidence law.

This section states the equation of motion. A softened computation is acceptable only as a tested approximation or singular-chart instrument subordinate to it.

##### Per-Hit Acceleration

For each causal emission time $T_t \in \mathcal{C}_{ij}(T_r)$, define:

**Separation vector and distance:**

$$
\mathbf{r}_{ij}(T_r;T_t) = \mathbf X_i(T_r) - \mathbf X_j(T_t), \quad r_{ij} = \|\mathbf{r}_{ij}\|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-69c0c455388f6b18)

**Unit direction (line of action):**

$$
\hat{\mathbf{r}}_{ij} = \frac{\mathbf{r}_{ij}}{r_{ij}} = \frac{\mathbf X_i(T_r) - \mathbf X_j(T_t)}{\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-73dfe9cbc1ad61da)

**Polarity sign factor:**

$$
\sigma_{ij} = \mathrm{sign}(q_i q_j) = \begin{cases}
+1 & \text{like polarities (repel)} \\
-1 & \text{unlike polarities (attract)}
\end{cases}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-56bc503645e1eed1)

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

[View →](../../../../../equation-mapping.html#corpus-equation-2d334dc49ca4e16c)

$$
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\equiv
\frac{c_f}{|D_{t,ij}(T_r;T_t)|},
\qquad
m_{ij}(T_r;T_t)
\equiv
\frac{D_{r,ij}(T_r;T_t)}{D_{t,ij}(T_r;T_t)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7ddcf6e568f3d9c1)

**Per-hit acceleration contribution:**

$$
\mathbf A_{ij}(T_r;T_t)
=
\kappa \, \sigma_{ij} \,
\frac{|q_i q_j|}{r_{ij}^2}
W_{ij}^{\mathrm{acc}}(T_r;T_t)
\, \hat{\mathbf{r}}_{ij}
$$

[View →](../../../../../equation-mapping.html#causal-wake-per-hit-law)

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

##### Total Acceleration (Sum Over All Causal Hits)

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

[View →](../../../../../equation-mapping.html#causal-wake-master-equation)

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

[View →](../../../../../equation-mapping.html#corpus-equation-5a044e245f07a102)

**Note:** $\sigma_{ii} = +1$ (like polarities repel), so self-hits are always **repulsive**.

This sum can be viewed as a **path-history branch sum**: each emission time in $\mathcal{C}_{ij}(T_r)$ marks where the receiver's worldline crosses the causal wake surface emitted at $T_t$. The integral representation above is simply the distributional encoding of this branch-selection rule.

##### Conventions and Exclusions

**Heaviside Convention ($H(0) = 0$):**

The emission at $T_t = T_r$ (instantaneous self-acceleration) is **excluded**. Formally, this is enforced by writing:

$$
\mathcal{C}_{ij}(T_r) = \Big\{ T_t<T_r \;\Big|\; \|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t) \Big\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9be0b9d55788940e-2)

(Strict inequality $T_t<T_r$; no $T_t = T_r$ allowed.)

**Physical justification:** The causal wake surface at the instant of emission ($r=0$, $\Delta=0$) has not yet expanded; it cannot produce self-acceleration on the transmitter at that same event. This endpoint exclusion does not certify a finite transition when a nontrivial same-transmitter root is born from that endpoint.

**No accepted $r = 0$ causal roots:**

Because $r = c_f(T_r-T_t)$, $r = 0$ implies $\Delta = T_r-T_t = 0$. This case is excluded by $H(0) = 0$. A coincident same-transmitter birth, simultaneous core/transmitter-side-factor failure, or regulator-dependent continuation remains uncertified and must fail closed.

This also fixes the status of later short-distance regularizations. A finite core cutoff or core mollifier is not a hard exclusion sphere, an elastic contact collision, or a primitive rule saying that causal wakes are blocked by or transmitted through an opaque core. It is a declared mathematical control on the near-origin amplitude inside a regularized branch chart. In the canonical branch law, a transmitter contribution is admitted by the causal-root constraint, polarity sign $\sigma_{ij}$, separation or regularization data, transmitter-side transversality and transmitter-side control, active-root count, and the required stability/action/event accounts. A polarity-dependent short-distance kernel would therefore be an additional model term that must be derived and validated; it cannot be inserted as an unproved like-versus-opposite collision or opacity rule.

##### Superposition and Local Wake Geometry

**Postulated vector superposition.** On one declared regular branch chart at a receiver event, let $\mathcal B$ be the finite set of admitted causal-root rows. The Master EOM states that the receiver-local acceleration is the linear sum

$$
\mathbf A_{\mathrm{total}}(T;\mathbf X_r)
=
\sum_{b\in\mathcal B}\mathbf A_b(T;\mathbf X_r).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a1b34ca188cb9037)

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

[View →](../../../../../equation-mapping.html#corpus-equation-f320108876777c46)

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

[View →](../../../../../equation-mapping.html#corpus-equation-0d1e584019eb76b1)

Moving the receiver changes both its separation from the retained source point and the emission time selected by the causal equation. These two effects combine into the signed factor $1/D_b$.

The sign $\epsilon_b=\operatorname{sgn}(D_b)$ is constant on the connected regular chart. Therefore the receiver-local scalar

$$
\Phi_b
=
C_b\frac{\epsilon_b}{r_b}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4c68e6145352e9dc)

satisfies

$$
-\nabla_{\mathbf X_r}\Phi_b
=
C_b\frac{c_f}{r_b^2|D_b|}\mathbf n_b
=
\mathbf A_b.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-193390fd300cb6a5)

The branch sign converts the signed derivative of $1/r_b$ into the absolute transmitter-side weight in the canonical acceleration ledger. This is an exact local rewrite of the existing row, not a new response based on slope or curvature.

> Claim grade: derived for the identity on one connected regular moving-simple-root chart; measured for the circular-history check in normalized units with $c_f=1$. The [moving-simple-root scalar-gradient instrument](../../../../../scripts/equation-mapping/verify-moving-single-root-scalar-gradient.mjs) solves the roots afresh, computes the scalar gradient by finite differences, and compares it with the canonical ledger vector on the unchanged root record. Across five step refinements, the largest component residual was $2.12\times10^{-12}$; a raw $1/r_b^2$ scalar left a residual of $0.513$ because its radial scaling is wrong. Falsifier: a nonzero scalar-gradient-versus-ledger residual on any certified regular point would refute the local representation; failure to reproduce the stated residuals on the same circular-history domain would refute the measurement.

**Finite-ledger scalar-superposition theorem (conditional derivation).** Fix the retained histories, root selections, regularization, and boundary convention of that chart. If every row $b\in\mathcal B$ has a differentiable receiver-local scalar representative $\Phi_b$ on the same chart satisfying

$$
\mathbf A_b
=
-\nabla_{\mathbf X_r}\Phi_b,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2837fc9fb586113c)

The condition says that moving the receiver within this one regular chart changes a scalar $\Phi_b$ in exactly the way needed to reproduce row $b$'s acceleration. The theorem assumes that per-row identity; it does not derive the identity from vector superposition.

Define the finite superposed scalar by

$$
\Phi_{\mathcal B}
=
\sum_{b\in\mathcal B}\Phi_b.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-379c9faa834280a0)

$\Phi_{\mathcal B}$ is only the sum of the valid row scalars on the shared chart. No scalar from a different retained history, root convention, regularization, or boundary prescription can be inserted into this sum.

Linearity of the receiver gradient then gives

$$
\mathbf A_{\mathrm{total}}
=
\sum_{b\in\mathcal B}\mathbf A_b
=
-\nabla_{\mathbf X_r}\Phi_{\mathcal B}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fdd480956fb47265)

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

[View →](../../../../../equation-mapping.html#corpus-equation-42e56943d45030f7)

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

[View →](../../../../../equation-mapping.html#corpus-equation-636bd7314a06b248)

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

[View →](../../../../../equation-mapping.html#corpus-equation-c551a5c6b1a6bb3a)

$\omega_{\mathcal B}$ records the component of the negative total acceleration along each possible receiver displacement. If a scalar exists, this one-form must equal the scalar differential $d\Phi_{\mathcal B}$.

A global extension must prove local closedness $d\omega_{\mathcal B}=0$ on every certified regular receiver domain, check closed-loop integrals and the agreement of scalar charts on overlaps, and keep sources, folds, coincidences, and self-diagonal events as quarantined boundaries unless an accepted prescription covers them. For a countable or continuum Noether-sea limit, it must also justify

$$
\nabla_{\mathbf X_r}
\int \Phi_b\,d\mu(b)
=
\int \nabla_{\mathbf X_r}\Phi_b\,d\mu(b)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8966e69eb713fa6d)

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

#### Terms and Conventions (Detailed Breakdown)

##### Direction and Sign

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

##### Scaling and Normalization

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

[View →](../../../../../equation-mapping.html#corpus-equation-9f6a7736c5f24601)

This density is independent of the transmitter's state of motion. In the normalization used here, $\lambda_{\mathrm{em}}$ is absorbed into $\kappa$, so the path-history integral uses $\mathrm dT_t$ directly. The causal surfaces are continuously indexed by $T_t$; an equal-$\Delta T$ sequence is only a numerical discretization of this continuum, not the substrate emission law. This emission measure is inherited from the transceiver postulate in [Architrino: Constant-Time Emission Measure](../../../../markdown/aaa/foundations/architrino.md#constant-time-emission-measure-postulate), its canonical home, and is a declared conditionality of the canonical boxed law above, not a derived result of this chapter.

Under the continuous uniform-emission rule stated above, transmitter motion maps the uniform $\mathrm dT_t$ measure onto a history-dependent family of expanding causal surfaces. Along a simple branch, surfaces with nearby emission labels $T_t$ and $T_t+\mathrm dT_t$ have local normal separation $\lvert D_t\rvert\,\mathrm dT_t$, where $D_t=c_f-\hat{\mathbf r}_{ij}\cdot\mathbf V_j(T_t)$. The received causal-surface density per unit local normal distance is therefore proportional to $\lambda_{\mathrm{em}}/\lvert D_t\rvert$. At fixed local line direction, increasing the transmitter velocity projection toward the receiver increases this density while the projection remains below $c_f$; a negative projection lowers it relative to a stationary transmitter. Above $c_f$, increasing that projection instead increases $|D_t|$ and decreases the per-root density. The simple-root expression does not apply at $D_t=0$. After static-transmitter normalization, the geometric acceleration weight is
$$
W_{ij}^{\mathrm{acc}}
=
\frac{c_f}
{\left|c_f-\hat{\mathbf r}_{ij}\cdot\mathbf V_j(T_t)\right|}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0462dd6bc9619562)

**Absorption of geometric constants into $\kappa$:**

All geometric normalization factors (for example, $1/(4\pi)$ from spherical surface area) are absorbed into the coupling constant $\kappa$ by convention. The canonical per-hit law is therefore written with an explicit inverse-square factor together with the dimensionless transmitter-side acceleration weight $W_{ij}^{\mathrm{acc}}$.

**Dimensional analysis:**

$$
[\kappa] = \frac{[\text{Length}]^3}{[\text{Time}]^2 [\text{Polarity}]^2}, \quad [\mathbf A] = \frac{[\text{Length}]}{[\text{Time}]^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0bdc9dc9cb68a65d)

The quadratic kinetic bookkeeping coefficient has whatever units make $\mu_{\text{arch}}\|\mathbf V\|^2$ an energy. In normalized units with $c_f=1$, $[\text{Length}]=[\text{Time}]$, and $\kappa$ has dimensions of $[\text{Length}]/[\text{Polarity}]^2$.

##### Receiver Kinematics (Radial vs Orthogonal Components)

At a given hit $(T_r;T_t)$, decompose the receiver's velocity into components parallel and orthogonal to the line of action $\hat{\mathbf{r}}_{ij}$:

$$
\mathbf V_i(T_r) = V_r \hat{\mathbf{r}}_{ij} + \mathbf V_\perp
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ac2348b607a55bbe)

where:

- $V_r = \mathbf V_i(T_r) \cdot \hat{\mathbf{r}}_{ij}$ (radial component; positive = moving away from emission point)
- $\mathbf V_\perp = \mathbf V_i(T_r) - V_r \hat{\mathbf{r}}_{ij}$ (orthogonal component)

**Instantaneous effect of the hit:**

Because $\mathbf A_{ij}(T_r;T_t) \parallel \hat{\mathbf{r}}_{ij}$, its instantaneous effect satisfies:

$$
\frac{d}{dT_r}\mathbf V_\perp\Big|_{\text{hit}} = \mathbf{0}, \quad \frac{d}{dT_r}V_r\Big|_{\text{hit}} = \mathbf A_{ij} \cdot \hat{\mathbf{r}}_{ij} = \kappa \, \sigma_{ij} \, \frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f6fece95bc9e32ef)

A hit changes only the along-the-line velocity component at that instant; sideways motion is unaffected instantaneously. Over time, the changing radial motion alters the trajectory and therefore the subsequent orthogonal component.

**Translating-assembly deformation requirement:** The receiver kinematics described here must mechanically produce the moving-assembly deformation, branch-period stretch, and two-way signal-synchronization records that later observer-inference chapters consume. If Noether braids do not squash along the direction of motion and do not preserve one retained causal-root ledger while translating through the Noether sea, the downstream recovery program fails at the dynamics layer.

##### Work and Power

The **instantaneous power** (rate of kinetic energy change) from a single hit is:

$$
\frac{dE_k}{dT_r}\Big|_{\text{hit}} = \mu_{\text{arch}}\mathbf A_{ij}\cdot\mathbf V_i = \big(\mu_{\text{arch}} \mathbf A_{ij} \cdot \hat{\mathbf{r}}_{ij}\big) V_r = \mu_{\text{arch}}\,\kappa \, \sigma_{ij} \, \frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t) \, V_r
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d46b0d492e8dd8bf)

**Key insight:** There is **no instantaneous work** on the orthogonal component. Power depends only on the radial velocity $V_r$.

**Receiver displacement and successive-hit distance.** With the emission point held fixed, inward receiver displacement decreases separation and outward displacement increases it. Along a tracked simple causal root, the emission point also changes. Differentiating $r_{ij}=c_f(T_r-T_t)$ gives $dr_{ij}/dT_r=c_f(1-D_{r,ij}/D_{t,ij})$. Thus receiver radial velocity alone does not determine whether successive-hit separation grows or shrinks, even infinitesimally. The inverse-square factor increases when this total separation decreases; the full contribution also depends on the transmitter weight and line of action.

##### Moving Transceiver Geometry and Received Branch Strength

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

[View →](../../../../../equation-mapping.html#corpus-equation-0462dd6bc9619562-2)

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

[View →](../../../../../equation-mapping.html#corpus-equation-fadd809f0c4b7cd4)

Then

$$
W_{ij}^{\mathrm{acc}}
=
\frac{1}{|1-\beta_f\cos\theta|},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-45facc4ba4712e59)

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

[View →](../../../../../equation-mapping.html#corpus-equation-a8a42914c7c81076)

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

[View →](../../../../../equation-mapping.html#corpus-equation-1bcccdc91b71f160)

For the unique positive-delay partner root, let $y\equiv c_f(T_r-T_t)/d$. Uniform translation of the fixed point cloud and the causal-root constraint give
$$
\left\|
\hat{\mathbf n}+\beta_f y\hat{\mathbf e}
\right\|
=y,
\qquad
(1-\beta_f^2)y^2-2\beta_f\cos\psi\,y-1=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4f1c75a1190b08da)

and therefore
$$
y
=
\frac{\alpha+\beta_f\cos\psi}{1-\beta_f^2}
=
\frac{1}{p}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b3fab26714621246)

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

[View →](../../../../../equation-mapping.html#corpus-equation-ac614e7edb3064ed)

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

[View →](../../../../../equation-mapping.html#corpus-equation-1d0a250393a3309a)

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

[View →](../../../../../equation-mapping.html#corpus-equation-a12eb2b4ab9f67ce)

For perpendicular instantaneous separation, $\psi=\pi/2$, define
$$
\gamma_f
\equiv
\frac{1}{\sqrt{1-\beta_f^2}}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-801fb5600024ad12)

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

[View →](../../../../../equation-mapping.html#corpus-equation-d963470881ff9f6b)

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

[View →](../../../../../equation-mapping.html#corpus-equation-9b2b5c6be243b416)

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

[View →](../../../../../equation-mapping.html#corpus-equation-56fc877d86d46f7c)

Thus a two-member configuration with fixed perpendicular separation cannot keep the assumed common constant velocity under the canonical partner-hit law. This is an acceleration statement, not a primitive mechanical-momentum claim.

**Covariance and recovery non-claim.** The result does not establish Lorentz covariance of the substrate law, an observer-level two-body law, a translating assembly branch, or a common clock-ruler-momentum response.

The result is therefore one exactly recovered projection obtained without relativistic input. It shows that the canonical transmitter-side acceleration weight contains the required geometric factor on this branch, while the longitudinal residual and pair sum sharpen the separate question of what is missing from the line of action. The fixed-point-cloud translation geometry does not by itself identify the transmitter-side origin uniquely: because $\mathbf V_i=\mathbf V_j$ here, replacing $D_t$ by $D_r$ leaves the weight unchanged. The transmitter-side attribution instead comes from the uniform-emission causal-surface-density derivation above.

**Falsifiers and attribution check.**

1. In normalized units $c_f=1$ with $\kappa=|q_iq_j|=d=1$, the perpendicular projection must equal $\sqrt{1-\beta_f^2}$. At $\beta_f=0.9$ and $0.99$ it must be, respectively, approximately $0.4358898944$ and $0.1410673598$. Any departure at any order overturns the exact projection claim.
2. At any $\beta_f>0$, direct evaluation of the full perpendicular vector must retain a longitudinal component of signed magnitude $\kappa\sigma_{ij}|q_iq_j|\beta_f/d^2$. A vanishing component contradicts the proposition and indicates an incorrect evaluator.
3. Replacing transmitter velocity by the other member's velocity inside the weight on this fixed point-cloud branch must leave the result unchanged because the velocities are equal. That outcome overturns any claim that this projection alone uniquely identifies a transmitter-side weight, but it does not overturn the projection algebra. A discriminating check must instead hold the arriving root and transmitter state fixed while varying $\mathbf V_i$, or use $\mathbf V_i\ne\mathbf V_j$. The canonical per-hit strength must remain unchanged; dependence on $\mathbf V_i$ falsifies the transmitter-side-only acceleration weight.

##### Exact Fixed Point-Cloud Residual

This calculation is a deliberately restricted negative control. Assume $\mathbf X_i(T)=\mathbf R_i+\mathbf U T$ for every member, so every internal velocity relative to the group center vanishes and every pair distance is constant. Candidate braids do not satisfy those assumptions: their members orbit internally and their pair distances generally vary with time.

This subsection tests whether a frozen point cloud can move at constant group velocity without deforming. It does not test an orbiting assembly.

The perpendicular example is one orientation of the resulting general three-dimensional formula. Let an instantaneous unordered pair have unit separation $\hat{\mathbf n}_{ij}$, common constant group velocity $\mathbf V=\beta_f c_f\hat{\mathbf e}$, and signed inverse-square coefficient
$$
w_{ij}
\equiv
\sigma_{ij}\frac{|q_iq_j|}{d_{ij}^{2}}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1b624786be42d0fe)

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

[View →](../../../../../equation-mapping.html#corpus-equation-7778eab0a578ac7c)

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

[View →](../../../../../equation-mapping.html#corpus-equation-9c71a04e44640980)

The total common-mode acceleration residual is
$$
\boxed{
\sum_i\mathbf A_i
=
2\kappa\beta_f\,\mathsf K\hat{\mathbf e}.
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d2effc73c80f5993)

Therefore the exact null condition for a declared group-velocity direction is
$$
\mathsf K\hat{\mathbf e}=\mathbf0,
\qquad\text{equivalently}\qquad
\mathsf M\hat{\mathbf e}=\frac{W}{2}\hat{\mathbf e}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b6ba1702f161d2ba)

Cancellation is a signed directional-balance condition, not merely a head count or a visual symmetry claim.

In a plane containing the group-velocity direction, write $\hat{\mathbf n}_{ij}=(\cos\psi_{ij},\sin\psi_{ij},0)$ in that plane. The null condition becomes the vanishing signed second harmonic
$$
\sum_{i<j}w_{ij}e^{2\mathrm i\psi_{ij}}=0.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-daf1c5952b5aca0e)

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

[View →](../../../../../equation-mapping.html#corpus-equation-5668d5c837b947bd)

Writing $\kappa|\lambda|/N=C_g a_{\mathrm{int}}$ and $t_{\mathrm{dyn}}=v_{\mathrm{int}}/a_{\mathrm{int}}$ gives
$$
\frac{\tau_{\mathrm{drift}}}{t_{\mathrm{dyn}}}
=
\frac{c_f}{2C_gv_{\mathrm{int}}}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fd4d478b0c1fc3f1)

Within this fixed point-cloud ansatz, the often-used $c_f/v_{\mathrm{int}}$ scaling is therefore only an order-of-magnitude statement with a geometry coefficient; comparison with a full cycle adds the cycle's own numerical factor. A time-dependent internal geometry requires a return-map or Floquet calculation rather than this frozen exponential estimate.

A nonzero residual forbids indefinite translation of that fixed point cloud, but it does not by itself say whether visible deformation takes one cycle or many.

The independent reference for the pair formula is direct closed-form addition of the two ordered roots in Proposition 5. The separately implemented [fixed point-cloud residual analyzer](../../../../../scripts/equation-mapping/analyze-fixed-point-cloud-residual.mjs) checks the matrix identity, planar nulls, and the tetrahedral negative control. It is not a Borg-catalog evaluator. Sampling a prescribed orbit at frozen phases while discarding its internal velocities does not evaluate that orbit's history and supplies no necessary condition for a moving assembly.

The point-cloud analyzer checks the algebra above and nothing more. It cannot pass or fail an orbiting candidate.

##### Relative-Periodic Moving-Assembly Test

A translating orbiting assembly must be tested on its actual moving history. For constant group speed $u$ along $\hat{\mathbf e}$, write a candidate branch as
$$
\mathbf X_a^{(u)}(T)
=
uT\hat{\mathbf e}+\boldsymbol\xi_a^{(u)}(T).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0fcc62bcc9218026)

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

[View →](../../../../../equation-mapping.html#corpus-equation-21740688be1b2c54)

After one cycle, the assembly may have moved as a whole and identical members may have exchanged roles, but the complete internal position and velocity pattern must return.

The pair distances are periodic under the same relabeling, not constant:
$$
d_{ab}(T+P_u)
=
d_{\pi(a)\pi(b)}(T).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-799ba33d1006de93)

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

[View →](../../../../../equation-mapping.html#corpus-equation-95f106e15319ebdc)

Orbital acceleration and every delayed hit remain in the test. A snapshot-only cancellation cannot substitute for this equation.

The delayed ledger must close with the orbit. Each retained root must map as
$$
(a,j,T,T_t)
\longmapsto
(\pi^{-1}(a),\pi^{-1}(j),T+P_u,T_t+P_u),
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4882dbbe09f516e2)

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

[View →](../../../../../equation-mapping.html#corpus-equation-bcaef920d8bfc163)

Substitution into the full delayed equation gives a periodic correction problem of the form
$$
\mathcal L\boldsymbol\chi
=
-\mathbf B_{\hat{\mathbf e}},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-de4fdd27013b912e)

after the neutral translation, phase, and allowed relabeling modes are fixed. Here $\mathcal L$ is the full delayed linearization about the rest branch and $\mathbf B_{\hat{\mathbf e}}$ is the constant-group-velocity defect.

The first question is whether the internal orbit can deform slightly so that all delayed accelerations still close. Setting the first-order deformation to zero tests an undeformed translating copy of the rest orbit. The fixed point-cloud restriction additionally sets all internal velocities to zero, so its residual is not a necessary condition for an orbiting moving branch.

> Claim grade: derived for the relative-periodic conditions as necessary acceptance conditions, not for the existence of any branch. Falsifier: a genuine relative-periodic solution of the full Master Equation that fails one of these conditions would refute its necessity; failure of a frozen point-cloud overlay does not.

##### Restricted Transmitter-History Cancellation Family

The canonical law's perpendicular projection differs from the commonly used observer-level two-body comparison target in its longitudinal component. A constant rescaling of $\kappa$ cannot reconcile the two forms because their relative gap varies as $\gamma_f^2$.

That mismatch does not prove that receiver velocity is mathematically necessary. Define the inertially extrapolated separation at a causal hit,
$$
\mathbf s_{ij}
\equiv
\mathbf r_{ij}
-\mathbf V_j(T_t)(T_r-T_t),
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ce840aa6df8507de)

and consider the transmitter-history-only candidate family
$$
\mathbf A_{ij}^{H}
=
\kappa\sigma_{ij}|q_iq_j|\,
H(b_j^2,\zeta_{ij}^2)
\frac{\mathbf s_{ij}}{\|\mathbf s_{ij}\|^3},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c25271f8247ac86b)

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

[View →](../../../../../equation-mapping.html#corpus-equation-59e8ecc06367f929)

For fixed-point-cloud common translation, reversing the pair sends $\mathbf s_{ij}\mapsto-\mathbf s_{ij}$ while leaving the two scalar arguments unchanged. The pair therefore cancels exactly, receiver velocity remains absent, and the declared transverse target is recovered. The simplest member uses $H=\sqrt{1-b^2}$.

The three requested algebraic properties can coexist without adding receiver velocity. The price is a different line of action and a different transmitter weight.

This family is guessed, not derived. It is not the canonical law, does not follow from the current uniform-emission surface-density argument, and has not been obtained from the accepted scalar action scaffold. It changes both the emission-site line of action and the root-density weight. The live closure question is therefore whether an Architrino-native wake construction derives one such member while preserving the accepted causal and conservation obligations. Deriving the canonical emission-site line of action and uniform emission measure from that family would falsify the stated incompatibility; showing that every admissible transmitter-history action reduces to the canonical residual would eliminate the family.

At kernel-class comparison level, a scalar causal kernel $\delta(\tilde g)/r$ supplies only a scalar root Jacobian, whereas a vector-current direct-action comparison contains an additional velocity-contraction numerator. Replacing that contraction by a constant is therefore a plausible structural source of the missing cancellation terms. This is an inferred comparison, not a derivation: causal-only time asymmetry and unresolved variation residuals can also contribute. A complete variation that closes the fixed-point-cloud residual without such a contraction would overturn this diagnosis.

##### Receiver Turning Is Not an Acceleration Singularity

The receiver-side factor

$$
D_{r,ij}
=
c_f-\hat{\mathbf r}_{ij}\cdot\mathbf V_i(T_r)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-63b0e9a497cd90c5)

appears in the signed root-playback derivative

$$
\frac{dT_{t,\ell}}{dT_r}
=
\frac{D_{r,ij}}{D_{t,ij}}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-446bd08d1ec02117)

When $D_{r,ij}=0$, the tracked emission time has a stationary point as a function of reception time. The causal root does not disappear, and its acceleration does not go silent. A static transmitter with $D_t=c_f$ supplies $W^{\mathrm{acc}}=1$ whether the receiver is stationary, momentarily satisfies $D_r=0$, or has $D_r<0$.

This cleanly separates two events:

- $D_t=0$ is a transmitter-side fold or higher singularity and requires the declared fold or singular-event route.
- For $D_t\ne0$, $D_r=0$ makes the tracked emission time stationary. Playback reverses only if $D_r/D_t$ changes sign; vanishing alone does not imply reversal. This event is not an acceleration pole or zero and does not by itself invalidate the simple-root chart.

There is therefore no receiver-velocity resistance tensor and no primitive field-speed barrier in the Master Equation. Any effective damping, velocity-dependent assembly response, or observer-level magnetic-like behavior must be derived from delayed multi-branch geometry and wake-state evolution rather than inserted as an instantaneous receiver multiplier.

---

#### Delay Differential Equation (DDE) Formulation

##### State Vector and Evolution

Define the **state vector** for architrino $i$:

$$
\mathsf Z_i(T) = \begin{pmatrix} \mathbf X_i(T) \\ \mathbf V_i(T) \end{pmatrix} \in \mathbb{R}^6
$$

[View →](../../../../../equation-mapping.html#corpus-equation-de59930e803903fd)

The Master EOM is a **second-order history-dependent equation** in $\mathbf X_i$, or equivalently a **first-order delayed system** in $\mathsf Z_i$. The instantaneous vector alone is not the full evolution state; the acceleration also requires the admitted transmitter histories:

$$
\frac{d\mathsf Z_i}{dT} = \begin{pmatrix} \mathbf V_i(T) \\ \mathbf A_i(T) \end{pmatrix}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-571a29cc12708e85)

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

[View →](../../../../../equation-mapping.html#corpus-equation-90ef81ce19629159)

##### Causal Functional Form

The acceleration $\mathbf A_i(T_r)$ depends on the **history** of all worldlines $\{\mathbf X_j(T') : T' < T_r\}$ through the implicit causal constraint:

$$
\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-40566c3998a7df11-2)

This makes the system a **delay differential equation (DDE)** with **state-dependent delays** (the delay $\Delta_j = T_r-T_t$ is not constant; it depends on the solution itself).

**Functional notation:**

$$
\frac{d\mathsf Z_i}{dT} = \mathcal{F}\Big[\mathsf Z_i(T), \{\mathsf Z_j(\cdot)\}_{j}, T\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b9175fdad3255977)

where $\mathcal{F}$ is a **causal functional**: it depends on the current state $\mathsf Z_i(T)$ and the past states $\{\mathsf Z_j(T') : T' < T\}$ of all architrinos (including $i$ itself for self-hits).

##### Mollified Causal-Wake Regularization

The ideal model uses **surface-delta causal wake surfaces** in the emission-time integral. On a simple branch with a distance floor and a Jacobian floor, the delta collapses to a continuous reception-time branch contribution weighted by the transmitter-side acceleration weight; singular or impulse-like behavior arises only when branches hit collision support, lose transversality, accumulate, or are sampled as unresolved numerical events. One may treat the singular limit as a measure-valued branch law, or regularize by replacing the surface delta with a narrow wake surface of thickness $\eta > 0$:

$$
\delta(r - c_f\Delta) \longrightarrow \delta_\eta(r - c_f\Delta) = \frac{1}{\sqrt{2\pi}\,\eta} \exp\!\Big(-\frac{(r - c_f\Delta)^2}{2\eta^2}\Big)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b6e1afdb2502e398)

while preserving total emission $q$.

**Effect:** On a controlled positive-separation history neighborhood, regularization can yield continuous acceleration diagnostics. A joined classical solution additionally requires a well-defined evolution functional, compatible initial history, and an applicable existence theorem; finite root count and a Jacobian floor alone do not establish those conditions.

**In the super-field-speed regime** ($\|\mathbf V_a\| > c_f$), multiple self-roots can occur; summing over all causal times with an integrable regularization gives a finite contribution only while the active-root count, separation floor, Jacobian floor, and transmitter-side acceleration weight remain controlled.

**Convergence requirement:** As $\eta \to 0$, numerical solutions must converge to a well-defined limit. If a theorem or simulation also introduces the auxiliary short-distance core regulator $\epsilon_c$, it must separately demonstrate the $\epsilon_c\to0^+$ recovery of the canonical positive-separation kernel and declare whether the regulated amplitude remains polarity-blind apart from $\sigma_{ij}|q_i q_j|$. A polarity-dependent regulated kernel is a new closure claim and must preserve the same causal-root, symmetry, and event-ledger checks before it can be used in an assembly or blackbody argument. No regulator value at $r=0$ defines an ordinary causal hit or coincidence response.

##### Conditional Well-Posedness for the Auxiliary Finite-Width Model

To state the existence-and-uniqueness target for the finite-$\eta$ regularization precisely, write the dynamics as a state-dependent delay system in first-order form:
$$
\frac{d\mathbf Y}{dT}=\mathcal{G}(\mathbf Y_T),\qquad
\mathbf Y_T(\theta)=\mathbf Y(T+\theta),\ \theta\in[-h,0]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6b991106182a29cd)

Let $\mathcal{H}=C^1([-h,0],\mathbb{R}^{6N})$ be the ambient history space. The position and stored velocity components must satisfy $\partial_\theta\phi_X=\phi_V$ on a physical history. Root extraction uses the implicit-function theorem in the differentiability class
$$
C^1
$$

[View →](../../../../../equation-mapping.html#corpus-equation-54616ce70f194ece)

A formulation based on bounded weak derivatives instead uses a space such as
$$
W^{1,\infty}([-h,0],\mathbb{R}^{6N})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bd14516c5e69a043)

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

  [View →](../../../../../equation-mapping.html#corpus-equation-0f2702a3c4737cdc)

- **(W4) Distance floor on the branch support:** $\|\phi_i(0)-\phi_j(-\Delta_{ij,\ell}(\phi))\|\ge d_{\min}>0$.
- **(W5) Bounded charges/couplings:** $\kappa$, $|q_i|$ finite.

**Compatible-history theorem target.** Let $\mathcal U\subset\mathcal H$ be the admissible history neighborhood of a specified evolution functional $\mathcal G$. A joined $C^1$ solution must have initial history in $\mathcal M=\{\phi\in\mathcal U:\phi'(0)=\mathcal G(\phi)\}$. This condition equates the derivative from the prescribed past with the derivative demanded by forward evolution. For two distinct stationary unlike histories, the past velocity derivative is zero while the endpoint partner acceleration is nonzero, illustrating why an arbitrary smooth history does not qualify.

Assume in addition that $\mathcal G$ satisfies the differentiability, extension, and local existence hypotheses of an applicable solution-manifold theorem on this compatible domain, with controlled memory endpoints and inactive roots. Then the intended conclusion is that every $\phi^0\in\mathcal M$ has a unique local solution for some $\Delta T>0$:
$$
\mathbf{Y}\in C^1([T_{\mathrm{init}}-h,T_{\mathrm{init}}+\Delta T),\mathbb{R}^{6N}),\qquad \mathbf{Y}_{T_{\mathrm{init}}}=\phi^0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-895203daa899cb12)

Under the same applicable theorem the solution has a unique maximal continuation. The following bounds are necessary components of the proposed continuation argument on each finite interval:
$$
\sup_{T<T^\ast}\|\mathbf V(T)\|<\infty,\quad
\inf_{T<T^\ast,\ i,j,\ell} r_{ij,\ell}(T)>0,\quad
\inf_{T<T^\ast,\ i,j,\ell}|\partial_\Delta g_{ij,\ell}(T)|>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-df9ae82933b9f65d)

and
$$
\sup_{T<T^\ast,\ i,j}B^{\mathrm{active}}_{ij}(T)<\infty
$$

[View →](../../../../../equation-mapping.html#corpus-equation-77834eb14ccd82e8)

To conclude $T_{\max}=\infty$, these bounds must keep the history inside the continuation domain of that theorem, with endpoint, inactive-root, and functional regularity bounds controlled as well. The displayed bounds alone are not a proved global criterion. Here $r_{ij,\ell}(T)$ denotes the transmitter-receiver distance on branch $\ell$. The active-root count is denoted by
$$
B^{\mathrm{active}}_{ij}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4bf994e3495eadaf)

The count refers to the receiver-transmitter pair
$$
(i,j)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6f90e0f43a7344fc)

Only emission times inside the declared memory horizon are counted at reception time
$$
T
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fea9020f3f30fc8d)

**Reduction to the external well-posedness hypotheses.**

1. On a neighborhood with fixed root membership and controlled memory boundaries, (W3) makes each active delay branch simple; the Implicit Function Theorem gives $\Delta_{ij,\ell}(\phi)\in C^1$ on a neighborhood of $\phi^0$.
2. Each per-branch acceleration term is a composition of $C^1$ maps (evaluation, subtraction, norm, mollifier, and unit-direction projection). By (W4), denominators stay away from zero; by (W5), coefficients are bounded. Hence each branch term is locally Lipschitz in $\phi$.
3. For an explicitly specified root-resolved functional, (W2) bounds the finite sum of branch terms. This does not by itself justify replacing the full finite-width integral by that sum. A Gaussian mollifier has noncompact support, so its integral samples more than the root locations; positive-distance or fixed-core bounds and integral regularity must cover that full support.
4. The initial history must lie in the compatible domain $\mathcal M$. State-dependent-delay existence and uniqueness theory on Banach spaces is the intended framework; the solution-manifold results of [Walther (2003)](https://doi.org/10.1016/j.jde.2003.07.001), for example, impose differentiability and extension conditions that have not been verified here.
5. If an applicable theorem covers this functional and history space, its continuation criterion would reduce finite-time breakdown to leaving every bounded subset of the admissible set, including unbounded speed, vanishing separation on active support, transversality loss or root accumulation, and unbounded active branch-count growth.

This argument identifies a theorem scheme, not a verified application to the auxiliary finite-width functional. The actual functional, its compatible domain, support estimates, extension properties, and continuation bounds must be established together. Local uniqueness and global continuation remain inferred targets. The ideal $\eta\to0$ surface-delta limit additionally requires separate control of singular branches and root accumulation.

> Claim grade: derived for the necessary endpoint compatibility; inferred for applicability of the local existence and continuation scheme to the declared model. Falsifier: incompatible one-sided derivatives reject a proposed joined $C^1$ solution; failure of the functional's extension or existence hypotheses, or distinct local solutions from the same compatible history, rejects the respective application claim.

##### Finite-Continuation Criterion for Global Comparisons

The compatible-history well-posedness target supplies a conditional comparison framework for [General Relativity](../../../../markdown/aaa/spacetime/general-relativity.md#global-continuation-and-cosmic-censorship-comparison) and [Singularity Resolution](../../../../markdown/aaa/spacetime/singularity-resolution.md#cauchy-horizon-comparison-pressure). The finite-width family below is an auxiliary example. Its size does not establish continuation of the Master Equation or determine a unique global spacetime from observer records. Transfer to the Master Equation requires convergence of the complete evolved histories and boundary data, together with existence and uniqueness in the claimed limiting solution class.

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

[View →](../../../../../equation-mapping.html#corpus-equation-d60d8e392bd6977c)

The notation $\mathrm{ME},\eta$ identifies the auxiliary family associated with the Master Equation recovery target; it does not identify its members as Master Equation solutions. A necessary finiteness condition for this comparison is
$$
0<\left|\mathfrak{S}_{\Omega,W}^{\mathrm{ME},\eta}\right|<\infty
$$

[View →](../../../../../equation-mapping.html#corpus-equation-548a520d042a52a9)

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

[View →](../../../../../equation-mapping.html#corpus-equation-210bb933126c8c9e)

after the initial and boundary data and auxiliary functional have been fixed. Interpreting $H^0$ as a space of sections requires the restriction and gluing structure described earlier; a failed construction alone does not establish a nonzero cohomology class. For record-limited comparisons, form a separate family by varying complete initial and boundary data over all states consistent with the observer's record. Several members of that family can reflect different deterministic basins without assigning several futures to one complete state. An observer quotient and basin weights require their own equivalence relation and measure. These constructions remain conditional mathematical comparisons until their recovery of the Master Equation is established.

### Operational Principles, Self-Interaction, and Examples

#### Core Principles (Operational Summary)

##### Superposition

**Statement:** The canonical acceleration contributions superpose linearly. Where the local scalar representatives and common regular chart established in [Superposition and Local Wake Geometry](#superposition-and-local-wake-geometry) exist, their scalar sum is

$$
\Phi_{\text{net}}(\mathbf X, T) = \sum_{i} \Phi_i(\mathbf X, T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0656af3bfbbee2de)

For a finite set of those scalar representatives, gradient linearity reproduces the acceleration sum. An infinite scalar sum additionally needs convergence and interchange of the gradient with summation; neither follows from the displayed notation. The canonical total acceleration is the **vector sum** of the admitted causal contributions at the receiver event.

**Operational implication:** Every architrino is continuously immersed in the superposed wakes of all others (and, when the same-transmitter root condition permits, its own). Each causal contribution carries $1/r^2$ distance weighting and the transmitter-side acceleration weight $W^{\mathrm{acc}}$. A finite retained sum still needs bounds on its omitted contributions before it can approximate the complete law; cancellation and shielding require quantitative control.

Inverse-square dilution alone is not a global convergence theorem. For an infinite transmitter family, a branch chart must declare a summation or continuum prescription under which
$$
\lim_{R\to\infty}
\sum_{j:\|\mathbf X_j\|<R}
\sum_{T_t\in\mathcal{C}_{ij}(T_r)}
\mathbf A_{ij}(T_r;T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7e2f11f4fb23e401)

exists under the declared prescription. Neutrality, angular cancellation and shielding must supply bounds sufficient to establish that limit. A screened kernel, finite horizon or subtraction must be identified as an exact reformulation with its required boundary account, a controlled approximation, or an auxiliary comparison. None establishes the complete-law limit merely by being named. Individual inverse-square falloff alone does not define the infinite acceleration sum.

##### Velocity Dependence

**Statement:** The dynamics are **delayed** and **radial in direction**. The received acceleration magnitude is modulated by the transmitter-side acceleration weight $W_{ij}^{\mathrm{acc}}$. Transmitter motion controls this factor. Receiver motion controls signed root playback and affects the kinetic-rate diagnostic through its radial velocity, but it does not multiply the arriving acceleration.

**Self-interaction requirement:** Self-hit requires super-field-speed interval history: the worldline must exceed $c_f$ somewhere along a nontrivial emission-to-reception interval, except for the degenerate field-speed tangent case excluded by the simple-root branch condition. Curvature alone is insufficient if $\|\mathbf V_a\| < c_f$ everywhere on the relevant interval.

**Persistent memory:** Once an architrino has exceeded $\|\mathbf V\| > c_f$ in its past and emitted wake surfaces, it can **later slow down** to $\|\mathbf V\| < c_f$ and **still receive self-hits** from those earlier emissions. The self-hit regime is **not instantaneously tied to current velocity**; it is a **path-history memory effect**.

##### Causality and Locality

**Direct wake support:** A wake emitted at event $A=(T_A,\mathbf X_A)$ can reach $B=(T_B,\mathbf X_B)$ only on its expanding surface:

$$
T_B > T_A \quad \text{and} \quad \|\mathbf X_B - \mathbf X_A\| = c_f(T_B - T_A)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2d525134c862a100)

The surface is fixed by the emission event and wake speed. If a relay consists entirely of wake-propagation legs, the triangle inequality puts its endpoint inside the filled cone $\|\mathbf X_B-\mathbf X_A\|\le c_f(T_B-T_A)$. A general inherited influence also involves the intervening architrino histories and later emission sites. Since architrino speed is not universally bounded by $c_f$, direct surface support alone proves no filled-cone bound for those histories or for an operational signal. Such a bound requires a separate dynamical and observer-channel derivation.

**No instantaneous direct interaction:** Every positive-separation causal hit has positive elapsed emission-to-reception time. Each emitted wake propagates at $c_f$.

**Event-locality at the receiver:** The Master EOM is evaluated **at the receiver event**: only the causal wake surfaces intersecting $\mathbf X_i(T_r)$ contribute to the acceleration there and then. However, it is **path-history dependent**: the active branches depend on the **entire past worldline** of all transmitters.

---

#### Self-Interaction (Self-Hit Dynamics)

##### Self-Hit Condition

An architrino $i$ experiences self-hit at reception time $T_r$ if there exists $T_t<T_r$ such that:

$$
\|\mathbf X_i(T_r) - \mathbf X_i(T_t)\| = c_f(T_r-T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-baa274dff3803dde)

**Geometric interpretation:** The architrino's current position $\mathbf X_i(T_r)$ lies on the causal wake surface emitted from its past position $\mathbf X_i(T_t)$.

**Requirements:**

1. **Emission-to-reception geometry**: The chord displacement must satisfy the self-hit equality above. Spatial curvature is not required. Constant-velocity straight motion has no noncoincident root when its speed differs from $c_f$; at speed $c_f$ it gives the degenerate riding case rather than an isolated simple root. Variable-speed straight motion can satisfy the equality at an isolated simple root.
2. **Super-field-speed interval history**: the speed must exceed $c_f$ somewhere on the interval from emission to reception, except for the degenerate straight field-speed riding case excluded by the branch Jacobian condition.

For a derived geometric counterexample to a curvature requirement, take the prescribed path $\mathbf X(T)=((T+T^2)/2,0,0)$ in units with $c_f=1$, on an interval containing $[0,1]$ and lying above $T=-1/2$. Its velocity is $(1/2+T,0,0)$ and its acceleration is $(1,0,0)$, so its spatial path is regular and straight. At $T_r=1$ and $T_t=0$, both displacement and delay equal one. With reception fixed, the root function is $F(1,s)=\|\mathbf X(1)-\mathbf X(s)\|-(1-s)=s(1-s)/2$ near $s=0$, and $\partial_sF(1,0)=1/2\ne0$. This proves that straight accelerated histories can have noncoincident simple self-hit roots. It does not establish that this prescribed path is realized by the full master equation; that requires acceleration balance with the complete interacting history.

##### Multiple Self-Hits (Plural)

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

[View →](../../../../../equation-mapping.html#corpus-equation-77a4f0ea28904251)

where $\sigma_{ii} = +1$ (like polarities repel), so each self-hit contributes an **outward** (repulsive) acceleration.

##### Persistent Memory (Self-Hit After Slowing Down)

**Critical clarification:**

Self-hit is **not** instantaneously tied to current velocity. An architrino that has **previously** exceeded $\|\mathbf V\| > c_f$ and emitted wake surfaces can **later slow down** to $\|\mathbf V\| < c_f$ and **still receive self-hits** from those earlier emissions.

**Scenario:**

1. At time $T_1$: Architrino accelerates to $\|\mathbf V\| > c_f$ and emits wake surfaces while in super-field-speed regime.
2. At time $T_2 > T_1$: Architrino slows down to $\|\mathbf V\| < c_f$ (e.g., due to partner attraction or external acceleration contributions).
3. At time $T_3 > T_2$: The architrino's trajectory curves such that it intersects one of the wake surfaces emitted at $T_1$ (when $\|\mathbf V\| > c_f$).

**Result:** Self-hit occurs at $T_3$ even though current velocity $\|\mathbf V(T_3)\| < c_f$.

**Implication:** Self-hit is a **path-history memory effect**. Its contribution to the architrino's current acceleration depends on which past emissions satisfy the self-hit equality and the applicable branch conditions, not just on its instantaneous state. Curvature is part of the scenario above, not a general requirement.

**Non-Markovian nature:** Knowing $\mathbf X_i(T_r)$ and $\mathbf V_i(T_r)$ is insufficient to determine $\mathbf A_i(T_r)$. The **full past worldline** $\{\mathbf X_i(T') : T' < T_r\}$ is needed to identify all causal self-hit times $T_t \in \mathcal{C}_{ii}(T_r)$.

##### Self-Hit as an Outward Barrier Mechanism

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

#### Worked Examples (Analytic Baselines)

##### Stationary Opposite Charges (Radial Fall)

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

[View →](../../../../../equation-mapping.html#corpus-equation-f76f00bdf41efe4e)

The factor of two adds the equal inward accelerations. Replacing $r_p(T)$ by $r(T)$ is a separate slow-history approximation requiring $|x(T_t)-x(T)|\ll r(T)$; replacing $W_p^{\mathrm{acc}}$ by one additionally requires small transmitter speed compared with $c_f$. Neither approximation follows from the initial separation.

**Solution structure:** The slow, single-branch calibration has the same quadrature structure as Keplerian radial fall. An accepted branch must keep the same-record $D_t$, $D_r$, and $W^{\mathrm{acc}}$ record.

**Scope:** The partner contribution is attractive on this symmetric chart. Continue this reduction only while its single-root and interval-speed assumptions hold; it supplies no global sub-field-speed or collision conclusion.

##### Sub-Field-Speed Circular Orbit

**Setup:**
- Two opposite polarities in symmetric circular orbit at radius $R$, speed $v < c_f$
- No self-hits (sub-field-speed regime)

**Partner contribution:** The circular transmitter-side geometry nominates an inward radial diagnostic and a tangential-sign diagnostic. In the canonical Master EOM, those records are not acceleration verdicts until the same partner branch emits $D_t$, $D_r$, and $W^{\mathrm{acc}}$.

**Result:** The transmitter-side circular sign record is an orientation diagnostic, not the proof. The exact receiver-side calculation later in this chapter supplies the canonical weighted acceleration and proves that the principal partner branch cannot be a constant-speed circle because its tangential acceleration is strictly positive. Stability of a broader multi-root or medium-coupled branch remains a separate question.

##### Maximum-Curvature Orbit (Self-Hit Barrier)

**Setup:**
- A candidate opposite-polarity branch reaches super-field-speed curved history after a non-circular contraction, capture, or forced branch transition
- Self-hits activate → repulsive outward acceleration

**Geometric definition (Null Separatrix):** For an active causal root $T_t \in \mathcal{C}_{ii}(T_r)$ on the self-hit branch, define

$$
J_{ii}(T_r;T_t)\equiv 1-\frac{\mathbf V_i(T_t)\cdot \hat{\mathbf{r}}_{ii}(T_r;T_t)}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cdcbaeed1328ec5f)

The maximum-curvature binary (MCB) boundary is the Jacobian-degenerate set

$$
J_{ii}(T_r;T_t)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2f93531dee60f25e)

with approach from the declared side $J_{ii}>0$. This is loss of transversality in the emission-time root equation: its derivative with respect to $T_t$ vanishes at fixed reception. Tangency of the receiver to a fixed past-emission wake instead requires $D_{r,ii}=0$. The two conditions coincide on the uniform-circular root chart discussed below, but not on a general curved history.

**Why this is a hard wall in the exact theory:** In the exact branch-resolved acceleration, the self-hit contribution carries the factor

$$
\frac{W_{ii}^{\mathrm{acc}}(T_r;T_t)}{r_{ii}^2(T_r;T_t)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-864cdc4c73133e01)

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

#### Informational Ambiguity at the Receiver

##### Limited Information Per Hit

From the perspective of the receiving architrino, the information carried by an intersecting causal wake surface is **limited**. The receiver only knows:

1. The **net strength** of the potential at the point of intersection, represented by the acceleration magnitude $\|\mathbf A\|$ on the retained hit record.
2. The **unoriented line of action** through its current position (the line along which the acceleration points).

The receiver does **not** have direct knowledge of:
- The transmitter's identity (which architrino $j$?)
- The transmitter's precise distance $r_{ij}$ (without additional assumptions)
- The transmitter's velocity at emission $\mathbf V_j(T_t)$

##### Ambiguity: Electrino vs Positrino on Opposite Sides

A particularly important ambiguity: the receiver cannot distinguish between:

- A **negative potential** due to an Electrino (polarity $-\epsilon$) on one side of the line of action, and
- A **positive potential** due to a Positrino (polarity $+\epsilon$) on the **opposite side** of the same line,

if the resulting radial acceleration is the same.

**Example:** An acceleration **towards** a point along the line of action could be interpreted as:
- Attraction to a Positrino at that point, **or**
- Repulsion from an Electrino located at the diametrically opposite point on the same line.

##### Rest-Frame Recast (Useful Inference Device)

One finite, nonzero per-hit acceleration can be matched at one reception event by a stationary surrogate transmitter ($\|\mathbf V\|=0$) on the same unoriented line of action. For fixed coupling $\kappa>0$ and fixed nonzero transmitter and receiver polarities $q_t,q_r$, its acceleration weight is $W_s^{\mathrm{acc}}=1$. The measured magnitude therefore fixes its separation to $r_s=\sqrt{\kappa|q_tq_r|/\|\mathbf A_{\mathrm{hit}}\|}$, where $\mathbf A_{\mathrm{hit}}$ is the single contribution being matched; the polarity product fixes which side of the receiver gives the required direction. For an actual hit at separation $r$ with finite positive weight $W^{\mathrm{acc}}$, this is $r_s=r/\sqrt{W^{\mathrm{acc}}}$. Its emission time is then fixed by the causal condition, $T_{t,s}=T_r-r_s/c_f$. Separation and emission time cannot be chosen independently while preserving that magnitude and the same coupling and polarities.

The surrogate uses the same per-hit acceleration law, with the actual transmitter's weight absorbed into the surrogate separation. It matches this instantaneous acceleration vector, not the actual transmitter weight, trajectory, potential record or later response. Allowing different unknown transmitter velocities and histories still leaves the actual transmitter distance undetermined; the uniquely fixed distance within the stationary-surrogate class is not a measurement of that transmitter distance.

This construction is an inference device for comparing configurations consistent with one finite hit. It does not apply directly to a divergent singular hit or establish a dynamically realized replacement history.

##### Superposition Complicates Inference

The ambiguity is compounded by **superposition**: The net potential at any instant is the sum of all intersecting expanding causal wake surfaces. A measured potential along a single radial can be the consequence of a **complex confluence of wakes** from many different transmitters located along that line of action, arriving from both directions.

**Consequence:** The receiver experiences a **deterministic acceleration** (given full microstate knowledge, as known to the $\mathbb{U}_{\text{now}}$ universe-state perspective), but has **incomplete local information** about the transmitter configuration.

##### Connection to Quantum Measurement Uncertainty

This limited, unoriented, and transmitter-ambiguous information at the hit level is a candidate bridge to effective quantum-like behavior and measurement uncertainty from deterministic micro-dynamics. The bridge remains a closure target until the coarse-grained state map and record-formation dynamics are derived:

- **Wave function transition**: $\psi$ may be interpreted as a coarse-grained representation of the wake-defined potential landscape only after a density/phase map has been supplied.
- **Measurement interaction**: an outcome is a record formed by assembly interactions and causal-hit history, not by adding a fundamental collapse postulate at this level.
- **Uncertainty**: the native candidate mechanism is informational ambiguity at the receiver plus unresolved microstate sensitivity, not ontic randomness.

### Parameters and Numerical Implementation

#### Parameter Definitions

The parameters of the Master Equation are:

| **Parameter** | **Symbol** | **Working convention** | **Dimensional** | **Comment** |
|:--------------|:-----------|:----------------------|:----------------|:------------|
| Wake speed | $c_f$ | Set to 1 in numerical instantiations; retained symbolically in derivations | $\mathrm{L}\,\mathrm{T}^{-1}$ | Propagation speed in the causal constraint |
| Coupling constant | $\kappa$ | Universal coupling parameter | $\mathrm{L}^3\,\mathrm{T}^{-2}\,\mathrm{Q}^{-2}$ | Controls the strength of the inverse-square interaction |
| Architrino polarity unit | $\epsilon$ | $\lvert e \rvert / 6$ | $\mathrm{Q}$ | Fundamental polarity magnitude |

The numerical convention $c_f=1$ fixes the relation between length and time units. The coupling $\kappa$ sets the acceleration scale, and $\epsilon$ sets the polarity magnitude. Auxiliary calculations may also introduce a causal-surface width $\eta$ and spatial core scale $\epsilon_c$, both with dimensions of length, and a history depth $h$ with dimensions of time. These are approximation or proof conventions, not additional parameters of the postulated law. Claims about the Master Equation require the corresponding regulator limits and proof that omitted history contributes nothing or a controlled error.

#### Numerical Implementation Notes

##### Delay Root-Finding Algorithms

At each reception step $T_r$, the numerical integrator must solve the **implicit causal constraint** for each transmitter $j$:

$$
\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f(T_r-T_t), \quad T_t<T_r
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d3bb81527b84a791)

**Algorithm (schematic):**

1. For each transmitter $j$, search the history buffer $\{\mathbf X_j(T') : T' < T_r\}$ for all $T_t$ satisfying the constraint.
2. Use **bisection** or **Newton-Raphson** to refine roots to tolerance $\epsilon_{\text{root}}$.
3. If multiple roots exist (multi-hit regime), enumerate all; sum their contributions.
4. If no roots exist (transmitter too far away or not yet causal), skip transmitter $j$ at this time step.

**Efficiency:** Use **history binning** or **spatial hashing** to avoid exhaustive search over all past times.

###### Spatial Hashing for History Buffers

**Search cost:** A direct scan over $N$ receivers, $N$ transmitters, and $M$ retained samples per transmitter requires $O(N^2M)$ sample checks before root refinement. Its practical cost depends on the history representation, tolerances, hardware, and root geometry; no fixed particle-count limit follows from this operation count.

**Spatial indexing:** A hash grid can reduce the number of history samples visited when the queried neighborhoods have controlled occupancy. It must index retained emission positions, since current transmitter positions do not locate older wake centers. If many retained samples occupy every queried neighborhood, the scan can still approach the direct-search cost. An expected complexity bound requires an explicit occupancy and history model; performance claims require measured wall time at fixed accuracy.

**Implementation notes:**
- Partition spatial domain into cubic cells of side length $\Delta_{\text{cell}} \approx c_f T_{\text{history,max}}$
- Bin retained emission positions with their transmitter identities and emission times into cells
- For receiver at $\mathbf X_i(T)$, only search cells within causal radius $r_{\text{max}} = c_f T_{\text{history}}$
- Update hash grid incrementally (not from scratch each step)

##### Time-Stepping Schemes for DDEs

The Master EOM is a **state-dependent DDE** (delay depends on the solution itself). Standard ODE integrators (e.g., RK4) must be adapted:

**Recommended methods:**

- **Fixed-point iteration** with predictor-corrector (for implicit delays)
- **Adaptive time-stepping** (small $\Delta T$ when roots are close or numerous)
- **Event detection** for exact root crossings (optional; improves accuracy when evaluating individual causal hits)

**Resolution and stability:** For a fixed emission event the gap $g(T_r,T_t)=r(T_r,T_t)-c_f(T_r-T_t)$ satisfies $\partial_{T_r}g=-D_r$. Away from a stationary crossing, its local width is traversed on the scale $\eta/|D_r|$, so resolving a finite-width contribution requires steps small relative to that scale or an event treatment that resolves the crossing independently. At $D_r=0$, higher derivatives determine the local traversal scale. For example, with $c_f=1$, a receiver approaching a stationary emission center at speed ten has $|D_r|=11$; the rule $\Delta T_r<\eta/c_f$ alone can miss the crossing. Emission-time quadrature similarly needs control of $D_t$ and singular-root neighborhoods. These are resolution conditions, not an integrator-stability theorem; convergence and stability must be checked for the chosen history interpolation, quadrature, and time-stepping method.

##### Emission-to-Receiver Provenance Tracking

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

### Analytic Regimes and Remaining Derivations

#### Summary and Key Takeaways

##### What This Document Establishes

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

[View →](../../../../../equation-mapping.html#corpus-equation-12b8c03c2ee11dd1)

**Key features:**

1. **Event-local at the receiver**: Only intersecting delayed causal wake surfaces contribute (no action-at-a-distance).
2. **Non-Markovian**: Depends on full path history (self-hit memory).
3. **Superposition**: Linear sum over all transmitters and causal roots.
4. **Self-hit**: Repulsive same-transmitter interaction when $\mathcal{C}_{ii}(T_r)$ is nonempty with a valid transversality floor and a retained transmitter-side acceleration weight; super-field-speed interval history is proved necessary for simple nontrivial roots and can persist as memory after slowing down.
5. **Radial line of action with transmitter-side weighting**: No magnetic or velocity-cross-product terms; all per-hit accelerations point along $\hat{\mathbf{r}}_{ij}$, with magnitude modulated by $W_{ij}^{\mathrm{acc}}=c_f/|D_{t,ij}|$.

##### Implications for Emergent Phenomena

The equation supplies the microscopic input for later emergence claims, but it does not by itself prove those claims. The status split is:

- **Binary stabilization**: supported by self-hit barriers and circular/spiral benchmarks; exact stable branches still require certified branch charts and tangential-power closure.
- **Noether braids and particle assemblies**: downstream assembly claims that must be derived from multi-body causal-root locking and hierarchy averaging.
- **Quantum behavior**: an effective closure target based on non-Markovian memory, attractor basins, and receiver-level informational ambiguity.
- **Observer-level geometry and gravity**: effective descriptions that must be recovered from Noether sea constitutive response and clock/ruler closure, not inserted into the substrate law.
- **Cosmology**: an effective observer-side program tied to Noether sea evolution, transport, and clock-rate comparison; the Euclidean void itself is not claimed to expand.

---

#### Fully general case (arbitrary N, arbitrary trajectories)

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

#### Ideal / symmetric cases where analytic work is realistic

The most tractable cases are the highly symmetric regimes in which closed forms or controlled approximations remain plausible.

##### Static / quasi-static limit (Coulomb analogue)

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

##### Two-body, 1D radial motion (head-on, no angular momentum)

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

  [View →](../../../../../equation-mapping.html#corpus-equation-6686eebbecb0c417)

  which has an exact analytic solution for $r(T)$ (same mathematics as Kepler fall-to-center).

The reduction permits the following steps:

- Write the exact integral for $T(r)$, and invert in special cases.
- Then treat causal delay as a small parameter $\epsilon_\mathrm{delay} \sim r/c_f T$ and develop a systematic expansion.

The reduced problem is analytic up to standard quadratures, with causal-delay corrections available as a systematic perturbation series.

This slow-motion reduction supplies no continuation through coincidence or a self-root birth. Those events require the complete delayed equation in an admitted solution class. A finite trajectory of a softened auxiliary equation establishes only that model's behavior; recovering a passage, rebound, or recurrence under the Master Equation requires a separate limit and uniqueness result for the complete histories.

---

##### Sub-Field-Speed Two-Body Uniform Circular Orbit

Consider the symmetric opposite-polarity circular ansatz
$$
\mathbf X_1(T)=R(\cos\omega T,\sin\omega T,0),
\qquad
\mathbf X_2(T)=-\mathbf X_1(T),
\qquad
\beta_f\equiv \frac{v}{c_f}=\frac{\omega R}{c_f}\in(0,1)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-72b39c8fee9daa24)

Fix receiver $1$ at reception time $T_r$ and let the unique partner emission time be $T_t=T_r-\Delta$, with
$$
\xi\equiv \frac{\omega\Delta}{2}\in\left(0,\frac{\pi}{2}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4f5945bf534e7ed5)

Write $\mathbf{e}_r(T_r)=(\cos\omega T_r,\sin\omega T_r,0)$ and $\mathbf{e}_\theta(T_r)=(-\sin\omega T_r,\cos\omega T_r,0)$ for the receiver polar frame.

##### Proposition (Unique partner branch and exact delay equation)

In the symmetric sub-$c_f$ circular ansatz, the partner branch is unique and its delay angle $\xi$ is the unique solution of
$$
\cos\xi=\frac{\xi}{\beta_f},
\qquad
0<\xi<\frac{\pi}{2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b1d4848f1b734df9)

**Proof.** The partner separation is
$$
\mathbf{r}_{12}(T_r;T_t)
=
\mathbf X_1(T_r)-\mathbf X_2(T_t)
=
R\big(\mathbf{e}_r(T_r)+\mathbf{e}_r(T_r-\Delta)\big)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fdeb59abb334a594)

so
$$
r_{12}(T_r;T_t)=2R\cos\frac{\omega\Delta}{2}=2R\cos\xi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a0ff21e01ad6554f)

The causal condition $r_{12}=c_f\Delta$ therefore becomes
$$
2R\cos\xi=c_f\frac{2\xi}{\omega}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-714d033f2af4f39e)

hence $\cos\xi=\xi/\beta_f$. Define $h_{\beta_f}(\xi)=\cos\xi-\xi/\beta_f$ on $[0,\pi/2]$. Then
$$
h_{\beta_f}(0)=1>0,
\qquad
h_{\beta_f}\!\left(\frac{\pi}{2}\right)=-\frac{\pi}{2\beta_f}<0,
\qquad
h_{\beta_f}'(\xi)=-\sin\xi-\frac{1}{\beta_f}<0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-375864eec50b12d1)

So $h_{\beta_f}$ is strictly decreasing and has exactly one root on $(0,\pi/2)$. $\square$

##### Lemma (Circular root-playback identity)

On every nondegenerate root of the uniform circular partner and self-hit charts, the receiver-side factor equals the transmitter-side factor:
$$
D_r=D_t.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cca1f75acb52bbee)

For the partner branch below, both transmitter and receiver velocity projections onto $\hat{\mathbf r}_{12}$ equal $-v\sin\xi$. For a uniform circular self root, the same rotational symmetry makes the transmitter and receiver projections equal on the same signed chord sheet. Thus the signed playback derivative is one, but the acceleration weight remains
$$
W^{\mathrm{acc}}=\frac{c_f}{|D_t|}=\frac{1}{|J^t|}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6b2d48f2d39ccb09)

Root playback and acceleration strength do not cancel one another.

##### Proposition (Exact partner-only circular receiver-side decomposition)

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

[View →](../../../../../equation-mapping.html#corpus-equation-6be01316b043d538)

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

[View →](../../../../../equation-mapping.html#corpus-equation-fe7254e0a9fa1325)

Therefore the exact radial and tangential components are
$$
a_r^{(\mathrm{part})}
=
-\frac{\kappa |q_1q_2|}
{4R^2\cos\xi\,(1+\beta_f\sin\xi)}<0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2d0a7a6768b194a0)

$$
a_\theta^{(\mathrm{part})}
=
\frac{\kappa |q_1q_2|\,\sin\xi}
{4R^2\cos^2\xi\,(1+\beta_f\sin\xi)}
>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-433daa8cd3c7afac)

**Proof.** Using
$$
\mathbf{e}_r(T-\Delta)=\cos(2\xi)\,\mathbf{e}_r(T)-\sin(2\xi)\,\mathbf{e}_\theta(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3e5b43d41414eed8)

one finds
$$
\mathbf{r}_{12}
=
R\big(\mathbf{e}_r(T)+\mathbf{e}_r(T-\Delta)\big)
=
2R\cos\xi\left(\cos\xi\,\mathbf{e}_r(T)-\sin\xi\,\mathbf{e}_\theta(T)\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2a09150c83a20afb)

which gives the stated $r_{12}$ and $\hat{\mathbf{r}}_{12}$. The transmitter velocity at emission is
$$
\mathbf V_2(T_t)
=
-v\,\mathbf{e}_\theta(T-\Delta)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1aba8313d232592a)

and
$$
\mathbf{e}_\theta(T-\Delta)\cdot\hat{\mathbf{r}}_{12}=\sin\xi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-de4c138b26be7a5b)

so
$$
\mathbf V_2(T_t)\cdot\hat{\mathbf{r}}_{12}=-v\sin\xi,
\qquad
J_{12}^{t}=1-\frac{\mathbf V_2(T_t)\cdot\hat{\mathbf{r}}_{12}}{c_f}=1+\beta_f\sin\xi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-403fead705cd58eb)

The receiver velocity is $\mathbf V_1(T)=v\mathbf e_\theta(T)$, and
$$
\mathbf V_1(T)\cdot\hat{\mathbf r}_{12}=-v\sin\xi.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cf9cd42b9c09c4f1)

Therefore $D_r=D_t=c_f(1+\beta_f\sin\xi)$ and $W_{12}^{\mathrm{acc}}=(1+\beta_f\sin\xi)^{-1}$ on this uniform circular branch. Because $\sigma_{12}=-1$ for opposite polarities, the canonical branch acceleration is $-\kappa|q_1q_2|\hat{\mathbf{r}}_{12}/[r_{12}^2(1+\beta_f\sin\xi)]$, and projecting onto $\mathbf{e}_r(T)$ and $\mathbf{e}_\theta(T)$ yields the stated components. Since $\xi\in(0,\pi/2)$, every denominator is positive and $\sin\xi>0$, proving the sign claims. $\square$

##### Corollary (Tangential positivity and circular nonexistence)

Within the isolated partner-only circular ansatz, the tangential power is strictly positive:
$$
\mathbf A_{12}\cdot\mathbf V_1(T)=v\,a_\theta^{(\mathrm{part})}>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ea17bde5cab587ad)

Therefore the isolated opposite-polarity binary cannot realize an exact constant-speed circle within this sub-field-speed, principal-partner ansatz.

**Interpretation.** These are the exact transmitter-side partner-only circular formulas needed elsewhere in the chapter. They show that the delayed partner branch supplies inward radial pull, but it also drives the motion forward along $\mathbf{e}_\theta$. The transmitter-side denominator rescales both projections without changing their signs. Any tightening history must be certified on a non-circular branch or by an explicit finite-window conserved-account closure.

---

##### Super-Field-Speed Single-Architrino Uniform Circular Self-Hit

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

[View →](../../../../../equation-mapping.html#corpus-equation-7068a77891fbecbe)

Let $\Delta = T_r-T_t > 0$. Then:

$$
2R\left|\sin\frac{\omega \Delta}{2}\right| = c_f \Delta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ab50da214438c373)

Introduce the dimensionless variables
$$
\beta_f=\frac{v}{c_f}=\frac{\omega R}{c_f},
\qquad
\xi=\frac{\omega \Delta}{2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-935b7ec9ca41568a)

Then the circular self-hit condition becomes
$$
\left|\sin\xi\right|=\frac{\xi}{\beta_f},
\qquad 0<\xi\le\beta_f
$$

[View →](../../../../../equation-mapping.html#corpus-equation-caaedd3110ac60e9)

For fixed $\beta_f>1$, the admissible self-hit set is therefore **finite**, not infinite: roots are exactly the intersections of $\left|\sin\xi\right|$ with the line $\xi/\beta_f$ in $0<\xi\le\beta_f$. Each sine half-wave is strictly concave after taking its absolute value and has at most two positive intersections with the line, so only finitely many roots occur. The endpoint $\xi=\beta_f$ is included when $|\sin\beta_f|=1$; for example, $\beta_f=\pi/2$ gives a noncoincident root with separation $2R$ and $J=1$. Dropping the absolute value restricts the calculation to the positive-sine sheets and omits physical roots on alternating half-windings.

The principal branch turns on at $\beta_f=1$. Writing $\beta_f=1+\mu$ with $\mu>0$ small, the smallest root obeys
$$
\xi_0 \sim \sqrt{6\mu},
\qquad
\Delta_0 \sim \frac{2\sqrt{6\mu}}{\omega},
\qquad
r_0=c_f\Delta_0\sim 2R\sqrt{6\mu}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a171d1c27affaece)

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

[View →](../../../../../equation-mapping.html#corpus-equation-f8e5991668be6a70)

On the principal branch,
$$
J_0 \sim 2\mu
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b238d35188b14339)

The transmitter-side coarea diagnostic therefore scales like
$$
\frac{1}{r_0^2|J_0|}
\sim
\frac{1}{48R^2\,\mu^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6ba64c728c0f9dc0)

This is also the canonical transmitter-side scaling on the nondegenerate side of the uniform circular chart, because $W_0^{\mathrm{acc}}=1/|J_0|$. Thus the principal self-root amplitude scales as $O(\mu^{-2})$ near its coincident endpoint birth. The endpoint exclusion alone does not make that transition finite; it remains a failed singular event until one regularized treatment certifies a finite accepted impulse and the corresponding conserved accounts.

Higher branches are also tractable. For the circular root function
$$
g_{\beta_f,s}(\xi)\equiv s\sin\xi-\frac{\xi}{\beta_f},\qquad s=\operatorname{sgn}(\sin\xi)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e92d1f3302a66cdd)

new admissible roots can appear only at interior tangencies satisfying
$$
g_{\beta_f,s}(\xi)=0,
\qquad
g_{\beta_f,s}'(\xi)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-768dda4ec2f623ad)

Eliminating $\beta_f$ gives the tangency equation
$$
\tan\xi = \xi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e7d9e9566129f08d)

and the corresponding threshold speed is
$$
\beta_f^\star = s\sec\xi^\star=|\sec\xi^\star|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-71f6a502702f36ca)

At every such tangency,
$$
J^\star = 1-\beta_f^\star s\cos\xi^\star = 0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b3db123d26853a19)

Thus every higher-winding interior branch birth occurs on a Jacobian-null boundary. The principal branch instead emerges from the excluded coincident endpoint at $\beta_f=1$; neither statement licenses evaluating a singular birth with the simple-root formula.

> **Proposition (Signed higher-winding circular branch birth).** The circular distance equation should be read branchwise as
> $$
> g_{\beta_f,s}(\xi)\equiv s\sin\xi-\frac{\xi}{\beta_f}=0,
> \qquad
> s=\operatorname{sign}(\sin\xi)\in\{+1,-1\}.
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-9fde524d2e04ec58)
>
> For each higher half-winding $n\ge 1$, set
> $$
> I_n=\left(n\pi,\left(n+\frac{1}{2}\right)\pi\right),
> \qquad
> s_n=(-1)^n,
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-1bd1b458d4df8410)
>
> and let $\xi_n^\star\in I_n$ be the unique positive solution of
> $$
> \tan\xi_n^\star=\xi_n^\star.
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-e8acc8226da06dbd)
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

> [View →](../../../../../equation-mapping.html#corpus-equation-6956c72d0eca2d44)
>
> If
> $$
> a_n=\left(n+\frac{1}{2}\right)\pi,
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-59fe7430f5c0ed9e)
>
> then
> $$
> \xi_n^\star=a_n-\frac{1}{a_n}+O(a_n^{-3}),
> \qquad
> \beta_n^\star=a_n-\frac{1}{2a_n}+O(a_n^{-3}).
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-5cbad85fdee8bdaa)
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

> [View →](../../../../../equation-mapping.html#corpus-equation-4bd37897d39af357)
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

> [View →](../../../../../equation-mapping.html#corpus-equation-4c11c3efca576f80)
>
> Thus a higher-winding fold creates a signed root pair on a Jacobian-null boundary. Since $r_{n,\pm}\to 2R\xi_n^\star/\beta_n^\star\neq0$, the transmitter-side diagnostic part of the branch kernel scales as
> $$
> \frac{1}{r_{n,\pm}^2|J_{n,\pm}|}
> =
> O(\mu^{-1/2}).
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-268dd099077af803)
>
> The transmitter-side root derivative is:
> $$
> g_{\beta_f,s_n}'(\xi_{n,\pm})
> =
> s_n\cos\xi_{n,\pm}-\frac{1}{\beta_f}
> =
> -\frac{J_{n,\pm}}{\beta_f},
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-0b3537df58b39163)
>
> The statistic defined in [Causal Action Functional](../../../../markdown/aaa/dynamics/causal-action-functional.md#core-functional-definitions) sums the magnitudes of the received contributions. Each contribution already contains the root weight $W^{\mathrm{acc}}=c_f/|D_t|=1/|J^t|$. Multiplying by $|g_{\beta_f,s_n}'|^{-1}$ again would count the same root-selection factor twice. Because the chord length tends to a positive value while $|J^t|$ decreases in proportion to $\sqrt{\mu}$, each contribution grows as $O(\mu^{-1/2})$.
>
> This result compares uniform circles at different speeds. It does not describe how quickly an evolving trajectory approaches a root birth, so it does not establish whether the contribution has a finite integral over reception time. The statistic is also distinct from a variational action, whose defining integral and measure require their own analysis. Neither the statistic nor the acceleration receives an additional signed root-playback factor.

> Circular self-hit counts remain linearly bounded in $\beta_f$. A one-sign subchart has
> $$
> N_{\text{self}}^{(+)}(\beta_f)=\frac{\beta_f}{\pi}+O(1),
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-863203b676e23cf9)
>
> The full $|\sin\xi|$ chart includes both signs and has $N_{\mathrm{self}}(\beta_f)=2\beta_f/\pi+O(1)$. The coefficient changes because each higher sine half-wave, rather than only the positive half-waves, can contribute two roots.

> **Benchmark Proposition (Circular branch-count bound).** In the symmetric circular benchmark, if the speed ratio obeys
> $$
> |\beta_f(T)|\le \beta_{\max}<\infty
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-66b62f4a0667b726)
>
> uniformly, then the active circular self-hit count is uniformly bounded:
> $$
> N_{\mathrm{self}}(T)
> \le
> \frac{2\beta_{\max}}{\pi}+C_{\mathrm{circ}},
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-d7075f59d87f4e1f)
>
> where
> $$
> C_{\mathrm{circ}}
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-711e4bc86f951bbd)
>
> can be taken to be $2$. The first half-wave contributes at most one positive root and every subsequent half-wave intersecting $0<\xi\le\beta_f$ contributes at most two. The number of intersecting half-waves is at most $\lfloor\beta_f/\pi\rfloor+1$, giving $N_{\mathrm{self}}\le2\lfloor\beta_f/\pi\rfloor+1\le2\beta_f/\pi+1$ whenever roots exist; the stated constant also covers empty-root cases. This is a derived bound for the prescribed uniform circular equation, not for a nonuniform history whose instantaneous speed is merely bounded. The general continuation criterion still requires branch-count control for its own trajectory class, together with separation, transversality, and history-boundary control. Bounded speed alone does not provide that theorem.

This circular benchmark already:

- Gives us analytic control of the causal roots (as solutions of a simple scalar transcendental),
- Lets us write the transmitter-side self-acceleration target as
  $$
  \mathbf A_\text{self}(T) =
  \sum_n \kappa \frac{q^2}{r_n^2}W_{n}^{\mathrm{acc}}\hat{\mathbf{r}}_n
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-4c42d36557705a15)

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

[View →](../../../../../equation-mapping.html#corpus-equation-188199d4b3e7c81e)

Resolving the line-of-action direction into the instantaneous circular frame gives
$$
\hat{\mathbf{r}}(\xi)=\sin\xi\,\mathbf{e}_r+\cos\xi\,\mathbf{e}_\theta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b4e31683228d4263)

With
$$
C=\frac{\kappa q^2}{4R^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c5b91b300948a7b5)

and uniform-circular transmitter-side acceleration weight
$$
W_s^{\mathrm{acc}}(\xi)=\frac{c_f}{|D_t(\xi)|}=\frac{1}{|J(\xi)|},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-13c9cbae710dd5dd)

the branchwise self-hit projections are therefore
$$
a_r(\xi)=C\frac{\beta_f}{\xi|J(\xi)|},
\qquad
a_\theta(\xi)=C\frac{\beta_f^2\cos\xi}{\xi^2|J(\xi)|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6d35860891c97a79)

Thus the radial projection is outward on every active self root, while the tangential projection is controlled entirely by the sign of $\cos\xi$.

> **Proposition (Circular self-hit radial sign and principal tangential threshold).** On every nondegenerate root of the full uniform-circular self-hit equation, the radial projection is strictly outward. On the principal root $\xi_0\in(0,\pi)$, the tangential projection is forward for $1<\beta_f<\pi/2$, zero at $\beta_f=\pi/2$, and backward for $\beta_f>\pi/2$.
>
> **Proof.** On the full signed chart, let
> $$
> s_\xi=\operatorname{sign}(\sin\xi)
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-abc9d0c7fcfb621b)
>
> so
> $$
> \hat{\mathbf r}(\xi)
> =
> |\sin\xi|\,\mathbf e_r+s_\xi\cos\xi\,\mathbf e_\theta
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-484a0f5847f8fa29)
>
> The canonical multiplier $C/(\sin^2\xi\,|J|)$ is positive away from a fold. Therefore the radial coefficient is proportional to $|\sin\xi|>0$, while the tangential sign is $\operatorname{sign}(s_\xi\cos\xi)$. On the principal branch $s_\xi=+1$ and
> $$
> \beta_f=\frac{\xi_0}{\sin\xi_0}
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-a1edf960321b7a3d)
>
> is strictly increasing on $(0,\pi)$ because $\sin\xi_0-\xi_0\cos\xi_0>0$. The tangential sign changes only at $\xi_0=\pi/2$, where the root equation gives
> $$
> \beta_f=\frac{\pi/2}{\sin(\pi/2)}=\frac{\pi}{2}
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-8c009bde02192ca0)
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

[View →](../../../../../equation-mapping.html#corpus-equation-0e346dceb745708d)

and
$$
A_{\theta,\mathrm{src}}^{\mathrm{diag}}(\beta_f)
=
-\frac{C\beta_f}{12}+O(C\log\beta_f)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5da8fca0c916985c)

The corresponding absolute tangential activity is
$$
\sum_{\xi_n}|a_{\theta,\mathrm{src}}^{\mathrm{diag}}(\xi_n)|
=
\frac{C\beta_f}{6}+O(C\log\beta_f)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8b1b77533dc41262)

These are formal simple-root transmitter-side sums, not accepted global acceleration certificates, because their treatment of fold neighborhoods and coincident branch births is incomplete. The signed tangential constants must be recomputed with the same regulated event convention before any cancellation estimate is accepted.

The full signed $|\sin\xi|$ circular chart uses $s=\operatorname{sign}(\sin\xi)$ and
$$
s\sin\xi=\frac{\xi}{\beta_f},
\qquad
J=1-\beta_f s\cos\xi,
\qquad
\hat{\mathbf{r}}(\xi)=|\sin\xi|\,\mathbf{e}_r+s\cos\xi\,\mathbf{e}_\theta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-05b1617dca4d0fe5)

Thus the full signed-chart projections, including the canonical transmitter-side weight, are
$$
a_r^{|\sin|}(\xi)=C\frac{\beta_f}{\xi|J(\xi)|},
\qquad
a_\theta^{|\sin|}(\xi)=C\frac{\beta_f^2s\cos\xi}{\xi^2|J(\xi)|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d451bacb40a64361)

The radial contribution is still outward on every active self root. The tangential contribution is forward on each left sheet and backward on each right sheet, independent of the sine-lobe sign. Pure circular self-hit is therefore not tangentially neutral branchwise; it supplies outward radial support and signed forward/backward tangential activity that must be summed on the retained receiver-side ledger, without by itself proving or disproving full binary closure.

The complete root census follows from the absolute-value equation, not from the positive-sine subchart alone. In each higher lobe $\xi\in(n\pi,(n+1)\pi)$, $n\ge1$, a pair is born when
$$
\tan\xi_n^\star=\xi_n^\star,
\qquad
\beta_{f,n}^\star
=
\sqrt{1+(\xi_n^\star)^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-02336e43b9fa72c9)

The first two pair-birth speeds are
$$
\beta_{f,1}^\star\approx4.6033388488,
\qquad
\beta_{f,2}^\star\approx7.7897057675
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4433362582bfe60b)

At $\beta_f=8$, the five self-hit delay angles $\phi=2\xi$ are approximately
$$
319.2409^\circ,\quad
413.6433^\circ,\quad
632.7112^\circ,\quad
859.1794^\circ,\quad
911.8419^\circ
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a63159e1cf54b435)

The three-angle positive-sine census omits the two roots at $413.6433^\circ$ and $632.7112^\circ$. The additional pairs can reverse the sign of the summed self tangential contribution: on the formal simple-root chart, the first post-birth reversal occurs at $\beta_f\approx4.6914503106$, with analogous reversals after later births. Because every pair is born at $J=0$, these sign reversals are branch-chart measurements rather than accepted finite-event dynamics.

The independently executable [circular self-hit and binary analyzer](../../../../../scripts/equation-mapping/analyze-circular-self-hit-binary.mjs) enumerates each monotone half-lobe, checks every root against the Euclidean chord residual, and evaluates acceleration from the position and velocity vectors rather than replaying the scalar component formulas. In units $\kappa|q^2|/R^2$ with outward radial sign positive, its scan over $1<\beta_f<20$ gives two distinct results:

1. With the principal partner root plus every physical self root, the tangential total has no zero; its measured minimum is approximately $0.2389668633$ at $\beta_f\approx1.7972747766$. The radial total crosses from outward to inward at $\beta_f\approx1.8471246228$, so that crossing is real but has no exact relation to $\pi/2$.
2. With every physical partner root and every physical self root, the simple-root circular ledger does have simultaneous tangential-zero and inward-radial points. The first occurs at
   $$
   \beta_f\approx3.0703566254,
   \qquad
   A_{\mathrm{tan}}\approx0,
   \qquad
   A_{\mathrm{rad}}\approx-0.8196069638
   $$

   [View →](../../../../../equation-mapping.html#corpus-equation-ea7f82246f7ddeb6)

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

[View →](../../../../../equation-mapping.html#corpus-equation-8fc18133e8bb0aef)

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

[View →](../../../../../equation-mapping.html#corpus-equation-80adace57e20a127)

This closed form is the independent directional reference used by the executable check.

The full branchwise recomputation changes the existence verdict for that counterfactual. At the first three canonical emission-site candidates $\beta_f\approx3.0703566254$, $6.2184549634$, and $9.3764360282$, the extrapolated-direction radial coefficients are respectively $+0.1986630540$, $+0.1969175233$, and $+0.1881554019$, while the tangential coefficients are $-0.3350989817$, $-0.1271086141$, and $-0.0742863069$. Each row is outward and tangentially unbalanced. The counterfactual ledger develops replacement tangential zeros near $\beta_f\approx3.2253960989$, $6.2226379612$, and $9.3769260902$, but their radial coefficients remain outward. A scan through $1<\beta_f<20$ finds six tangential zeros and no simultaneous inward-radial point.

> Claim grade: measured for the stated counterfactual ledger. The reported residuals depend on the chosen line of action. In the [regular wake-transport derivation](#autonomous-emission-labeled-wake-transport), fixed-speed propagation determines the normal and the density of arriving surfaces. The canonical reception law uses that normal as its acceleration axis and weights the contribution linearly by density. Changing only the direction alters the response on the same roots. Moving the center also changes the roots and their weights. Recomputing the counterfactual ledger on those same canonical roots would refute the measurement if it gave a different residual pattern.

The equilibrium test precedes every stability test. Because all extrapolated-direction tangential zeros in the searched domain have outward radial acceleration, none is a circular equilibrium and no linearized delay spectrum about those rows is meaningful. The stability result is therefore not applicable after acceleration-balance failure; it is not a measured instability.

Falsifiers are direct. A negative canonical self-hit radial projection on any admissible circular root refutes the radial-sign proposition. Failure of the principal tangential term to change sign between $\beta_f=1.5$ and $\beta_f=1.65$ refutes the threshold result. A missed root with chord residual below the declared tolerance refutes the census. Recomputing the complete canonical ledger without the algebraic zero near $\beta_f=3.07036$ refutes the canonical measurement. Finding an extrapolated-direction tangential zero with negative radial coefficient inside $1<\beta_f<20$ refutes the counterfactual nonexistence measurement.

##### High-Speed-Ratio Partner and Self Circular Residual Status

The receiver-side partner branch has a clean high-speed asymptotic form. Let $\xi_p(\beta_f)$ solve
$$
\cos\xi_p=\frac{\xi_p}{\beta_f},
\qquad
0<\xi_p<\frac{\pi}{2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-78b7b3688a7645d2)

and set
$$
C=\frac{\kappa q^2}{4R^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c5b91b300948a7b5-2)

Then
$$
\xi_p=\frac{\pi}{2}-\frac{\pi}{2\beta_f}+O(\beta_f^{-2})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9ea553489defe825)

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

[View →](../../../../../equation-mapping.html#corpus-equation-ae29b84dc61b68ec)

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

[View →](../../../../../equation-mapping.html#corpus-equation-d76edda03c5a0739)

belong to the formal simple-root transmitter-side chart. They remain useful for comparing root families, but they do not certify a global acceleration residual or a large-$\beta_f$ circular exclusion until fold neighborhoods and coincident births share one accepted event convention. The complete unregularized simple-root sum has now been recomputed over $1<\beta_f<20$: the restricted principal-partner ledger stays tangentially positive, while the full partner-plus-self ledger has algebraic zeros after older partner-root births. The regulated chart must still be recomputed before either pattern is accepted as retained dynamics.

Thus the equal-magnitude bare circular chart remains an obstruction benchmark, not a closed no-go theorem. A retained constant-radius exclusion still requires positive transmitter-side floors, inactive gaps, finite memory depth, the receiver-side branch records, and signed radial/tangential residual closure on the same branch chart.

The circular self-hit and partner-hit formulas are kernel benchmarks. They are not the Noether braid model. The Noether braid model is the six-body branch chart containing self, partner, and inter-binary causal roots, with hierarchy averaging only where justified by separated scales and certified branch data.

---

##### Maximum-curvature binary (declared indexed-binary idealization)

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

[View →](../../../../../equation-mapping.html#corpus-equation-7705ed04455d82e7)

Stability is a different question: linearizing the delayed dynamics about the candidate orbit gives a delay operator
$$
L(\lambda)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4392713c122d5694)

and the characteristic equation
$$
\det(\lambda I-L(\lambda))=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ac2c8b20ba373624)

Any root with
$$
\operatorname{Re}\lambda>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8afcf893e20afec5)

is an unstable mode.

> **Target Proposition (MCB transverse stability diagnostic).** For any candidate bare two-body maximum-curvature binary, compute the linearized delay operator on radial and tangential perturbations. The null-separatrix self-hit wall may block the radial collapse channel but cannot supply centripetal acceleration on the circular chart. The complete unregularized circular partner-plus-self ledger has measured algebraic cancellation points, while the restricted principal-partner ledger remains tangentially positive on $1<\beta_f<20$. Thus a bare MCB should be treated as an uncertified organizing orbit in
> $$
> (R,v)
> $$

> [View →](../../../../../equation-mapping.html#corpus-equation-5bde4838410ecdfd)
>
> space until the net signed tangential balance and transverse eigenvalues are certified.

A bare MCB remains a candidate component or limiting scaffold until its complete history satisfies acceleration balance and its perturbations are analyzed. Additional locking structure changes the assembly problem; its necessity cannot be deduced from an instability that has not been established. The restricted partner-circle result is nonexistence within that constant-speed ansatz, not a stability verdict about an equilibrium.

The resulting status would be an analytic scaffold with a numerical stability check, not a closed-form certification.

---

##### Symmetric delayed spiral (advanced non-circular benchmark)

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

[View →](../../../../../equation-mapping.html#corpus-equation-108a9263a03f9300)

with fixed pitch $a>0$ and constant angular rate $\Omega>0$.

The variable-pitch extension replaces the constant pitch by
$$
p(\theta)\equiv-\frac{r'(\theta)}{r(\theta)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5d3610d686990f75)

At a transmitter angle $\theta_0=\theta-\Delta$, write
$$
p_0\equiv p(\theta-\Delta),
\qquad
\omega_0\equiv \dot\theta(\theta-\Delta),
\qquad
\rho\equiv \frac{r(\theta-\Delta)}{r(\theta)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d2d3ef285781bc29)

The logarithmic benchmark is the special case $p(\theta)=a$, $\omega_0=\Omega$, and $\rho=e^{a\Delta}$. This extension is useful because a true minimum-radius event requires
$$
\dot r=0,
\qquad
\ddot r\ge 0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2e4f9bc54d352a5c)

which in the pitch variable means
$$
p(\theta_\ast)=0,
\qquad
p'(\theta_\ast)\le 0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2224b8fe08acbee6)

when $\dot\theta(\theta_\ast)\ne0$.

For a receiver event at angle $\theta$ and a partner emission at $\theta_0=\theta-\Delta$ with $\Delta>0$, define
$$
\Lambda_p(\theta,\Delta)\equiv \sqrt{1+\rho^2+2\rho\cos\Delta}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6ad006deccd53df1)

Then
$$
\mathbf{r}_{12}(\theta;\theta_0)
=
r(\theta)\Big[(1+\rho\cos\Delta)\mathbf{e}_r(\theta)-\rho\sin\Delta\,\mathbf{e}_\theta(\theta)\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-949e0c7fd22fa079)

so the exact delayed-hit condition is
$$
r(\theta)\,\Lambda_p(\theta,\Delta)=c_f\,(T(\theta)-T(\theta-\Delta))
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bd4e39f3d1dacb33)

For constant angular rate this reduces to
$$
\Lambda_p(\theta,\Delta)=\frac{\Delta}{b(\theta)},
\qquad
b(\theta)\equiv \frac{\Omega r(\theta)}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ae1bfb2daf45a500)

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

[View →](../../../../../equation-mapping.html#corpus-equation-7236f16ff7fc1049)

where $p=p(\theta)$ and $\hat{\mathbf{N}}$ points inward in the circular limit. This is an orthonormal tangent and oriented normal. The normal is the Frenet principal normal, the direction in which the unit tangent turns, when $1+p^2+p'>0$, where the prime denotes an angular derivative. It is opposite to the principal normal when that quantity is negative; at zero curvature the principal normal is undefined. These orientation distinctions leave the displayed projection algebra unchanged. Using the branch unit vector
$$
\hat{\mathbf{r}}_{12}
=
\frac{(1+\rho\cos\Delta)\mathbf{e}_r(\theta)-\rho\sin\Delta\,\mathbf{e}_\theta(\theta)}
{\Lambda_p}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-013a5593a000c8ca)

the partner transmitter-velocity projection entering the Jacobian is
$$
\mathbf V_2(\theta-\Delta)\cdot\hat{\mathbf{r}}_{12}
=
\frac{r(\theta)\rho\,\omega_0}{\Lambda_p}
\Big[p_0(\cos\Delta+\rho)-\sin\Delta\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e4cb31a4c839e07b)

Hence
$$
J_{12}
=
1+
\frac{r(\theta)\rho\,\omega_0}{c_f\,\Lambda_p}
\Big[\sin\Delta-p_0(\cos\Delta+\rho)\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0192f990113be677)

For a uniform circular history, $p_0=0$, $\rho=1$, and $\omega_0=\omega$, the positive chord length gives $J_{12}=1+\beta_f\operatorname{sign}(\cos(\Delta/2))\sin(\Delta/2)$. On the principal partner sheet $0<\Delta<\pi$, this reduces to $J_{12}=1+\beta_f\sin(\Delta/2)$. Wrapped sheets retain the cosine sign; zero-chord roots are excluded.

###### Closed Transmitter-Side Spiral Factors

For acceleration contributions the transmitter-side factor fixes the transmitter-side weight. Define the current and transmitter-event dimensionless tangential speeds
$$
b\equiv\frac{r(\theta)\dot\theta(\theta)}{c_f},
\qquad
b_0\equiv\frac{r(\theta)\rho\omega_0}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-42394b04a1973e00)

Then the transmitter-side and receiver-side factors on the same retained partner root are available in closed form:
$$
\frac{D_{t,p}}{c_f}
=
1+
\frac{b_0}{\Lambda_p}
\Big[\sin\Delta-p_0(\cos\Delta+\rho)\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-43e9524d36eecb97)

$$
\frac{D_{r,p}}{c_f}
=
1+
\frac{b}{\Lambda_p}
\Big[p(1+\rho\cos\Delta)+\rho\sin\Delta\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f9df71a7451c03c5)

Hence the exact partner acceleration weight is
$$
W_p^{\mathrm{acc}}(\theta,\Delta)
=
\frac{1}{\left|
1+\dfrac{b_0}{\Lambda_p}
\big[\sin\Delta-p_0(\cos\Delta+\rho)\big]
\right|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-80e47ebf46f47d03)

This expression is algebraic once a delayed root $\Delta$ is known. The receiver-side expression remains useful for signed root playback but does not enter this weight. On the principal uniform circular partner sheet, $0<\Delta<\pi$, $W_p^{\mathrm{acc}}=(1+\beta_f\sin(\Delta/2))^{-1}$. Other noncoincident simple circular roots use $W_p^{\mathrm{acc}}=|1+\beta_f\operatorname{sign}(\cos(\Delta/2))\sin(\Delta/2)|^{-1}$.

For opposite polarities, the branch acceleration is
$$
\mathbf A_{12}
=
-\kappa |q_1q_2|
\frac{W_p^{\mathrm{acc}}(\theta,\Delta)}{r(\theta)^2\Lambda_p^2}\,
\hat{\mathbf{r}}_{12}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dfe30a522a7d6e68)

Projecting onto the variable-pitch oriented tangent-normal frame gives
$$
a_T^{p}
=
\kappa |q_1q_2|
\frac{W_p^{\mathrm{acc}}(\theta,\Delta)}
{r(\theta)^2\Lambda_p^3\sqrt{1+p^2}}
\Big[p(1+\rho\cos\Delta)+\rho\sin\Delta\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-09853c1b012d2aa7)

$$
a_N^{p}
=
\kappa |q_1q_2|
\frac{W_p^{\mathrm{acc}}(\theta,\Delta)}
{r(\theta)^2\Lambda_p^3\sqrt{1+p^2}}
\Big[1+\rho\cos\Delta-p\rho\sin\Delta\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fdbec97de6ed7228)

The partner tangential numerator is therefore
$$
S_T^{p}(\theta,\Delta)
\equiv
p(1+\rho\cos\Delta)+\rho\sin\Delta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e259fa03ad44e071)

The missing self-branch analogue uses
$$
\Lambda_s(\theta,\Delta)\equiv \sqrt{1+\rho^2-2\rho\cos\Delta}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-be4cedd98961cc03)

$$
\hat{\mathbf{r}}_{11}
=
\frac{(1-\rho\cos\Delta)\mathbf{e}_r(\theta)+\rho\sin\Delta\,\mathbf{e}_\theta(\theta)}
{\Lambda_s}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-16d5ba6f5d10dcca)

The self-hit delay equation is
$$
r(\theta)\,\Lambda_s(\theta,\Delta)=c_f\,(T(\theta)-T(\theta-\Delta))
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cb17f04dd810f2ea)

and the self-branch Jacobian is
$$
J_{11}
=
1-
\frac{r(\theta)\rho\,\omega_0}{c_f\,\Lambda_s}
\Big[\sin\Delta+p_0(\rho-\cos\Delta)\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-11f291c20b7a12ad)

For a uniform circular history, the complete noncoincident self-hit formula is $J_{11}=1-\beta_f\operatorname{sign}(\sin(\Delta/2))\cos(\Delta/2)$. On sheets with $\sin(\Delta/2)>0$, it reduces to $J_{11}=1-\beta_f\cos(\Delta/2)$.

The receiver projection on the same self line of action gives the companion closed-form records
$$
\frac{D_{t,s}}{c_f}
=
1-
\frac{b_0}{\Lambda_s}
\Big[\sin\Delta+p_0(\rho-\cos\Delta)\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3b7a0d14a827ab06)

$$
\frac{D_{r,s}}{c_f}
=
1-
\frac{b}{\Lambda_s}
\Big[-p(1-\rho\cos\Delta)+\rho\sin\Delta\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ef757d1a4540afd8)

and therefore
$$
W_s^{\mathrm{acc}}(\theta,\Delta)
=
\frac{1}{\left|
1-\dfrac{b_0}{\Lambda_s}
\big[\sin\Delta+p_0(\rho-\cos\Delta)\big]
\right|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-37e3915d3da027a5)

The uniform circular limit again gives $D_{r,s}=D_{t,s}$ for root playback, while $W_s^{\mathrm{acc}}=1/|J_{11}|$. Thus the transmitter-side calculation requires evaluating the transmitter-side denominator on the retained root intervals and recording $D_r/D_t$ separately for continuation.

For self-hit, $\sigma_{11}=+1$, so
$$
\mathbf A_{11}
=
\frac{\kappa q_1^2}{r(\theta)^2\Lambda_s^2}\,
W_{11}^{\mathrm{acc}}\,
\hat{\mathbf{r}}_{11}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b5ed53276d5537b5)

The self-branch tangential projection is
$$
a_T^{s}
=
\frac{\kappa q_1^2 W_{11}^{\mathrm{acc}}}{r(\theta)^2\Lambda_s^3 \sqrt{1+p^2}}
\Big[-p(1-\rho\cos\Delta)+\rho\sin\Delta\Big]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-633657fc9e4d3dcf)

so
$$
S_T^{s}(\theta,\Delta)
\equiv
-p(1-\rho\cos\Delta)+\rho\sin\Delta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-270c9791c2befac7)

###### Closed Spiral-Direction Flow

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

[View →](../../../../../equation-mapping.html#corpus-equation-19ba27eb71eefd2f)

$$
B_\theta
\equiv
\sum_{\mathrm{part}}
\frac{W_p^{\mathrm{acc}}\rho_p\sin\Delta_p}{\Lambda_p^3}
+\sum_{\mathrm{self}}
\frac{W_s^{\mathrm{acc}}\rho_s\sin\Delta_s}{\Lambda_s^3}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f44191dcfaf0c965)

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

[View →](../../../../../equation-mapping.html#corpus-equation-c8a375e92a68b25c)

and the angular-momentum record is
$$
\frac{d}{dT}(r^2\omega)
=
\frac{\kappa q^2}{r}B_\theta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d936b10b2fdaae96)

Thus $B_\theta>0$ means that the wakes are adding angular momentum. It does not mean that the binary is moving outward. Radial direction is carried separately by the changing radius.

The signed logarithmic-spiral pitch packages the radial direction into one dimensionless number; it is a tightness variable, not the axial distance-per-turn pitch of a translating helix:
$$
p\equiv-\frac{\dot r}{r\omega},
\qquad
\Gamma\equiv\frac{r^3\omega^2}{\kappa q^2}>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a7b89af580862c6c)

for $\omega>0$. The sign convention is simple: $p>0$ means that the radius shrinks as the binary turns, while $p<0$ means that the radius grows. Direct substitution into the polar equations gives the closed receiver-side pitch flow
$$
\frac{dp}{d\theta}
=
-(1+p^2)-\frac{B_r+pB_\theta}{\Gamma}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-35fb61035227a12b)

$$
\frac{d}{d\theta}\log\omega
=
2p+\frac{B_\theta}{\Gamma}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5f96c566b59b1c43)

together with $d\log r/d\theta=-p$. These identities are exact on any smooth retained spiral chart. The complicated path-history information is confined to the delayed roots inside $B_r$ and $B_\theta$. Once those roots are known, the equations directly evolve the spiral direction.

At a radial turning point, the binary is momentarily neither moving inward nor outward, so $p=0$. The direction after that instant is decided by one balance:
$$
\left.\frac{dp}{d\theta}\right|_{p=0}
=
-\frac{\Gamma+B_r}{\Gamma}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d26c98e1dcd53bf3)

Therefore
$$
\Gamma+B_r>0
\quad\Longleftrightarrow\quad
\text{minimum radius followed by outward motion}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9f8207a7bf1fd9d2)

while
$$
\Gamma+B_r<0
\quad\Longleftrightarrow\quad
\text{maximum radius followed by inward motion}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-38b4dc36e8f1e8ab)

In words, $\Gamma$ is the outward centrifugal requirement and $B_r$ is the signed radial wake contribution. If their sum is positive, the radius has reached a minimum and rebounds outward. If their sum is negative, the radius has reached a maximum and turns inward. The equality case is radially tangent and requires the next derivative. This is the closed-form in-versus-out decision rule.

The simplest proposed spiral assumes that its tightness and angular rate never change. In symbols, its signed pitch is constant, $p=p_\star$, and its angular rate is constant. Under those assumptions, the two compatibility conditions reduce to
$$
B_r=(p_\star^2-1)\Gamma,
\qquad
B_\theta=-2p_\star\Gamma
$$

[View →](../../../../../equation-mapping.html#corpus-equation-35e8fed3b9f47cd6)

or, after eliminating the positive scale $\Gamma$,
$$
(p_\star^2-1)B_\theta+2p_\star B_r=0,
\qquad
\Gamma=-\frac{B_\theta}{2p_\star}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a3c36a5aa138dcb3)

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

[View →](../../../../../equation-mapping.html#corpus-equation-fb3bbf2f5619904f)

and the branch-strength factor cancels from the pitch-compatibility equation. The remaining necessary condition is
$$
(p_\star^2-1)\rho\sin\Delta
-2p_\star(1+\rho\cos\Delta)
=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5699e8a9c553c6e9)

For fixed $p_\star\ne0$, the left-hand side is analytic in $\Delta$ and is not identically zero; its continuation to $\Delta=0$ has value $-4p_\star$. Its zeros on a retained principal interval are therefore isolated. A continuous single-root history satisfying the compatibility equation must keep $\Delta$ constant. The delay equation then keeps $b$ constant, and constant angular rate keeps $r$ constant, contradicting $p_\star\ne0$. Hence:

> **Proposition (single-principal-partner logarithmic-spiral no-go).** No exact nonzero constant-pitch, constant-angular-rate logarithmic spiral, inward or outward, exists over an open interval of the strictly sub-field, single-principal-partner receiver-side chart.

The proposition does not say that binaries cannot spiral. It says that the simple logarithmic picture is too rigid: a real spiral cannot preserve both its tightness and its angular rate while responding only to one delayed partner wake. At least one feature must evolve. The spiral can change tightness, change angular rate, acquire another delayed root, cross into the self-hit regime, or receive multi-body contributions.

The tangent projection used below is the same information in the oriented frame:
$$
B_T
=
\frac{-pB_r+B_\theta}{\sqrt{1+p^2}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4f628aa4c8decf73)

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

[View →](../../../../../equation-mapping.html#corpus-equation-16f86b0b9423db1e)

after the common positive factors are removed. Algebraic sign allowance is not enough; the delayed-root equations must actually admit those roots with positive transmitter-side floors, transmitter-side acceleration-weight intervals, and finite memory depth.

At a minimum-radius event $\theta_\ast$, the pitch condition gives $p(\theta_\ast)=0$. Therefore both tangential numerators reduce locally to
$$
S_T^p(\theta_\ast,\Delta)=S_T^s(\theta_\ast,\Delta)=\rho\sin\Delta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4fb5e4955e01a138)

Principal roots with $0<\Delta<\pi$ still carry the same positive tangential sign as the circular benchmark. The only bare-kernel escape routes are therefore:

1. admissible older or wrapped roots with $\sin\Delta<0$ and enough transmitter-side acceleration weight;
2. off-turn variable-pitch intervals where the $p$-terms dominate the positive principal branches;
3. additional medium, Noether braid, or multi-body structure outside the isolated two-body spiral ansatz.

The radial turn condition is equally explicit. Since
$$
\ddot r=a_r+r\dot\theta^2
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a4967f8769e5eccb)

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

[View →](../../../../../equation-mapping.html#corpus-equation-dc4642a647ac1ef1)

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

[View →](../../../../../equation-mapping.html#corpus-equation-4a62dd1d1f94411a)

so the normalized turn record is
$$
\Gamma_{\mathrm{rs}}+B_r^{\mathrm{rec}}(\theta_\ast)>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7e81d09e5a25186a)

The subscript $\mathrm{rs}$ identifies this retained-spiral benchmark. The retained branch chart must emit same-record $D_t$, $D_r$, transmitter-side acceleration weights, and signed root-playback records before $B_r^{\mathrm{rec}}$ exists as acceleration evidence. It does not determine $\Gamma_{\mathrm{rs}}$ from $b_\ast=\Omega r_\ast/c_f$, from the delayed-root offsets, or from a branch-sum threshold. A branch certificate must therefore either supply an independently derived acceleration-ratio interval after the transmitter-side branch sum exists or report the radial result as blocked.

A symbolic retained-chart example illustrates the dependence on missing history data. Set $c_f=1$, choose $a_{\mathrm{rs}}=0.204$ and $b_\ast=7/2$, and let $I_\ast=[-\pi/6,\pi/6]$. At the turn center impose $r(0)=r_\ast>0$, $r'(0)=0$, and $r''(0)/r_\ast=a_{\mathrm{rs}}$, where primes denote angular derivatives; take the radial curve to be locally even and $C^3$ at the turn, so $r'''(0)=0$. The symbol $C_{\mathrm{rs}}$ stands for a further, as yet unspecified, complete history record: a positive radial curve and time law over the retained past, three partner-root tubes $P_1,P_2,P_3$, one self-root tube $S_1$, their same-record weights and playback factors, and inactive-gap and memory bounds. The scalar choices do not determine that record or prove that exactly four admissible tubes exist. Expressions involving $C_{\mathrm{rs}}$ below are conditional identities or balance targets for supplied data, not computed values or a populated benchmark.

If the same turn-center radial curve is allowed a variable angular rate, with $\omega_\ast=\dot\theta(0)>0$ satisfying $\omega_\ast r_\ast=b_\ast c_f$ and $\alpha_\ast=\ddot\theta(0)$, then $r'(0)=0$ and the local kinematic targets become
$$
B_r^{\mathrm{rec}}(C_{\mathrm{rs}};0)=(a_{\mathrm{rs}}-1)\Gamma_\ast,
\qquad
B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)=\Gamma_\ast\frac{\alpha_\ast}{\omega_\ast^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f0498f4190026df9)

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

[View →](../../../../../equation-mapping.html#corpus-equation-988261ee2d2261a5)

However, the delayed roots are controlled by a finite-memory integral, not by this local slope alone. If
$$
H(\Delta)
=
\omega_\ast
\int_{-\Delta}^{0}
\frac{d\phi}{\dot\theta(\phi)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-464243499eb81a52)

then the turn-center root equation is $\Lambda_{P/S}(0,\Delta)=H(\Delta)/b_\ast$. Retaining a constant-rate root at the same offset would require $H(\Delta_\alpha)=\Delta_\alpha$, or
$$
\int_{-\Delta_\alpha}^{0}
\left(
\frac{\omega_\ast}{\dot\theta(\phi)}-1
\right)d\phi=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8e855eed3479e35a)

Thus the variable-rate retained-spiral continuation is a finite-memory time-law problem: the local angular-deceleration target must be reconciled with inverse-rate averages over the delayed branch intervals and with the same-box transmitter-side acceleration contributions. Simple one-parameter extensions of the local slope are not evidence unless they preserve the retained roots and recompute $W^{\mathrm{acc}}=c_f/|D_t|$ on the resulting branch record.

This finite-memory condition is nevertheless not an algebraic no-go at the turn center. In past-lag coordinates $x=-\phi$, define
$$
q(x)=\frac{\omega_\ast}{\dot\theta(-x)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b00973eeb1571d03)

A retained-root profile must satisfy both moment and endpoint constraints at each supplied retained delay:
$$
\int_0^{\Delta_\alpha}\bigl(q(x)-1\bigr)\,dx=0,
\qquad
q(\Delta_\alpha)=1
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c566a3d2eedd9d35)

For a supplied record with $B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)<0$, the local target gives $q'(0)=B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)/\Gamma_\ast<0$. Any positive profile satisfying the stated moment constraints must then compensate its initial dip below one by rising above one before the first retained delay. The moment and endpoint constraints alone do not construct such a profile or verify the full root inventory and acceleration balance.

The first off-center transport record is also fixed at the turn center. If $q_\theta(u)=\dot\theta(\theta)/\dot\theta(\theta-u)$ and $H(\theta,\Delta)=\int_0^\Delta q_\theta(u)\,du$, then the retained endpoint constraints imply
$$
\left.\partial_\theta H(\theta,\Delta_\alpha)\right|_{\theta=0}
=
k_\ast\Delta_\alpha,
\qquad
k_\ast=\frac{B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)}{\Gamma_\ast}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ef5c2e83cc82ea19)

Since $b'(\theta)/b(\theta)=k_\ast$ at the turn center, the first $\theta$-derivative of $H/b$ cancels at the retained endpoints. Thus the retained-memory witness inherits the constant-chart first-order root-transport identity at $\theta=0$. This is still only a branch-chart existence target, not an orbit certificate: the active roots, inactive gaps, transmitter-speed Jacobians, finite-memory depth, generalized root-transport residuals, and acceleration-balance records still have to be recomputed on a finite $\theta$ interval for the chosen nonconstant time law.

To test the proposed motion over a finite angular interval around the turn, write
$$
Q(\theta)=\frac{\omega_\ast}{\dot\theta(\theta)},
\qquad
\sigma(\theta)=\frac{r(\theta)}{r_\ast},
\qquad
K_Q(\theta,\Delta)=\int_{\theta-\Delta}^{\theta}Q(\phi)\,d\phi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f5947a51ac67a630)

Then the transported retained-root equation is
$$
F_{\alpha,Q}(\theta,\Delta)
=
\Lambda_\alpha(\theta,\Delta)
-
\frac{K_Q(\theta,\Delta)}{b_\ast\sigma(\theta)}=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ef987fae310066ce)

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

[View →](../../../../../equation-mapping.html#corpus-equation-cdcf492380b52365)

Here $B_r^{\mathrm{rec}}$ is the radial acceleration sum evaluated on the tracked roots of the supplied history $C_{\mathrm{rs}}$. The angular rate is $\omega=\dot\theta$, its logarithmic angular derivative is $k=d\log\omega/d\theta$, and $\Gamma=r^3\omega^2/(\kappa q_1^2)$ sets the acceleration normalization. Primes denote angular derivatives along this same history, including the movement of its delayed roots. The bracket follows from the radial kinematic acceleration $\ddot r-r\omega^2=\omega^2(r''-r+r'k)$. Thus a vanishing residual means that the supplied and required radial accelerations agree.

The derivative of this residual tests whether that agreement persists to first order just after the turn. At the stated even turn, $r'=r'''=0$ and $r''/r=a_{\mathrm{rs}}$. The bracket then equals $a_{\mathrm{rs}}-1$, its derivative is $a_{\mathrm{rs}}k$, and $\Gamma'=2k\Gamma$. Differentiating their product gives $(3a_{\mathrm{rs}}-2)\Gamma k$. Using the center tangential balance $\Gamma k=B_\theta^{\mathrm{rec}}$ therefore gives
$$
\left(\mathcal R_R^{\mathrm{tr}}\right)'_+(0)
=
\left(B_r^{\mathrm{rec}}(C_{\mathrm{rs}};\theta)\right)'_+(0)-(3a_{\mathrm{rs}}-2)B_\theta^{\mathrm{rec}}(C_{\mathrm{rs}};0)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bfda6cac91258e09)

The subscript $+$ means that the derivative is taken from positive $\theta$. Its value depends on transmitter-history slopes that the endpoint and integral constraints above do not fully determine. A sampled nonzero value therefore identifies a possible failure of the chosen profile; it does not rule out every positive $C^2$ variable-rate continuation.

One possible construction varies the slopes of the positive inverse-rate profile while preserving its endpoint values, integral constraints, center slope, and declared smooth tail. Each choice requires a fresh calculation of the residual derivative and the complete root set. No supplied history here achieves a zero derivative with exactly three partner roots and one self root. Even that local agreement would still require positive time rate, complete root coverage, nonzero transmitter Jacobians, sufficient history coverage, and acceleration balance throughout a finite angular interval.

---

#### Effective Continuum Limits

Another class of analytic work appears only after coarse-graining the microscopic DDE:

##### Homogeneous, isotropic Noether Sea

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

#### Analytic footholds and remaining targets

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

#### Analytic Summary

- **General N‑body analytic solution:** No general closed-form solution is supplied; the law has state-dependent delays and self-hit multiplicity.
- **Idealized / symmetric cases:** Explicit geometric reductions and diagnostic checks are available for one-dimensional radial two-body histories, sub-$c_f$ circular partner geometry, uniform circular self-hit geometry, and algebraic maximum-curvature conditions. These checks do not by themselves establish retained EOM solutions.
- **Effective continuum target:** Derive the Noether sea response equation and its wave solutions from a declared coarse-graining limit.

---

### Energy, Symmetry, and Conservation

#### Energy, Lagrangian, and Hamiltonian Structure of the Architrino Dynamics

This section explains how **energy** and **variational structure** are treated in $\mathbb{A}\mathbb{A}\mathbb{A}$, given the Master Equation of Motion:

$$
\frac{d^2 \mathbf X_i}{dT_r^2} =
\sum_{j} \sum_{T_t \in \mathcal{C}_{ij}(T_r)}
\kappa\,\sigma_{ij}\,\frac{|q_i q_j|}{r_{ij}^2(T_r;T_t)}W_{ij}^{\mathrm{acc}}(T_r;T_t)\,\hat{\mathbf{r}}_{ij}(T_r;T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0621e106fd2aab22)

where each contribution comes from a **causal wake intersection** at reception time $T_r$ between receiver $i$ and a wake emitted by transmitter $j$ at emission time $T_t$. The set $\mathcal{C}_{ij}(T_r)$ encodes all such emission times selected by the causal constraint

$$
\|\mathbf X_i(T_r) - \mathbf X_j(T_t)\| = c_f (T_r-T_t),\quad T_t<T_r
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6eea64077b62a67b)

Once any internal binary reaches the $v>c_f$ regime at some stage in its curved history, **self‑hit** becomes a live branch candidate and must be checked explicitly in realistic energy accounting. Completed assemblies cannot be assigned a “no self-hit” energy record merely from current sub-field-speed motion; the retained path history must show that same-transmitter roots are absent or inactive with a certified branch gap.

The discussion has four parts:

1. Aggregate kinetic energy for a finite, isolated set of architrinos,
2. An action-level nonlocal Noether energy charge compatible with path‑history dynamics,
3. A nonlocal Lagrangian scaffold whose variations reproduce the Master Equation only when the constraint residual closes,
4. A corresponding Hamiltonian or total-energy target, with every exchange assigned to its reception event and retained wake-history boundary.

---

##### Aggregate Kinetic Energy

Using **absolute time** $T$ and Euclidean 3‑space, define for each architrino $i$:

- Position $\mathbf X_i(T)$,
- Velocity $\mathbf V_i(T) = d\mathbf X_i/dT$,
- Optional universal bookkeeping constant $\mu_{\text{arch}}$ when a quadratic kinetic proxy is desired.

No continuous field is assigned primitive energy. The quadratic architrino term and the delayed interaction term below are candidate bookkeeping quantities whose authority depends on the stated action and boundary derivation.

**Definition (Quadratic kinetic bookkeeping proxy).** For a finite isolated set of architrinos $\{i=1,\dots,N\}$,

$$
K_{\mu}(T) \equiv \sum_{i=1}^N \frac{1}{2} \mu_{\text{arch}} \|\mathbf V_i(T)\|^2
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f73f92c13a69d1c8)

Remarks:

- This is a bookkeeping choice for analysis, numerics, and Noether-style energy accounting. The substrate law itself remains acceleration-first.
- Because $\mu_{\text{arch}}$ is universal bookkeeping, it can be absorbed into the kinetic/action unit convention if desired.
- For an isotropic assembly response at nonzero group speed, one candidate effective mass is
  $$
  M_\text{assembly} = \frac{1}{V_\text{CM}} \frac{d}{dV_\text{CM}} \left(\text{total kinetic + interaction energy of internal motion}\right)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-d5bdca4a9a935f44)

  where $V_\text{CM}$ is the group speed in the chosen response-center convention. This definition is conditional on differentiability, isotropy, and an independently derived assembly-energy function; it is not a primitive mass assignment.

On a certified effective assembly chart, the candidate kinetic bookkeeping may be separated into:

- **Internal kinetic bookkeeping** of bound assemblies, which may contribute to an effective rest-energy and inertia map,
- **Center‑of‑mass kinetic energy** of assemblies relative to the Noether sea.

---

##### Candidate Action-Level Nonlocal Noether Energy

With finite-speed causal wakes and path-history dependence, an instantaneous position-only potential is not fundamental. Time-translation symmetry of a symmetry-preserving nonlocal action model supplies the corresponding nonlocal Noether charge. The formulas in this subsection therefore belong to the action-derived delayed model, not to every regularized implementation of the Master Equation.

For any auxiliary regularization, finiteness of the acceleration functional does not establish a conserved Noether charge. The chosen regularization must be generated by a time-translation-invariant action, and its boundary charge must be retained. Transferring that conservation statement to the Master Equation also requires recovery of the canonical acceleration law and control of the charge and boundary terms in the same limit.

###### Energy exchange per causal hit

Consider a single contribution to the acceleration of receiver $i$ at reception time $T_r$ from a causal hit emitted by transmitter $j$ at time $T_t\in\mathcal{C}_{ij}(T_r)$. The acceleration contribution is:

$$
\mathbf A_{ij}(T_r;T_t)
= \kappa\,\sigma_{ij}\,\frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t)\,\hat{\mathbf{r}}_{ij}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9017a0da7576866e)

The instantaneous power delivered to architrino $i$ by this hit is:

$$
P_{ij}(T_r;T_t)
= \mu_{\text{arch}}\,\mathbf A_{ij}\cdot \mathbf V_i
= \mu_{\text{arch}}\,\kappa\,\sigma_{ij}\,\frac{|q_i q_j|}{r_{ij}^2}W_{ij}^{\mathrm{acc}}(T_r;T_t)\, V_{r,ij}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7b9d7e7ccfa78f68)

where $V_{r,ij} = \mathbf V_i(T_r)\cdot \hat{\mathbf{r}}_{ij}$ is the radial component of the receiver’s velocity along the line of action. This is the **only instant** when the interaction can change the kinetic energy of $i$. Between hits, $\mathbf A_{ij}$ from this specific emission is zero.

Summing over all contributing transmitters and all causal emission times at a given $T_r$,

$$
\frac{dK_{\mu}}{dT_r}(T_r)
= \sum_i \sum_j \sum_{T_t \in \mathcal{C}_{ij}(T_r)} P_{ij}(T_r;T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2c1a52de384aa249)

with $j=i$ included for self-hit.

###### Action-Level Wake-Energy Functional at a Time Boundary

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

[View →](../../../../../equation-mapping.html#corpus-equation-0dadf64cd91414f7)

The tilde marks this as the time-normalized action constraint. The length-valued Master Equation constraint remains $g_{ij}=r_{ij}-c_f(T_r-T_t)$. Because $[\delta(\tilde g)]=T^{-1}$, the prefactor $\mu_{\text{arch}}\kappa$ gives this kernel the required energy-per-time dimension. A $\kappa/c_f$ prefactor would not.

Define the interaction statistic $E_{\mathrm{stat}}$ and add it to the quadratic kinetic bookkeeping quantity $K_\mu$ to form the diagnostic $E_{\mathrm{diag}}$:

$$
E_{\mathrm{diag}}(T)=K_{\mu}(T)+E_{\mathrm{stat}}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2d00bde3ebf3177a)

with

$$
E_{\mathrm{stat}}(T)
=
-\frac{1}{2}\sum_{i,j}
\int_{-\infty}^{T} dT_t
\int_{T}^{\infty} dT_1\,
\partial_{T_1}\mathcal{K}_{ij}(T_1,T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-60df624ac580a2e5)

The outer minus sign follows the action convention $-\tfrac12\sum S_{ij}$. The derivative includes the dependence of the kernel on the worldlines, not just its explicit time arguments. Self terms exclude the zero-delay coincidence $T_1=T_t$; including them in an action also requires a specified self-history extension and its boundary treatment.

Although the integral includes future reception times, integrating its derivative over $T_1$ leaves only the kernel at the current reception time when the upper-time boundary vanishes:
$$
E_{\mathrm{stat}}(T)
=\frac12\sum_{i,j}\int_{-\infty}^{T}\mathcal K_{ij}(T,s)\,ds
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7e64838ff3e5ec87)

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

[View →](../../../../../equation-mapping.html#corpus-equation-075c984d641f8e7e)

The first line is the statistic's rate of change; the second is the interaction-energy rate required to balance the action-derived kinetic power. Their leading terms differ by a factor of two. This is a derived counterexample to a general balance for $E_{\mathrm{stat}}$, using a prescribed path rather than an EOM solution. A valid charge formula must pass this test with the same action and boundary convention; the discrepancy does not rule out a different conserved history functional.

Denote the interaction part of such an independently derived conserved quantity by $E_{\mathrm{Noether}}$. Its derivation must include both receiver and transmitter variations and all boundary contributions. With that derivation and zero boundary flux, time-translation symmetry gives the conditional conservation statement associated with [Noether (1918)](https://eudml.org/doc/59024):

$$
\frac{d}{dT}\Big(K_{\mu}(T)+E_{\mathrm{Noether}}(T)\Big)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d18167db9d725e17)

No such charge is derived here. There is also a separate obstacle to transferring an action's conserved quantity to the Master Equation: the scalar action below produces additional acceleration terms when its causal constraint is varied. Its evolution law therefore differs from the canonical law on generic branches.

For a symmetry-preserving regularization with width $\eta$, compare the acceleration of a supplied path with the acceleration required by the action:
$$
\mathbf{R}_{A,i}^{(\eta)}(T)
=
\mathbf A_i(T)
-
\mathbf A_{i,\mathrm{act}}^{(\eta)}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4452811dbf16959b)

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

[View →](../../../../../equation-mapping.html#corpus-equation-5504bf1156900600)

For a path satisfying the action-derived equation, $\mathbf R_{A,i}^{(\eta)}=\mathbf0$. If the boundary flux also vanishes, the derived total energy is conserved. A nonzero acceleration residual means that the supplied path does not satisfy that equation; it does not identify the cause. A failure of the complete energy-balance identity requires a separate check of the charge derivation, boundary flux, root regularity, and regularization. Neither diagnostic alone singles out a missing constraint-variation term or loss of history coverage.

###### Trajectory work-integral reconstruction

For direct trajectory evaluation, one may reconstruct a compatible interaction contribution through the accumulated power exchange along the realized trajectory:

$$
U(T)=U_\ast-\int_{T_\ast}^{T}\sum_i \mu_{\text{arch}}\,\mathbf A_i(T')\cdot\mathbf V_i(T')\,dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-57c967684d4bb221)

This work-integral form is a practical trajectory-level reconstruction when the same action-derived acceleration law and boundary convention are used. It should not be treated as an independent off-shell Noether functional; outside the symmetry-preserving action model it is a diagnostic bookkeeping quantity rather than a proved conserved charge.

For a separated, slowly varying partner history with controlled delay corrections, the candidate reception-time statistic has an approximate instantaneous pair form

$$
E_{\mathrm{stat}}(T)\approx\sum_{i<j}U_{ij}\big(\mathbf X_i(T),\mathbf X_j(T)\big)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-81b824130cd58e2d)

with leading $1/r_{ij}$ behavior. Self-hit contributions and delay corrections require their own root and limit analysis. This approximation does not establish an action-derived charge. Elsewhere in this chapter, $E_{\mathrm{wake}}$ in conditional conservation and no-runaway targets denotes an independently derived interaction charge, not the statistic $E_{\mathrm{stat}}$ displayed here.

---

##### Candidate Nonlocal Lagrangian and Its Variation Obstruction

**Transmitter-side action target.** A scalar-action scaffold is closure-relevant only if its variation produces the transmitter-side target $W_{ij}^{\mathrm{acc}}\hat{\mathbf r}_{ij}/r_{ij}^2$ on the retained branch chart with $W_{ij}^{\mathrm{acc}}=c_f/|D_{t,ij}|$. The signed playback factor $D_r/D_t$ is retained for root continuation but is not multiplied into the acceleration or action target.

To connect with variational methods and with later continuum approximations, it is useful to examine a **candidate action** for the delayed dynamics. Because the interactions depend on path history via causal wakes, the action is necessarily nonlocal in time.

###### Candidate causal-delay Fokker-type interaction term

For the focused scalar causal-locus statistic (definitions, theorem spine, and circular branch-count benchmark), see [Causal Action Functional](../../../../markdown/aaa/dynamics/causal-action-functional.md#core-functional-definitions). That chapter's scalar action-counting functional is not an acceleration/action record unless it is rebuilt with $W_{ij}^{\mathrm{acc}}/r^2$. It is not automatically identical to the candidate Fokker-type variational action below, whose $1/r$ causal kernel must be tested against the transmitter-side branch law after variation.

Let the worldline of architrino $i$ be $\mathbf X_i(T)$. For the action-scaffold discussion, the same universal bookkeeping constant may be inserted in the quadratic kinetic term:
$$
S[\{\mathbf X_i\}]
=
\sum_i \int dT\, \frac{1}{2} \mu_{\text{arch}} \|\mathbf V_i(T)\|^2
\;-\;
\frac{1}{2}\sum_{i\neq j} S_{ij}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b30e84035612b9cc)

with interaction contributions

$$
S_{ij}
=
\mu_{\text{arch}}\kappa\,\sigma_{ij}\,|q_i q_j|
\int dT \int dT'\,
\Theta(T-T')\,
\frac{\delta\!\big(\tilde g_{ij}(T,T')\big)}{r_{ij}(T,T')}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-435966228b999426)

where

$$
\tilde g_{ij}(T,T') \equiv T-T' - \frac{r_{ij}(T,T')}{c_f},
\qquad
r_{ij}(T,T') = \|\mathbf X_i(T) - \mathbf X_j(T')\|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f8c1a92690e78153)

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

[View →](../../../../../equation-mapping.html#corpus-equation-19dec4b883fdd690)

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

[View →](../../../../../equation-mapping.html#corpus-equation-9c4613d6732d44bc)

This branch-resolved form is written per reception time after the transmitter-time delta has been integrated out. On a retained smooth root $T_t=T_{t,\ell}(T_r)$, the causal constraint also gives
$$
\frac{dT_{t,\ell}}{dT_r}
=
\frac{c_f-\hat{\mathbf{r}}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_i(T_r)}
{c_f-\hat{\mathbf{r}}_{ij}(T_r;T_{t,\ell})\cdot\mathbf V_j(T_{t,\ell})}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b732278055678125)

This derivative is required for root continuation and change-of-reception-time calculations. It does not create a second acceleration weight. An action, wake-history state, or conservation account that uses $D_r$ as an instantaneous strength must therefore be recomputed. Records may retain $D_r/D_t$ as playback evidence while using $c_f/|D_t|$ for acceleration.

The ordered pair sum has two distinct variations. At an absolute path time $T_0$, varying $\mathbf X_i(T_0)$ changes its receiver appearances in $S_{ij}$ and its transmitter appearances in $S_{ji}$. The latter involve reception times $T>T_0$: the condition $T>T'$ in each pair integral does not remove those terms from the full path variation. The factor $1/2$ applies to the complete ordered sum, not to an independently isolated receiver derivative. The displayed $i\ne j$ action also has no self-history term; reproducing the self-inclusive master law requires an explicit self-history extension with the zero-delay diagonal excluded and its boundaries specified.

The calculation below isolates the receiver derivative. It provides a necessary ingredient for the candidate action, while the transmitter derivative, self-history sector, and common endpoint convention remain part of the full variational problem.

###### Variation and line-of-action acceleration law

This subsection is the bridge from the causal-hit rule to an action-style account. The physical rule has already said what a receiver feels: delayed line-of-action hits with transmitter-side acceleration weight. The variation below asks whether the same rule can be obtained from one regularized action ledger, so that acceleration, power, and conservation bookkeeping come from the same functional rather than from separate matching rules.

The branch law targeted by the action-level variation is

$$
\frac{d\mathbf V_i}{dT_r}(T_r)
= \sum_j \mathbf A_{ij}(T_r)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9f367793f632319d)

and the branch-resolved acceleration is

$$
\mathbf A_{ij}(T_r)
=
\kappa\,\sigma_{ij}\,|q_i q_j|
\sum_{T_t\in\mathcal{C}_{ij}(T_r)}
\frac{W_{ij}^{\mathrm{acc}}(T_r;T_t)\,\hat{\mathbf{r}}_{ij}(T_r;T_t)}
{r_{ij}^2(T_r;T_t)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-117bd06c7fd26525)

The inverse-square factor follows in the theorem sketch from the variation of the scale-invariant kernel. On a simple-root chart, the interaction density is
$$
\frac{1}{r_{ij}}\delta(\tilde g_{ij}),
\qquad
\tilde g_{ij}=T-T'-\frac{r_{ij}}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1b27699733d185de)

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

[View →](../../../../../equation-mapping.html#corpus-equation-33ef3e908420c696)

The variation of
$$
\delta(\tilde g_{ij})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bccd888e51f32192)

is the remaining distributional part of the receiver-coordinate calculation. After integration by parts on the root-selected chart and its declared boundary terms are accounted for, the target branch-resolved term is proportional to
$$
\frac{W_{ij}^{\mathrm{acc}}\hat{\mathbf r}_{ij}}{r_{ij}^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8f15a71d51f06f07)

This $1/r^2$ scaling is not an added ansatz in the accepted proof route: it is the pull-back expected from a scale-invariant causal-cone constraint in 3D when varying a $1/r$ Fokker kernel. The full proof now also requires deriving the transmitter-side acceleration weight and controlling the derivative-of-delta term under the same symmetry-preserving regularization.

The derivative-of-delta term has a useful exact reduction on any transversal branch. Since
$$
\partial_{T'}\tilde g_{ij}(T,T')
=
-J_{ij}(T;T')
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fed3a1a9df8db3ab)

one has
$$
\delta_\eta'(\tilde g_{ij})
=
-
\frac{1}{J_{ij}}
\partial_{T'}\delta_\eta(\tilde g_{ij})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4c24e108d6723d7e)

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

[View →](../../../../../equation-mapping.html#corpus-equation-d8f6b59162992504)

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

[View →](../../../../../equation-mapping.html#corpus-equation-0d9279e12f2c4bb6)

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

[View →](../../../../../equation-mapping.html#corpus-equation-ce436b797741bc7b)

or if the action is supplemented by an explicit regularized counterterm whose receiver Euler derivative cancels this residual interior vector. Such a counterterm must come from an invariant action-level mechanism, not from fitting the already accepted acceleration law. Under the transmitter-side law this is not a completed derivation; it is a warning that the pure scalar $1/r$ Fokker-type action is only a partial variational scaffold until the $W_{ij}^{\mathrm{acc}}$ target is derived.

Equivalently, define the direct scale term
$$
\mathbf{A}_{ij,\mathrm{scale}}^{(\eta)}(T)
=
\int_{-\infty}^{T}dT'\,
\frac{\hat{\mathbf r}_{ij}(T,T')}{r_{ij}^2(T,T')}\,
\delta_\eta(\tilde g_{ij}(T,T'))
$$

[View →](../../../../../equation-mapping.html#corpus-equation-14a237bb05dafa2f)

and the constraint residual
$$
\mathbf{C}_{ij}^{(\eta)}(T)
=
\mathbf{C}_{ij,r}^{(\eta)}(T)
+
\mathbf{C}_{ij,\mathrm{bdry}}^{(\eta)}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-25b443fd8296d4f9)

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

[View →](../../../../../equation-mapping.html#corpus-equation-276afc963dbc08d9)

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

[View →](../../../../../equation-mapping.html#corpus-equation-414c7089deb84134)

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

[View →](../../../../../equation-mapping.html#corpus-equation-8c1b3cd3b6a70c21)

is a certificate that the pure scalar scaffold leaves a nonzero receiver-acceleration residual on that branch. This falsifies the universal claim "the scalar $1/r$ action by itself is the exact action for the Master EOM." It does not falsify the transmitter-side Master Equation or the possibility of a later causal wake-state action. It means the action proof must close the residual, retained-history update, and conserved accounts without reintroducing receiver velocity into the arriving acceleration.

**No-go scaffold (same-support local scalar counterterm).** The clean local scalar counterterm route is closed under the following restricted assumptions: the added term has the same causal-surface support as the $1/r$ kernel, uses only $\tilde g_{ij}$, $r_{ij}$, and $J_{ij}$ on the existing branch chart, introduces no new variables, adds no off-surface support, and is not fitted after the acceleration law is already known. Suppressing the common coupling and sign factors, the allowed branch-pair form is
$$
S_{\mathrm{ct},ij}^{(\eta)}
=
\int dT\,dT'\,
\Theta(T-T')\,
a(r_{ij},J_{ij})\,\delta_\eta(\tilde g_{ij})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e0e658a8d1699088)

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

[View →](../../../../../equation-mapping.html#corpus-equation-d2f3846e22a3675c)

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

[View →](../../../../../equation-mapping.html#corpus-equation-5d01ce803adcf4f0)

The optional $J_{ij}$-dependence can add transverse and transmitter-velocity terms, but it does not remove the scalar radial coefficient that must cancel the original derivative-of-delta residual. Cancelling that coefficient for all admitted receiver variations requires
$$
a(r_{ij},J_{ij})
=
-\frac{1}{r_{ij}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d7c49dd7c2a624a8)

This choice necessarily adds
$$
\partial_{r_{ij}}a\,\delta_\eta(\tilde g_{ij})
=
\frac{\delta_\eta(\tilde g_{ij})}{r_{ij}^{2}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f1daf17135613a3f)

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

[View →](../../../../../equation-mapping.html#corpus-equation-773c385331edc063)

The direct kernel $K_0^{(\eta)}=\delta_\eta(g)/r$ has
$$
D_{ij}K_0^{(\eta)}
=
-\frac{\delta_\eta(g)}{r^2}
-\frac{\delta_\eta'(g)}{c_f r}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-68406e61d45abeaf)

Cancelling only the derivative-of-constraint residual would require
$$
D_{ij}K_{\mathrm{ct}}^{(\eta)}
=
\frac{\delta_\eta'(g)}{c_f r}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ec01240ded674123)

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

[View →](../../../../../equation-mapping.html#corpus-equation-865333152053c61a)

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

[View →](../../../../../equation-mapping.html#corpus-equation-c7253662ea006f9f)

For a compactly supported regularizer and a declared depth $h_+>0$ with $\delta_\eta(-h_+)=0$, define
$$
K_{\mathrm{eff},h_+}^{(\eta)}(r,g)
=
\int_{-h_+}^{g}
\frac{\delta_\eta(s)}
{c_f(u-s)^2}
ds
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4985c07c2c46c679)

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

[View →](../../../../../equation-mapping.html#corpus-equation-78d8ceb7e0c482a1)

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

##### Trajectory Work Reconstruction and Total-Energy Target

Given the kinetic energy definition, the next object separates a realized-trajectory identity from a genuine Noether charge.

###### General structure

Along any realized trajectory, define the diagnostic reconstruction

$$
H_U[\{\mathbf X_i(\cdot)\},\{\mathbf V_i(\cdot)\}; T]
\equiv
K_{\mu}(T) + U(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-74e0837897bee063)

with $U(T)$ reconstructed along the realized trajectory by:

$$
U(T) = U_\ast - \int_{T_\ast}^{T} \sum_i \mu_{\text{arch}}\,\mathbf A_i(T')\cdot \mathbf V_i(T')\,dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-023f35ee976ad5b6)

where $U_\ast$ is a fixed reference and $\mathbf A_i$ is the actual acceleration given by the Master Equation (including self‑hit and partner contributions). Then:

$$
\frac{dH_U}{dT} = \frac{dK_{\mu}}{dT} + \frac{dU}{dT}
= \sum_i \mu_{\text{arch}}\,\mathbf A_i\cdot\mathbf V_i
- \sum_i \mu_{\text{arch}}\,\mathbf A_i\cdot\mathbf V_i
= 0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0ec95eb1076a0a18)

This constancy is true by construction and is not independent conservation evidence. The reconstruction is not a local function only of $(\mathbf X_i(T),\mathbf P_i(T))$, but neither does it become an off-shell Noether charge merely by retaining history.

The theorem-grade total-energy target is instead
$$
E_{\text{tot}}(T)=K_\mu(T)+E_{\text{wake}}(T),
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d7349125df7d1009)

where $E_{\text{wake}}$ must arise as the boundary charge of the same symmetry-preserving delayed action whose interior variation reproduces the Master EOM. Only that derivation, together with closed boundary flux, promotes conservation beyond the trajectory identity $dH_U/dT=0$.

###### Local canonical form in effective limits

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

[View →](../../../../../equation-mapping.html#corpus-equation-f722f412d236b2c7)

which:

- Approximates the full history-aware energy functional when assemblies are well separated and slowly varying,
- Recovers familiar particle‑mechanics structure for many emergent phenomena (orbital motion, scattering, bound states) without ever attributing energy to a continuous field.

---

##### Summary

- The quadratic **kinetic scalar** is an optional architrino-level bookkeeping proxy, not a quantity fixed by the Master Equation. Its relation to assembly rest energy or inertia must be derived on a certified assembly branch.
- **Interaction energy** is not primitive as an instantaneous position function; it is encoded in the nonlocal causal charge $E_{\text{wake}}$ and may be reconstructed from the work-integral form $U$.
- A **nonlocal variational scaffold** is available as a candidate. Cancelling the receiver-coordinate constraint residual is necessary for the displayed receiver calculation to match its target; an exact action derivation must additionally account for the transmitter variation, the admitted self-history sector, the ordered-pair normalization, and the common boundary convention. No such full derivation is established here.
- The theorem-grade **total-energy target** is an action-derived history charge $K_\mu+E_{\text{wake}}$; the realized-trajectory quantity $K_\mu+U$ is only a diagnostic identity. If a generating action and controlled coarse-graining are derived, the history charge may reduce to a canonical $H_\text{eff}=\sum \mathbf P^2/(2M)+U_\text{eff}$ for effective assemblies, with no separate substrate field-energy ontology.

Candidate energy accounting is assigned to architrino motion, received causal-wake interactions, and retained history-boundary terms. The action-derived conserved charge would be $K_{\mu}(T)+E_{\text{wake}}(T)$; the work-integral reconstruction $K_{\mu}(T)+U(T)$ is constant only by construction along realized trajectories after the same boundary convention and acceleration law have been declared.

---

#### Symmetry, Conservation, and Lyapunov Functionals

##### Introduction

The Master Equation is a state-dependent delay system: acceleration at time $T$ depends on the path-history segment over $[T-h,T]$. In this setting, conservation laws are not functions of the instantaneous state $(\mathbf X,\mathbf V)$ alone. Instead, they are **functionals on path history** that track "in-flight" wake contributions.

The comparison to delay-equation theory should therefore be read literally but narrowly. A finite-propagation two-body law is not an ordinary present-state ODE: a valid update needs a retained history segment, the active causal-root ledger, and the same receiver/transmitter branch records used by the acceleration law. In standard terminology, a reduced chart whose delayed dependencies reach only positions and velocities resembles a state-dependent delay differential equation, while a chart that retains delayed accelerations or highest-derivative constraints is closer to a neutral delay differential equation. That classification is only a mathematical comparison; the native burden remains the same-record causal-root, $D_t$, $D_r$, $W^{\mathrm{acc}}$, and wake-history ledger.

This section makes the symmetry group explicit and states the corresponding conserved functionals for isolated systems with $\eta > 0$.

##### Fundamental Symmetry Group

**Definition (Fundamental symmetry group).** The substrate and interaction kernel are invariant under
$$
G_{\text{fund}} = E(3) \times \mathbb{R}_{\text{time}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0dd5e8e5d11a752f)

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

[View →](../../../../../equation-mapping.html#corpus-equation-40278c47924a9c80)

for every $i$, with the same transformation also preserving all causal-root relations $\mathcal{C}_{ij}(T_r)$. For generic states this condition fails, so effective indistinguishability must be treated as coarse-grained observer bookkeeping rather than substrate identity.

##### Generalized Momentum and Angular Momentum

The delayed theory separates ordinary mechanical motion from the causal-wake history that is still in flight. For an action-derived delayed model with translation and rotation symmetry, the full Noether charges are history functionals: the particle-only quantities need not be conserved by themselves, but the particle-plus-wake totals are. In regularized or numerical variants, the same expressions should be treated as conserved diagnostics only when the chosen regularization preserves those symmetries.

**Definition (Mechanical momentum).**
$$
\mathbf{P}_{\text{mech}}(T) = \sum_i \mu_{\text{arch}} \mathbf V_i(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fd6a611390bec855)

This is the mechanical momentum of the optional quadratic kinetic proxy. On a general primitive kinetic-scalar chart, each $\mu_{\text{arch}}\mathbf V_i$ is replaced by the declared conjugate momentum $\mathbf p_i=P(\|\mathbf V_i\|)\hat{\mathbf V}_i$, with $P'(s)=K'(s)/s$ as specified in [Energy](../../../../markdown/aaa/dynamics/energy.md#kinetic-energy-and-momentum-of-a-single-architrino). Energy also owns the near-zero assumptions and the kinetic-Lagrangian reconstruction for a general $K$. The action-derived charges displayed here use the quadratic bookkeeping proxy; a general kinetic chart requires that reconstructed kinetic Lagrangian and a complete revariation of the delayed action. Neither construction assigns primitive mass to an architrino, and no general conservation claim follows by substitution alone.

Because the accelerations are delayed, $d\mathbf{P}_{\text{mech}}/dT$ is generally nonzero.

**Definition (Wake momentum functional).** For an isolated system, define
$$
\mathbf{P}_{\text{wake}}(T) = \mathbf{P}_{\text{wake}}(T_\ast) - \int_{T_\ast}^{T} \sum_i \mu_{\text{arch}}\mathbf A_i(T')\,dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-92e4ca1e090913fd)

where $\mathbf A_i$ is supplied by the Master Equation and $\mu_{\text{arch}}$ belongs only to the quadratic momentum proxy.

**Validation condition (total momentum).**
$$
\mathbf{P}_{\text{tot}}(T) \equiv \mathbf{P}_{\text{mech}}(T) + \mathbf{P}_{\text{wake}}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f9ded81301c3aab8)

is constant in time for isolated solutions of the symmetry-preserving nonlocal action. With the integral definition above, constancy along one realized trajectory is true by construction; independent conservation evidence requires $\mathbf P_{\text{wake}}$ to be derived as the spatial-translation boundary charge of that same action. For working regularized models it remains a validation condition.

**Definition (Mechanical angular momentum).**
$$
\mathbf{L}_{\text{mech}}(T) = \sum_i \mathbf X_i(T) \times \mu_{\text{arch}} \mathbf V_i(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7447bf33b2bd3cef)

**Definition (Wake angular momentum functional).**
$$
\mathbf{L}_{\text{wake}}(T) = \mathbf{L}_{\text{wake}}(T_\ast) - \int_{T_\ast}^{T} \sum_i \mathbf X_i(T')\times \mu_{\text{arch}}\mathbf A_i(T')\,dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fcee7e82042c41df)

**Conservation target (total angular momentum).**
$$
\mathbf{L}_{\text{tot}}(T) \equiv \mathbf{L}_{\text{mech}}(T) + \mathbf{L}_{\text{wake}}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7bd7f724990f8ce8)

is the angular-momentum decomposition associated with rotational invariance of the nonlocal causal action. For isolated solutions of the symmetry-preserving action model it is conserved. For working regularized models, conservation of $\mathbf{L}_{\text{tot}}$ is a validation condition rather than an automatic consequence.

**Remark.** These definitions mirror the energy decomposition used earlier: the apparent "missing" momentum and angular momentum are assigned to in-flight causal-wake geometry. The total quantities are therefore functionals of the path history, not functions of the instantaneous particle state alone.

##### Energy Functional and No-Runaway Criterion

If a time-translation-invariant action generates the equation and its boundary charge is retained, the associated conserved history functional has the form
$$
E_{\text{tot}}(T) = K_{\mu}(T) + E_{\text{wake}}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6e4c87345302dc6a)

where $K_{\mu}$ is the quadratic kinetic bookkeeping proxy and $E_{\text{wake}}$ denotes the exact nonlocal interaction charge. In direct trajectory evaluation, $U$ may be used as a compatible reconstruction up to a constant offset when it is derived from the same action-level acceleration law and boundary convention.

This statement would be exact for a valid action-based delayed theory. The displayed scalar action is not yet such a theory because its variation does not reproduce the canonical Master Equation on generic branches. For an auxiliary regularized model, the expression is a history-aware bookkeeping candidate unless its own generating action and boundary charge are supplied; even then, a separate recovery argument is required before the charge can be attributed to the Master Equation.

There is an important independence limit. If $E_{\text{wake}}$ or $U$ is defined only by integrating the same realized acceleration power $-\sum_i\mu_{\text{arch}}\mathbf A_i\cdot\mathbf V_i$, then constancy of $K_\mu+E_{\text{wake}}$ is true by construction. That reconstruction cannot independently detect a persistent same-sign tangential acceleration: it merely books the kinetic change into the opposite wake entry. An independent no-runaway or circular-closure test therefore needs the action-derived time-translation boundary charge, or another separately derived finite-window wake account, rather than the work integral alone.

**Lemma (Bounded work rate under regularization).** If $\eta>0$ and the mollified kernel bounds the total acceleration by $A_{\max}(\eta)$ on the declared finite branch set, then
$$
\bigg|\frac{dK_{\mu}}{dT}\bigg| \le \sum_i \mu_{\text{arch}}\|\mathbf A_i\|\,\|\mathbf V_i\|
\le N\,\mu_{\text{arch}}A_{\max}(\eta)\,V_{\max}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-43a9adac0a00528d)

**Theorem target (No-runaway criterion).** For an isolated system with fixed $\eta>0$, suppose a generating action supplies a conserved charge $E_{\mathrm{tot}}=K_\mu+E_{\mathrm{wake}}$ and $E_{\mathrm{wake}}$ is bounded below on the admissible history class. Then $K_\mu\le E_{\mathrm{tot}}-\inf E_{\mathrm{wake}}$, so the quadratic kinetic proxy remains bounded wherever the solution exists. This conclusion cannot be obtained independently from $U$ when $U$ is defined by integrating the same realized power, because $K_\mu+U$ is constant by definition.

The target excludes runaway only after both the independent conserved charge and its lower bound are proved. A finite separation floor may help bound a local kernel, but it does not by itself prove a lower bound for the complete nonlocal boundary charge.

##### Simulation Diagnostics (Symmetry and Conservation)

In addition to the convergence checks in [Numerical Implementation Notes](#numerical-implementation-notes), track these candidate functionals in any isolated run:

- **Total-energy diagnostic**: monitor $H_{\text{tot}}(T)=K_{\mu}(T)+E_{\text{wake}}(T)$ when an independently derived wake charge is available. A declared reconstruction $K_\mu+U$ checks arithmetic consistency but not conservation independently.
- **Total-momentum target**: monitor $\|\mathbf P_{\text{tot}}(T)-\mathbf P_{\text{tot}}(T_{\mathrm{init}})\|$ only after the wake term and boundary convention are declared.
- **Total-angular-momentum target**: monitor the analogous history-inclusive residual; in planar runs, monitor axis drift only when $\mathbf L_{\text{tot}}\ne\mathbf0$.
- **Binary symmetry defect** (for symmetric initial data):
$$
\Delta_{\text{sym}}(T)=\|\mathbf X_1(T)+\mathbf X_2(T)\|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8f14a30e289f615b)

A secular drift indicates numerical asymmetry or a symmetry-breaking perturbation.

These diagnostics operationalize the symmetry constraints and provide early warning of numerical artifacts or model inconsistencies.

##### Closure Interface: Coarse-Graining Gate to Effective Quantum Envelope

For integration with the quantum recovery program, the Master Equation provides the microscopic criterion:
$$
\frac{d^2\mathbf X_i}{dT_r^2}=\text{delayed causal-hit sum over }\mathcal{C}_{ij}(T_r)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-43f75583f580d9cf)

The required next reduction is a controlled map to mesoscopic density dynamics:
$$
f(T,\mathbf X,\mathbf V)
\Longrightarrow
(\rho,\mathbf{u},S)
\Longrightarrow
\psi=\sqrt{\rho}\,e^{iS/\hbar_{\mathrm{eff}}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4846742902c81c7b)

Closure condition for this interface:
- the same coarse-graining window that preserves validated dynamical invariants must recover the effective Schrödinger limit in the non-relativistic, weak-field, fixed-particle-number regime;
- residual non-Markovian terms must be explicitly retained as correction operators, not absorbed into uncontrolled fitting.

**Return-map symplectic residual for an action-derived branch.** When a replayable branch chart admits an action-derived reduced Hamiltonian description, the section return map must preserve the reduced symplectic structure. Let $z=(Q^a,\Pi_a)$ be local reduced coordinates after the retained root constraints and section condition have been solved, let
$$
\mathcal{P}_{\mathcal{S}}:z_n\mapsto z_{n+1},
\qquad
M_{\mathcal{S}}=D\mathcal{P}_{\mathcal{S}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-01e9e734e2bb48b2)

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

[View →](../../../../../equation-mapping.html#corpus-equation-ef487038526ffcc4)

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

[View →](../../../../../equation-mapping.html#corpus-equation-992724fa24beb261)

The velocity-coupled one-form shifts canonical momentum and yields the effective Lorentz-force law. Under
$$
\phi_{\mathrm{eff}}\mapsto\phi_{\mathrm{eff}}-\partial_{t_{\mathrm{eff}}}\chi,
\qquad
A_i^{\mathrm{eff}}\mapsto A_i^{\mathrm{eff}}+\partial_{x_{\mathrm{eff}}^i}\chi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0b37b69f05a1c86e)

the Lagrangian changes only by $e\,d\chi/dt_{\mathrm{eff}}$, so the effective equations are unchanged. In $\mathbb{A}\mathbb{A}\mathbb{A}$ this is a comparison structure, not substrate ontology: the primitive kernel still contains only radial causal hits. The corresponding closure target is to extract an assembly-level effective one-form
$$
\mathcal{A}_{\mathrm{eff}}
=
A_a^{\mathrm{eff}}(Q,t_{\mathrm{eff}})\,dQ^a-\phi_{\mathrm{eff}}(Q,t_{\mathrm{eff}})\,dt_{\mathrm{eff}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-71f7095a28149cb9)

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

[View →](../../../../../equation-mapping.html#corpus-equation-c39fcffaa291e22b)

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

[View →](../../../../../equation-mapping.html#corpus-equation-ff08ef4ba61b108d)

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

[View →](../../../../../equation-mapping.html#corpus-equation-9237adce6961b195)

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

[View →](../../../../../equation-mapping.html#corpus-equation-66e5b9df2fda295e)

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

[View →](../../../../../equation-mapping.html#corpus-equation-a9afcdaaaa62df44)

provided the record has no explicit $dT_{t,ij,\ell}/dT$ dependence after the chosen reduction. Variation with respect to the receiver position exposes the constraint contribution
$$
\delta_{\mathbf X_i}
\int_W\lambda_{ij,\ell}G_{ij,\ell}\,dT
=
\int_W
\lambda_{ij,\ell}(T)\,
\hat{\mathbf r}_{ij,\ell}(T)\cdot\delta\mathbf X_i(T)\,dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3c0ff3816b3ca015)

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

[View →](../../../../../equation-mapping.html#corpus-equation-476c1f32e3d8c447)

Here $o_\ell$ denotes the receiver index of branch record $\ell$. This is the delayed-action analogue of ordinary holonomic constraint handling: one may solve constraints into generalized coordinates, or retain them with multipliers, but the multiplier ledger must not be hidden inside a claimed exact acceleration law.

**Noether history-functional balance target.** Let $S_{\mathfrak{B}}^{(\eta)}$ be a symmetry-preserving regularized action on a retained branch chart, and let a one-parameter transformation have infinitesimal generator $\boldsymbol{\xi}_i(T)$ on each worldline. If the action changes only by endpoint terms,
$$
\delta_{\xi}S_{\mathfrak{B}}^{(\eta)}
=
\left[
B_{\xi}^{(\eta)}(T)
\right]_{T_a}^{T_b}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c27b169c168184bc)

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

[View →](../../../../../equation-mapping.html#corpus-equation-0153fbafc16b3371)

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

[View →](../../../../../equation-mapping.html#corpus-equation-ff4727403c877a68)

where $\mathbf{R}_{A,i}^{(\eta)}$ is the acceleration residual of the same action and $\mathcal{B}_{\xi}^{(\eta)}$ collects leakage through finite memory endpoints, period cuts, omitted branch records, and non-characteristic tail endpoints. Exact conservation follows only when both terms vanish. Time translation, spatial translation, and rotation are the special cases that produce energy, momentum, and angular momentum above. This is the delayed version of the standard symmetry-to-conservation statement, with the crucial difference that the conserved object is a particle-plus-wake history functional rather than an equal-time particle function.

### References

- William Rowan Hamilton, “On a General Method in Dynamics,” *Philosophical Transactions of the Royal Society of London* 124 (1834): 247–308, [doi:10.1098/rstl.1834.0017](https://doi.org/10.1098/rstl.1834.0017).
- Emmy Noether, “Invariante Variationsprobleme,” *Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257, [original publication](https://eudml.org/doc/59024).
- Hans-Otto Walther, “The solution manifold and $C^1$-smoothness for differential equations with state-dependent delay,” *Journal of Differential Equations* 195 (2003): 46–65, [doi:10.1016/j.jde.2003.07.001](https://doi.org/10.1016/j.jde.2003.07.001).

## Energy

In $\mathbb{A}\mathbb{A}\mathbb{A}$, energy accounting begins with moving architrinos and the causal wakes recorded by their motion. An architrino is a primitive pointlike entity carrying one polarity. A [causal wake](../../../../markdown/aaa/foundations/architrino.md#the-wake-is-geometry-not-fluid) is the expanding record emitted along its path, not hidden fuel, a vacuum reservoir, or a second substance in the Euclidean void. Motion changes wake geometry, branch timing, and the acceleration available at a receiver; it does not turn the wake into an independent material thing.

This chapter answers four linked questions. What kinetic bookkeeping is allowed for a single architrino? How does work occur when a receiver crosses delayed causal wakes? How do assemblies hide or expose internal energy? How can Noether sea coupling make energy, inertia, and effective geometry appear at larger scales?

The chapter underwrites [Particle Masses](../../../../markdown/aaa/assemblies/particle-masses.md), [Coincident-Midpoint Orthogonal-Axis Braid Dynamics](../../../../markdown/aaa/noether-braid/zero-axial-offset-three-binary-dynamics-and-interpretation.md#zero-axial-offset-three-binary-dynamics-and-interpretation), [Noether Braid](../../../../markdown/aaa/noether-braid/noether-braid.md), [Noether Sea Pro/Anti Coupling](../../../../markdown/aaa/spacetime/noether-sea-pro-anti-coupling.md), [Emergent Metric](../../../../markdown/aaa/spacetime/emergent-metric.md), and the constructive delay-energy standard in [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md).

All such dynamics unfold on absolute time $T$ and the Euclidean void. A causal wake surface is the sphere emitted at one past time $T_t$; a causal root is an emission time satisfying $\|\mathbf X_i(T)-\mathbf X_j(T_t)\|=c_f(T-T_t)$ with $T_t<T$. The receiver lies on that surface when it receives the hit. The [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form) assigns each admitted hit a signed acceleration along the line from the emission point to the receiver. Derivations retain the wake speed $c_f$ symbolically; numerical examples use $c_f=1$.

The chapter separates the primitive acceleration law, candidate kinetic and history-energy bookkeeping, effective assembly response, and observer comparison. Mass belongs to the last two levels. Its proposed origin in internal geometry, shielding, and Noether sea coupling is developed here as a recovery target; the quantitative mass map has not been derived.

Spacetime in this framework belongs to the effective level, not the ontological one. The [Noether sea](../../../../markdown/aaa/spacetime/noether-sea.md) is the proposed ambient population of neutral Noether braid assemblies occupying the Euclidean void. Its constitutive state is a candidate common source of assembly inertia and effective geometry; deriving that shared response from stable assemblies remains a closure obligation.

---

### Kinetic Energy and Momentum of a Single Architrino

The Master Equation specifies architrino acceleration but does not independently specify a kinetic-energy or momentum functional. This section therefore introduces the most general isotropic bookkeeping pair used by the later energy tests and states the conditions under which the pair is mutually compatible.

- **Kinetic Energy $E_k$**

  For a single architrino $a$ with velocity $\mathbf V_a(T)$, define a candidate kinetic scalar by

  $$E_{k,a}(T) = K(s_a),\qquad s_a=\|\mathbf V_a(T)\|,$$

  [View →](../../../../../equation-mapping.html#corpus-equation-9c26d744155fdd7c)

  where $s_a$ is the speed. The bookkeeping assumptions are $K(0)=0$, strict convexity, and monotonic increase for $s>0$. These assumptions make speed recoverable from the scalar value, but they do not follow from the acceleration law. The primitive domain has no imposed finite speed cap. An auxiliary comparison chart may impose $K'(s)\to\infty$ at a declared saturation scale, but that chart does not define the primitive ontology. The function must ultimately be fixed by consistency across independently certified branches.

  > Claim grade: guessed for the existence and form of the primitive kinetic scalar. Falsifier: incompatible back-solved $K$ or $\mu_K=K'(s)/s$ on two certified branches, after matching units and boundary conventions, would reject a universal scalar of this form.

- **Momentum $\mathbf{p}_a$**

  Define the corresponding isotropic momentum-like vector by

  $$\mathbf p_a(T) = P\big(\|\mathbf V_a(T)\|\big)\,\hat{\mathbf V}_a(T), \quad \hat{\mathbf V}_a = \frac{\mathbf V_a}{\|\mathbf V_a\|},$$

  [View →](../../../../../equation-mapping.html#corpus-equation-cea96aa9e5fc3a55)

  where $P$ is a speed-dependent magnitude. Its physical interpretation remains to be established by consistency with assembly behavior.

  If this momentum is treated as the conjugate momentum for the primitive kinetic scalar, its rate must reproduce the kinetic-scalar power for arbitrary nonzero velocity and acceleration. This work-power compatibility makes $P$ and $K$ dependent:
  $$
  P'(s)=\frac{K'(s)}{s}=\mu_K(s),
  \qquad
  P(s)=\int_0^s\frac{K'(u)}{u}\,du
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-7ef7b1701c66d826)

  after choosing $P(0)=0$. The integral through rest additionally requires $K'(0)=0$ and local integrability of $K'(u)/u$ near $u=0$; these conditions are not supplied by differentiability away from rest alone. If work-power compatibility is not imposed, $\mathbf{p}$ should be read as a momentum-like bookkeeping vector rather than a conjugate momentum generated by the same kinetic chart.

  Under the stated differentiability and near-zero assumptions, the kinetic Lagrangian associated with this momentum account is

  $$
  \ell_K(s)=sP(s)-K(s)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-b34cbd136b8d7b64)

  because

  $$
  \ell_K'(s)
  =
  P(s)+sP'(s)-K'(s)
  =
  P(s),
  \qquad
  \mathbf p\cdot\mathbf V-\ell_K=K.
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-9055ca326d6a89e1)

  The scalar $K$ is the kinetic-energy candidate, while $\ell_K$ is the kinetic Lagrangian whose velocity derivative generates the declared momentum. A general action cannot use $K$ itself as the kinetic Lagrangian.

  **Radial-collinearity theorem.** Let $D\subseteq\mathbb R^3$ be a connected open velocity domain. Assume every pair $\mathbf u,\mathbf w\in D$ is admissible, or that the admissible increment graph is separately proved triangle-connected, and require

  $$
  \mathbf p(\mathbf w)-\mathbf p(\mathbf u)
  \parallel
  \mathbf w-\mathbf u
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-d49282c6e572403e)

  for every admitted pair. Non-collinear velocity triangles then force one common scale on every increment, so

  $$
  \mathbf p(\mathbf V)=a\mathbf V+\mathbf b.
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-3de3ad511a7d2acd)

  If the domain contains rest with $\mathbf p(\mathbf0)=\mathbf0$, or if proper-rotation equivariance excludes a fixed nonzero offset, then $\mathbf p(\mathbf V)=a\mathbf V$ and $P(s)=as$. Work-power compatibility and $K(0)=0$ then give

  $$
  K(s)=\frac{a}{2}s^2.
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-4f07d9efe71f026b)

  The linear momentum and quadratic kinetic family follows only when all sufficiently rich radial velocity increments remain radial in momentum-account space. Radial acceleration by itself does not supply this hypothesis.

  > Claim grade: derived under the stated all-pairs or triangle-connected collinearity hypothesis. Falsifier: a non-affine momentum map on a connected open domain satisfying that hypothesis would refute the theorem. The coefficient $a$ is an undetermined bookkeeping scale, not primitive architrino mass, and the theorem does not establish a physical conservation law.

  **Kinetic-scalar / closure compatibility.** The conjugacy relation constrains $K$ and $P$ within one kinetic chart. It does not determine the effective assembly signal speed $c_{\text{eff}}$. If an auxiliary finite-saturation comparison chart has scale $c_K$, identifying it with the sea-response scale is an additional matching hypothesis, expressed with a declared tolerance $\epsilon_{cK}$ as
  $$
  \left|\frac{c_{\text{eff}}}{c_K}-1\right|\le\epsilon_{cK}
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-551a6457c0e9f82d)

  This inequality is guessed for a comparison reduction, not derived from Legendre compatibility. Its falsifier is a consistent reduction whose two independently extracted scales differ beyond the declared tolerance. Primitive architrino speed remains uncapped; $c_{\text{eff}}$ belongs to the Noether sea response. The conjugate-momentum construction supplies no reason to identify either effective speed with $c_f$.

**No fundamental mass.**

Individual architrinos have no physical mass property. This is not a zero value of an otherwise present mass, and a universal kinetic coefficient does not give every architrino the same hidden mass. The expressions $E_k=\tfrac12m\|\mathbf V\|^2$ and $\mathbf p=m\mathbf V$ are therefore not primitive premises. The bookkeeping used here has the following scope:

- A kinetic scalar and momentum are candidate bookkeeping functions constrained by work-power and branch consistency.
- The substrate law is written in **acceleration-first** form.
- A quadratic-kinetic chart may introduce one universal coefficient $\mu_{\text{arch}}$, but this coefficient is not physical mass.
- "Mass" in the usual observer sense is sought only at the assembly level as an effective response property of a large internal causal-history record coupled to the Noether sea.

---

### Work–Energy Relation and Per-Hit Power

Kinetic-energy accounting is controlled by the acceleration-first master law, but the familiar quadratic work-energy form applies only after a kinetic proxy has been chosen. For a general primitive kinetic scalar with $s_a=\|\mathbf V_a\|$,

$$
\frac{dE_{k,a}}{dT}
=
K'(s_a)\frac{\mathbf V_a\cdot\mathbf A_a}{s_a}
=
\mu_K(s_a)\,\mathbf A_a\cdot\mathbf V_a,
\qquad
\mu_K(s)\equiv\frac{K'(s)}{s}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a5a7fe4b87f9cb63)

If the optional universal bookkeeping coefficient $\mu_{\text{arch}}$ is introduced, the quadratic proxy $K_{\mu,a}=\frac{1}{2}\mu_{\text{arch}}\|\mathbf V_a\|^2$ satisfies

$$
\frac{dK_{\mu,a}}{dT} = \mu_{\text{arch}}\mathbf A_a(T)\cdot\mathbf V_a(T).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a47c01bd459d1e0f)

This identity is only the derivative of the chosen quadratic scalar. It does not establish that $\mu_{\text{arch}}$ is primitive mass or that the scalar is conserved.

From the canonical per-hit law

$$
\mathbf A_{ij}(T;T_t)
=
\kappa\,\sigma_{ij}\,
\frac{|q_i q_j|}{r_{ij}^2}
W_{ij}^{\mathrm{acc}}(T;T_t)\,\hat{\mathbf{r}}_{ij}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e78bc4ad7eaf2974)

where
$$
D_{t,ij}(T;T_t)
\equiv
c_f-\mathbf V_j(T_t)\cdot\hat{\mathbf{r}}_{ij},
\qquad
D_{r,ij}(T;T_t)
\equiv
c_f-\mathbf V_i(T)\cdot\hat{\mathbf{r}}_{ij},
\qquad
W_{ij}^{\mathrm{acc}}(T;T_t)
\equiv
\frac{c_f}{|D_{t,ij}(T;T_t)|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f456741d2054c9b9)

is the transmitter-side acceleration weight. Here $r_{ij}$ and $\hat{\mathbf r}_{ij}$ are evaluated on the same retained causal branch. The transmitter-side factor $D_t$ sets root transversality and acceleration density; $D_r/D_t$ separately records signed root playback.

Decompose the receiver's velocity into radial and transverse components:

$$\mathbf V_i = V_r \hat{\mathbf{r}}_{ij} + \mathbf V_\perp, \quad V_r=\mathbf V_i\cdot\hat{\mathbf{r}}_{ij}.$$

[View →](../../../../../equation-mapping.html#corpus-equation-1dac00db984c671b)

In the quadratic bookkeeping chart, define $K_\mu=\tfrac12\mu_{\mathrm{arch}}\|\mathbf V_i\|^2$. Because $\mathbf A_{ij}\parallel\hat{\mathbf{r}}_{ij}$:

- The **instantaneous work rate** from this hit is

  $$
  \frac{dK_\mu}{dT}\bigg|_{\text{hit}}
  =
  \mu_{\text{arch}}\mathbf A_{ij}\cdot\mathbf V_i
  =
  \mu_{\text{arch}}\kappa\,\sigma_{ij}\,|q_i q_j|
  \frac{W_{ij}^{\mathrm{acc}}(T;T_t)}{r_{ij}^2}\,V_r
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-30b33c7cd55f1df3)

  Only $V_r$ contributes to instantaneous quadratic-proxy power. For the primitive scalar $K$, replace $\mu_{\text{arch}}$ by $\mu_K(\|\mathbf V_i\|)$.

- A hit only changes the **along-the-line** component of velocity; sideways motion $\mathbf V_\perp$ is unchanged instantaneously.

---

### Potential Energy and Causal-Wake Potential

Potential energy is a candidate scalar reconstruction of the interaction between a receiver architrino and the net causal-wake record generated by all transmitters, including nontrivial self-hit branches where they exist. The Master Equation supplies acceleration directly; a potential is valid only on a branch chart where its receiver-coordinate gradient reproduces that acceleration.

#### Net Causal-Wake Potential

At a point $\mathbf X$ and time $T$, suppose the retained source histories admit scalar representatives on one common regular receiver chart. For a finite set of sources, their sum is

$$\Phi_{\text{net}}(\mathbf X,T) = \sum_o \Phi_o(\mathbf X,T).$$

[View →](../../../../../equation-mapping.html#corpus-equation-1743c15c55550355)

Here $\Phi_o$ includes the admitted roots of source $o$ and is normalized per unit receiver polarity in the chosen quadratic bookkeeping chart. The [local scalar derivation](../../../../markdown/aaa/dynamics/master-equation.md#superposition-and-local-wake-geometry) gives the per-root energy $U_{i,o,b}=\mu_{\text{arch}}\kappa q_iq_o\operatorname{sgn}(D_{t,b})/r_b$: differentiating the selected root as the receiver moves reproduces $\mu_{\text{arch}}\mathbf A_{i,o,b}=-\nabla U_{i,o,b}$. The sign of $D_{t,b}$ is constant on the connected chart, which excludes collisions, singular roots, and root-selection boundaries. Finite superposition then follows by linearity of the gradient; an infinite population also requires a convergent sum and permission to differentiate it.

#### Potential Availability Is Geometric

The phrase "an architrino emits potential" should not be read as a transmitter continually spending an internal fuel. The emission is the causal-wake geometry of the architrino itself: at each emission time, an expanding causal wake surface is added to the transmitter's path history. That causal structure can later participate in work, but it is not a material energy substance stored inside the Euclidean void.

Potential energy is therefore relational. It is assigned when a receiver is placed in a transmitter's path-history causal-wake record and its trajectory intersects the relevant causal wake surfaces. The receiver's energy accounting depends on the active causal roots, their inverse-square distance factors, their polarity signs, the transmitter-side root denominator, the transmitter-side acceleration weight, and the receiver's radial motion through the line of action. In the general per-hit law the transmitter-side factor is

$$
D_{t,ij}(T;T_t)
=
c_f-\mathbf V_j(T_t)\cdot\hat{\mathbf{r}}_{ij}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ef3fbb3ed212556d)

and the receiver-side factor is

$$
D_{r,ij}(T;T_t)
=
c_f-\mathbf V_i(T)\cdot\hat{\mathbf{r}}_{ij}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bc6aaccf1c17c159)

The branch strength is $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$, while the instantaneous power delivered to the receiver is controlled by

$$
\mathbf A_{ij}\cdot\mathbf V_i
=
\big(\mathbf A_{ij}\cdot\hat{\mathbf r}_{ij}\big)\,V_r
$$

[View →](../../../../../equation-mapping.html#corpus-equation-31d12a9f37326e23)

The signed radial component retains polarity: an attractive contribution points opposite to $\hat{\mathbf r}_{ij}$. For example, with $c_f=1$, receiver velocity $\mathbf V_i=(1,0,0)$ and contribution $\mathbf A_{ij}=(-1,0,0)$ in normalized units, the power factor is $-1$. Taking the acceleration norm would incorrectly give $+1$. Root timing is separate: differentiating the causal equation along the receiver trajectory gives $dT_t/dT=D_r/D_t$ on a regular branch. Neither the sign of this playback ratio nor the receiver factor replaces the transmitter-side acceleration weight.

Thus the potential to do work is broadly available wherever causal wakes pass, but work is realized only through an actual receiver trajectory. A quiet region is not a region with no causal activity; it is a region where the active wake contributions sum to negligible net acceleration and negligible net power for the assemblies present there.

#### Potential Energy

For a receiver architrino $i$ with polarity $q_i$ at position $\mathbf X_i(T)$, the potential energy $U_i(T)$ is the fixed-history bookkeeping value assigned to the current configuration against the causal path-history wake record:

$$U_i(T) = q_i\,\Phi_{\text{net}}[\text{history}]\big(\mathbf X_i(T),T\big).$$

[View →](../../../../../equation-mapping.html#corpus-equation-db8d90188e15f2f2)

The sign of $\Phi_{\text{net}}$ is not a sign on total energy. A negative causal-wake potential contribution from an electrino source is a polarity-signed interaction record; it becomes energy bookkeeping only after the receiver polarity, active causal root, line-of-action geometry, transmitter-side factor, transmitter-side acceleration weight, and receiver radial motion are specified. Work can therefore occur relative to a negative potential without introducing a negative-energy substance or a negative total-energy reservoir.

Unlike electrostatics, $\Phi_{\text{net}}$ is not a function of instantaneous source positions but a functional of their past worldlines intercepted by the backward causal-wake record of $\mathbf X_i(T)$. The gradient $\nabla\Phi_{\text{net}}$ is taken with respect to the receiver's spatial coordinates on the fixed background, holding the causal history fixed. The emission selector can be a delta distribution while its emission-time integral is smooth on a regular receiver chart. For a stationary source with a retained root, the resulting scalar is proportional to $1/r$, smooth away from the source. A finite-width selector alone does not regularize a coincident point-source amplitude or an uncontrolled infinite sum.

For a mollified effective potential $\Phi_\eta$ in the quadratic bookkeeping chart, the fixed-history target is

$$\mu_{\text{arch}}\mathbf A_i(T) = -\nabla_{\mathbf X_i}U_i(T) = -q_i \nabla_{\mathbf X_i} \Phi_\eta[\text{history}]\big(\mathbf X_i(T),T\big),$$

[View →](../../../../../equation-mapping.html#corpus-equation-6eef4154628cac82)

This is a matching condition for the declared finite-width model. The regular-chart identity above already holds for moving simple roots; it does not require a quasi-static source. A mollified kernel needs its own scalar derivation and convergence comparison. For a general kinetic scalar, a variational reduction would instead concern the conjugate-momentum rate and must be derived from the same accepted action. Replacing $\mu_{\text{arch}}$ pointwise by $\mu_K$ does not prove that reduction.

#### Macroscopic Cancellation and Localized Resonance

Constant causal emission by many architrinos does not imply a large random macroscopic acceleration. The net causal-wake potential is a superposition, and in a large, incoherent population the leading gradients arrive with many signs, distances, phases, and line-of-action directions. For a receiver sampling such a population, macroscopic quietness is a two-moment condition, not only a mean-zero statement:

$$
\left\|
\left\langle \nabla \Phi_{\text{net}}\right\rangle_W
\right\|
\le
\epsilon_{\text{mean}},
\qquad
\frac{
\operatorname{Var}_W\!\left(\nabla\Phi_{\text{net}}\right)
}{
\left\|\nabla\Phi_{\text{coh}}^{\text{bound}}\right\|^2
}
\le
\epsilon_{\text{var}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7380906ec15d3d86)

Here $\langle\cdot\rangle_W$ denotes the declared sampling average, and $\operatorname{Var}_W(\mathbf G)=\langle\|\mathbf G-\langle\mathbf G\rangle_W\|^2\rangle_W$ is a scalar variance. The reference $\nabla\Phi_{\text{coh}}^{\text{bound}}$ is a nonzero coherent-assembly gradient measured with the same normalization. Both bounds use the horizon, screening, and summation prescription that makes the many-source sum converge. A small mean alone does not control fluctuations. These are the conditions needed for a densely active Noether sea to be macroscopically quiet; incoherence does not establish them. The proposed vacuum-like limit is a population with small mean response and small fluctuations for the probes being considered.

Mean-zero wake potential is therefore not zero total energy. A statistically neutral $50/50$ electrino/positrino inventory can make the large-scale potential gradient and received power nearly vanish while still carrying kinetic energy, local correlated interaction energy, retained wake-history content, and Noether sea organization. The candidate conserved quantity for an isolated exact trajectory is a history-aware total ledger, not "initial kinetic energy plus a naive instantaneous potential" evaluated after the wake record has been discarded. Its conservation remains a closure target until one accepted causal action or causal-wake update derives the motion, wake, and boundary accounts on the same provenance-complete causal-root record.

For energy accounting, cancellation is applied only after transmitter identity, polarity, emission time, active causal root, branch Jacobian, line-of-action geometry, and receiver radial power have been retained. A net-zero scalar potential channel is therefore a projection of a richer transmitter-tagged ledger, not proof that no wake-history energy, internal branch energy, or coherent work opportunity remains available to a receiver whose branch resolves the contributing rows.

A localized phase-correlated assembly is the candidate setting for sustained, non-canceling exchange. A collinear breather denotes the proposed bounded oscillation of an opposite-polarity pair along one line. Its existence requires the complete partner and self-hit acceleration balance and a retained bounded trajectory. The $1/r^2$ factor favors nearby hits at comparable weights, but nearest-branch dominance also requires control of root weights, multiplicities, and the far-source sum. Neither binding nor quietness follows from distance scaling alone.

---

### Energy Conservation and Exchange

Energy conservation is a required closure target. Its derivation must show, on one retained causal-root record, how kinetic motion exchanges with causal-history interaction content while every active root, admitted self entry, fold, and boundary transfer has unique provenance. The wake term in the candidate ledger should not be read as an independent material reservoir that drains from the transmitter with every unreceived causal wake surface; it must be derived as nonlocal bookkeeping from the same time-translation-invariant causal action or causal-wake update that generates the acceleration contributions. Time-translation symmetry is necessary but insufficient: the action route must extend the variational symmetry argument of [Noether (1918)](https://eudml.org/doc/59024) to the delayed history and its boundary terms, while either route requires signed motion, wake, and boundary accounts with complete pairwise provenance and no double booking. For mollified working models, an exact conservation claim additionally requires the regularization to inherit the accepted action or update rather than being inserted only at the acceleration-operator level.

Virial language is a conditional reduced-model comparison. Suppose a derived canonical reduction supplies $\dot{\mathbf p}=-\nabla U$ and a potential homogeneous of degree $p$ in its spatial coordinates. The product rule gives $d(\mathbf X\cdot\mathbf p)/dT=\mathbf V\cdot\mathbf p-pU$. Averaging over $[T_a,T_b]$ leaves the endpoint term $[\mathbf X\cdot\mathbf p]_{T_a}^{T_b}/(T_b-T_a)$. The familiar $\langle2K-pU\rangle=0$ follows only when that endpoint term vanishes and the kinetic chart is quadratic, so $\mathbf V\cdot\mathbf p=2K$. For a general $K$, the left kinetic term is $sP(s)$; for example $K=s^4$ gives $sP=4K/3$. Here $p$ in $pU$ is the homogeneity degree, distinct from the vector $\mathbf p$. This calculus does not derive a canonical reduction of the delayed law; see [Analytic Baselines](../../../../markdown/aaa/validation/simulations/action-energy/analytic-baselines.md#analytic-baselines).

For a differentiable trajectory, the kinetic work integral is an identity of the chosen scalar. In a quadratic chart with a valid receiver potential $\mu_{\text{arch}}\mathbf A=-\nabla U$, its relation to potential change includes the explicit time dependence:

$$
\Delta E_k
=
\int_{T_a}^{T_b}
\mu_K(\|\mathbf V\|)\,\mathbf A\cdot\mathbf V\,dT,
\qquad
\Delta K_\mu=-\Delta U+
\int_{T_a}^{T_b}\partial_T U(\mathbf X(T),T)\,dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-179020f3e21467c8)

The second equality follows from $dU/dT=\nabla U\cdot\mathbf V+\partial_T U$. Fixed source identities do not make their wake histories stationary. Only when the explicit-time term vanishes does it reduce to $\Delta K_\mu=-\Delta U$. A full history-functional energy can require additional boundary/history terms; a receiver potential is not that functional by definition.

For an **isolated system** of architrinos and their wakes, the candidate total-energy functional is:

$$E_{\text{total}} = \sum_a E_{k,a} + U_{\text{int}} + E_{\text{wake}},$$

[View →](../../../../../equation-mapping.html#corpus-equation-8c38f91bbb573425)

Its acceptance as a constant of motion requires a derivation from the accepted causal action or causal-wake update, a provenance-complete causal-root ledger with no double booking, and closed motion, wake, and boundary accounts on the same record. In mollified working models, this same bookkeeping is exact only when the mollified kernel inherits the action-level time-translation symmetry; otherwise it remains the natural candidate history functional to monitor, but not an established exact invariant.

- $U_{\text{int}}$ is an optional effective decomposition of near-field interaction energy.
- $E_{\text{wake}}$ is the candidate history-dependent account for nonlocal interaction content carried by wake structures and any radiation-like transport through the Noether sea.

These equations specify the ledger that must be derived and closed; they do not assert that exact energy conservation has already been established.

The same distinction governs cosmological redshift. Because the Euclidean void does not expand and absolute time supplies the comparison parameter, a transparent redshift branch cannot treat the photon's missing energy as a bookkeeping disappearance. At the universe-state level, the conservation target is a scalar ledger of architrino kinetic/configuration energy, causal-wake energy in flight, and Noether sea constitutive energy:

$$
E_{\mathrm{tot}}(T)
=
E_{\mathrm{arch}}(T)
+E_{\mathrm{wake}}(T)
+E_{\mathrm{sea}}(T),
\qquad
\frac{dE_{\mathrm{tot}}}{dT}=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ad1ce80deb662efa)

This global target requires the total energy on the constant-$T$ leaf to be finite or convergently summable. For an unbounded or observationally truncated cosmology, the safe conservation statement is local continuity,

$$
\partial_T\rho_E+\nabla_{\mathbf X}\cdot\mathbf S_E=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8906a676cd2c9cc2)

tested through finite windows and boundary fluxes. In the pure transparent-path limit, after source, recoil, remnant, and boundary terms have been separated, a bundle redshifted by $1+z$ carries the deficit

$$
\Delta E_{\gamma}^{\mathrm{loss}}
=
E_{\mathrm{emit}}-E_{\mathrm{obs}}
=
E_{\mathrm{emit}}\frac{z}{1+z},
\qquad
-\Delta E_{\gamma}^{\mathrm{loss}}
+\Delta E_{\mathrm{sea,path}}
=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c9d3af81587e21ed)

Here $\Delta E_{\mathrm{sea,path}}>0$ denotes energy gained by the retained path and Noether sea account. If the Noether sea update needed to close this row is nonlocal, re-radiating, path-history inconsistent, or incompatible with image sharpness and CMB blackbody preservation, the fixed-void redshift branch has failed the energy ledger rather than solved cosmological redshift.

Consistency rule: either use $E_{\text{wake}}$ alone for all interaction energy, or, if a $U_{\text{int}}$ pairwise term is retained as an effective decomposition inside assemblies, then $E_{\text{wake}}$ must explicitly omit the corresponding near-field content to prevent double counting.

For a hybrid decomposition, the omission must be checkable on the same finite window. Let $W$ denote the retained spatial region and observation record. Use one averaging kernel $W_\ell$, with resolution length $\ell$, to separate near and far interaction content and to construct the later matter-to-sea source $S_{\mathrm{mat}\to\mathrm{sea}}^{(\ell)}$. The near part is represented by $U_{\mathrm{int},W}$; only the far part is then added separately to the total. Define the partition-overlap residual
$$
\mathcal{R}_{\mathrm{dbl},W}
=
\frac{
\left|
E_{\mathrm{wake},W}^{(\eta)}
-
\left(E_{\mathrm{wake},W}^{\mathrm{far}}+E_{\mathrm{wake},W}^{\mathrm{near}}\right)
\right|
+
\left|
U_{\mathrm{int},W}
-
E_{\mathrm{wake},W}^{\mathrm{near}}
\right|
}{
\left|E_{\mathrm{wake},W}^{(\eta)}\right|
+
\left|U_{\mathrm{int},W}\right|
+
\varepsilon_E
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-89a902362ac9cb61)

with $\varepsilon_E > 0$ a declared denominator floor. A retained $U_{\text{int}}+E_{\text{wake}}$ decomposition is admissible only when $\mathcal{R}_{\mathrm{dbl},W}\to0$ under refinement of the same window, boundary record, and regularized causal action.

#### Conservation Status

The conservation claim is a level-specific statement. For an isolated branch whose acceleration law is generated by a time-translation-invariant causal action for which a delay-compatible Noether theorem has been proved, and whose signed motion, wake, and boundary accounts close on a provenance-complete causal-root record, the target statement is:

$$
\frac{d}{dT}E_{\text{total}}(T)=0,
\qquad
E_{\text{total}}(T)
=
\sum_a E_{k,a}(T)
+
U_{\text{int}}(T)
+
E_{\text{wake}}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8925bc8fee546c1f)

No accepted causal action, delay-compatible Noether theorem, provenance-complete signed-account record, or boundary-flux closure currently establishes this display as a physical invariant. It gives the shape of the theorem to be proved.

This is not a claim that $\sum_a E_{k,a}$ is constant on $\Sigma_T$, nor that a finite simulation window conserves its particle-only ledger. Delayed hits move energy between mechanical motion and causal-wake history, and finite windows must also name boundary flux, external work, and residuals. A calculation that omits one of those terms has not established energy nonconservation; it has exposed an incomplete retained record.

For any candidate scalar action kernel proportional to $1/r$ with the time-normalized constraint $\tilde g=T_r-T_t-r/c_f$, dimensional consistency requires the coefficient $\mu_{\text{arch}}\kappa$, not $\kappa/c_f$. The corresponding regularized interaction diagnostic for that candidate is proportional to $\delta_\eta(\tilde g)/r$; simple-root collapse produces $W^{\mathrm{acc}}/r$ once. An inverse-square acceleration density with a manually inserted $W^{\mathrm{acc}}$ is not an energy functional. With the polarity convention that like signs repel, the like-polarity interaction charge is positive and the boundary derivative inherits the outer minus sign declared in the action.

The wake-energy account must come from whatever action kernel is eventually accepted as generating the acceleration operator. The $1/r$ construction above constrains candidates only. Reusing the $1/r^2$ acceleration formula as energy gives the wrong units and double-counts the root weight.

In working models the exact claim is conditional. If the mollifier, history window, self-branch cutoff, or another history-kernel construction is inserted only at the equation-of-motion level, then the same expression is a diagnostic to monitor, not a proved Noether charge. Exact conservation is established only when the same symmetry-preserving action or independently derived causal-wake update supplies both the acceleration contribution and the energy row, and when the energy residual in this section vanishes under refinement. The formal construction routes, crosswalk residual, and acceptance conditions for $E_{\text{wake}}$ are isolated in [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md).

The finite-$\eta$ pathology theorem target in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#finite-regulator-pathology-quarantine-theorem-target) requires an independently derived conserved charge and a lower bound on its nonkinetic part over the same admissible history class. Then the positive quadratic kinetic sum is bounded wherever the solution exists. Defining a compensating wake term by integrating the same negative kinetic power makes the total constant by construction; that arithmetic identity is not independent evidence against runaway. A missing lower bound or an unclosed boundary account leaves the no-runaway conclusion unproved.

For reaction or radiation events, energy can leave the source assembly as photon output, recoil, medium excitation, remnant excitation, wake-carried exchange, or handoff terms, but those are named outputs rather than hidden losses. The event-level version is the componentwise ledger closure in [Reaction Ledger](../../../../markdown/aaa/validation/reaction-ledger.md#residual-routing-event-ledger-contract).

#### Wake Escapement

This is a boundary-accounting idea, not a new energy reservoir. If a wake leaves the chosen local window before any retained receiver crosses it, the local work ledger cannot spend that wake internally. The accounting must therefore mark it as escaped flux, recoil, boundary exchange, or another declared handoff rather than hiding it inside the local assembly.

For a finite local window $W\subset\Sigma_T$, the **wake-escapement diagnostic set** is the set of emitted causal wake surfaces whose first retained boundary crossing occurs before any retained receiver intersection inside that window. More explicitly, if architrino $a$ emits at $T_t$, define the causal wake surface at later time $T$ by

$$
C_a(T;T_t)
=
\left\{
\mathbf Y\in\Sigma_T:
\left\|\mathbf Y-\mathbf X_a(T_t)\right\|
=
c_f(T-T_t)
\right\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f9ab8f3a26ebd83e)

The emitted causal wake surface belongs to the escapement set $\mathcal{E}_{\mathrm{esc}}(W)$ when it has a first retained boundary crossing
$$
C_a(T_{\partial W};T_t)\cap\partial W\ne\varnothing
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cf92985fd69d74d1)

and there is no retained receiver hit before that crossing:
$$
\nexists\, b,T_r
\quad
\text{with}
\quad
T_t<T_r<T_{\partial W},
\quad
\mathbf X_b(T_r)\in W,
\quad
\mathbf X_b(T_r)\in C_a(T_r;T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-012f94e1f66b159d)

This surface-level set is an earliest-crossing diagnostic, not a measure of the escaped fraction of a wake. When only some surface sectors cross $\partial W$, or when retained receivers intersect other sectors, quantitative escapement is the surface-resolved boundary flux through $\partial W$, with a declared solid-angle or surface partition when needed. A receiver intersection records local work; it does not imply depletion or absorption of the remaining causal wake surface unless that mechanism is separately derived from the action.

Wake escapement is therefore a finite-window boundary classification, not a new substance in the Euclidean void. It names the portion of causal-wake history that cannot be balanced by local receiver work because no local receiver intercepted it. In a contracting binary, the persistent positive tangential drive identified in [Binary Dynamics](../../../../markdown/aaa/dynamics/binary-dynamics.md#tangential-drive-and-wake-escapement) should be read against this boundary ledger: particle kinetic gain, local interaction-energy change, recoil, and escaped wake flux are parts of one balance law.

For a finite spatial window $W\subset\Sigma_T$, the conservation target is a balance law. The proposed energy, momentum, and angular-momentum accounts are finite-window history functionals; particle transport, interaction and wake fluxes, and any unresolved residual must all be included. Write
$$
E_W(T)
=
\sum_{a:\mathbf X_a(T)\in W}K_a(T)
+
U_{\mathrm{int},W}(T)
+
E_{\mathrm{wake},W}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-caaead4cfb7cf0ad)

where the terms include only the kinetic, interaction, and wake-history content retained by the declared window record. The finite-window energy balance should take the residual form
$$
\frac{dE_W}{dT}
+
\int_{\partial W}\mathbf{J}_E\cdot\hat{\mathbf{n}}\,dA
=
P_{\mathrm{ext},W}
+
\mathcal{R}_E(\eta,\Delta T,W)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-06b99ef1ba25294f)

Here $\mathbf J_E$ is the total boundary energy flux: mechanical transport by crossing particles or assemblies, interaction transport, and causal-wake transport, partitioned without overlap. $P_{\mathrm{ext},W}$ is external work by controls outside the retained system; $\mathcal R_E$ is the residual after physical transport and external work have been included. For example, a particle leaving $W$ with kinetic proxy $K_a$ removes $K_a$ from the particle sum even without local work. Its outward mechanical flux must record that amount; timestep refinement cannot erase it. In distribution form its kinetic density is $K_a\delta(\mathbf X-\mathbf X_a)$ and its transport flux is $K_a\mathbf V_a\delta(\mathbf X-\mathbf X_a)$. These are bookkeeping distributions, not new substances. A finite-window conservation claim requires $\mathcal R_E\to0$ under the same independently derived action or wake account.

A receiver-gradient kernel identity does not by itself define a wake-energy boundary flux. Any proposed boundary contribution must be derived from the same accepted action or causal-wake update as the motion law, and its finite-window leakage must vanish or appear explicitly in $\mathbf J_E$. Otherwise it remains a diagnostic partition rather than exact energy conservation.

The analogous momentum and angular-momentum closures must also remain tied to the same window and boundary data. The finite-window momentum functional $P_W^i$ contains the mechanical momentum retained in $W$ plus the retained wake-history momentum record:
$$
\frac{dP_W^i}{dT}
+
\int_{\partial W}\Pi^{ij}\hat{n}_j\,dA
=
F_{\mathrm{ext},W}^i
+
\mathcal{R}_P^i(\eta,\Delta T,W)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-304b6c99102112b3)

For a declared origin $\mathbf X_0$, the corresponding angular-momentum history functional has the schematic form
$$
\mathbf{L}_W(T)
=
\sum_{a:\mathbf X_a(T)\in W}
\big(\mathbf X_a(T)-\mathbf X_0\big)\times\mathbf p_a(T)
+
\mathbf{L}_{\mathrm{wake},W}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b1002c4d8bd76364)

where $\mathbf p_a$ is the declared mechanical momentum proxy for the chosen kinetic bookkeeping. Its finite-window balance target is
$$
\frac{dL_W^i}{dT}
+
\int_{\partial W}\Lambda^{ij}\hat{n}_j\,dA
=
\tau_{\mathrm{ext},W}^i
+
\mathcal{R}_L^i(\eta,\Delta T,W)
$$

[View →](../../../../../equation-mapping.html#noether-conservation)

Here $\Pi^{ij}$ and $\Lambda^{ij}$ are finite-window flux diagnostics for retained causal wakes and assembly crossings, not new substrate fields. $\tau_{\mathrm{ext},W}^i$ is the external torque about the same origin $\mathbf X_0$. If the energy, momentum, and angular-momentum residuals can be made small only by changing the window measure, boundary wake record, or regularization separately for each observable, the calculation has fitted separate summaries rather than demonstrated one causal-history conservation law.

Cosmological inventory comparisons add one more finite-window caution. A gravitational binding contribution is negative relative to dispersed matter in the declared window, but the sign is meaningful only after the boundary and coarse-graining are fixed. In this chapter, $G_{\mathrm{eff}}$ in the binding line is a provisional external comparison input until the mass map and Noether sea response tensor independently derive it. For a component inventory over $W$,
$$
E_{\mathrm{bind},W}^{\mathrm{grav}}
=
-\frac{1}{2}
\int_W\!\int_W
\frac{G_{\mathrm{eff}}(\theta;x_{\mathrm{eff}}^i,y_{\mathrm{eff}}^i)\,
\rho_{\mathrm{eff}}(x_{\mathrm{eff}}^i)\rho_{\mathrm{eff}}(y_{\mathrm{eff}}^i)}
{\|\mathbf x_{\mathrm{eff}}-\mathbf y_{\mathrm{eff}}\|}
\,dV_{x_{\mathrm{eff}}}\,dV_{y_{\mathrm{eff}}}
+
\mathcal{B}_{\partial W}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b85e0d24b6eb535b)

Here $\theta$ labels the declared sea state, $\rho_{\mathrm{eff}}$ is observer-level mass density for this gravitational comparison, and $\mathbf x_{\mathrm{eff}},\mathbf y_{\mathrm{eff}}$ are its effective spatial coordinates. None is a primitive architrino mass density. $\mathcal B_{\partial W}$ records boundary and embedding terms. Neither this comparison nor an inertial response measurement derives gravitational mass or its equality with inertial mass. The corresponding inventory residual is
$$
\mathcal{R}_{\mathrm{grav\,bind},W}
=
\frac{
\left|
E_{\mathrm{bind},W}^{\mathrm{grav}}
-
E_{\mathrm{bind},W}^{\mathrm{obs}}
\right|
}{\epsilon_{\mathrm{bind}}}
+
\frac{|\mathcal{B}_{\partial W}|}{\epsilon_{\partial W}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6855e08f0b925e8f)

With positive comparison tolerances $\epsilon_{\mathrm{bind}}$ and $\epsilon_{\partial W}$, the preceding residual compares binding and boundary energies in their own units. The independently derived coupling is then compared with the coupling used in that inventory through
$$
\mathcal{R}_{G\text{-consist},W}
=
\frac{
\left|
G_{\mathrm{eff}}^{\mathrm{bind}}
-
G_{\mathrm{eff}}^{(\zeta,\mathcal{M})}
\right|
}{
\left|G_{\mathrm{eff}}^{(\zeta,\mathcal{M})}\right|
+
\varepsilon_G
}
\le
\epsilon_G
$$

[View →](../../../../../equation-mapping.html#corpus-equation-de6b1951adaebcc7)

where $G_{\mathrm{eff}}^{\mathrm{bind}}$ is the value used in the inventory comparison and $G_{\mathrm{eff}}^{(\zeta,\mathcal{M})}$ is the value derived from shielding, exposed response, and the Noether sea response tensor. Until $\mathcal{R}_{G\text{-consist},W}$ is reported on the same window, the cosmological binding line is comparison bookkeeping only, not a derived inventory contribution. This keeps gravitational binding from being used as an adjustable bookkeeping sign that can repair the cosmic energy inventory without specifying the same window, boundary wake history, and effective $G_{\mathrm{eff}}$ used by the rest of the cosmology branch. The stronger same-record requirement is that $G_{\mathrm{eff}}^{(\zeta,\mathcal{M})}$, the response-speed tensor that supplies $c_{\text{eff}}$, and the ruler/metric response consumed by the effective geometry chapter all be read from one Noether sea response record. If those quantities require separate sea records or separately tuned response tensors, the gravity, clock, and ruler sectors have been fitted independently rather than derived from one exposed-energy and medium-response ledger.

**Theorem target (center of response).** The standard center-of-mass theorem depends on equal-time internal force cancellation. In delayed causal dynamics that cancellation is not available as a particle-only statement on $\Sigma_T$: the reciprocal hit generally belongs to a different emission time, a different causal-root branch, or a boundary wake record not retained by the finite window. For a moving assembly window $W_A(T)$, interpret $\Pi^{ij}$ below as flux relative to its boundary. If $g_P^i$ is the retained momentum density and $v_{\partial W}^j$ the boundary velocity, this flux is $\Pi_{\mathrm{lab}}^{ij}-g_P^i v_{\partial W}^j$. Energy and angular momentum require the analogous transport correction. With this convention, the replacement target is to prove that there is a response center $\mathbf X_{\mathrm{resp}}(T)$ and an assembly response tensor $M_A^{ij}$ such that the finite-window momentum balance reduces, over resolved windows, to
$$
\frac{d}{dT}\left(M_A^{ij}\frac{dX_{\mathrm{resp},j}}{dT}\right)
=
F_{\mathrm{ext},W_A}^i
-
\int_{\partial W_A}\Pi^{ij}\hat{n}_j\,dA
+
\mathcal{R}_{\mathrm{resp}}^i(\eta,\Delta T,W_A)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-460fea5f9bf52b7e)

Here spatial indices $i,j\in\{1,2,3\}$ are summed when repeated, and $M_A^{ij}$ is a candidate assembly response tensor, not a set of constituent masses. The pair $(\mathbf{X}_{\mathrm{resp}},M_A^{ij})$ is not free to be chosen after the balance is fitted. The response center must be pinned independently by the exposed internal-energy ledger,
$$
X_{\mathrm{resp}}^i(T)
\equiv
\frac{
\displaystyle\int_{W_A(T)}
X^i\,
\zeta_{\mathrm{loc}}(\mathbf X,T)\,
e_{\text{internal}}(\mathbf X,T)\,dV
}{
\displaystyle\int_{W_A(T)}
\zeta_{\mathrm{loc}}(\mathbf X,T)\,
e_{\text{internal}}(\mathbf X,T)\,dV
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1ace26de4419922b)

Here $e_{\mathrm{internal}}$ is the assigned internal-energy density and $\zeta_{\mathrm{loc}}$ its local exposure weight. The definition applies whenever the denominator is positive and the window contains the exposed assembly record on the absolute-time slice $\Sigma_T$. The tensor $M_A^{ij}$ must then reduce to the independently extracted response tensor $\mathsf{I}_A^{ij}$ on the same branch chart. Only when these independently defined objects satisfy the balance with $\mathcal{R}_{\mathrm{resp}}^i\to0$ does it reduce to the familiar center-of-mass form. A non-vanishing irreducible residual means the exposed-energy center is not the inertial response center for that branch, rather than a license to redefine the center. Until that theorem is closed, a center-of-mass trajectory is an effective readout of the assembly response, not a substrate-level proof that internal delayed acceleration contributions cancel instantaneously. Equivalently, $\mathbf{X}_{\mathrm{resp}}$ and the inertial-response center are two different response summaries of the same retained assembly record: one weights exposed internal energy, while the other is inferred from momentum response. Their coincidence is a theorem target, not a definition. One possible obstruction is the finite-window wake-momentum flux across $\partial W_A$; if that boundary record has a secular or nonrecurrent component, the two centers can differ even when the equal-time particle picture looks nearly balanced. A comparison with a Hamiltonian reduction also needs control of the retained momentum carried through the history boundary; recurrence of an equal-time particle picture alone does not supply that control.

Particle-only recoil is therefore not anomalous merely because mechanical momentum changes. The anomalous-recoil row is the already defined irreducible $\mathcal R_{\mathrm{resp}}^i$ after the independently defined response center, external contribution, and boundary wake-momentum flux have been fixed on the same window. A nonzero mechanical recoil balanced by that ledger is ordinary delayed exchange, not isolated self-acceleration.

In practice, finite systems or simulation domains should monitor $E_W(T)$, $P_W^i(T)$, and $L_W^i(T)$ together with their boundary fluxes and residuals. $E_{\text{total}}(T)$ is the isolated-system limit when the declared window contains the full wake-history record and the boundary terms vanish.

---

### Entropy, Free Energy, and Coarse Residuals

Entropy and free-energy language belongs to coarse-grained records, not to empty Euclidean void. It is useful when a simulation or continuum reduction groups many microhistories into the same retained macrostate. For a declared coarse map $\mathcal Q:S(T)\mapsto z$ with cell probabilities $p_\alpha$ over the retained histories, the entropy diagnostic is
$$
S_{\mathcal Q}
=
-k_B\sum_{\alpha}p_\alpha\log p_\alpha
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c0ed442a8c9df90d)

When a temperature-like channel $T_{\mathcal Q}$ is declared by the same record, the Helmholtz-style free-energy diagnostic is
$$
F_{\mathcal Q}
=
E_{\mathcal Q}
-
T_{\mathcal Q}S_{\mathcal Q}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fa5054ee6924be6c)

Here $k_B$ is the observer-level entropy-unit conversion, and $E_{\mathcal Q}$ is the energy assigned by the same coarse map. These definitions supply diagnostics; they do not by themselves prove a relaxation law or make this free energy an available-work bound. Such interpretations require an effective thermodynamic reduction with a specified environment.

The distinction matters because energy conservation does not by itself measure work availability. Two records with the same total energy can have different free-energy diagnostics when one retains a concentrated heat, chemical, photon-channel, or potential-gradient channel and the other has dispersed the same energy into unresolved thermal, boundary, or wake-history records. A finite-window calculation must therefore close the energy ledger and the entropy ledger on the same retained record before claiming that energy remained useful, became waste heat, or crossed the boundary as low-grade radiation.

For an isolated spatial window $W$ observed over $[T_a,T_b]$, suppose $T_{\mathcal Q}(T')>0$ and a separately characterized production channel has $\mathcal D_{\mathcal Q}(T')\ge0$. Here $\Delta_W S_{\mathcal Q}=S_{\mathcal Q,W}(T_b)-S_{\mathcal Q,W}(T_a)$. Positive denominator floors $\varepsilon_T$ and $\varepsilon$ have temperature and entropy units respectively. A coarse thermodynamic diagnostic is
$$
\mathcal R_{S,W}
=
\frac{
\left[
-
\Delta_W S_{\mathcal Q}
+
\int_{T_a}^{T_b}
\frac{
\mathcal D_{\mathcal Q}
}{
T_{\mathcal Q}+\varepsilon_T
}
dT'
\right]_+
}{
|\Delta_W S_{\mathcal Q}|
+
\int_{T_a}^{T_b}
\left|
\frac{\mathcal D_{\mathcal Q}}{T_{\mathcal Q}+\varepsilon_T}
\right|dT'
+\varepsilon
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-11c8271067035366)

Here $[x]_+=\max(x,0)$. $\mathcal D_{\mathcal Q}$ denotes nonnegative conversion into unresolved degrees of freedom within the window, not signed energy or entropy transport through its boundary. Zero residual implies $\Delta_W S_{\mathcal Q}\ge\int_{T_a}^{T_b}\mathcal D_{\mathcal Q}/(T_{\mathcal Q}+\varepsilon_T)\,dT'\ge0$ under these assumptions. If the window exchanges entropy, include that signed boundary transfer separately before testing production. This is a declared coarse diagnostic, not a derived microscopic thermodynamic law; a signed negative production input would invalidate its nondecrease interpretation.

For the consolidated mapping from legacy entropy formulas into $\mathbb{A}\mathbb{A}\mathbb{A}$ record projections, see [Entropy](../../../../markdown/aaa/dynamics/entropy.md).

In near-equilibrium comparison runs, response and fluctuation must also come from one record. The fluctuation-dissipation map may be invoked only after that same retained record supplies an admissible temperature channel. Concretely, the record $\theta_W$ that supplies $\chi_{AB}''$ and $S_{AB}^{\mathrm{meas}}$ must pass $\mathcal R_{S,W}$ and must yield consistent temperatures from at least two independent observable pairs:
$$
\mathcal{R}_{T,W}
=
\frac{
\left|
T_{\mathcal Q}^{(AB)}
-
T_{\mathcal Q}^{(A'B')}
\right|
}{
\left|T_{\mathcal Q}^{(AB)}\right|
+
\left|T_{\mathcal Q}^{(A'B')}\right|
+
\varepsilon_T
}
\le
\epsilon_T
$$

[View →](../../../../../equation-mapping.html#corpus-equation-866c9c36d6549fc3)

If this sea-temperature admissibility check fails, the record may report the dissipative response $\chi_{AB}''$ alone, but it may not use an equilibrium fluctuation-dissipation map as closure evidence. If an observable $O_A$ has response kernel $\chi_{AB}(\omega)$ to a controlled source coupled to $O_B$, the causal-response check is that the dissipative part and the equilibrium fluctuation spectrum $S_{AB}(\omega)$ obey a declared classical or quantum fluctuation-dissipation row. A dimensionless record residual can be written as
$$
\mathcal R_{\mathrm{FD}}(A,B)
=
\frac{
\left\|
S_{AB}^{\mathrm{meas}}(\omega)
-
\mathcal F_T\!\left(\chi_{AB}''(\omega)\right)
\right\|_{\omega}
}{
\left\|S_{AB}^{\mathrm{meas}}(\omega)\right\|_{\omega}
+
\left\|\mathcal F_T\!\left(\chi_{AB}''(\omega)\right)\right\|_{\omega}
+\varepsilon
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0d9aa2aa4280bef2)

Here $\mathcal F_T$ is the record's chosen fluctuation-dissipation map, and $\chi_{AB}''$ is the imaginary, dissipative response. A passing value supports the declared comparison on its tested domain. Failure rejects that comparison; it does not by itself identify separate fitting as the cause.

---

### Noether Sea, Effective Spacetime, and Energy Storage

At the fundamental level, the Euclidean void is an empty container. **Effective spacetime** is the observer-level summary of a **sea of high-energy Noether braid assemblies**. The following size and energy statements are hypotheses awaiting a certified Noether braid and scale map:

- These Noether braids are extremely small compared to ordinary particles (electrons, protons, etc.).
- Each Noether braid is itself a tightly bound architrino assembly with very high internal kinetic and potential energy; coincident-midpoint orthogonal-axis braid is the best-developed orthogonal-axis three-binary member, not the definition of the sea.
- As a sea, they form a **dense population of coupled assemblies** occupying the Euclidean void. In this hypothesis, the population carries assembly density and internal stress. Its constitutive response is the proposed source of effective permittivity, permeability, and inertial response. Recovering these quantities from the population would provide a common account of:
  - Emergent inertia and mass,
  - Effective causal-cone behavior and Lorentz-like behavior,
  - Effective gravitational coupling (emergent geometry at large scales).

Energy in this picture is distributed across:

1. **Unbound Architrinos** (their abundance requires a population model),
2. **Standard Model assemblies** (electrons, nucleons, etc.),
3. The **Noether sea** and, in bridge prose, the spacetime medium.

---

### Assemblies: Internal vs Apparent Energy

For composite systems such as Standard Model particles, nuclei, and other bound states formed from architrinos and embedded in the Noether sea, distinguish:

- **Total internal energy**: energy retained by the assembly and by its immediate Noether braid environment,
- **Apparent energy**: what leaks out as a long-range wake signature and governs how the assembly interacts with the outside world.

#### Internal Energy of an Assembly

For an assembly $A$ (e.g., Noether braid or higher structure), let $i\in A$ run over its constituent architrinos. Then:

$$E_{\text{internal}}(A) = \sum_{i\in A} E_{k,i} + \frac{1}{2} \sum_{\substack{i,j\in A \\ i\neq j}} U_{ij} + E_{\text{history},A} + E_{\text{coupling to sea}}(A),$$

[View →](../../../../../equation-mapping.html#corpus-equation-a355acf2081a9004)

where:

- $E_{k,i}$ is the kinetic energy of architrino $i$,
- $U_{ij}=U_{ji}$ is a deliberately symmetric allocation of pair interaction energy: each unordered pair is assigned one value, so the factor $1/2$ counts it once. It is not the unsymmetrized receiver potential $U_i$ evaluated twice,
- $E_{\text{history},A}$ retains admitted internal self-history and other internal wake content not allocated to those pair entries,
- $E_{\text{coupling to sea}}$ accounts for how the assembly deforms and polarizes the surrounding Noether sea, that is, the local Noether sea environment (or in bridge prose, the local spacetime medium).

This partition is a candidate until an independent action or wake-energy construction assigns all pair, self, internal-history, and sea-coupling entries with no overlap. A vanishing history remainder is an additional reduction to prove, not a consequence of the pair notation.

**Hypothesis.** The internal energy can be much larger than the externally exposed energy. Any comparison to the Planck scale or a higher scale remains a benchmark-level possibility until a certified branch fixes the assembly energy map.

#### Apparent Energy and Shielding

The surrounding Noether sea, and the arrangement of positive- and negative-polarity architrinos inside an assembly, can **shield** internal energy from the external world through:

- **Polarity cancellation**: positive- and negative-polarity architrinos within the assembly (and in surrounding Noether braids) emit wakes that interfere destructively at larger distances.
- **Phase-structured far-field cancellation**: the geometry of internal orbits and Noether braid polarization patterns generates cancellation of most multipoles at scales $r \gg$ assembly size.
- **Indexed support shielding**: in candidate multi-tier fermion braid scaffolds, source-record support indices can partially screen other rows from the surrounding sea. Generation shifts are hypothesized to reflect loss of declared support rows, not a fixed outer-to-inner identity or only a loss of constituent count.

At the reference-attractor level, define the **shielding (leakage) factor** as the leading isotropic projection of a larger far-field wake ledger:

$$
\zeta(A_0)
\equiv
\frac{\|\Pi_0\mathcal{L}_{\text{wake}}(A_0)\|}
{\|\mathcal{L}_{\text{naive}}(A_0)\|},
\qquad
\mathcal{L}_{\text{aniso}}(A_0)
\equiv
\mathcal{L}_{\text{wake}}(A_0)-\Pi_0\mathcal{L}_{\text{wake}}(A_0)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5da0199a4b2c37b1)

Evaluate both ledgers on the same far-field sampling window and in the same angular/radial basis. $\Pi_0$ extracts the isotropic component, and the remainder $\mathcal L_{\mathrm{aniso}}$ retains direction dependence. Define the positive reference norm $\|\mathcal L_{\mathrm{naive}}\|$ as the sum of the norms of the individual unshielded constituent contributions in that basis; do not use their signed sum, which can vanish for a neutral assembly. If this reference is zero, $\zeta$ is undefined. The operational fit uses canonical acceleration amplitude and its leading $1/r^2$ coefficient. A valid scalar-potential fit instead begins with a $1/r$ coefficient and must be differentiated with the same normalization to compare acceleration. Higher multipoles require their own radial power and angular basis. A strongly shielded neutral braid is guessed to have $\zeta\ll1$; scalar interpretation additionally requires small anisotropic leakage:
$$
\frac{\|\mathcal{L}_{\text{aniso}}(A_0)\|}
{\|\mathcal{L}_{\text{naive}}(A_0)\|}
\le
\epsilon_{\text{aniso}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f4acab4b99976a5d)

with $\epsilon_{\text{aniso}}$ declared before the branch is accepted as a scalar mass-facing result.

The candidate scalar apparent-energy proxy for long-range assembly response is

$$E_{\text{apparent}}(A) \sim \zeta(A)\,E_{\text{internal}}(A),$$

[View →](../../../../../equation-mapping.html#corpus-equation-70c7b08600f11ed4)

This is a guessed proportionality, not a substrate identity. Its coefficient must be derived from the Noether sea response and then tested against observer-level mass-energy measurements; matching to $mc^2$ alone would fit the target rather than derive the mechanism.

> Claim grade: guessed. Falsifier: a certified assembly whose independently measured long-range response is not proportional to its exposed-energy channel, or whose fitted coefficient varies irreducibly across the declared universal branch family, would reject the scalar proxy.

The exposed energy cannot be counted twice as both the direct probe readout and the sea-retuning source. On a declared comparison window, split the exposed ledger into a probe channel and a sea-coupled channel:
$$
\zeta(A)E_{\text{internal}}(A)
=
E_{\text{probe}}(A)
+
E_{\text{sea-coupled}}(A)
+
E_{\text{unresolved}}(A),
\qquad
E_{\text{probe}}(A)+E_{\text{sea-coupled}}(A)
\le
\zeta(A)E_{\text{internal}}(A)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8b37e9a042bf7aac)

with partition residual
$$
\mathcal R_{\text{part}}(A)
=
\frac{
\left|
\zeta(A)E_{\text{internal}}(A)
-
E_{\text{probe}}(A)
-
E_{\text{sea-coupled}}(A)
-
E_{\text{unresolved}}(A)
\right|
}{
\left|\zeta(A)E_{\text{internal}}(A)\right|
+
\varepsilon_{\text{part}}
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-96170d01e45cbeac)

In the proposed mass map, $E_{\mathrm{probe}}$ supplies the inertial-probe channel and $E_{\mathrm{sea-coupled}}$ supplies the source that changes the sea state. The same assigned energy cannot appear in both disjoint channels. The unresolved entry must be nonnegative for the displayed inequality and must be characterized independently if the residual is to test anything beyond subtraction. Setting it equal to whatever closes the sum makes $\mathcal R_{\mathrm{part}}=0$ by definition. This partition is a modeling assumption to be tested on a derived energy account; it does not follow from the far-field amplitude ratio alone.

Define the probe-channel share
$$
\zeta_{\text{probe}}(A)
\equiv
\frac{E_{\text{probe}}(A)}{E_{\text{internal}}(A)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7ce39270e77ce478)

when $E_{\text{internal}}(A)>0$. The raw far-field scalar $\zeta(A)$ names the total exposed ledger before the probe, sea-coupled, and unresolved split. The probe-channel scalar $\zeta_{\text{probe}}(A)$ names only the trace part consumed by the inertial probe formulas below.

---

### Emergent Inertia (Mass) from Shielded Energy

Inertia is an observer-level response property rather than primitive architrino mass. The specific claim that it is determined by an assembly's closed internal causal-history ledger, shielding factor, and Noether sea coupling is the mass-map target developed below, not an established consequence of the Master Equation.

#### Operational Definition of Inertial Mass

The quantities used in this section have different meanings:

| Quantity | Meaning and current status |
| --- | --- |
| $\mu_{\mathrm{arch}}$, $\mu_K$, $a$ | Kinetic-bookkeeping coefficients; none is physical architrino mass |
| $m_{\mathrm{inertial}}(A)$ | Effective assembly inertial mass defined by a calibrated response experiment; its prediction from primitives remains open |
| $\mathsf I_A^{ab}$ | Candidate direction-dependent inertial-response tensor |
| $m_{\mathrm{tr}}(A)$ | One third of that tensor's spatial trace; identification with measured scalar mass requires the stated scalar-response regime |
| $M_0(A)$ | Effective assembly rest-mass parameter in the later energy–momentum recovery target |
| $m_{\mathrm{eff}}$ | Inertial coefficient of the appendix's comparison reduction; no primitive binary mass is implied |

For an assembly $A$ in a regime already shown to have isotropic, linear, collinear response, define its scalar inertial mass $m_{\text{inertial}}(A)$ operationally by the following procedure:

- Apply a small externally characterized perturbation with a net assembly-level force $\mathbf F_{\mathrm{ext}}$ calibrated independently of the unknown response coefficient. A distant wake source can realize this experiment only after its effective coupling has been established,
- Measure the resulting acceleration of the response center; in regimes where the effective center-of-mass readout has been justified, denote this acceleration by $\mathbf A_{\text{cm}}$,
- Define:

$$m_{\text{inertial}}(A) \equiv \frac{\|\mathbf F_{\text{ext}}\|}{\|\mathbf A_{\text{cm}}\|}.$$

[View →](../../../../../equation-mapping.html#corpus-equation-c454de0e25062cfd)

The ratio is an operational definition for a nonzero response in that regime. Defining $\mathbf F_{\mathrm{ext}}$ using the unknown mass would make the inference circular. No primitive $\mathbf F=m\mathbf A$ law is used to obtain the architrino trajectories.

The scalar mass-map hypothesis is that the external wake couples mainly to the probe-facing exposed energy rather than to the full internal circulation:

$$m_{\text{inertial}}(A) \approx \alpha_{\mathrm{m}}\,\frac{E_{\text{probe}}(A)}{c_{\text{eff}}^2}.$$

[View →](../../../../../equation-mapping.html#corpus-equation-9785ed6d237481f0)

The tensor ansatz retains direction dependence. Spatial indices $a,b,c\in\{1,2,3\}$ in this section are coordinate components, not binary labels; repeated indices are summed. $h_{ab}$ is the Euclidean spatial metric and $h^{ab}$ its inverse, equal to the identity matrix in orthonormal Cartesian coordinates. They raise and lower indices and define the tensor norms. $\alpha_{\mathrm m}$ is a proposed universal normalization, not a species-specific fit. In the formulas below, $\mathcal{Z}_A^{ab}$ is the probe-channel exposure tensor after the exposed-energy partition has been declared; the sea-coupled channel enters through $S_{\mathrm{mat}\to\mathrm{sea}}^{(\ell)}$ and the resulting Noether sea response, not as a second direct inertial source. For a small group velocity (center-of-mass convention) $V_{\text{cm},b}$ through a declared Noether sea response record,
$$
p_{\text{int}}^{a}
\approx
\alpha_{\mathrm{m}}\,\zeta_{\text{probe}}(A)E_{\text{internal}}(A)\,
\mathcal{M}_{\text{sea}}^{ab}\,
V_{\text{cm},b}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1ca96579d18d148e)

with homogeneous isotropic limit
$$
\mathcal{M}_{\text{sea}}^{ab}\to \frac{h^{ab}}{c_{\text{eff}}^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-689a5b7976efc5d1)

A more complete first-order handoff keeps the scalar and trace-free exposure pieces visible. Write

$$
\mathcal{Z}_{A}^{ab}
=
\zeta_{\text{probe}}(A)h^{ab}
+
\mathcal{Z}_{\mathrm{tf}}^{ab}(A),
\qquad
h_{ab}\mathcal{Z}_{\mathrm{tf}}^{ab}(A)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1c295864d52fdb22)

and split the local Noether sea response as

$$
\mathcal{M}_{\text{sea}}^{ab}
=
\frac{1}{c_{\text{eff},0}^{2}}
\left[
(1+\delta\mathcal{M}_{0})h^{ab}
+
\delta\mathcal{M}_{\mathrm{tf}}^{ab}
\right]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a14b67d3000d9772)

The proposed exposed inertial-response tensor is

$$
\mathsf{I}_{A}^{ab}
=
\frac{\alpha_{\mathrm{m}}E_{\text{internal}}(A)}{2}
\left(
\mathcal{Z}_{A}^{a}{}_{c}\mathcal{M}_{\text{sea}}^{cb}
+
\mathcal{Z}_{A}^{b}{}_{c}\mathcal{M}_{\text{sea}}^{ca}
\right),
\qquad
p_{\text{int}}^{a}
\approx
\mathsf{I}_{A}^{ab}V_{\text{cm},b}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1b42a7c80ad55be1)

Its rotational scalar trace is

$$
m_{\mathrm{tr}}(A)
\equiv
\frac{1}{3}h_{ab}\mathsf{I}_{A}^{ab}
=
\alpha_{\mathrm{m}}
\frac{E_{\text{internal}}(A)}{c_{\text{eff},0}^{2}}
\left[
\zeta_{\text{probe}}(A)(1+\delta\mathcal{M}_{0})
+
\frac{1}{3}\mathcal{Z}_{\mathrm{tf},ab}(A)\delta\mathcal{M}_{\mathrm{tf}}^{ab}
\right]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bc9d01090363429b)

Only in the homogeneous isotropic limit does the scalar mass formula above follow. The trace formula gives a stricter diagnostic: pure exposure anisotropy does not shift scalar mass in an isotropic medium, and pure trace-free medium response does not shift scalar mass for scalar exposure. A scalar mass shift from anisotropy appears only through the contraction $\mathcal{Z}_{\mathrm{tf},ab}\delta\mathcal{M}_{\mathrm{tf}}^{ab}$; otherwise the residue remains directional inertia in $\mathsf{I}_{A}^{ab}$. Here $E_{\text{internal}}$ names the internal-energy candidate, while $\zeta_{\text{probe}}(A)$ names the probe-facing share of the external leakage that survives cancellation and Noether sea shielding. If the map is validated, it would explain a weak long-range inertial footprint without making the internal energy small. The trace-free exposure tensor is also a candidate carrier of orientation and framing leakage. Clock-orientation leakage, matter anisotropy, and scalar-mass anisotropy must therefore be compared as different contractions of the same branch-emitted trace-free exposure record against different probe or medium-response tensors. If $\mathcal{Z}_{\mathrm{tf}}^{ab}=0$ for an accepted branch in a homogeneous response record, these first-order trace-free terms vanish; that algebraic cancellation does not rule out higher-order leakage.

> Claim grade: guessed for the exposed-energy mass map and derived for the stated trace contractions within that ansatz. Falsifier: a certified assembly and Noether sea record that passes the scalar-response assumptions but yields an inertial tensor inconsistent with $\mathsf I_A^{ab}$ would reject the map. A nonzero first-order anisotropy when both declared trace-free inputs vanish would refute the displayed first-order expansion.

For positive $\alpha_{\mathrm m}E_{\mathrm{internal}}/c_{\mathrm{eff},0}^2$, positivity of the candidate scalar trace requires the exact signed condition
$$
\zeta_{\text{probe}}(A)(1+\delta\mathcal{M}_{0})
+
\frac{1}{3}
\mathcal{Z}_{\mathrm{tf},ab}(A)\delta\mathcal{M}_{\mathrm{tf}}^{ab}
\gt 0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fbad2ac2378276f1)

The contraction has a sign. If its sign is unknown, requiring the isotropic term to exceed its absolute value is a conservative sufficient guarantee, not a necessary condition. Failure of that stronger guarantee does not falsify the proposed map. For example, dimensionless diagonal exposure and sea tensors both equal to $\operatorname{diag}(2.8,0.1,0.1)$ give an isotropic term $1$, anisotropic trace correction $1.62$, and positive trace bracket $2.62$, despite failing $1>1.62$. This is an algebraic example within the ansatz, not a realized sea state or a small-anisotropy measurement. Positive trace alone also does not establish positive directional response: the latter requires $u_a\mathsf I_A^{ab}u_b>0$ for every nonzero spatial vector $u$. When $1+\delta\mathcal M_0>0$, Cauchy–Schwarz gives the sufficient scalar bound
$$
\zeta_{\text{probe}}(A)
>
\frac{
\left\|\mathcal{Z}_{\mathrm{tf}}(A)\right\|_h
\left\|\delta\mathcal{M}_{\mathrm{tf}}\right\|_h
}{
3(1+\delta\mathcal{M}_{0})
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0c71e78a30c3a8e3)

on the same comparison window. This norm bound gives a guarantee against either sign of the contraction. When it fails, evaluate the actual signed trace and directional response within the ansatz's admissible domain. Even a positive result is only internal consistency of the proposed inertial-response model, not a derivation of physical mass.

At the matter-to-medium interface, a Standard Model fermion assembly should therefore be treated as a localized source of exposed response, not as an unshielded transfer of all internal energy into the surrounding Noether sea. For a coarse cell $\Omega_\ell$, the source supplied by stable matter assemblies can be written schematically as

$$
S_{\mathrm{mat}\to\mathrm{sea}}^{(\ell)}(\mathbf X,T)
=
\sum_{A\subset\Omega_\ell}
W_\ell(\mathbf X-\mathbf X_A(T))\,
E_{\text{sea-coupled}}(A)
+
S_{\mathrm{aniso}}^{(\ell)}(\mathbf X,T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1191069627ac79ef)

where $W_\ell$ is the coarse-graining window, $\mathbf{X}_A$ is the assembly center, and $S_{\mathrm{aniso}}^{(\ell)}$ records exposed tensor, orientation, spin, or wake-history residue that cannot be collapsed into the scalar shielding factor. This source then perturbs the local Noether sea state through a constitutive response map,

$$
\delta\theta_{\mathrm{sea}}^{(\ell)}
=
\mathcal{C}_{\mathrm{mat}\to\mathrm{sea}}
\left(
S_{\mathrm{mat}\to\mathrm{sea}}^{(\ell)},
\lambda_A,\xi_A,\mathcal{H}_A,
\theta_{\mathrm{sea},0}^{(\ell)}
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-01e8e60015d53f14)

Here $\theta_{\mathrm{sea},0}^{(\ell)}$ is the unperturbed constitutive state, $\delta\theta_{\mathrm{sea}}^{(\ell)}$ its change, and $\mathcal C_{\mathrm{mat}\to\mathrm{sea}}$ the response map to be derived. The assembly arguments describe its retained geometry and history: $\lambda_A$ is the declared axis-alignment parameter, $\xi_A$ denotes the remaining specified shape and phase coordinates, and $\mathcal H_A$ is the retained assembly path history. A use of the map must specify these coordinates for its chosen assembly family. Its outputs include normalized braid density $n=\rho_{\mathrm{NS}}/\rho_{\mathrm{NS},0}$, the delay factor $\chi_{\mathrm{sea}}=c_f/c_{\mathrm{eff}}$, and cadence stretch $\Gamma_N=\Omega_{N0}/\Omega_N$, together with strain, orientation, and envelope scale. These definitions follow [Noether Sea](../../../../markdown/aaa/spacetime/noether-sea.md). A changed response state need not mean that each braid simply gains energy and expands; the map must resolve which cadence, strain, orientation, or scale variable changes.

This is the same shielding-based logic developed more directly in [Particle Masses](../../../../markdown/aaa/assemblies/particle-masses.md). The matching factor $\alpha_{\mathrm{m}}$ should be fixed only after a calibration-free reference attractor has supplied $E_{\text{internal}}$, raw $\zeta$, $E_{\text{probe}}$ or $\zeta_{\text{probe}}$, the exposed-energy partition, and the medium-response map; it should not be fitted separately to each particle species. Universality is a cross-species invariant, not a notation choice. For any certified assembly $A$, define the back-solved value
$$
\alpha_{\mathrm{m}}(A)
\equiv
\frac{
m_{\mathrm{tr}}(A)c_{\text{eff},0}^2
}{
E_{\text{internal}}(A)
\left[
\zeta_{\text{probe}}(A)(1+\delta\mathcal M_0)
+
\frac{1}{3}\mathcal Z_{\mathrm{tf},ab}(A)\delta\mathcal M_{\mathrm{tf}}^{ab}
\right]
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0b2bc9bc06a945d4)

on branches that pass the positivity criterion above. For this test, the numerator must use the trace of an independently measured inertial-response tensor. Substituting the ansatz's own predicted trace would recover the input $\alpha_{\mathrm m}$ identically and provide no evidence of universality. For any pair $A,A'$ in the mass-map test set, require
$$
\mathcal R_{\alpha}(A,A')
\equiv
\frac{
\left|\alpha_{\mathrm{m}}(A)-\alpha_{\mathrm{m}}(A')\right|
}{
\left|\alpha_{\mathrm{m}}(A)\right|
+
\left|\alpha_{\mathrm{m}}(A')\right|
}
\le
\epsilon_{\alpha}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0778c4b0460cae13)

with $\epsilon_{\alpha}$ declared before accepting universality. If this residual cannot be held small without per-species tuning, the universality claim fails and the parameter count must be raised explicitly. On a connected comparison family, this tests constancy of $\alpha_{\mathrm{m}}$ across the independently characterized assembly states. An irreducible jump in the back-solved $\alpha_{\mathrm{m}}$ across different assembly topological charge sectors would not be hidden inside the same symbol; it would mark either a disconnected mass-map family or a failed universality claim for the compared species.

Thermodynamic or entropic derivations of gravitational force are therefore comparison benchmarks for this chapter, not replacements for the mass mechanism. They may sharpen the observer-level equation-of-state target for gravity, but $m_{\text{inertial}}(A)$ is not closed until the same assembly ledger supplies its closed internal causal-history record, shielding extraction, Noether sea response tensor, and acceleration response.

The reference assembly $A_0$ must supply a stable retained trajectory, internal pair/self/history energy, far-field wake coefficients, and the probe/sea partition before this map yields a mass prediction. These quantities are outputs to derive, not observed masses inserted into the construction. A prescribed geometry that merely passes an acceleration screen remains a candidate; its actual stability, shielding, and sea response must still be established.

The multi-scale status of $A_0$ matters for this accounting. Fast internal corrections should not be removed until they are classified. Nonresonant motion on a measured fast binary may average out of the leading apparent-energy fit, but corrections that change self-hit counts, the branch Jacobian near $c_f$, or the leakage tensor can change $E_{\text{internal}}(A_0)$, $\zeta(A_0)$, or both. Apparent energy is therefore downstream of closure and stability, not an input used to force a convenient branch.

---

#### Noether Sea and Effective Relativistic Behavior

The Noether sea adds an additional layer:

- Moving assemblies must retune their internal causal ledger and reorganize local Noether sea coupling.
- The proposed mechanism is that the effective resistance to high group speed (using the center-of-mass convention, near the relevant internal Noether braid causal-wake propagation scale) increases steeply, producing an emergent saturation speed scale $c_{\text{eff}}$ at which assemblies effectively saturate. This presupposes stable sea-coupled assemblies, none of which has yet been derived. Its identification with the photon-channel speed is a separate closure.

Thus:

- At low group speeds (center-of-mass convention) $v_{\text{CM}}\ll c_{\text{eff}}$, the low-speed recovery target is $E_k \approx \frac{1}{2}m_{\text{inertial}} v_{\text{CM}}^2$ for assemblies.
- At high group speeds (center-of-mass convention) approaching $c_{\text{eff}}$, the high-speed recovery target for internal and Noether sea response is a relativistic-like $E_k \sim m_{\text{inertial}}c_{\text{eff}}^2(\gamma_{\text{eff}}-1)$, with $\gamma_{\text{eff}} = 1/\sqrt{1-v_{\text{CM}}^2/c_{\text{eff}}^2}$, as an **effective comparison law**.
- Near $c_{\text{eff}}$, axial architrino stripping and oblation are failure channels or branch-transition hypotheses to test, not assumed parts of the mass mechanism.

The displayed kinetic laws specify the response to recover. Deriving them requires independent energy and momentum accounts, controlled coefficient extraction, and agreement with the same clock, ruler, and signal channels. No such derivation follows from a steep response or a saturation speed alone. Ordinary dissipative drag remains a distinct effect; it cannot stand in for the reversible inertial mechanism. [Particle Masses](../../../../markdown/aaa/assemblies/particle-masses.md) develops the assembly-response construction.

---

### Effective Energy-Momentum Closure

For assembly center-of-mass motion in the Lorentz-suppressed regime, impose the relativistic mass-shell relation as an **effective closure test** (not a substrate postulate):

$$
E_{\text{CM}}^2 = p_{\text{CM}}^2 c_{\text{eff}}^2 + M_0^2 c_{\text{eff}}^4
$$

[View →](../../../../../equation-mapping.html#energy-momentum-rest-energy)

Here:
- $M_0$ is the effective assembly rest-mass parameter to be extracted at $v_{\text{CM}}=0$ in a locally homogeneous sea. Its identification with the independently measured inertial response is part of this recovery target, not a primitive definition.
- $E_{\text{CM}}$ and $p_{\text{CM}}$ are effective assembly energy and momentum to be obtained from independent trajectory-based accounts; the mass-shell equation must not be used to manufacture both inputs to its own test.
- $c_{\text{eff}}$ is the isotropic projection of the local Noether sea response-speed record. In weak-field homogeneous and neutral conditions that also pass the two-moment quietness condition above, $c_{\text{eff}}\to c_\infty$, with $c_\infty=c_0$ by observer calibration. The relation between $c_0$ and the primitive wake speed $c_f$ remains the declared hierarchy question in the [speed-role table](../../../../markdown/aaa/foundations/absolute-timespace.md#speed-convention); the active Bell route requires $c_f>c_0$ rather than silently identifying them.

More precisely, the response-speed tensor may be written schematically as
$$
\left(c_{\text{eff}}^2\right)^{ab}
=
c_0^2
\left[
(1+\delta c_0)h^{ab}
+
\delta c_{\mathrm{tf}}^{ab}
\right],
\qquad
c_{\text{eff}}^2
\equiv
\frac{1}{3}h_{ab}\left(c_{\text{eff}}^2\right)^{ab}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c633c02ee1ae0156)

The scalar mass-shell closure is admissible only when the anisotropic propagation correction is bounded,
$$
\left\|\delta c_{\mathrm{tf}}\right\|
\le
\epsilon_{c,\mathrm{tf}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-40ad4b4ea6bfb56c)

on the same comparison window. The scalar offset $\delta c_0\to0$ is not assumed by isotropy language alone; it must follow from the same homogeneous neutral summation and screening conditions that make the Noether sea macroscopically quiet.

The scalar mass shell alone does not connect momentum to measured group velocity. On its positive-energy branch, for constant local $c_{\mathrm{eff}}>0$ and $M_0>0$, an effective Hamiltonian or an independent response derivation must also supply $v_{\mathrm{CM}}=\partial E_{\mathrm{CM}}/\partial p_{\mathrm{CM}}=p_{\mathrm{CM}}c_{\mathrm{eff}}^2/E_{\mathrm{CM}}$. Then substitution gives the equivalent parameterization below for $|v_{\mathrm{CM}}|<c_{\mathrm{eff}}$. This is conditional algebra within the recovery model, not a substrate momentum law:
$$
E_{\text{CM}}=\gamma_{\text{eff}} M_0 c_{\text{eff}}^2,\qquad
p_{\text{CM}}=\gamma_{\text{eff}} M_0 v_{\text{CM}},\qquad
\gamma_{\text{eff}}=\frac{1}{\sqrt{1-v_{\text{CM}}^2/c_{\text{eff}}^2}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1efcb1026be589f8)

This parameterization must keep rest, motion, and null transport separate. Within this recovery model, $M_0c_{\mathrm{eff}}^2$ is the effective rest-energy readout to be matched to the exposed internal account, not automatically the full internal energy. $M_0$ is not a velocity-dependent rest mass. Motion changes the center-of-mass readout through $\gamma_{\text{eff}}$ and $p_{\text{CM}}$, while the massless photon-channel limit is a separate null closure,
$$
E_\gamma=c_\gamma\|\mathbf{p}_\gamma\|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c8abb51062ca1203)

after the effective photon channel and its speed record have been declared. Massless here refers to that observer-level null relation, not to assigning zero mass to individual architrinos. A calculation that uses the same scalar mass-shell formula to explain a massive assembly, a moving massive assembly, and a photon without naming these three records has collapsed distinct observer-level closures into one slogan.

Consistency requirement: if this closure fails in regimes where emergent Lorentz behavior is claimed, the mass-loading and medium-response model is incomplete.

Cross-links:
- [Proper-time closure test](../../../../markdown/aaa/spacetime/proper-time-and-time-dilation.md#effective-energy-momentum-closure-test)
- [SR mapping entry](../../../../markdown/aaa/philosophy-history/theory-mapping.md#special-relativity-sr)

---

### Energy and Self-Hit in the Noether Sea

In the **super-field-speed** regime ($\|\mathbf V_a\|>c_f$ somewhere along the relevant path-history interval), architrinos and assemblies can intersect their own past causal wake surfaces (self-hit). In the presence of the Noether sea:

- On the uniform-circular chart, each canonical self-hit contribution is radially outward and therefore cannot supply centripetal support. Whether the corresponding self-hit branches provide a lower radial boundary in a Noether braid or more complex assembly depends on the complete vector balance and continuation record; it is not implied by the circular sign alone.
- Under a candidate signed wake account, energy represented in an architrino's causal wake and local Noether sea response would be partially routed back through delayed self-interaction. The exchange between internal kinetic energy and wake/medium energy is candidate bookkeeping pending an accepted signed account on the same causal-root record.

If an accepted causal action with a proved delay-compatible Noether theorem supplies both the acceleration contributions and the signed energy accounts on one provenance-complete record, then global conservation would follow and self-hit would route energy along more complex paths (architrino → causal wake surface → local Noether sea → back to architrino/assembly) without net creation or loss. That action, theorem, account construction, pairwise provenance result, and boundary-flux closure remain open; until they close, self-hit routing is a candidate bookkeeping picture rather than an established conservation result.

---

### Mechanism in One Picture

Inside an assembly, large internal causal-history energy can circulate through many branch channels. Outside the assembly, distant probes couple only to the portion of that ledger that survives phase cancellation, shielding, and Noether sea response.

Architrinos, their causal histories, and their assemblies are the variables to which the energy bookkeeping is assigned. The Noether sea is proposed as a dense population of energetic Noether braid assemblies whose net long-range wake response becomes quiet when incoherent contributions cancel and shielded internal rows leak only weakly. Neither that cancellation nor the required stable Noether braid has yet been derived generally. In candidate indexed fermion source records, declared support rows may screen other rows from the ambient Noether sea. The mass and gravitational-response program must derive the residual exposure; no screening order follows from the persistent indices.

### Summary and Role in the Larger Theory

- **At the architrino level:**

  The Master Equation fixes acceleration but does not yet fix a unique kinetic scalar, momentum, or global potential. This chapter defines candidate energy accounts and the compatibility conditions they must satisfy. Exact global conservation remains a closure target for an accepted causal-action or causal-wake theory with proved same-record signed accounts and boundary closure. The substrate law is acceleration-first, and no physical mass property is assigned to architrinos. Potential availability is geometric rather than fuel-like: causal wakes are emitted as path-history structure, while work appears only when a receiver intersects active wake branches with nonzero radial power.

- **At the assembly level:**

  The mass-map hypothesis asks whether internal energy, shielding, and coupling to the Noether sea jointly generate:
  - Effective inertia (mass),
  - Shielded external wake signatures (tiny apparent energy compared to internal),
  - Generation dependence through which declared support rows remain active and how their shielding map changes,
  - An emergent speed scale $c_{\text{eff}}$ and relativistic-like behavior. The proposed quiet macroscopic limit requires both small mean response and controlled fluctuations after superposition and shielding; it has not been derived merely from incoherence. Phase-locked assemblies such as collinear breathers remain candidates for localized, non-canceling wake structure.

- **For spacetime and gravity:**

  The proposed sea of small, energetic Noether braids would form the Noether sea and, at coarse-grained level, the effective spacetime medium whose response is intended to yield an emergent metric. The closure program tests whether the shielding factors and internal energies of both sea assemblies and matter assemblies determine:
  - The effective Newton constant $G$,
  - The cosmological Noether sea energy density,
  - How strongly observer-level effective metric response is reconstructed from different kinds of energy.

  Density-driven oblation is a candidate contribution to the effective gravitational-coupling closure: as the Noether sea encounters denser matter, local Noether braids may scale down and oblate, creating a compliance gradient that must be mapped through the Noether sea response tensor before it can be read as part of $G$.

---

### Appendix A: Energy Zero and Bookkeeping

$\mathbb{A}\mathbb{A}\mathbb{A}$ permits a binding-energy convention that fixes the zero of a branch-local potential at the inner radial boundary of an accepted bound branch. This is a gauge choice: adding a constant to a valid potential does not change its gradient or the acceleration it represents. A certified inner boundary would provide a convenient reference, but it would not by itself prove that the configuration is a ground state, an energy minimum, or a stable maximum-curvature binary. The circular simple-root ledger supplies algebraic candidates, not an accepted inner turning point.

Cosmology inventory prose uses the same convention only after declaring the comparison window. Positive component entries such as matter, radiation, dark-sector bookkeeping, and thermal reservoirs are mass-equivalent or energy-density terms measured relative to that window, while gravitational binding is a negative finite-window contribution. Mixing a local branch convention with a cosmological inventory convention without naming the window and boundary term risks double counting the same retained wake-history energy.

#### Physical Setup and Why a New Zero is Needed

Suppose an accepted attractive branch has a minimum admitted radius $r_{\min}$ because its complete delayed ledger prevents continuation to smaller separation. Unlike the ideal Coulomb comparison, such a branch has a lower radial boundary. A radial boundary alone does not imply a lower bound on every energy account; that conclusion requires the branch-local kinetic, potential, and wake terms to be bounded on the same record.

The inner boundary may then be used as a convenient reference in place of infinite separation. Calling it a ground configuration requires a separate energy-minimization and stability result.

#### The Bookkeeping Convention

On a certified branch chart with a declared self-hit lower boundary $r_{\min}$, fix the potential gauge at that boundary. If an MCB branch is later certified, its lower boundary is one candidate realization of this reference. Without such a certified boundary, choose and name a conventional reference radius $r_{\mathrm{ref}}$ instead; that gauge supports comparisons within the declared ledger cell but carries no claim that $r_{\mathrm{ref}}$ is a physical minimum.

$$U(r_{\min}) \equiv 0.$$

[View →](../../../../../equation-mapping.html#corpus-equation-eb4839c3b5a6c05d)

In this gauge, $U(r)$ represents the candidate accumulated work required to move along the same certified branch from $r_{\min}$ to $r$. This interpretation is valid only where a branch-local scalar potential has been derived from the Master Equation. A fully separated limit carries $U_{\max}\equiv B_{\max}$ only if that limit exists and the corresponding integral converges.

When the active causal-root ledger changes, this gauge must be indexed by the branch ledger. For ledger cell $b$,
$$
U^{(b)}(r)
\equiv
B_{\max}^{(b)}-B^{(b)}(r),
\qquad
B_{\max}^{(b)}
=
B^{(b)}\!\left(r_{\min}^{(b)}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cd28152abf4b06a2)

so a separator crossing that changes the effective inner wall cannot be counted once as a gauge-origin jump and again as an independent $h$-like energy quantum. Let $H^{(b)}$ retain the history energy not represented by the local potential in cell $b$. A local change of potential zero cannot remove this history dependence. At a crossing radius $r_\ast$ between ledger cells $b$ and $b'$, the physical bookkeeping must satisfy
$$
\left[E_{\text{total}}\right]_{b\to b'}
=
K^{(b)}(r_\ast)+U^{(b)}(r_\ast)+H^{(b)}(r_\ast)
=
K^{(b')}(r_\ast)+U^{(b')}(r_\ast)+H^{(b')}(r_\ast)+\Delta_{\text{ledger}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-90adb8aeda556212)

Here $\Delta_{\mathrm{ledger}}$ compares the same complete accounts and includes any explicitly assigned transfer or change of energy origin. It is not a new energy quantum merely because a local potential zero changed. The later transaction example separately names the binary-3 energy increment, a signed wake exchange, and a compensating binary-2 adjustment; those entries cannot also be counted as an extra gauge-origin jump. On overlapping cells, changes of energy origin must compose consistently, with zero net gauge offset around a closed cycle. A physical history-dependent transfer is retained separately from that choice of origin.

#### Binding Energy and Total Energy

Let $B(r)$ denote the **binding energy** at radius $r$, with

$$B(r_{\min}) = B_{\max}.$$

[View →](../../../../../equation-mapping.html#corpus-equation-4de56cf4b153a741)

Define

$$U(r) = B_{\max} - B(r).$$

[View →](../../../../../equation-mapping.html#corpus-equation-176c8c556150fe31)

Let $H$ denote all remaining retained nonkinetic history content not included in $U$, evaluated along the declared reduced branch; writing $H(r)$ presupposes a single-valued branch parameterization. The total candidate account is

$$E_{\text{total}} = K(r) + U(r) + H(r).$$

[View →](../../../../../equation-mapping.html#corpus-equation-f91f6ff9a16feefa)

The additional inequality $U(r)\ge0$ holds only if $B(r_{\min})$ is proved to be the maximum binding value on the admitted branch. At the minimum radius, the gauge identity gives

$$E_{\text{total}} = K(r_{\min})+H(r_{\min}), \quad U(r_{\min}) = 0.$$

[View →](../../../../../equation-mapping.html#corpus-equation-82fb0af67261acf9)

The gauge sets only $U$ to zero. Reduction to $K+U$ requires proving that $H$ is constant and fixing its offset, or constructing a different effective potential that already contains its contribution without changing the derived motion. Neither follows from the reference radius. The equation does not imply that kinetic energy is maximal. At a radial turning point the radial kinetic term is zero, while tangential or internal motion may remain. Whether motion outward converts kinetic energy into this branch-local potential must be shown by the same-record work identity.

#### Effective Potential Language

As an explicitly conventional comparison, consider a planar central reduction with constant positive inertial coefficient $m_{\mathrm{eff}}$, quadratic reduced kinetic energy, a conserved angular quantity $L$, and time-independent radial interactions. Eliminating the angular velocity from that comparison gives

$$V_{\text{eff}}(r) = V(r) + \frac{L^2}{2 m_{\text{eff}} r^2} + V_{\text{self-hit}}(r).$$

[View →](../../../../../equation-mapping.html#corpus-equation-d328e989dfe05eaa)

Here $m_{\mathrm{eff}}$ is a comparison-model inertial coefficient, not the mass of an architrino or a derived binary mass. The centrifugal term follows only from the stated quadratic central reduction. $V_{\mathrm{self-hit}}$ is admissible only if the retained self interaction has its own radial scalar and is excluded from $V$ to prevent double counting. The delayed binary has not been shown to satisfy these reduction assumptions. Calling a term effective does not supply that derivation.

If an effective-potential comparison needs the same displayed zero, define the separately shifted quantity

$$\widetilde V_{\text{eff}}(r)\equiv V_{\text{eff}}(r)-V_{\text{eff}}(r_{\min}),\qquad \widetilde V_{\text{eff}}(r_{\min})=0.$$

[View →](../../../../../equation-mapping.html#corpus-equation-aaaf2218ee120aa3)

This additive shift does not change the effective radial equation. It is distinct from proving that $r_{\min}$ minimizes $V_{\text{eff}}$ or that the effective-potential reduction is valid for the delayed branch.

#### Self-Hit Branch Changes and Discrete Ledgers

In this picture, the self-hit region is **not** assumed to change the local acceleration law. The smooth-transition hypothesis is

$$\frac{dU}{dr} \text{ remains finite and continuous across the retained regularized branch chart.}$$

[View →](../../../../../equation-mapping.html#corpus-equation-b1b6e0fabff8a2c3)

If this continuity condition is established, the transition between the $v=c_f$ regime and the self-hit regime is a regularized branch transition rather than a kink in the potential. The condition is not implied merely by mollifying the root selector; the complete variation and regulator limit must supply it.

> Claim grade: guessed for continuity of $dU/dr$ through the self-hit branch transition. Falsifier: a regulator-stable jump or divergence in the same-record branch-potential slope would reject the smooth-graft hypothesis.

The discrete step is a causal-root ledger effect, not an assumption that energy itself is made of independent chunks. On a fixed branch chart, the active causal intersections have an integer multiplicity: a self-hit count $N$ and an analogous partner-hit or channel count $M$. In the circular binary notation this same idea appears as the pair $(N_s,M_p)$ in [Super-Field-Speed Root Ledgers and Resonance Lock](../../../../markdown/aaa/dynamics/binary-dynamics.md#super-field-speed-root-ledgers-and-resonance-lock). Within one ledger cell the underlying trajectory and $U(r)$ remain continuous. A visible $h$-like transaction occurs when a separator crossing changes the admissible integer ledger, for example by adding one grouped channel or, in a raw simple-root table, by an interior ordinary fold with $\Delta N=\pm2$ and $\Delta D=0$. Here $D$ is the sum of root-orientation signs. The fold rule assumes a nonzero second root derivative, transverse unfolding, and no entry or exit through the retained history endpoints.

The mechanical event behind such a ledger change can be a caustic-grazing impulse. Here $J=D_t/c_f$ is the normalized transmitter-side root denominator. When a regularized branch crosses a $J=0$ caustic, the pointwise branch expression may become large while the integrated velocity change remains finite, as in [Caustic Transit and Finite Impulse](../../../../markdown/aaa/dynamics/master-equation.md#caustic-transit-and-finite-impulse):
$$
\Delta\mathbf{V}_{a,n}
=
\int_{T_n^-}^{T_n^+}
\mathbf{A}_a^{(\eta)}(T)\,dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5b0e0e63d5a78d85)

This finite impulse is a candidate substrate mechanism for changing the active causal-root ledger by a discrete amount without making primitive energy granular.

Thus a candidate discrete action transaction may be represented as geometric bookkeeping attached to a threshold crossing of the causal-root ledger. Discrete root counts do not by themselves quantize action or energy. That stronger result requires the action difference across neighboring certified ledger cells to approach a nonzero universal value while the path-history geometry, potential chart, and regulator are refined. A closed branch chart must expose the root-change energy, wake exchange, closure-channel adjustment, and any mismatch routed into unresolved modes.

The following transaction pattern is a guessed illustration:

- Source-record binary 3 registers a single-step transaction ($h$-like unit), meaning one minimal admissible update of its active partner and self channel ledger.
- Source-record binary 2 adjusts to conserve total energy.
- Source-record binary 1 executes a two-step shift ($2h$-like unit), i.e., two discrete ledger updates rather than one. The "step" corresponds to the system crossing a separatrix between basins of attraction in the nonlinear delay dynamics. Discrete resonant outcomes are the hypothesis to test. Continuous trajectory evolution and integer root counts alone do not establish a discrete energy spectrum.

This can read as an "amplified" response, but only because source-record binary 1 is **releasing or reconfiguring retained internal energy** when the self-hit echo is engaged. It is **not** net energy creation; it is a redistribution between internal stores under a smooth $U(r)$. The assigned transaction, closure, and self-hit roles in this working record are hypotheses; the persistent indices do not carry those meanings in the taxonomy.

#### Candidate Braid as Routing/Locking Circuit (Analogy)

It is useful (as a **bookkeeping analogy**) to think of this candidate braid record as a **routing/locking circuit** rather than a simple reservoir. An incoming single-step transaction ($h$-like) couples most strongly to source-record binary 3, binary 2 acts as a closure buffer that maintains overall consistency, and binary 1 can respond with a two-step reconfiguration when the self-hit echo is engaged. These provisional roles do not identify a taxonomy member. The effective response can resemble a geared or ratcheted redistribution, but the mechanism is still deterministic energy routing, not creation.

In this language, a discrete input can **lock in** a new candidate braid configuration: a threshold-triggered, history-dependent update that selects one stable branch over another. The comparison is a collapse-like change in a coarse state label. Establishing such a deterministic, microstate-sensitive branch transition requires actual trajectories and their basins; the analogy supplies neither that result nor a stochastic-collapse postulate.

#### Closed-Cycle Action Bookkeeping Table for the Sub-Field Source Record

This guessed comparison table assigns one $h$ of closed-cycle action for source-record binary 3 in the sub-field-speed regime $v_3<c_f$.

For the $h$ versus $\hbar$ convention used here, see [Angular Momentum and Spin](../../../../markdown/aaa/philosophy-history/theory-bridges/angular-momentum-and-spin.md).

Assumptions for this bookkeeping pass:

- $n$ labels a dimensionless discrete binary-3 state index. The three rows are **pre-hit** ($n-1$), **action/transition** ($n_{\psi}$), and **post-redistribution** ($n$). There is **one** step in the state index. The $n_{\psi}$ label is a transient bookkeeping state, not an additional persistent state index or literal wave function.
- The transaction is a single closed-cycle action unit, $\Delta A_{\text{cycle}} = +h$, coupled first to source-record binary 3 while $v_3 < c_f$.
- The symbol $h$ is the observer action scale used as a comparison target per full cycle; its universal emergence is not derived here. The associated radian-normalized rotational-action increment is $\hbar = h/(2\pi)$; in this local bookkeeping pass $\Delta I$ denotes that angular-momentum/action variable.
- Energy bookkeeping uses a hypothetical canonical cycle action $I$: a reduced Hamiltonian $H_{\mathrm{red}}(I)$ would give $\omega=\partial H_{\mathrm{red}}/\partial I$ at fixed other variables and $\Delta E=\omega\Delta I+O((\Delta I)^2)$. With cycle frequency $\nu=\omega/(2\pi)$, the linear term is $\nu\Delta A_{\mathrm{cycle}}$. The table keeps this linear approximation; a finite physical transition must retain its remainder. This is a conditional reduction, not a notation choice or a primitive action law.
- Source-record binary 1 responds with a two-step reconfiguration. Binary 2 supplies a signed compensating energy entry. For the scalar angular illustration only, all $I_a$ are signed angular components about one fixed common axis and the cycle-action identification is assumed for that reduction. Differently oriented binaries require the full vector angular balance; their cycle-action magnitudes cannot simply be summed.

Notation in the table:

- $K_3, U_3$ = binary-3 kinetic and potential energies.
- $K_2, U_2$ = binary-2 kinetic and potential energies.
- $K_1, U_1$ = binary-1 kinetic and potential energies.
- Superscripts $(n-1)$, $(n_{\psi})$, and $(n)$ denote the state index (one-step update).

The fractions $0\le\chi_a\le1$ allocate each signed energy increment between kinetic and potential entries. A negative adjustment decreases the corresponding entries; admissible final energies and the omitted history account must still be checked. The following definitions close a trial energy budget by construction, not by an independent conservation proof.

**Binary-3 step energy.** Set $\varepsilon_3 \equiv \omega_3 \hbar$ and split it by

$$k_3 \equiv \chi_3\,\varepsilon_3,\quad u_3 \equiv (1-\chi_3)\,\varepsilon_3,$$

[View →](../../../../../equation-mapping.html#corpus-equation-a35196e899147084)

so $k_3 + u_3 = \varepsilon_3$.

**Binary-1 step energy.** Set $\varepsilon_1 \equiv \omega_1 \hbar$ and split it by

$$k_1 \equiv \chi_1\,\varepsilon_1,\quad u_1 \equiv (1-\chi_1)\,\varepsilon_1,$$

[View →](../../../../../equation-mapping.html#corpus-equation-0b910a5e36da23c3)

so $k_1 + u_1 = \varepsilon_1$. Because binary 1 takes **two steps** in this source record, it adds $2k_1$ and $2u_1$.

**Binary-2 adjustment energy.** Let $\varepsilon_w$ denote the **causal-wake exchange energy** during the step and define the amount needed to close the ledger by

$$\varepsilon_2 \equiv \varepsilon_w - 2\varepsilon_1,$$

[View →](../../../../../equation-mapping.html#corpus-equation-3af21b70c4a6036c)

then split it by

$$k_2 \equiv \chi_2\,\varepsilon_2,\quad u_2 \equiv (1-\chi_2)\,\varepsilon_2.$$

[View →](../../../../../equation-mapping.html#corpus-equation-5334a3bc018c97a8)

| State | Binary 3 | Binary 2 | Binary 1 | Notes |
| --- | --- | --- | --- | --- |
| $n-1$ | $K_3^{n-1}$, $U_3^{n-1}$ | $K_2^{n-1}$, $U_2^{n-1}$ | $K_1^{n-1}$, $U_1^{n-1}$ | Baseline. No pending transaction. |
| $n_{\psi}$ | $K_3^{n_{\psi}} = K_3^{n-1} + k_3$<br>$U_3^{n_{\psi}} = U_3^{n-1} + u_3$ | $K_2^{n_{\psi}} = K_2^{n-1}$<br>$U_2^{n_{\psi}} = U_2^{n-1}$ | $K_1^{n_{\psi}} = K_1^{n-1}$<br>$U_1^{n_{\psi}} = U_1^{n-1}$ | Immediate post-hit. <br>Binary 3 receives $\Delta I_3 = +\hbar$ in the initial bookkeeping gauge. <br>Binary 3 records a $(k_3,u_3)$ increment. |
| $n$ | $K_3^{n} = K_3^{n-1} + k_3$<br>$U_3^{n} = U_3^{n-1} + u_3$ | $K_2^{n} = K_2^{n-1} + k_2$<br>$U_2^{n} = U_2^{n-1} + u_2$ | $K_1^{n} = K_1^{n-1} + 2k_1$<br>$U_1^{n} = U_1^{n-1} + 2u_1$ | Post-redistribution. <br>Binary-3 update is complete at $n_{\psi}$; <br>only binaries 2 and 1 continue to settle. |

Constraints to apply across the $n-1 \to n$ transition (bookkeeping level):

- **Angular momentum / rotational action**: for the declared common-axis comparison, signed increments obey
  $$
  \Delta I_3+\Delta I_2+\Delta I_1+\Delta I_{\text{wake}}
  =
  +\hbar,
  \qquad
  |\Delta I_{\text{wake}}|
  \le
  \epsilon_w\hbar
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-729564ce33deeadc)

  With $\Delta I_3=\hbar$ and the proposed $\Delta I_1=2\hbar$, this requires $\Delta I_2=-2\hbar-\Delta I_{\mathrm{wake}}$. Negative internal compensation is allowed. For example, $\Delta I_{\mathrm{wake}}=0$ gives increments $(\Delta I_3,\Delta I_2,\Delta I_1)=(1,-2,2)\hbar$, whose sum is $\hbar$. If all three energies are simultaneously inferred from the same linear action-angle relation, the separate energy allocation also requires $\varepsilon_w=2(\omega_1-\omega_2)\hbar-\omega_2\Delta I_{\mathrm{wake}}$. A freely chosen wake-energy entry need not satisfy this angular constraint; the full table must meet both on one record.
- **Energy**: $(k_3+u_3) + (k_2+u_2) + 2(k_1+u_1) = \varepsilon_3 + \varepsilon_w$. This equality follows from the definition of $\varepsilon_2$; an independent event account is required to test conservation.
- **Root-ledger closure**: the transition must move from one admissible integer causal-root ledger to another and then close consistently over the full cycle. In a raw self-root table, a certified interior ordinary fold changes the count by $\pm2$ and preserves signed degree, provided no history endpoint is crossed. A simple root entering or leaving through an endpoint changes the retained count by one and is recorded separately; in a grouped channel ledger, the same event may be recorded as one newly active channel.
- **Cross-ledger gauge matching**: any jump in $r_{\min}^{(b)}$ and $B_{\max}^{(b)}$ is part of the declared $\Delta_{\text{ledger}}$ budget above. A table row may not count the same gauge-origin shift once in $U^{(b)}$ and again as an extra wake or oscillator energy.
- **Smooth-slope test**: the guessed graft requires $dU/dr$ to remain continuous; a computed kink or divergence rejects that graft.

This table represents the guessed $h$-like transaction by a radian-normalized $\hbar$ rotational-action increment. Its corresponding energy increment, under the assumed linear action-angle relation, is split into kinetic and potential parts. The table does not derive the value $h$. The remaining freedom is how each binary partitions its energy step through the $\chi$ fractions and how binaries 2 and 1 plus the causal-wake channel redistribute the initial binary-3 coupling in this source record, subject to both energy and angular compatibility.

#### Comparison to Coulomb and Standard Conventions

In pure Coulomb,

$$V(r) = -\frac{k q^2}{r},$$

[View →](../../../../../equation-mapping.html#corpus-equation-84d9060789dea048)

so there is no inner bound and no natural finite zero. Classical mechanics therefore chooses $V(\infty)=0$.

In $\mathbb{A}\mathbb{A}\mathbb{A}$, a certified hard inner bound permits a convenient zero at $r_{\min}$. It is the lowest accessible radius on that branch, not automatically the lowest-energy state. The bookkeeping may therefore use energy relative to the inner boundary rather than energy relative to infinity, provided the chosen potential is valid on that ledger cell.

#### Summary Table (Operational Meaning)

| Region | $K$ | $U$ | Meaning |
| --- | --- | --- | --- |
| $r = r_{\min}$ | branch-dependent | 0 by gauge | Inner radial boundary; ground-state status unproved |
| $r > r_{\min}$ | branch-dependent | branch-dependent | Same-ledger continuation required |
| escape limit | set by the asymptotic branch state | $B_{\max}$ if the integral converges | Unbound comparison state |

#### One-Line Rule

If a certified branch has a hard inner bound and a valid branch-local potential, the potential zero may be set at that bound; the choice does not establish a ground state or determine the kinetic-energy profile.

**Adiabatic branch invariant target.** On a certified branch chart for binary layer $a$, suppose an accepted action supplies a canonical pair $(Q_a,\Pi_a)$ for the reduced cycle and the branch has a slowly varying parameter $\lambda(T)$, such as a local Noether sea response variable, shielding parameter, or neighboring-layer phase parameter. The existence of this canonical pair is itself unestablished pending that accepted action, so the invariant target below is conditional on both the action and the adiabatic hypotheses. Define the rotational action
$$
I_a(\lambda)
\equiv
\frac{1}{2\pi}
\oint_{\gamma_a(\lambda)}
\Pi_a\,dQ_a
$$

[View →](../../../../../equation-mapping.html#corpus-equation-22dd0aed2ee55168)

If the parameter changes slowly compared with the cycle period $P_a(\lambda)$,
$$
\epsilon_{\mathrm{ad},a}
\equiv
\max_{T\in W}
\left(
P_a(\lambda(T))\,
\left\|\frac{d\lambda}{dT}\right\|\,
\ell_{\lambda}^{-1}
\right)
\ll1
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cb93cafc55af9651)

and the path remains a positive distance from the causal-root ledger-cell boundary,
$$
\operatorname{dist}\!\left(\gamma_a(\lambda),\partial\mathcal{G}_a\right)
\ge
\delta_{\text{cell}}
>
0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8c550a86d8d431b5)

the interior adiabatic theorem target is
$$
\frac{dI_a}{dT}
=
O(\epsilon_{\mathrm{ad},a})
+
\mathcal{R}_{\mathrm{int},a}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d1710e1ccb8d3aa2)

Here $\ell_{\lambda}$ is the declared scale over which the reduced Hamiltonian changes appreciably, and $\mathcal{R}_{\mathrm{int},a}$ records omitted wake-history exchange, non-characteristic boundary leakage, or small chart error while the branch stays inside one ledger cell. At a separator crossing or root-fold boundary, the interior estimate is void. The crossing rule is instead
$$
\Delta I_a\big|_{\mathrm{fold}}
=
\frac{1}{2\pi}
\left(
\oint_{\gamma_a'}\Pi_a\,dQ_a
-
\oint_{\gamma_a}\Pi_a\,dQ_a
\right)
=
\Delta I_{\mathrm{ledger},a}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-aebe9d3eb2270c88)

where $\Delta I_{\mathrm{ledger},a}$ is the candidate ledger increment associated with the change in active causal-root multiplicity or branch chart. The adiabatic theorem would constrain drift inside a ledger cell, while a root-ledger transition may produce a discrete change in the action variable. Nothing here establishes that the change is universal, nonzero, or equal to $h$ or $\hbar$. That identification requires a regulator-stable phase-space area jump shared across independently certified transitions. The floor $\delta_{\text{cell}}>0$ marks the domain of the interior adiabatic estimate; at the wall, the fold impulse, ledger update, and cross-ledger gauge matching must be booked together on the same retained branch record.

> Claim grade: guessed for a universal $h$-like ledger increment. Falsifier: transition-dependent, continuously variable, or regulator-vanishing values of $\Delta I_{\mathrm{ledger},a}$ on otherwise certified crossings would reject the proposed universal action step.

### References

- William Rowan Hamilton, “On a General Method in Dynamics,” *Philosophical Transactions of the Royal Society of London* 124 (1834): 247–308, [doi:10.1098/rstl.1834.0017](https://doi.org/10.1098/rstl.1834.0017).
- Emmy Noether, “Invariante Variationsprobleme,” *Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257, [original publication](https://eudml.org/doc/59024).

## Action-Energy

### Action Model

This note compares three modeling options for the emission-propagation-interaction pipeline and recommends a primary approach, with supporting roles for the others. The comparison uses normalized [wake](../../../../markdown/aaa/foundations/architrino.md)-speed units with $c_f=1$ for every numerical instantiation; symbolic dependence on $c_f$ remains where needed. A wake is the expanding disturbance emitted by an architrino. Emission cadence and per-wavefront amplitude are constant at the transmitter; per-hit accelerations are directed along $\hat{\mathbf{r}}$ with inverse-square geometric decay and transmitter-side acceleration weight $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$, where $D_t=c_f-\mathbf V_t\!\cdot\!\hat{\mathbf r}$; $H(0)=0$ excludes coincident-time self-acceleration; no cross products or right-hand-rule terms appear.

---

#### Setup and Assumptions

* The transmitter is at position $\mathbf X_t(T)$ in 3-D space and may move.
* The transmitter emits **thin causal wake surfaces**. Each wake surface is created at a single instant $T_t$ and then expands outward **spherically** from the creation point.
* The wake surface radius after emission time $T_t$ is

  $$
  r(T,T_t) = c_f\,(T-T_t) \quad \text{for } T\ge T_t
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-6d62a72cb059c662)

  where $c_f$ is the constant **field speed**.
* Each emitted wake surface carries a **strength** $Q$, interpreted here as wake-surface amplitude. Its physical bookkeeping role depends on the comparison target: polarity, potential impulse, energy, or another declared quantity.
* Continuous source term (preferred): model the transmitter as a moving point injection with time-density $q(T)$ (amplitude per unit time) at its instantaneous position, i.e., $S(\mathbf X,T)=q(T)\,\delta\!\big(\mathbf X-\mathbf X_t(T)\big)$. Each instant $T_t$ contributes a causal wake surface; we do not count “wake surfaces per second” (pulse trains are merely numerical surrogates).
* The diagnostic target is the effective scalar potential $\phi(\mathbf X,T)$ produced at any point $\mathbf X$ and time $T$.
* Global neutrality (working hypothesis): on large scales the total architrino polarity inventory sums to zero (equal counts of $\pm\epsilon$); use this as the default boundary condition in PDE/Green’s-function comparisons.

We compare three frameworks: (1) a time-domain PDE source term, (2) an integral/Green's-function path-history solution, and (3) event-driven radial transport plus the per-hit EOM. For each, we define symbols, show how the expanding causal wake surfaces appear, discuss how slowing or stopping the transmitter is handled, and weigh trade-offs to inform a recommendation.

---

#### Time-Based PDE (Wave Equation with a Moving Point Source Term)

**Physical idea:** keep the mathematical source term as an injection per unit time at the transmitter location, put that into a PDE surrogate for causal wake propagation at speed $c_f$, and let the PDE produce expanding spherical causal wake surfaces. This is a standard grid formulation; its cost and accuracy still have to be measured for the declared domain and resolution.

##### PDE model

Use the scalar wave equation as a continuum comparison surrogate for finite-speed causal-wake reconstruction. The source normalization below is chosen so its free-space Green function has the $1/(4\pi r)$ convention used later:

$$
\boxed{\;\frac{\partial^2 \phi}{\partial T^2}(\mathbf X,T) - c_f^2 \,\nabla^2 \phi(\mathbf X,T) \;=\; c_f^2 S(\mathbf X,T)\;}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b7443792b3fc11a9)

**Symbols**

* $\phi(\mathbf X,T)$: scalar potential surrogate at position $\mathbf X\in\mathbb{R}^3$ and time $T$.
* $c_f$: field propagation speed (units length/time).
* $\nabla^2$: Laplacian operator in space (sums second spatial derivatives).
* $S(\mathbf X,T)$: source term (right-hand side) — this is how the transmitter injects wake surfaces into the field.

##### Moving point source-term form

Use a continuous time-density of emission at the moving point:

$$
S(\mathbf X,T) \;=\; q(T)\,\delta\!\big(\mathbf X-\mathbf X_t(T)\big)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f2d9279a5d05f9d6)

Here $q(T)$ has units “amplitude per unit time.” The finite-speed wave operator then generates outgoing spherical causal wake surfaces automatically; no discrete wake surface count is assumed.

**How expanding causal wake surfaces appear**

* The source term does not explicitly insert a radius into the right-hand side. Instead, the PDE and the finite speed $c_f$ cause any instantaneous injection at the point $\mathbf X_t(T_t)$ to produce an outgoing spherical causal wake surface whose front moves outward at speed $c_f$. That is the built-in behavior of the wave-equation surrogate.
* The Green’s function ensures that, at $(\mathbf X,T)$, only simple causal roots satisfying $T-T_t=r(T_t)/c_f$ contribute. A moving or super-field-speed transmitter can supply more than one such root. Thus Method 1 with $S(\mathbf X,T)=q(T)\delta(\mathbf X-\mathbf X_t(T))$ yields finite-speed outgoing support, while the root multiplicity remains part of the path-history geometry.

**Why $\|\mathbf V\|$ (transmitter speed) does not cause blow-ups**

* If the transmitter slows or stops, $S(\mathbf X,T)$ remains nonzero at the same spatial location; the wave equation spreads each injection outward at speed $c_f$. No $1/\|\mathbf V\|$ singularity appears because the formulation does not convert from per-time emission to per-distance emission.
* Numerically, represent the point delta by a small, smooth kernel when avoiding grid artifacts. For example, instead of $\delta(\mathbf X-\mathbf X_t)$ use a small Gaussian of width $\sigma$ comparable to grid spacing.

**Numerical recipe (simple)**

* Choose spatial grid $\mathbf X_i$ and time step $\Delta T$ satisfying CFL stability (roughly $c_f\Delta T/\Delta X \le \text{const}$).
* Use a standard finite-difference time stepping for the wave equation (centered difference in time and space).
* At each time step $T_n$ add the source contribution $S(\cdot,T_n)$ to the right-hand side at the grid cells nearest $\mathbf X_t(T_n)$. If the transmitter stops, it remains injecting at that grid location—the solver propagates outgoing wake surfaces.
* To avoid a numerical spike, spread the delta over a few cells with a mollifier, representing a thin wake surface of finite thickness.

**Summary for Method 1**

* Model is explicit, straightforward, numerically robust.
* Emission is naturally time-based; wake surfaces expand automatically at speed $c_f$.
* No division by transmitter speed appears; stopping the transmitter is handled simply by keeping the source term at the same location.

---

#### Integral (Green’s Function / Path-History Potential) Approach

**Physical idea:** instead of evolving a PDE in time, write the solution as the sum of contributions from every past emission. For the wave equation the contribution from an impulse emitted at time $T_t$ and place $\mathbf X_t(T_t)$ arrives at a field point $\mathbf X$ only at the **path-history time** when the causal wake surface reaches $\mathbf X$. The Green’s function neatly encodes the expanding causal wake surface.

##### Fundamental formula (general)

If the wave equation is

$$
\frac{\partial^2 \phi}{\partial T^2} - c_f^2 \nabla^2 \phi = c_f^2 S(\mathbf X,T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1735c6072eb804c0)

then the solution may be written as the space–time convolution with the Green’s function $G$:

$$
\boxed{\;\displaystyle \phi(\mathbf X,T)
\;=\;
\iint G\big(\mathbf X,T;\mathbf Y,T_t\big)\;S(\mathbf Y,T_t)\;dT_t\,d^3Y\;}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b6aacae5e98e622d)

* $G(\mathbf X,T;\mathbf Y,T_t)$ is the response at $(\mathbf X,T)$ to an instantaneous unit impulse at $(\mathbf Y,T_t)$.

##### The 3-D free-space wave Green’s function

For three spatial dimensions (the usual case for causal wake surfaces), the causal Green’s function is

$$
G(\mathbf X,T;\mathbf Y,T_t)
\;=\;
\frac{\delta\!\big(T-T_t - \tfrac{\|\mathbf X-\mathbf Y\|}{c_f}\big)}{4\pi\,\|\mathbf X-\mathbf Y\|},
\qquad T>T_t
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8217f0db27be9e8e)

**Interpretation:** a unit impulse at location $\mathbf Y$ and time $T_t$ influences $\mathbf X$ at time $T$ only when the travel time $\|\mathbf X-\mathbf Y\|/c_f$ has elapsed; the $1/(4\pi r)$ factor is the usual geometric decay of an outgoing spherical wave in 3D.

##### Plugging in a moving point source term

If the transmitter supplies a moving point source term with time-dependent amplitude $q(T_t)$ at location $\mathbf X_t(T_t)$, then $S(\mathbf Y,T_t)= q(T_t)\,\delta(\mathbf Y-\mathbf X_t(T_t))$. Plugging this into the convolution gives an integral over $T_t$ only:

$$
\boxed{\;\displaystyle
\phi(\mathbf X,T) \;=\; \int_{-\infty}^{T}
\frac{q(T_t)\;
\delta\!\big(T-T_t - \tfrac{\|\mathbf X-\mathbf X_t(T_t)\|}{c_f}\big)}
{4\pi\,\|\mathbf X-\mathbf X_t(T_t)\|}\; dT_t\;}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6e6292bf1f2b171a)

* $q(T_t)$ is the continuous emission density per unit time at the emission instant $T_t$. For a steady transmitter, $q(T_t)=q_0$ (constant); more generally, $q$ may vary smoothly with $T_t$.

##### Evaluating the integral — the path-history time

The $\delta$-function in the integrand enforces the *path-history-time condition*:

$$
T-T_t=\frac{r(T_t)}{c_f}, \qquad r(T_t)\equiv\|\mathbf X-\mathbf X_t(T_t)\|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fb1ccbe031c60bee)

So the contribution to $\phi(\mathbf X,T)$ comes only from times $T_t$ such that the expanding causal wake surface emitted at $T_t$ has just reached $\mathbf X$ at time $T$.

Mathematically, use the identity $\delta(g(T_t))=\sum_i \delta(T_t-T_{t,i})/|g'(T_{t,i})|$ where $T_{t,i}$ are simple roots of $g$. With $g(T_t)=T-T_t - r(T_t)/c_f$ we find (after algebra) the standard path-history solution:

$$
\boxed{\;
\phi(\mathbf X,T) \;=\; \sum_{T_{t,i}}
\frac{q(T_{t,i})}{4\pi\,r(T_{t,i})\,\big|1 + \tfrac{1}{c_f}\,r'(T_{t,i})\big|}
\;=\;
\sum_{T_{t,i}}
\frac{q(T_{t,i})}{4\pi\,r(T_{t,i})\,\big|1 - \tfrac{\mathbf{n}(T_{t,i})\cdot\mathbf V_t(T_{t,i})}{c_f}\big|}\;}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e747c94dfd869141)

where:

* the sum runs over **path-history times** $T_{t,i}$ solving $T-T_{t,i}=r(T_{t,i})/c_f$ (usually there is a single relevant root).
* $r(T_{t,i})=\|\mathbf X-\mathbf X_t(T_{t,i})\|$.
* $r'(T_t)=\dfrac{d}{dT_t}\|\mathbf X-\mathbf X_t(T_t)\|=-\,\mathbf{n}(T_t)\cdot\mathbf V_t(T_t)$.
* $\mathbf V_t(T_t)=\dfrac{d\mathbf X_t}{dT_t}$ is the transmitter velocity at emission time $T_t$.
* $\mathbf{n}(T_t) = \dfrac{\mathbf X-\mathbf X_t(T_t)}{r(T_t)}$ is the unit vector pointing from the transmitter at emission to the field point.

In standard wave-equation solutions, a Jacobian factor $|1 - \mathbf{n}\!\cdot\!\mathbf V_t/c_f|$ arises from the change of variables used to evaluate the path-history-time delta. In this project's canonical per-hit law, emission cadence and per-wavefront amplitude are constant and do not depend on transmitter speed. The same transmitter-side factor controls root transversality, while the active acceleration weight is $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$. The receiver-side factor $D_r$ is retained separately for signed root playback; it does not multiply the instantaneous acceleration.

##### Special simple case — stationary transmitter

If $\mathbf X_t(T_t)=\mathbf X_0$ (transmitter fixed) and $q(T_t)=Q\,\delta(T_t-T_{t,0})$ (single wake surface at $T_{t,0}$), then the formula reduces to the intuitive result:

* The field at $(\mathbf X,T)$ is nonzero only when $T-T_{t,0}=\|\mathbf X-\mathbf X_0\|/c_f$, i.e., when the causal wake surface of radius $r=c_f(T-T_{t,0})$ reaches $\mathbf X$.
* The field is the distribution $\displaystyle \phi(\mathbf X,T) = \frac{Q}{4\pi\,r}\,\delta\!\left(T-T_{t,0}-\frac{r}{c_f}\right)$ (no extra Jacobian factor because the transmitter is stationary). Equivalently, $Q/(4\pi r)$ is the time-integrated probe response.

##### How wake surfaces show up here

* Each emitted wake surface corresponds to one emission time $T_t$. The delta in the Green’s function selects the observation times $T$ at which the wake surface reaches $\mathbf X$.
* The shape of the contribution is the $1/(4\pi r)$ geometric factor for wave amplitude; the wake surface is thin in time if $q(T_t)$ is a delta in $T_t$, so the receiver gets a short impulse when the wavefront passes.

##### Handling a transmitter that stops / $\|\mathbf V_t\|\to 0$

* If the transmitter slows or stops, the Jacobian factor $1-\mathbf n\cdot\mathbf V_t/c_f$ tends to $1$ and nothing singular happens. The path-history equation still has a solution and each wake surface arrives at the predicted time.
* If the transmitter sits still and emits many wake surfaces (continuous $q(T_t)$), the field is the time integral or sum of all wake-surface contributions evaluated at their respective causal times. No $1/\|\mathbf V_t\|$ blowup occurs.

---

#### Event-Driven Radial-Transport + Per-Hit EOM (Canonical Method)

Physical idea: represent emission as a conserved, razor-thin causal wake surface (a measure on the emission-labeled surface), then drive particle motion by summing line-of-action per-hit accelerations with transmitter-side acceleration weight at causal intersection times. Numerical instantiations use $c_f=1$; symbolic derivations retain $c_f$ where its dependence matters.

Field representation (transport/continuity form)
- Source impulse at $(T_t,\mathbf X_0)$ creates a wake surface supported on $r = c_f(T-T_t)$ with surface density that conserves a constant per-wake surface amplitude $q$:
  $$
  \rho(T,\mathbf X) \;=\; \frac{q}{4\pi r^2}\,\delta\!\big(r - c_f(T-T_t)\big)\,H(T-T_t),\quad r=\|\mathbf X-\mathbf X_0\|
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-2b7111dd5480ce0b)

- This solves the radial continuity (transport) equation
  $$
  \partial_T \rho + \nabla_{\mathbf X}\!\cdot\!\big(c_f\,\hat{\mathbf{r}}\,\rho\big) \;=\; q\,\delta(T-T_t)\,\delta^{(3)}(\mathbf X-\mathbf X_0)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-206248c4dd4c66c3)

- A continuous emission density is obtained by integrating these impulse responses over $T_t$ with $q(T_t)\equiv q_0$.

Per-hit equation of motion (EOM)
- For a receiver $o'$ at reception time $T_r$ and a transmitter $j$, causal emission times satisfy
  $$
  \|\mathbf X_{o'}(T_r) - \mathbf X_j(T_t)\| = c_f\,(T_r-T_t),\qquad T_t<T_r
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-ba3fb2308de0f62e)

- Let $q_j,q_{o'}\in\{+\epsilon,-\epsilon\}$ denote intrinsic transmitter and receiver polarities, let $\sigma_{q_jq_{o'}}=\operatorname{sign}(q_jq_{o'})$, and let $\kappa>0$ be the declared acceleration coupling. Each root contributes a line-of-action acceleration
  $$
  \mathbf A_{o'\leftarrow j}(T_r;T_t)
  \;=\;
  \kappa\,\sigma_{q_j q_{o'}}\,\frac{|q_j q_{o'}|}{r^2}\,
  W_{o'j}^{\mathrm{acc}}(T_r;T_t)\,\hat{\mathbf{r}},
  \quad
  \hat{\mathbf{r}}=\frac{\mathbf X_{o'}(T_r)-\mathbf X_j(T_t)}{r},\ r>0
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-257a5ab02e2be0c7)

with $W_{o'j}^{\mathrm{acc}}=c_f/\lvert D_{t,o'j}\rvert$, $D_{t,o'j}=c_f-\mathbf V_j(T_t)\cdot\hat{\mathbf{r}}$, and $D_{r,o'j}=c_f-\mathbf V_{o'}(T_r)\cdot\hat{\mathbf{r}}$. Total acceleration is the sum over transmitters and roots. Convention $H(0)=0$ removes instantaneous self-acceleration at zero delay. Optional mollification replaces the delta inside the emission-time integral by a normalized $\delta_\eta$, yielding an auxiliary calculation at positive width. Its result approximates the Master Equation only on a domain where the approximation error or recovery limit has been justified; the width is not a physical wake thickness.

For a continuous source density, an ordinary simple causal root contributes to the acceleration at each reception time on its regular branch; it is not itself a delta impulse in reception time. Event tracking is a numerical organization of those contributions. A true impulse requires a declared pulse-train quadrature weight or a separately proved singular limit.

Implementation checklist
- Root finding: solve $F(T_t;T_r)=\|\mathbf X_{o'}(T_r)-\mathbf X_j(T_t)\|-c_f(T_r-T_t)=0$ for all transmitters $j$ (including $j=o'$ for self-hits when kinematics permit).
- Accumulation: compute $r,\hat{\mathbf{r}}$, $D_t$, $D_r$, and $W^{\mathrm{acc}}$, apply $W^{\mathrm{acc}}/r^2$, then superpose.
- Time stepping: integrate the simple-root acceleration with a delayed-history integrator that retains and interpolates the required path segment at every stage. Track root changes as events without imposing velocity jumps. A mollified calculation is an optional auxiliary method subject to the [numerical recipe's approximation and recovery requirements](../../../../markdown/aaa/validation/simulations/action-energy/numerical-recipe-and-stability.md); a discrete-emission impulse calculation additionally needs its declared quadrature weights and convergence argument.
- Self-interaction: a super-field-speed history interval nominates the channel, but an admitted self-hit still requires a nonzero-delay same-transmitter root and the declared branch floors; accepted self-hits are repulsive (like-on-like).

Relation to Methods 1 and 2
- This is a transport/continuity model, not the scalar wave equation. The $1/r^2$ factor is a surface-density normalization (Gauss-like on the spherically expanding causal wake surfaces); it is compatible with conserving total emission per wake surface. In Method 2 the $1/(4\pi r)$ factor appears for a wave amplitude; a gradient can connect these scalings only after a declared observable map, and the moving-source wave scalar is not automatically the canonical acceleration scalar.
- The Doppler-type Jacobian $1-\mathbf{n}\!\cdot\!\mathbf V_t/c_f$ from Method 2 is the transmitter-side branch-transversality factor. Geometric constants are absorbed into $\kappa$ by convention, but the canonical per-hit acceleration uses the transmitter-side weight $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$; emission strength and Jacobian transport remain separate, and no additional transmitter-speed amplitude factor is introduced.
- Numerically, this method targets particle dynamics directly (per-hit ODEs) rather than evolving a full field (Method 1) or evaluating fields at sparse probes (Method 2).

Operator diagnostics (finite-window checks)
- Use vector-calculus identities only on declared, reconstructed diagnostic channels such as $\nabla\Phi_\eta$ or the mollified transport current $\mathbf{J}_\eta=c_f\,\hat{\mathbf{r}}\,\rho_\eta$. These channels are validation objects, not new substrate ontology.
- For any finite control volume $V\subset\Sigma_T$ with outward unit normal $\hat{\mathbf{n}}$, define the Gauss residual
  $$
  R_G[V,T;\mathbf{Y}_\eta]\equiv
  \frac{\left|\int_{\partial V}\mathbf{Y}_\eta\!\cdot\!\hat{\mathbf{n}}\,dS-\int_V\nabla\!\cdot\!\mathbf{Y}_\eta\,dV\right|}
  {\int_{\partial V}\left|\mathbf{Y}_\eta\!\cdot\!\hat{\mathbf{n}}\right|\,dS+\int_V\left|\nabla\!\cdot\!\mathbf{Y}_\eta\right|\,dV+\varepsilon_G}
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-e42c5aa6dbc91b27)

  Here $\varepsilon_G>0$ is the declared Gauss-residual denominator floor, with units matching the two Gauss terms.

- For any oriented smooth surface $S\subset\Sigma_T$ with boundary $\partial S$, define the Stokes residual
  $$
  R_S[S,T;\mathbf{Y}_\eta]\equiv
  \frac{\left|\oint_{\partial S}\mathbf{Y}_\eta\!\cdot d\mathbf X-\int_S(\nabla\times\mathbf{Y}_\eta)\!\cdot\!\hat{\mathbf{n}}\,dS\right|}
  {\oint_{\partial S}\left|\mathbf{Y}_\eta\!\cdot d\mathbf X\right|+\int_S\left|(\nabla\times\mathbf{Y}_\eta)\!\cdot\!\hat{\mathbf{n}}\right|\,dS+\varepsilon_S}
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-01ccdd4818c686c6)

  Here $\varepsilon_S>0$ is the declared Stokes-residual denominator floor, with units matching the two Stokes terms. Any direct comparison norm likewise requires its own positive $\varepsilon_{\mathrm{cmp}}$ in the declared units.

- A PDE surrogate and event-root reconstruction are comparable only after a common observable map, normalization, boundary condition, and regulator have been declared. Their agreement then tests the implementations of that declared map; it is not independent evidence for the canonical acceleration law. If $\Delta\mathbf{Y}_\eta=\mathbf{Y}^{\mathrm{PDE}}_\eta-R(\mathbf{Y}^{\mathrm{root}}_\eta)$, use the following operator-consistency residual:
  $$
  E_{\mathrm{op}}(V,S,T)\equiv
  \max\!\left\{R_G[V,T;\Delta\mathbf{Y}_\eta],\,R_S[S,T;\Delta\mathbf{Y}_\eta]\right\}
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-a73f55aca07554f3)

  The residuals above test whether each reconstructed channel satisfies its own divergence and curl identities; they do not measure the difference between the PDE and root fields. For direct cross-method comparison, after the common observable map, normalization, boundary condition, and regulator have been fixed, also evaluate a declared discrepancy norm such as $\|\Delta\mathbf{Y}_\eta\|_{L^2(V)}/(\|\mathbf{Y}^{\mathrm{PDE}}_\eta\|_{L^2(V)}+\varepsilon_{\mathrm{cmp}})$ with a stated positive denominator floor and acceptance tolerance. This direct norm is the field-agreement diagnostic; $R_G$ and $R_S$ remain operator-consistency checks. Agreement in either class of diagnostic is implementation evidence for the declared comparison map, not independent evidence for the canonical acceleration law.

  For the conservative potential channel $\mathbf{Y}_\eta=\nabla\Phi_\eta$, nonzero circulation is a numerical, boundary, or coordinate-operator error unless a non-gradient effective channel has been explicitly declared.

The emitted measure is spread over a growing causal wake surface. Integrating continuous emission gives the causal-root acceleration sum, with inverse-square geometry and transmitter-side weighting. A mollified emission-time integral is an auxiliary approximation to that calculation; its finite-width result is not an interchangeable physical reception rule.

#### Cross-Method Guidance

##### Cross-Method Selection
- Method 1 (PDE): whole-field grid simulations, visualization, and complex media/boundaries. Deposit a smeared source term each step; robust when a transmitter slows or stops. Aggregate particle data to coarse-grained densities $n(\mathbf X,T)$, $\rho(\mathbf X,T)$, and $\mathcal E(\mathbf X,T)$ as inputs/targets for PDE runs and validation.
- Method 2 (Green’s function / path-history integral): closed forms and sparse probe evaluation. Enforce the path-history condition $T-T_t=\|\mathbf X-\mathbf X_t(T_t)\|/c_f$ and handle the geometric factor $1-\mathbf{n}\cdot\mathbf V_t/c_f$ during evaluation; root-solve one or more $T_t$ values per observer-time pair.
- Method 3 (Event-driven canonical): production many-body dynamics. Find causal roots and integrate the summed per-hit $W^{\mathrm{acc}}/r^2$ acceleration contributions. Use mollification only as a declared mathematical approximation with error or recovery control for the claimed observable; positive width alone does not establish the Master Equation dynamics.

Short worked example — stationary transmitter, continuous source term (consistent across methods)
- Setup: transmitter at origin $\mathbf X_t=0$ with $q(T)\equiv q_0$ (constant).
- Method 1: for a source active since $T_0$, solving the wave PDE with $S(\mathbf X,T)=q_0\,\delta(\mathbf X)H(T-T_0)$ gives $\phi(r,T)=q_0H(T-T_0-r/c_f)/(4\pi r)$ under the declared normalization.
- Method 2: the path-history formula gives the same switched-on profile, with the path-history time $T_t=T-r/c_f$ admitted only when $T_t\ge T_0$.
- Method 3: away from the switching front, with $T-T_0-r/c_f>0$ and a declared positive front margin, the path-history condition selects the single causal time $T_t=T-r/c_f$ and the per-hit EOM yields one radial acceleration contribution along $\hat{\mathbf{r}}$ with $1/r^2$ scaling. The front derivative is a separate distributional contribution and is not included in this interior comparison.

Practical implementation notes (concise)
- PDE: smear $\delta(\mathbf X-\mathbf X_t)$ to grid scale; enforce CFL ($c_f\,\Delta T/\Delta X$ within the scheme’s bound).
- Path-history: robust root-finding for $T_t$ from $T-T_t=r(T_t)/c_f$; take care near grazing geometries where $1-\mathbf{n}\cdot\mathbf V_t/c_f$ is small.
- Event-driven: isolate every admitted causal root and integrate the acceleration while controlling history interpolation and root-time error. If an auxiliary $\delta_\eta$ calculation is used, resolve its emission-time integral and bound omitted contributions; the number of overlapping wake bands alone does not bound the error.

##### Operational Summary
- Model the transmitter through the source term $S(\mathbf X,T)=q(T)\,\delta\!\big(\mathbf X-\mathbf X_t(T)\big)$ (time-based emission density).
- Use Method 3 as the primary dynamics engine; use Method 2 for declared-normalization and implementation spot checks; use Method 1 for whole-field or comparison-media studies.
- After the normalization and observable map are fixed, all three coincide on the declared stationary comparison case. That shared construction checks implementation parity, not the truth of the common rule.

---

#### Comparison of Evaluation Methods

Axiomatic fidelity (delayed-only, line-of-action, constant transmitter emission)
- Method 1: Partially aligned. The PDE yields $1/(4\pi r)$ wave amplitudes; mapping to $1/r^2$ per-hit accelerations requires a declared observable map, gradients, and conventions. Radial-only action is not built-in.
- Method 2: Causality and superposition are exact; amplitudes are $1/(4\pi r)$ with a transmitter-side Jacobian $\left|1-\mathbf{n}\cdot\mathbf V_t/c_f\right|^{-1}$ when evaluating the path-history time delta. The canonical law keeps the corresponding transmitter-side factor as root-transversality data, while received acceleration magnitude uses $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$ and overall geometric normalizations are absorbed into $\kappa$ when comparing accelerations.
- Method 3: Exact match. Delayed-only, line-of-action per-hit with constant transmitter emission is native, and the transmitter-side acceleration weight appears explicitly in the received acceleration magnitude. Geometric normalizations are conventionally absorbed into $\kappa$.

Causal root structure, self-interaction, multiplicity
- Method 1: Self-hits and multiple roots are implicit in the evolving field; they are not directly enumerated as discrete events.
- Method 2: Causal roots arise via solving $T-T_t=r(T_t)/c_f$; multiple roots and tangencies are explicit but require robust root-finding.
- Method 3: Roots are primitive; multi-hit and self-hit regimes are treated natively. The convention $H(0)=0$ excludes zero delay, $T_r-T_t=0$; it does not mean that emissions with $T_t=0$ are excluded at later reception times.

Energetics and work
- Method 1: Continuum energy bookkeeping is natural ($\phi$, $\partial_T\phi$, $\nabla_{\mathbf X}\phi$). Mapping to radial per-hit work needs careful averaging and alignment with the EOM.
- Method 2: Exact potentials for the declared scalar-wave surrogate in free space; gradients give that surrogate's acceleration-like contributions, not automatically the canonical acceleration. Care is needed near $\left|1-\mathbf{n}\cdot\mathbf V_t/c_f\right|\to0$ geometries.
- Method 3: Energetics may be tested via declared $\eta$-mollified potentials $\Phi_\eta$ and work–energy residuals on resolved windows. An impulsive $\eta\to0$ claim requires a separate weak-convergence result with stable root identity.

Numerical stability and well-posedness
- Method 1: CFL constraints specific to the chosen stencil; dispersion/reflection control needed; robust under regularized sources; well posed on grids only under the declared numerical conditions.
- Method 2: Stable as an evaluation formula; computational issues concentrate in robust, multi-root solving and handling near-tangency Jacobians.
- Method 3: Event handling or $\eta$-regularization supplies a candidate numerical chart. Well-posedness still requires the declared history class, root floors, continuation bounds, and regulator-refinement checks.

Computational scaling
- Method 1: Work and storage scale with grid volume, spatial resolution, duration, and the CFL-limited step count.
- Method 2: Work scales with receivers × sample times × transmitters × causal roots, plus the cost of root solving.
- Method 3: Work scales with receivers × transmitters × active roots per step and with retained-history reconstruction. Actual wall time and memory must be profiled for the declared implementation; the scaling statement does not establish a universal cost ranking.

Boundaries, media, and heterogeneity
- Method 1: Natural for comparison media and boundaries—modify effective coefficients such as $c_{\mathrm{eff}}(\mathbf X,T)$, damping, and boundary data without changing the primitive wake speed $c_f$.
- Method 2: Natural only in homogeneous free space; complex media/boundaries require bespoke Green’s functions.
- Method 3: Natural in free space. Media/boundaries need additional modeling (e.g., corridor-level effective rules); not PDE-native.

##### Observables and Inference
- Method 1: Full-field pictures aid intuition and corridor studies but obscure per-hit ambiguity without extra processing.
- Method 2: Clarifies causal timing and geometry at probes; good for inference templates and surrogate-location recasts.
- Method 3: Directly represents the receiver-local acceleration history $\{\mathbf A(T_k)\}$, where $\mathbf A(T_k)$ is the net acceleration vector of a specified receiver at the sampled absolute reception time $T_k$, and $k$ indexes the samples. As explained in [Simulation Perspective](../../../../markdown/aaa/validation/simulations/perspective.md#effective-observables-and-states-quantum-like-layer), a nonzero vector also defines an unoriented inference axis $L(T_k)=\operatorname{span}\{\mathbf A(T_k)\}$, the line through the origin parallel to that vector. The axis is derived from the acceleration record; it is not an independent measurement or a reconstruction of the transmitter ledger. For an isolated contribution, opposite transmitter-ray and polarity assignments can give the same vector; with superposed contributions, the net axis need not coincide with any individual transmitter ray. A zero vector defines no distinguished axis.

Summary (one line each)
- Method 1: Best for whole-field, media, and visualization; poorest fit to per-hit radial-only axioms without translation layers.
- Method 2: Best for exact, pointwise analysis of the scalar-wave surrogate in free space; useful for declared-normalization and sparsely sampled implementation checks.
- Method 3: Native choice for many-architrino and assembly dynamics under the canonical law.

Operational guidance — when to use which method
- Method 1 (PDE): use this for whole-field grid simulations, visualization, and complex media or boundaries; step the wave PDE forward with a smeared source term. Robust when a transmitter slows or stops.
- Method 2 (Path history integral): use this for closed forms, analytic insight, or sparse probe evaluation; enforce the path-history condition $T-T_t=\|\mathbf X-\mathbf X_t(T_t)\|/c_f$ and handle the geometric factor $1-\mathbf{n}\cdot\mathbf V_t/c_f$ in evaluation; solve one root per observer-time pair in slow-motion, more if transmitters move fast.
- Method 3 (Event-driven canonical): use the causal-root acceleration sum for production many-body dynamics. An auxiliary mollified calculation must retain its approximation grade until error control or a recovery argument connects the claimed result to the Master Equation.

#### Advantages and Limitations of the Methods

Method 1 — Time-based PDE (wave equation)
- Pros
  - Propagation at fixed speed $c_f$ in the comparison surrogate; expanding causal wake surfaces emerge automatically.
  - Robust on grids; handles inhomogeneous media, damping, and boundaries.
  - Good for full-field visualization and energy bookkeeping in continuum form.
- Cons
  - Work and storage depend on the three-dimensional grid, required spatial resolution, and CFL-limited time-step count; comparative cost requires measured wall time and memory at matched accuracy on the declared workload.
  - Requires careful numerics to avoid dispersion/reflection; mesh choices can bias results.
  - Mapping grid fields to the radial-only per-hit ODE can add another modeling layer.

Method 2 — Green’s function (path-history integral)
- Pros
  - Exact for the declared scalar-wave comparison problem in homogeneous free space; no grid or time stepping for that surrogate field.
  - Makes causality explicit via path-history times; captures Doppler/Jacobian $1-\mathbf{n}\!\cdot\!\mathbf V_t/c_f$ automatically.
  - Often efficient for field evaluation at a few observation points; useful for analysis and cross-checks, subject to the declared workload.
- Cons
  - Requires root-finding for each receiver-time pair; multiple roots are possible when transmitters outrun wake surfaces.
  - Work depends on the numbers of receivers, reception-time samples, transmitters and causal roots, together with the root-solving and history-reconstruction method; comparative cost requires measured wall time and memory at matched accuracy on the declared workload.
  - Needs careful handling near tangencies (small Jacobians) and in multi-hit/self-hit regimes.

Method 3 — Event-driven radial-transport + per-hit EOM (canonical)
- Pros
  - Directly implements the project’s delayed, radial-only interaction law with constant emission cadence.
  - Natural support for self-hits and superposition; local $1/r^2$ weighting favors nearby coherent roots with all other factors fixed, but does not by itself bound far-root weights, multiplicity, cancellation, or omitted-tail error.
  - Can be numerically lightweight for particle dynamics on a declared workload; supports direct integration of simple-root acceleration, with auxiliary mollified or emission-quadrature calculations under their separate approximation conditions.
- Cons
  - Not derived from the scalar wave equation; global field-energy accounting is indirect (via mollified potentials).
  - Retain the transmitter-side denominator $D_t$ and its derived acceleration weight $W^{\mathrm{acc}}=c_f/|D_t|$ in the causal-root record. On a simple-root branch, the per-hit acceleration contains this weight once. Recording both quantities does not introduce a second multiplier; changing or omitting the prescribed weight changes the Master Equation and cannot be absorbed into a constant calibration of $\kappa$ over histories with varying $D_t$.
  - Accuracy depends on robust causal-root finding and regularization choices in complex multi-hit scenarios.

---

#### Choosing an Evaluation Method

- Use Method 3 as the primary engine for architrino and assembly dynamics. It directly implements radial-only action and constant emission cadence.
- Adopt Method 2 as an analytic comparison instrument for the scalar-wave surrogate. Fix normalization on the stationary-transmitter case, then define and verify any moving-source observable map separately; the wave-potential Jacobian does not automatically become the canonical $W^{\mathrm{acc}}$. Agreement under a declared map is implementation parity rather than an independent oracle.
- Baseline formula (stationary transmitter at origin): with $q(T)\equiv q_0$, $\displaystyle \phi(r,T)=\frac{q_0}{4\pi r}$ since the path-history condition selects $T_t=T-r/c_f$; if $q$ varies, $\displaystyle \phi(r,T)=\frac{q(T-r/c_f)}{4\pi r}$.
- Reserve Method 1 for full-field studies (visualization, media, boundary effects) and for end-to-end tests of numerical stability; it is valuable but unnecessary for routine ODE-based assembly simulations.
- Keep the continuity-form wake definition and per-hit EOM as the canonical statement. Any density-to-potential comparison must declare the operator that maps the $1/r^2$ surface measure to the $1/r$ scalar surrogate, including normalization and boundary conditions.
- Numerical cautions:
  - Always smear $\delta(\mathbf X-\mathbf X_t)$ to a normalized kernel of width $\sigma$ comparable to the grid spacing in PDE runs to avoid grid-scale artifacts.
  - Enforce CFL: choose $\Delta T$ so that $c_f\,\Delta T/\Delta X$ meets the stability bound for the chosen stencil to prevent instability.
  - Path history solving: solve $T-T_t=r(T_t)/c_f$ carefully; near $\|\mathbf V_t\|\approx c_f$, root finding and the factor $1-\mathbf{n}\cdot\mathbf V_t/c_f$ require extra care.
  - Mathematical mollification: a normalized approximate identity may replace the arrival selector $\delta(T-T_t-r/c_f)$, or the distance selector $\delta(r-c_f(T-T_t))$ with the corresponding width conversion and Jacobian, in an explicitly auxiliary calculation. The profile does not assign a physical duration to a wake. Establish approximation error or the regulator-removal limit on the stated domain before drawing a Master Equation conclusion. A profile applied only to $\delta(T-T_t)$ smooths emission timing, not propagation arrival.

The event-driven radial method governs dynamics, the path-history integral checks the declared comparison map, and the PDE supplies whole-field pictures or explicitly modeled comparison media.

#### Evaluation Method Summary
- Model the transmitter through the source term $S(\mathbf X,T)=q(T)\,\delta\!\big(\mathbf X-\mathbf X_t(T)\big)$ (time-based emission density).
- Method 1: generally simplest for grid-based whole-field runs on a declared domain and resolution; wake surfaces emerge at speed $c_f$.
- Method 2: exact path-history formula; contributions occur only when $T-T_t=\|\mathbf X-\mathbf X_t(T_t)\|/c_f$, with amplitude decaying as $1/(4\pi r)$ and a geometric $1-\mathbf{n}\cdot\mathbf V_t/c_f$ factor in evaluation.

The comparison ends at propagation and acceleration-method selection. Particle-penetration, shielding, neutrino, photon, and dark-sector claims require their own assembly records and observer-level instruments; this method note does not assign those outcomes.

#### Sibling Derivation Notes

This note is the hub of the action-energy derivation set. The companion notes develop the individual pieces:

- [Background and Simple Action](../../../../markdown/aaa/validation/simulations/action-energy/background-and-simple-action.md) and [Analytic Baselines](../../../../markdown/aaa/validation/simulations/action-energy/analytic-baselines.md) — starting point and closed-form checks.
- [Causal Set and Delay Geometry](../../../../markdown/aaa/validation/simulations/action-energy/causal-set-and-delay-geometry.md) and [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md) — path-history geometry and its energy bookkeeping.
- [Radial Attraction](../../../../markdown/aaa/validation/simulations/action-energy/radial-attraction.md), [Attraction](../../../../markdown/aaa/validation/simulations/action-energy/attraction.md), and [Like-Polarity Symmetric Repulsion](../../../../markdown/aaa/validation/simulations/action-energy/repulsion.md) — signed two-body cases.
- [Self-energy and Regularization Notes](../../../../markdown/aaa/validation/simulations/action-energy/self-energy.md) and [Self-interaction Switch](../../../../markdown/aaa/validation/simulations/action-energy/self-interaction-switch.md) — self-hit handling.
- [Superposition and Locality](../../../../markdown/aaa/validation/simulations/action-energy/superposition-and-locality.md), [Informational Ambiguity](../../../../markdown/aaa/validation/simulations/action-energy/informational-ambiguity.md), and [Receiver Velocity and Work](../../../../markdown/aaa/validation/simulations/action-energy/receiver-velocity-and-work.md) — multi-source and receiver-side effects.
- [Numerical Recipe and Stability](../../../../markdown/aaa/validation/simulations/action-energy/numerical-recipe-and-stability.md), [Units and Constants](../../../../markdown/aaa/validation/simulations/action-energy/units-and-constants.md), and [Well-posedness and Regularization](../../../../markdown/aaa/validation/simulations/action-energy/well-posedness-and-regularization.md) — implementation and regulator discipline.

### Analytic Baselines

The analytic baselines state the delay differential equations that govern canonical [architrino interactions](../../../../markdown/aaa/foundations/architrino.md), in which earlier emissions contribute acceleration along the transmitter-to-receiver line with transmitter-side weighting. They give exact solutions where those solutions exist, as in the fixed-source case, and state the absence of a known exact solution without introducing approximations for mutual interaction.

#### Models
- Fixed center (one receiver, one stationary transmitter):
  - For unlike polarities, $\sigma_{qq'}=-1$. The causal root is explicit and $D_t=c_f$, so $W^{\mathrm{acc}}=1$ independently of receiver velocity. For radial receiver motion with a prescribed stationary transmitter, the canonical radial equation is $\ddot r=-K/r^2$ with $K=\kappa |q q'|>0$. This is an exact fixed-transmitter attraction baseline for the corrected delayed law; nonradial motion retains the transverse kinematic term in the radial-coordinate equation.
- Two-body mutual interaction (opposite or equal polarities):
  - Coupled DDEs with causal roots $T_t$ defined by $|\mathbf X_i(T)-\mathbf X_j(T_t)|=T-T_t$ ($c_f=1$); per-hit accelerations superpose as $\pm \kappa \epsilon^2 W^{\mathrm{acc}}/r^2$ along the line of action. The terms are acceleration contributions between architrinos; polarity supplies the sign.
  - No exact closed-form solutions are presently known for the coupled DDEs in general.

#### Methodological Priority
- Treat the two-point-potential problem as the canonical first laboratory for the delayed theory.
- Any proposed energy, momentum, virial-like, or kinetic/potential closure claim should be checked here before being generalized to assemblies or Noether sea response arguments.
- In practice this means: solve the fixed-center and symmetric two-body cases first, then ask which familiar ODE identities survive, which acquire delay corrections, and which fail outright.
- For the nontrivial electrino:positrino binary, use the finite-$\eta$ closure packet and canonical residual tuple owned by [Binary Dynamics](../../../../markdown/aaa/dynamics/binary-dynamics.md#two-body-closure-packet-theorem-target), together with the constructive residual definitions in [Delay-Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md). This document does not restate the tuple. Until every owned entry is computed on the same window, regulator, and branch chart, the binary remains an existence candidate rather than a validated closure result.
- The first constructive energy baseline for such a branch is the branch-local work reconstruction
  $$
  U_{b,\mathrm{work}}^{(\eta)}(T)
  =
  U_b(T_\ast)
  -
  \int_{T_\ast}^{T}
  \sum_i
  \mu_{\text{arch}}\,
  \mathbf A_{i,b}^{(\eta)}(T')
  \cdot
  \mathbf V_i(T')\,dT'
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-bf602e9a8aeaade5)

  with the same replacement by $\mu_K(\|\mathbf V_i\|)$ when the primitive kinetic scalar is used. For a circular branch, the period-averaged integrand is $\mu_{\text{arch}}s_b\sum_i\langle A_{i,\eta,b}^{\mathrm{tan}}\rangle_{P_b}$ in the quadratic proxy; under equal-member symmetry this is twice the corresponding per-member contribution.
- The adiabatic consistency check is branch preservation under slow drift. Along a quasi-static path $\gamma:\lambda\mapsto(R(\lambda),s(\lambda),b)$ that does not cross a root-ledger threshold, the work-integral energy change should match the energy difference inferred from the neighboring solved branch family:
  $$
  \Delta_{\mathrm{ad},E}^{2\mathrm{B}}(\gamma)
  =
  \frac{
  \left|
  \Delta_\gamma U_{b,\mathrm{work}}^{(\eta)}
  -
  \left(E_b^{(\eta)}(\lambda_1)-E_b^{(\eta)}(\lambda_0)\right)
  \right|
  }{
  \left|\Delta_\gamma U_{b,\mathrm{work}}^{(\eta)}\right|
  +
  \left|E_b^{(\eta)}(\lambda_1)-E_b^{(\eta)}(\lambda_0)\right|
  +
  \varepsilon
  }
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-e723374df0c8beb5)

  Here $E_b^{(\eta)}(\lambda)$ denotes the candidate interaction or total branch energy, as declared by the comparison, extracted at fixed $\lambda$ with one common reference normalization. The test is valid only while the same signed causal-root ledger persists with positive Jacobian and inactive-root gap floors, and while the evolving history and external-work convention are specified. A jump in the ledger is a bifurcation, not a failure of adiabatic energy consistency.
  - Branch-virial theorem target: separate the kinematic virial identity from the stronger classical potential virial theorem. On a fixed finite-$\eta$ branch chart $b$ over an averaging window $W=[T_a,T_b]$, define the branch virial diagnostic
  $$
  \mathcal{G}_b^{(\eta)}(T)
  =
  \sum_i
  \mu_{\text{arch}}\,
  \mathbf X_i(T)\cdot\mathbf V_i(T)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-1676e7d52ade38b1)

  and the quadratic kinetic bookkeeping scalar
  $$
  T_{\mu,b}^{(\eta)}(T)
  =
  \frac{1}{2}
  \sum_i
  \mu_{\text{arch}}\,
  \|\mathbf V_i(T)\|^2
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-8bc11bdeb4e4414f)

  At finite width $\eta>0$, use the emission-band accounting defined in [Delay-Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md#binary-branch-work-ledger). Each label $T_t$ denotes a band around a reference causal root, and $\mathbf A_{i\leftarrow j}^{(\eta)}(T;T_t)$ is the acceleration contribution integrated over that band. The bands must be disjoint within the modeled emission-history domain. Any contribution from the remaining domain must also be retained; a complete list of roots does not by itself cover a finite-width integral. Before the branch average is formed, retain the band-resolved virial rows
  $$
  V_{i\leftarrow j,T_t}^{(\eta)}(T)
  =
  \mu_{\text{arch}}\,
  \mathbf X_i(T)
  \cdot
  \mathbf A_{i\leftarrow j}^{(\eta)}(T;T_t)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-e5ad6762bf0280ae)

  and the corresponding delivered-power rows
  $$
  P_{i\leftarrow j,T_t}^{(\eta)}(T)
  =
  \mu_{\text{arch}}\,
  \mathbf A_{i\leftarrow j}^{(\eta)}(T;T_t)
  \cdot
  \mathbf V_i(T)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-b5085d10a50323f5)

  for every retained source/root band $T_t\in\mathcal C_{ij,b}^{(\eta)}(T)$. When these bands exhaust the modeled emission-history integral for every contributing pair, the net virial term is the ledger-preserving sum
  $$
  \sum_i
  \mu_{\text{arch}}\,
  \mathbf X_i(T)\cdot\mathbf A_{i,b}^{(\eta)}(T)
  =
  \sum_i
  \sum_j
  \sum_{T_t\in\mathcal C_{ij,b}^{(\eta)}(T)}
  V_{i\leftarrow j,T_t}^{(\eta)}(T)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-7e4ad858f88cfece)

  on the same declared emission-band partition used by the acceleration residual and energy crosswalk. If the root-labeled bands do not exhaust the integral, add the virial and power contributions from the complement explicitly. Thus a small branch-virial residual is meaningful only after transmitter identity, polarity, emission time or band, the applicable acceleration weighting, and delivered power have survived aggregation over the retained records and any complement. For any sufficiently regular modeled trajectory satisfying $d\mathbf V_i/dT=\mathbf A_{i,b}^{(\eta)}$ with the complete modeled acceleration retained, the product rule gives the following finite-window identity. The same identity holds for Master Equation trajectories with that regularity; mollification is not required for its derivation.
  $$
  \left\langle
  2T_{\mu,b}^{(\eta)}
  +
  \sum_i
  \mu_{\text{arch}}\,
  \mathbf X_i(T)\cdot\mathbf A_{i,b}^{(\eta)}(T)
  \right\rangle_W
  =
  \frac{
  \mathcal{G}_b^{(\eta)}(T_b)
  -
  \mathcal{G}_b^{(\eta)}(T_a)
  }{
  T_b-T_a
  }
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-8c35f444d2dc9497)

  The branch-virial closure target is the special bounded or periodic case in which the right-hand side is zero or below the declared tolerance:
  $$
  \mathcal{R}_{\mathrm{vir},b}^{(\eta)}(W)
  =
  \left|
  \left\langle
  2T_{\mu,b}^{(\eta)}
  +
  \sum_i
  \mu_{\text{arch}}\,
  \mathbf X_i(T)\cdot\mathbf A_{i,b}^{(\eta)}(T)
  \right\rangle_W
  \right|
  \le
  \epsilon_{\mathrm{vir}}
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-71d5f0000e02ad98)

  This is not yet the classical potential statement. The reduction to $\langle 2T-pU\rangle=0$ additionally requires a branch-local potential $U_b^{(\eta)}$ whose scale variation is controlled by a homogeneity degree $p$,
  $$
  U_b^{(\eta)}(\lambda\mathbf X)
  =
  \lambda^p U_b^{(\eta)}(\mathbf X)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-81cfa99d0635cea7)

  together with a proof that the same branch acceleration is generated by that potential over $W$. A scale/virial residual that contains zero is therefore diagnostic only until it supplies the same-domain scale generator, homogeneity degree, and branch coordinate needed for this stronger reduction.
- Velocity-regime scope for the branch-virial target:
  - Strict sub-field-speed branch windows are the closest to the classical comparison because nontrivial self-hit roots are excluded only when the strict speed bound covers the full relevant emission-to-reception intervals; delayed partner hits, transmitter-side factors, and transmitter-side acceleration weights still remain in the acceleration term.
  - Field-speed or near-field-speed windows are threshold-sensitive. They require an explicit Jacobian floor, inactive-root gap floor, and unchanged causal-root ledger before the virial residual is meaningful.
  - Super-field-speed history requires the retained self-hit and multi-root rows to be included in $\mathbf A_{i,b}^{(\eta)}(T)$. A speed label alone never certifies the branch; root existence, transversality, transmitter-side acceleration weight, and bounded endpoint virial drift do the work.
- Failure modes:
  - $\mathcal{G}_b^{(\eta)}$ has unbounded secular drift on $W$.
  - The causal-root ledger changes, an inactive-root gap closes, or the Jacobian floor fails.
  - Collision support or the $\eta\to0$ limit is not controlled.
  - No branch-local potential, scale generator, or homogeneity degree is supplied, so the classical potential virial theorem has not been recovered.

Symmetric two-body on a line (single-root benchmark; challenges):
- Let $X_1(T)=+\tfrac{1}{2}r(T)$ and $X_2(T)=-\tfrac{1}{2}r(T)$ with $r(T)>0$ and $c_f=1$. The causal-time condition implies
  $$
  \frac{r(T)+r(T_t)}{2} \;=\; T - T_t,\qquad T_t<T
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-e3608150113cf43c)

  or, writing $\Delta(T)=T-T_t>0$ implicitly,
  $$
  r(T) + r\!\big(T-\Delta(T)\big) \;=\; 2\,\Delta(T)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-beb22c39a4d20983)

- For opposite polarities, under the restrictions of one simple partner root and no admitted self-hit, the relative-coordinate benchmark is the state-dependent DDE
  $$
  \frac{d^2 r}{dT^2} \;=\; -\,\frac{8\,\kappa\,\epsilon^2}{\big(r(T) + r(T-\Delta(T))\big)^2}
  W^{\mathrm{acc}}(T)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-450e0dfa223303b2)

  with $\Delta(T)$ determined by the implicit constraint above. For equal charges, the sign is reversed. This is not the unrestricted exact evaluator: the canonical acceleration sum must include every admitted partner root and every admitted self-hit, with degenerate roots routed outside the simple-root formula. A complete-history root inventory is therefore required before using this reduction as an exact branch update.

##### Integral Form Selecting the Causal Root
- For particle 1, the single-simple-partner-root benchmark may be written
  $$
  A_1(T) \;=\; -\,\kappa\,\epsilon^2 \int_{0}^{\infty}
  \frac{c_f\,\delta\!\big(\lvert X_1(T)-X_2(T-\Delta)\rvert - c_f\Delta\big)\,
  \mathrm{sgn}\!\big(X_1(T)-X_2(T-\Delta)\big)}
  {\lvert X_1(T)-X_2(T-\Delta)\rvert^{2}}\; d\Delta
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-aed5720ddeb2bf44)

  whose evaluation selects the causal delay $\Delta(T)$. The delta change of variables contributes $c_f/\lvert c_f-\hat{\mathbf r}\cdot\mathbf V_2(T-\Delta)\rvert=W^{\mathrm{acc}}$ automatically. Multiplying by another $W^{\mathrm{acc}}$ after evaluating the integral would double-count the transmitter-side Jacobian.

##### Why Closed-Form Solutions Are Unlikely
- The delay is state-dependent: the unknown $r(T)$ appears both in the right-hand side and in the implicit constraint defining $\Delta(T)$, making the problem a nonlinear functional equation rather than an ODE.
- Even linear constant-delay DDEs rarely admit elementary closed forms; state-dependent delays are the technical obstacle to a general exact solution in this treatment. The fixed-center problem is a special case that collapses to an ODE (see [Radial Attraction](../../../../markdown/aaa/validation/simulations/action-energy/radial-attraction.md)).

Solution techniques (toolbox for delayed, radial DDEs):
- Method of steps (constant delays): for problems with fixed delay $\Delta$ and a given history $X(T)=\phi(T)$ on $T\in[-\Delta,0]$, integrate an ODE on successive intervals, using the known past segment on each step.
- State-dependent delay root-tracking: treat $\Delta(T)$ as an algebraic unknown constrained by the causal-time equation (e.g., $r(T)+r(T-\Delta)=2\Delta$). On each step, solve the coupled system with a Newton corrector for $\Delta(T)$; ensures consistency of the delay with the evolving state.
- Collocation / implicit Runge–Kutta with history interpolation: represent the recent history by Hermite/spline polynomials; at each step solve stage equations together with the causal constraint(s), updating a continuous extension of the history.
- Shooting and continuation for periodic motions: pose a boundary-value problem over one period with delay constraints; solve by Newton shooting or collocation and continue solutions via pseudo-arclength. Useful for detecting limit cycles and their stability.
- Spectral-in-time methods: on (quasi-)periodic windows, expand in Fourier/Chebyshev bases; constant delays enter as phase factors, while state-dependent delays are handled by iterating a frozen-delay linearization.
- Stability analysis (qualitative): Lyapunov–Krasovskii and Razumikhin functionals yield sufficient conditions for stability without solving trajectories; applicable to history classes with bounded delays.
- PDE embeddings (transport representation): with the negative history coordinate $\theta\in[-\Delta_{\max},0]$, define the auxiliary history field by $Y(T,\theta)=X(T+\theta)$ and impose $\partial_T Y - \partial_\theta Y = 0$ with boundary $Y(T,0)=X(T)$; discretize in $\theta$ (method of lines). For state-dependent delays, use a moving boundary; aligns with the project’s radial-transport perspective.
- Green’s-function / hit-integral formulations: write per-hit actions as delta-weighted time integrals selecting causal roots; evaluate by robust root-finding and quadrature. This matches the event-driven law used here.
- Measure-driven/event-driven solvers with mollification: replace surface deltas by narrow Gaussians ($\eta>0$), together with a declared separation floor, support exclusion, or controlled core denominator, to obtain a finite-width regularized trajectory on its stated domain. Convergence to the Master Equation as $\eta\to 0$ and work–energy agreement over resolved windows remain separate checks.
- Linear constant-delay benchmarks: for linear DDEs (e.g., $dX/dT = aX + bX(T-\Delta)$) use Laplace transforms/characteristic equations and Lambert W; helpful for validation and step-size/error control, even though the canonical two-body problems here are nonlinear and state-dependent.
- A posteriori error control: use defect/residual of collocation, step halving with history re-interpolation, and event-time error estimates for adaptive step and tolerance selection.
- Fixed-point frameworks: establish local existence/uniqueness by contraction on history spaces $C([-\Delta T_{\max},0])$ (or their mollified variants); use Picard iterations as a solver preconditioner.

#### Results and Limitations
- Precise DDE forms and causal-root conditions for use in analysis and computation.
- Cross-references to sections with receiver-side baseline equations and status notes.
- A minimal benchmark ladder for closure tests:
  - fixed-center ODE recovery,
  - symmetric two-body delayed dynamics,
  - finite-$\eta$ two-body binary closure packet with branch floors and characteristic frequency extraction,
  - work-energy balance on resolved windows,
  - branch-virial residuals where periodic, quasi-periodic, or bounded-drift regimes exist.

### Attraction

Two [unlike architrino polarities](../../../../markdown/aaa/foundations/architrino.md), whose interaction sign is attractive, begin far apart and nearly at rest and remain on their initial line in this one-dimensional comparison. Causal delay enters through each partner's past position, and the example contains no transverse acceleration component.

#### Setup
- Two architrinos with polarities $q_1=-\epsilon$ and $q_2=+\epsilon$.
- Initial velocities $V_1\approx0$, $V_2\approx0$; initial separation $r_0$ is large relative to the declared reference length.
- For all examples, we restrict motion to a single geometrical line.

##### Prescribed Past and Release Convention
- Because the delayed law samples path history, the endpoint values at $T=0$ are not sufficient initial data. For the stationary-release example below, prescribe the past on the required history domain $T\le0$ by $X_1(T)=r_0/2$, $X_2(T)=-r_0/2$, and $V_1(T)=V_2(T)=0$, then release the pair at $T=0$.
- The prescribed past is preparation data rather than a freely evolving equilibrium of the attracting pair. Any finite stored history must cover every emission time used by the causal-root sets; persistence of the reflection symmetry and midpoint rest is conditional on a unique continuation under the stated root rules.

#### Scope and Solvability
- This is a native one-dimensional partner-attraction comparison, not a standard-physics surrogate. It gives a delay differential equation (DDE) formulation and records the solvability status of the resulting delayed evolution.
- Exact analytic solutions are given only where a prescribed history makes a reduction available; no exact closed-form solution is asserted for the fully coupled delayed system.

#### Canonical Delayed-Law Conditions
- Delay enters through the implicit emission times $T_t$ satisfying $\lvert X_1(T) - X_2(T_t)\rvert = T - T_t$ (and its counterpart), with $T$ the native absolute time.
- The rows below retain only mutual partner contributions. They equal the total acceleration only on a declared history chart whose same-transmitter root sets are empty; otherwise the canonical law requires additional same-transmitter sums.
- All per-hit acceleration contributions are radial along the line of action and carry the transmitter-side acceleration weight $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$; $H$ is the Heaviside step with $H(0)=0$, excluding $T_t=T$.

#### Equations of Motion

For the canonical two-body delayed law, set $c_f=1$.
- Definitions:
  - Polarities: $q_1=-\epsilon$ (particle 1), $q_2=+\epsilon$ (particle 2); $\epsilon>0$ is the polarity-unit magnitude.
  - Coupling: $\kappa>0$ is the universal coupling constant; numerical instantiations use normalized wake-speed units with $c_f=1$.
  - Separation: $r(T)=|X_1(T)-X_2(T)|>0$.
- Causal (path-history) times:
  - For receiver $a$, transmitter $b$, and signed delayed separation $s_{ab}(T;T_t)=X_a(T)-X_b(T_t)$, define $g_{ab}(T;T_t)=|s_{ab}(T;T_t)|-(T-T_t)$ and $D_{t,ab}=\partial_{T_t}g_{ab}=1-V_b(T_t)\operatorname{sgn}(s_{ab}(T;T_t))$.
  - On a supplied history domain $I_b$, the strict-past causal roots are $\mathcal{C}_{a\leftarrow b}(T)=\{T_t\in I_b:T_t<T,\ g_{ab}(T;T_t)=0\}$. Thus $\mathcal{C}_2(T)$ and $\mathcal{C}_1(T)$ below are shorthand for the partner sets $\mathcal{C}_{1\leftarrow2}(T)$ and $\mathcal{C}_{2\leftarrow1}(T)$.
- Per-particle accelerations (sum over all causal roots if multiple exist):
  $$
  A_1(T)
  \;=\;
  \sum_{T_t\in\mathcal{C}_2(T)}
  -\,\kappa\,\epsilon^2\,W_{12}^{\mathrm{acc}}(T;T_t)\frac{\mathrm{sgn}\!\big(X_1(T)-X_2(T_t)\big)}{r_{12}^2},
  \quad
  r_{12}=\big|X_1(T)-X_2(T_t)\big|
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-21b743159cf3e3b1)

  $$
  A_2(T)
  \;=\;
  \sum_{T_t\in\mathcal{C}_1(T)}
  -\,\kappa\,\epsilon^2\,W_{21}^{\mathrm{acc}}(T;T_t)\frac{\mathrm{sgn}\!\big(X_2(T)-X_1(T_t)\big)}{r_{21}^2},
  \quad
  r_{21}=\big|X_2(T)-X_1(T_t)\big|
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-2c5b3d8a9fb366b7)

  Here $\sigma_{q_2 q_1}=\sigma_{q_1 q_2}=-1$ (unlike polarities attract), $W_{ab}^{\mathrm{acc}}=c_f/\lvert D_{t,ab}\rvert$ is the transmitter-side acceleration weight on the corresponding root, and $\mathrm{sgn}(\cdot)$ denotes the sign function. The displayed causal-root rows apply on a finite complete simple-root chart with $r_{ab}>0$ and $|D_{t,ab}|\ge\delta_D>0$ for every admitted root. If a declared distance or derivative floor fails, stop using this chart and reassess its applicability; failure of a chosen positive floor alone does not establish a singular root. Continuation requires a justified chart extension or, at a genuine singular event, an applicable continuation analysis with the required history and boundary data. A finite-width approximation is an auxiliary equation whose results apply to the Master Equation only through the required recovery argument.

##### Relative-Coordinate Delay Equation
- Define $r(T)=X_1(T)-X_2(T)>0$. Then $s_{12}(T;T_t)=X_1(T)-X_2(T_t)$ and $s_{21}(T;T_t)=X_2(T)-X_1(T_t)$ are the signed delayed separations, with $r_{12}=|s_{12}|$ and $r_{21}=|s_{21}|$. Subtracting the two per-particle rows gives
  $$
  \frac{d^2r}{dT^2}\;=\;A_1(T)-A_2(T)
  \;=\;
  -\,\kappa\,\epsilon^2\sum_{T_t\in\mathcal{C}_2(T)}W_{12}^{\mathrm{acc}}(T;T_t)\frac{\mathrm{sgn}\!\big(s_{12}(T;T_t)\big)}{r_{12}^2}
  +\,\kappa\,\epsilon^2\sum_{T_t\in\mathcal{C}_1(T)}W_{21}^{\mathrm{acc}}(T;T_t)\frac{\mathrm{sgn}\!\big(s_{21}(T;T_t)\big)}{r_{21}^2}
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-770f081643146eb7)

  with the two absolute distances fixed by their respective causal-root conditions. For an ordered symmetric history with $X_1>0>X_2$, the first signed separation is positive and the second is negative, so both displayed terms are negative and the instantaneous separation accelerates inward. No exact closed-form solution is presently known for the coupled DDE system.

##### Nonlinear History-Anchored Form
  $$
  \mathbf A_1^{(2\to1)}(T)\;=\;-\,\kappa\,\epsilon^2\,W_{12}^{\mathrm{acc}}\,
  \frac{\mathbf X_1(T)-\mathbf X_2\!\big(T_t^{(2\to 1)}\big)}{\big\|\mathbf X_1(T)-\mathbf X_2\!\big(T_t^{(2\to 1)}\big)\big\|^3},
  \qquad
  \mathbf A_2^{(1\to2)}(T)\;=\;-\,\kappa\,\epsilon^2\,W_{21}^{\mathrm{acc}}\,
  \frac{\mathbf X_2(T)-\mathbf X_1\!\big(T_t^{(1\to 2)}\big)}{\big\|\mathbf X_2(T)-\mathbf X_1\!\big(T_t^{(1\to 2)}\big)\big\|^3}
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-4c0bb2e2964b4da3)

  These are per-root partner contributions, with attachment points at the partners’ path-history locations. The total partner acceleration is obtained by summing these expressions over the corresponding causal-root sets; linearizations and small-parameter expansions are intentionally omitted.

##### Central-origin kinematics
For the ordered one-dimensional chart $X_1(T)>X_2(T)$, define the signed separation below and stop using this chart if the ordering is lost. Choose a fixed origin at the geometric midpoint. With equal-magnitude polarities and a fully reflection-symmetric prescribed history, this midpoint remains at rest by symmetry provided the delayed problem has a unique continuation.
- Define the separation
  $$
  r(T) \equiv X_1(T) - X_2(T) > 0
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-7e10678a75233e78)

  Positions relative to the central origin are then
  $$
  X_1(T) = \tfrac{1}{2}\,r(T),\qquad
  X_2(T) = -\,\tfrac{1}{2}\,r(T)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-4c4fa207618fc9e4)

- Velocities follow by differentiation:
  $$
  V_1(T) = \frac{dX_1}{dT}
  = \tfrac{1}{2}\,\frac{dr}{dT},
  \qquad
  V_2(T) = \frac{dX_2}{dT}
  = -\,\tfrac{1}{2}\,\frac{dr}{dT}
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-67a4cf4a320971d3)

- Endpoint values at release (for the prescribed stationary past above):
  $$
  X_1(0)=\tfrac{r_0}{2},\quad
  X_2(0)=-\tfrac{r_0}{2},\quad
  V_1(0)=V_2(0)=0
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-e0defb4c22d7efd2)

#### Results and Limitations
- The equations and causal-root definitions above specify the native partner-attraction comparison on its declared history chart; a complete computational treatment must also account for any admitted same-transmitter roots.
- Solvability status: no closed-form solution is supplied for the fully coupled delayed system. Numerical integration requires complete-history coverage, robust root-finding, and event-aware stepping; no evolved stability, collision, caustic, or conservation result is claimed here.

### Background and Simple Action

An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a primitive pointlike carrier with one of two polarities and no primitive mass property. It emits a causal wake: expanding spherical surfaces centered on its earlier positions. Its acceleration is the sum of contributions from earlier emissions whose surfaces reach its current position. “Simple action” here names this causal response; it does not identify a scalar functional whose variation has been proved to generate the motion.

The background is fixed absolute time times Euclidean space. Free paths are straight. Accelerations come only from delayed causal hits, with line-of-action direction and transmitter-side acceleration weight, never from background curvature.

#### Dynamical Geometry

The arena is [absolute time](../../../../markdown/aaa/foundations/absolute-time.md), a common time coordinate $T$, together with the [Euclidean void](../../../../markdown/aaa/foundations/euclidean-void.md), ordinary three-dimensional space: $\mathcal{M}=\mathbb{R}\times\mathbb{R}^3$. Each simultaneity slice $\Sigma_T=\{T\}\times\mathbb{R}^3$ is the spatial snapshot at time $T$ and carries the flat spatial metric $h_{ij}=\delta_{ij}$, the identity matrix in Cartesian coordinates.

A worldline $\mathbf X(T)$ records position through absolute time; its velocity is $\mathbf V(T)=d\mathbf X/dT$ and its acceleration is $\mathbf A(T)=d^2\mathbf X/dT^2$. In the absence of interaction, $\mathbf A=\mathbf0$, so the path is uniform and straight as time advances. This is the free-motion postulate in the fixed background, not a conclusion about geometry reconstructed by physical observers.

#### Causal Roots and Their Weights

Let $o$ label a transmitter and $o'$ a receiver. At reception time $T_r$, a wake emitted at $T_t<T_r$ has radius $c_f(T_r-T_t)$, where $c_f>0$ is its fixed propagation speed in the Euclidean void. Its center remains at $\mathbf X_o(T_t)$. A causal root is an emission time satisfying
$$
\|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|=c_f(T_r-T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a8349ac32e45787a)

The equation selects the part of the transmitter's path history that reaches the receiver now. Write $r(T_r;T_t)=\|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|$ for their separation. At a noncoincident hit, the outward surface normal is
$$
\hat{\mathbf{r}}
=
\frac{\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)}
{\|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a7da923f089a140d)

The per-hit acceleration is collinear with this radius from emission point to receiver; the polarity sign determines its orientation. No cross product or right-hand-rule term enters the primitive rule.

Define the causal support function $g(T_r;T_t)=r(T_r;T_t)-c_f(T_r-T_t)$. On differentiable histories with $r>0$, at a simple root where $\partial_{T_t}g\ne0$, differentiation gives
$$
\begin{aligned}
D_t&=\partial_{T_t}g
=c_f-\hat{\mathbf r}\cdot\mathbf V_o(T_t),\\
D_r&=-\partial_{T_r}g
=c_f-\hat{\mathbf r}\cdot\mathbf V_{o'}(T_r),\\
\frac{dT_t}{dT_r}&=\frac{D_r}{D_t},
\qquad
W^{\mathrm{acc}}=\frac{c_f}{|D_t|}.
\end{aligned}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-64ee29567fb2e6aa)

Here $D_t$ is the transmitter-time derivative at fixed reception time; a simple root has $D_t\ne0$. The receiver factor $D_r$ gives the signed root-playback rate through $dT_t/dT_r$: differentiating $g(T_r;T_t(T_r))=0$ yields $-D_r+D_t\,dT_t/dT_r=0$. Both factors have speed units. The dimensionless acceleration weight $W^{\mathrm{acc}}$ describes how emission times bunch at a received root, whereas playback describes how that root moves as reception time advances.

#### Regular History Domain

Fix a finite member set, reception interval $[T_0,T_1]$, and retained history depth $h>0$, with compatible continuously differentiable position histories on $[T_0-h,T_1]$. For each ordered transmitter-receiver pair, the retained root set is
$$
\mathcal C_{o'\leftarrow o}(T_r)
=\{T_t\in(T_r-h,T_r):g(T_r;T_t)=0\}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6e68e862aa5efb32)

The regular formula below assumes a uniformly finite count of these roots, positive separation $r\ge d_{\min}>0$, a transmitter-Jacobian floor $|D_t|\ge d_t>0$, and positive delay margins from both retained endpoints. Here $d_{\min}$ is a length floor and $d_t$ is a speed floor. A retained branch chart is the record of those roots and their continued identities over the reception interval. Its all-root account requires existence and uniqueness in the active-root neighborhoods and positive bounds on $|g|$ over the remaining retained domain outside the declared endpoint exclusions. Naming a root or observing $D_t\ne0$ does not establish that account.

Self-hits use $o=o'$ and satisfy the same regular conditions. Strict delay excludes the zero-delay self coincidence; it supplies no continuation through its birth. At a caustic, where $D_t=0$, or at a separation-floor or endpoint-margin failure, the regular formula ceases to apply. Continuation requires a justified chart extension or, at a genuine singular event, an applicable continuation analysis with the required history and boundary data; see the [Master Equation branch chart](../../../../markdown/aaa/dynamics/master-equation.md#branch-chart-closure-object). No finite-width prescription or singular-limit theorem is defined here.

These assumptions describe a retained calculation. Equality with the full history law additionally requires the omitted total contribution to vanish. Otherwise, an account of excluded endpoint neighborhoods, older emissions, and transmitters outside the retained member set must supply a declared truncation bound for the resulting approximation. The finite root set alone proves no delayed-history completeness or assembly stability.

#### Continuous Emission and Acceleration

The [constant-time emission postulate](../../../../markdown/aaa/foundations/architrino.md#constant-time-emission-measure-postulate) assigns equal signed measure to equal absolute-time emission intervals. Let $q_o$ be the fixed signed polarity amplitude of transmitter $o$. In the [Master Equation normalization](../../../../markdown/aaa/dynamics/master-equation.md#autonomous-emission-labeled-wake-transport), the emission interval $dT_t$ carries measure $d\mu_o=c_fq_o\,dT_t$. On its sphere of radius $R=c_f(T_r-T_t)>0$, the area density is
$$
\varrho_{o,T_t}^{\mathrm{surf}}(T_r)
=\frac{d\mu_o}{4\pi R^2}
=\frac{c_fq_o\,dT_t}{4\pi R^2}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9c165fd0ccf57a2d)

Here $\varrho^{\mathrm{surf}}$ is signed measure per surface area, and $4\pi R^2$ is that area. Integrating it over the sphere returns $d\mu_o$, not a full $q_o$ assigned independently to every member of a continuous family. This is a kinematic measure convention; it derives neither an energy current nor momentum transport.

At fixed reception time, the Dirac distribution $\delta(g)$ selects the emission roots. For a continuous scalar or vector factor $f(T_t)$ on the regular retained domain, changing variables from $T_t$ to $g$ separately around each simple root gives
$$
c_f\int_{(T_r-h,T_r)} f(T_t)\,\delta(g(T_r;T_t))\,dT_t
=\sum_{T_t\in\mathcal C_{o'\leftarrow o}(T_r)}
\frac{c_f f(T_t)}{|D_t(T_r;T_t)|}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ca9a7334a66b7f31)

The integral is over the open retained interval; neither endpoint, including zero-delay self coincidence, contributes. The absolute derivative occurs because each root contributes its positive integration measure regardless of the sign of $D_t$. This single emission-time collapse supplies $W^{\mathrm{acc}}$ once. The inverse-square factor comes from surface area; the playback ratio $D_r/D_t$ supplies no additional instantaneous strength.

With the radial-response postulate, the [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form) restricted to this retained domain is
$$
\mathbf A_{o'}^{\mathrm{ret}}(T_r)
=\sum_o\sum_{T_t\in\mathcal C_{o'\leftarrow o}(T_r)}
\kappa\,\sigma_{oo'}|q_oq_{o'}|
\frac{W^{\mathrm{acc}}(T_r;T_t)}{r^2(T_r;T_t)}
\hat{\mathbf r}(T_r;T_t).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-817cee980597181e)

Here $\mathbf A_{o'}^{\mathrm{ret}}$ is the retained acceleration, the outer sum runs over the declared transmitters, $q_{o'}$ is the receiver's signed polarity amplitude, $\sigma_{oo'}=\operatorname{sign}(q_oq_{o'})$, and $\kappa>0$ is the coupling constant with geometric normalization such as $1/(4\pi)$ absorbed. The geometry and weight in each summand use that ordered pair. The product $\kappa|q_oq_{o'}|$ has acceleration-times-area units. Like polarities give $\sigma_{oo'}=+1$, directed away from the emission point; unlike polarities give $-1$, directed toward it. Each distinct ordered root contributes once, including any admitted self-root.

The derivative and root-collapse identities are derived on the declared regular domain. The constant-emission and radial-response rules are substrate postulates used by this acceleration law; the identities do not independently prove those postulates.

#### Persistent Hits and the Meaning of Action

A simple causal root can persist over a whole reception interval. In normalized wake-speed units $c_f=1$, prescribe $\mathbf X_o(T)=(0,0,0)$ and $\mathbf X_{o'}(T)=(1,0,0)$. Then $T_t=T_r-1$, $D_t=D_r=1$, and $W^{\mathrm{acc}}=1$ at every reception time whose retained window contains that root. The law assigns the same nonzero per-hit acceleration throughout the interval. This derived prescribed-history example tests temporal support; the stationary pair is not asserted to solve the coupled motion equations or to be an equilibrium.

Thus a hit names a contribution at a receiver event, not necessarily an isolated pulse. Tracking root births or departures as numerical events does not make motion inertial between them. Motion is inertial on an interval only when the total acceleration vanishes throughout it, either because there are no active contributions or because their vectors cancel. A finite impulse means a velocity change $\Delta\mathbf V=\int\mathbf A\,dT_r$ over a specified interval with an established integral; its existence through a singular transition requires a separate argument.

The [Causal Action Functional](../../../../markdown/aaa/dynamics/causal-action-functional.md) defines a scalar history-comparison statistic, distinct from a proved variational generator. Variational closure would require a functional whose complete variation, including receiver and transmitter appearances, admitted self-history, and endpoint terms, reproduces the same acceleration law. An independent energy or conservation account must also use the same histories and boundaries, as specified in [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md#accepted-construction-routes). Those obligations remain open; continuous wake geometry and the regular root sum do not settle them.

### Causal Set and Delay Geometry

An [architrino](../../../../markdown/aaa/foundations/architrino.md) emits causal wake surfaces that expand from its emission positions at the fixed speed $c_f>0$. Let $o$ label the transmitter and $o'$ the receiver, with paths $\mathbf X_o(T)$ and $\mathbf X_{o'}(T)$ in the Euclidean void, parametrized by absolute time $T$. At a fixed reception time $T_r$, the kinematic causal set contains the earlier emission times $T_t$ whose wake surfaces reach the receiver:

$$
\mathcal{C}_o(T_r)
=
\big\{\,T_t<T_r\mid \|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|=c_f(T_r-T_t)\,\big\}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9435e7c724a2ce9d)

Here $\|\cdot\|$ is Euclidean distance, and the receiver label is suppressed in $\mathcal C_o$. A finite retained history restricts this set to the declared searched interval; an empty set on that interval says nothing about omitted history. Numerical instantiations use $c_f=1$, while the symbolic equations retain its dependence.

Membership nominates a candidate root. An ordinary acceleration contribution additionally requires the [Master Equation's branch conditions](../../../../markdown/aaa/dynamics/master-equation.md#conventions-and-exclusions): positive delay and controlled separation, a nonzero transmitter-side root derivative with controlled acceleration weight, complete active-root accounting and exclusions for inactive roots, and the applicable self-hit and event conditions. A degenerate root or an interval of roots cannot be inserted into an ordinary finite branch sum. This chapter derives kinematic facts; it does not certify a complete acceleration ledger or its evolution.

The term `causal set` here means only this delayed interaction set in absolute time and the Euclidean void. It does not establish the recovery of an observer-level causal order or metric. Those remain separate derivation targets.

#### Geometry of Delay and Roots

Define the delay $\Delta=T_r-T_t$, the separation $r=\|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|$, and the root function $F(T_t;T_r)=r-c_f\Delta$. A causal root satisfies $F=0$ with $\Delta>0$. The receiver lies on the forward causal wake surface of radius $c_f\Delta$ centered at the transmitter's emission position $\mathbf X_o(T_t)$. Equivalently, the emission position lies on a backward sphere of the same radius centered at the receiver's reception position. The latter is a geometric way to search the history; the wake itself expands from the emission position.

##### Local Branches and Root Existence

Suppose both paths are $C^1$, meaning continuously differentiable, near a specified positive-delay root $(T_{t,*},T_{r,*})$. At positive range define the unit direction $\hat{\mathbf r}=(\mathbf X_{o'}(T_r)-\mathbf X_o(T_t))/r$ and the transmitter velocity $\mathbf V_o=d\mathbf X_o/dT$. Differentiation gives $D_t\equiv\partial_{T_t}F=c_f-\hat{\mathbf r}\cdot\mathbf V_o(T_t)$. A root is simple, or transverse, when $D_t\ne0$: changing emission time crosses the zero of $F$ with nonzero slope. The implicit function theorem then gives a unique local $C^1$ branch $T_t(T_r)$. Continuity allows the neighborhood to be chosen with $r\ge r_{\min}>0$, $\Delta\ge\Delta_{\min}>0$, and $|D_t|\ge d_{\min}>0$, where the three minima are fixed positive bounds. Higher smoothness requires correspondingly smoother paths. Local sub-field speed is sufficient for $D_t>0$; it is not necessary for a simple root.

For a $C^1$ transmitter history with $\|\mathbf V_o\|<c_f$ throughout a connected searched interval, there is at most one root at fixed $T_r$. To see why, take two emission times $s_1<s_2$. The reverse triangle inequality gives $F(s_2;T_r)-F(s_1;T_r)\ge c_f(s_2-s_1)-\|\mathbf X_o(s_2)-\mathbf X_o(s_1)\|>0$, since the path length between those times is less than $c_f(s_2-s_1)$. Thus $F$ is strictly increasing, including where the distance derivative is undefined. Existence needs an additional condition: on a closed bracket $[a,b]$ with $b<T_r$, continuity and $F(a;T_r)\le0\le F(b;T_r)$ give exactly one root. For example, with $c_f=1$, $T_r=0$, a fixed receiver at the origin and a stationary transmitter at distance two, $F(s;0)=2+s$ has no root on $[-0.5,-0.1]$; its root is $s=-2$.

These are derived local-branch and interval root-count results. They neither enumerate roots outside the searched interval nor provide continuation through a singular event. Two roots on an interval satisfying the strict speed hypothesis would contradict the monotonicity proof.

##### Field-Speed and Super-Field-Speed Multiplicity

Multiple emission times at one fixed reception event require the transmitter history to reach or exceed $c_f$ somewhere on the interval between those emission times. Looping alone does not defeat the strict sub-field-speed proof. Equality can produce a characteristic family, meaning a nonisolated interval of roots: with $c_f=1$, $T_r=0$, a unit vector $\mathbf e$, and the prescribed same-transmitter path $\mathbf X_o(s)=-s\mathbf e$ on $[-2,0]$, every $s\in[-2,0)$ satisfies $F(s;0)=0$ and $D_t=0$. These are not ordinary simple branches. Super-field-speed motion permits loss of monotonicity and folds, where isolated roots meet at a zero derivative, but does not guarantee a root. The same-transmitter path $\mathbf X_o(s)=-2s\mathbf e$ on $[-2,0]$ has speed two and $F(s;0)=-s>0$ for every $s<0$ in that interval.

For a self-root, $o'=o$, the emission-to-reception interval imposes a stronger restriction. If $\|\mathbf V_o\|\le c_f$ throughout that interval, the root equality forces $c_f\Delta=\|\int_{T_t}^{T_r}\mathbf V_o(s)\,ds\|\le\int_{T_t}^{T_r}\|\mathbf V_o(s)\|\,ds\le c_f\Delta$. Equality throughout, with a $C^1$ path, requires constant velocity $c_f\hat{\mathbf r}$ along the entire straight chord. Every intermediate emission is then also a root and $D_t=0$. Consequently a simple positive-delay self-root requires a strict super-field-speed segment somewhere between emission and reception. This is a necessary history condition, not a sufficient existence criterion or a restriction on current receiver speed. The [self-hit condition](../../../../markdown/aaa/dynamics/master-equation.md#self-hit-condition) gives a prescribed straight, variable-speed example; dynamical realization still requires the complete acceleration record.

##### Singular Cases and Continuation

The strict inequality $T_t<T_r$ excludes the instantaneous diagonal. It is consistent with the [Master Equation's Heaviside endpoint convention](../../../../markdown/aaa/dynamics/master-equation.md#conventions-and-exclusions), $H(0)=0$, where $H$ is one for positive delay and zero for nonpositive delay. At an exact causal root, $r=c_f\Delta$ and $c_f>0$ imply that $r=0$ occurs only at $\Delta=0$, outside the set. This conclusion follows directly from the root equality.

Endpoint exclusion supplies no transition law. Passage through a fold, a nonisolated positive-delay family, or a root born at the excluded diagonal requires a separate rule specifying the outgoing history and root census. Mollification, the replacement of a zero-thickness wake surface by a finite-width kernel, also requires declared positive-delay support, near-origin control, and a verified limit for that kernel and geometry. A finite sample or a chosen value of $H(0)$ does not establish such a limit. These continuation and regularization obligations remain open here; the local branch theorem stops when its hypotheses fail.

##### Outrunning One's Own Wake: A Speedboat Analogy
Picture an idealized speedboat laying down circular ridges at constant emission cadence, each centered at the boat's position when emitted and expanding at a fixed speed $c_w$. This is a geometric analogy, not a model of water dynamics. If the boat stays strictly slower than $c_w$ throughout an emission-to-reception interval, its displacement is less than the ridge radius, so it cannot meet that ridge again. A faster segment followed by slowing or turning makes a later crossing possible without guaranteeing it. In the intended self-hit comparison, an admitted crossing contributes outward acceleration along the radius from the earlier emission position. The analogy's crossing geometry alone does not calculate an acceleration.

The constant emission cadence is distinct from the spacing encountered at reception. Transmitter motion determines the arriving acceleration weight $W^{\mathrm{acc}}=c_f/|D_t|$ on a simple branch. Receiver motion enters the signed root-playback derivative $dT_t/dT_r=D_r/D_t$, where $D_r=c_f-\hat{\mathbf r}\cdot\mathbf V_{o'}(T_r)$ and $\mathbf V_{o'}=d\mathbf X_{o'}/dT$. This identity follows by differentiating $F(T_t(T_r);T_r)=0$, for which $\partial_{T_r}F=-D_r$. Playback describes the order and rate at which emission history is encountered; it supplies no second instantaneous acceleration multiplier.

##### Four Successive Crossings as a Prescribed-Path Proposal

The following maneuver is a guessed construction within the analogy. It describes a target of four successive reception events, not four simultaneous roots of one fixed $\mathcal C_o(T_r)$.

1. Sprint above $c_w$ and mark four distinct emission times. The ridges have different emission centers along the track; they are not concentric.
2. Let each ridge expand from its own center with radius $c_w$ times its elapsed age. Ridge spacing depends on the emission times and path.
3. Turn or slow along a smooth return path toward the earlier track. A turn shape alone does not determine which ridges are crossed or in what order.
4. Seek four distinct reception times $T_{r,k}$ paired with the marked emission times $T_{t,k}<T_{r,k}$, for $k=1,2,3,4$. Each pair must satisfy its own distance-delay equality. Each reception event has its own full root set, which may contain additional roots.
5. To establish the proposed pattern in the architrino geometry, supply the $C^1$ path with $c_f=1$, all eight times, positive ranges, nonzero transmitter derivatives, and a complete root census at each reception event. For transverse crossings of the four marked ridges, also require $D_r\ne0$ at each event, since the derivative with respect to reception time at fixed emission is $-D_r$. This distinguishes a crossing from tangency or riding and is specific to this proposed pattern; it is not an additional acceleration multiplier. To establish admitted self-hit contributions, also supply the applicable branch and acceleration-weight controls. No such four-event record is supplied here.

Failure of any of the four proposed root equalities would reject that candidate maneuver. Without a strict super-field-speed segment, the simple self-hit pattern is excluded by the interval argument; exact-speed motion can instead give the degenerate characteristic family. Even a verified prescribed path would establish only its kinematics and declared branch properties. Realization by the delayed dynamics, stability, and any physical interpretation require separate evidence.

### Delay Dynamics Energy

This chapter isolates the energy problem created by [causal-delay dynamics](../../../../markdown/aaa/foundations/architrino.md), in which an architrino is accelerated by earlier emissions whose expanding wakes reach it at the current time. It states what kind of energy object the substrate law is allowed to use before later chapters invoke conservation, no-runaway arguments, event ledgers, or Noether sea exchange.

The core warning is simple: time-translation invariance of a state-dependent delay equation does not by itself supply the familiar local Noether energy of finite-dimensional mechanics. In $\mathbb{A}\mathbb{A}\mathbb{A}$, any term written as $E_{\text{wake}}$ must be constructed from the same causal-history law, regularization, branch chart, and boundary convention that generate the acceleration contribution. Otherwise it is a diagnostic label, not a conserved charge.

#### Energy Construction Problem

Fix a finite retained system over an absolute-time window $W=[T_a,T_b]$, a fixed spatial window $\Omega\subset\Sigma_T$ when boundary flux is relevant, memory depth $0 < H_{\mathrm{hist}} < \infty$, causal-wake-surface width $\eta > 0$, optional core cutoff $\epsilon_c > 0$, and branch chart
$$
\mathfrak{B}(\Gamma,\mathcal{S};H_{\mathrm{hist}},\eta,\epsilon_c)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4bb181a0010ce0c0)

for the same active causal roots used by the [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md). Here $\Sigma_T$ is the Euclidean spatial slice at absolute time $T$, $\Gamma$ is the admitted history domain, and $\mathcal S$ labels the retained branch family. A causal root is an emission time whose expanding wake reaches a specified receiver; the branch chart records those roots, their identities, and the conditions under which they remain admissible. The retained history at time $T$ is the segment
$$
X_T
=
\left\{
\mathbf X_a(T+\theta),
\mathbf V_a(T+\theta),
q_a
:
a\in A_\Omega,\,
-H_{\mathrm{hist}}\le\theta\le0
\right\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3a71609f8761a10f)

with any excluded contributions, endpoint conventions, and boundary crossings recorded explicitly. Here $\mathbf X_a$, $\mathbf V_a=d\mathbf X_a/dT$, and $q_a$ are position, velocity, and polarity; $A_\Omega$ is the finite index inventory needed by the window. The kinetic sum includes the members inside $\Omega$ at the evaluation time, and crossings change that sum through mechanical transport. The retained depth is $H_{\mathrm{hist}}$ throughout this chapter; it corresponds to $h$ in the Master Equation. A strict replay margin, when needed, is separate data rather than a second name for that depth.

A history-only delay energy is a construction target of the form
$$
E_{\mathrm{delay}}^{(\eta)}[X_T;\mathfrak{B},\Omega]
=
K_{\mu}^{(\eta)}(T)
+
E_{\text{wake},\mathfrak{B}}^{(\eta)}(T)
+
E_{\mathrm{sea},\Omega}^{(\eta)}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0b89f3a69cbb51f2)

where $K_{\mu}^{(\eta)}(T)=\sum_{a:\mathbf X_a(T)\in\Omega}\tfrac12\mu_{\text{arch}}\|\mathbf V_a(T)\|^2$ is the chosen quadratic kinetic bookkeeping proxy, $E_{\text{wake},\mathfrak{B}}^{(\eta)}$ is the causal-history interaction contribution, and $E_{\mathrm{sea},\Omega}^{(\eta)}$ is included only when retained Noether sea degrees of freedom are part of the window. The universal coefficient $\mu_{\text{arch}} > 0$ sets bookkeeping units and is not physical architrino mass. The Noether sea is the ambient assembly population; any reduced sea state not determined by $X_T$ is additional input to this functional. Its degrees of freedom must not also be counted in the explicit kinetic and wake sums. None of these terms is allowed to absorb an unreported boundary flux or unresolved reaction channel. This decomposition defines the desired input and accounting structure, not an established energy functional of the Master Equation.

Observer-level gravitational potential energy is therefore a comparison construct, not a fourth primitive term. When a Newtonian or general-relativistic benchmark writes a gravitational-potential term, this chapter must not carry that term into an $\mathbb{A}\mathbb{A}\mathbb{A}$ action as a primitive. Over a declared window it has to be reconstructed on the same branch chart from the existing packet: $K_{\mu}^{(\eta)}$, $E_{\text{wake},\mathfrak{B}}^{(\eta)}$, any retained $E_{\mathrm{sea},\Omega}^{(\eta)}$, and the boundary-flux row required by finite-window balance. Until that reconstruction is supplied, the gravitational potential remains an effective comparison label rather than an action-level energy.

#### Accepted Construction Routes

The action-boundary route proposes an interaction charge, the work-integral route reconstructs an interaction entry along a supplied trajectory, and the boundary-flux route balances or reconstructs the total retained energy over a finite window. These are distinct constructions. Agreement requires a derivation on the same history, branch, regulator, and boundary convention; naming the routes does not establish a common conserved energy.

##### Action-Boundary Route

An action is a scalar functional of paths; a time-translation boundary charge must follow from its complete variation, including the endpoints. The candidate in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#action-level-wake-energy-functional-at-a-time-boundary) uses the convention that the interaction enters the action with an outer factor $-1/2$. In the unmollified, positive-separation form its kernel is
$$
\mathcal K_{ij}^{E}(T_1,T_t)
=\mu_{\text{arch}}\kappa\,\sigma_{ij}|q_iq_j|
\Theta(T_1-T_t)\frac{\delta(\widetilde g_{ij})}{r_{ij}},
\qquad
\widetilde g_{ij}=T_1-T_t-\frac{r_{ij}}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d2cf70d4831f7c61)

Here $T_t$ is emission time, $T_1$ is reception time, $r_{ij}=\|\mathbf X_i(T_1)-\mathbf X_j(T_t)\|$, $\kappa > 0$ is the coupling, and $\sigma_{ij}=\operatorname{sgn}(q_iq_j)$ supplies the polarity sign. The causal step $\Theta$ excludes nonpositive delay, including the coincident self endpoint, and $\delta$ is the time-normalized delta distribution. The kernel has bookkeeping energy per time units. A regularized kernel $\mathcal K_{ij,\mathfrak B}^{E,\eta}$ must retain this normalization, the same branch selection, and any declared core convention. Since $\eta$ measures a distance gap, its corresponding width in $\widetilde g_{ij}$ is $\eta/c_f$; the two widths cannot be substituted without their change-of-variable normalization.

For a fully specified continued path record $\mathcal X$, the untruncated candidate is
$$
E_{\text{wake,act},\infty}^{(\eta)}[\mathcal X;T]
=
-\frac{1}{2}
\sum_{i,j}
\int_{-\infty}^{T}dT_t
\int_T^\infty dT_1\,
\partial_{T_1}
\mathcal{K}_{ij,\mathfrak{B}}^{E,\eta}(T_1,T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b18404360b9e9267)

when the integral exists. The branch convention here must be extended over the entire integration domain. The minus sign matches the owner kernel: when its future endpoint contribution vanishes, integrating $\partial_{T_1}\mathcal K^E$ gives $-\mathcal K^E(T,T_t)$, so the outer minus sign gives a positive static like-polarity pair contribution. This checks the candidate's convention; it does not prove that the action generates the Master Equation.

The expression requires past emissions and future receptions outside $X_T$. A finite-depth approximation makes that additional data explicit:
$$
E_{\text{wake,act},H_{\mathrm{hist}}}^{(\eta)}[\mathcal X;T]
=-\frac12\sum_{i,j}\int_{T-H_{\mathrm{hist}}}^{T}dT_t
\int_T^{T_t+H_{\mathrm{hist}}}dT_1\,
\partial_{T_1}\mathcal K_{ij,\mathfrak B}^{E,\eta}(T_1,T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3e12b755b7ba158c)

This restriction keeps crossing links with $0 < T_1-T_t\le H_{\mathrm{hist}}$. It requires a declared continuation on $[T,T+H_{\mathrm{hist}}]$ as well as the retained past. It is a truncated candidate boundary integral, not a derivation of the boundary charge of a truncated action. Define the omitted-tail entry, when the global candidate exists, by $\mathcal T_{E,H_{\mathrm{hist}}}^{(\eta)}(T)=E_{\text{wake,act},\infty}^{(\eta)}(T)-E_{\text{wake,act},H_{\mathrm{hist}}}^{(\eta)}(T)$. Its change over $W$ is the truncation residual. A balance using the truncated candidate must retain $-d\mathcal T_{E,H_{\mathrm{hist}}}^{(\eta)}/dT$ as a signed history-edge contribution, or retain the tail in the energy, exactly once. Differentiation or variation must also keep the moving cuts $T_t=T-H_{\mathrm{hist}}$, $T_1=T_t+H_{\mathrm{hist}}$, and the emission/reception boundary at $T$.

Neither the continuation nor a bound on the omitted tail is supplied by the segment $X_T$ alone. Reduction to the history-only target requires a unique admitted continuation or a proved cancellation of continuation dependence, together with a controlled tail estimate. If the global candidate does not exist, the finite expression remains a standalone diagnostic whose memory refinement needs its own proof. As [Effective Lagrangian](../../../../markdown/aaa/dynamics/effective-lagrangian.md#symmetries-and-history-aware-conservation-laws) explains, complete action variation, including transmitter variation, admitted self-history, pair normalization, and endpoint terms, is still required before identifying any such candidate with an energy of the canonical acceleration law.

##### Work-Integral Route

For a realized trajectory, one may reconstruct a compatible interaction contribution by integrating the delivered power:
$$
U_{\mathfrak{B}}(T)
=
U_\ast
-
\int_{T_\ast}^{T}
\sum_i
\mu_{\text{arch}}\,
\mathbf A_{i,\mathfrak{B}}^{(\eta)}(T')
\cdot
\mathbf V_i(T')\,dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9fec1cfc2a8e2139)

Here $T_\ast$ is a reference time and $U_\ast$ a declared reference value. This route is trajectory-local. For a fixed member set satisfying $d\mathbf V_i/dT=\mathbf A_{i,\mathfrak B}^{(\eta)}$, the chain rule gives $dK_\mu/dT=\sum_i\mu_{\text{arch}}\mathbf A_{i,\mathfrak B}^{(\eta)}\cdot\mathbf V_i$, so $K_\mu+U_{\mathfrak B}$ is constant by construction. That identity is useful for replay, but supplies no independent conservation test, no path-independent interaction energy, and no action boundary charge. Declaring an action is insufficient; equivalence must be derived from that action or from an independent wake-balance construction.

###### Binary Branch Work Ledger

For a supplied two-body branch chart $b$, the work-integral route has a concrete first test. Let $\mathbf A_{i,b}^{(\eta)}(T)$ be the modeled acceleration contribution for member $i$, with the same retained history and regulator as the branch chart. At finite $\eta$, the acceleration is generally an integral over emission bands, not automatically a discrete root sum. The root-resolved formulas below apply only after a nonoverlapping partition of that integral has been supplied, including any complement outside the root bands. With the quadratic kinetic proxy, define the delivered branch power by
$$
P_{b,\mathrm{work}}^{(\eta)}(T)
=
\sum_{i=1}^{2}
\mu_{\text{arch}}\,
\mathbf A_{i,b}^{(\eta)}(T)
\cdot
\mathbf V_i(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1d2aea80ef648845)

The same power must also be available before superposition. For each retained transmitter/root label $(i,j,T_t)$ on the branch chart, define the root-resolved delivered power
$$
P_{i\leftarrow j,T_t}^{(\eta)}(T)
=
\mu_{\text{arch}}\,
\mathbf A_{i\leftarrow j}^{(\eta)}(T;T_t)
\cdot
\mathbf V_i(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-87675bd20c2fe1a8)

so that
$$
P_{b,\mathrm{work}}^{(\eta)}(T)
=
\sum_i
\sum_j
\sum_{T_t\in\mathcal C_{ij,b}^{(\eta)}(T)}
P_{i\leftarrow j,T_t}^{(\eta)}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7d54e85f39a0ca25)

only if the root-labeled bands $\mathcal C_{ij,b}^{(\eta)}(T)$ exhaust the modeled integral; otherwise the complement power must be added explicitly. At finite width, $T_t$ labels a band around a reference root rather than a single causal hit. A fold or overlapping support requires its own partition and event treatment. Each entry retains transmitter identity, polarity, emission time or band, the transmitter-side factor $D_t=c_f-\hat{\mathbf r}_t\cdot\mathbf V_j(T_t)$, the acceleration weight $W^{\mathrm{acc}}=c_f/|D_t|$ in the zero-width simple-root limit, inactive-domain coverage, and memory-edge contributions. Here $\hat{\mathbf r}_t$ points from emission to reception. Complete coverage and refinement require an independent root check; scalar summation alone establishes neither. The work-integral route then reconstructs the compatible causal-history interaction entry by
$$
U_{b,\mathrm{work}}^{(\eta)}(T)
=
U_b(T_\ast)
-
\int_{T_\ast}^{T}
P_{b,\mathrm{work}}^{(\eta)}(T')\,dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9e8999683a519427)

For a declared kinetic scalar $K(s)$ with speed $s=\|\mathbf V_i\|$, replace $\mu_{\text{arch}}$ by $\mu_K(s)=K'(s)/s$ inside every power sum, with a declared continuous extension at rest if the trajectory reaches $s=0$. This is the trajectory work reconstruction, not an independently constructed wake-energy entry. The existence and physical interpretation of a universal kinetic scalar remain the separate question stated in [Energy](../../../../markdown/aaa/dynamics/energy.md#kinetic-energy-and-momentum-of-a-single-architrino).

On a circular benchmark where both members have constant speed $s_b$, the component toward the circle's center is orthogonal to the receiver velocity. Define $A_{i,b}^{\mathrm{tan}}=\mathbf A_{i,b}^{(\eta)}\cdot\hat{\mathbf V}_i$ as the tangential component for member $i$. The pair power is therefore
$$
\left\langle
P_{b,\mathrm{work}}^{(\eta)}
\right\rangle_{P_b}
=
\mu_{\text{arch}}\,s_b\,\sum_{i=1}^{2}
\left\langle
A_{i,b}^{\mathrm{tan}}
\right\rangle_{P_b}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-df0c816928641a89)

for the quadratic proxy, where $\langle f\rangle_{P_b}=P_b^{-1}\int_{T_0}^{T_0+P_b}f(T)\,dT$ averages over a declared orbital period $P_b$ starting at $T_0$. Equal per-member contributions give twice the single-member power. A nonzero work value on a prescribed circular history is a diagnostic, not by itself a conservation failure. A physical constant-speed circle additionally requires the complete tangential acceleration of each member to vanish pointwise. Boundary flux, recoil bookkeeping, or a constructed wake energy cannot supply a missing acceleration; any compensating interaction must enter the same motion law. Zero average power alone establishes neither existence nor stability.

##### Boundary-Flux Route

This is a finite-window balance or reconstruction route. Let $E_\Omega^{(\eta)}=K_\mu^{(\eta)}+E_{\text{wake},\mathfrak B}^{(\eta)}+E_{\mathrm{sea},\Omega}^{(\eta)}$ be the total retained energy candidate in the declared decomposition. Independently identified transport belongs to boundary exchange; an unexplained remainder remains a residual. The balance target is
$$
\frac{dE_{\Omega}^{(\eta)}}{dT}
+
\int_{\partial\Omega}
\mathbf{J}_E^{(\eta)}
\cdot
\hat{\mathbf{n}}\,dA
=
P_{\mathrm{ext},\Omega}^{(\eta)}
+
\mathcal{R}_{E,\Omega}^{(\eta)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7b791109cb7df0be)

where $\hat{\mathbf n}$ is the outward unit normal and $\mathbf J_E^{(\eta)}$ is total energy flux per area per time. It includes mechanical transport by crossing architrinos or assemblies, interaction/wake transport, and declared medium exchange, without overlap. The external-control power $P_{\mathrm{ext},\Omega}^{(\eta)}$ is positive when added to the retained system and excludes transfers already counted in the flux. The rate residual $\mathcal R_{E,\Omega}^{(\eta)}$ has energy per time units and records what remains after those independently defined terms. The flux is bookkeeping for the retained causal-history record, not a new substrate field.

Use one outward-positive integrated flux and its inward-positive boundary-work equivalent:
$$
\Phi_{\partial\Omega,E}^{(\eta)}(W)
=\int_W\int_{\partial\Omega}\mathbf J_E^{(\eta)}\cdot\hat{\mathbf n}\,dA\,dT,
\qquad
W_{\partial\Omega}^{(\eta)}(W)=-\Phi_{\partial\Omega,E}^{(\eta)}(W),
\qquad
W_{\mathrm{ext},\Omega}^{(\eta)}(W)=\int_W P_{\mathrm{ext},\Omega}^{(\eta)}\,dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2368c567c43735b7)

Here $W_{\partial\Omega}^{(\eta)}$ includes all boundary transport in $\mathbf J_E^{(\eta)}$ and excludes external-control work. An event ledger that lists exported channels separately must remove those channels from the aggregate outward flux before converting the remaining flux to boundary work. With $\Delta_W F=F(T_b)-F(T_a)$, integrating the balance gives $\Delta_W E_\Omega^{(\eta)}=W_{\mathrm{ext},\Omega}^{(\eta)}-\Phi_{\partial\Omega,E}^{(\eta)}+\int_W\mathcal R_{E,\Omega}^{(\eta)}\,dT$. A reconstructed total therefore needs an initial value, independently specified flux and external power, and an explicit residual. A wake component is determined only after kinetic and sea entries have also been specified; defining flux to cancel the energy change supplies no independent check.

#### Crosswalk Residual

Two constructions can be compared only after their components and boundary conventions have been matched. First consider a fixed member set with no mechanical crossings, no external work, no retained sea-energy change, vanishing motion and history-edge defects, and the same quadratic kinetic proxy in both accounts. The work definition then gives $\Delta_W U_{\mathfrak B}=-\Delta_W K_\mu$, while the finite-window balance target gives $\Delta_W K_\mu+\Delta_W E_{\text{wake,act}}^{(\eta)}=-\Phi_{\partial\Omega,E}^{(\eta)}$. Subtraction yields the conditional comparison residual
$$
\Delta_{\mathrm{E,cross}}^{(\eta)}(W;\mathfrak{B})
=
\frac{
\left|
\Delta_W E_{\text{wake,act}}^{(\eta)}
-
\Delta_W U_{\mathfrak{B}}
+
\Phi_{\partial\Omega,E}^{(\eta)}(W)
\right|
}{
\left|
\Delta_W E_{\text{wake,act}}^{(\eta)}
\right|
+
\left|
\Delta_W U_{\mathfrak{B}}
\right|
+
\left|
\Phi_{\partial\Omega,E}^{(\eta)}(W)
\right|
+
E_{\mathrm{floor}}
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d5decd3fbd04c168)

Here $E_{\text{wake,act}}^{(\eta)}$ denotes the explicitly selected action candidate, with its continuation and tail convention when applicable; $E_{\mathrm{floor}} > 0$ is a fixed bookkeeping-energy scale preventing division by zero. For example, constant $K_\mu$ and outward flux $Q > 0$ require $\Delta_W E_{\text{wake,act}}=-Q$ and $\Delta_W U=0$, so the numerator vanishes only with the displayed plus sign. This is a derived sign check on the balance target, not evidence that the candidate obeys it.

When sea energy, controls, member crossings, or history-edge contributions are present, use the full balance below for each construction and compare the same independently defined entries. The simplified crosswalk does not apply unchanged: in particular, trajectory work excludes mechanical transport across $\partial\Omega$. Vanishing of the applicable crosswalk under the declared refinement is necessary for equivalence, but does not by itself construct a conserved charge.

#### Conservation Residual

Choose a typed acceleration residual
$$
\mathbf R_i^{A,(\eta)}(T)
=\frac{d\mathbf V_i}{dT}-\mathbf A_{i,\mathrm{model}}^{(\eta)}(T),
\qquad
P_R^{(\eta)}(T)=\sum_{i:\mathbf X_i(T)\in\Omega}\mu_{\text{arch}}\mathbf V_i\cdot\mathbf R_i^{A,(\eta)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d74d654addbba1e3)

The modeled acceleration includes the declared delayed interactions and any explicit controls; their external work is recorded separately in $P_{\mathrm{ext},\Omega}^{(\eta)}$. The residual has acceleration units, and $P_R^{(\eta)}$ has bookkeeping energy per time units. Its sign follows from actual acceleration minus modeled acceleration: the chain rule gives the actual kinetic power as modeled kinetic power plus $P_R^{(\eta)}$. For a general kinetic scalar use $\mu_K(\|\mathbf V_i\|)$ in place of $\mu_{\text{arch}}$. An Euler residual, the interior coefficient in an action variation, is a different object; it cannot be substituted without a derived conversion to this power.

Let $\mathcal B_E^{(\eta)}$ be the signed power contributed by declared history endpoints, omitted history tails, period cuts, and excluded self-coincidence boundaries. Its sign is positive when it adds to the retained-energy rate. Spatial transport and external-control work are excluded because they already have separate entries. Missing root coverage must be bounded explicitly and cannot be fitted as an endpoint correction. For a construction with an independently established residual identity, the target rate decomposition is $\mathcal R_{E,\Omega}^{(\eta)}=P_R^{(\eta)}+\mathcal B_E^{(\eta)}$; any remaining discrepancy is measured by the integrated conservation residual
$$
\mathcal{R}_{E}^{(\eta)}(W;\mathfrak{B})
=
\Delta_W
\left(
K_{\mu}^{(\eta)}
+
E_{\text{wake},\mathfrak{B}}^{(\eta)}
+
E_{\mathrm{sea},\Omega}^{(\eta)}
\right)
-
\int_W
P_R^{(\eta)}\,dT
-
\int_W
\mathcal{B}_E^{(\eta)}\,dT
-
W_{\partial\Omega}^{(\eta)}
-
W_{\mathrm{ext},\Omega}^{(\eta)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8a842cfc126e9669)

The normalized diagnostic is
$$
\epsilon_E^{(\eta)}(W;\mathfrak{B})
=
\frac{
\left|
\mathcal{R}_{E}^{(\eta)}(W;\mathfrak{B})
\right|
}{
\left|
\Delta_W K_{\mu}^{(\eta)}
\right|
+
\left|
\Delta_W E_{\text{wake},\mathfrak{B}}^{(\eta)}
\right|
+
\left|
\Delta_W E_{\mathrm{sea},\Omega}^{(\eta)}
\right|
+
\left|
W_{\partial\Omega}^{(\eta)}
\right|
+
\left|W_{\mathrm{ext},\Omega}^{(\eta)}\right|
+\int_W\left|P_R^{(\eta)}\right|\,dT
+\int_W\left|\mathcal B_E^{(\eta)}\right|\,dT
+E_{\mathrm{floor}}
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9940d732ab394ab3)

All integrated entries above refer to $W$. Thus $\mathcal R_E^{(\eta)}$ has energy units, whereas the earlier $\mathcal R_{E,\Omega}^{(\eta)}$ has power units; the former equals $\int_W(\mathcal R_{E,\Omega}^{(\eta)}-P_R^{(\eta)}-\mathcal B_E^{(\eta)})\,dT$. The normalization uses the same fixed $E_{\mathrm{floor}}$ across refinements and is dimensionless.

An isolated conservation claim requires vanishing external work and net boundary exchange, a solved motion law, vanishing history-edge power or compensating tail/endpoint energy included in the conserved total, and $\epsilon_E^{(\eta)}\to0$ with the applicable crosswalk. Merely recording a nonzero history-edge power on the right-hand side does not make the retained total constant. Even these numerical conditions do not replace an independent energy construction and its limiting argument. Increasing memory depth, resolving the retained history more finely, shrinking $\eta$, and removing $\epsilon_c$ are distinct limits; the last two require separate control of causal folds and coincidence, respectively.

#### No-Double-Counting Rule

The interaction contribution may be carried by $E_{\mathrm{wake}}$, by an equivalent work-integral reconstruction, or by an explicitly retained near-field decomposition, but not by all of them at once. If a pairwise $U_{\mathrm{int}}$ term is used inside an assembly, the wake-energy term must omit the same near-field content. If a Noether sea update is retained inside $E_{\mathrm{sea},\Omega}$, it must not also appear as an outgoing event-ledger channel. The same rule is used by [Emergence](../../../../markdown/aaa/foundations/emergence-of-structure.md#context-changes-and-energy-ledger) and [Energy](../../../../markdown/aaa/dynamics/energy.md#energy-conservation-and-exchange).

#### Promotion and Failure Conditions

A delay-energy construction is promotable only when the branch chart names:

1. the retained history depth $H_{\mathrm{hist}}$, any continuation required by the selected route, and an explicit memory-tail residual;
2. the causal-wake-surface regularization $\eta$ and any core cutoff $\epsilon_c$, with separate convergence statements;
3. active causal roots, inactive-root gaps, the active transmitter-side Jacobian floor, and the retained transmitter-side acceleration-weight floor or certified interval $\nu_{\mathrm{rec}}$ for $W^{\mathrm{acc}}$;
4. the exact route used for $E_{\text{wake}}$;
5. boundary flux, endpoint leakage, period-cut terms, and excluded self-coincidence rows;
6. the crosswalk residual whenever more than one energy construction is invoked;
7. for a no-runaway claim, a lower bound on the combined nonkinetic contribution and a kinetic scalar that grows without bound with speed, together with the continuation and boundary controls needed to apply that bound.

Conservation is not established if it is recovered only by changing the energy definition per observable, silently discarding endpoint leakage, using a different regulator from the acceleration law, or losing the required causal-root floors. A lower-bound argument against runaway speed additionally fails if the combined nonkinetic contribution is unbounded below or the kinetic scalar does not control speed. A conserved quantity without those bounds would not by itself prove stability or exclude runaway motion. No common energy construction, complete root certificate, branch selection, lower bound, regulator limit, or physical energy recovery is established by the definitions in this chapter.

#### Downstream Use

This chapter is the shared energy standard for [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md), [Effective Lagrangian](../../../../markdown/aaa/dynamics/effective-lagrangian.md), [Energy](../../../../markdown/aaa/dynamics/energy.md), [Binary Dynamics](../../../../markdown/aaa/dynamics/binary-dynamics.md), and event-ledger uses in [Emergence](../../../../markdown/aaa/foundations/emergence-of-structure.md). The [two-body binary closure packet](../../../../markdown/aaa/dynamics/binary-dynamics.md#two-body-closure-packet-theorem-target) must report $\epsilon_E^{(\eta)}(W;\mathfrak{B})$, $\Delta_{\mathrm{E,cross}}^{(\eta)}(W;\mathfrak{B})$, and the lower-bound entry on the same branch chart as its motion, branch-floor, stability, and frequency residuals. Existence and stability are not enough unless the accepted branch also carries a constructive energy ledger.

### Informational Ambiguity

An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a pointlike polarity carrier with no primitive mass. Its emitted causal wake is an expanding record of its earlier position. The [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form) assigns each arriving hit a signed acceleration vector and sums all admitted hits at the receiver event. The net vector alone does not identify the transmitters or recover the individual contributions. Resolving one hit requires additional causal-root data: the emission event whose wake reaches the receiver.

This chapter examines the information retained by that acceleration record. It does not assume that an individual architrino is a measuring apparatus. A [Physical Observer](../../../../markdown/aaa/spacetime/observer-framework.md#physical-observers), an assembly that forms and preserves records, needs a declared readout map to access such data. The magnitude and direction of a nonzero net vector are properties of one datum, not independent measurements of a scalar potential. A potential diagnostic requires its own definition and readout map.

The vector fixes the direction of acceleration, but not the transmitter side and polarity that produced it. An opposite-polarity transmitter on one ray and a same-polarity transmitter on the opposite ray can give the same vector. Identifying these alternative transmitter hypotheses preserves the signed acceleration. Replacing that vector by its magnitude and an unoriented axis discards additional information: opposite acceleration vectors then have the same representation.

#### Degeneracies and Inference Limits

The following ambiguities concern a restricted instantaneous acceleration record, without a known transmitter inventory or complete path history. They are derived consequences of the signed vector sum and the single-hit construction below.

- **Side and polarity.** For stationary transmitter hypotheses at equal separation and fixed receiver polarity, exchanging the transmitter side and its polarity preserves the acceleration. Comparing receivers of opposite polarities interchanges the corresponding transmitter labels; this compares hypotheses and does not posit a mechanism for changing an architrino's polarity.
- **Superposition.** Different transmitter identities, counts, polarities, separations, and emission geometries can give the same net vector. Each primitive polarity has the fixed magnitude $\epsilon$; arbitrary individual polarity magnitudes are not available fitting parameters. Contributions need not all lie on the net acceleration axis.
- **Zero acceleration.** Equal opposite vectors cancel, so zero net acceleration does not distinguish no arriving hits from a nonempty cancelling inventory. It still constrains the candidate histories by excluding those predicting a nonzero net vector. It supplies no preferred direction.
- **Self-hit ambiguity.** A retained self-hit and a contribution from another transmitter can have the same instantaneous vector. The self-hit label requires identity and emission provenance in the causal-root ledger. A nontrivial simple self-hit requires super-field-speed motion somewhere in the intervening history; that condition is not sufficient, and the receiver's current speed alone does not decide whether a self-hit arrives.

Knowledge of [absolute time](../../../../markdown/aaa/foundations/absolute-time.md) and a common [Euclidean frame](../../../../markdown/aaa/foundations/euclidean-void.md) supplies coordinates, not the missing emission history. The $\mathbb{U}_{\text{now}}$ universe-state perspective defined in [Observer Framework](../../../../markdown/aaa/spacetime/observer-framework.md) already includes the required path-history and causal-root provenance. The inverse problem concerns a restricted projection of that complete state.

#### Surrogate-Location Recast

A stationary surrogate transmitter is a hypothetical single architrino chosen to reproduce one nonzero acceleration vector at one event. It is an inference device evaluated on prescribed history, not an assertion that the original inventory contained one stationary architrino or that the surrogate history solves the coupled dynamics.

Let $R=(T_r,\mathbf X_r(T_r))$ be the event of receiver $r$ at reception time $T_r$, and let $\mathbf A_R\ne\mathbf 0$ be the vector to match. It can be a net acceleration or a component already resolved by additional data. Define its magnitude $A_R$, direction $\hat{\mathbf u}$, signed datum $D_R$, and reduced magnitude-axis record $Q_R$ by

$$
D_R=\mathbf A_R=A_R\hat{\mathbf u},
\qquad
A_R=\|\mathbf A_R\|>0,
\qquad
Q_R=(A_R,[\hat{\mathbf u}]),
\qquad
[\hat{\mathbf u}]=\{\hat{\mathbf u},-\hat{\mathbf u}\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-20664d22782d3770)

The brackets identify opposite directions and thus describe an unoriented axis. The reduced record $Q_R$ alone cannot select between $\mathbf A_R$ and $-\mathbf A_R$; the construction retains $D_R$ to match the signed vector.

Choose a signed separation $\lambda\ne0$ along $\hat{\mathbf u}$. With receiver polarity $q_r$ fixed and surrogate polarity $q_{\mathrm{sur}}\in\{-\epsilon,+\epsilon\}$, define

$$
\mathbf X_{\mathrm{sur}}=\mathbf X_r(T_r)-\lambda\hat{\mathbf u},
\qquad
\sigma_{\mathrm{sur}}=\operatorname{sgn}(q_{\mathrm{sur}}q_r),
\qquad
\hat{\mathbf r}_{\lambda}=\operatorname{sgn}(\lambda)\hat{\mathbf u}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-383675d093e32642)

Here $\sigma_{\mathrm{sur}}$ is positive for like polarities and negative for unlike polarities; $\hat{\mathbf r}_{\lambda}$ points from emission to reception. Both architrinos have polarity magnitude $\epsilon$. For stationary transmission, the transmitter-side factor is $D_t=c_f$ and the acceleration weight is $W^{\mathrm{acc}}=c_f/|D_t|=1$, where $c_f>0$ is wake speed. The canonical coupling $\kappa>0$ therefore fixes the contribution and its matching radius $r_\ast$:

$$
\mathbf A_{\mathrm{sur}}
=\frac{\kappa\epsilon^2}{\lambda^2}\sigma_{\mathrm{sur}}\hat{\mathbf r}_{\lambda},
\qquad
|\lambda|=r_\ast=\sqrt{\frac{\kappa\epsilon^2}{A_R}},
\qquad
T_{t,\mathrm{sur}}=T_r-\frac{r_\ast}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6329e70c98e750c0)

The magnitude equation fixes distance, and the causal-time equation fixes the surrogate emission time $T_{t,\mathrm{sur}}$. Matching direction additionally requires $\sigma_{\mathrm{sur}}\operatorname{sgn}(\lambda)=1$. There are exactly two stationary position/polarity choices under these assumptions: $\lambda=r_\ast$ with like polarity, and $\lambda=-r_\ast$ with unlike polarity. Their contributions agree under the exchange

$$
(\lambda,\sigma_{\mathrm{sur}})
\sim
(-\lambda,-\sigma_{\mathrm{sur}})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-04196174cb6f1e33)

Changing emission time alone cannot compensate for an arbitrary stationary distance. For a resolved moving-transmitter hit, let $r$ be its delayed separation and $\mathbf V_t(T_t)$ its emission velocity. Its magnitude is $A_R=\kappa\epsilon^2W^{\mathrm{acc}}/r^2$, with $D_t=c_f-\hat{\mathbf r}\cdot\mathbf V_t(T_t)$ and $\hat{\mathbf r}$ pointing from its emission position to the receiver. Its stationary representative lies at $r_\ast=r/\sqrt{W^{\mathrm{acc}}}$. These statements use the positive-separation simple-root law with $D_t\ne0$; singular-root events require their own treatment.

For a concrete check, use normalized wake-speed units $c_f=1$ and choose the remaining units so $\kappa\epsilon^2=1$. A stationary transmitter at distance one gives magnitude one; distance two gives magnitude $1/4$. Choosing emission times $T_r-1$ and $T_r-2$ makes both causal but does not equalize their amplitudes.

Claim grade: derived for this single-event recast under the stated fixed-magnitude law. A different finite stationary radius giving the same nonzero magnitude with the same parameters and one admitted hit would refute it. Zero acceleration has neither a defined axis nor a finite single-stationary-transmitter representative; it requires an empty or cancelling contribution record in this comparison. Matching one event does not preserve the original history or predict future acceleration.

#### Additional Records and Reconstruction

The following methods are conditional inference tools. Their value depends on the admitted histories, accessible records, and experimental or simulation controls; they are not a general uniqueness theorem.

- **Time series.** Track the signed net vector, or a resolved component when available. Interpreting its direction as a transmitter line requires component association; a distance proxy needs independent timing or a declared geometric model.
- **Receiver arrays.** Fit the delayed geometry at each receiver. Simultaneous receptions from a moving transmitter generally sample different emission positions, so their axes need not intersect. Direct line intersection requires a stationary-transmitter assumption or association with the same emission event, possibly at different reception times. Additional records can remove the side ambiguity.
- **Path variation and priors.** Prescribed receiver paths can test inverse problems in simulations. A physical experiment requires a model of how an apparatus changes and records its constituent trajectories. Declared polarity inventories, speed bounds, and assembly templates restrict hypotheses; their conclusions inherit those assumptions.
- **Surrogate diagnostics.** The constrained stationary recast compares instantaneous vectors. A line bin, a declared grouping of collinear contributions, can retain its signed sum; replacing it by magnitude and axis loses its orientation as well. Zero bins must retain their zero status without an invented surrogate direction. Such summaries discard transmitter count, side, polarity, emission time, emission velocity, and root-Jacobian data, so they cannot replace the causal-root ledger for evolution.

Information here means distinguishability of candidate histories by a specified acceleration record. No probability distribution, entropy measure, compression rate, or error bound has been established. Quantitative information-theoretic or observer-level recovery claims require a declared history family, record map, precision or coding rule, and probability model where applicable. A reduced record is sufficient for a proposed observable only if histories assigned the same reduced record give the same observable within its stated accuracy. Two such histories with different predictions would refute that sufficiency claim.

### Numerical Recipe and Stability

At each reception time, the algorithm finds which past emissions can reach the receiver and sums their radial acceleration contributions under the [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md). An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a point transceiver with fixed polarity; its wake is the expanding disturbance emitted from each past position. A causal root identifies an emission whose wake reaches the receiver at the chosen time. Continuous emission with constant transmitter-time density supplies an acceleration function on simple-root branches; finding a root does not by itself prescribe a velocity jump.

Use normalized wake-speed units $c_f=1$ throughout this recipe. Let $o$ label a transmitter and $o'$ a receiver. Write $\mathbf X_o(T)$ for the transmitter position at absolute time $T$, and $\mathbf V_o=d\mathbf X_o/dT$ for its velocity. The polarity is $q_o$, the positive acceleration coupling is $\kappa$, and $\sigma_{q_o q_{o'}}=\operatorname{sign}(q_o q_{o'})$ selects outward acceleration for like polarities and inward acceleration for unlike polarities. No primitive mass enters the acceleration law.

This is a numerical specification with conditional acceptance requirements. Evaluating supplied paths gives prescribed-path diagnostics. An EOM evolution result instead generates each accepted segment from the causal roots of the same run's accepted history. A recipe or a visually regular trace supplies neither solver correctness nor physical recovery evidence.

#### Event-Aware Integration

1. Root finding:
   - Supply continuous evaluable position and velocity histories, their interpolation method and error bounds, and their retained time interval. For each transmitter $o$, including $o=o'$ for self-history, solve $F(T_t;T_r)=\|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|-(T_r-T_t)=0$ for every admitted emission time $T_t<T_r$. Here $T_r$ is reception time and $T_t$ is emission time.
   - The causal convention $H(0)=0$, where $H$ is the step function admitting positive delay, excludes the zero-delay endpoint. On an exact causal root, $r=T_r-T_t>0$. This endpoint exclusion is not a bound on the neighboring finite-width integral or on positive separations approaching zero.
   - Isolate distinct roots in separate intervals and certify exclusion on the entire complementary retained domain. Sign-change bracketing and continuation of previously found roots alone do not establish completeness: a tangency or a newly born root pair can be missed. Track root identities and perform independent recovery scans. Report a history-edge or unresolved-root condition when coverage is insufficient. Interpreting the retained sum as the full Master Equation acceleration requires complete causal-history coverage or an independently controlled omitted-tail error. A declared finite-memory model without that control supplies an auxiliary calculation, not the full-law acceleration.
   - Record both residual and root-time error. If an isolating interval contains one root and $|\partial_{T_t}F|\ge\nu_t>0$ throughout it, a residual tolerance $\varepsilon_F$ plus a bound $\varepsilon_g$ on interpolation and evaluation error gives root-time error at most $(\varepsilon_F+\varepsilon_g)/\nu_t$. The derivative floor must include its own uncertainty. A small residual without these bounds is not a root certificate.

2. Per-hit accumulation:
   - On each admitted positive-separation simple root, set $r=\|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|$ and $\hat{\mathbf r}=(\mathbf X_{o'}(T_r)-\mathbf X_o(T_t))/r$. Compute $D_t=1-\mathbf V_o(T_t)\cdot\hat{\mathbf r}$, $D_r=1-\mathbf V_{o'}(T_r)\cdot\hat{\mathbf r}$, and $W^{\mathrm{acc}}=1/|D_t|$. The simple-root condition is $|D_t|\ge\nu_t>0$ on the certified interval. Then use
     $$
     \mathbf A_{o'\leftarrow o}(T_r;T_t)=\kappa\,\sigma_{q_o q_{o'}}\,\frac{|q_o q_{o'}|}{r^2}W^{\mathrm{acc}}\,\hat{\mathbf{r}}
     $$

     [View →](../../../../../equation-mapping.html#corpus-equation-af40ad24c32aee01)

   - Sum over all transmitters and all admitted roots, preserving their identities and signed contributions. The derivative identity $dT_t/dT_r=D_r/D_t$ describes signed root playback. A zero or negative $D_r$ does not remove the root or change the positive acceleration weight. At $D_t=0$, the displayed simple-root formula is unavailable; use a declared singular-event or regularized treatment, or stop the affected acceptance claim. Do not clip the denominator or silently discard the root.

3. Time stepping:
   - Direct simple-root mode integrates the acceleration sum while retaining the history needed at every internal solver stage. Track branch entry, exit, and loss of a root floor as events. The generic fold described in [Caustic Transit and Finite Impulse](../../../../markdown/aaa/dynamics/master-equation.md#caustic-transit-and-finite-impulse) has locally integrable acceleration: its integrated velocity change over a shrinking window tends to zero. It does not automatically create an atomic velocity jump. A discrete-emission quadrature needs explicit emission-time weights and a separate convergence argument before its jumps approximate continuous emission.
   - Mollified mode replaces the distance-gap delta inside the transmitter-time history integral by $\delta_\eta(F)$, with $\int_{\mathbb R}\delta_\eta(u)\,du=1$ and distance width $\eta>0$. It integrates finite neighborhoods of emissions, rather than evaluating the causal-root formula at broadened roots. The factor $1/|D_t|$ arises from delta collapse and must not be inserted again into this integral. Preserve the causal endpoint and finite-memory conventions and account for truncated mollifier support.
   - Surface width alone does not regularize the inverse-square kernel near coincidence. Use a stated positive-separation support restriction or the declared core scale $\epsilon_c>0$ of the [auxiliary dual-mollified regulator](../../../../markdown/aaa/dynamics/master-equation.md#auxiliary-dual-mollified-regulator-for-proof-and-computation). A core-regularized result is evidence about that auxiliary model until its recovery limit is justified; it supplies no physical coincidence or continuation rule by itself.

4. Resolution and convergence:
   - Resolve reception time and emission-time history separately. Since $\partial_{T_r}F=-D_r$ and $\partial_{T_t}F=D_t$, the local traversal scales of a width $\eta$ are $\eta/|D_r|$ in reception time and $\eta/|D_t|$ in emission time where the respective derivatives are nonzero. Use smaller steps and quadrature spacing, or independently controlled event quadrature, together with interpolation-error control. At a zero derivative, use higher-order local geometry and an event error estimate. Counting overlapping wake surfaces does not bound the missed contribution.
   - First hold the physical inputs, initial-history function, memory window, regulators, and observation window fixed while refining reception steps, history interpolation, emission quadrature, and root tolerances. Evolved histories are outputs of each refined run. Compare root identity, acceleration, integrated velocity change, and any claimed return observable on the same window. Predeclare each observable's norm, absolute tolerance, relative tolerance, and nonzero normalization scale; report failures and error plateaus. A measured convergence trend applies only to the tested instrument and family and requires an independent known-case check to support correctness.
   - Assess memory truncation separately. Then state and test the regulator limit being claimed: surface-width removal and core removal are distinct. Shrinking $\eta$ while leaving its support unresolved is not convergence. Uniform error or continuation bounds are additional requirements for a limit theorem. These resolution conditions do not constitute a numerical-stability theorem for the chosen integrator.

5. Energy and stability diagnostics:
   - Use the history-aware construction in [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md), with the same regulator, retained branches, kinetic convention, and window-boundary account as the motion. A wake-energy term defined by integrating the negative of the same realized acceleration power balances kinetic change by construction. That is an arithmetic consistency check; independent conservation evidence requires a separately derived compatible charge and boundary terms. A local scalar potential or a flat reconstructed total does not establish conservation or exclude runaway.
   - Distinguish integration stability from stability of a physical candidate. Verify zero acceleration for a proposed stationary equilibrium, or the complete EOM acceleration balance and returned history for a proposed periodic solution, before making a physical stability claim. Perturbations of a delayed system include retained-history perturbations. A finite projected return matrix at an approximate path is a numerical sensitivity diagnostic until existence, approximation error, and omitted history directions are controlled.

6. Two-body closure run packet:
   - For a candidate electrino:positrino binary, meaning one negative- and one positive-polarity architrino, report the signed branch ledger $b$ identifying retained roots, regulator $\eta$ and any core prescription, step or collocation scale $\Delta T_{\mathrm{step}}$, candidate period $P_b$, and the canonical residual tuple owned by [Binary Dynamics](../../../../markdown/aaa/dynamics/binary-dynamics.md#two-body-closure-packet-theorem-target). This recipe does not define a second tuple or field order.
   - A changed ledger, vanished active-root Jacobian floor or inactive-domain gap, or loss of the certified acceleration-weight interval invalidates the smooth fixed-ledger certificate. Route such a change through an explicit event treatment; it does not by itself exclude every continued branch. Energy, motion, and frequency residuals must use the same window and chart and satisfy their declared refinement requirements.
   - Small residuals and a computed transverse spectrum nominate a numerical candidate. A periodic-binary certificate additionally requires an existence proof with nonlinear error bounds and a validated return operator on the declared history space. Stability requires the owner's full transverse bound, removing only proved neutral symmetry directions. A visually periodic orbit or a prescribed-path diagnostic supplies none of these conclusions by itself; physical recovery remains a separate obligation.

### Radial Attraction

At the same position and against the same fixed transmitter history, two [architrino](../../../../markdown/aaa/foundations/architrino.md) receivers—primitive entities carrying polarity and having no intrinsic mass—with different velocities receive the same acceleration contribution from that transmitter. The [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#path-history-sum-and-integral-representation) selects past emissions whose expanding causal wakes reach the receiver at the current absolute time. Receiver motion changes which emissions arrive next, but does not multiply the strength of the contribution already arriving.

#### Setup

A test receiver with polarity $q'$ moves along a fixed line through a transmitter with polarity $q$. Polarity is the primitive interaction sign: unlike polarities give $\sigma_{qq'}=\operatorname{sign}(qq')=-1$. The coupling $\kappa$ is positive. Use normalized wake speed $c_f=1$, absolute time $T$, a signed coordinate $X(T)$ along the line in the Euclidean void, and a fixed transmitter coordinate $X_c$. The distance is $r(T)=|X(T)-X_c|>0$, and $V_r(T)=dr/dT$ is positive outward and negative inward. Initial data are $r(T_0)=r_0>0$ and $V_r(T_0)=V_{r0}\le0$ for the inward comparison.

The transmitter's stationary path is prescribed over every emission time needed by the comparison. Holding it fixed is a boundary condition, not a freely evolving equilibrium of an isolated attracting pair; the mutually evolving problem is treated in [Attraction](../../../../markdown/aaa/validation/simulations/action-energy/attraction.md). The trajectory equations below retain only the fixed transmitter's contribution. They equal the receiver's total Master-Equation acceleration only while there are no additional admitted contributions, including [self-hits](../../../../markdown/aaa/dynamics/master-equation.md#self-hit-regime), where the receiver encounters its own past emissions. Absence of self-hits must be checked over the relevant history; current speed alone does not establish it.

#### Objectives

Derive the fixed-transmitter radial equation, its trajectory integral, and a conserved scalar of this reduced equation for analytic comparison. The scalar is mathematical bookkeeping; identifying a physical energy account requires a separate derivation.

#### Delay Equation and Exact Reduction
Denote the absolute time of the selected reception event by $T_r$. Its causal root is an emission time $T_t<T_r$ satisfying $g(T_r;T_t)=r(T_r)-(T_r-T_t)=0$. Thus $T_t=T_r-r(T_r)$ is the unique full-history root for $r>0$. For a retained transmitter history $I_c$, it contributes only when $T_r-r(T_r)\in I_c$. A missing older emission is a history-coverage failure, not evidence that the full-history acceleration vanishes. Differentiation with reception fixed gives $D_t=\partial_{T_t}g=1$ and the transmitter-side acceleration weight $W^{\mathrm{acc}}=c_f/|D_t|=1$. The trajectory parameter $T$ below ranges over such reception events.

Under the stated contribution restriction, the per-hit law gives
  $$
  \frac{d^2X}{dT^2} \;=\; \kappa\,\sigma_{q q'}\,\frac{|q q'|}{r(T)^2}W^{\mathrm{acc}}(T)\,\mathrm{sgn}\!\big(X(T)-X_c\big)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-bb516dea67c24324)

  Here $\mathrm{sgn}(X-X_c)$ points from the fixed center toward the receiver. With $\sigma_{qq'}=-1$, the acceleration points inward on either side. Writing $K=\kappa\,|q q'|>0$, the radial ordinary differential equation (ODE) is
  $$
  \frac{d^2r}{dT^2} \;=\; -\,\frac{K}{r(T)^2}W^{\mathrm{acc}}(T),
  \qquad
  W^{\mathrm{acc}}(T)=1
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-3ca850ee2b457e94)

  This reduction holds on either fixed-sign interval $X-X_c\ne0$: differentiating $r=|X-X_c|$ twice gives $\ddot r=\mathrm{sgn}(X-X_c)\ddot X$. A dot denotes differentiation with respect to $T$. There is no transverse initial velocity in this radial problem. Central acceleration alone would not justify the same scalar equation for a receiver with transverse motion, because its radial direction would change.

#### Solvability Status

Multiplying the reduced equation by $V_r$ gives $d(V_r^2/2)/dT=-K V_r/r^2$. Since $d(-K/r)/dT=K V_r/r^2$, the scalar

$$
\mathcal E_{\mathrm{rad}}=\frac{V_r^2}{2}-\frac{K}{r}
=\frac{V_{r0}^2}{2}-\frac{K}{r_0}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7b0cc8102b11d9b4)

is constant along this ODE. The symbol $\mathcal E_{\mathrm{rad}}$ denotes a reduced first integral, meaning a function of the current radial state that stays constant along its solutions. It has squared-speed units and assigns no intrinsic mass to an architrino. The term $-K/r$ follows by integration of this acceleration equation; no standard-physics potential is assumed. This calculation does not establish a conserved Master-Equation energy account, a wake-energy balance, or conservation for the transmitter and receiver together.

On the inward branch, the velocity and elapsed time follow directly:

$$
V_r(r)=-\sqrt{V_{r0}^2+2K\left(\frac1r-\frac1{r_0}\right)},
\qquad
T-T_0=\int_{r}^{r_0}
\frac{d\rho}{\sqrt{V_{r0}^2+2K\left(\frac1\rho-\frac1{r_0}\right)}}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6241fca47885588c)

Here $\rho$ is the distance variable inside the integral and $0<r\le r_0$. For release from rest, $V_{r0}=0$, the upper-end singularity is integrable. Substitution $\rho=r_0\cos^2\theta$, with dimensionless angle $\theta$, gives

$$
T-T_0=\sqrt{\frac{r_0^3}{2K}}\left[
\arccos\sqrt{\frac r{r_0}}+
\sqrt{\frac r{r_0}\left(1-\frac r{r_0}\right)}
\right].
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1471e36e1026f626)

These are derived comparison solutions on the stated domain. For $K=1$, $r_0=2$, $V_{r0}=0$, and $c_f=1$, reaching $r=1$ takes $T-T_0=\pi/2+1$ and gives $V_r=-1$. This is an analytic ODE value, not an evolved full-history result.

The reduced equation has no finite-radius static equilibrium: $-K/r^2$ never vanishes for $K>0$ and finite $r>0$. Its rest-release solution reaches the singular limit $r\downarrow0$ in finite elapsed time $\pi\sqrt{r_0^3/(8K)}$, with unbounded inward speed. The equation supplies neither collision avoidance nor continuation through the center. At $r=0$, the fixed-source root would have $T_t=T$ and is excluded by the strict-past convention $H(0)=0$, where $H$ is the causal step function; removing that endpoint does not regularize the divergent approach. Additional or self-hit contributions can invalidate the reduced trajectory before this limit. Stability and physical realization of a complete assembly require a separately balanced trajectory with its full causal history; no stability verdict follows from this radial attraction comparison.

#### Receiver-Velocity Dependence

Differentiating the explicit root gives $dT_t/dT=1-V_r=D_r/D_t$, where $D_r=1-V_r$ is the receiver-side factor. This signed playback rate describes how quickly the selected emission time changes. Inward motion has $D_r>1$; at outward speed $V_r=1$ the playback rate is zero, and for $V_r>1$ it is negative. None of these receiver-side changes makes $D_t=1$ singular or alters the fixed transmitter's arriving acceleration. Radial velocity enters the kinetic-scalar rate $d(V_r^2/2)/dT=-K V_r/r^2$; interpreting that rate as physical power requires an independently justified energy normalization.

#### Validation Use

An acceleration evaluator can compare the single fixed-transmitter contribution at $T=0$, $X_c=0$, $X=2$, $K=1$, and $c_f=1$. With the stationary source history covering $T_t=-2$, the expected coordinate acceleration is $-1/4$ for any tested receiver velocity; for $V_r=-1,0,1,2$, the respective playback rates are $2,1,0,-1$. This event-level test holds the reception position and source history fixed. It does not claim that those receiver histories are self-hit-free. Reflecting the receiver to $X=-2$ reverses the coordinate acceleration to $+1/4$ and leaves the radial acceleration $-1/4$ unchanged.

> Claim grade: derived for the root, polarity sign, radial reduction, playback relation, and first integral under the declared fixed-source and contribution restrictions. Falsifiers: a second stationary-source root, a receiver-speed multiplier in the fixed-source acceleration, or a nonzero derivative of $\mathcal E_{\mathrm{rad}}$ along the stated ODE would contradict the corresponding derivation. A missing retained emission, an additional admitted hit, transverse motion, or arrival at $r=0$ leaves the declared domain and requires a different comparison. These baselines alone establish neither solver certification nor empirical acceptance.

### Receiver Velocity and Work

An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a primitive polarity-bearing point with no physical mass. Its causal wake is the expanding geometric record emitted along its path. A hit is a past emission whose wake reaches a receiver now; on a regular branch, it contributes continuously to acceleration as the selected emission time changes. The [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form) directs each contribution along the delayed line from the emission point to the receiver. Receiver velocity determines the signed acceleration power, but does not supply an extra multiplier in the instantaneous acceleration law.

Let $o$ denote the transmitter at emission time $T_t$ and $o'$ the receiver at reception time $T_r$, both measured in absolute time. Their positions are $\mathbf X_o(T_t)$ and $\mathbf X_{o'}(T_r)$, and their velocities are the corresponding absolute-time derivatives. Define the delayed chord $\mathbf r=\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)$, its length $r=\|\mathbf r\|$, and its unit direction $\hat{\mathbf r}=\mathbf r/r$. An admitted causal root satisfies $r=c_f(T_r-T_t)>0$ with $T_t$ inside the declared retained transmitter history; $c_f>0$ is the wake speed. The formulas below apply on smooth interior root branches with positive separation and a nonzero transmitter-side factor $D_t=c_f-\mathbf V_o(T_t)\cdot\hat{\mathbf r}$. This is the simple-root condition: the causal equation crosses zero with nonzero emission-time derivative. Over a finite integration interval, retain positive separation and Jacobian floors, finite root count, and margins from history endpoints.

The dimensionless transmitter-side acceleration weight is $W_{o'\leftarrow o}^{\mathrm{acc}}=c_f/|D_t|$. The positive coupling is $\kappa$, the fixed polarities are $q_o,q_{o'}$, and $\sigma_{q_oq_{o'}}=\operatorname{sign}(q_oq_{o'})$ is $+1$ for repulsion and $-1$ for attraction. A self-hit has $o=o'$ at distinct times and sign $+1$; include it when its noncoincident causal root is admitted. The convention $H(0)=0$, where $H$ is the causal step function, excludes zero delay. It supplies no continuation through coincidence, a singular root with $D_t=0$, or a history-boundary crossing.

#### Decomposition and Energetics

Write the receiver velocity as $\mathbf V=V_r\hat{\mathbf r}+\mathbf V_\perp$, where $V_r=\mathbf V\cdot\hat{\mathbf r}$ and $\mathbf V_\perp\cdot\hat{\mathbf r}=0$. At one event, project a single acceleration contribution onto this fixed direction. The notation $|_{\text{this hit}}$ below means that projected contribution to the velocity derivative, with $\hat{\mathbf r}$ held fixed; it is not the total derivative of components measured along a turning line:

$$
\left.\frac{d}{dT_r}\mathbf V_\perp\right|_{\text{this hit}}=\mathbf{0},
\qquad
\left.\frac{d}{dT_r}V_r\right|_{\text{this hit}}
=
\mathbf A_{o'\leftarrow o}(T_r;T_t)\cdot\hat{\mathbf{r}}
=
\frac{\kappa\,\sigma_{q_o q_{o'}}\,\lvert q_o q_{o'}\rvert}{r^2}
W_{o'\leftarrow o}^{\mathrm{acc}}(T_r;T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-79f5d2581fbf221a)

The direction itself can change along the causal branch. With a dot denoting the total derivative with respect to $T_r$ and $\mathbf A_{\mathrm{tot}}=d\mathbf V/dT_r$ the receiver's actual acceleration, the product rule gives

$$
\dot V_r=\mathbf A_{\mathrm{tot}}\cdot\hat{\mathbf r}+\mathbf V\cdot\dot{\hat{\mathbf r}},
\qquad
\dot{\mathbf V}_\perp
=\mathbf A_{\mathrm{tot}}-(\mathbf A_{\mathrm{tot}}\cdot\hat{\mathbf r})\hat{\mathbf r}
-(\mathbf V\cdot\dot{\hat{\mathbf r}})\hat{\mathbf r}-V_r\dot{\hat{\mathbf r}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7a25c80f14107f73)

The last terms describe changing projections, not new acceleration contributions. Consequently the perpendicular component need not remain constant over a finite interval, even when one radial contribution supplies the entire acceleration.

##### Signed power and work

For one hit, write $\mathbf A=\mathbf A_{o'\leftarrow o}(T_r;T_t)$. Its signed instantaneous specific-power contribution is $\mathbf A\cdot\mathbf V=(\mathbf A\cdot\hat{\mathbf r})V_r=\sigma_{q_oq_{o'}}\|\mathbf A\|V_r$. Repulsion and attraction have opposite signs at the same $V_r$. Orthogonal motion gives zero power from that hit at that instant; subsequent turning of the line can produce nonzero work. Repulsive self-hits also have signed power: repulsion along the delayed chord does not imply kinetic gain when $V_r<0$.

Define the specific kinetic proxy $K_{\mathrm{spec}}=\tfrac12\|\mathbf V\|^2$, which has speed-squared units. Its derivative is $dK_{\mathrm{spec}}/dT_r=\mathbf A_{\mathrm{tot}}\cdot\mathbf V$. Each hit supplies one summand only. On a trajectory satisfying the Master Equation, $\mathbf A_{\mathrm{tot}}$ is the complete sum over all admitted transmitter/root contributions, including self-hits. On a prescribed test path, the modeled sum need not equal $d\mathbf V/dT_r$; the difference must be retained as an acceleration residual before identifying modeled power with the actual proxy change.

An optional positive constant $\mu_{\text{arch}}$ converts this quadratic proxy to bookkeeping energy: $K_\mu=\tfrac12\mu_{\text{arch}}\|\mathbf V\|^2$ and $dK_\mu/dT_r=\mu_{\text{arch}}\mathbf A_{\mathrm{tot}}\cdot\mathbf V$. This is a choice of kinetic chart, not physical architrino mass or a derivation of physical energy. For another differentiable kinetic scalar $K(s)$ at speed $s=\|\mathbf V\|>0$, the chain-rule coefficient is instead $\mu_K(s)=K'(s)/s$; behavior at rest needs a defined regular extension. [Energy](../../../../markdown/aaa/dynamics/energy.md#kinetic-energy-and-momentum-of-a-single-architrino) states the separate compatibility and physical-interpretation obligations.

For a transmitter stationary throughout the sampled emission history, $D_t=c_f$, $W^{\mathrm{acc}}=1$, and $\dot r=V_r$. On an interval $[T_a,T_b]$ with one admitted partner root and positive separation, the delivered work in the quadratic chart is

$$
\int_{T_a}^{T_b}\mu_{\text{arch}}\mathbf A\cdot\mathbf V\,dT_r
=\mu_{\text{arch}}\kappa\sigma_{q_oq_{o'}}|q_oq_{o'}|
\left(\frac1{r_a}-\frac1{r_b}\right)
=-\Delta U,
\qquad
U(r)=\frac{\mu_{\text{arch}}\kappa\sigma_{q_oq_{o'}}|q_oq_{o'}|}{r}+C
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e50758fe29868a74)

Here $r_a=r(T_a)$, $r_b=r(T_b)$, $\Delta U=U(r_b)-U(r_a)$, and $C$ is a fixed additive reference. The sign follows from $\dot r/r^2=-d(1/r)/dT_r$: inward motion under attraction gives positive work. This integral gives the receiver's total kinetic-proxy change if the benchmark contribution supplies the entire actual acceleration. In the general case, include the work of the remaining contributions and any acceleration residual; equality with this single contribution requires their combined integrated power to vanish. Prescribing a fixed transmitter does not establish an isolated two-body solution or eliminate self-hits from an arbitrary receiver history.

Moving-transmitter, self-hit, and open-boundary histories require the independently constructed history and boundary terms described in [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md). Defining an interaction entry as minus the integrated total work makes its sum with the chosen kinetic proxy constant along a solved trajectory by construction. That identity is not independent evidence of energy conservation. The scalar comparison in [Causal Action Functional](../../../../markdown/aaa/dynamics/causal-action-functional.md) likewise supplies no proved variational energy for the Master Equation.

##### How later hit strength changes

The delayed chord follows the selected emission root as reception time advances. Define $v_t=\mathbf V_o(T_t)\cdot\hat{\mathbf r}$ and the receiver-side factor $D_r=c_f-V_r$. Differentiating $r=c_f(T_r-T_t)$ on a simple root gives the signed root-playback derivative $m=dT_t/dT_r=D_r/D_t$ and

$$
\dot r=V_r-mv_t=\frac{c_f(V_r-v_t)}{D_t},
\qquad
\frac{d}{dT_r}\log\|\mathbf A\|
=-2\frac{\dot r}{r}-\frac{\dot D_t}{D_t}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ae727b229e000f82)

The second identity differentiates $\|\mathbf A\|=\kappa|q_oq_{o'}|c_f/(r^2|D_t|)$ on a smooth branch with fixed polarities and $D_t\ne0$. It applies between singular or history-boundary events. Playback $m$ moves the selected root; it does not replace $W^{\mathrm{acc}}$ or multiply the instantaneous acceleration or power again. Both delayed-distance change and transmitter-weight change determine the later strength.

For a stationary transmitter, the weight is constant and $\dot r=V_r$, so inward motion strengthens this contribution and outward motion weakens it. The conclusion fails for general moving histories. In normalized wake-speed units with $c_f=1$, take the prescribed line paths $\mathbf X_o(s)=(-1-s/2,0,0)$ and $\mathbf X_{o'}(T)=(2-T/4,0,0)$ near $T=0$, where $s$ and $T$ denote emission and reception times. Their simple root is $T_t=5T/6-2$, with $r=2+T/6$, $D_t=3/2$, and constant weight $2/3$. The receiver has $V_r=-1/4$, yet the distance increases at rate $1/6$ and the hit weakens. This is a check of prescribed causal geometry, not a realized EOM solution.

The projection, power, and branch-derivative identities are derived on the stated regular domains. A counterexample satisfying those domains but violating the product rule or differentiated causal constraint would refute the respective identity. Complete evolved trajectories, singular continuation, stable assemblies, and physical energy recovery require their separate derivations; none follows from these work identities.

### Repulsion

An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a primitive pointlike entity carrying a fixed polarity and emitting expanding causal wakes from its past positions. Two equal-polarity architrinos released from a prescribed stationary past have outward acceleration along their common line. This result follows from the [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md): each arriving wake contributes acceleration directed from its emission point toward the receiver for like polarities. Continued symmetric repulsion is conditional on the histories and causal roots specified below.

#### Setup

Use absolute time $T$ and signed positions $X_i(T)$ along one fixed line in the Euclidean void, with a fixed origin at the preparation midpoint. The index $i\in\{1,2\}$ identifies the architrino; $V_i=dX_i/dT$ and $A_i=d^2X_i/dT^2$ are its velocity and acceleration. Set the wake propagation speed to $c_f=1$. Let $q_1=q_2=+\epsilon$, where $\epsilon>0$ is the polarity-unit magnitude, and let $\kappa>0$ be the acceleration coupling. Taking both polarities negative gives the same product and response. The pair is isolated: no other transmitters contribute arriving wakes.

A delay differential equation (DDE) samples earlier positions and velocities, so endpoint data alone do not specify its initial state. For stationary release at $T=0$, prescribe $X_1(T)=r_0/2$, $X_2(T)=-r_0/2$, and $V_1(T)=V_2(T)=0$ for all $T\le0$, with initial separation $r_0>0$. This past is preparation data, not a freely evolving equilibrium; the acceleration immediately after release need not match the prescribed pre-release acceleration. A finite stored history must cover every contributing emission time, or declare and control the omitted contribution before representing the full law.

#### Delay Differential Equations

For receiver $i$ and transmitter $j$, define the signed delayed separation $s_{ij}(T;T_t)=X_i(T)-X_j(T_t)$, its distance $r_{ij}=|s_{ij}|$, and the causal gap $g_{ij}(T;T_t)=r_{ij}-(T-T_t)$. A causal root is an emission time whose expanding wake reaches the receiver: on the supplied history domain $I_j$, the root set is $\mathcal C_{i\leftarrow j}(T)=\{T_t\in I_j:T_t<T,\ g_{ij}(T;T_t)=0\}$. The strict-past inequality excludes the zero-delay endpoint and ensures $r_{ij}=T-T_t>0$ at every root. Write $\mathcal C_2(T)=\mathcal C_{1\leftarrow2}(T)$ and $\mathcal C_1(T)=\mathcal C_{2\leftarrow1}(T)$ for the two partner sets below.

The transmitter-side derivative is $D_{t,ij}=\partial_{T_t}g_{ij}=1-\operatorname{sgn}(s_{ij})V_j(T_t)$, where $\operatorname{sgn}$ denotes the sign function. Each simple root, meaning $D_{t,ij}\ne0$, carries the positive acceleration weight $W_{ij}^{\mathrm{acc}}=1/|D_{t,ij}|$. Receiver velocity does not multiply this weight. Use a finite complete root inventory on the declared interval, with distance floor $r_{ij}\ge d>0$ and derivative floor $|D_{t,ij}|\ge\nu_t>0$, where $d$ and $\nu_t$ are positive bounds defining the regular domain.

The following equations give total accelerations on a domain with no same-transmitter roots, $\mathcal C_{i\leftarrow i}(T)=\varnothing$. Their positive coupling sign is $\operatorname{sgn}(q_1q_2)=+1$; all partner roots contribute:
  $$
  A_1(T)
  \;=\;
  \sum_{T_t\in\mathcal{C}_2(T)}
  +\,\kappa\,\epsilon^2\,W_{12}^{\mathrm{acc}}(T;T_t)\frac{\mathrm{sgn}\!\big(X_1(T)-X_2(T_t)\big)}{r_{12}^2},
  \quad
  r_{12}=\big|X_1(T)-X_2(T_t)\big|
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-6f74f489f538e74a)

  $$
  A_2(T)
  \;=\;
  \sum_{T_t\in\mathcal{C}_1(T)}
  +\,\kappa\,\epsilon^2\,W_{21}^{\mathrm{acc}}(T;T_t)\frac{\mathrm{sgn}\!\big(X_2(T)-X_1(T_t)\big)}{r_{21}^2},
  \quad
  r_{21}=\big|X_2(T)-X_1(T_t)\big|
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-667f2aac178100cf)

If a same-transmitter root exists, the corresponding displayed equation contains only the partner contribution. The canonical total must also include $\kappa\epsilon^2\sum_{T_t\in\mathcal C_{i\leftarrow i}(T)}W_{ii}^{\mathrm{acc}}\operatorname{sgn}(s_{ii})/r_{ii}^2$ on admitted regular roots. A sufficient condition for no self-hits is a speed bound $|V_i(u)|\le v_*<1$ over every relevant interval from emission to reception: integration gives $|X_i(T)-X_i(T_t)|\le v_*(T-T_t)<T-T_t$, which excludes the self-root equality. Present rest or straight-line motion alone does not exclude delayed self-hits.

A failed distance or derivative floor ends the stated regular-domain guarantee. An exact $D_{t,ij}=0$ is a degenerate root where the displayed simple-root weight is unavailable; failure of a chosen positive floor need not mean that this exact degeneracy has occurred. Neither a simple root nor a positive floor proves dynamical stability. A singular event, unresolved root inventory, or history boundary requires a separately justified continuation or an end to the claim; clipping a denominator, discarding a root, or introducing an unspecified smoothing rule changes the problem.

#### Symmetry and Outward Acceleration

**Conditional derivation.** Suppose the complete relevant histories satisfy $X_1(T)=a(T)$ and $X_2(T)=-a(T)$, with $a(T)>0$ on those histories. The function $a$ is the half-separation and a dot denotes differentiation with respect to absolute time. Reflection and exchange of the equal-polarity labels pair every partner root with one having the same emission time, distance, and weight. Both distances are $a(T)+a(T_t)$, and both transmitter derivatives are $1+\dot a(T_t)$. Their line-of-action signs are opposite, so the partner accelerations obey $A_2=-A_1$. This pairing also requires identical history coverage and root-selection rules. Symmetric preparation remains symmetric only for as long as the delayed problem has a unique continuation under those rules.

On the regular domain without self-hits, the common partner-root set $\mathcal C(T)$ and the half-separation equation are

$$
\begin{aligned}
\mathcal C(T)&=\{T_t<T:a(T)+a(T_t)=T-T_t\},\\
\ddot a(T)&=\kappa\epsilon^2\sum_{T_t\in\mathcal C(T)}
\frac{1}{|1+\dot a(T_t)|[a(T)+a(T_t)]^2}.
\end{aligned}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e4b7c56ef1b8a7f7)

The set is restricted to the complete supplied history domain. Every retained term is positive, so a nonempty partner set gives $\ddot a(T)>0$; an empty set gives zero. Starting with $\dot a(0)=0$, the separation $2a(T)$ therefore increases over a continued interval with nonempty partner sets and these same assumptions. Equal-time symmetry alone does not establish the required signs at past emission points. The acceleration contributions add linearly at a fixed history, but the coupled DDE is nonlinear because the histories determine the roots, distances, and weights.

For the stationary preparation, both partner roots at release are $T_t=-r_0$ and both weights equal one. The derived one-sided release accelerations are $A_1(0^+)=\kappa\epsilon^2/r_0^2$ and $A_2(0^+)=-\kappa\epsilon^2/r_0^2$. Their nonzero values rule out a free stationary equilibrium at this separation. They verify the initial outward response, not an all-time continuation or a perturbation-stability result.

#### Solvability Status

This chapter supplies no closed-form solution of the fully coupled delayed evolution. The implicit equations and conditional symmetry reduction do not establish existence, uniqueness, global collision avoidance, or physical realization of the prescribed preparation. [Numerical Recipe and Stability](../../../../markdown/aaa/validation/simulations/action-energy/numerical-recipe-and-stability.md) distinguishes evaluating supplied paths from evolving the same paths under the EOM solver, and requires an actual solution before assessing perturbations of its retained history.

No conserved energy or work balance is derived here. Such a claim requires a compatible history-dependent construction and boundary terms as described in [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md). A fixed-transmitter inverse-distance potential cannot be imported as the energy of this moving pair. These limitations leave the initial repulsive response derived and the continued physical candidate conditional.

### Self-Energy

An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a primitive pointlike polarity carrier with no physical mass property. It emits a causal wake: a continuous family of expanding spherical surfaces centered on its past positions. A self-hit occurs when one of those earlier surfaces reaches the same architrino. The [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form) specifies the resulting acceleration; it does not by itself assign a stored self-energy.

Here a candidate self-energy means the same-transmitter part of an independently constructed history-energy account, with its reference value, retained history, and boundaries declared. Its existence and allocation remain open under the [Energy construction](../../../../markdown/aaa/dynamics/energy.md#energy-conservation-and-exchange). Self-acceleration, work delivered by self-hits, and stored self-history energy are different quantities. This chapter establishes bounded acceleration and work on stated regular domains and explains why those bounds do not prove finite physical self-energy or a regulator-independent limit.

#### Classical Self-Energy Pathology (Contrast)

In the classical comparison, electrostatic self-energy is the energy assigned to a charge's own electric field. The electric field $\mathbf E$ measures the local electric response per test charge. A point-source potential proportional to $1/r$ gives $\|\mathbf E\|\propto1/r^2$, and the classical energy-density rule is proportional to $\|\mathbf E\|^2$. With inner cutoff $b>0$ and fixed outer radius $R>b$, the radial energy integral is proportional to $\int_b^R r^{-2}\,dr=1/b-1/R$, which diverges as $b\to0^+$. The factor $r^2$ in the three-dimensional volume element supplies the reduction from $r^{-4}$ to $r^{-2}$.

That calculation follows from the classical field-energy rule and its point-source extrapolation; it is not a substrate premise. A source-dependent scalar proportional to $1/r$ can also describe a regular receiver chart in this theory, but that fact does not supply the classical squared-gradient energy density. The distinction concerns the energy construction, not a prohibition on inverse-distance scalars. The source note below identifies the classical comparison.

#### Why the Zero-Radius Divergence Is Quarantined Here

##### Single Emissions and Continuous History

Write $T_t$ for emission time, $T_r$ for reception time, and $\Delta=T_r-T_t>0$ for the elapsed absolute time. The fixed wake speed is $c_f>0$. A surface emitted by transmitter $j$ is centered at its earlier position $\mathbf X_j(T_t)$ and has radius $R=c_f\Delta$. At a test point $\mathbf X$, let $r=\|\mathbf X-\mathbf X_j(T_t)\|$ be distance from that center. In the [constant-emission normalization](../../../../markdown/aaa/validation/simulations/action-energy/background-and-simple-action.md#continuous-emission-and-acceleration), the interval $dT_t$ carries signed measure $d\mu_j=c_fq_j\,dT_t$, where $q_j$ is the fixed polarity amplitude.

For $r>0$ and $\Delta>0$, the volume-distribution representation of that emission element is
$$
d\rho_j(T_r,\mathbf X;T_t)
=\frac{d\mu_j}{4\pi r^2}\delta(r-c_f\Delta)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ede9b15ac5ad6b2f)

The Dirac distribution $\delta$ selects the sphere; it has inverse-length units here. Integrating over three-dimensional space cancels the spherical area factor and returns $d\mu_j$. The surface density is therefore $d\mu_j/(4\pi R^2)$, not an independent full polarity amplitude assigned to every time in a continuous family.

One emitted surface has spherical support. The history of a stationary transmitter over a retained duration $h>0$ nevertheless gives, at every interior radius $0<r<c_fh$,
$$
\int_0^h \frac{c_fq_j}{4\pi r^2}\delta(r-c_f\Delta)\,d\Delta
=\frac{q_j}{4\pi r^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f39fd1021008fb30)

The factor $1/c_f$ from the delta change of variables cancels the emission factor $c_f$. This derived stationary-history representation is consistent with the [regular receiver scalar](../../../../markdown/aaa/dynamics/energy.md#net-causal-wake-potential) proportional to $1/r$. Neither quantity is an independently stored material energy density.

##### Strict Delay and the Self Endpoint

For receiver $i$, a causal root is an emission time satisfying $g_{ij}(T_r;T_t)=r_{ij}-c_f(T_r-T_t)=0$, where $r_{ij}=\|\mathbf X_i(T_r)-\mathbf X_j(T_t)\|$. Self-hits have $j=i$. Strict delay requires $T_t<T_r$, so every admitted causal root has $r_{ij}=c_f\Delta>0$. The convention $H(0)=0$, with $H$ the step selecting positive delay, records exclusion of the zero-delay diagonal; implement that exclusion in the root domain. See [Causal Set and Delay Geometry](../../../../markdown/aaa/validation/simulations/action-energy/causal-set-and-delay-geometry.md).

The exclusion is not a prescription for multiplying undefined distributions at coincidence, nor does it bound the limit as positive delay approaches zero. At finite wake width, off-root history points can also have zero separation. Excluding one endpoint supplies no control of those points or of a neighborhood of the endpoint, and it does not select a continuation through a coincident self-root birth.

##### Two Distinct Regularizations

Mollification replaces the delta constraint by the Gaussian $\delta_\eta(g)=\exp[-g^2/(2\eta^2)]/(\sqrt{2\pi}\eta)$, where $\eta>0$ is a length measuring width in the distance gap $g$. In the time gap $\Delta-r/c_f$, the corresponding width is $\eta/c_f$; its normalized Gaussian equals $c_f\delta_\eta(g)$. Width and normalization must change together.

A Gaussian smooths the selector but leaves any inverse-distance singularity in the amplitude. For a concrete prescribed-history counterexample, use normalized wake-speed units $c_f=1$ and $\mathbf X_i(T)=(T/2,0,0)$, evaluated at $T_r=0$. Then $r_{ii}=\Delta/2$ and $g_{ii}=-\Delta/2$, so no positive-delay self-root exists. Yet the Gaussian-only inverse-square magnitude integral is
$$
\int_0^h \frac{4}{\Delta^2}\delta_\eta(-\Delta/2)\,d\Delta=\infty
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d57cd41627b11a67)

The Gaussian tends to the positive value $1/(\sqrt{2\pi}\eta)$ as $\Delta\to0^+$, leaving a nonintegrable inverse-square factor. This is a derived counterexample to Gaussian-only regularity on that domain, not a proposed solution of the coupled equations. Setting the endpoint value to zero cannot repair the integral.

Finite-width evaluation therefore requires a positive separation bound throughout its actual integration domain, or a separately declared spatial core. The [Master Equation auxiliary regulator](../../../../markdown/aaa/dynamics/master-equation.md#auxiliary-dual-mollified-regulator-for-proof-and-computation) uses the vector kernel
$$
\frac{\mathbf r_{ij}}{(r_{ij}^2+\epsilon_c^2)^{3/2}},
\qquad \epsilon_c>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ad65ba33b018c51f)

Here $\mathbf r_{ij}=\mathbf X_i(T_r)-\mathbf X_j(T_t)$ and $\epsilon_c$ is a length controlling the spatial denominator. Its magnitude is bounded by $2/(3\sqrt3\,\epsilon_c^2)$, obtained by maximizing $r/(r^2+\epsilon_c^2)^{3/2}$ at $r=\epsilon_c/\sqrt2$. Since $\delta_\eta\le1/(\sqrt{2\pi}\eta)$, finite memory and finitely many fixed-amplitude transmitters give bounded auxiliary acceleration at fixed positive $\eta,\epsilon_c$. The bound is not uniform as either regulator vanishes. The kernel's continuous zero value at $\mathbf r_{ij}=0$ supplies no physical coincidence response or stored self-energy.

The Gaussian has nonzero tails, so finite-width evaluation is an integral over emission bands and their complement, not automatically a discrete causal-root sum. A separation floor at the roots alone does not control all sampled history points. Any omitted bands, old history, endpoint neighborhoods, or transmitters require an explicit bound; spatial normalization must also account for the truncated radial domain near a newly emitted surface.

##### Regular Self-Hit Bounds

On a regular root, define the transmitter Jacobian $D_t=\partial_{T_t}g_{ij}=c_f-\hat{\mathbf r}_{ij}\cdot\mathbf V_j(T_t)$, with velocity $\mathbf V_j=d\mathbf X_j/dT$ and outward unit direction $\hat{\mathbf r}_{ij}=\mathbf r_{ij}/r_{ij}$. The dimensionless acceleration weight is $W^{\mathrm{acc}}=c_f/|D_t|$. The factor $D_t$ has speed units; it arises once when the emission-time delta is collapsed. Receiver motion controls root playback, not an extra multiplier on this acceleration.

For at most $M_i$ retained self-roots at each reception time, separation $r_{ii}\ge d>0$, and $|D_t|\ge\nu_t>0$, the canonical retained sum satisfies
$$
\|\mathbf A_{i\leftarrow i}^{\mathrm{ret}}(T_r)\|
\le \frac{M_i\kappa q_i^2c_f}{\nu_t d^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4b469a8f9f2c39e3)

Here $\kappa>0$ is the Master Equation coupling; $\kappa q_i^2$ has acceleration-times-area units. The inequality follows by bounding each root's inverse-square factor and weight, then using the triangle inequality. Each distinct same-identity root is counted once. The bound requires a uniformly finite root count, positive margins from the retained delay endpoints, and complete accounting of the retained roots. Older-history and excluded-domain contributions need separate bounds.

A simple nontrivial self-root also requires motion faster than $c_f$ somewhere between emission and reception. For a continuously differentiable path whose speed never exceeds $c_f$, the self-hit equality forces equality between chord length, path length, and $c_f\Delta$; this requires straight motion at exactly $c_f$, for which $D_t=0$. Exceeding $c_f$ is necessary for a simple root but is insufficient to establish one, and the receiver's current speed need not exceed $c_f$. These are the [interval-speed lemma's](../../../../markdown/aaa/dynamics/master-equation.md#self-hit-regime) precise limits.

Claim grade: derived for the displayed emission identities, counterexample, kernel maximum, and regular-root bound on their stated domains. A violation with those domains and normalizations unchanged would refute the corresponding result. None establishes regulator convergence, a physical self-energy, or stability.

#### Practical Guidance (Numerics and Analysis)

Choose the wake width relative to resolved path curvature and separations, but establish the integration-domain or core bound independently. Compare complete root identities and omitted contributions under time-step, history-depth, and regulator refinement. On a common regular chart, the [two-stage recovery target](../../../../markdown/aaa/dynamics/master-equation.md#auxiliary-dual-mollified-regulator-for-proof-and-computation) first takes $\eta\to0^+$ at fixed $\epsilon_c$, then $\epsilon_c\to0^+$ while separations remain positive. A different joint limit needs its own proof. Weak convergence of a selector alone does not control its product with a singular amplitude or an unbounded energy integrand.

For work bookkeeping, choose the quadratic scalar $K_{\mu,i}=\tfrac12\mu_{\mathrm{arch}}\|\mathbf V_i\|^2$, where the universal positive coefficient $\mu_{\mathrm{arch}}$ converts units and is not primitive mass. Define self-work over $[T_a,T_b]$ by
$$
\mathcal W_{\mathrm{self},i}^{\mathrm{ret}}
=\int_{T_a}^{T_b}
\mu_{\mathrm{arch}}\mathbf A_{i\leftarrow i}^{\mathrm{ret}}(T)\cdot\mathbf V_i(T)\,dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-68c3f54e20f56cb0)

This is the retained same-identity contribution to the change of the chosen kinetic scalar along an actual trajectory; omitted self-history and other transmitters supply separate work entries. If speed is bounded by $V_{\max}$, the regular-root bound above gives $|\mathcal W_{\mathrm{self},i}^{\mathrm{ret}}|\le\mu_{\mathrm{arch}}V_{\max}(T_b-T_a)M_i\kappa q_i^2c_f/(\nu_t d^2)$. Finite self-work does not assign a stored self-energy. A different kinetic scalar requires its own power coefficient, as explained in [Energy](../../../../markdown/aaa/dynamics/energy.md).

A fixed-transmitter benchmark with scalar $U=q_i\Phi_\eta$ must declare the potential $\Phi_\eta$ in the same units, core convention, history window, and branch domain as the modeled acceleration. Require independently established gradient matching $\mu_{\mathrm{arch}}\mathbf A_i=-\nabla_{\mathbf X_i}U$ for the total modeled response. Along a smooth trajectory the chain rule then gives
$$
\Delta K_{\mu,i}
=-\Delta U+\int_{T_a}^{T_b}\partial_TU(\mathbf X_i(T),T)\,dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-556a130c88e2020f)

Here each $\Delta$ means the final minus initial value. The identity reduces to $\Delta K_{\mu,i}=-\Delta U$ when the explicit-time integral vanishes; a time-independent scalar with a fixed reference zero is a sufficient condition. A stationary source position alone does not exclude switched emission, changing history cuts, or explicit time dependence. A spatially constant offset depending on time would preserve the gradient and change the endpoint difference.

Moving-transmitter and self-hit branches need the [history-aware construction routes](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md#accepted-construction-routes), which retain action variation, delivered work, and boundary exchange as distinct objects. Defining an interaction entry by the negative integral of kinetic power makes their sum constant by construction; it supplies no independent conservation theorem or no-runaway bound. Agreement between a Green-function surrogate, an auxiliary scalar-kernel comparison, and a root implementation is implementation parity unless an independent reference verifies the same law and normalization. Such agreement cannot remove $W^{\mathrm{acc}}$ from the canonical response.

The [regularization analysis](../../../../markdown/aaa/validation/simulations/action-energy/well-posedness-and-regularization.md) states the continuation and refinement obligations. Finite self-energy, a regulator-independent subtraction defining a renormalized quantity, conserved total energy, and assembly mass recovery remain open until one construction supplies their values and boundaries. A surviving dependence on core scale, wake width, history cutoff, or subtraction convention rejects the corresponding regulator-independent claim.

#### Sign-Resolved Bookkeeping

An assembly is an organized collection of architrinos; the [Noether sea](../../../../markdown/aaa/spacetime/noether-sea.md) is the proposed ambient population of neutral assemblies. Their positive- and negative-polarity wake contributions can cancel in a declared far-wake response. A small signed sum does not bound the separate magnitudes: contributions $a$ and $-a$ have zero sum and total magnitude $2|a|$. This derived algebraic fact supports recording signed acceleration, signed power, and magnitudes separately.

Polarity is not an energy sign. Work also depends on receiver polarity and velocity, and a same-identity contribution contains $q_i^2$. The [Causal Action Functional](../../../../markdown/aaa/dynamics/causal-action-functional.md#core-functional-definitions) defines a sign-blind, coupling-normalized branch-magnitude statistic with inverse-area units; its magnitude is neither physical action nor stored energy. Root records, that statistic, self-work, and any independently constructed history-energy entries retain their distinct meanings and counting conventions.

Large internal energy together with weak far-wake response remains an assembly hypothesis, graded guessed until a common branch and energy construction establishes both quantities. Sign-resolved diagnostics can reveal cancellation; they cannot by themselves distinguish physical low-energy states from high-energy states, establish shielding-induced mass, or prove stability. A claimed energy inference is rejected if it supplies only cancellation or a branch-magnitude statistic without the independent energy map.

#### Source Note

Feynman, Leighton, and Sands, *The Feynman Lectures on Physics*, volume II (1964), chapter 8, [Electrostatic Energy](https://www.feynmanlectures.caltech.edu/II_08.html), §8-6 and equation (8.35), supports the classical field-energy comparison and its point-charge divergence. It is used only as an external comparison; the delayed acceleration law and the bounds above use the declared substrate geometry and bookkeeping definitions.

### Self-Interaction Switch

An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a pointlike carrier of positive or negative polarity with no physical mass property. Its causal wake is a continuous family of spherical surfaces, each expanding from the position where it was emitted. A self-hit occurs geometrically when an earlier surface reaches the same architrino. The self-interaction switch denotes whether such roots contribute to the [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#self-hit-regime), which sums their acceleration contributions. It is a test of retained history and branch conditions, not an additional primitive switch controlled by current speed.

#### Conditions and Effects

##### Geometric Roots and the Speed Condition

Let $\mathbf X_a(T)$ be architrino $a$'s path in the Euclidean void, the fixed three-dimensional space, parametrized by absolute time $T$, the common time parameter. Write $T_t$ for emission time, $T_r$ for reception time, and $c_f>0$ for the fixed wake speed. The same-transmitter root set is

$$
\mathcal{C}_{aa}(T_r)=\{\,T_t<T_r:\|\mathbf X_a(T_r)-\mathbf X_a(T_t)\|=c_f(T_r-T_t)\,\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5c21f41edba4512c)

The equality says that the distance from the emission position equals the wake's expansion distance. A numerical search restricts this set to its declared retained history; an empty search result does not exclude roots in omitted history. Multiple roots are distinct emission times at the same reception event and must be accounted for separately.

For a continuously differentiable path, a simple positive-delay self-root requires speed greater than $c_f$ somewhere between emission and reception. A root is simple when changing emission time crosses the root condition with nonzero derivative. The reason for the speed restriction is that chord length cannot exceed path length. If speed never exceeds $c_f$ on that interval, the root equality forces chord length, path length, and $c_f(T_r-T_t)$ to be equal. This requires straight motion at exactly $c_f$, giving a nonisolated family of roots with zero transmitter derivative. It is not an ordinary simple branch. The [delay-geometry derivation](../../../../markdown/aaa/validation/simulations/action-energy/causal-set-and-delay-geometry.md#field-speed-and-super-field-speed-multiplicity) gives the full argument.

Exceeding $c_f$ is insufficient: in normalized wake-speed units $c_f=1$, the prescribed path $\mathbf X_a(T)=(-2T,0,0)$ has separation $2\Delta$ at delay $\Delta=T_r-T_t>0$, so it never satisfies the required separation $\Delta$. Conversely, [straight variable-speed history](../../../../markdown/aaa/dynamics/master-equation.md#self-hit-condition) can have simple self-roots; curvature is unnecessary, and the current receiver speed need not exceed $c_f$.

##### Regular Acceleration Contributions

At positive separation define $\mathbf r=\mathbf X_a(T_r)-\mathbf X_a(T_t)$, $r=\|\mathbf r\|$, and $\hat{\mathbf r}=\mathbf r/r$. With reception fixed, the root function is $F(T_t;T_r)=r-c_f(T_r-T_t)$. Its transmitter derivative is $D_t=\partial_{T_t}F=c_f-\hat{\mathbf r}\cdot\mathbf V_a(T_t)$, where $\mathbf V_a=d\mathbf X_a/dT$. A simple root has $D_t\ne0$. A positive transversality floor bounds $|D_t|$ away from zero on the retained branch; it controls use of the acceleration formula, not whether a geometric intersection exists.

The [canonical per-hit law](../../../../markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form) gives, for a regular self-root,

$$
\mathbf A_{a\leftarrow a}(T_r;T_t)
=\frac{\kappa q_a^2}{r^2}W^{\mathrm{acc}}\hat{\mathbf r},
\qquad W^{\mathrm{acc}}=\frac{c_f}{|D_t|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cd180315de09143c)

Here $q_a$ is the fixed nonzero polarity and $\kappa>0$ is the acceleration coupling, with $\kappa q_a^2$ having acceleration-times-area units. The dimensionless weight $W^{\mathrm{acc}}$ comes from resolving emission history at a simple root. Receiver velocity affects which history is encountered as time advances; it supplies no additional instantaneous acceleration multiplier.

A regular branch record retains positive separation and delay margins, controlled transmitter derivatives and weights, all active roots, and exclusions or bounds for omitted roots and history. A singular root with $D_t=0$ is an unresolved event requiring the applicable continuation or regularization treatment; it is not evidence that the self-interaction contribution vanishes. Finding isolated roots or evaluating this formula alone does not certify an EOM solver trajectory.

##### Coincidence and Singular Events

At an exact causal root, $r=c_f\Delta$ with $c_f>0$ and $\Delta>0$ implies $r>0$. Thus there is no coincident positive-delay root. The convention $H(0)=0$, where $H$ selects positive delay, records exclusion of the instantaneous diagonal $T_t=T_r$. It does not bound acceleration as a root approaches that endpoint or provide a finite transition through its birth. Finite-width wake evaluation and spatial regularization require their own domain and limit controls, as explained in [Self-Energy and Regularization](../../../../markdown/aaa/validation/simulations/action-energy/self-energy.md#strict-delay-and-the-self-endpoint).

##### Repulsive Character and Scale Selection

The self-interaction sign is $\sigma_{aa}=\operatorname{sign}(q_a^2)=+1$, so every regular contribution points away from the earlier emission position along $+\hat{\mathbf r}$. That direction need not point away from a chosen assembly center. An assembly is an organized collection of architrinos, and its size response depends on the projection of all contributing accelerations onto its declared geometry.

For a prescribed circle of fixed center and radius $R>0$, let $\theta$ be the angular separation between the emission and reception positions and $\mathbf e_r$ the outward unit radius at reception. Then $r=2R|\sin(\theta/2)|$ and $\hat{\mathbf r}\cdot\mathbf e_r=R(1-\cos\theta)/r=|\sin(\theta/2)|>0$ at every noncoincident root. This derived projection is outward and cannot supply the inward acceleration required to maintain the circle. The [uniform-circular analysis](../../../../markdown/aaa/dynamics/master-equation.md#super-field-speed-single-architrino-uniform-circular-self-hit) is a geometric diagnostic; self-consistent motion requires the complete partner and self contributions.

In a binary or multi-binary candidate, self-repulsion can oppose inward partner contributions on that circular geometry. A proposed minimum sustainable orbital radius $d_0$, measured from a declared center, still requires full acceleration balance and persistence under the delayed dynamics. A candidate period $P_0$ is the absolute-time duration of a repeat of the relevant complete history; its angular frequency is $2\pi/P_0$, while its cycle frequency is $1/P_0$. Establishing stability requires control of perturbations about an actual solution, including how retained history returns after a cycle. Calling a radius minimal or a frequency fastest further requires comparison across a specified family of admissible solutions. No such extremum or stable structure follows from the switch or the outward circular projection alone.

Claim grade: derived for the speed restriction, coincidence exclusion, and directional projections under their stated hypotheses. A simple self-root with no super-field-speed interval, a positive-delay causal root at zero separation, or an inward self projection on the stated fixed-center circle would refute the corresponding result. Scale selection and stable-assembly realization remain open proof obligations.

### Superposition and Locality

An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a primitive point transceiver with fixed polarity and no primitive mass. It emits a causal wake: expanding surfaces centered on its earlier positions. For fixed transmitter histories, the wake contributions add, and the [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form) postulates the vector sum of the acceleration contributions at each receiver event. This addition does not make the coupled dynamics linear: changing one trajectory changes the causal roots and weights subsequently seen by the others.

A scalar potential requires a matching construction. On one regular receiver domain, fix the histories and a finite, complete set of admitted roots. If each transmitter's contribution has a differentiable scalar representative whose negative receiver-position gradient equals its acceleration contribution, the net scalar is
$$
\Phi_{\text{net}}=\sum_i\Phi_i
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7b385746e404ec84)

Here $i$ labels the retained transmitters, $\Phi_i$ includes all their admitted roots for the same receiver, and $\Phi_{\text{net}}$ is their summed receiver-local scalar representative. All terms use the same receiver position, reception time, history, and boundary convention. Linearity of differentiation proves the corresponding finite gradient identity. The [moving-simple-root construction](../../../../markdown/aaa/dynamics/master-equation.md#superposition-and-local-wake-geometry) supplies such representatives on regular charts; it does not establish a scalar at every point, an infinite-source limit, or a conserved energy. A raw inverse-square wake density is not that scalar potential: even for a stationary transmitter its gradient has inverse-cube scaling.

#### Local Reception and Delayed Geometry

Local reception means that an acceleration is evaluated where a wake reaches the receiver. It remains dependent on earlier transmitter positions. Write $\mathbf X_r(T_r)$ for the receiver position at reception time $T_r$ and $\mathbf X_t(T_t)$ for a transmitter position at emission time $T_t$, in the [Euclidean void](../../../../markdown/aaa/foundations/euclidean-void.md), the fixed three-dimensional space, and [absolute time](../../../../markdown/aaa/foundations/absolute-time.md), the common time coordinate. A causal root satisfies $r=\|\mathbf X_r(T_r)-\mathbf X_t(T_t)\|=c_f(T_r-T_t)$ with $T_t<T_r$, where $c_f>0$ is the wake speed. Thus $r$ measures delayed separation, not the distance between the two current positions.

At a simple root, the transmitter-time derivative $D_t=c_f-\hat{\mathbf r}\cdot\mathbf V_t(T_t)$ is nonzero. Here $\hat{\mathbf r}$ points from the emission position to the receiver and $\mathbf V_t=d\mathbf X_t/dT$ is transmitter velocity. The dimensionless weight $W^{\mathrm{acc}}=c_f/|D_t|$ accounts for how transmitter motion changes the spacing of arriving wake surfaces. The per-hit acceleration magnitude is $\kappa|q_rq_t|W^{\mathrm{acc}}/r^2$, where $q_r,q_t$ are polarity amplitudes and $\kappa>0$ is the coupling constant; like polarities select the outward direction and unlike polarities the inward direction. Receiver velocity supplies no additional instantaneous multiplier.

The regular sum requires a complete admitted root set, positive separation, and a controlled nonzero transmitter derivative, as specified in [Causal Set and Delay Geometry](../../../../markdown/aaa/validation/simulations/action-energy/causal-set-and-delay-geometry.md). Self-hits obey the same conditions, with transmitter and receiver belonging to the same architrino. The zero-delay endpoint is excluded; a singular root with $D_t=0$ requires its own event or regularization treatment. A simple root can persist over a reception interval, so summing hits does not imply isolated impulses or inertial motion between root changes.

#### Conditions for Nearby Wake Dominance

Inverse-square dilution favors smaller delayed separations only when the coupling and transmitter weights are comparable. A lower bound $|D_t|\ge d_t>0$, where $d_t$ is a declared speed floor, bounds $W^{\mathrm{acc}}\le c_f/d_t$. Without such control, a farther hit can be stronger. For equal coupling magnitudes in units with $c_f=1$, a root with $r=1,D_t=1$ has geometric weight $W^{\mathrm{acc}}/r^2=1$, whereas a root with $r=10,D_t=0.001$ has weight $10$. These are compatible prescribed-history rows: at $T_r=0$ and receiver position zero, the one-dimensional transmitter paths $X_n(s)=-1$ and $X_f(s)=-0.01+0.999s$ for past emission time $s<0$ have the unique roots $s=-1$ and $s=-10$, respectively. This derived comparison does not assert that those prescribed paths solve the coupled dynamics.

Population growth also matters. In a continuum counting example with constant transmitter number density $n$, one stationary-transmitter root per source, and fixed coupling magnitude $C=\kappa|q_rq_t|$, a spherical layer of thickness $dr$ contains $4\pi n r^2\,dr$ sources. Multiplying by the per-hit magnitude $C/r^2$ gives total absolute contribution $4\pi nC\,dr$. Integrating that constant over arbitrarily large radii diverges. Exact angular cancellation can make a vector sum smaller, but the source count and inverse-square kernel alone prove neither cancellation nor absolute convergence. This example describes prescribed source geometry, not a derived population or equilibrium.

#### Controlling Omitted Wakes

A finite calculation must specify how omitted transmitters and older emissions are treated and bound their contribution on its stated domain. At a causal root, an age cutoff $T_r-T_t\le h$ is the delayed-distance cutoff $r\le c_fh$, where $h>0$ is the retained history depth. Neither cutoff is a cutoff in the transmitter's current distance. A finite history window therefore does not establish that older roots are absent or negligible.

For an absolutely summable omitted root set $\mathcal O$, the triangle inequality gives the derived bound $\|\delta\mathbf A\|\le\sum_{b\in\mathcal O}\kappa|q_rq_{t(b)}|W_b^{\mathrm{acc}}/r_b^2$, where $\delta\mathbf A$ is the omitted acceleration, $b$ labels a root, and $t(b)$ its transmitter. Requiring this bound to lie below a stated acceleration tolerance controls truncation at that receiver event. A finite bound does not alone make the tail small; trajectory-error and stability claims require additional evolution estimates.

Angular cancellation, a derived large-distance expansion, or a specified statistical population can support other error estimates when their assumptions and residuals are established. A principal-value prescription, meaning a limit with a declared symmetric cutoff, must be shown to exist; it need not give an order-independent sum. Screening or subtraction of an ambient mean requires a separate physical or boundary justification. Naming one of these treatments does not prove that it approximates the full history law. Event-local reception, spatial dominance, global summability, and an observer-level signal-speed bound are distinct claims; only the first follows directly from the stated wake support.

### Units and Constants

The action-energy simulations use normalized wake-speed units with $c_f=1$. An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a point transceiver with fixed polarity that continuously emits an expanding wake from each past position. A causal root selects an emission whose wake reaches the receiver at the chosen reception time. The [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md) assigns an acceleration contribution to each admitted root. The coupling $\kappa>0$ sets its scale, $\epsilon>0$ is the polarity-unit magnitude, and $\eta>0$ is a computational surface-width regulator when a mollified model is used. These conventions do not assign primitive mass or a physical pulse thickness to an architrino or its wake.

#### Core Symbols

- $c_f=1$: wake speed in normalized units.
- $\kappa>0$: universal acceleration coupling.
- $\eta>0$: distance width used to smooth a causal wake surface.
- $\epsilon>0$: polarity-unit magnitude; Electrino $q=-\epsilon$, Positrino $q=+\epsilon$.
- $\sigma_{q q'}=\mathrm{sign}(q\,q')\in\{+1,-1\}$.
- $r=\|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|$, with $\hat{\mathbf{r}}=(\mathbf X_{o'}(T_r)-\mathbf X_o(T_t))/r$.

Here $o$ labels the transmitter, $o'$ the receiver, $T_t$ the emission time, and $T_r$ the reception time. Position is $\mathbf X_o(T)$ and velocity is $\mathbf V_o=d\mathbf X_o/dT$ in the Euclidean void and absolute time. An admitted causal root satisfies $T_t<T_r$ and $r=c_f(T_r-T_t)>0$; the coincident-time endpoint is excluded. The sign $\sigma_{q q'}$ is positive for like polarities and negative for unlike polarities.

Writing $\mathrm L$, $\mathrm T$, and $\mathrm Q$ for length, time, and polarity dimensions, respectively, the acceleration law gives $[c_f]=\mathrm L\mathrm T^{-1}$, $[\eta]=\mathrm L$, $[\epsilon]=\mathrm Q$, and $[\kappa]=\mathrm L^3\mathrm T^{-2}\mathrm Q^{-2}$. Indeed, $W^{\mathrm{acc}}$ is dimensionless and $[\kappa\epsilon^2/r^2]=\mathrm L\mathrm T^{-2}$. These are dimensional deductions from the acceleration law, not a force or mass convention.

#### Dynamical Geometry

- Wake-speed units ($c_f=1$):
  - Choose a length unit $L_0>0$ and time unit $T_0=L_0/c_f$. Then $\widetilde{\mathbf X}=\mathbf X/L_0$, $\widetilde T=T/T_0$, and $\widetilde{\mathbf V}=\mathbf V T_0/L_0$ are dimensionless, and the numerical wake speed is $\widetilde c_f=c_fT_0/L_0=1$. All numerical examples use this convention. Kinematics still uses absolute time, the universal time parameter, and the Euclidean void, the fixed three-dimensional spatial background.
  - A change of units preserves predictions only when every dimensional input and output is converted consistently. With the polarity unit held fixed, replacing $(L_0,T_0)$ by $(aL_0,aT_0)$ with $a>0$ divides the numerical values of $r$, $T_r-T_t$, $\eta$, and $\kappa$ by $a$, while leaving numerical velocities unchanged. Ratios such as $\eta/r$ and $g_\kappa$ below are invariant when their reference scales describe the same geometry; holding the other numerical inputs fixed would change the problem.

- Coupling constant ($\kappa>0$):
  - On an admitted simple root, meaning $D_t\ne0$, the canonical contribution is $\mathbf A_{o'\leftarrow o}=\kappa\,\sigma_{q_o q_{o'}}\,\dfrac{|q_o q_{o'}|}{r^2}W_{o'\leftarrow o}^{\mathrm{acc}}\,\hat{\mathbf r}$. Here $D_t=c_f-\mathbf V_o(T_t)\cdot\hat{\mathbf r}$ measures how rapidly the causal distance gap changes with emission time, and $W^{\mathrm{acc}}=c_f/|D_t|$. At $D_t=0$ this simple-root formula is unavailable; a singular-event or regularized treatment is required.
  - Replacing $\kappa$ by $\alpha\kappa$, with $\alpha>0$, multiplies the evaluated acceleration by $\alpha$ on the same prescribed histories, polarities, and regulator prescription. Evolved histories can change their separations, root counts, and weights, so this pointwise identity does not determine an assembly's radius, period, or stability.

- Regularization width ($\eta>0$):
  - For $\Delta T=T_r-T_t$, replace the distance-gap delta $\delta(r-c_f\Delta T)$ inside the transmitter-time history integral by a smooth kernel $\delta_\eta(r-c_f\Delta T)$ normalized by $\int_{\mathbb R}\delta_\eta(u)\,du=1$. Its width $\eta$ has dimensions of length. In normalized units the gap is $r-\Delta T$. Continuous emission already gives continuous acceleration on regular causal-root branches; surface mollification does not define a physical pulse train. It also does not remove the $1/r^2$ singularity near coincidence. Smoothness requires a controlled history domain and either positive separation throughout the contributing support or a separately declared core regulator, as explained in [Numerical Recipe and Stability](../../../../markdown/aaa/validation/simulations/action-energy/numerical-recipe-and-stability.md).
  - Choose $\eta$ small relative to the resolved geometric scales, then resolve its support in both reception time and emission-time history. Locally the traversal scales are $\eta/|D_r|$ and $\eta/|D_t|$, respectively, where the derivatives are nonzero; $D_r=c_f-\mathbf V_{o'}(T_r)\cdot\hat{\mathbf r}$ measures reception-time crossing. Zero derivatives require higher-order local analysis. Small width alone proves neither numerical stability nor convergence. The evolution remains a delayed-history problem requiring retained histories, controlled interpolation, and the declared causal and memory boundaries.

- Polarity-unit magnitude ($\epsilon>0$):
  - $\epsilon$ is the fundamental polarity scale of an architrino (Electrino $q=-\epsilon$, Positrino $q=+\epsilon$). The observer-level calibration target $|e|=6\epsilon$, where $|e|$ is the elementary electric-charge magnitude, is the normalization convention $Z_e=1$ in [Parameter Ledger](../../../../markdown/aaa/validation/parameter-ledger.md#2-charge-reconstruction). It supplies charge labels for comparisons with particle measurements; it neither identifies an assembly as a particle nor inserts the measured charge into substrate dynamics.
  - Emission is continuous with constant transmitter-time density. The simple-root acceleration weight is $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$; receiver-side geometry controls signed root playback through $D_r/D_t$ and does not supply an additional arriving-strength factor.

- Sign of interaction ($\sigma_{q q'}$):
  - $\sigma_{q q'}=\mathrm{sign}(q\,q')$ selects the direction along the delayed emission-to-receiver line. Like polarities ($\sigma=+1$) accelerate along $+\hat{\mathbf r}$, and unlike polarities ($\sigma=-1$) along $-\hat{\mathbf r}$. These directions concern the past emission point; they do not by themselves determine whether the present receiver-transmitter separation increases or decreases.

- Line of action ($r$, $\hat{\mathbf{r}}$, $D_t$, $D_r$, $W^{\mathrm{acc}}$):
  - $r=\|\mathbf X_{o'}(T_r)-\mathbf X_o(T_t)\|$ is the delayed separation and $\hat{\mathbf r}$ its unit direction. Both $D_t$ and $D_r$ have speed dimensions, whereas $W^{\mathrm{acc}}$ and the playback derivative $dT_t/dT_r=D_r/D_t$ are dimensionless. Each per-hit acceleration lies along this line; the total is the vector sum over all admitted transmitter roots, including positive-delay self roots.

- Combined role in assembly scales:
  - The bare coupling defines the length $R_*=\kappa\epsilon^2/c_f^2$ and time $T_*=R_*/c_f$, as derived in [Parameter Ledger](../../../../markdown/aaa/validation/parameter-ledger.md#layer-i-two-body-scale-closure). These are units, not proofs of a smallest sustainable orbit or fastest frequency. Such extrema require an admitted solution family, acceleration balance, and stability evidence; [Binary Dynamics](../../../../markdown/aaa/dynamics/binary-dynamics.md) owns those conditional assembly claims.
  - A derived similarity of the Master Equation makes the limitation concrete. At fixed $c_f$ and $\epsilon$, if $\mathbf X_i(T)$ is a solution for $\kappa$, then $\mathbf X_i^{(\alpha)}(T)=\alpha\mathbf X_i(T/\alpha)$ is a solution for $\alpha\kappa$ on the correspondingly scaled history domain. Velocities and $W^{\mathrm{acc}}$ are unchanged, while separations and delays multiply by $\alpha$; both sides of the acceleration law therefore divide by $\alpha$. If the solution is periodic, its radius and period scale by $\alpha$. A finite-width similarity also requires $\eta\mapsto\alpha\eta$, the same normalized kernel shape, and scaling every other length, time, core, and boundary parameter. This does not establish existence or stability of any candidate, and varying $\kappa$ at fixed $\eta$ changes the regulator ratio.

- Dimensionless branch-scan controls:
  - Simulation sweeps should report dimensionless controls rather than only raw choices of $(\kappa,\epsilon,\eta,L_0,T_0)$. Choose a reference length $L_\star$ and the corresponding reference time $T_\star=L_\star/c_f$; in field-speed units, $c_f=1$ and $T_\star=L_\star$.
  - **Speed ratio:** use
    $$
    \beta_i(T)=\frac{\|\mathbf V_i(T)\|}{c_f}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-0a0bc5d65e8e1afd)

    and, for a circular path of radius $R>0$ and angular speed $\omega>0$, the speed factor
    $$
    s=\frac{R\omega}{c_f}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-dac301d02838fb90)

    State whether the retained histories remain below, cross, or remain above wake speed. Speed alone is not a self-hit switch: at $c_f=1$, the straight history $\mathbf X(T)=2T\mathbf e_x$, with $\mathbf e_x$ a fixed unit direction, has self-gap $2\Delta T-\Delta T=\Delta T>0$ for every $\Delta T>0$ and hence no self root. Simple positive-delay self roots require super-wake-speed motion somewhere in the intervening history, but that condition is not sufficient. For a complete uniform circular history, $s=1$ is the limiting zero-delay onset and nontrivial self roots occur for $s>1$; a finite retained window must still contain them.
  - **Delay/window ratio:** use
    $$
    \Theta_{\Delta T}=\frac{\Delta T_{\max}}{T_{\mathrm{win}}}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-22dec982b4dd6f58)

    where $\Delta T_{\max}$ bounds the admitted causal lookback times throughout the reported scan and $T_{\mathrm{win}}>0$ is the averaging, diagnostic, or return-map window. Use $\Delta T_{\max}=0$ for a certified empty root set. The stored history horizon $H_{\mathrm{hist}}$ must satisfy $H_{\mathrm{hist}}\ge\Delta T_{\max}$, with support and interpolation margins for a finite-width calculation. A maximum computed only from found roots cannot exclude older or missed roots: certify the search domain and its boundaries, or explicitly declare a finite-memory model or bounded omitted contribution.
  - **Regularization thickness:** use
    $$
    \hat{\eta}=\frac{\eta}{L_\star}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-1f5196ad240d203b)

    with local checks such as $\eta/r_{\min}$, where $r_{\min}>0$ is a separation floor on the contributing support. First refine numerical resolution at fixed regulators and history prescription. Then compare matched root identities and observables on the same window as $\hat\eta$ is reduced, with kernel shape, truncation, and any core prescription stated. A resolved finite-$\eta$ result remains evidence about that model even without a claim of convergence as the regulators are removed. Count agreement or two nearby widths alone does not establish convergence, and a genuine root transition requires its own event treatment.
  - **Coupling scale:** compare the per-hit acceleration scale with the reference acceleration $L_\star/T_\star^2$:
    $$
    g_\kappa
    =
    \frac{\kappa\epsilon^2 T_\star^2}{L_\star^3}
    =
    \frac{\kappa\epsilon^2}{c_f^2 L_\star}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-bdfce55a112e1b3c)

    In normalized wake-speed units this reduces to $g_\kappa=\kappa\epsilon^2/L_\star$. Equivalently $g_\kappa=R_*/L_\star$; choosing $L_\star=R_*$ makes it one. It measures coupling relative to the chosen length, not an additional bare two-body dimensionless constant. Initial-history geometry, boundaries, and regulator ratios remain separately specified.
  - **Branch/root tolerances:** for the causal-root residual
    $$
    g_{ij}(\Delta T,\phi)
    =
    \|\phi_i(0)-\phi_j(-\Delta T)\|-c_f\Delta T
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-328277424a05be28)

    Here $i$ labels the receiver, $j$ the transmitter, and $\phi_k(u)=\mathbf X_k(T_r+u)$ is the position history of either object $k=i,j$ relative to reception time, for $-H_{\mathrm{hist}}\le u\le0$ and $0<\Delta T\le H_{\mathrm{hist}}$. Define the dimensionless derivative $J=\partial(g_{ij}/L_\star)/\partial(\Delta T/T_\star)=-D_t/c_f$. The tolerances $\varepsilon_{\mathrm{root}},\varepsilon_{\mathrm{sep}},\varepsilon_J>0$ are dimensionless. A candidate must satisfy $|g_{ij}|/L_\star\le\varepsilon_{\mathrm{root}}$; acceptance also requires an isolated root and controlled interpolation and evaluation error. If $|J|\ge j_{\min}>0$ throughout an isolating interval, with derivative uncertainty included in the bound, and the normalized gap error is at most $\varepsilon_g$, the mean-value theorem bounds normalized root-time error by $(\varepsilon_{\mathrm{root}}+\varepsilon_g)/j_{\min}$.
    Distinct roots closer than $\varepsilon_{\mathrm{sep}}$ in normalized delay are unresolved at that resolution; refine their isolation or report the ambiguity without merging or discarding them. A threshold failure $|J|\le\varepsilon_J$ is a conditioning warning, not proof that $J=0$ or that a root pair is born. An interior fold requires a root with $J=0$ and the appropriate nonzero second derivative and unfolding derivative. Roots can also enter or leave the retained history through a boundary with $J\ne0$. Root regularity supplies no dynamical stability verdict.
  - A branch-scan report should therefore include at least
    $$
    (\beta_{\max}\ \text{or}\ s,\ \Theta_{\Delta T},\ \hat{\eta},\ g_\kappa,\ \varepsilon_{\mathrm{root}},\ \varepsilon_{\mathrm{sep}},\ \varepsilon_J)
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-aaa8556681b2a511)

    Here $\beta_{\max}$ is a bound over the declared retained histories and scan window; a sampled maximum must be labeled as such. Include the active causal-root ledger, initial-history functions, memory and support boundaries, regulator shape and any core scale, resolution settings, and error bounds. These records make unit changes and numerical changes distinguishable from candidate branch changes. Physical assembly, conservation, stability, solver-certification, and particle-calibration claims require their own evidence beyond this unit convention.

### Well-Posedness and Regularization

The ideal model sums delayed acceleration contributions from [causal wake surfaces](../../../../markdown/aaa/foundations/architrino.md), the expanding disturbances emitted by architrinos. Continuous emission and a surface delta do not by themselves make velocity discontinuous. An auxiliary finite-width model replaces the delta by a mollifier; its normalization, origin treatment, history functional, and convergence must be specified together. We work in normalized wake-speed units with $c_f=1$ in the following replacement; symbolic $c_f$ is retained where dimensional conversions matter.
$$
\delta(r-\Delta)\longrightarrow
\frac{1}{\sqrt{2\pi}\,\eta}
\exp\!\left(-\frac{(r-\Delta)^2}{2\eta^2}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-54e0db80794b3977)

#### Impulses Versus Smooth Acceleration

- Measure-driven dynamics:
  - For continuous emission, integrating the delta constraint over emission time gives the ordinary simple-root acceleration sum with weight $c_f/|D_t|$ on a regular chart. Locally integrable acceleration gives absolutely continuous velocity, with no jumps. A measure-driven description allows jumps only where the reception-time acceleration measure actually has atoms; discrete emission pulses or a separately specified singular transition may require that description. A surface delta in emission coordinates alone does not establish such atoms.

- Mollified causal wake surfaces:
  - A Gaussian of width $\eta>0$ has noncompact tails. It smooths the radial delta, but does not regularize the inverse-square origin singularity or prove regularity of a state-dependent history functional. Classical trajectories require the history-domain and local existence hypotheses below, including distance or core control over the entire integrated support.

- Choosing $\eta$:
  - Select $\eta$ small relative to local geometric scales (path curvature radius, inter-source spacing) as part of a declared regularization and discretization study. Small width alone neither proves approximation of the Master Equation nor maintains numerical stability.

- Distributional wake-surface normalization:
  - Treat $\delta(r-c_f\Delta)$ and $\delta_\eta(r-c_f\Delta)$ as distributions, so the invariant statement is an integrated statement against a test function, not the sampled height of the spike. For a fixed positive emission age $\Delta=T-T_t>0$, $r=\|\mathbf X-\mathbf X_0\|$, and a bounded continuous test function $f$,
    $$
    \rho_\eta(T,\mathbf X)=
    \frac{q}{4\pi r^2}\,\delta_\eta(r-c_f\Delta)\,H(\Delta)
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-e1212e0b88264975)

    must satisfy
    $$
    \lim_{\eta\to0}\int_{\Sigma_T} f(\mathbf X)\,\rho_\eta(T,\mathbf X)\,dV
    =
    \frac{qH(\Delta)}{4\pi}\int_{S^2} f(\mathbf X_0+c_f\Delta\,\hat{\boldsymbol{\omega}})\,d\Omega
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-cfd19abc35d0379a)

  - In particular, $f\equiv1$ gives the total-emission check
    $$
    \int_{\Sigma_T}\rho_\eta(T,\mathbf X)\,dV \longrightarrow qH(\Delta)
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-584741a8cc53012c)

    On a finite annulus $R_-\le r\le R_+$, the expected retained amount is
    $$
    Q_{\eta}^{\mathrm{ann}}(R_-,R_+;T)=
    qH(\Delta)\int_{R_-}^{R_+}\delta_\eta(r-c_f\Delta)\,dr
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-d4178ffb5c5f9e3f)

    The annular residual is therefore
    $$
    R_N(R_-,R_+;T)\equiv
    \frac{\left|\int_{R_-\le r\le R_+}\rho_\eta(T,\mathbf X)\,dV-Q_{\eta}^{\mathrm{ann}}(R_-,R_+;T)\right|}
    {|q|+\varepsilon_q}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-ca1da5e9188e06a9)

    Here $\varepsilon_q>0$ has polarity units. Comparing a numerical spatial integral with the independently evaluated radial Gaussian integral tests the spatial Jacobian and truncation accounting. Agreement of two sides built from the same incorrectly normalized mollifier would not test its normalization. At finite width the full spatial integral is $qH(\Delta)$ times the Gaussian probability on $r>0$, strictly between zero and one for positive age. Thus exact finite-width total emission is not preserved by this formula; the stated zero-width limit is. The residual and the separate total-emission limit test have different obligations.

- Curvilinear-coordinate hygiene:
  - Operator checks in spherical or cylindrical charts must use the Euclidean metric scale factors, not Cartesian component formulas applied to curvilinear components. For spherical coordinates $(r,\theta,\varphi)$ centered on the emission point,
    $$
    dV=r^2\sin\theta\,dr\,d\theta\,d\varphi,\qquad
    dS_R=R^2\sin\theta\,d\theta\,d\varphi
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-2514fe601e4fff90)

    and, away from $r=0$, a differentiable radial diagnostic channel $F_r(r)\hat{\mathbf{r}}$ obeys
    $$
    \nabla\!\cdot\!\big(F_r(r)\hat{\mathbf{r}}\big)=
    \frac{1}{r^2}\frac{\partial}{\partial r}\!\left(r^2F_r(r)\right)
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-7fbc1f7932406b41)

    For a twice-differentiable radial scalar $f(r)$ away from the origin,
    $$
    \Delta f=
    \frac{1}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial f}{\partial r}\right)
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-8efcb9a9ee802fdc)

    The invalid shortcut $\nabla\!\cdot(F_r\hat{\mathbf{r}})=\partial_rF_r$ omits geometric terms. Origin distributions require separate flux accounting: for example, the inverse-square radial field has zero divergence off the origin but nonzero flux through an enclosing sphere.

- Finite-limit discipline:
  - Treat finite architrino count, finite memory depth, finite step size, finite domain/window, and finite $\eta > 0$ as the first proof or simulation regime.
  - Promote large-system, continuum, or $\eta\to0$ statements only after the retained observables converge under the declared refinement path.
  - Do not replace arbitrarily large finite systems with an actual infinite medium unless the limit preserves the causal-root count, transmitter-side Jacobian floors, transmitter-side acceleration weights, work-energy residuals, and thermodynamic summaries being claimed.

- State-dependent branch-transition discipline:
  - State-dependent delay systems can lose classical branch continuation at transition points where a delayed argument crosses a branch boundary, a causal-root count changes, or a derivative-sensitive row enters a fold-layer. A finite-$\eta$ run must therefore record how the regularized trajectory crosses each such window rather than treating the crossing as ordinary time-step noise.
  - For every declared transition window $I_*=[T_*-\Delta_*,T_*+\Delta_*]$, emit
    $$
    \mathcal{T}_{\eta,*}
    =
    \big(
    I_*,
    \mathcal{L}_{\mathrm{root}}|_{I_*},
    \mathsf{status}_{\eta,*},
    \mathsf{regularization}_{\eta,*},
    \mathsf{window\_scale}_{\eta,*},
    \mathcal{Y}_{\eta,*},
    \mathcal{E}_{\mathrm{trans},*}
    \big)
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-c7f0b16f67182f63)

    where $\mathsf{status}_{\eta,*}$ is the candidate branch status, chosen from the existing simple-root, fold-layer, inactive-gap, or rejected statuses, $\mathsf{regularization}_{\eta,*}$ names the finite-$\eta$ route used through the window, $\mathsf{window\_scale}_{\eta,*}$ records the declared transition scaling, and $\mathcal{Y}_{\eta,*}$ is the set of observables promoted through that window.
  - For each promoted observable $Y\in\mathcal{Y}_{\eta,*}$, define
    $$
    E_{\mathrm{trans}}(Y;\eta,\eta/2;I_*)
    =
    \frac{\|R(Y_{\eta/2}|_{I_*})-Y_{\eta}|_{I_*}\|_{L^2(I_*,\{x_k\})}}
    {\|R(Y_{\eta/2}|_{I_*})\|_{L^2(I_*,\{x_k\})}+\varepsilon_Y}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-d9635afe98d7ad56)

    Here $R$ is the declared restriction to a common observation grid $\{x_k\}$ with fixed positive quadrature weights on retained coordinates (or an explicit quotient that removes zero-weight coordinates); it must preserve the meaning and units of $Y$. The positive floor $\varepsilon_Y$ has the units of the displayed norm. This is an adjacent-refinement diagnostic, not a convergence theorem.
  - The finite pairwise transition check passes only if
    $$
    \mathsf{status}_{\eta,*}=\mathsf{status}_{\eta/2,*},
    \qquad
    E_{\mathrm{trans}}(Y;\eta,\eta/2;I_*)\le\tau_{\mathrm{trans},Y}
    \quad\text{for every }Y\in\mathcal{Y}_{\eta,*}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-c5b6ff3e2bcbcee6)

    and every root-ledger row in $I_*$ keeps transmitter identity, branch class, and status metadata under the same matching rule used by $\Delta_{\eta,\mathrm{root}}$.
  - If the branch status flips under $\eta$ refinement, route the run to $\mathsf{branch\_root\_instability}$. If the status is stable but the promoted transition observables fail the tolerance, route it to $\mathsf{regulator\_dependence}$. If the transition record is missing, route it to $\mathsf{artifact\_incomplete}$.
  - For windows with actual propagated jumps in a declared state or derivative order, the transition record must include jump-location rows
    $$
    \mathcal{D}_{\mathrm{jump}}
    =
    \{(\xi_a,k_a,\ell_a,\xi_{\pi(a)},R_{\mathrm{jump},a})\},
    \qquad
    R_{\mathrm{jump},a}
    =
    \frac{|t_{0,\ell_a}(\xi_a)-\xi_{\pi(a)}|}
    {\max(\Delta T,\Delta h,\eta/c_f,\varepsilon_T)}
    $$

    [View →](../../../../../equation-mapping.html#corpus-equation-96f13f070ee4acb8)

    Here $\xi_a$ is a reception-time discontinuity location, $k_a$ its derivative order, $\ell_a$ its delayed branch, $t_{0,\ell_a}$ the branch emission-time map, and $\xi_{\pi(a)}$ its matched earlier discontinuity. The reception-time step $\Delta T$, history-time spacing $\Delta h$, and positive time floor $\varepsilon_T$ use the same absolute-time units. Such rows are conditional on actual jumps; they are not inferred from a zero-thickness wake alone. Unstable jump identity routes to $\mathsf{branch\_root\_instability}$; unresolved jump or interpolation convergence routes to $\mathsf{mesh\_nonconvergence}$.

- Fold-layer status is only a transition classification. A stable fold-layer row may preserve branch identity through $\eta$ refinement, but it does not prove branch-equation balance. When the run claims a corrected one-period carrier, the acceleration-balance residual for that period must also pass before the result can proceed to monodromy, $\Delta_{\mathbf{k}}$, or $\eta$-ladder persistence.

- Energetic consistency:
  - A fixed-transmitter benchmark with a verified time-independent scalar representative and compatible kinetic bookkeeping may verify $\Delta E_k=-\Delta U$ with $U=q'\Phi_\eta$ on resolved intervals. A moving-transmitter, self-hit, or open-boundary branch must instead close the history-aware energy, wake, and boundary terms defined in [Delay Dynamics and Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md). Convergence of interval integrals as $\eta\to0$ is a separate claim governed by the continuation package below; it is not implied by choosing a Gaussian mollifier.

#### Formal $\eta > 0$ Continuation Package

The regularization package for a promoted run family is
$$
\mathsf{Reg}_\eta
=
(\delta_\eta,\mathcal{A}_\eta,\mathsf{WP}_\eta,\mathsf{NR}_\eta,\mathsf{Cont}_\eta,\mathcal{F}_\eta)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7c09d5b583113615)

where $\delta_\eta$ is the mollified causal-wake kernel, $\mathcal{A}_\eta$ is the monitored trajectory class, $\mathsf{WP}_\eta$ is the existence-uniqueness statement, $\mathsf{NR}_\eta$ is the no-runaway bound, $\mathsf{Cont}_\eta$ is the continuation criterion, and $\mathcal{F}_\eta$ is a list of monitored exit conditions.

On a finite interval $[0,T]$, define a monitored class of candidate solution histories, not an initial-data existence domain. All extrema below range over $0\le U\le T$ and the indicated active branches; $V,d,\nu>0$ and the integer cap $B$ are declared bounds:
$$
\mathcal{A}_\eta(T;V,d,\nu,B)
=
\left\{
S_\eta|_{[-h,T]}:
\sup_{0\le U\le T}\|\mathbf V(U)\|\le V,\quad
\inf r_{ij,\ell}(U)\ge d,\quad
\inf|\partial_\Delta g_{ij,\ell}(U)|\ge \nu,\quad
\sup B_{ij}^{\mathrm{active}}(U)\le B
\right\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ac37c7d7f2469014)

Here $S_\eta$ denotes the candidate trajectory with its retained past, and $S_{\eta,U}$ denotes its history segment on $[U-h,U]$. Initial data must instead be specified on a past interval $[-h,0]$, with boundary data (including declared older-history treatment or a controlled tail truncation) and a fixed finite-width functional $\mathcal G_\eta$ declared independently of the unknown future. Let $\mathcal H_\eta$ be its admissible compatible-history domain, open relative to the chosen solution manifold. A joined differentiable solution requires the past endpoint derivative to equal $\mathcal G_\eta(S_{\eta,0})$. An applicable local existence-and-uniqueness theorem must verify functional differentiability or local Lipschitz and extension hypotheses in the chosen history space, including the entire finite-width integration support and memory endpoints. It then gives a unique solution for some positive local duration, not automatically for a preassigned $T$. Membership of the resulting trajectory in $\mathcal A_\eta(T;V,d,\nu,B)$ is a subsequent bound to prove. The root ledger must be generated from the solution rather than selected after it. These are conditional theorem obligations, not a verified well-posedness result for an unspecified mollifier.

The no-runaway condition requires a validated energy construction, not time-translation symmetry alone. On the same branch chart and isolated window, the packet must identify one accepted construction route from [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md), retain the corresponding boundary convention, establish the lower bound
$$
E_{\text{tot}}^{(\eta)}(T)
=
K_{\mu}(T)+E_{\text{wake}}^{(\eta)}(T),
\qquad
E_{\text{wake}}^{(\eta)}(T)\ge U_{\min}^{(\eta)}>-\infty
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4d30cffcadfb8fca)

and report
$$
\epsilon_E^{(\eta)}([0,T];\mathfrak B)\le\tau_E
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9ed22d01407d60eb)

for a predeclared tolerance $\tau_E$ that remains satisfied under temporal, history-window, and regulator refinement. Only those jointly validated rows license the finite-window kinetic bound
$$
K_{\mu}(T)
\le
E_{\text{tot}}^{(\eta)}(0)-U_{\min}^{(\eta)}
+\left|\mathcal R_E^{(\eta)}([0,T];\mathfrak B)\right|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6cec12a538a7fe68)

at the displayed endpoint on the isolated run window. To bound every constituent speed throughout that window, require the same estimate on every prefix $[0,U]$, a uniform bound on those prefix residuals, and coercivity $K_\mu(U)\ge(\mu_*/2)\sum_i\|\mathbf V_i(U)\|^2$ with a fixed $\mu_*>0$. Then each speed is bounded by the square root of twice the kinetic upper bound divided by $\mu_*$. The weights are bookkeeping coefficients, not intrinsic architrino masses. A group-motion proxy or weights tending to zero do not control internal speeds. Uniform regulator or population limits additionally require uniform bounds and a uniform coercivity floor. Preserved time-translation symmetry is a required input to an action-boundary construction, but it is not by itself a conservation or no-runaway certificate.

A sufficient continuation condition, conditional on the applicable local theorem, is
$$
\lim_{U\uparrow T}S_{\eta,U}=S_{\eta,T}\in\mathcal H_\eta
\quad\Longrightarrow\quad
\text{the solution extends to }[0,T+\delta]\text{ for some }\delta>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e9cd9e0c392ca38e)

where the limit is in the theorem's history norm and the refreshed history satisfies its compatibility and boundary-input conditions. A usable uniform extension argument must provide a neighborhood with controlled local existence constants, functional regularity, history norms, full-support distance or core bounds, memory endpoints, and active and inactive root control. The four closed numerical bounds above alone do not establish such a neighborhood or history limit.

The following are monitored threshold or asymptotic loss conditions, not the topological boundary of the history domain:
$$
\mathcal{F}_\eta
=
\{\|\mathbf V\|=V\}
\cup
\{r_{ij,\ell}=d\}
\cup
\{|\partial_\Delta g_{ij,\ell}|=\nu\}
\cup
\{B_{ij}^{\mathrm{active}}=B\}
\cup
\{E_{\text{wake}}^{(\eta)}\downarrow -\infty\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7e4921be8ddf74cc)

Reaching a declared threshold triggers review of the continuation certificate; equality at a conservative bound, especially the integer root cap, is not itself a singularity. Failure to supply a valid continuation domain or replacement bound changes the promotion status to $\mathsf{eta\_continuation\_failure}$. The divergence entry describes an asymptotic sequence, not a finite boundary point. Compatibility or functional regularity can fail without any listed equality, so this list is not exhaustive.

For the finite-$\eta$ pathology theorem target in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#finite-regulator-pathology-quarantine-theorem-target), a promoted run family must report these monitored conditions and the additional history-domain conditions as observables, not only as solver diagnostics. Divergent self-energy is routed through the $d$ or $\epsilon_c$ row, runaway behavior through the $E_{\text{wake}}^{(\eta)}$ lower-bound row, pre-acceleration through the retained-history and endpoint-convention row, and caustic blow-up through the $\nu$ and transition-status rows. The minimum residual packet is:

- root residual and root-transport residual for every retained row,
- active transmitter-side Jacobian floor, transmitter-side acceleration-weight floor or certified interval, and inactive-root gap,
- finite-memory coverage and endpoint or period-cut leakage,
- energy, momentum, and angular-momentum residuals computed with the same $\eta$, window, and endpoint convention,
- transition-observable refinement residuals $E_{\mathrm{trans}}(Y;\eta,\eta/2;I_*)$ for every fold-layer or caustic transit promoted through the window,
- $\Delta_{\eta,\mathrm{root}}$ for every active branch ledger in the $\eta$ ladder.

If any row is missing, the artifact status is $\mathsf{artifact\_incomplete}$. If a row is present but fails under refinement, the status is the corresponding continuation, regulator-dependence, or branch-root instability failure already defined above.

Adjacent-width residuals tending to zero are not a convergence criterion. For example, on a dyadic width ladder the bounded scalar sequence $Y_n=\sin(\log(n+1))$ has adjacent differences tending to zero but no limit; an unchanged root ledger does not repair this failure. After mapping every refinement into one fixed complete observation space with a norm and a fixed positive observable scale $s_Y$, require the Cauchy condition
$$
\lim_{\epsilon\downarrow0}\sup_{0<\eta,\eta'<\epsilon}
\frac{\|Y_\eta-Y_{\eta'}\|}{s_Y}=0,
\qquad
\lim_{\epsilon\downarrow0}\sup_{0<\eta,\eta'<\epsilon}
 d_{\mathcal L}(\mathcal L_\eta,\mathcal L_{\eta'})=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-45dc377fe66781af)

Here $d_{\mathcal L}$ is a declared metric on a common complete ledger space, with fixed transmitter identities, matching rules, units, and observation window. The observation norm must separate the promoted records; finite sample agreement proves convergence only of those sampled records, not of an unobserved continuum field. Restriction and interpolation maps must be stable and mutually consistent. Summable absolute adjacent increments are a sufficient alternative along one ladder; adjacent relative increments merely vanishing are not. A ladder result alone needs control between ladder points before it proves the full regulator limit displayed above. Numerical mesh, history, and boundary errors must be controlled independently of width.

Completeness gives a limit of the represented observables and ledgers; it does not show that the limit is an admissible Master Equation solution. That requires passing the governing equation and its boundary conditions to the limit, controlling singular roots and any lost history, and proving the limiting ledger remains in the claimed domain. Otherwise the result remains finite-$\eta$ evidence or convergence of specified diagnostics only.

## Entropy

Entropy quantifies uncertainty under a declared measure and description. In $\mathbb{A}\mathbb{A}\mathbb{A}$ it is not a primitive substance, a field in the [Euclidean void](../../../../markdown/aaa/foundations/euclidean-void.md)—the fixed three-dimensional spatial container—or the generator of [absolute time](../../../../markdown/aaa/foundations/absolute-time.md). This chapter distinguishes uncertainty about which retained record occurs from uncertainty about the complete histories compatible with one observed record. Neither quantity is an independent gravitational mechanism.

This chapter collects the entropy rule used across time, energy, measurement, computation, horizon, and cosmology discussions. The central discipline is the same-record rule: an analysis may not fit entropy, temperature, flux, probability weights, apparatus cost, or horizon labels from separate hidden ensembles. If a thermal, quantum, horizon, or computational comparison is claimed, the entropy appearing in that comparison must be a projection of the same record that supplies the other quantities.

### Plain-Language Reading

One use of entropy measures the hidden detailed stories compatible with what a record can see. Many exact arrangements can project to the same coarse record of a room. A different use measures uncertainty about which room record will be observed. These are conditional history entropy and record-outcome entropy, respectively; they answer different questions even when computed from the same preparation.

This is also why visible disorder is only a shortcut, not the definition. A jagged, broken, or visually mixed object can still have lower entropy than a smoother thermal state if fewer complete histories are compatible with its retained record. In this chapter, disorder language is acceptable only when it tracks the declared measure, macrostate partition, and unresolved history count.

In $\mathbb{A}\mathbb{A}\mathbb{A}$ terms, inherited entropy language usually measures unresolved path history without naming it that way. An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a primitive pointlike entity carrying one polarity, and its causal wake is the expanding record emitted along its path. Heat spreading, phase scrambling, apparatus irreversibility, and horizon bookkeeping all express the same pressure: a finite record no longer retains enough exact architrino, assembly, causal-wake, boundary, and Noether sea history to reconstruct one unique detailed past.

Entropy remains useful because it audits coarse descriptions. It asks whether a measurement record is really stable, whether heat and work bookkeeping close, whether computation or memory reset has a physical cost, whether a horizon label count comes from real boundary records, and whether an analysis is using one hidden record for entropy while using another for temperature, flux, or probability. In that sense, entropy is not fundamental ontology, but it is a powerful test of whether an effective description is physically honest.

A complete universe path history determines its realized record, but does not by itself assign probabilities to alternative histories. An entropy calculation also needs a declared preparation measure or counting reference. The record map specifies which histories are grouped together; the measure specifies their weights.

The retained record may also include incoming causal-wake and potential data. A wake-inclusive entropy measures how many complete source and path-history configurations could produce the same incoming potential record, boundary-wake record, or apparatus response in the declared window. This is the form needed when measurement, radiation, horizon, or Noether sea thermodynamic bookkeeping depends on incoming causal structure rather than only on material state variables inside the window.

A common thermodynamic lesson can therefore be restated without changing the ontology: the same amount of energy can be more or less usable depending on how concentrated, phase-organized, spectrally sharp, or gradient-bearing the retained record is. Energy conservation belongs to the full same-record ledger. Entropy asks how much of that ledger has been dispersed into unresolved alternatives.

The quantum version says the same thing in a sharper language. A complete comparison state may remain pure or measure-preserving, while a subsystem looks mixed after the rest of the entangled record has been placed outside the access window. In $\mathbb{A}\mathbb{A}\mathbb{A}$, that is not proof that information is a primitive substance. It is another record-coarse-graining: the retained channel cannot carry the full compatible path-history and correlation record.

### Core Definition

Let $\mu_T$ be a measure on complete deterministic histories compatible with a declared preparation. In a deterministic substrate this measure is not fundamental randomness. It is the pushforward of preparation-limited ignorance over the unresolved initial history and incoming-wake data. If the preparation fixes the present record at $T_{\mathrm{prep}}$ only up to a retained history depth $h$, let $\nu_{\mathrm{prep}}$ be the measure on the unfixed segment $[T_{\mathrm{prep}}-h,T_{\mathrm{prep}}]$ and let $\mathcal{F}_{T_{\mathrm{prep}}\to T}$ be the deterministic delayed-flow map. Then

$$
\mu_T
=
\left(\mathcal{F}_{T_{\mathrm{prep}}\to T}\right)_*\nu_{\mathrm{prep}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d02a207cc2ecbebe)

A pushforward assigns an outcome set the probability of all input histories mapped into it: $\mu_T(B)=\nu_{\mathrm{prep}}(\mathcal F_{T_{\mathrm{prep}}\to T}^{-1}(B))$. The preparation must supply enough history and incoming-wake data to define this delayed flow on its stated domain. Probabilities describe unresolved preparation data, not stochastic substrate law. Multiple deterministic basins can then yield a distribution of record-limited outcomes.

Let $W(T)$ be the access window and let $\mathcal{Q}$ be the coarse-graining used by a Physical Observer, apparatus, or simulation record. The record projection

$$
\Pi_{\mathcal{Q},W}:\Gamma_T\longrightarrow \mathcal{Z}_{\mathcal{Q},W}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c51d1c26cf596fd3)

maps complete histories into retained record variables. Here $\Gamma_T$ is the preparation-conditioned complete-history space at absolute time $T$, and $\mathcal{Z}_{\mathcal{Q},W}$ is the retained record-state space selected by the coarse-graining and access window. The pushed-forward record measure is

$$
\nu_{\mathcal{Q},W,T}
=
(\Pi_{\mathcal{Q},W})_*\mu_T
=
(\Pi_{\mathcal{Q},W})_*
\left(\mathcal{F}_{T_{\mathrm{prep}}\to T}\right)_*
\nu_{\mathrm{prep}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d5fa004c9aae8977)

and its record-outcome entropy is

$$
S_{\Pi,W}(T)
=
k_B\,\mathcal{H}\!\left(\nu_{\mathcal{Q},W,T}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-652414f6f55d17de)

where $\mathcal H$ is Shannon entropy for a discrete record. Thus $S_{\Pi,W}=k_BH(Z)$ for the random retained record $Z=\Pi_{\mathcal Q,W}(X)$ of a history $X$. It measures uncertainty about which record occurs, before that record is observed.

On a continuous record space, the entropy functional also requires a declared reference measure $\lambda_{\mathcal{Q},W}$. When $\nu_{\mathcal{Q},W,T}$ is absolutely continuous with respect to that reference, write

$$
\mathcal{H}_{\lambda_{\mathcal{Q},W}}
\!\left(\nu_{\mathcal{Q},W,T}\right)
=
-
\int_{\mathcal{Z}_{\mathcal{Q},W}}
\log\!\left(
\frac{d\nu_{\mathcal{Q},W,T}}
{d\lambda_{\mathcal{Q},W}}
\right)
d\nu_{\mathcal{Q},W,T}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7ae0d5858da7a312)

Bare differential entropy is chart-dependent, so neither the coordinate chart nor its volume element may remain implicit in a quantitative entropy claim.

For discrete histories, the conditional inference entropy of one observed record $z$ is $S^{\mathrm{inf}}(z)=k_BH(X\mid Z=z)$. Conditioning means restricting the preparation to the fiber $\Pi^{-1}(z)$ and dividing by its positive probability. Averaging over records gives $S^{\mathrm{inf}}=k_BH(X\mid Z)$ and the chain rule $k_BH(X)=S_{\Pi,W}+S^{\mathrm{inf}}$. An observable constant on each fiber may still vary between fibers and contribute to record-outcome entropy; unresolved variation within a fiber instead contributes to conditional inference entropy.

For example, take four equiprobable histories. A constant record has $H(Z)=0$ and $H(X\mid Z)=\log4$; a record distinguishing two equal pairs has both entropies equal to $\log2$; an exact record has $H(Z)=\log4$ and $H(X\mid Z)=0$. Refining the record increases its outcome entropy and decreases the average hidden uncertainty, with their sum unchanged. Conditional entropy in a particular nonuniform subfiber need not decrease under refinement; the monotonicity statement concerns the average.

The exact data-processing statement concerns distinguishability between candidate history measures. Here $D_{\mathrm{KL}}(\mu\|\mu')=\int\log(d\mu/d\mu')\,d\mu$ is the Kullback–Leibler divergence: the expected logarithmic likelihood ratio. It is infinite when the second measure assigns zero weight to an event of positive first-measure weight. For two preparation-conditioned measures $\mu_T$ and $\mu'_T$ on the same history domain,

$$
D_{\mathrm{KL}}
\!\left(
(\Pi_{\mathcal{Q},W})_*\mu_T
\mathrel{\|}
(\Pi_{\mathcal{Q},W})_*\mu'_T
\right)
\le
D_{\mathrm{KL}}
\!\left(
\mu_T
\mathrel{\|}
\mu'_T
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-545fdfd3ca357464)

Projection cannot increase the retained record's ability to distinguish the two candidate history ensembles; this is the data-processing inequality for relative entropy, whose classical form uses the divergence introduced by [Kullback and Leibler (1951)](https://doi.org/10.1214/aoms/1177729694). This loss of distinguishability is not automatically an increase of Shannon or thermodynamic entropy; an entropy-growth claim still requires the fixed reference measure, coarse-graining, access window, and boundary ledger declared above.

For a discrete coarse partition with probabilities $p_\alpha$, the record entropy takes the Gibbs/Shannon form introduced for communication ensembles by [Shannon (1948)](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x):

$$
S_{\mathcal{Q}}
=
-k_B\sum_{\alpha}p_\alpha\log p_\alpha
$$

[View →](../../../../../equation-mapping.html#corpus-equation-07a57793d3877ba2)

For the Boltzmann count of one retained macrostate, let $\lambda$ be a declared counting or phase-volume measure and let $\lambda_0$ be the reference cell that makes the count dimensionless. Define

$$
\Omega_{\mathcal{Q},W}(T)
=
\frac{\lambda\!\left(\Gamma_{\mathcal{Q},W(T)}\right)}{\lambda_0},
\qquad
S^{\mathrm B}_{\mathcal{Q},W}(T)
=
k_B\log \Omega_{\mathcal{Q},W}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3004d4ff5fe0f531)

where $\Gamma_{\mathcal{Q},W(T)}$ is the set of complete microhistories compatible with the retained macroscopic records in that window. The measure $\lambda$ is not the normalized preparation probability $\mu_T$: inserting a probability directly into $k_B\log\mu_T(\Gamma)$ would give a nonpositive log-probability rather than a Boltzmann count.

This Boltzmann log-volume is distinct from $H(Z)$. For a finite fiber with uniform conditional weights, $S^{\mathrm{inf}}(z)=k_B\log|\Pi^{-1}(z)|$ agrees with its Boltzmann count. Without uniform weights, conditional Shannon entropy can be smaller than that log-count. Identification of either expression with thermodynamic entropy requires the physical state-counting and heat/work reduction appropriate to the comparison.

In a discrete exact record, each observed fiber contains one history and its conditional inference entropy is zero. The ensemble of exact records can still have nonzero outcome entropy $k_BH(X)$. In a continuous history space, conditioning on a zero-probability record requires a specified regular conditional measure or limiting construction; a singleton does not by itself define differential entropy. Thermodynamic macrostates group histories by physically retained pressure, temperature, density, spectral, boundary, apparatus, or control variables.

The quotient $\Gamma_T/\!\sim_{\mathcal Q,W}$ is the set of equivalence classes with the same record. Refining it shrinks each active fiber, so its Boltzmann log-volume cannot increase at fixed counting reference, while record-outcome entropy cannot decrease for finite discrete partitions. Neither direction is a universal thermodynamic law.

#### Measure-Domain and Flow Guardrail

The measure notation above is conditional on a declared delayed-history domain. For a finite retained memory depth $h$ and regularization $\eta>0$, one admissible setting is a path-history space
$$
\mathfrak{X}_{h,\eta}
=
C\!\left([-h,0];\mathcal{Z}_{\eta}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-88e352bcac5be834)

where $\mathcal{Z}_{\eta}$ is the declared regularized state space for $\mathsf Z=(\mathbf X,\mathbf V)$; a finite-dimensional Galerkin or return-section chart is another admissible setting when its projection error is included in the record. The preparation measure must be defined on that domain, and the delayed flow must at least be measurable on the retained window.

Conservation of fine-grained entropy requires an invertible flow preserving the declared reference measure, with regularization, endpoints, and memory-boundary conventions fixed. Quasi-invariance alone preserves null sets, not volumes: scaling a uniform variable from $[0,1]$ to $[0,2]$ raises its differential entropy relative to fixed Lebesgue measure by $\log2$. A non-volume-preserving flow requires the corresponding logarithmic Jacobian or Radon–Nikodym correction; a transported reference must be named explicitly. Determinism alone does not provide a Liouville theorem for a delayed system. Limits $h\to\infty$ or $\eta\to0$ remain separate closure targets.

#### Receiver Inference Fibers and Provenance Graphs

A receiver construction makes the distinction concrete. A causal root is a prior emission time whose expanding wake meets the receiver at the reception event; several roots may contribute. For receiver $i$ at $(\mathbf X_i(T),T)$, let the retained hit record be

$$
\mathcal{H}_i^{\mathrm{hit}}(T)
=
\left\{
\left(\ell_\rho,\|\mathbf{A}_\rho\|\right)
\right\}_{\rho\in R_i(T)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c1a96d4138be1abb)

where $\rho\in R_i(T)$ indexes an active received root, $\ell_\rho$ is the retained unoriented line of action, and $\|\mathbf{A}_\rho\|$ is the retained hit strength. If an apparatus retains oriented directions or source tags, those data are added to $\mathcal{H}_i^{\mathrm{hit}}$ explicitly. The receiver inference fiber is

$$
\Gamma_i^{\mathrm{hit}}(T)
=
\left\{
\gamma\in\Gamma_T:
\text{the delayed branch sum of }\gamma
\text{ reproduces }
\mathcal{H}_i^{\mathrm{hit}}(T)
\right\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7cdb17d11b9d0cd8)

and the receiver-hit entropy is

$$
S_i^{\mathrm{hit}}(T)
=
k_B\,\mathcal{H}
\left(
\mu_T\big|_{\Gamma_i^{\mathrm{hit}}(T)}
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5e11552e3011c989)

This is conditional inference entropy on the receiver's fiber, not the entropy of the distribution of possible hit records. The electrino/positrino antipode ambiguity and surrogate-location recast in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#informational-ambiguity-at-the-receiver) establish a local inference ambiguity. Equal hit records alone do not define an admissible transformation of complete histories. A measure-preserving involution additionally requires a full-history map that stays admissible, returns the original history when applied twice, and preserves the preparation weights. Swapping two compatible histories of weights $0.9$ and $0.1$ preserves their common record but not their measure. Computing the fiber entropy requires the stated weights or an explicit finite counting model.

The restricted probability measure in this formula is normalized by the fiber probability, which must be positive and finite. For a zero-probability fiber this elementary restriction is undefined; a regular conditional distribution, if supplied, is a separate construction.

For many retained roots, a causal-wake provenance graph has roots as vertices and joins roots assigned to a common transmitter worldline segment. Write $G_{\mathrm{prov}}(W;\gamma)$ when that assignment is supplied by one candidate complete history $\gamma$. If retained source tags determine the edges, they define an observed graph $G_{\mathrm{prov}}(W)$; otherwise the conditional history measure induces a distribution over possible graphs. Hidden transmitter identities do not automatically specify one observed graph.

Connected components then encode shared provenance, and an edge crossing an access cut records a shared source on opposite sides. These structures help organize concordance, unresolved boundary assignments, and wake escapement. They do not supply entropy by topology alone: the compatible assignments and their probabilities must be specified for each use.

### Minimum Specification

Every entropy statement in $\mathbb{A}\mathbb{A}\mathbb{A}$ should declare five ingredients before the number is treated as physical. First, it should name the preparation and measure $\mu_T$ on compatible deterministic histories. Second, it should name the access window $W(T)$ and retained record carrier: apparatus state, boundary wake data, Noether sea state, Physical Observer record, or simulation record. Third, it should name the coarse-graining $\mathcal{Q}$ and the projection $\Pi_{\mathcal{Q},W}$. Fourth, it should identify the entropy functional and state the comparison job: work availability, heat flow, coding, measurement locking, horizon label counting, cosmology, or another defined use. Fifth, for open windows, it should include boundary flux and record-change residuals rather than silently treating the window as isolated.

This checklist is not extra ontology. It is the minimum context needed for an entropy claim to say something definite. Without these ingredients, a phrase such as "the entropy increased," "the system is maximally entropic," or "information was lost" has not yet specified which alternatives were unresolved, which record retained them, or which comparison class made the claim meaningful.

### Temperature as a Same-Record Ensemble Variable

Temperature inherits the same discipline. It is not a primitive substrate property of an architrino, a single Noether braid, or the Euclidean void. It is an effective ensemble variable admitted only when a declared coarse-graining retains enough accessible energy exchange, state counting, and local stability for a thermodynamic or kinetic readout to be meaningful.

A minimal temperature-availability record should declare the ensemble, retained window, measure, energy ledger, fixed inventory, fixed volume or access variable, retained Noether sea state, equilibrium or thermalization residual, and observer handoff. Schematically,

$$
\mathcal A_T(W)
=
\left(
\mathcal Q,
W,
\mu,
E_{\mathcal Q,W},
\mathcal N,
\mathcal V,
\theta_{\text{sea}},
\mathcal R_{\mathrm{eq}},
\mathcal O_{\mathrm{obs}}
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7fa143c0847a4786)

where $\mathcal R_{\mathrm{eq}}$ records whether local thermodynamic equilibrium, detailed balance, or another thermalization condition has been derived, and $\mathcal O_{\mathrm{obs}}$ records how the temperature is measured, redshifted, or reconstructed. If $S_{\mathcal Q,W}$ is physical entropy and the derivative is stable inside the declared record, the temperature channel is

$$
\frac{1}{T_{\mathcal Q,W}}
=
\left(
\frac{\partial S_{\mathcal Q,W}}
{\partial E_{\mathcal Q,W}}
\right)_{\mathcal N,\mathcal V,\theta_{\mathrm{sea}},\mathcal C^{\mathrm{ctrl}}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e50470a88034bb5c)

The derivative is taken along the admitted thermal state family, with inventory, volume, sea parameters, and external controls fixed; any other independently varying state variables must likewise be declared and held fixed. Here $S_{\mathcal Q,W}$ denotes the justified thermodynamic entropy, not arbitrary record-outcome entropy. A kinetic temperature is a special thermal comparison, available only when the accessible velocity or mode distribution has thermalized. For example, a Maxwell–Boltzmann comparison may be used only after the retained record shows

$$
f_{\mathcal Q}(\mathbf{v};\theta_{\text{sea}})
\approx
f_{\mathrm{MB}}(\mathbf{v};T_{\mathrm{kin}})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d05af14c09f7f759)

inside a declared tolerance. Without that ensemble measure or entropy-energy derivative, a high cadence, high internal energy, strong medium response, or local excitation is not yet a temperature.

At human scales, the temperature of matter is therefore a bulk property of Standard Model assemblies and their accessible modes. Atoms, molecules, solids, and plasmas redistribute energy through translational motion, molecular rotation and vibration, electron-envelope excitation, lattice or phonon occupation, photon exchange, recoil, and local Noether sea response. The scalar temperature summarizes the accessible distribution after coarse-graining; it does not measure all shielded internal assembly energy, and it is not a hidden sink for event-ledger imbalance. If a channel becomes heat, the event record must still route the energy into named electron-envelope, bonding or lattice, Noether sea, recoil, remnant, boundary, or radiation rows.

For Noether sea cadence transport, the same-record condition means temperature may bias the rates of accepted branch-ledger transitions but may not be treated as a direct single-braid heat property. The theorem target is stated in [Noether Sea](../../../../markdown/aaa/spacetime/noether-sea.md#temperature-conditioned-branch-transition-target).

### Work Availability and Energy Spread

Traditional thermodynamics often introduces entropy as a measure of energy spread. In this chapter that is the work-availability face of record coarse-graining. A hot reservoir, chemical store, coherent photon-channel stream, or gravitational potential gradient is low entropy only relative to a work channel and comparison record that can use the concentration. After the same energy is distributed among many thermal, boundary, or wake-history microrecords, the total energy ledger may still close, but the retained record supports less extractable work.

For a fixed reference bath or readout channel with temperature $T_R$ declared by the same record, define the availability diagnostic

$$
A_{\mathcal{Q},W}^{(T_R)}(T)
=
E_{\mathcal{Q},W}(T)
-
T_R S_{\mathcal{Q},W}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9e9e516ea1e74787)

Here $S_{\mathcal Q,W}$ must be thermodynamic entropy for the same effective state and reservoir model. The usual work bound additionally assumes a closed material system, one bath at fixed strictly positive temperature $T_R>0$, the first- and second-law thermal comparison, and a declared useful-work channel with control, reset, and boundary costs included. Under these assumptions,

$$
W_{\mathrm{useful}}
\le
A_{\mathcal{Q},W}^{(T_R)}(T_i)
-
A_{\mathcal{Q},W}^{(T_R)}(T_f)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3adfd7250e4ba0ba)

with any remaining control or boundary terms stated separately. This is an effective recovery comparison, not a theorem obtained by inserting arbitrary $H(Z)$ into $E-T_RS$. Increasing thermodynamic entropy at fixed energy reduces this availability within that comparison.

For resource-theory uses, the maximum work must also be indexed by the allowed apparatus control and readout class. Let $\mathcal{C}^{\mathrm{ctrl}}_W$ denote the declared controls, measurements, feedback operations, and reset operations available in the window, and let $R_f$ denote the required final record. Then the same physical system supports the diagnostic

$$
W_{\max}\!\left(\theta_W;\mathcal{C}^{\mathrm{ctrl}}_W,R_f\right)
=
\sup_{\alpha\in\mathcal{C}^{\mathrm{ctrl}}_W}
\Delta E_{\mathrm{weight}}\!\left[\alpha:\theta_W\to R_f\right]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ca4951d25b4b8f31)

The weight increment is net work after control, measurement, feedback, and reset costs; $\theta_W$ is the initial physical record. Only processes that attain the required $R_f$ enter the supremum. If none do, that constrained optimization is infeasible. A broader availability envelope may explicitly include a no-extraction process with zero work and its compatible final record. Knowledge of a controllable distinction matters only through an available physical record and control channel.

This also disciplines heat-death language. A claim that a universe window has no usable work left is not a bare statement about the complete microstate; it is a statement about a declared class of controls, readouts, reservoirs, and final records. For a control family $\mathcal{C}^{\mathrm{ctrl}}$ over admissible windows, the remaining work-availability envelope can be written schematically as

$$
\mathcal{A}_{\mathrm{use}}(T;\mathcal{C}^{\mathrm{ctrl}})
=
\sup_{W,R_f}
W_{\max}\!\left(\theta_W(T);\mathcal{C}^{\mathrm{ctrl}}_W,R_f\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2d244d05e174e24c)

This envelope distinguishes exposed gradients from internal assembly energy whose accessibility may depend on shielding. As a separate gross-exposure proxy, for fixed nonnegative internal-energy accounts define

$$
E_{\mathrm{exposure}}^{\max}
=
\sup_{\alpha\in\mathcal C^{\mathrm{ctrl}}_{\mathrm{shield}}\cup\{0\}}
\sum_A
\left(\zeta_{\mathrm{probe},\alpha}(A)-\zeta_{\mathrm{probe},0}(A)\right)_+
E_{\mathrm{internal}}(A)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c57f5580363bf27d)

Here $\mathcal C^{\mathrm{ctrl}}_{\mathrm{shield}}$ contains the declared leakage-changing operations, $0$ denotes doing nothing, and $[x]_+=\max(x,0)$. The proxy is zero when no such change is available. It estimates increased exposure and omits extraction efficiency, control/reset costs, changes of internal energy, and final-state constraints. Actual availability is computed by $W_{\max}$ on a cost-complete process. In normalized units $c_f=1$, an abstract process exposing one energy unit at a control cost of two has proxy one and net work minus one. The example distinguishes objectives; it does not establish a physical de-shielding process.

Separate exposed-energy and shielding optima can be added only if their controls, resources, costs, and final constraints are separable and jointly attainable. If admissible controls yield contributions $(1,0)$ or $(0,1)$, their joint maximum is one although the sum of separate maxima is two. Exhaustion of exposed gradients alone therefore does not settle availability when additional shielding controls are admitted.

A proposed assembly inertial-response map does not by itself establish extractable energy. In the trace ansatz of [Energy](../../../../markdown/aaa/dynamics/energy.md#emergent-inertia-mass-from-shielded-energy), assume the prefactor $\alpha_{\mathrm m}E_{\mathrm{internal}}/c_{\mathrm{eff},0}^2$ is positive, where $\alpha_{\mathrm m}$ is the proposed map coefficient and $c_{\mathrm{eff},0}$ its reference effective propagation speed. The exact positivity criterion for the scalar trace coefficient $m_{\mathrm{tr}}$ is

$$
m_{\mathrm{tr}}>0
\quad\Longleftrightarrow\quad
B+C>0,
\qquad
B=\zeta_{\mathrm{probe}}(A)(1+\delta\mathcal M_0),
\quad
C=\frac13\mathcal Z_{\mathrm{tf},ab}(A)\delta\mathcal M_{\mathrm{tf}}^{ab}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-00d5e9889b634686)

The contraction $C$ is signed. The stronger bound $B>|C|$ is sufficient, not necessary: $B=1$, $C=1.62$ gives a positive trace bracket $2.62$ while failing that bound. Here $m_{\mathrm{tr}}$ is a candidate scalar summary of an assembly response tensor, not a derived physical mass or an architrino property. Positive trace proves neither positive response in every direction nor usable work. Mass formation and its relation to gravitational response remain open. Extraction must respect the declared control and final-state class; assembly dissociation is permissible when that class admits it, while a protocol requiring the original assembly to survive excludes it.

A heat-death statement for that control family means $\mathcal{A}_{\mathrm{use}}$ tends to zero or below the declared operational threshold. It does not prove that every possible future record system, assembly class, or Noether sea access channel has no usable distinction. It proves only the exhaustion of usable gradients and accessible shielded reservoirs for the stated comparison class.

For open windows, the same point must be stated with boundary records. A planetary, biological, or engineered window may receive and emit nearly equal total energy while still being driven by low-entropy input. The relevant record distinguishes incoming concentrated photon-channel packets, chemical gradients, or potential-gradient data from outgoing lower-frequency radiation, heat, and boundary-wake history:

$$
\mathcal{B}_{\partial W}^{\mathrm{therm}}
=
\left(
\dot E_{\mathrm{in}},
\rho_{\mathrm{in}}(\nu,\Omega),
\dot E_{\mathrm{out}},
\rho_{\mathrm{out}}(\nu,\Omega),
\mathcal{B}_{\mathrm{wake}}
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-023b39cf30d1f321)

where $\rho_{\mathrm{in}}$ and $\rho_{\mathrm{out}}$ are retained spectral/angular records, not new ontological fluids. The entropy claim is physical only when this boundary record is the same one used for energy flux, internal work, heat, and observer readout.

### Complexity and Driven Intermediate Windows

Entropy and complexity answer different questions. Entropy compares how many compatible histories remain unresolved after a coarse-graining. Complexity asks whether the path between low-entropy and high-entropy records passes through organized intermediate structures. Low entropy can be simple, high entropy can be simple, and the interesting dynamics often occur in a driven window between them.

For an effective thermodynamic regime with an additive inside/environment account, one class of organization-maintaining processes satisfies

$$
\Delta S_{\mathcal{Q},W}^{\mathrm{inside}}
+
\Delta S_{\mathcal{Q},\partial W+\mathrm{env}}^{\mathrm{export}}
\ge
0,
\qquad
\Delta S_{\mathcal{Q},W}^{\mathrm{inside}}\le 0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-862813fe9924497e)

where both terms denote thermodynamic entropy and include the same boundary exchanges. The second inequality specifies this process class, not all organized systems: a maintained steady state can have zero internal change while producing and exporting entropy. General correlated record entropies require $H(A,B)=H(A)+H(B)-I(A;B)$, where mutual information $I$ measures the information shared between the two records. A reversible map $(X,0)\mapsto(X,X)$ for a fair bit preserves joint entropy but raises the sum of marginal entropies by $\log2$ through correlation. That increase alone is not physical entropy production.

Origin-of-life and metabolism-first arguments are useful comparison pressure at this level. They do not show that entropy creates life, and they do not add biological ontology to $\mathbb{A}\mathbb{A}\mathbb{A}$. They say that a plausible prebiotic reaction window must name usable gradients, compartment-like retention, reaction throughput, and entropy export. In native terms, that becomes a finite-window reaction-ledger problem: the source record must show how low-entropy chemical, photon-channel, geothermal, or potential-gradient input is converted into persistent organized records while the boundary ledger exports a larger entropy burden.

A provisional assembly diagnostic can compare coherent and incoherent records. Fix finite alphabets of sizes $n_{\mathrm{coh}},n_{\mathrm{incoh}}\ge2$, a window, and a common preparation measure. Declare which retained variables represent phase-locked behavior and which represent the background; their pushforward distributions define the marginal record-outcome entropies $S^{\mathrm{coh}}$ and $S^{\mathrm{incoh}}$. Use the fixed normalization $S^{\max}=k_B\log\max(n_{\mathrm{coh}},n_{\mathrm{incoh}})$, retaining only jointly admissible distributions induced by the same histories. Then define

$$
\mathcal{C}_W
=
\frac{S_{\mathcal{Q},W}^{\mathrm{incoh}}}
{S_{\mathcal{Q},W}^{\max}}
\left(
1
-
\frac{S_{\mathcal{Q},W}^{\mathrm{coh}}}
{S_{\mathcal{Q},W}^{\max}}
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7cefab91c3835353)

Writing the two normalized marginal entropies as $x$ and $y$, this score is $x(1-y)$ and peaks at $(1,0)$ on the full unit square. This is a derived property of the score, not a stability theorem. Its association with stable assemblies is a guessed diagnostic hypothesis to test on a fixed assembly/background family; changing unrelated background noise can alter the score without changing core dynamics. Stability must be established independently from actual admissible trajectories and their perturbations. Stable assemblies away from the proposed ridges, or unstable assemblies on them, would reject that association.

### Mapping in from Standard Entropies

Legacy entropy formulas survive as effective projections with different prerequisites.

Clausius entropy, $dS=\delta Q_{\mathrm{rev}}/T_{\mathrm{temp}}$, is licensed only in a regime where the reversible comparison class, heat channel, and temperature channel are defined by the same physical record. Without that record, the formula is a comparison mnemonic rather than a substrate claim.

The Clausius definition also has a direction of dependence that must not be reversed. A cycle statement can be made without entropy:

$$
\oint \frac{\delta Q}{T_{\mathrm{temp}}}\le 0,
\qquad
\oint_{\mathrm{rev}}\frac{\delta Q_{\mathrm{rev}}}{T_{\mathrm{temp}}}=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-eb3ae6f3bd77fe38)

for the declared heat reservoirs, temperature scale, and reversible comparison class. Only after that integrability condition is available does the entropy difference

$$
\Delta S_{\mathrm{Cl}}
=
\int_{A}^{B}\frac{\delta Q_{\mathrm{rev}}}{T_{\mathrm{temp}}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-427412577e15da0c)

become path-independent. In this chapter, a claim that "entropy broke the second law" must therefore specify which entropy is being used. If the Clausius integrability condition fails, the thermodynamic entropy used in that comparison was not well-defined in the first place.

One candidate obstruction to integrability is a Noether sea response that fails to return over the thermodynamic cycle. Let the sea-retuning lag be

$$
\Lambda_{\text{sea}}(W)
=
\frac{
T_{\text{retune}}\!\left(\theta_{\text{sea}}\right)
}{
P_{\text{cycle}}
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-de8aeecf345df1bf)

where $T_{\text{retune}}$ is the relaxation time for the Noether sea response variables retained by the record and $P_{\text{cycle}}$ is the duration of the reversible-comparison cycle. The condition $\Lambda_{\text{sea}}\ll1$ is neither necessary nor sufficient by itself for a state function; it is a scale-separation diagnostic. When $\Lambda_{\text{sea}}\gtrsim1$, cycle-scale hysteresis becomes likely and must be measured. A nonzero period $\oint\delta Q_{\mathrm{rev}}/T_{\mathrm{temp}}$ on the declared comparison cycle, not the timescale ratio alone, is the obstruction to path independence.

In differential-form language, $\delta Q/T_{\mathrm{temp}}$ is an exact 1-form on the admitted state domain only if its integral is path-independent, equivalently if its periods vanish together with the required local closure conditions. Fast retuning may support that limit but does not prove it. The measurable candidate signature is a hysteresis-loop period that varies systematically with the sea-retuning lag rather than with an independently assigned entropy defect.

> Claim grade: guessed for Noether sea lag as the controlling source of the hysteresis period. Falsifier: a certified sea branch with large $\Lambda_{\mathrm{sea}}$ and vanishing periods, or small $\Lambda_{\mathrm{sea}}$ with a regulator-stable nonzero period after other state variables are retained, would refute the proposed one-parameter control.

Boltzmann entropy, $S=k_B\log \Omega$, maps to the count or measure of complete architrino and assembly histories compatible with the retained macrostate. The textbook counting form is the uniform-weight special case of Gibbs/Shannon entropy:

$$
p_\alpha=\frac{1}{\Omega}
\quad\Longrightarrow\quad
-k_B\sum_{\alpha=1}^{\Omega}p_\alpha\log p_\alpha
=
k_B\log\Omega
$$

[View →](../../../../../equation-mapping.html#corpus-equation-56ca9b5506deb8f2)

The Boltzmann log-count itself uses cardinality or phase volume. Its identification with conditional Gibbs/Shannon entropy additionally assumes uniform weights within the compatible macrostate. For an exact-history partition, every observed singleton has zero Boltzmann and conditional inference entropy, while the distribution over those exact records may still have nonzero outcome entropy. The thermodynamic identification requires macrostates tied to measurable, controllable, or dynamically stable distinctions.

Elementary thermal examples often count energy-quanta arrangements: one macrostate may specify only how much energy lies in each body, while many bond-level or molecule-level allocations remain unresolved. The $\mathbb{A}\mathbb{A}\mathbb{A}$ replacement is the same mathematical role with a deeper state space: count complete deterministic histories compatible with the retained energy, wake, boundary, apparatus, and Noether sea records.

Gibbs/Shannon entropy can be evaluated on a distribution of records or on a conditional distribution of histories, with the distinction stated. These uses cover apparatus outcomes, basin weights, and coding descriptions. Sharing a physical record is necessary for a thermodynamic comparison, but not sufficient: its entropy must also reproduce the admitted heat, work, and equilibrium relations.

At deterministic-multistability points, choose a measurable preparation-conditioned subset $\Gamma_{\mathrm{prep}}(T)\subseteq\Gamma_T$ with $0<\mu_T(\Gamma_{\mathrm{prep}}(T))<\infty$. Let the measurable sets $\{B_k\}$ partition every admitted outcome at $T_+$, including any nonsettled outcome, and let the flow be defined almost everywhere on this subset. The basin weights are

$$
w_k
=
\frac{
\mu_T\!\left(
\mathcal{F}_{T\to T_+}^{-1}(B_k)
\cap
\Gamma_{\mathrm{prep}}(T)
\right)
}{
\mu_T\!\left(\Gamma_{\mathrm{prep}}(T)\right)
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d66a142244462fcd)

and their record-outcome entropy is $-k_B\sum_k w_k\log w_k$. The stated domain ensures normalization; zero conditioning mass leaves this ratio undefined. These weights depend on the declared preparation measure and do not select the realized branch. Recovering Born probabilities requires the further physical preparation and measurement mapping, not just this conditional-probability identity.

Von Neumann and entanglement entropies map to a declared quantum comparison record, factorization, and access cut. For a retained sector $A$ and unresolved complement $\bar A$, the standard reduced record is

$$
\rho_A(\theta)
=
\mathrm{Tr}_{\bar A}\rho_{A\bar A}(\theta)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cac11114d19667e3)

with entropy

$$
S_A(\theta)
=
-k_B\,\mathrm{Tr}\!\left(\rho_A(\theta)\log\rho_A(\theta)\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8864618cd932a12a)

Even when the full comparison state is pure, reversible, or measure-preserving, $S_A$ can be nonzero because correlations with $\bar A$ have been excluded from the retained record. In $\mathbb{A}\mathbb{A}\mathbb{A}$ this is an access-cut entropy: the same mathematical role must be recovered as coarse-graining over unresolved path-history, apparatus, boundary-wake, and Noether sea correlations that cross the declared cut.

A candidate substrate account uses the provenance graph across an access cut. For a cut $\Sigma$ separating retained sector $A$ from complement $\bar A$, and a specified tagged record or candidate history, build

$$
G_{\mathrm{prov}}(\Sigma)
=
\left(
V_A\sqcup V_{\bar A},
E_{\Sigma}
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-13793d1954c6ff5d)

where vertices are retained roots on the two sides and an edge records a shared transmitter segment. Let $\operatorname{Assign}(G_{\mathrm{prov}}(\Sigma),\mathcal B_\Sigma)$ be the finite set of globally compatible unresolved assignments consistent with the retained boundary record, and let $p$ be their normalized conditional distribution. Its inference entropy satisfies

$$
S_{\Sigma}^{\mathrm{inf}}
=k_BH(p)
\le k_B\log\left|\operatorname{Assign}
\left(G_{\mathrm{prov}}(\Sigma),\mathcal B_\Sigma\right)\right|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dbca934e3fdd96a1)

Equality requires uniform weights on all assignments. Thus the right side is log-capacity, not automatically the sampled entropy or quantum entanglement entropy. Recovery of the latter additionally requires the quantum comparison state and its factorization. A closed global record alone does not establish purity or measure preservation.

A finite-edge capacity bound requires that the tuple of crossing-edge labels distinguish every assignment being counted. If this injection exists and edge $e$ has at most $d_e$ labels, with no extra uncounted internal multiplicity, then

$$
\left|\operatorname{Assign}(G_{\mathrm{prov}}(\Sigma),\mathcal B_\Sigma)\right|
\le
\prod_{e\in E_\Sigma}d_e,
\qquad
S_\Sigma^{\mathrm{inf}}
\le
k_B\sum_{e\in E_\Sigma}\log d_e.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fb24ad351d46fbe8)

Finite, regulator-stable crossing-edge density and mean $\log d_e$ provide an upper bound of area order. A positive area law also requires a positive limiting entropy per area for the globally compatible distribution; capacity alone does not ensure it. For example, any number of binary edges constrained to one common fair bit has entropy $k_B\log2$, independent of area. The proposed realization by terminal Noether braid patches and labels $(\chi_u,N_{s,u},M_{p,u})$ remains a hypothesis. The black-hole coefficient requires both physical patch-area normalization and the appropriate positive entropy density.

> Claim grade: derived for the finite-alphabet bound under the injection assumption; guessed for a positive area density realized by terminal Noether braid patches. Falsifier: an assignment not distinguished by its edge-label tuple invalidates the bound's application; vanishing entropy density, unbounded capacities, or failure of regulator stability rejects the proposed area-law realization.

For a coding record with source distribution $P=\{p_i\}$, the Shannon entropy in bits is

$$
H_2(P)
=
-\sum_i p_i\log_2 p_i
$$

[View →](../../../../../equation-mapping.html#corpus-equation-55d214c966975711)

This has a precise compression interpretation: for any prefix-free code $\mathcal{C}$ that encodes symbols drawn from $P$, the average code length obeys

$$
\bar L_{\mathcal{C}}(P)
\ge
H_2(P)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-91a0fc328c7189d2)

with block codes able to approach the bound under the usual coding assumptions. In $\mathbb{A}\mathbb{A}\mathbb{A}$, this is not free-floating information. It is an entropy of a declared symbol record, model class, and decoding channel.

Cross-entropy makes model dependence explicit. If the prediction model uses $Q=\{q_i\}$ while symbols have distribution $P$, the expected ideal logarithmic coding cost is

$$
H_2(P,Q)
=
-\sum_i p_i\log_2 q_i
$$

[View →](../../../../../equation-mapping.html#corpus-equation-aa7fc6e93bb39f97)

This is log-loss, not every implemented mean code length: $P=Q=(0.9,0.1)$ gives about $0.469$ bits, whereas a binary prefix code for two individual symbols needs at least one bit each. Block or arithmetic coding can approach the ideal rate under its coding assumptions and overhead. For compatible support, $H_2(P,Q)=H_2(P)+D_{\mathrm{KL}}(P\|Q)/\log2$; if $q_i=0<p_i$, the loss is infinite. The excess measures model mismatch. Physical cost still requires a symbol carrier, encoder, decoder, update protocol, and device/boundary account.

Record entropy maps to durable alternatives in an apparatus or observer channel. A record is not merely a symbolic label. It is an assembly/environment state that persists long enough to be read, copied, or reset within a declared window.

Horizon entropy maps to observer-accessible boundary or horizon-interface label capacity. It is not a literal statement that the Euclidean void is made of area bits. The label count must be derived from strong-field Noether sea and orthogonal-axis three-binary records.

Computation entropy maps to implemented device cost. Bit logic alone does not create a thermodynamic cost. A cost claim is physical only after the device state space, success criterion, reset operation, heat/work ledger, and boundary exchange have been declared.

### Mapping out to Effective Physics

The outward map from $\mathbb{A}\mathbb{A}\mathbb{A}$ to effective entropy has five steps.

First, choose the physical window $W$, record carrier, preparation measure, and allowed controls. Second, define the coarse-graining $\mathcal Q$ and its projection. Third, form either the pushforward distribution of possible records or the conditional distribution of histories given the observed record, according to the question. Fourth, compute the specified outcome entropy, inference entropy, or Boltzmann log-volume with its reference. Fifth, establish its physical reduction before comparing it with a thermodynamic, quantum, or horizon law.

In a coarse local thermodynamic regime, suppose the chosen entropy admits an additive density and current, with correlations absent or controlled by an explicit approximation. Only under that reduction does a moving-window balance take the form

$$
\frac{dS_{\mathcal{Q},W}}{dT}
=
\sigma_W(T)
-
\int_{\partial W(T)}
\left(
\mathbf{J}_S
-
s_{\mathcal{Q}}\mathbf{u}_{\partial W}
\right)
\cdot\hat{\mathbf{n}}\,dA
+
\mathcal{R}_{\mathcal{Q}}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-efa0c673ea34bd29)

Here $\sigma_W$ is total physical production inside the window, $\mathbf J_S$ is its entropy current, $s_{\mathcal Q}$ the additive density, $\mathbf u_{\partial W}$ the boundary velocity, and $\mathcal R_{\mathcal Q}$ the change caused by switching record maps or reference conventions. The moving-boundary term follows by transport of the admitted density; it does not establish that such a local density exists for a general history entropy. A general correlated record account retains mutual-information changes and information transfer explicitly. For a fixed spatial window, $\mathbf u_{\partial W}=\mathbf0$.

On a regular observer chart, the projection rank, retained variables, reference measure, and coarse-graining are fixed. When a branch fold, record separator, projection-rank change, or coarse-graining handoff changes that chart, $\mathcal{R}_{\mathcal{Q}}$ is the bookkeeping correction produced by comparing the old and new record maps. It is not a local production term and must not be absorbed into $\sigma_W$ or the boundary flux. A quantitative chart-change row must name both maps and compare them through a declared common refinement; otherwise an apparent entropy jump cannot be assigned uniquely to physical irreversibility rather than changed bookkeeping.

A monotone entropy statement is therefore conditional:

$$
\frac{dS_{\mathcal{Q},W}}{dT}\ge 0
\quad\Longleftrightarrow\quad
\sigma_W(T)+\mathcal{R}_{\mathcal{Q}}(T)
\ge
\int_{\partial W(T)}
\left(
\mathbf{J}_S
-
s_{\mathcal{Q}}\mathbf{u}_{\partial W}
\right)
\cdot\hat{\mathbf{n}}\,dA
$$

[View →](../../../../../equation-mapping.html#corpus-equation-abb650d46adaa80a)

for the declared record. The phrase "entropy of the universe" is not a complete claim unless it supplies the measure, window, boundary, and residual terms.

Wake escapement gives a candidate route to increasing hidden uncertainty. Let $\mathcal E_{\mathrm{esc}}(W)$ be the geometric set in [Energy](../../../../markdown/aaa/dynamics/energy.md#wake-escapement). On a finite discrete common history partition $X$, compare records $Z_-$ and $Z_+=f(Z_-)$ before and after removing specified escaping labels, with the history measure held fixed during this comparison. The lost information is $L_{\mathrm{esc}}=H(X\mid Z_+)-H(X\mid Z_-)=I(X;Z_-\mid Z_+)\ge0$. Define $\Sigma_{\mathrm{esc}}$ as its rate when that limit exists; additional dynamical evolution is accounted for separately. The physical mechanism target is

$$
\frac{d}{dT}S^{\mathrm{inf}}_W(T)
=
k_B\sigma_W^{\mathrm{int}}(T)
+
k_B\Sigma_{\mathrm{esc}}\left(\mathcal E_{\mathrm{esc}}(W),\mu_T,\Pi_{\mathcal Q,W};T\right)
+
\mathcal R_{\Pi,W}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3a30bd457031e485)

Here $\sigma_W^{\mathrm{int}}$ names the remaining interior contribution to conditional uncertainty, not an already proved nonnegative thermodynamic production, and $\mathcal R_{\Pi,W}$ contains other projection changes, excluding the label loss assigned to $\Sigma_{\mathrm{esc}}$. This equality is a proposed physical decomposition, not a consequence of counting escaping roots. A hundred duplicate labels may carry only one bit. Losing a fair bit increases hidden uncertainty by $\log2$ but decreases record-outcome entropy by $\log2$. Moreover, positive outward thermodynamic entropy flux enters the earlier window balance with a minus sign. Identifying information loss with that flux or with physical production therefore requires a separate reduction with its signs established.

The dynamics stack proposes a common memory-boundary origin for several residuals: wake escapement in the energy ledger, the $\omega_{\mathrm{mem}}$ leak in [Effective Lagrangian](../../../../markdown/aaa/dynamics/effective-lagrangian.md#effective-hamiltonian-domain-criterion), response-center drift in [Energy](../../../../markdown/aaa/dynamics/energy.md#energy-conservation-and-exchange), and lost distinctions in the entropy record. These objects have different mathematical types and cannot be identified merely by analogy. The closure target is a single boundary functional whose distinct projections reproduce each residual on the same retained branch. A secular boundary record is a candidate common source of apparent dissipation, non-Hamiltonian projection, center drift, and observer-window entropy growth.

> Claim grade: guessed for the existence of one boundary functional producing all four projections. Falsifier: two residuals that remain nonzero on independently closed, mutually incompatible boundary records, or a proof that their boundary terms cannot be projections of one functional, would reject the proposed unification.

### Second Law and Same-Record Monotonicity

Traditional second-law formulations are effective comparisons: Clausius constrains heat cycles, Kelvin–Planck constrains cyclic conversion of heat from one reservoir into work, Boltzmann typicality concerns measures of macrostates, and Maxwell-demon analyses include memory resources. Their equivalence requires the relevant thermal and statistical hypotheses. None follows from a general record-entropy definition alone.

For a thermodynamic isolated comparison with a fixed record class, a nondecrease claim requires a derived or measured typicality statement under a specified preparation and time window. Ideal reversible comparisons can have zero thermodynamic entropy change. A singleton exact-history fiber has zero conditional inference entropy, but that fact is not a thermodynamic second-law statement.

Complete energy, inventory, and causal-history accounting does not imply a universal entropy equality. Hidden conditional uncertainty can increase as accessible distinctions are lost; record-outcome entropy has a different refinement direction. A thermodynamic entropy-growth claim additionally requires its physical coarse description and boundary conditions.

In $\mathbb{A}\mathbb{A}\mathbb{A}$ the second law is a recovery target for finite-window typicality and physical bookkeeping, not a source of absolute time. In the additive thermodynamic regime above, the diagnostic removing map changes from measured inside and environment changes is

$$
\Delta S_{\mathcal Q,\mathrm{tot}}^{\mathrm{phys}}
=
\Delta S_{\mathcal Q,W}
+
\Delta S_{\mathcal Q,\partial W+\mathrm{env}}
-
\int_{T_i}^{T_f}\left(\mathcal R_{\mathcal Q,W}+\mathcal R_{\mathcal Q,\mathrm{env}}\right)dT
\ge -\epsilon_{\mathrm{fluc}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bef0d330f181c4dd)

Both observed entropy changes already contain their map-change terms, so those terms are subtracted once. With no physical evolution, a record-map change alone gives zero corrected change. Internal transfers cancel between the two accounts when all relevant boundaries are included. Without the additive reduction, replace their sum by the joint entropy or include its correlation correction.

The inequality is a conditional statistical target: a finite $\epsilon_{\mathrm{fluc}}\ge0$ must satisfy a declared bound $\Pr_{\mu_{\mathrm{prep}}}(\Delta S_{\mathcal Q,\mathrm{tot}}^{\mathrm{phys}}<-\epsilon_{\mathrm{fluc}})\le\delta$ for a stated failure probability $\delta$, system class, and duration. No such bound is derived merely by naming the tolerance. Macroscopic negligibility and microscopic fluctuation sizes must be justified in the particular comparison.

For an isolated thermodynamic system with fixed maps, the target reduces to the effective nondecrease statement. A refrigerator may have a negative inside change paid for by a larger environmental increase. Reversible comparisons have zero physical production; irreversible ones can have positive production with both chart residuals zero. For a Maxwell-demon comparison, the memory, actuator, target, work store, and reset channel must be included in the declared physical accounting.

Record-circularity pressure lands exactly here. The second law does not by itself prove that a present record descends from a low-entropy past; it uses a low-defect boundary condition and ordinary history-backed records to make the second-law inference trustworthy. In this chapter that burden is not hidden. The path-history measure, boundary-condition prior, and observer record all belong in $\theta_W$, and the Boltzmann-brain residual $\mathcal{R}_{\mathrm{BB}}(\theta)$ below is the extreme test of whether isolated observer-fluctuation records have been suppressed relative to shared history-backed records.

What survives from the traditional interpretation is strong: thermodynamics is not being rejected. Heat engines, irreversible mixing, work availability, macrostate dominance, memory reset, decoherence, and horizon bookkeeping remain real effective constraints. What changes is the level assignment. The second law is a theorem target about projected deterministic histories and declared records, not an ontological rival to the substrate dynamics.

### Same-Record Closure Rule

A thermodynamic analysis has one declared record. In a local horizon, measurement, computation, or near-equilibrium simulation, write that record schematically as

$$
\theta_W
=
\left(
\mathcal{H}^{W},
\mathcal{B}^{(O)}(W),
\left.\mathcal{N}_{\mathrm{sea}}\right|_W,
O_W,
\Pi_{\mathrm{eff}},
\mu_{\theta}
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5da3c27369963180)

where $\mathcal{H}^{W}$ is retained path-history data, $\mathcal{B}^{(O)}(W)$ is observer-accessible boundary or apparatus record data, $\left.\mathcal{N}_{\mathrm{sea}}\right|_W$ is the resolved Noether sea state on the window, $O_W$ is the observer clock/ruler/readout state when an observer is part of the comparison, $\Pi_{\mathrm{eff}}$ is the effective projection, and $\mu_{\theta}$ is the conditional measure over unresolved deterministic histories.

The admissible comparison has the form

$$
\left(
S,\,
T_{\mathrm{temp}},\,
dQ,\,
\Delta E,\,
\{p_i\},\,
\mathcal{B}_{\mathrm{rec}}
\right)
=
\mathcal{P}_{\mathcal{Q},W}(\theta_W)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-543128a06c7e474c)

where all listed quantities are projections of the same $\theta_W$. If entropy is computed from one $\theta_W$, temperature from another, Born-style basin weights from a third, and flux from a fourth, the analysis has not established their compatibility. It has fitted separate descriptions.

This rule is why entropy appears as a discipline across many chapters. It protects the Born-rule program from using one ensemble for outcome weights and another for apparatus thermodynamics. It protects horizon thermodynamics from assigning independent entropy, temperature, and stress records. It protects computation-cost claims from treating logical form as a free physical process.

In the language of the core definition, the same-record rule says that entropy, temperature, heat flux, basin weights, and record costs must be constructed consistently from one declared history measure and its retained records, with the required conditioning and physical reductions stated. Fitting them from separate ensembles is a split-fiber error: the quantities may be individually meaningful, but the analysis has not shown that they are compatible projections of one physical record.

### Entropy and Absolute Time

Absolute time is the ordering parameter of the substrate law. Entropy does not create it. The causal arrow enters the dynamics through delayed causal wakes: only emissions from $T_t < T_r$ can contribute to a receiver at reception time $T_r$. Thermodynamic, biological, measurement, and cosmological arrows are finite-window consequences of dynamics, boundary conditions, and retained records.

Under a fixed discrete history measure, discarding retained information increases average conditional inference entropy and decreases record-outcome entropy. Over physical time the measure also evolves; neither sign follows from projection alone for an arbitrary moving record. A thermodynamic arrow requires dynamics, preparation, and the physical entropy reduction. It does not generate time itself.

The arrow-of-time closure problem is therefore sharper than a generic second-law slogan. A mature account must explain why the admissible early record is low-defect or low-entropy in the relevant coarse-graining, and why later macroscopic reversal would require reconstruction of path-history and wake-phase detail no finite observer or apparatus can retain.

The past-hypothesis comparison also depends on the partition. A nearly uniform early matter record can look high entropy under a non-gravitating gas coarse-graining and low entropy under a gravitational coarse-graining, because gravitational clumping, potential-energy release, and horizon labels open far larger compatible records later. In $\mathbb{A}\mathbb{A}\mathbb{A}$ the lesson is not that gravity is entropy. It is that a cosmological entropy statement must name whether its macrostate includes Noether sea state, potential gradients, causal-wake boundary data, and horizon-interface records.

The standard cosmology comparison gives a useful scale check for this distinction. The entropy budget of [Egan and Lineweaver (2010)](https://doi.org/10.1088/0004-637X/710/2/1825) estimates the observable-universe total at about $10^{104}k_B$, dominated by supermassive black holes, and the current cosmic-event-horizon entropy at about $10^{122}k_B$; radiation estimates are many orders of magnitude smaller. These estimates are model- and horizon-dependent, so the chapter uses only the robust ordering $S_{\gamma,\mathrm{CMB}}\ll S_{\mathrm{BH,pop}}\ll S_{\mathrm{horizon}}$ as a comparison target. They are not substrate entropy of the Euclidean void. The corresponding exponential expression below is a sensitivity illustration for the size of a compatible-history fiber, not a measured probability that an external random draw selected the universe:
$$
f_{\mathrm{early}}
\sim
\exp\!\left[-\frac{S_{\max}-S_{\mathrm{early}}}{k_B}\right]
\approx
\exp(-10^{122})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-de56fe84878a628b)

Its exponent inherits the chosen cosmological entropy budget and must be recomputed if that budget changes.

### Heat Death and Its Escapes

> Claim grade: inferred for the three possible openings below; none is a derived cyclic mechanism. Falsifier: show that every admissible late-time branch with the declared matter content and boundary conditions approaches one fixed maximum-entropy macrostate, or show that the proposed openings cannot be represented by the same retained history measure and boundary ledger.

A pure relaxation to one fixed maximum-entropy macrostate is not derived here. Three conditional openings remain. First, if a retained regularized branch is invertible and preserves the reference measure used for fine-grained entropy, that fine-grained entropy is constant while a declared coarse entropy may change; without that measure-preservation certificate, even this statement remains open. Second, gravitating systems can exhibit negative heat capacity and horizon formation, so an ordinary extensive equilibrium picture cannot be assumed without specifying the boundary and ensemble. Third, a de Sitter-like cosmological horizon has an area entropy in the standard comparison framework of [Gibbons and Hawking (1977)](https://doi.org/10.1103/PhysRevD.15.2738), but whether an analogous accessible ceiling changes along an $\mathbb{A}\mathbb{A}\mathbb{A}$ cosmological history must be derived rather than assumed.

These are openings, not a mechanism. Any concrete cyclic or recycling cosmology that would exploit them must still close a global entropy ledger — every local thermodynamic decrease accounted for by compensating changes under the admitted global balance — and that accounting, together with a named substrate driver, remains open work rather than a result asserted here.

Boltzmann-brain pressure exposes the same rule in extreme form. A retained observer record cannot certify the low-entropy history that is then used to certify the retained observer record. The analysis must separate the internal consistency of a memory record from the boundary-condition claim that the record descends from a shared low-defect universe path history. Let $\Gamma_{\mathrm{hist}}$ denote compatible complete histories in which observer records, cosmological traces, and low-defect boundary data descend from one shared path-history record. Let $\Gamma_{\mathrm{BB}}$ denote compatible complete histories in which an observer record is an isolated high-entropy fluctuation with no shared supporting cosmological record. The corresponding fluctuation residual is

$$
\mathcal{R}_{\mathrm{BB}}(\theta)
=
\frac{
\mu_{\theta}\!\left(\Gamma_{\mathrm{BB}}\right)
}{
\mu_{\theta}\!\left(\Gamma_{\mathrm{hist}}\right)
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-204207c15eada109)

for the same measure and window, with positive finite denominator and finite numerator. If the denominator is zero and the numerator positive, the ratio is infinite in the extended sense; if both vanish, the comparison is undefined. A mature entropy cosmology must establish $\mathcal R_{\mathrm{BB}}\ll1$ on its admitted class or explain why that class is inapplicable. The ratio's definition alone does not settle record circularity.

The delayed dynamics supply a sharper discriminator than the bare measure ratio. For a candidate observer record $O_W$, define the wake-concordance order parameter

$$
\mathcal{K}(O_W)
=
\frac{
\#\left\{
\text{roots at }O_W
\text{ sharing a transmitter worldline with roots at neighboring receivers}
\right\}
}{
\#\left\{
\text{incoming roots at }O_W
\right\}
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ae0767b0c14ea807)

The denominator counts retained incoming roots and must be nonzero; otherwise $\mathcal K$ is undefined, not evidence for either history class. Edges must come from retained tags or be evaluated on candidate histories with their conditional weights. The proposed discriminator is that history-backed records tend toward high $\mathcal K$, while isolated fluctuations tend toward low $\mathcal K$. Shared provenance does not itself prove a low-entropy past or exclude a high-$\mathcal K$ fluctuation; the claim requires distributions over both independently specified history classes.

> Claim grade: guessed for $\mathcal K$ as a discriminator between history-backed and isolated-fluctuation records. Falsifier: overlapping $\mathcal K$ distributions for the two independently constructed history classes under the same receiver neighborhood, window, and preparation measure would reject the discriminator.

### Measurement and Computation

Measurement records require physical persistence, but persistence does not impose a universal positive entropy-production threshold. For a declared apparatus/environment channel, define the same-record entropy change

$$
\Delta S_{\mathcal{Q},W}^{\mathrm{app+env}}
=
S_{\mathcal{Q},W}^{\mathrm{app+env}}(T_{\mathrm{rec},0}+T_{\text{rec}})
-
S_{\mathcal{Q},W}^{\mathrm{app+env}}(T_{\mathrm{rec},0})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-152e11c0be2d33aa)

with $T_{\mathrm{rec},0}$ the start of the record-formation window. A particular irreversible apparatus may require a positive locking threshold

$$
\Delta S_{\mathcal{Q},W}^{\mathrm{app+env}}
\ge
S_{\mathrm{lock}}>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-970ce7dd80e2198c)

with $S_{\mathrm{lock}}$ measured for that apparatus class and readout channel. This is neither a collapse law nor a universal condition on measurement. A reversible measurement model, a metastable record, or a record stabilized by an energy barrier can have a different entropy ledger. The physical requirement is that the declared persistence and readout tests pass while all work, heat, and boundary terms remain on the same record.

> Claim grade: guessed for any positive $S_{\mathrm{lock}}$ criterion and measured only after a named apparatus determines it. Falsifier: a record in the same declared apparatus class that passes the persistence and readout tests with $\Delta S_{\mathcal Q,W}^{\mathrm{app+env}}<S_{\mathrm{lock}}$ would reject that threshold.

For an initially uncorrelated memory with $N$ equiprobable states, a thermal reset comparison with no usable side information gives the environment-plus-boundary bound associated with [Landauer's principle](https://doi.org/10.1147/rd.53.0183):

$$
\Delta S_{\mathrm{env}}+\Delta S_{\mathrm{boundary}}
\ge
k_B\log N-k_B\varepsilon_\mu,
\qquad
N\ge2
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8e32d3ee892a905c)

Here $\varepsilon_\mu$ is an upper bound on the final memory's dimensionless Shannon entropy under a declared reset-error model, not an error probability or readout tolerance. Perfect reset has $\varepsilon_\mu=0$. A binary reset with failure probability $p$ has final entropy $h(p)=-p\log p-(1-p)\log(1-p)$; for $p=0.1$, this is about $0.325$, not $0.1$. The bound follows from the admitted thermal entropy balance and initial-minus-final memory entropy; it is an effective comparison, not a primitive acceleration law.

For a nonuniform initial memory, replace $k_B\log N$ by its initial entropy. Accessible side information and correlations change the erased quantity and require a joint account: a retained exact copy of a bit permits a reversible controlled reset of the first bit while consuming their correlation. Resetting the copy later must be included in the full protocol. The uncorrelated bound above must not be applied unchanged to that correlated intermediate operation.

A nonresetting demon consumes a blank-memory resource. A cyclic device restores its designated memory and working apparatus variables; its bath, work store, and processed targets may change and carry heat, entropy, useful work, or outputs. Restoring all those external resources as well is a separate global-cycle condition. A claimed net benefit must include every consumed resource and exported record in the same physical account.

The same logic applies to computation, but completion probability alone supplies no universal thermodynamic lower bound. A probabilistic implemented step must identify the logical map, input distribution, accepted output set, device transition, reset convention, and boundary ledger. Only the logically erased information in that physical implementation can enter a Landauer-style bound. A formula proportional solely to $\log(1/p_s)$ would confuse outcome surprise with erased information and is not an admissible cost claim.

### Horizons and Emergent Gravity

Horizon entropy is the most stringent test of this mapping because it connects record counting, effective geometry, energy flux, and unitarity pressure. The useful comparison target is not that gravity is "really entropy." The target is that one strong-field Noether sea record supplies the observer-level entropy, temperature, flux, and metric response together.

For a local horizon patch $\partial\Omega$, let $\mathcal B_{\partial\Omega}^{(O)}(\theta;W)$ be the finite set of globally compatible boundary-label configurations for the same observer record. Under uniform conditional weights, the proposed entropy is

$$
S_{\partial\Omega}^{(O)}(\theta;W)
=
k_B\log
\left|
\mathcal{B}_{\partial\Omega}^{(O)}(\theta;W)
\right|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d4b9f11a3d394868)

With nonuniform weights $p$, the corresponding Shannon entropy is $k_BH(p)\le k_B\log|\mathcal B_{\partial\Omega}^{(O)}|$; the displayed count is then only capacity. Its identification with physical horizon entropy remains a recovery target. The local Clausius comparison is

$$
\delta_\ell Q_{\partial\Omega}^{(O)}
=
T_U^{(O)}
\delta_\ell S_{\partial\Omega}^{(O)}
+
\mathcal{O}(k_B T_U^{(O)}\epsilon_{\mathrm{local}})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-942866b57cc90932)

Here $T_U^{(O)}$ is the temperature of the observer's Unruh comparison channel, $\delta_\ell$ denotes a first variation along a declared family of nearby horizon records indexed by $\ell$, and $\epsilon_{\mathrm{local}}$ is a dimensionless bound on the retained local approximation error. The error estimate must be uniform over that variation family. This is a recovery target: entropy, temperature, heat variation, and metric response must be supplied by the same record, not independently fitted.

A proposed black-hole route uses terminal orthogonal-axis three-binary alignment and compatible horizon labels. For a connected block $U$ of patches, define the log-capacity density

$$
s_{\mathrm{align}}(\theta)
=
\lim_{\lvert U\rvert\to\infty}
\frac{1}{\lvert U\rvert}
\log
\left|
\mathcal{L}_U(\theta)
\right|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cba6c463de59bfe3)

when the limit exists along a stated growing-block family with vanishing boundary-to-area corrections. For a nonuniform measure, the entropy density is instead the corresponding limit of $H(p_U)/|U|$ and need not equal this capacity density. Let $a_\theta$ be physical area per patch and $\ell_{\mathrm{eff}}$ a recovered length scale, whose square is an area. Under the uniform-weight realization, the target is

$$
\frac{s_{\mathrm{align}}(\theta)}
{a_{\theta}}
\longrightarrow
\frac{1}{4\ell_{\mathrm{eff}}^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2bef8565d46260ad)

This target avoids a false one-patch interpretation. The coefficient is a block entropy density and patch-area normalization, not a literal independent count on one microscopic patch. Writing the right-hand side as $1/4$ is valid only after areas have been nondimensionalized by $\ell_{\mathrm{eff}}^2$.

The candidate terminal-alignment description proposes a common interface axis and local labels $\ell_u=(\chi_u,N_{s,u},M_{p,u})$ in finite sets $\mathcal L_u$. Completeness of this classification must be derived from the admitted branch dynamics. The global set $\mathcal L_U(\theta)$ consists of tuples satisfying all shared-history and boundary constraints, so

$$
\mathcal L_U(\theta)
=\left\{(\ell_u)_{u\in U}\in\prod_{u\in U}\mathcal L_u:
\text{all global compatibility constraints hold}\right\},
\qquad
|\mathcal L_U(\theta)|\le\prod_{u\in U}|\mathcal L_u|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9ff215aa6d15e556)

Here $\chi_u$ is the proposed handedness label and $(N_{s,u},M_{p,u})$ the self-hit and partner-hit ledger index. Equality holds only if every local combination is globally compatible. Two binary patches constrained to equal labels admit two global configurations, not four. Uniform weights on those two give entropy $k_B\log2$; weights $(0.9,0.1)$ give only about $0.325k_B$. Recovering $1/(4\ell_{\mathrm{eff}}^2)$ requires the actual global entropy density, patch area, and independently recovered length scale. Neither local multiplicity nor the upper bound establishes that coefficient.

Page-curve, island, replica-wormhole, Ryu-Takayanagi, and AdS/CFT calculations remain high-value comparison mathematics. They sharpen the required entropy and unitarity bookkeeping. They do not provide the $\mathbb{A}\mathbb{A}\mathbb{A}$ mechanism unless their constraints are recovered from horizon-interface labels, path-history bookkeeping, Noether sea storage, and release-channel selection.

Entanglement-entropy calculations sharpen the access-cut side of that same problem. A horizon partition can make an outside retained record mixed while the full comparison record remains closed. The native target is therefore not to import an abstract inaccessible complement as ontology, but to derive which horizon-interface labels, Noether sea storage modes, and release-channel selections play the role of the traced-out complement.

### Failure Modes

The most common failure mode is an unqualified entropy statement. An entropy claim is incomplete when it omits the measure, coarse-graining, access window, retained record, or boundary terms.

Another failure mode is disembodied information. Shannon uncertainty over symbols is not automatically heat, work, Clausius entropy, or physical record cost. A compression or prediction score is a statement about a declared symbol model and record channel. It becomes thermodynamic only when implemented through an apparatus and boundary ledger.

A third failure mode is entropic gravity as a substitute for the mass mechanism. Thermodynamic or entropic derivations of force are comparison benchmarks, but inertial mass remains open until the assembly ledger supplies closed internal causal history, shielding extraction, Noether sea response, and acceleration response.

A fourth failure mode is fitted horizon bookkeeping. If a black-hole or local-horizon analysis uses one record for entropy, another for temperature, another for stress, and another for release channels, the apparent agreement is not a native derivation.

The fifth failure mode is promoting entropy into time. Entropy can diagnose an emergent arrow inside a stated physical and inferential window. It does not supply the absolute ordering parameter $T$.

A sixth failure mode is confusing entropy with complexity. Low entropy can be simple, maximum entropy can be simple, and complex organized structures normally belong to driven intermediate windows that export more entropy than they locally suppress. For $\mathbb{A}\mathbb{A}\mathbb{A}$, biological or self-organizing examples are open-window bookkeeping, not exceptions to deterministic dynamics.

A seventh failure mode is record circularity. If an analysis uses retained records to infer a low-entropy past while also using that inferred low-entropy past to justify the reliability of the retained records, it has not resolved the arrow-of-time problem. It must expose the same-record path-history measure and boundary-condition prior that suppress isolated observer-fluctuation records relative to history-backed observer records.

An eighth failure mode is treating "entropy never decreases" as a primitive second law. Clausius entropy depends on a reversible-cycle integrability condition, statistical entropy can fluctuate in small or finite windows, and resource entropy depends on the declared control/readout class. An analysis must state which second-law form it is invoking before monotonicity has content.

A ninth failure mode is quoting entanglement entropy without declaring the factorization and access cut. A subsystem entropy is not automatically entropy of the whole universe. It is a statement about what remains after a complement has been excluded from the retained record.

A tenth failure mode is promoting present human or laboratory macrostates into the final state-space partition of the universe. Heat-death claims, order claims, and "maximum entropy" claims must declare the manipulation class and record system for which usable gradients are exhausted. Otherwise they have converted a useful thermodynamic extrapolation into an unsupported ontology of all future access.

### Interfaces

The energy-side residuals are stated in [Energy](../../../../markdown/aaa/dynamics/energy.md#entropy-free-energy-and-coarse-residuals). The time-side arrow distinction is stated in [Absolute Time](../../../../markdown/aaa/foundations/absolute-time.md#time-orientation-and-causal-ordering). Measurement locking is stated in [Measurement Ontology](../../../../markdown/aaa/quantum/measurement-ontology.md). Computation cost is treated in [Information / Computation](../../../../markdown/aaa/philosophy-history/information-computation.md#thermodynamic-cost-of-computation). Local-horizon recovery is stated in [Emergent Metric](../../../../markdown/aaa/spacetime/emergent-metric.md#local-horizon-recovery-target), with the simulation-facing scaffold in [Thermodynamic Residual](../../../../markdown/aaa/validation/simulations/thermodynamic-residual.md). The strong-field horizon target is stated in [Black Holes](../../../../markdown/aaa/spacetime/black-holes.md#horizon-interface).

The consolidated rule is simple: entropy is accepted only as a declared projection of retained deterministic histories, and every effective entropy claim must name the record that makes the projection physical.

### References

- Jacob D. Bekenstein, “Black Holes and Entropy,” *Physical Review D* 7 (1973): 2333–2346, [doi:10.1103/PhysRevD.7.2333](https://doi.org/10.1103/PhysRevD.7.2333).
- Chas A. Egan and Charles H. Lineweaver, “A Larger Estimate of the Entropy of the Universe,” *The Astrophysical Journal* 710 (2010): 1825–1834, [doi:10.1088/0004-637X/710/2/1825](https://doi.org/10.1088/0004-637X/710/2/1825).
- G. W. Gibbons and S. W. Hawking, “Cosmological Event Horizons, Thermodynamics, and Particle Creation,” *Physical Review D* 15 (1977): 2738–2751, [doi:10.1103/PhysRevD.15.2738](https://doi.org/10.1103/PhysRevD.15.2738).
- S. W. Hawking, “Particle Creation by Black Holes,” *Communications in Mathematical Physics* 43 (1975): 199–220, [doi:10.1007/BF02345020](https://doi.org/10.1007/BF02345020).
- Solomon Kullback and Richard A. Leibler, “On Information and Sufficiency,” *The Annals of Mathematical Statistics* 22 (1951): 79–86, [doi:10.1214/aoms/1177729694](https://doi.org/10.1214/aoms/1177729694).
- Rolf Landauer, “Irreversibility and Heat Generation in the Computing Process,” *IBM Journal of Research and Development* 5 (1961): 183–191, [doi:10.1147/rd.53.0183](https://doi.org/10.1147/rd.53.0183).
- Claude E. Shannon, “A Mathematical Theory of Communication,” *Bell System Technical Journal* 27 (1948): 379–423, 623–656, [part I](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) and [part II](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x).

## Binary Dynamics

This chapter starts with the simplest possible assembly question: what happens when one electrino and one positrino try to stay together under delayed causal wakes? An [architrino](../../../../markdown/aaa/foundations/architrino.md) is a primitive pointlike entity carrying one polarity; an electrino carries negative polarity and a positrino carries positive polarity. Each emits a causal wake, the expanding path-history record that can later intersect a receiver. The resulting motion is not ordinary central-force orbit mechanics because each architrino responds to the partner's emission event rather than to the partner's equal-time position.

That delay makes the binary the first serious test of the Master Equation. Partner hits already make the dynamics non-Markovian because the next acceleration depends on retained path history rather than on the instantaneous state alone. Self-hits add same-transmitter feedback and additional root branches. Branch birth, caustic onset, circular anti-damping, non-circular spiral hypotheses, and maximum-curvature analysis all appear here before they are used in larger Noether braid structures. Stability or attractor claims remain guessed unless an explicit retained-history certificate establishes them.

Read the chapter as a branch atlas, not as a single orbit story. The partner-only contribution shows why ordinary circular central-force intuition fails and already makes the dynamics path-history dependent. The self-hit records add same-transmitter feedback and new root branches. The maximum-curvature and spiral sections are candidate ways to control that delayed feedback, and each must close its own root, action, wake, and stability ledger before it can become an assembly building block.

Explicit evidence blocks use the corpus-wide labels `derived`, `measured`, `inferred`, and `guessed`. A derived statement follows from the declared circular or history-space equations on its stated chart. A measured statement names its instrument and domain. An inferred statement identifies the additional step beyond its premises. A guessed statement proposes an unproved mechanism or interpretation.

This chapter is the foundational precursor to [Planar (2D) Braid Assemblies](../../../../markdown/aaa/noether-braid/2d-braid-assemblies.md), [Coincident-Midpoint Orthogonal-Axis Braid Dynamics](../../../../markdown/aaa/noether-braid/zero-axial-offset-three-binary-dynamics-and-interpretation.md#zero-axial-offset-three-binary-dynamics-and-interpretation), [Three-Binary 4:2:1 Frequency Lock](../../../../markdown/aaa/noether-braid/three-binary-4-2-1-frequency-lock.md), [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md), and the assembly-level [Noether Braid](../../../../markdown/aaa/noether-braid/noether-braid.md). Planar (2D) Braid Assemblies carries the complete-root circular benchmark into balanced many-member rings while keeping their braid-taxonomy status explicit. The primitive-entity ontology in [Architrino](../../../../markdown/aaa/foundations/architrino.md) points here once the discussion becomes a behavioral regime or assembly-stability mechanism.

### The Spiral Orbiting Binary and the Contraction Phase

An orbiting binary is the simplest candidate assembly, consisting of two architrinos of opposite polarity: an electrino and a positrino. With polarities $-\epsilon$ and $+\epsilon$, its net polarity is zero. This system is the first teaching case for delayed causal wakes, partner-hit motion, and the self-hit onset boundary; binding and stability are questions to be established rather than consequences of neutrality.

Consider the ideal case of a symmetric orbit in a universe with no other architrinos. In general, each architrino is subject to a superposition of external causal wake contributions from all other transmitters; the analysis below isolates the binary by setting those external contributions to zero.

Let the electrino be architrino 1 and the positrino be architrino 2.

-  **Positions:** $\mathbf X_1(T)$ and $\mathbf X_2(T)$
-  **Polarities:** $q_1 = -\epsilon$ and $q_2 = +\epsilon$

The motion of each architrino receives a contribution from the wake emitted by the other at a delayed time. The contribution to architrino 1 at absolute time $T$ is selected by the positrino's emission time $T_t$ through the causal condition
$$
\|\mathbf X_1(T) - \mathbf X_2(T_t)\| = c_f(T - T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0d3a5068ed97efb1)

The partner acceleration contribution is attractive and points toward the positrino's emission position:
$$
\mathbf A_1(T) \propto -\hat{\mathbf{r}}_{21} = - \frac{\mathbf X_1(T) - \mathbf X_2(T_t)}{\|\mathbf X_1(T) - \mathbf X_2(T_t)\|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-02fabdc1ab817101)

The electrino's emissions govern the positrino's symmetric response through the corresponding partner equation.

On a history whose speed remains strictly below $c_f$, nontrivial self-hit roots are absent. At the equality boundary $\|\mathbf V\|=c_f$, a grazing or degenerate record requires separate treatment. In the strictly sub-field-speed partner-only regime, a constant-speed circular orbit is impossible because the attractive acceleration points to the partner's emission position rather than along the equal-time separation. The principal circular branch proves a sharper direction diagnostic: the partner line of action has a forward tangential projection, so the partner-only near-circular ledger is anti-damped rather than a contraction proof. This diagnostic is not a receiver-side acceleration-balance certificate. A logarithmic inward spiral can still be used as a separate non-circular ansatz or capture target, but its radial tightening must be certified by solving that branch chart with same-record transmitter-side acceleration weight; it is not implied by the principal circular sign.

The receiver-side reduction makes the direction test exact. The signed pitch $p=-\dot r/(r\omega)$ is positive while the binary spirals inward and negative while it spirals outward. The [closed spiral-direction flow](../../../../markdown/aaa/dynamics/master-equation.md#closed-spiral-direction-flow) computes how that sign changes from the radial and azimuthal wake contributions.

The practical conclusion is narrower than “binaries spiral in” or “binaries spiral out.” A binary cannot follow an exact logarithmic spiral while simultaneously keeping a fixed spiral tightness, a fixed angular rate, and only one principal delayed partner root. Those assumptions are mutually incompatible under the transmitter-side Master Equation. An actual spiral must change its tightness or angular rate, acquire another causal root, enter the self-hit regime, or receive additional multi-body contributions. The formulas decide the direction once that evolving branch history is supplied.

Standard central-force mechanics conserves angular momentum because the force at absolute time $T$ is collinear with the equal-time separation vector. The partner-hit branch does not have that geometry. Define the equal-time separation and delayed line of action by
$$
\mathbf{r}_{12}^{\mathrm{eq}}(T)
\equiv
\mathbf X_1(T)-\mathbf X_2(T),
\qquad
\widehat{\mathbf{r}}_{12}(T;T_t)
=
\frac{\mathbf X_1(T)-\mathbf X_2(T_t)}
{\|\mathbf X_1(T)-\mathbf X_2(T_t)\|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-76f4af57d07f67ed)

For the unlike-polarity pair, the acceleration is opposite the outward chord. Its kinematic angular-change direction is therefore
$$
-\mathbf r_{12}^{\mathrm{eq}}(T)\times\widehat{\mathbf r}_{12}(T;T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d395058f3a923c57)

which is generically nonzero because the emission point differs from the equal-time partner position. This sign refers to a kinematic cross product; a physical angular-momentum account requires its kinetic and wake-history definitions. The standard central-force comparison uses the effective potential
$$
V_{\mathrm{eff}}(r)=V(r)+\frac{L^2}{2\mu r^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-184fcbda3dfe0a02)

where $L$ is ordinary orbital angular momentum and $\mu$ is the reduced mass in the standard comparison. This expression cannot be imported as the binary's governing reduction. A conserved angular-momentum-like quantity, if present, must include the causal-wake history term that balances the delayed torque.

**Circular root-playback simplification for the sub-field partner contribution.** In units with $c_f=1$, the circular speed is $s=R\omega$. On the non-translating symmetric circular chart, the transmitter and receiver velocity projections on every retained chord are equal. If two points on the circle have angles $a$ and $b$, then
$$
\mathbf e_\theta(a)\cdot(\mathbf e_r(a)-\mathbf e_r(b))
=
\sin(a-b)
=
\mathbf e_\theta(b)\cdot(\mathbf e_r(a)-\mathbf e_r(b)).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9ad3da309fb63960)

Thus $D_r=D_t$ and the signed root-playback derivative is one for every retained root on this chart. The acceleration weight is instead $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert=1/|J^t|$. The circular partner contribution gives
$$
T_p=
\frac{\kappa\epsilon^2}{4R^2}
\frac{\sin(\delta_p/2)}{\cos^2(\delta_p/2)J_p},
\qquad J_p=1+s\sin(\delta_p/2)>1,
\quad 0<\delta_p<\pi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-eae7bd168382c02e)

where $\delta_p$ is the partner delay angle. This is a canonical acceleration contribution only for the non-translating symmetric circular benchmark; deformed, translating, or non-circular histories must recompute the same-record $D_t$, $D_r$, and $W^{\mathrm{acc}}$ before any acceleration-balance conclusion is accepted.

-  The circular geometry gives a positive tangential acceleration contribution for the partner-only ledger.
-  The radial component points inward, but inward radial pull plus positive tangential work does not by itself prove a tightening spiral.

With the opposed-position symmetry specified below, the electrino and positrino paths are related by a rotation through $\pi$ about the fixed midpoint. If the branch begins as a radial fall or enters a non-circular capture basin, it may still contract, but that is a separate branch-history statement. Emission cadence and intrinsic per-wavefront amplitude remain constant, while the **received** acceleration is velocity-dependent because the causal-delay Jacobian compresses or dilates the causal flux along each active branch. For action or wake-history rates accumulated along a moving receiver path, the same root also carries the receiver-side factor $dT_{t,\ell}/dT=(c_f-\hat{\mathbf r}\cdot\mathbf V_i(T))/(c_f-\hat{\mathbf r}\cdot\mathbf V_j(T_{t,\ell}))$. The evolution is therefore driven by delay geometry, branch bunching, receiver-path sampling, and, once active, self-interaction.

As long as the complete relevant histories of both architrinos remain strictly below the wake propagation speed $c_f$, only partner roots contribute. The equality case is a separate grazing boundary rather than part of the regular partner-only chart. The total acceleration is then the partner contribution:
$$
\mathbf A_{1, \text{total}}(T) = \mathbf A_{1,2}(T) \quad \text{and} \quad \mathbf A_{2, \text{total}}(T) = \mathbf A_{2,1}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-341b78634c74be5b)

During this partner-only phase, the retained circular contribution has an inward radial component and a forward tangential work term. That combination is anti-damping: it accelerates the orbiting motion and prevents a partner-only constant-speed circle. Any sub-field-speed contraction claim must come from a certified non-circular branch, a capture basin, or an explicit finite-window wake-history account.

#### Ideal Symmetric Spiral Ansatz

The ideal binary spiral is a symmetric logarithmic-spiral ansatz, distinct from the later circular benchmark. Its equal-time positions satisfy $\mathbf X_2(T)-\mathbf C=-(\mathbf X_1(T)-\mathbf C)$ about a fixed midpoint $\mathbf C$. In the orbital plane this is a rotation by $\pi$, which preserves orientation. It is not an orientation-reversing reflection, and the two spiral curves need not coincide.

This matters because the ideal spiral is a **transient, scale-similar contraction ansatz**, not a consequence of the principal circular calculation. Within a fixed velocity regime and fixed active-root ledger, the model assumes that the local acceleration geometry repeats after a scale change and phase advance: radii shrink by a common factor, speeds rise according to the same delayed-geometry rule, and the partner/self branch structure is symmetric between the two architrinos. When the trajectory crosses a threshold such as $\|\mathbf V\|=c_f$ or a higher root-birth boundary, that scale-similar description must be re-matched on a new branch chart.

By contrast, the maximum-curvature binary section studies a **uniform circular benchmark**: fixed $R$, fixed $s$, and a single circular path geometry used to compute closed-form delay angles, branch Jacobians, and per-hit acceleration components. That circular model is useful as a limiting or diagnostic case, and it gives the anti-damping obstruction that any non-circular contraction story must beat. The detailed non-circular benchmark for the symmetric logarithmic spiral belongs in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#symmetric-delayed-spiral-advanced-non-circular-benchmark); this chapter uses it only as the conceptual two-body entry point.

#### Translating Binary Trace

The same binary has a co-moving orbit and an absolute-history trace. If a circular binary translates with constant group velocity $\mathbf{V}$ while its orbital plane is spanned by orthonormal axes $\mathbf{e}_1,\mathbf{e}_2$, a first kinematic diagnostic is

$$
\mathbf X_{\pm}(T)
=
\mathbf X_0+\mathbf V T
\pm
R\left(\cos\omega T\,\mathbf e_1+\sin\omega T\,\mathbf e_2\right),
\qquad
\mathbf n=\mathbf e_1\times\mathbf e_2 .
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d21026dd32a1ca98)

When $\mathbf{V}$ is parallel to $\mathbf{n}$, each architrino draws a constant-pitch helical trace with pitch $2\pi\|\mathbf{V}\|/\omega$ per binary cycle. At a tilted orientation, the absolute-history trace combines longitudinal pitch $2\pi|\mathbf{V}\cdot\mathbf{n}|/\omega$ with the transverse group-velocity component $\mathbf{V}-(\mathbf{V}\cdot\mathbf{n})\mathbf{n}$. This trace is a visualization and solver diagnostic, not a stability proof: the dynamical question is still whether the translated path-history ledger retains the same active causal roots, Jacobian floors, energy/action records, and branch identity.

#### Collision-Free Single-Circle Winding Lemma

Let $M\ge 2$ continuous labeled worldlines remain on one fixed nondegenerate circle for a common labeled period $P>0$, with $\mathbf X_i(P)=\mathbf X_i(0)$ for every label and $\mathbf X_i(T)\ne\mathbf X_j(T)$ for every $i\ne j$ and every $T\in[0,P]$. Choose one orientation for the circle and continuous lifts $\theta_i:[0,P]\to\mathbb R$ of that common angular coordinate. Each label then has an integer signed winding number

$$
w_i=\frac{\theta_i(P)-\theta_i(0)}{2\pi}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ceb41420e72a533c)

For a pair of labels, $\delta_{ij}=\theta_i-\theta_j$ is continuous and avoids $2\pi\mathbb Z$ because the paths never coincide. It therefore remains in one connected component of $\mathbb R\setminus2\pi\mathbb Z$. Both endpoint values lie in the same open interval of width $2\pi$, while

$$
\delta_{ij}(P)-\delta_{ij}(0)=2\pi(w_i-w_j).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d983a9fef902c818)

The left side has magnitude less than $2\pi$ and the right side is an integer multiple of $2\pi$, so $w_i=w_j$. Hence every labeled architrino has the same signed net lap count and the same signed mean angular rate over the common period.

> Claim grade: derived. The lemma permits unequal instantaneous angular velocities, including temporary reversals, because it constrains only the net winding. It does not establish acceleration balance, retention, or stability. It excludes collisions or collision continuations, return only as an unlabeled set modulo permutation, a collapsed or changing circle, departure from the circle, and paths without a common labeled period. Falsifier: a continuous collision-free labeled common-period family on one fixed nondegenerate circle with unequal winding numbers would refute the result.

### Candidate Spiral Momentum Budget Across the Hinge

This subsection records a modeling hypothesis rather than a derived law. The desired closure would link the spiral path, the per-hit acceleration law, and the angular-momentum budget across the full velocity range. Below the wake speed, the binary feels only partner hits, and the principal circular branch has positive tangential work. A contraction ansatz must therefore explain how radial tightening survives that anti-damping record through non-circular geometry, wake-flux export, or a later multi-root ledger. The per-cycle gain parameter $\Delta L_c$ is only a provisional bookkeeping variable for that unresolved branch-history calculation.

**Branch-birth jump target:** a smooth doubling rule is too strong unless the active causal-root ledger stays unchanged. On a fixed signed branch chart $b(s)$, the per-cycle escaped angular-momentum entry should instead be written
$$
\Delta L_{\mathrm{cycle}}(s)
=
\sum_{\rho\in b(s)}
\ell_{\rho}^{\mathrm{esc}}(s),
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f9340e93e3880a6c)

Here $\rho$ ranges over the retained root records assigned an escaped angular-momentum entry by a separately constructed boundary account. A root birth changes the available entries, but does not by itself imply a discontinuity in the integrated cycle charge. If the pre-existing partner cycle account has equal one-sided limits, no other channel changes, and the new self contribution has an accepted finite limit, the proposed hinge balance reduces to
$$
\Delta L_{\mathrm{cycle}}(1^+)-\Delta L_{\mathrm{cycle}}(1^-)
=
\ell_{\mathrm{self},0}^{\mathrm{esc}}(1^+),
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c23a0717c77b6a1a)

The one-sided limits use the same finite-$\eta$ event prescription and cycle normalization. Equality of the new self export with the pre-hinge partner export is a separate hypothesis; no doubling rule follows from root count. To distinguish local acceleration from export, define the kinematic self angular increment
$$
\Delta\ell_{\mathrm{kin,self}}
=
\lim_{\eta\to0^+}\int_{T^-}^{T^+}
R(T)A_{\mathrm{self},0,\eta}^{\mathrm{tan}}(T)\,dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7e7f7eabed7564de)

when the declared transit has a finite regulator-independent limit. For a quadratic kinetic proxy, multiplication by $\mu_{\mathrm{arch}}$ gives the per-member mechanical angular increment. It is not automatically escaped angular momentum: an independent wake charge and conservation equation must relate the two accounts, with signs, endpoints, and both binary members included. If the limit fails, neither an accepted impulse nor a jump in the physical cycle charge has been established.

This section treats an exponential-in-angle spiral (logarithmic spiral) as a **modeling assumption** rather than a derived law. It sets the bookkeeping target: a path-history acceleration sum whose signed branch-birth increments and boundary wake fluxes yield the spiral contraction. Near $s=1^+$ the principal self branch approaches the coincident endpoint caustic displayed below, and the canonical acceleration weight is $W^{\mathrm{acc}}=1/|J_s|$. This is not a generic interior fold. Its divergent contribution requires an accepted event treatment.

### Circular Self-Hit Threshold at the Wake Speed

On the uniform circular chart, $\|\mathbf V\|=c_f$ is a branch threshold rather than a symmetry point. Strictly below it, a history that has always remained sub-field-speed has no nontrivial self-hit root. Strictly above it, the circular geometry admits a principal self branch. Equality is a grazing endpoint and requires its own event treatment. This result is branch-specific: uniform rectilinear motion at speed different from $c_f$ has no nontrivial self root, because its chord speed never equals $c_f$. A nonuniform straight history still requires the full root test. On the principal circular branch, with full delay angle $0<\delta_s<2\pi$, the self-delay equation is
$$
\delta_s = 2s\sin(\delta_s/2), \qquad s=\frac{\|\mathbf V\|}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7af528a44359dc7c)

Writing $s=1+\mu$ with $\mu>0$ small, the principal root satisfies
$$
\delta_s \sim \sqrt{24\mu},
\qquad
\sin(\delta_s/2)\sim \sqrt{6\mu}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3bc38b3b7bfc47bf)

The associated branch Jacobian is
$$
J_s = 1-s\cos(\delta_s/2)=1-\frac{\delta_s}{2}\cot(\delta_s/2)\sim 2\mu
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b3bf24b912c47c07)

The transmitter-side root-density diagnostics therefore scale as
$$
\frac{1}{\sin(\delta_s/2)|J_s|}\sim\frac{1}{2\sqrt6}\mu^{-3/2},
\qquad
\frac{1}{\sin^2(\delta_s/2)|J_s|}\sim\frac{1}{12}\mu^{-2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f24fd137abed9a1c)

This is the first major consequence of the transmitter-side Jacobian: the hinge is not merely a change in root count but a genuine **caustic onset** for transmitter-emission density and action counting. On the non-translating symmetric circular chart the equal-projection lemma gives $D_r=D_t$, but $W^{\mathrm{acc}}=1/|J_s|$. The canonical self-hit acceleration components therefore scale as
$$
\frac{1}{\sin(\delta_s/2)|J_s|}\sim\frac{1}{2\sqrt6}\mu^{-3/2},
\qquad
\frac{1}{\sin^2(\delta_s/2)|J_s|}\sim\frac{1}{12}\mu^{-2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c15fe92f2b57d467)

The principal self branch therefore has a non-integrable coincident-birth warning in the current analytic control. A formation history that crosses this boundary needs a finite continuation through the event. An all-time circle above wake speed can have ordinary self-hits at every phase without crossing the boundary.

### Self-Hit: Definition and Diagnostics

Partner delay already makes architrino dynamics path-history dependent. A self-hit adds same-transmitter feedback: an architrino receives a causal wake that it emitted earlier along its own worldline.

**Geometric condition (absolute coordinates):** For a given architrino with trajectory $\mathbf X(T)$, a self-hit event is a pair of times $(T_t, T_{\mathrm{hit}})$ with $T_{\mathrm{hit}} > T_t$ such that
$$
\|\mathbf X(T_{\mathrm{hit}}) - \mathbf X(T_t)\| = c_f (T_{\mathrm{hit}} - T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4c581ca6c1e9cf32)

and the architrino is the transmitter of the causal wake surface emitted at $T_t$.

**Terminology split:** Hit type is determined by **transmitter identity**. A **self-hit** has the same transmitter and receiver; a **partner hit** has a different transmitter and receiver. Root count is a separate question: either transmitter can contribute one active causal root or multiple active roots at the same reception time. Thus "self-hit" does not mean "multi-hit," and "partner hit" does not mean "single-hit."

**Dynamical role:**
- On any interval with strict sub-field-speed motion, self-hit is absent by the triangle-inequality root test, unless older path-history emissions from a prior super-field-speed interval remain active.
- As velocities exceed $c_f$ on curved histories, emitted causal wake surfaces can catch up with the transmitter's future positions, generating candidate nonlocal feedback and effective restoring or destabilizing accelerations depending on configuration.
- In generic trajectories, once an architrino has exceeded $c_f$ and emitted wakes in that regime, it can later slow below $c_f$ and still experience self-hits from those earlier emissions because the active record is non-Markovian.
- For binary and Noether braid assemblies, repeated outward self-hit contributions are candidate ingredients of a lower-radius barrier. Stable radii, frequencies, limit cycles, and attractors require separate tangential, radial, wake-boundary, and return-map closure.

For the circular-geometry details (principal angles, winding numbers, discrete self-hit branches), see **Setup and Notation (Symmetric Frame)** in **Maximum-Curvature Binary — Circular**.

### Post-Threshold Self-Hit Phase

Once the circular branch admits same-transmitter roots, the architrinos interact with their own earlier, repulsive wakes. The total acceleration on each architrino then becomes a superposition of attraction from its partner and self-repulsion. For the electrino:
$$
\mathbf A_{1, \text{total}}(T) = \mathbf A_{1,2}(T) + \mathbf A_{1,1}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9a69dd9bee7ee82e)

In the circular benchmark, the principal self-hit branch ($m=0$) becomes available only on the super-field-speed side; at higher speeds, additional self-hit and partner-hit roots can turn on (see **Root Multiplicity vs. Speed**). The new self-repulsive term, $\mathbf A_{1,1}(T)$, grows rapidly as the path curvature increases and changes the tangential ledger. On the same-sheet principal chart that tangential contribution is forward; in the full signed ledger, older sheets can contribute with the opposite tangential sign. This post-threshold phase is therefore a branch-certificate target, not a generic tightening law: any radial arrest or continued contraction must be decided by the signed multi-root ledger, wake-history accounting, and stability certificate described below.

### Maximum-Curvature Binary — Circular

The circular acceleration components use the transmitter-side weight $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$. On the unregularized circular chart, a numerical scan locates balance points, and a separate interval proof establishes an exact periodic history at the first listed speed.

Once self-hit turns on, the natural question is whether the dynamics converge to a limiting curvature. The candidate limit is called the **maximum-curvature binary (MCB)**. This section collects the circular two-body self-hit analysis, including delay geometry, acceleration components, and the criteria a later stability calculation must satisfy. It does not establish an MCB attractor.

For a proposed MCB in a finite-width wake model, stability analysis requires a well-posed state-dependent delay system at fixed width $\eta>0$. Extending that analysis to $\eta\to0$ requires a separate limit argument. The formal state-space framework appears in **State Space and Well-Posedness of the Two-Body Delay System**. The instability result for the exact circle instead follows directly on its ordinary-root chart under the unchanged equation.

The section characterizes a circular, constant-speed, constant-radius ansatz for two opposite-polarity architrinos and asks where curvature $1/R$ is maximized. It uses normalized wake-speed units with $c_f=1$ and the canonical delayed per-hit law with radial line of action and transmitter-side acceleration weight.

The geometric question is whether an opposite-polarity pair can trace a smallest-radius steady circle when its only acceleration contributions come from delayed partner and self hits. In the canonical law, each retained hit carries $c_f/|D_t|$ as its acceleration weight and $D_r/D_t$ separately for root playback.

#### Foundational Context (Ontological Clarification)

##### The Maximum-Curvature Binary (MCB) as Fundamental Unit

The architecture hypothesizes that the **maximum-curvature binary (MCB)** would be reachable first by one declared persistent binary index of a candidate Noether braid. On the super-field-speed circular chart, certified same-transmitter roots supply outward radial contributions but do not by themselves establish a lower-radius barrier; centripetal and tangential closure must come from the complete signed ledger. This mechanism does not by itself assign a braid-taxonomy member. If the branch is certified as a stable and reproducible attractor, it would supply candidate **fundamental physical units** (length and time); see **Emergent Properties and Measurement Standards** below for the explicit definitions.

**Universal cap target:** a stable circular branch provides a local candidate radius and speed. A unique global curvature cap additionally requires comparison with every admitted circular and noncircular binary family, including other attractors and their basins. Local attraction and reproducibility alone do not exclude a smaller-radius branch.

If realized, the MCB radius $r_{\text{min}}$ is expected to be determined by the balance of:
1. opposite-polarity causal-wake attraction, with the stripped inverse-square surrogate scaling as $\epsilon^2/r^2$,
2. self-hit repulsion (non-Markovian feedback when same-transmitter roots exist; super-field-speed circular history is the relevant branch),
3. the inward acceleration required by the circular kinematics.

The architecture requires more than an isolated periodic solution: it hypothesizes a robust MCB attractor. After the neutral time-shift direction and any exact symmetry directions are quotiented, the nontrivial Floquet multipliers must lie strictly inside the unit circle, and the basin must have nonzero measure under a declared preparation measure. Neutrality or instability would reject the MCB as the attractor used by the candidate orthogonal-axis three-binary ladder; it would not by itself authorize an undeclared change to the interaction law.

> Claim grade: guessed for MCB attractor status. Falsifier: absence of a full-vector circular balance, a nontrivial Floquet multiplier on or outside the unit circle, or a zero-measure basin under the declared preparation would reject the attractor claim.

#### Setup and Notation (Symmetric Frame)

- **Two architrinos** with polarity bookkeeping labels $q_1 = -\epsilon$ and $q_2 = +\epsilon$ (where $\epsilon = |e|/6$).
- **Equal-time positions** (in absolute time $T$) are diametrically opposite on a circle of radius $R$ about the midpoint.
- **Uniform circular motion**: Angular speed $\omega$, constant tangential speed $s = R\omega$.
- **Non-translating binary**: Circle center (midpoint) is fixed in Euclidean 3D space; no net translation.

#### Translating Binary Handoff to Lorentz Closure

The circular maximum-curvature benchmark is also the rest-frame boundary condition for the first material clock/ruler test. The translating ansatz keeps absolute time and the primitive wake speed explicit:
$$
\mathbf X_{\sigma}(T)
=
u T\,\hat{\mathbf e}
+
\sigma\,\boldsymbol{\rho}_u(\theta(T)),
\qquad
\sigma\in\{+1,-1\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-116ae71707d08388)

where $\boldsymbol{\rho}_0$ is the circular branch studied here and $\boldsymbol{\rho}_u$ is the deformed periodic orbit, if it exists, on the retained moving branch chart.

This is a direct delayed-root calculation, not a coordinate boost imposed on the answer. The root equations must be solved again with the transmitter positions, transmitter velocities, partner-hit records, self-hit records, and Jacobian factors evaluated on the translating history. The decisive outputs are the moving period $P_u$ and the projected size ratio $L_{\parallel}(u)/L_{\perp}(u)$. In primitive units the Lorentz target is
$$
\frac{P_u}{P_0}=\gamma_f(u),
\qquad
\frac{L_{\parallel}(u)}{L_{\perp}(u)}=\frac{1}{\gamma_f(u)},
\qquad
\gamma_f(u)=\left(1-\frac{u^2}{c_f^2}\right)^{-1/2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ed308a8866ffe052)

Here $P_0$ is the reference cycle period of the same declared clock branch.

The exact residual definitions and Theorem G role are recorded in [Lorentz Kinematics](../../../../markdown/aaa/spacetime/lorentz-kinematics.md#translating-binary-benchmark). A Lorentzian result would make the two-body branch the first derived substrate clock. A non-Lorentzian residual would be equally informative because it would identify the first place where the primitive two-body kernel pressures the larger Lorentz-closure program.

Two conditional results constrain this handoff without producing a moving branch. First, for the exactly circular planar rest record, full spatial equivariance, global polarity-reversal invariance, smooth group velocity dependence, and local branch uniqueness modulo center and phase imply $P(\mathbf u)=P(-\mathbf u)$, so the first-order period coefficient vanishes. This fails as a branch statement if the symmetry exchanges two inequivalent moving branches, the rest record is chiral or nonplanar, or the retained-history rule distinguishes group velocity directions.

Second, no real linear map of the restricted form

$$
T'=\alpha T+\lambda x_\parallel,
\qquad
x_\parallel'=\frac{x_\parallel}{\gamma_f}+\beta T,
\qquad
\mathbf x_\perp'=\mathbf x_\perp
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ec622d7b2b0d86e0)

preserves every causal-root quadratic at nonzero group velocity, because coefficient matching requires $c_f^2\lambda^2=\gamma_f^{-2}-1=-u^2/c_f^2<0$. This is an exact no-go only for that complete map class; a wider class that also changes transverse lengths lies outside the claim. Neither result is evidence that a translating branch exists.

Symmetry therefore removes one inexpensive linear-period test, and the restricted map cannot manufacture the desired branch. The delayed dynamics still has to find or reject the branch directly.

The moving-branch test also requires root retention. Write $\mathbf X_i(T)=uT\hat{\mathbf e}+\boldsymbol\rho_i(T)$. For a receiver ahead of its transmitter in the co-moving history, assume $\hat{\mathbf e}\cdot[\boldsymbol\rho_i(T)-\boldsymbol\rho_j(T-\Delta)]\ge d_{\min}>0$. Projecting the causal chord onto $\hat{\mathbf e}$ gives $(c_f-u)\Delta\ge d_{\min}$, hence for $0\le u<c_f$,
$$
\Delta_{\mathrm{forward}}(u)\geq \frac{d_{\min}}{c_f-u}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bfe09dc75a000d92)

This divergence is stronger than the Lorentz factor divergence,
$$
\gamma_f(u)\sim\sqrt{\frac{c_f}{2}}\,(c_f-u)^{-1/2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4b089642eac934b5)

as $u\to c_f^-$, provided the leading separation floor stays uniformly positive. If the moving branch shrinks that floor, the delay bound must be reevaluated with its actual $u$ dependence. Showing a stretched period alone does not establish retention of the forward root. One diagnostic is
$$
\mathcal{R}_{\mathrm{Lor\text{-}root}}(u)
=
\frac{\Delta_{\mathrm{forward}}(u)/P_u}
{M_b^{\mathrm{mem}}(u)+\epsilon_h},
\qquad
M_b^{\mathrm{mem}}(u)=\frac{h_b^{\mathrm{lock}}(u)}{P_u},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e324194a02a56819)

where $h_b^{\mathrm{lock}}$ is the declared retained-history depth of the moving branch and $\epsilon_h>0$ is a fixed normalization floor. If this residual diverges on the finite-$\eta$ moving chart, the two-body branch has run out of retained causal roots before it has derived Lorentz closure; the handoff must then move to a Noether-sea or larger assembly response rather than being booked as a bare-binary result.

For the more restrictive chasing-root asymptotics $r\sim c_fd_{\min}/(c_f-u)$ and $D_t\sim c_f-u$, the companion contribution scales as

$$
\frac{1}{r^2}\frac{c_f}{|D_t|}
\sim
\frac{c_f-u}{c_fd_{\min}^2}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e96c7e69227c7e82)

Under those asymptotics the hit weakens linearly while its delay diverges. Smoothness and $D_t\ne0$ alone do not establish either estimate. A finite history boundary can remove a weak root discontinuously. This calculation fixes neither the branch period nor a physical memory law, and a different approach to a transmitter fold requires its own asymptotics.

An older forward hit can become weaker while remaining necessary to the declared ledger. Losing it at a finite window is a separate boundary event.

The branch-qualified symbol matters: $h_b^{\mathrm{lock}}$ is the measured retained-history depth of this locked moving branch, whereas bare $h$ later denotes a generic history-space horizon. A translating-branch certificate must report $h_b^{\mathrm{lock}}$ rather than silently substituting the generic horizon.

For fixed positive $d_{\min}$ and retained depth $h_b^{\mathrm{lock}}$, requiring $\Delta<h_b^{\mathrm{lock}}$ gives the necessary speed bound $u<u_{\mathrm{crit}}$, where
$$
u_{\mathrm{crit}}
=
c_f-\frac{d_{\min}}{h_b^{\mathrm{lock}}},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a12c1a15fd910bca)

This is an exclusion bound, not the exact first exit speed. At or above it, the required root cannot remain inside the strict memory window; below it, retention still needs the actual delay. For example, with $c_f=1$, stationary separation $(1,3,0)$ has forward floor one but delay $\sqrt{10}$, so a depth of two already misses the root despite satisfying the speed bound. The [Master Equation starvation result](../../../../markdown/aaa/dynamics/master-equation.md#delay-map-theorem-pack-formalized) separates this memory-boundary event from an interior fold.

Let $C_i(T_t)$ denote a wake emitted by member $i$. For the circle, the full delay angle is $\phi=\omega\Delta>0$. Each root has its own $\phi$; the full equations are $\phi=2s|\sin(\phi/2)|$ for self hits and $\phi=2s|\cos(\phi/2)|$ for partner hits. Reduced angles and winding labels describe these roots locally but do not generate all of them by adding $2\pi m$ to one common principal root.

##### Phase Angles and Delays

In the following principal positive-sheet formulas, $\delta_s\in(0,\pi]$ and $\delta_p\in(0,\pi)$ are full delay angles. The self chart covers $1<s\le\pi/2$; continuation beyond it uses the signed atlas below. The chord formulas in this subsection apply on these domains:
- **Self** (same architrino): Current position -> its own past emission position that hits "now."
  - Causal delay: $\Delta_s$; angular separation: $\delta_s = \omega \Delta_s$.
  - Chord length: $r_s = 2R \sin(\delta_s / 2)$.

- **Partner** (other architrino): Current position -> partner's past emission position that hits "now."
  - Causal delay: $\Delta_p$; angular separation: $\delta_p = \omega \Delta_p$.
  - Chord length: $r_p = 2R \cos(\delta_p / 2)$.

##### Causal-Time Constraints in Normalized Field-Speed Units

For a signal to travel from emission point to reception point:
$$
r = c_f \cdot \Delta \quad \Rightarrow \quad r = \Delta \quad \text{(in units where } c_f = 1\text{)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5d72250b685366bf)

This yields two delay equations:

1. **Self-hit**:
  $$
  \delta_s = \omega \Delta_s = \omega \cdot r_s = \omega \cdot 2R \sin(\delta_s / 2) = 2s \sin(\delta_s / 2)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-679084cba0182b7a)

2. **Partner hit**:
  $$
  \delta_p = \omega \Delta_p = \omega \cdot r_p = \omega \cdot 2R \cos(\delta_p / 2) = 2s \cos(\delta_p / 2)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-c0098e33ef4500fd)

These equations determine the principal positive-sheet roots on the stated domains. The full absolute-chord equations determine every older root and the continued principal self root.

**Circular-branch threshold**: On this uniform circular branch, self-hit roots exist only when $s > 1$ (i.e., $\|\mathbf V\| > c_f$). For $s \le 1$, no self-hit roots occur on the circular chart. This is a branch-specific root result, not a general speed-only criterion for arbitrary histories.

---

##### Principal Partner-Root Certificate

For the partner branch, write the full delay angle as
$$
\phi=\omega\Delta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f2f257da55db47df)

and the chapter speed ratio as
$$
\beta_f=\frac{\omega R}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-19e481375424b42f)

In this non-translating circular certificate, $\beta_f$ is the same speed ratio denoted $s$ elsewhere in the chapter. The principal partner-root equation is
$$
2\beta_f\cos\frac{\phi}{2}=\phi,
\qquad
0<\phi<\pi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dd3c84cc0800fa6e)

The function $F(\phi)=2\beta_f\cos(\phi/2)-\phi$ satisfies $F(0)=2\beta_f>0$, $F(\pi)=-\pi$, and
$$
F'(\phi)=-\beta_f\sin\frac{\phi}{2}-1<0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ca2a51f9363e76b5)

on $(0,\pi)$. Therefore the principal partner root exists and is unique for every $\beta_f>0$.

The same conclusion gives a derived transversality floor. On the principal partner branch,
$$
J_p=1+\beta_f\sin\frac{\phi}{2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c58a6a7553be6587)

so the dimensional root-transversality quantity is
$$
\kappa_{\mathrm{hit}}^{\mathrm{bin}}
\equiv
\left|
c_f-\hat{\mathbf r}\cdot\mathbf V_j(T-\Delta)
\right|
=
c_f\left(1+\beta_f\sin\frac{\phi}{2}\right)
>
c_f
$$

[View →](../../../../../equation-mapping.html#corpus-equation-03f0682d60a16f1c)

This floor is not an admissibility parameter for the principal branch; it is a computed property of the circular geometry. It certifies that the simple-root chart cannot fail by partner-root tangency on the principal partner branch.

The instantaneous radial-balance equation is also closed form. Setting the inward partner radial acceleration equal to the required centripetal acceleration gives
$$
\frac{\beta_f^2c_f^2}{R}
=
\frac{\kappa\epsilon^2}
{4R^2\cos(\phi/2)J_p}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0d4201e774ca3534)

and therefore, with $R_*=\kappa\epsilon^2/c_f^2$,
$$
\frac{R}{R_*}
=
\frac{1}
{4\beta_f^2\cos(\phi/2)J_p}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4fad02f6365fca11)

As $\beta_f\to0$, the root satisfies $\phi\sim2\beta_f$, and the balance reduces to
$$
\omega^2R^3=\frac{\kappa\epsilon^2}{4}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-874ac7b8086a1de5)

which is the delayed Coulomb-Kepler scaling for the isolated opposite-polarity pair.

The same principal branch still cannot be a uniform orbit. The delayed partner line of action has a forward tangential projection, so
$$
a_\theta^{(\mathrm{part})}
=
\frac{\kappa\epsilon^2\sin(\phi/2)}
{4R^2\cos^2(\phi/2)J_p}
>
0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f18f2f353f33b583)

and the instantaneous work rate satisfies $A_\theta^{(\mathrm{part})}R\omega>0$. Thus the principal branch has positive tangential work in the partner-only circular reduction: it gives the radial family above, but it also pumps tangential energy. A constant-speed circular binary therefore requires a signed multi-root tangential residual
$$
\sum_{T_t\in\mathcal{C}_{12}(T)}A_\theta^{(12)}(T;T_t)
+
\sum_{T_t\in\mathcal{C}_{11}(T)}A_\theta^{(11)}(T;T_t)
=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6d474b13a9ba4ecb)

pointwise on the complete acceleration ledger. A wake-energy balance is an additional requirement and cannot cancel acceleration unless an actual extra interaction contributes the corresponding term to the same EOM. The self-hit barrier candidate therefore lies above the circular self threshold, while its tangential balance remains an independent condition.

Additional partner roots are not speculative. The full delay-angle equation is
$$
\phi=2\beta_f\left|\cos\frac{\phi}{2}\right|,
\qquad
\phi>0,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3e24b4ed75e3a368)

and the retained ledger must record the sheet sign
$$
\sigma_p=\operatorname{sign}\!\left(\cos\frac{\phi}{2}\right).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5e86613c4eaf9f85)

Positive-cosine and negative-cosine windows both contain admissible partner sheets. The principal root lies on the positive sheet in $(0,\pi)$. Higher positive-sheet pairs appear when the corresponding window maximum reaches zero:
$$
\sqrt{\beta_f^2-1}
+
\arcsin\frac{1}{\beta_f}
=
2\pi k
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1b5263e714814f61)

for $k\ge1$. At equality the two roots are born at a tangency; above it they thicken the partner-hit ledger. Negative-sheet partner roots are represented by $\phi=2\pi m-\alpha_p$ in the signed-sheet notation below. The first such branch is born at the minimum of
$$
\beta_-(\alpha_p)
=
\frac{2\pi-\alpha_p}{2\cos(\alpha_p/2)},
\qquad
0<\alpha_p<\pi,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f5b62cfd3e5010ef)

whose tangency condition is $\tan(\alpha_p/2)=2/(2\pi-\alpha_p)$. It carries the opposite tangential sign. The root census is therefore a computed signed branch diagram rather than a positive-window-only conjecture.

##### Signed Root Census and Speed Ladder

**Root**: An emission time $T_t < T_r$ (from either self or partner) that satisfies the causal constraint $r = c_f (T_r - T_t)$ and produces a hit at reception time $T_r$.

**Integer-indexed older roots (winding numbers)**:

On a positive orientation sheet, reduced angles $\tilde\delta_s\in(0,\pi]$ and $\tilde\delta_p\in[0,\pi)$ determine chord geometry. An older partner root may have $\tilde\delta_p=0$ with winding $m\ge1$: its chord is the diameter, not a coincidence. The principal partner root has strictly positive reduced angle. Every angle must carry its root index; two roots can occur within one $(m,\sigma)$ window.

The positive-sheet equations are

- **Self**:
 $$
 \delta_s(m) = \tilde{\delta}_s + 2\pi m = 2s \sin(\tilde{\delta}_s / 2), \quad m = 0, 1, 2, \dots
 $$

 [View →](../../../../../equation-mapping.html#corpus-equation-6b3508d6d529e695)

- **Partner**:
 $$
 \delta_p(m) = \tilde{\delta}_p + 2\pi m = 2s \cos(\tilde{\delta}_p / 2), \quad m = 0, 1, 2, \dots
 $$

 [View →](../../../../../equation-mapping.html#corpus-equation-d24b00d3b8013558)

**Geometric interpretation**:
- The minimal separations $\tilde{\delta}_s$, $\tilde{\delta}_p$ determine the **same-sheet principal geometry** (chord lengths, acceleration directions).
- The winding index $m$ affects **timing/ordering** of multiple hits inside that same-sheet convention.

**Signed-sheet completion:** write the full delay angle as $\phi=2\pi m+\sigma\alpha$, where $\sigma\in\{+1,-1\}$ denotes the orientation of the reduced angle. Self roots use $0<\alpha_s\le\pi$ and partner roots $0\le\alpha_p<\pi$; require $\phi>0$. Negative sheets have $m\ge1$. At $\alpha_s=\pi$, keep only the positive representation; at $\alpha_p=0$, also keep only the positive representation with $m\ge1$. This avoids double counting shared endpoints. The positive-sheet restriction is a subset of roots, not an orientation-forgetting quotient. A further index distinguishes multiple roots in the same window.

For the full signed ledger, write
$$
\phi_s^{\sigma,m,k}=2\pi m+\sigma\alpha_{s,m,\sigma,k},
\qquad
\phi_p^{\sigma,m,k}=2\pi m+\sigma\alpha_{p,m,\sigma,k},
\qquad \Delta=\phi/\omega
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4b8936a3ab67cdda)

Here $k$ enumerates distinct roots in a window, ordered by full delay. The signed circular equations are
$$
2\pi m+\sigma\alpha_s=2s\sin(\alpha_s/2),
\qquad
2\pi m+\sigma\alpha_p=2s\cos(\alpha_p/2)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5cbb5c55957b27ff)

The corresponding tangential signs are $\sigma\cos(\alpha_s/2)$ for self roots and $\sigma\sin(\alpha_p/2)$ for partner roots, up to positive branch weights. The signed sheet is therefore not a cosmetic ledger choice: it is the first place the bare circular kernel can acquire a tangential contribution with the opposite sign from the same-sheet no-go record.

| Transmitter identity | Sheet | Allowed winding | Tangential sign away from endpoints | First boundary |
| --- | --- | ---: | ---: | ---: |
| Partner | $\sigma=+1$ | $m\ge0$ | positive for $\alpha_p>0$; zero at $\alpha_p=0$ | principal root for all $s>0$; older representation reached at $s=\pi$ |
| Partner | $\sigma=-1$ | $m\ge1$ | negative | first interior tangency at $s=s_{p,-}^\star$ |
| Self | $\sigma=+1$ | $m\ge0$ | positive for $\alpha_s<\pi$; zero at $\alpha_s=\pi$ | principal root enters at $s=1$ and leaves this representation above $\pi/2$; first older pair at $s_1^\star$ |
| Self | $\sigma=-1$ | $m\ge1$ | negative | principal root continues onto this representation above $s=\pi/2$ |

The consolidated structural speed ladder of the circular atlas is therefore

| Speed | Root-ledger event |
| ---: | --- |
| $s=1$ | principal positive-sheet self root enters from $\alpha_s=0$ |
| $s=\pi/2$ | existing principal self root crosses $\phi=\pi$ with $J_s=1$; its tangential sign changes, while the root count stays one |
| $s=s_{p,-}^\star\approx2.97169$ | first negative-sheet partner pair is born at an interior tangency |
| $s=\pi$ | existing partner root reaches $\phi=2\pi$ with $J_p=1$ and changes representation; no physical root is born |
| $s=s_1^\star\approx4.60334$ | first older positive-sheet self pair is born at an interior tangency |

The negative-partner threshold and the first older positive-self threshold are fixed by
$$
s_{p,-}^\star
=
\min_{0<\alpha<\pi}
\frac{2\pi-\alpha}{2\cos(\alpha/2)}
\approx
2.97169,
\qquad
\sqrt{(s_1^\star)^2-1}
-
\arccos\!\left(\frac{1}{s_1^\star}\right)
=
\pi.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9221dccabe0a9274)

The first negative self sheet, $m=1,\sigma=-1$, obeys
$$
2\pi-\alpha=2s\sin(\alpha/2)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ff6bb373ed56f825)

and is the continuation of the principal self root above $s=\pi/2$. At the shared endpoint, a wake crosses the diameter $2R$ while the transmitter travels half a circumference, giving $s=\pi/2$ and $J_s=1$. The root count does not change. Its tangential projection is negative above this value. Below it, the complete circular ledger contains only positive tangential contributions, including the strictly positive principal partner contribution. Consequently:

> Derived on the complete unregularized circular chart: no isolated constant-speed circular binary closes for $0<s\le\pi/2$. The principal partner contribution is strictly positive; the sole self contribution, when present, is nonnegative. The equality endpoint is regular for the noncoincident self root. This conclusion does not cover noncircular histories or additional interactions.

The root equations and positive principal-partner term supply this sign proof. A negative root contribution or a zero complete tangential sum on this same domain would falsify it. Energy exported through the boundary cannot change that kinematic requirement without a corresponding acceleration in the EOM.

Above $\pi/2$, signed tangential cancellation becomes possible. A uniform circular history solves the Master Equation when the complete sum vanishes tangentially and supplies the required inward radial acceleration at every phase. A conserved energy for that history requires its own derivation.

---

#### Per-Hit Directions and Acceleration Components

##### Local Coordinate Frame at Receiver

- **Radial outward**: $\hat{e}_r$ (from rotation center toward receiver).
- **Tangential**: $\hat{e}_t$ (direction of motion along circle).

##### Unit Directions from Emission to Reception

**Self-hit**:
$$
\hat{u}_s = \sin(\delta_s / 2) \, \hat{e}_r + \cos(\delta_s / 2) \, \hat{e}_t
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d528317cc5516f91)

**Partner hit** (geometric chord across circle):
$$
\hat{u}_p = \cos(\delta_p / 2) \, \hat{e}_r - \sin(\delta_p / 2) \, \hat{e}_t
$$

[View →](../../../../../equation-mapping.html#corpus-equation-999fc8e5bd526ce2)

##### Canonical Per-Hit Accelerations

Using the delayed law with line-of-action direction and transmitter-side acceleration weight (where $\kappa$ is a coupling constant and $\epsilon = |e|/6$), define the same-root factors

$$
W_s^{\mathrm{acc}}=\frac{c_f}{|D_{t,s}|},
\qquad
W_p^{\mathrm{acc}}=\frac{c_f}{|D_{t,p}|}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-345420b59d5b4f34)

The canonical per-hit acceleration contributions are

$$
\mathbf A_s = +\kappa \epsilon^2 \frac{W_s^{\mathrm{acc}}}{r_s^2} \hat{u}_s,
\qquad
\mathbf A_p = -\kappa \epsilon^2 \frac{W_p^{\mathrm{acc}}}{r_p^2} \hat{u}_p.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8283dd3ffa815b21)

On the non-translating circular chart, $D_r=D_t$ on each retained chord, so root playback is one. The following principal positive-sheet expressions use $W_s^{\mathrm{acc}}=1/|J_s|$ and $W_p^{\mathrm{acc}}=1/J_p$ with $J_p>0$. For all signed sheets the denominator is $|J_p|$, and directions use the signed reduced angles as specified in the full branch packet.

$$
\mathbf A_s = +\kappa \epsilon^2 \frac{1}{r_s^2|J_s|} \hat{u}_s,
\qquad
\mathbf A_p = -\kappa \epsilon^2 \frac{1}{r_p^2J_p} \hat{u}_p.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-46fc98c0ea86dc48)

The transmitter-side factors remain the root-density and transversality diagnostics:

$$
J_s \equiv 1-\frac{\mathbf V_{\text{self}}(T_t)\cdot \hat{u}_s}{c_f},
\qquad
J_p \equiv 1-\frac{\mathbf V_{\text{partner}}(T_t)\cdot \hat{u}_p}{c_f}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-222a78eb8bf4caf1)

---

##### Explicit Circular Jacobians

For the symmetric circular geometry, the transmitter velocities can be resolved exactly against the line-of-action directions:
$$
\mathbf V_{\text{self}}(T_t)\cdot \hat{u}_s = s\cos(\delta_s/2),
\qquad
\mathbf V_{\text{partner}}(T_t)\cdot \hat{u}_p = -s\sin(\delta_p/2)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3f67145e70534eba)

Hence the branch Jacobians reduce to
$$
J_s = 1-s\cos(\delta_s/2),
\qquad
J_p = 1+s\sin(\delta_p/2)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a1fa1ea81d573082)

Using the delay constraints gives equivalent forms
$$
J_s = 1-\frac{\delta_s}{2}\cot(\delta_s/2),
\qquad
J_p = 1+\frac{\delta_p}{2}\tan(\delta_p/2)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e20a3822a1516ea4)

These formulas make the transmitter-side transversality asymmetry between the two branch types explicit:

- The principal positive partner branch has $J_p>1$. A negative partner sheet has $J_p=1-s\sin(\alpha_p/2)$, which can be negative or approach zero. Its acceleration uses $|J_p|$.
- The self branch can satisfy $J_s \to 0^+$, producing the causal bunching that sharpens self-hit into a null-separatrix wall for root density, action counting, and finite-$\eta$ branch certification.

---

##### Transmitter-Side Radial and Tangential Diagnostics

Define **inward radial** as positive (toward center) and **tangential** as positive in direction of motion.

These are canonical per-hit acceleration components on the stated principal positive circular chart: the root geometry and transmitter weight have already been included. A translating or deformed history must recompute them. The displayed net rows include one partner and one self root only; the full ledger sums all active roots and their signed directions.

**Chord lengths**:
$$
r_s = 2R \sin(\delta_s / 2), \quad r_p = 2R \cos(\delta_p / 2)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2aa860050763be5e)

**Inward radial diagnostic components**:

- **Self** (repulsive -> outward -> negative):
 $$
	 A_{s,\text{rad}}^{t} = -\kappa \epsilon^2 \frac{\sin(\delta_s / 2)}{r_s^2\,|J_s|} = -\frac{\kappa \epsilon^2}{4R^2 \sin(\delta_s / 2)\,|J_s|}
 $$

 [View →](../../../../../equation-mapping.html#corpus-equation-ec403851e72cedfe)

- **Partner** (attractive -> inward -> positive):
 $$
	 A_{p,\text{rad}}^{t} = +\kappa \epsilon^2 \frac{\cos(\delta_p / 2)}{r_p^2\,|J_p|} = +\frac{\kappa \epsilon^2}{4R^2 \cos(\delta_p / 2)\,|J_p|}
 $$

 [View →](../../../../../equation-mapping.html#corpus-equation-3aa80ae0062942b8)

**Net inward radial diagnostic**:
$$
A_{\text{rad}}^{t} = \frac{\kappa \epsilon^2}{4R^2} \left( \frac{1}{\cos(\delta_p / 2)\,|J_p|} - \frac{1}{\sin(\delta_s / 2)\,|J_s|} \right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-49d425561ed2044a)

**Tangential diagnostic components**:

- **Self**:
 $$
	 T_s^{t} = +\kappa \epsilon^2 \frac{\cos(\delta_s / 2)}{r_s^2\,|J_s|} = \frac{\kappa \epsilon^2 \cos(\delta_s / 2)}{4R^2 \sin^2(\delta_s / 2)\,|J_s|}
 $$

 [View →](../../../../../equation-mapping.html#corpus-equation-9b5af381c8c1e16e)

- **Partner**:
 $$
	 T_p^{t} = +\kappa \epsilon^2 \frac{\sin(\delta_p / 2)}{r_p^2\,|J_p|} = \frac{\kappa \epsilon^2 \sin(\delta_p / 2)}{4R^2 \cos^2(\delta_p / 2)\,|J_p|}
 $$

 [View →](../../../../../equation-mapping.html#corpus-equation-84fa67ffb7a47f8f)

**Net tangential diagnostic**:
$$
T^{t} = T_s^{t} + T_p^{t}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2a5247be966ed03d)

---

##### Sub-Field-Speed Simplification

When $s \le 1$, self-hits do not occur ($\delta_s$ has no solution). Only the partner contributes to this transmitter-side diagnostic:

$$
T^{t}(s \le 1) = T_p^{t} = \frac{\kappa \epsilon^2}{4R^2} \frac{\sin(\delta_p / 2)}{\cos^2(\delta_p / 2)\,|J_p|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1d7442a967d9b4c9)

Using the delay relation $\delta_p = 2s \cos(\delta_p / 2)$:

$$
T^{t}(s \le 1) = \frac{\kappa \epsilon^2 s^2}{R^2} \frac{\sin(\delta_p / 2)}{\delta_p^2\,|J_p|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7e6136bf8133adc8)

Because $J_p = 1+s\sin(\delta_p/2) > 1$, the transmitter-side delay geometry weakens the canonical contribution relative to a stripped inverse-square surrogate by the factor $1/J_p$. Its tangential sign remains positive. For $s\le1$, the full signed census contains only this principal partner root: no self root, older positive partner root, or negative sheet is active. A particle-only constant-speed circular orbit is therefore excluded on the full circular root ledger throughout the sub-field-speed regime. A causal retained-history account is still required for any broader conservation claim.

---

#### Requirements for True Circular Orbit (Working Hypothesis)

For uniform circular motion at fixed radius $R$ and constant speed $s$:

1. **Receiver-side centripetal balance**:
  $$
A_{\mathrm{rad}}^{\mathrm{tot}}(T)=\frac{s^2}{R},
\qquad A_{\mathrm{tan}}^{\mathrm{tot}}(T)=0\quad\text{for every }T
$$

  [View →](../../../../../equation-mapping.html#corpus-equation-a0642be4451c6de4)

2. **Finite-window energy balance**:
  $$
\left\langle\frac{d}{dT}\left(K_\mu+E_{\mathrm{wake},W}\right)\right\rangle_W
+\left\langle\Phi_{\mathrm{wake},\partial W}\right\rangle_W=0
$$

  [View →](../../../../../equation-mapping.html#corpus-equation-26557bc502288453)

  Here $K_\mu$ is the chosen quadratic proxy, $E_{\mathrm{wake},W}$ the independently constructed retained interaction/wake account, and $\Phi_{\mathrm{wake},\partial W}$ the outward boundary flux, with any other transfers added explicitly. This is a conservation target in addition to the pointwise circular EOM. Neither zero average power nor compensating wake flux permits nonzero total tangential acceleration on a constant-speed circle.

  On a declared branch chart $b$, this balance has an operational work record:
  $$
  P_{b,\mathrm{work}}^{(\eta)}(T)
  =
  \sum_i
  \mu_{\text{arch}}\,
  \mathbf A_{i,b}^{(\eta)}(T)
  \cdot
  \mathbf V_i(T)
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-9ad8965a858b7e5b)

  For a circular constant-speed benchmark, $\mathbf V_i$ is tangent to the orbit and the radial record does no instantaneous work, so
  $$
\left\langle P_{b,\mathrm{work}}^{(\eta)}\right\rangle_{P_b}
=\mu_{\mathrm{arch}}s_b\sum_{i=1}^{2}
\left\langle A_{i,b}^{\mathrm{tan}}\right\rangle_{P_b}
$$

  [View →](../../../../../equation-mapping.html#corpus-equation-7fb3fe13d2d79f07)

  for the quadratic proxy, with $A_{i,b}^{\mathrm{tan}}$ the per-member component. Equal symmetric components give twice the single-member power. A physical constant-speed circle has zero total tangential acceleration on each member, not merely zero cycle average. For a general kinetic scalar, replace the coefficient inside the member sum by its work-power factor $\mu_K(\|\mathbf V_i\|)$; this factor is not physical architrino mass.

---

##### Tangential Drive and Wake Escapement

**Theorem (Same-sheet no-go for constant-speed circular orbit in the bare two-body kernel).** In the symmetric, non-translating circular binary with canonical delayed radial acceleration contributions only, and with active roots restricted to the same-sheet principal branch chart defined above, the net tangential acceleration is strictly positive whenever at least one causal root contributes.

$$
T_{\mathrm{net}}
=
\sum_{m\in\mathcal{M}_p} w_{p,m} T_{p,m}
\;+\;
\sum_{m\in\mathcal{M}_s} w_{s,m} T_{s,m}
>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ed91b29f8aba3607)

Here $w_{p,m},w_{s,m}\ge0$ are the same-root canonical weights; the principal partner weight is strictly positive. If an auxiliary regularization or truncation deletes that root, this proof no longer applies. The sets enumerate every root separately, including multiplicity within a winding window.

*Proof.*
For any active positive-sheet partner branch, the tangential contribution is
$$
T_{p,m}
=
\frac{\kappa\epsilon^2}{4R^2}
\frac{\sin(\tilde{\delta}_{p,m}/2)}{\cos^2(\tilde{\delta}_{p,m}/2)}
\ge0,
\qquad \tilde{\delta}_{p,m}\in[0,\pi)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5c31b988a2090bd0)

and for any active self branch (when present),
$$
T_{s,m}
=
\frac{\kappa\epsilon^2}{4R^2}
\frac{\cos(\tilde{\delta}_{s,m}/2)}{\sin^2(\tilde{\delta}_{s,m}/2)}
\ge0,
\qquad \tilde{\delta}_{s,m}\in(0,\pi]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cd922f4c09761daf)

The sign is branch-invariant on this same-sheet chart because winding changes timing, not chord orientation. Therefore each summand in $T_{\mathrm{net}}$ is nonnegative. The always-present principal partner root is strictly positive, including when a self branch sits at its endpoint with zero tangential projection. Hence $T_{\mathrm{net}}>0$ on the certified chart. $\square$

**Corollary.**
Within the positive-sheet bare two-body kernel, exact constant-speed circular motion is impossible because the total tangential acceleration is positive. Signed roots or additional physical interactions may alter that sum. A wake boundary charge can complete energy accounting, but cannot rescue the circle by bookkeeping alone.

**Interpretation.** The positive tangential component is not merely an obstruction to be erased. In a finite local window, partner and self wakes are continually emitted while only a subset of their causal wake surfaces later hit a local receiver. A local binary can be called conservative only if the retained causal wake state, its boundary exchange, and the active-root record close energy, momentum, and angular momentum on the same update.

**Cycle-integral reading.** On a prescribed circle, let $\theta$ be receiver phase and define
$$
\omega_T^{(b)} = R\,T_{\mathrm{net}}^{(b)}(\theta)\,d\theta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-19c31bb40d3a5aef)

as the tangential work one-form per unit quadratic bookkeeping coefficient, since arc length is $R\,d\theta$. Its integral is work per coefficient, not angular impulse. The positive-sheet record has
$$
\oint_{S^1}\omega_T^{(b)}>0,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bcd3689fdb93dd85)

A one-form on a circle is the derivative of a single-valued function only if its full-cycle integral vanishes. Thus the nonzero period defines a nontrivial class in $H^1(S^1)$, the space of one-forms modulo exact derivatives. A proposed total work account may seek
$$
\left[\omega_T^{(b)}
+\omega_{\partial W}^{(b)}
+\omega_{\mathrm{wake}}^{(b)}
+\omega_{\mathrm{multi}}^{(b)}
\right]=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ae449c3f33bf0eff)

where each additional one-form must be derived from its actual signed work account on the same phase cycle. This is a conservation target, not another acceleration term. A separate dimensionless mechanical angular-increment diagnostic is
$$
N_{\mathrm{ang}}^{(b)}
=
\frac{\mu_{\text{arch}}}{h_{\mathrm{act}}}
\int_0^{P_b} R\,T_{\mathrm{net}}^{(b)}(T)\,dT
=
\frac{\mu_{\text{arch}}}{h_{\mathrm{act}}\,\omega_b}
\oint R\,T_{\mathrm{net}}^{(b)}(\theta)\,d\theta,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5ee2d900406f5b30)

Here $h_{\mathrm{act}}$ is a declared action unit and $T_{\mathrm{net}}$ is the per-member tangential acceleration; sum member increments for a binary total. The second equality assumes uniform $\omega_b$. This mechanical proxy is not an escaped angular charge without a separate conservation derivation. For general $\mathbf p=P(s)\hat{\mathbf V}$, longitudinal momentum response is $P'(s)=\mu_K(s)$ but transverse response is $P(s)/s$; differentiating $\mathbf X\times\mathbf p$ determines the correct angular account. A blanket substitution of $\mu_K$ into the angular formula is therefore invalid.

The positive-sheet chart supplies persistent tangential acceleration. The stability question begins only after actual signed roots or additional interactions satisfy the circular vector equation. Independent wake charges then test conservation on that solution.

---

#### What "Maximum Curvature" Demands

**Mechanism summary (self-hit balance):** once $s>1$, each self-hit contributes a **repulsive acceleration away from its own past emission point**. In the symmetric circular geometry that repulsion has a radial outward component and a signed tangential component. As the radius shrinks, both partner attraction and self-hit repulsion scale like $1/R^2$ times their transmitter-side weights $1/|J|$. A circular curvature candidate requires the inward partner sum minus the outward self sum to equal $s^2/R$, with zero total tangential acceleration, and the coincident self-root birth must first have a finite accepted event treatment.

The non-translating symmetric circular radial target is therefore the transmitter-side weighted acceleration contribution:

$$
A_{\text{rad}} = \frac{\kappa \epsilon^2}{4R^2} \left( \frac{1}{\cos(\delta_p / 2)J_p} - \frac{1}{\sin(\delta_s / 2)|J_s|} \right).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9aef3ea1a516f4b5)

For translating, deformed, or non-circular branches, this target must be restored to the same-root form with $W_{\bullet}^{\mathrm{acc}}=c_f/|D_{t,\bullet}|$, with $D_{r,\bullet}/D_{t,\bullet}$ retained separately for root playback.

At fixed speed, decreasing $R$ raises the required inward acceleration $s^2/R$. The available acceleration must be evaluated with every root's Jacobian and the full signed sum. Changing one chord factor does not determine the trend:

1. On the principal partner family, $1/(\cos\xi_p(1+s\sin\xi_p))$ includes both geometry and the transmitter weight. It decreases from near one at small $s$ toward $2/\pi$ at large $s$, despite the decrease of $\cos\xi_p$. Indeed, $s=\xi_p/\cos\xi_p$ makes its denominator $\cos\xi_p+\xi_p\sin\xi_p$, whose derivative is $\xi_p\cos\xi_p>0$ on the principal interval.
2. On the principal self family, the full angle crosses $\pi$ at $s=\pi/2$; its chord and signed tangential projection must be continued on the correct sheet. The principal positive-sheet row is not a complete high-speed radial sum.

Two distinct balance mechanisms are now mathematically visible:

1. **Near-threshold coincident endpoint caustic.** On the principal self branch, $D_t$ loses its floor as $s\downarrow 1^+$, and the transmitter-side acceleration weight diverges as $1/|D_t|$. The coincident branch birth therefore remains a failed singular event until a finite regulator-independent transition is certified.

2. **Higher-speed multi-branch redistribution.** At larger $s$, additional self branches turn on and redistribute the outward response across several winding sectors. In that regime the detailed balance depends on the full transmitter-side weighted sum over all active branches rather than on the principal branch alone.

The positive tangential contributions on the restricted sheet exclude a uniform circle on that sheet alone. At $s\approx3.07036$, older partner hits supply the opposing tangential acceleration. The complete sum gives an exact periodic circle of the unchanged Master Equation. Its response to small disturbances rules it out as a stable maximum-curvature binary, as the circular balance and perturbation analysis below shows.

A proposed grazing branch requires an event treatment in addition to smooth-arc Floquet analysis. A Conley index records topological information about an isolated invariant set; an isolating neighborhood need not trap nearby forward trajectories. A persistent index can describe a saddle and does not by itself identify a periodic orbit or prove attraction. For a history-space grazing continuation, one must establish the applicable compactness and admissibility conditions, identify the continued invariant set, and separately prove trapping or contraction toward the orbit. Failure of an index comparison on one neighborhood diagnoses that continuation attempt, not every possible MCB branch.

---

#### Emergent Properties and Measurement Standards

If a stable MCB exists, it provides a concrete **rod** and **clock** defined entirely by the two-body delay dynamics. Let
$$
d_0 := R_{\text{MCB}}, \qquad P_0 := \frac{2\pi}{\omega_{\text{MCB}}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1f72dd4e4e729012)

The natural Layer-I two-body units are
$$
R_*=\frac{\kappa\epsilon^2}{c_f^2},
\qquad
T_*=\frac{R_*}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a18476ab029c629b)

so the first MCB outputs are the dimensionless ratios
$$
\frac{R_{\mathrm{MCB}}}{R_*},
\qquad
\frac{P_0}{T_*},
\qquad
\beta_{\mathrm{MCB}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e6cca7d00e47ed2e)

rather than additional fitted constants. Once $(c_f,\kappa,\epsilon)$ fixes the length, time, and polarity units, the signed-root ledger and stability problem must compute those ratios as pure numbers.

Then $d_0$ is the candidate fundamental length scale of the architecture, and $P_0$ is the candidate fundamental time scale. Their comparison with the wake propagation speed is the dimensionless MCB speed factor
$$
\beta_{\mathrm{MCB}}
=
\frac{R_{\mathrm{MCB}}\omega_{\mathrm{MCB}}}{c_f}
=
\frac{2\pi d_0}{c_fP_0}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0259af4b1bc11ab2)

so the wake propagation speed is not an imposed architrino-speed limit. It is the propagation reference used to compare the MCB rod and clock, while individual architrinos may enter super-field-speed regimes with
$$
\|\mathbf V\|>c_f
$$

[View →](../../../../../equation-mapping.html#corpus-equation-159a10b5ae5d31fe)

A stable reproducible attractor supplies local dynamical reference units. The stronger claim that every assembly ruler and clock reduces to fixed multiples of $(d_0,P_0)$ remains a universality hypothesis requiring a derivation of the other assemblies and their selection of this reference branch.

A circular branch also carries an oriented normal. In its plane define
$$
\hat{\mathbf n}_{\mathrm{MCB}}
=
\hat{\mathbf r}\times\hat{\mathbf V},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b1bce6b032776b52)

with $\hat{\mathbf r}$ pointing from the center to one chosen polarity and $\hat{\mathbf V}$ along its motion. This is an axial vector relative to the spatial frame, not a protected two-valued chirality of the isolated circle. A continuous rotation through $\pi$ about an in-plane axis takes the normal to its negative while preserving every distance, causal root, transmitter ordering, and Jacobian dot product. The chapter's spatial covariance guarantees that this rotation preserves the circular equations.

A protected handedness label would require additional physically retained framing, such as an enclosing assembly orientation, and a proof that admissible deformations cannot reverse that relative label. The isolated circular normal alone does not supply such an invariant or two disconnected basins.

If the MCB does not exist as a stable attractor, these emergent standards must be replaced by whatever stable limit structure the dynamics actually support.

#### Root Multiplicity vs. Speed

This section separates the two terminology axes used throughout the chapter:

- **Transmitter identity**: self-hit ($j=i$) or partner hit ($j\ne i$).
- **Root count**: single-root or multi-root on the current branch chart.

The self-hit onset is dynamically special because it introduces same-transmitter feedback and an outward self-repulsive channel. Partner multi-hit is still part of the same super-field-speed root topology: at higher speeds, older partner wake surfaces can also satisfy the causal-root condition and contribute additional inward channels.

In the same-sheet uniform circular, non-translating geometry, admissible self-roots are indexed by winding number $m \ge 0$ and minimal angular separation $\tilde{\delta}_s \in (0, \pi]$:

$$
\delta_s = \tilde{\delta}_s + 2\pi m = 2s \sin(\tilde{\delta}_s / 2)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f28884b49ad67b66)

##### Counting Self-Hits by Winding Index

For fixed winding $m \ge 0$, define
$$
f_m(\delta;s)=2s\sin(\delta/2)-\delta-2\pi m,
\qquad \delta\in(0,\pi]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-aac7e4226c4dbf5c)

An $m$-branch same-sheet self-hit exists exactly when $f_m(\delta;s)=0$ has a solution in $(0,\pi]$.

- For the principal branch $m=0$, the threshold is sharp:
  $$
  s_0^\star = 1
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-f6c717f00f8d3a75)

- For higher winding numbers $m\ge 1$, the appearance threshold is determined by the tangency condition at the interior maximizer $f_m'(\delta;s)=0$, namely
  $$
  \cos(\delta^\star_m/2)=\frac{1}{s},
  \qquad
  \sqrt{(s_m^\star)^2-1}-\arccos\!\left(\frac{1}{s_m^\star}\right)=\pi m
  $$

  [View →](../../../../../equation-mapping.html#corpus-equation-1f9c6d29dc1762e6)

Higher positive-sheet self pairs are born at these tangencies. The principal positive representation exists only for $1<s\le\pi/2$ and then continues on a negative sheet without changing the full root count. Each older pair requires two root indices until one member passes a shared representation boundary.

For large winding number $m$, the threshold has the asymptotic form
$$
s_m^\star = \pi m + \frac{\pi}{2} + O\!\left(\frac{1}{m}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bfea2a29a2e9a7c7)

so the equally spaced picture is recovered only as a high-speed approximation.

**Uniform rectilinear comparison:** constant-speed straight motion with $s\ne1$ has no nontrivial self hit. Curvature is not necessary for arbitrary nonuniform histories: with $c_f=1$, the prescribed path $X(T)=(T^2,0,0)$ from zero to one has a self chord of length one over a delay of one. This is a geometric counterexample, not a claimed free EOM solution.

The self-hit root count is therefore a genuine branch-bifurcation diagram for the circular benchmark. Here
$$
s=\frac{\|\mathbf V\|}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3549cb7a383b91c5)

is the chapter's speed ratio. Physical root counts are constant between true birth/death or retained-boundary events. Changes of reduced-angle representation at $s=\pi/2$ or $s=m\pi$ do not create roots. Higher interior births have $J=0$; the principal self birth is instead an excluded coincident endpoint.

##### Root Counts and Signed Degree

For a fixed reception event on a one-parameter family of branch histories, write the root function as
$$
F_{ij}(T_t;s)
=
\|\mathbf X_i(T;s)-\mathbf X_j(T_t;s)\|
-c_f(T-T_t).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e039ae2ca69de5bd)

Active causal roots are zeros of $F_{ij}$ within the retained emission interval. A generic interior fold in a one-parameter family requires
$$
F_{ij}=0,\quad \partial_{T_t}F_{ij}=0,\quad
\partial_{T_t}^2F_{ij}\ne0,\quad \partial_s F_{ij}\ne0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5ae7567fc04d918b)

Away from those folds, the signed degree
$$
D_{ij}(s)
=
\sum_{T_t\in\mathcal{C}_{ij}(T;s)}
\operatorname{sign}\!\left(\partial_{T_t}F_{ij}(T_t;s)\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c7591e4bdb50ca80)

is locally constant provided roots are finite, the interval endpoints stay nonzero, and no singular event occurs. A generic interior fold creates or removes two roots of opposite derivative sign, preserving this degree. A root leaving the memory boundary can change it; the coincident self endpoint needs its own event rule. These integers are root counts and signed degrees. Calling them a Morse complex additionally requires chain groups and boundary maps, which are not constructed here. The [assembly topological-charge discussion](../../../../markdown/aaa/noether-braid/noether-braid-topological-charge.md) uses these data as inputs, not as a replacement for their event definitions.

##### Parameter-Free Circular Branch Packet

The circular two-body benchmark can now be stated as a parameter-free branch record. Use the Layer-I units
$$
R_*=\frac{\kappa\epsilon^2}{c_f^2},
\qquad
\rho=\frac{R}{R_*},
\qquad
s=\frac{R\omega}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4f1f4bf1ed5e3967)

and factor out the acceleration scale $c_f^2/R_*$. The remaining equations depend only on the dimensionless radius $\rho$, the speed ratio $s$, and the signed causal-root ledger.

For the principal partner branch, let $\xi_p=\delta_p/2$. The delay equation is
$$
\cos\xi_p=\frac{\xi_p}{s},
\qquad
0<\xi_p<\frac{\pi}{2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cfa3ec6a61efb761)

with
$$
J_p=1+s\sin\xi_p
$$

[View →](../../../../../equation-mapping.html#corpus-equation-969e1e922d667c33)

as the transmitter-side transversality diagnostic. For a general signed partner branch $\alpha_p=(\xi,\sigma,m)$, use
$$
2\pi m+2\sigma\xi=2s\cos\xi,
\qquad
J_p(\xi,\sigma;s)=1+\sigma s\sin\xi.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6fb95ab7bbce2f30)

The canonically weighted circular acceleration coefficients are
$$
P_{\mathrm{rad}}(\xi,\sigma;s)=\frac{1}{\cos\xi\,|J_p|},
\qquad
P_{\mathrm{tan}}(\xi,\sigma;s)=\frac{\sigma\sin\xi}{\cos^2\xi\,|J_p|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4422a91942b79d59)

where radial is measured inward and tangential is measured in the direction of motion.

For the self packet, change explicitly to the full delay half-angle $\xi=\phi_s/2>0$ and the sine-lobe sign $\sigma_{\sin}=\operatorname{sign}(\sin\xi)$. This sign differs from the reduced-angle orientation $\sigma$ above. The equations are
$$
\sigma_{\sin}\sin\xi=\frac{\xi}{s},
\qquad
\sigma_{\sin}=\operatorname{sign}(\sin\xi)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-48786dfa3d2c7508)

with
$$
J_s(\xi,\sigma_{\sin};s)=1-s\sigma_{\sin}\cos\xi
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0c217ffbd2986532)

as the transmitter-side transversality diagnostic. The outward radial and signed tangential canonical circular coefficients are
$$
S_{\mathrm{rad}}(\xi,\sigma_{\sin};s)=\frac{s}{\xi\,|J_s|},
\qquad
S_{\mathrm{tan}}(\xi,\sigma_{\sin};s)=\frac{s^2\sigma_{\sin}\cos\xi}{\xi^2\,|J_s|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dac177081b1631e8)

Higher self-root births occur at tangencies:
$$
\tan\xi^\star=\xi^\star,
\qquad
s^\star=|\sec\xi^\star|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-16c46242ccebe455)

and these births are also Jacobian-null events, $J_s=0$.

On a fixed signed ledger $b$, the dimensionless circular MCB candidate equations are therefore
$$
\mathcal{G}_{\mathrm{rad}}^{(b)}(\rho,s)
=
\frac{1}{4\rho^2}
\left(
\sum_{\alpha_p\in b_p}P_{\mathrm{rad}}(\alpha_p;s)
-
\sum_{\alpha_s\in b_s}S_{\mathrm{rad}}(\alpha_s;s)
\right)
-
\frac{s^2}{\rho}
=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5ad6daf7ca9c08c6)

and
$$
\mathcal{G}_{\mathrm{tan}}^{(b)}(\rho,s)
=
\frac{1}{4\rho^2}
\left(
\sum_{\alpha_p\in b_p}P_{\mathrm{tan}}(\alpha_p;s)
+
\sum_{\alpha_s\in b_s}S_{\mathrm{tan}}(\alpha_s;s)
\right)
=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e03435a2612340e5)

Here $b_p$ and $b_s$ are the partner-hit and self-hit entries in the signed causal-root ledger. The equations are parameter-free because $\kappa$, $\epsilon$, and $c_f$ have already been absorbed into $R_*$ and the acceleration scale. A common zero of these two residuals is only an algebraic circular MCB candidate; acceptance as a stable branch still requires the finite-window return-map certificate, positive Jacobian floors, and energy record described below.

##### Circular Self-Hit Sign Theorem and Complete-Ledger Measurement

The uniform-circular self-hit geometry supplies a derived sign result. For the full delay half-angle $\xi>0$,
$$
\left|\sin\xi\right|=\frac{\xi}{s},
\qquad
\hat{\mathbf u}_s
=
|\sin\xi|\,\hat{\mathbf e}_r
+
\operatorname{sign}(\sin\xi)\cos\xi\,\hat{\mathbf e}_t
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7637a296378ff6bd)

Every nondegenerate self-hit therefore has a strictly outward radial projection. On the principal branch $\xi\in(0,\pi)$, the tangential projection changes from forward to backward exactly at
$$
\xi=\frac{\pi}{2},
\qquad
s=\frac{\pi}{2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-48fd5d41c94a7b8e)

This is exact on the uniform-circular chart, not a general threshold for non-circular histories. The derivation and falsifiers are given in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#super-field-speed-single-architrino-uniform-circular-self-hit).

The absolute value in the root equation is essential. The first additional self-root pair is born at
$$
\tan\xi_1^\star=\xi_1^\star,
\qquad
s_1^\star
=
\sqrt{1+(\xi_1^\star)^2}
\approx
4.6033388488
$$

[View →](../../../../../equation-mapping.html#corpus-equation-36d4a8566bb7167a)

The next pair is born at $s_2^\star\approx7.7897057675$. At $s=8$, the complete self ledger contains five roots, with full delay angles approximately $319.2409^\circ$, $413.6433^\circ$, $632.7112^\circ$, $859.1794^\circ$, and $911.8419^\circ$. A three-root census at that speed has omitted the alternating-sine pair.

> Claim grade: derived for the sign and birth equations; measured for the numerical values below by the [circular self-hit analyzer](../../../../../scripts/equation-mapping/analyze-circular-self-hit-binary.mjs). It brackets monotone half-lobes, checks roots against direct Euclidean chord geometry, and evaluates acceleration from circular position/velocity vectors. Its default scan uses $1<s<20$, 4,000 samples per regular interval, a root tolerance of $2\times10^{-14}$, and fold offsets of $2\times10^{-8}$. A finite scan is not an interval proof of all zeros. Falsifier: a missed root, failed chord check, or disagreement with the separately derived component formula invalidates the corresponding measurement; matching saved outputs alone establishes reproduction.

The canonical principal-partner tangential coefficient is $0.7083439236$ at $s=6$ and $1.1141796596$ at $s=10$, in units $\kappa\epsilon^2/R^2$. At $s=10$, the principal self coefficient is $-0.2782507206$, while all five active self roots sum to $-0.0902141750$.

On $1<s<20$, the analyzer scan finds no tangential zero in the restricted ledger containing the principal partner root and every self root. Its measured minimum is approximately $0.2389668633$ in units $\kappa\epsilon^2/R^2$ at $s\approx1.7972747766$. Its radial coefficient changes sign at $s\approx1.8471246228$, not at $\pi/2$; the two values solve different balance equations, so their proximity has no derived significance.

Including the older partner hits gives the following numerical balance points in the circular scan.

| $s$ | Net radial coefficient, outward positive | Algebraic radius $R/R_*$ |
| ---: | ---: | ---: |
| $3.0703566254$ | $-0.8196069638$ | $0.0869416735$ |
| $6.2184549634$ | $-1.2902686401$ | $0.0333668459$ |
| $9.3764360282$ | $-1.8001431321$ | $0.0204753554$ |

**Existence.** The table gives rounded measurements. For the first row, an interval calculation proves that the unchanged Master Equation admits an exact periodic binary. At every receiver event there are three ordinary partner hits and one positive-delay self-hit. Enclosing all four delay roots gives a continuous total tangential coefficient with opposite signs at the ends of a speed interval around $s=3.07036$. At its exact zero the radial coefficient is strictly inward. Choosing the radius so that the inward acceleration equals $s^2/R$ fixes $R/R_*\approx0.08694167$ in the chapter's normalized units. Advancing the pair in phase rotates every emission point, receiver and acceleration together. The balance at one phase therefore holds at every absolute time.

**Stability.** An independent Cartesian calculation of the linearized delayed acceleration encloses two positive real growth rates for disturbances in the pair's common radius and phase. The corresponding disturbances grow exponentially to first order. There is also a local nonlinear result for complete past histories compatible with the equation at release. Some such histories can start arbitrarily close to the circle, even outside mirror symmetry, and leave a fixed neighborhood of its rigid-motion orbit in finite time. Here distance compares position and velocity histories together with their first derivatives. All eight ordinary hits persist through departure. Whether the pair subsequently remains bound is open.

**Formation.** On the exact history the two architrinos have always circled above wake speed. Each of the four hits has positive delay and a nonzero transmitter factor throughout the orbit. A pair prepared below wake speed would have to pass through wake speed to reach this motion. The circular solution supplies no history through that transition.

The measurement is conditional on the canonical line of action from the transmitter's emission point to the receiver event. A counterfactual inertially extrapolated construction replaces only the acceleration direction by
$$
\hat{\mathbf d}_{\mathrm{ext}}
=
\frac{
\mathbf X_r(T_r)
-
\left[
\mathbf X_t(T_t)+\mathbf V_t(T_t)(T_r-T_t)
\right]
}{
\left\|
\mathbf X_r(T_r)
-
\left[
\mathbf X_t(T_t)+\mathbf V_t(T_t)(T_r-T_t)
\right]
\right\|
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2022ac7e8e371495)

while retaining the actual causal roots, emission-site distance, and canonical transmitter-side acceleration weight. This convention isolates the line-of-action sensitivity without substituting a different wake-density law.

Applying the extrapolated direction at the three tabulated speeds gives the following acceleration coefficients.

| Emission-site balance speed $s$ | Extrapolated-direction radial coefficient | Extrapolated-direction tangential coefficient |
| ---: | ---: | ---: |
| $3.0703566254$ | $+0.1986630540$ | $-0.3350989817$ |
| $6.2184549634$ | $+0.1969175233$ | $-0.1271086141$ |
| $9.3764360282$ | $+0.1881554019$ | $-0.0742863069$ |

The same counterfactual ledger has tangential zeros near $s=3.2253960989$, $6.2226379612$, and $9.3769260902$, but their radial coefficients are respectively $+0.1357894119$, $+0.1768252822$, and $+0.1802347924$, with outward sign positive. The scan through $1<s<20$ finds six tangential zeros and no simultaneous inward-radial point.

> Claim grade: measured for this counterfactual construction, not for canonical dynamics. The closed-form extrapolated direction independently checks the vector evaluator, while the causal roots remain checked against the Euclidean chord residual. Falsifier: a same-domain scan that finds a simultaneous inward-radial and tangential zero, or failure of the direct vector evaluator to reproduce the closed-form counterfactual components, would reject the result.

The equilibrium criterion therefore fails before stability analysis: none of the extrapolated-direction zeros is a circular solution, so a Floquet multiplier or delayed-history spectrum about those rows would have no dynamical referent. This is an acceleration-balance negative for the measured counterfactual candidates, not a measured instability.

The autonomous wake-state reduction in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#autonomous-emission-labeled-wake-transport) resolves the regular-domain ontology dependency under the present postulates. A fixed emission-site center with radius growing at absolute speed $c_f$ has the canonical emission-site normal and the canonical $c_f/|D_t|$ weight. Redirecting only the acceleration is not a surface-normal response; moving the emitted center inertially changes absolute propagation speed, causal support, and root weight. The extrapolated calculation measures how the balance depends on that change of direction.

The local departure result applies to the isolated circular pair at the first tabulated speed. Noncircular contraction, the symmetric logarithmic spiral, multi-architrino braids and configurations embedded in the Noether sea have different delayed histories and require their own acceleration and stability analyses.

---

#### Discrete Azimuth Pattern of Circular Hits

**Context**: Non-translating, uniform circular binary at fixed speed $s$. Receiver "now" at azimuth $\theta = 0$.

The emission points on the circle that can produce hits "now" form a **finite, discrete set** of azimuths determined by the delay equations--**not arbitrary locations**. Because roots are indexed by winding number $m$ and, in the full ledger, sheet sign $\sigma$, multiple hits at the same "now" can occur for different signed windings, but the admissible azimuths remain a finite comb and never fill the circle.

##### Partner Hits

- Reduced partner angle: $\tilde\delta_p\in[0,\pi)$, with zero admitted only for an older positive representation.
- The signed causal delays and their allowed windings are those in the **Signed Root Census and Speed Ladder** above.

- **Emission azimuth** at reception:
 $$
 \varphi_p^{\sigma,m}(s) = \pi-\sigma\tilde{\delta}_p^{\sigma,m}(s)
 $$

 [View →](../../../../../equation-mapping.html#corpus-equation-1bcd94b7531bdac6)

- **Events:** negative-sheet pairs arise at interior tangencies. A member can cross $\alpha_p=0$ at $s=m\pi$ into an older positive representation; this is a regular chart change, not another birth.
- At fixed speed only finitely many windings occur. Along a fixed older positive representation as speed increases, its reduced angle and emission azimuth must be obtained from its own root equation; increasing the winding at fixed speed is not an infinite-angle limit.
- Partner multi-hit means $M_p(s)>1$: the base partner branch plus one or more older partner roots. These additional roots affect the inward partner-root ledger, but they do not create same-transmitter feedback.

##### Self-Hits

- Minimal angular separation: $\tilde{\delta}_s \in (0, \pi]$.
- The signed causal delays and their allowed windings are those in the **Signed Root Census and Speed Ladder** above.

- **Emission azimuth** at reception:
 $$
 \varphi_s^{\sigma,m}(s) = -\sigma\tilde{\delta}_s^{\sigma,m}(s)
 $$

 [View →](../../../../../equation-mapping.html#corpus-equation-74fcfe83066fcbb3)

- **Existence windows**:
 - The full principal self root exists for every $s>1$. Its positive $m=0$ representation covers $1<s\le\pi/2$, with $\tilde\delta_s\to0^+$ at onset.
 - Above $s=\pi/2$, that same root has the negative $m=1$ representation. The shared endpoint is counted once.
 - For older positive sheets with $m \ge 1$, the branch appears only when the self-delay equation develops an interior tangency. The exact threshold $s_m^\star$ is determined in **Counting Self-Hits by Winding Index** above.
 - A positive-sheet fold creates two roots whose reduced angles initially move in opposite directions. The root that reaches $\alpha_s=\pi$ continues on a negative representation. For a fixed winding at large speed, the appropriate reduced angle approaches zero, and its emission azimuth approaches zero modulo $2\pi$, not $-\pi$.

---

#### Super-Field-Speed Root Ledgers and Resonance Lock

The super-field-speed regime is not merely the same spiral at a larger speed. It changes the root topology of the binary. Once
$$
\|\mathbf V\|>c_f
$$

[View →](../../../../../equation-mapping.html#corpus-equation-159a10b5ae5d31fe-2)

the receiver can intersect multiple older causal wake surfaces from both its own path and its partner's path. In the circular reduced model, these intersections are counted by two integer ledgers:
$$
N_s(s)=\#\left\{\phi>0:\phi=2s|\sin(\phi/2)|\right\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fcd6561e8a6c2301)

$$
M_p(s)=\#\left\{\phi>0:\phi=2s|\cos(\phi/2)|\right\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-521f686be8eefbf0)

The self-ledger
$$
N_s
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a6a99a74942169d4)

tracks outward self-hit channels. The partner-ledger
$$
M_p
$$

[View →](../../../../../equation-mapping.html#corpus-equation-576a149f2fb73f35)

tracks inward partner-hit channels. Both are integer-valued because a causal root either exists or it does not. As
$$
s
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6eed536a611d6853)

varies, the full circular counts change at physical root births; a finite retained record also changes when roots enter or leave its memory interval. Signed-label changes alone do not alter these counts.

A candidate stable super-field-speed bound state therefore cannot be described by a single smooth acceleration curve alone. It must satisfy a finite root-ledger balance:
$$
\sum_{m\in\mathcal{M}_p(s)}
A_{p,m}^{\mathrm{rad}}(R,s)
-
\sum_{m\in\mathcal{M}_s(s)}
A_{s,m}^{\mathrm{rad}}(R,s)
=
\frac{s^2}{R}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-22fc4463538b634d)

with each sum enumerating every root and $A_s^{\mathrm{rad}}$ denoting the positive outward magnitude in this balance. Uniform circular motion additionally requires the complete tangential acceleration to vanish pointwise. Its period average is the necessary diagnostic
$$
\left\langle
\sum_{\rho\in b} T_\rho(R,s;\eta)
\right\rangle_{P_b}
=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c06daf1549fd17c5)

where $P_b$ is the candidate period. On the exactly uniform non-translating circular chart the sum is constant in phase, so its zero average is equivalent to pointwise zero. That equivalence must not be carried over to arbitrary deformed histories. Older signed roots are included before any full-ledger claim.

Equivalently, on a fixed signed ledger $b$, the circular MCB search is the intersection problem
$$
G_{\mathrm{rad}}^{(b)}(R,s)=0,
\qquad
G_{\mathrm{tan}}^{(b)}(R,s)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-333b6fba15075b4f)

where
$$
G_{\mathrm{rad}}^{(b)}(R,s)
\equiv
\sum_{\alpha_p\in b_p}A_{\alpha_p}^{\mathrm{rad}}(R,s)
-
\sum_{\alpha_s\in b_s}A_{\alpha_s}^{\mathrm{rad}}(R,s)
-
\frac{s^2}{R}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9911c5b04660eb1d)

and
$$
G_{\mathrm{tan}}^{(b)}(R,s)
\equiv
\left\langle
\sum_{\alpha\in b}T_\alpha(R,s;\eta)
\right\rangle_{P_b}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-10d46f86a116af12)

with $b_p$ and $b_s$ denoting the partner-hit and self-hit entries inside the signed ledger $b$. The first curve enforces inward/outward radial balance, while the second enforces finite-window tangential closure. In the natural Layer-I units, the search lives in $(R/R_*,s)$, so any intersection is a parameter-free candidate point for that ledger. It is still only an algebraic MCB candidate until the fixed-ledger return map proves stability, positive Jacobian floors, and persistence under perturbation.

This gives a precise, conditional meaning to binary resonance lock. A stable slot would be a region of history space in which the integer pair
$$
(N_s,M_p)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-62b23a38136d33e4)

is fixed, the branch Jacobians stay transversal, and perturbations that approach a root threshold are pushed back into the same ledger rather than escaping to a neighboring one. If such a self-map certificate exists, the discreteness of
$$
N_s
\quad\text{and}\quad
M_p
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8fa572c7b03fcbbb)

would label dynamically retained root classes. Integer counts alone do not quantize radii or frequencies: a fixed ledger can persist on an open interval. Discrete geometric outputs require isolated solutions of the full balance and return equations, together with the physical preparation and selection mechanism. A continuous solution family within one ledger would falsify the count-only quantization claim.

This statement is deliberately conditional. This chapter derives the discrete root ledgers and the radial balance target, but the stability and quantization claims require the missing full-history certificate: finite active branches, positive Jacobian floors, transmitter-side acceleration-weight floors, returned-history closure, and a monodromy or boundary-trapping argument. In practice, that certificate may close first in a collinear breather or Noether braid setting rather than in the bare circular two-body kernel.

##### Branch Stability Target (Hessian Bridge)

The standard equilibrium test in central-force mechanics uses the Hessian of an instantaneous effective potential. If $q_\star$ is an equilibrium, the matrix
$$
H_{ab}(q_\star)=\partial_a\partial_b V_{\mathrm{eff}}(q_\star)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-936d35dcd5f53639)

tests local stiffness in the non-symmetry directions. This is useful as comparison language, but it is not yet a stability proof for an architrino binary because the acceleration law depends on path-history, the active signed causal-root ledger, the transmitter-side acceleration weight, and the branch Jacobian floors.

A cycle-averaged history Hessian is a possible diagnostic, not a general stability criterion. Let $\mathbf X_b$ be an actual periodic solution on a fixed signed ledger and let $y^a$ be declared reduced coordinates, with only proved symmetry directions removed. Define
$$
K^{(b)}_{ab}
=
\frac{1}{P_b}\int_0^{P_b}
\left.
\frac{\delta^2 U_{\eta,b}^{\mathrm{hist}}}{\delta y^a\,\delta y^b}
\right|_{\mathbf X_T=\mathbf X_{b,T}}
dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-894223f7794f8693)

Here $U_{\eta,b}^{\mathrm{hist}}$ must have a stated variational meaning; a work reconstruction alone does not supply a restoring operator. The sign of this averaged matrix has no general necessary or sufficient implication for delayed or gyroscopic stability. A relation to the full linearized history dynamics must be proved before using either positive or negative stiffness as a verdict.

The actual branch certificate must be delayed-history and Floquet-style. Let
$$
\mathcal{P}_b:\mathcal{N}_b\subset\mathcal{H}\to\mathcal{H}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4ee26b2542ac95ef)

advance an admissible history by one candidate cycle while the signed causal-root ledger remains fixed. A stable branch requires the return map to stay inside the same branch neighborhood,
$$
\mathcal{P}_b(\mathcal{N}_b)\subset\mathcal{N}_b,
\qquad
\inf_{\phi\in\mathcal{N}_b}|J(\phi)|\ge J_{\min}>0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c04f4f985bc8860c)

and the non-symmetry Floquet multipliers of $D\mathcal{P}_b[\mathbf{X}_b]$ to satisfy
$$
|\mu_\alpha|<1
$$

[View →](../../../../../equation-mapping.html#corpus-equation-92a6df169651777e)

At an actual periodic orbit of a differentiable history evolution, a rigorously bounded spectral radius below one on the true transverse space is a local attraction criterion. An approximate orbit requires an existence enclosure first. A grazing orbit also needs a well-defined event derivative or other continuation analysis; a persistent Conley index alone supplies neither periodicity nor attraction.

##### Finite-dimensional projection caveat

The circular formulas below use reduced coordinates; stability in the full history space remains a separate proof obligation.

##### Two-Body Closure Packet (Theorem Target)

The practical standard is replayability. A binary branch is not accepted because the picture is circular, compact, or suggestive. It is accepted only when the same finite record supplies the motion, active roots, excluded roots, return map, energy record, and residuals needed to reproduce the branch under the delayed law.

A nontrivial electrino:positrino binary is accepted only through a replayable finite-$\eta$ record, not by the circular ansatz alone. For a fixed signed causal-root ledger $b$, the binary closure record is

$$
\mathfrak{C}_{2\mathrm{B}}^{(\eta)}
=
\left(
b,\mathbf{X}_b,P_b,R_b,s_b,\mathfrak{B}_b,\mathcal{P}_b,\mathcal{E}_b
\right),
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4d6d25495c77af1e)

where $\mathbf X_b(T)$ is the two-body history, $P_b$ is its return period, $R_b$ and $s_b$ are the circular benchmark radius and speed when that reduction is valid, $\mathfrak{B}_b$ is the branch chart of active and excluded roots, $\mathcal{P}_b$ is the history-space return map, and $\mathcal{E}_b$ is the constructive energy record of [Delay-Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md). These residuals define a numerical diagnostic record. Mathematical certification additionally requires an existence enclosure and verified bounds for the actual retained evolution.

This chapter owns the normative two-body residual tuple:
$$
\mathsf{Res}_{2\mathrm{B}}^{(\eta)}
=
\left(
\mathcal{R}_{\mathrm{EOM}}^{2\mathrm{B}},
\mathcal{R}_{\mathrm{per}}^{2\mathrm{B}},
\mathcal{R}_{\mathrm{bal}}^{2\mathrm{B}},
\nu_J^{2\mathrm{B}},
\nu_{\mathrm{rec}}^{2\mathrm{B}},
\Delta_{\mathrm{gap}}^{2\mathrm{B}},
\lambda_{\mathrm{sec}}^{2\mathrm{B}},
\epsilon_E^{(\eta)},
\Delta_{\mathrm{E,cross}}^{(\eta)},
\mathcal{R}_{\omega}^{2\mathrm{B}}
\right).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1c4ed318198bb04c)

Simulation recipes consume this tuple by reference; they must not define shorter or reordered variants.

The equation-of-motion residual is

$$
\mathcal{R}_{\mathrm{EOM}}^{2\mathrm{B}}(b,\eta)
=
\frac{1}{P_b}
\int_0^{P_b}
\frac{
\left\|
\frac{d^2\mathbf X_b}{dT^2}(T)
-
\mathcal A_{\eta,b}[\mathbf X_{b,T}]
\right\|
}{
1+\left\|\mathcal A_{\eta,b}[\mathbf X_{b,T}]\right\|
}
\,dT,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-31d98afbd185e844)

Here $\mathcal A_{\eta,b}$ is the same total regularized acceleration used in the EOM, with no separately invented boundary acceleration. All residuals in this tuple use Layer-I nondimensional variables: positions in $R_*$, times in $T_*=R_*/c_f$, velocities in $c_f$, and accelerations in $c_f^2/R_*$. Thus the constants $1$ in the denominators are dimensionless. History norms use these scaled components and a declared norm. The period residual is

$$
\mathcal{R}_{\mathrm{per}}^{2\mathrm{B}}(b,\eta)
=
\frac{
\left\|\mathbf{X}_{b,P_b}-\mathbf{X}_{b,0}\right\|_{\mathcal{H}}
}{
\left\|\mathbf{X}_{b,0}\right\|_{\mathcal{H}}+\epsilon_{\mathcal{H}}
},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-28b8761149423402)

with $\mathcal{H}$ the declared history norm and $\epsilon_{\mathcal{H}} > 0$ a fixed normalization floor.

The record must also report the signed-degree data
$$
\deg_s^{2\mathrm{B}}(b)
=
\sum_{\rho\in b_s}
\operatorname{sign}J_\rho,
\qquad
\deg_p^{2\mathrm{B}}(b)
=
\sum_{\rho\in b_p}
\operatorname{sign}J_\rho,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c8a829ee02417622)

Here $b_s$ and $b_p$ enumerate distinct retained roots. Signed degrees remain constant only when no root crosses a retained boundary and no singular endpoint event occurs. A generic interior fold with a nonzero unfolding derivative has $\Delta N=\pm2$ and $\Delta D=0$; memory-boundary entry/exit and the coincident self endpoint require separate accounts.

The branch-chart admissibility certificate is

$$
\nu_J^{2\mathrm{B}}(b,\eta)
=
\inf_{\rho\in b,\ 0\leq T\leq P_b}
|J_\rho(T)|
>0,
\qquad
\Delta_{\mathrm{gap}}^{2\mathrm{B}}(b,\eta)
=
\inf_{\rho\in b^{\mathrm{off}},\ 0\leq T\leq P_b}
|g_\rho(T)|
>0.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-877ef7a82a571b89)

Here $J_\rho$ is an active-root Jacobian. The inactive labels must describe a finite covering of the entire complementary delay domain, not a selection of test points: $|g_\rho|$ denotes a certified lower bound on each excluded interval after the active-root neighborhoods and declared endpoint exclusions are removed. Without that covering, undeclared roots remain possible. A vanishing floor invalidates the smooth fixed-ledger certificate and requires an event treatment; it is not itself a proof that no continued branch exists.

The same active records must also certify a nonvanishing lower acceleration-weight margin
$$
\nu_{\mathrm{rec}}^{2\mathrm{B}}(b,\eta)
=
\inf_{\rho\in b,\ 0\leq T\leq P_b}
W_{\rho}^{\mathrm{acc}}(T)
>0.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a003897847428110)

Together with $\nu_J^{2\mathrm{B}}>0$, this keeps the canonical transmitter-side acceleration weight inside a finite positive interval on the retained branch chart.

For a circular benchmark the radial and tangential balance residual is

$$
\mathcal R_{\mathrm{bal}}^{2\mathrm B}
=\frac1{P_b}\int_0^{P_b}
\left[
\frac{|A_{\eta,b}^{\mathrm{rad}}(T)-s_b^2/R_b|}
{1+s_b^2/R_b+|A_{\eta,b}^{\mathrm{rad}}(T)|}
+
\frac{|A_{\eta,b}^{\mathrm{tan}}(T)|}
{1+|A_{\eta,b}^{\mathrm{tan}}(T)|}
\right]dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2907bc9136459a5f)

The radial and tangential quantities are per-member components of the same total EOM acceleration; evaluate both members, using their maximum residual if symmetry is not separately verified. Taking absolute values before averaging prevents phase cancellation from hiding a pointwise defect. The wake-boundary energy account is checked separately. Any genuine boundary interaction affecting acceleration belongs in $\mathcal A_{\eta,b}$ itself, with its source and corresponding energy transfer identified once.

The stability certificate is a secular Floquet margin in history space,

$$
\lambda_{\mathrm{sec}}^{2\mathrm{B}}(b,\eta)
=
1-\rho\!\left(
D\mathcal{P}_b[\mathbf{X}_b]\big|_{E_\perp}
\right)
>0,
$$

[View →](../../../../../equation-mapping.html#corpus-equation-747f7330dc2f2b26)

Here $E_\perp$ removes only proved neutral symmetry directions of the actual periodic solution. A matrix evaluated at an approximate orbit gives a numerical spectral diagnostic; it is not a Floquet certificate until existence and approximation-error bounds are established. The full history-space operator, not merely a finite projection, must support the stated bound.

For an isolated circle, time translation and Euclidean isometries generate possible neutral directions, with linear dependencies removed before quotienting. A phase shift may overlap an in-plane rotation. Period rescaling is not an additional symmetry: changing the angular rate changes causal delays at fixed $c_f$. An auxiliary period variable in a periodic-boundary calculation must not be discarded as a physical neutral mode. In an enclosing assembly, relative phases and frame moduli remain physical unless the full dynamics prove them neutral.

The energy record is

$$
\mathcal{E}_b
=
\left(
\epsilon_E^{(\eta)}(W_b;\mathfrak{B}_b),
\Delta_{\mathrm{E,cross}}^{(\eta)}(W_b;\mathfrak{B}_b),
U_{b,\mathrm{work}}^{(\eta)}(T),
U_{\min,b}^{(\eta)}
\right),
$$

[View →](../../../../../equation-mapping.html#corpus-equation-175a787e6ac22ab7)

and must satisfy

$$
\epsilon_E^{(\eta)}(W_b;\mathfrak{B}_b)\leq \epsilon_E^\star,
\qquad
\Delta_{\mathrm{E,cross}}^{(\eta)}(W_b;\mathfrak{B}_b)
\leq \epsilon_{\mathrm{cross}}^\star,
\qquad
E_{\mathrm{wake},b}^{(\eta)}(T)\geq U_{\min,b}^{(\eta)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5ae980f445ac0e3f)

on the same window, branch chart, and regulator used for the motion residuals. The work reconstruction is
$$
U_{b,\mathrm{work}}^{(\eta)}(T)
=
U_b(T_\ast)
-
\int_{T_\ast}^{T}
\sum_i
\mu_{\text{arch}}\,
\mathbf A_{i,b}^{(\eta)}(T')
\cdot
\mathbf V_i(T')\,dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c539e6904ab9c89b)

for the quadratic proxy, with $\mu_K(\|\mathbf V_i\|)$ replacing $\mu_{\text{arch}}$ when the primitive kinetic scalar is used. The lower-bound entry applies to the constructed action-level wake charge when that route is available, or to the compatible work reconstruction when that is the declared route. This is the handoff point to the constructive delay-energy chapter: ordinary Noether language is not sufficient until $E_{\mathrm{wake},b}^{(\eta)}$ or its compatible work-integral reconstruction has been constructed for the chosen chart.

Finally, the characteristic frequency is extracted from the return period,

$$
\omega_b=\frac{2\pi}{P_b},
\qquad
\mathcal{R}_{\omega}^{2\mathrm{B}}
=
\frac{\left|2\pi/P_b-s_b/R_b\right|}
{|2\pi/P_b|+|s_b/R_b|+\epsilon_{\omega}},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c7fd891b38fac32d)

when the circular reduction is claimed. For a noncircular branch, $\omega_b=2\pi/P_b$ remains the fundamental return frequency, but the $s_b/R_b$ comparison is inadmissible unless an effective radius and speed have been independently defined. A breather or spiral candidate must instead report its harmonic-extraction rule on the retained history record and compare the extracted fundamental or locked harmonic to $2\pi/P_b$.

The numerical acceptance target is:

> A finite-$\eta$ record with small EOM, period, balance, and frequency residuals, complete root coverage, positive smooth-chart floors, a numerical transverse spectral margin, and an independently checked energy account is a candidate for validation. To certify a nearby periodic binary, additionally prove an a posteriori existence result on the declared history space, with nonlinear error bounds and a validated return operator at that orbit. Local attraction then requires the verified transverse spectral bound or another applicable stability theorem. Small residuals alone do not supply these conclusions.

No such existence-and-stability certificate is supplied here. A return map whose derivative is small at one approximate state need not have a fixed point. A suitable route is an enclosure on which a return or periodic-boundary operator satisfies a proved fixed-point theorem, with complete root exclusion and bounded nonlinear errors. The zero-width limit, basin measure, and universal clock/matter interpretation remain separate obligations.

### State Space and Well-Posedness of the Two-Body Delay System

#### Introduction and Scope

In first-order variables $\mathbf Z=(\mathbf X,\mathbf V)$, the Master Equation is a state-dependent delay differential equation: its delayed arguments are selected by the evolving positions, while its highest derivative appears only at the current reception time. It is therefore not a neutral delay equation in this representation. A neutral classification would require delayed occurrences of the highest derivative, which the canonical acceleration law does not contain.

Unlike an ordinary differential equation, whose state is a point in $\mathbb R^{6N}$, this system requires a segment of past positions and velocities. The classification matters because existence and uniqueness must be established on a history space, and because a smooth finite-width wake model and the root-resolved Master Equation have different regularity burdens.

---

#### Functional Phase Space

Defining the evolution at time $T$ requires the trajectory over an interval $[T-\Delta_{\max},T]$, where $\Delta_{\max}$ is the maximum causal lookback time retained by the model.

##### Definition 1 (History Space)

Let $h>0$ be the declared finite history horizon. For the first-order state $\mathbf Z=(\mathbf X,\mathbf V)$, the base history space is
$$
\mathcal H_0=C\left([-h,0];(\mathbb R^3)^N\times(\mathbb R^3)^N\right).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-eb7232637fc1adee)

For a trajectory $\mathbf Z:[-h,\infty)\to(\mathbb R^3)^N\times(\mathbb R^3)^N$, its history at time $T$ is
$$
\mathbf Z_T(\theta)=\mathbf Z(T+\theta),\qquad \theta\in[-h,0].
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f157ade25feabdc3)

The norm is the uniform norm on both components. Histories representing differentiable trajectories also satisfy the compatibility condition $d\mathbf X/dT=\mathbf V$ on smooth arcs. The finite-width integral below is naturally defined on $\mathcal H_0$; extracting and differentiating individual causal roots generally requires a smoother history chart.

Finite impulses require a different limiting class. Bounded velocity and a uniform bound on $\int\|\mathbf A\|\,dT$ support bounded variation of velocity, not a uniform bound on its derivative. A candidate finite-window space for event limits is
$$
\mathcal H_*
=\left\{(X,V):X\in W^{1,\infty}([-h,0];(\mathbb R^3)^N),
\ V\in BV([-h,0];(\mathbb R^3)^N),\quad \dot X=V\ \text{a.e.}\right\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-baba0dacd7bb9adf)

Here $BV$ means finite total variation; its velocity derivative may be a finite measure with atoms representing impulses. For an integrable ordinary acceleration, velocity is absolutely continuous, a narrower class. For example, $A(T)=T^{-1/2}$ gives $V(T)=2\sqrt T$, which has finite impulse but is not Lipschitz at zero. A candidate zero-width limit statement must name its topology, such as uniform position convergence, $L^1$ velocity convergence, and weak convergence of acceleration measures under uniform variation bounds. It must also specify one-sided velocity evaluations at event times. These are a proposed solution framework, not a proved limit of the present kernel.

Below, $\mathcal H$ denotes the stated chart. The fixed-width local theorem uses continuous histories $\mathcal H_0$. Differentiating simple causal roots uses a compatible $C^1$ chart and roots strictly inside the retained interval. Event limits use the declared weaker class and event prescription; convergence in $W^{1,\infty}$ for the velocity is not inferred from finite impulse.

---

#### The Regularized Interaction Functional

The causal-root map and the finite-width integral must be distinguished. Root differentiability is needed for the former, while the latter can be evaluated without extracting individual roots.

##### Definition 2 (Causal Constraint Functional)
For receiver $i$ at reception time $T_r$ and transmitter $j$, let $\phi=(\phi_X,\phi_V)$ be a sufficiently smooth history. A **causal root** is a value $\Delta>0$ satisfying
$$
g_{ij}(\Delta,\phi)\equiv\|\phi_{X,i}(0)-\phi_{X,j}(-\Delta)\|-c_f\Delta=0.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-14f4055b5329f20d)

##### Lemma 1 (Regularity of the Delay Map)
*Statement.* On a compatible $C^1$ history chart, a simple root with $0<\Delta^*<h$ and positive separation has a unique continuously differentiable local continuation inside the retained interval. The interior margin matters: a root at $h$ can leave the history domain under arbitrarily small perturbations.

*Proof.*
Define
$$
g_{ij}(\Delta,\phi)=\|\phi_{X,i}(0)-\phi_{X,j}(-\Delta)\|-c_f\Delta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8d9a7e52353d7a9d)

Because the position history is $C^1$, the evaluation maps are continuously differentiable. At a root $(\Delta^*,\phi)$,
$$
\partial_\Delta g_{ij}
=\hat{\mathbf r}_{ij}\!\cdot\!\phi_{V,j}(-\Delta^*)-c_f,
\quad
\hat{\mathbf r}_{ij}
\equiv
\frac{\phi_{X,i}(0)-\phi_{X,j}(-\Delta^*)}{\|\phi_{X,i}(0)-\phi_{X,j}(-\Delta^*)\|}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9dad0a59feb16019)

Equivalently, $\partial_\Delta g_{ij}=-D_{t,ij}$. The simple-root condition is therefore the transmitter-side transversality condition $D_{t,ij}\ne0$. The implicit-function theorem then supplies the local branch continuation. $\square$

##### Definition 3 (Regularized Acceleration Functional)
Surface smoothing alone does not regularize self coincidence. At $j=i,\theta=0$ the separation vanishes, and near that endpoint the inverse-square amplitude can be nonintegrable even for a smooth $\delta_\eta$. For the following auxiliary local theorem, declare fixed $C^1$ support masks $\chi_{ij}(\theta)\in[0,1]$. Their support must have a positive separation floor throughout the history neighborhood. In particular, self support excludes a whole interval next to zero delay; other near-coincidences are likewise outside the admitted support. Define the integrand as zero off that support. The restricted functional is
$$
\mathcal A_i^{(\eta)}(\phi)
=\sum_j\kappa\sigma_{ij}|q_iq_j|\int_{-h}^{0}
\chi_{ij}(\theta)
\frac{\phi_{X,i}(0)-\phi_{X,j}(\theta)}
{\|\phi_{X,i}(0)-\phi_{X,j}(\theta)\|^3}
 c_f\delta_\eta\!\left(\|\phi_{X,i}(0)-\phi_{X,j}(\theta)\|+c_f\theta\right)d\theta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e3a7f07a7a30e112)

For an isolated simple root on which $\chi_{ij}=1$, zero-width delta collapse gives the canonical $c_f/|D_{t,ij}|$ weight. A sufficient condition for term-by-term recovery of the complete Master Equation acceleration is that the mask equals one at every contributing root and the omitted history contains no contributing roots. Under those conditions the mask is exact localization: removing a root-free near-zero interval does not remove a physical hit. A mask that attenuates an actual root changes that contribution. At positive $\eta$, root-free regions can still contribute to the integral, so recovering an unmasked finite-width calculation requires their contributions or explicit error bounds, including any omitted past tail. With fixed $\eta>0$, bounded $C^1$ masks and mollifier, and the stated support separation floor, the restricted integral is locally Lipschitz on $\mathcal H_0$ without extracting roots.

The following theorem proves local well-posedness of this auxiliary functional, not removal of its masks, finite memory, or finite width. A Master Equation recovery argument must establish the complete root sum and control the omitted contributions; matching the weight at one retained root is insufficient. Each simple root carries $W_{ij}^{\mathrm{acc}}=c_f/\lvert D_{t,ij}\rvert$. The same record carries $D_{r,ij}/D_{t,ij}$ for signed root playback, but that ratio does not multiply the instantaneous acceleration. No choice of mask supplies a self-coincidence continuation.

Passing from this continuous finite-width model to an event history requires uniform total-variation bounds, a convergent acceleration measure, and explicit root evaluation at event times. Finite impulse alone does not establish that limit or uniqueness in $\mathcal H_*$.

---

#### Local Well-Posedness

##### Proposition 1 (Local Well-Posedness of the Finite-Width, Finite-Window Model)
**Assumptions:**
1. $\eta>0$; the mollifier and the fixed support masks are $C^1$ with bounded values and derivatives.
2. Initial history $\phi^0 \in \mathcal{H}_0$ is admissible: there exists $d_{\min}>0$ such that all interaction channels used by Definition 3 satisfy
   $$
   \|\phi_{X,i}(0)-\phi_{X,j}(\theta)\|\ge d_{\min},\qquad \theta\in\operatorname{supp}\chi_{ij}
   $$

   [View →](../../../../../equation-mapping.html#corpus-equation-9996ca4c48763e5f)

   on a neighborhood of $\phi^0$.
3. Couplings and polarity magnitudes are finite.
4. The finite interval $[-h,0]$ is the model's declared memory window; an unbounded-memory claim requires a separate limit.

**Statement:** Let $\mathbf Z=(\mathbf X,\mathbf V)$ and write the system in first-order form
$$
\frac{d\mathbf Z}{dT}=\mathcal{G}(\mathbf Z_T),\qquad
\mathbf Z_{T_{\mathrm{init}}}=\phi^0.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b2a556fd2efbe164)

Then there exists $\Delta T>0$ and a unique local solution on $[T_{\mathrm{init}}-h,T_{\mathrm{init}}+\Delta T)$. Equivalently, there is a unique maximal solution interval
$$
[T_{\mathrm{init}}-h,T_{\max}),\qquad T_{\max}>T_{\mathrm{init}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-31fdd6129fc2f986)

*Proof.*
Define
$$
\mathcal{G}(\phi)=\left(\phi_V(0),\mathcal A^{(\eta)}(\phi)\right).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-42e5134853c2c76e)

Here $\mathcal A^{(\eta)}$ collects the components from Definition 3.

1. By Assumption 2, every denominator in the interaction kernel is bounded away from zero on the admissible neighborhood; therefore the map
   $$
   (\mathbf{u},\mathbf{w})\mapsto \frac{\mathbf{u}-\mathbf{w}}{\|\mathbf{u}-\mathbf{w}\|^3}
   $$

   [View →](../../../../../equation-mapping.html#corpus-equation-86f76f80fa7dd382)

   is $C^1$ there with bounded derivative.
2. By Assumption 1, composition with $\delta_\eta$ preserves continuous differentiability and bounded derivatives on that neighborhood.
3. Finite summation and integration over $[-h,0]$ preserve local Lipschitz continuity; hence $\mathcal{G}$ is locally Lipschitz on an open subset of $\mathcal{H}_0$ containing $\phi^0$.
4. The standard local existence and uniqueness result for a locally Lipschitz finite-delay functional differential equation then gives the claimed local solution and maximal continuation; the solution-manifold framework of [Walther (2003)](https://doi.org/10.1016/j.jde.2003.07.001) supplies a stronger smooth setting when compatibility and differentiability of the history functional are required.

This proves the proposition only for the auxiliary finite-width, finite-window model with the declared support exclusions. It does not prove well-posedness of the Master Equation. $\square$

> Claim grade: derived, conditional on the stated finite-width, finite-window, smoothness, and separation-floor assumptions. Falsifier: exhibit two solutions from the same admissible history, or show that $\mathcal G$ is not locally Lipschitz on the stated neighborhood.

---

#### Continuation Boundaries

Local existence does not by itself imply global existence. For the finite-width model, continuation is available while the history remains bounded and stays inside an admissible neighborhood with a positive separation floor. For the root-resolved Master Equation, additional boundaries include loss of transversality, root accumulation, and unbounded active-root count.

These are possible continuation failures, not an exhaustive theorem for the Master Equation:

1. **Collision support:** the separation floor tends to zero on a retained channel.
2. **Unbounded state:** position or speed leaves every bounded admissible set on a finite interval.
3. **Causal-root fold:** $D_{t,ij}\to0$ for a root-resolved contribution. This is not a singularity of the fixed-$\eta$ integral itself, but it obstructs the simple-root reduction and may produce a singular zero-width limit.
4. **Root accumulation or memory escape:** the active branch count becomes uncontrolled, or relevant wake support leaves the declared finite history window.

> Claim grade: inferred for this list as the boundary atlas of the binary Master Equation. Falsifier: a certified solution of the Master Equation fails at finite time while all four controls remain uniformly bounded away from their stated boundaries.

---

### Symmetry, Conservation, and Lyapunov Functionals

#### Introduction

Noether's theorem links continuous symmetries of an action to conservation laws. In this delayed setting, the acceleration at absolute time $T$ depends on the phase-space trajectory over the interval $[T-h,T]$, so any action-derived charge is generally a history functional rather than an instantaneous particle sum.

For an action-derived, symmetry-preserving delayed model, symmetries of the substrate (Euclidean void + absolute time) imply conservation laws, but the conserved quantities are no longer simple functions of the instantaneous state $(\mathbf X, \mathbf V)$. Instead, they are **functionals on the history space** $\mathcal{H}$. For a working regularized kernel not yet derived from an action, the same expressions function as validation diagnostics rather than established Noether charges.

This section proves the Euclidean and time-translation invariance of the equation, then states conditional conservation targets. It does not derive the missing action-compatible wake charges.

---

#### The Global Symmetry Group

Consider the regularized two-body system in the Euclidean void $\mathbb{R}^3$ with metric $\delta_{ij}$ and absolute time $T$.

In this symmetry proof, bare $T$ is intentionally the generic absolute-time parameter transformed by time translation. When one delayed term is read as a causal hit, that evaluation event has reception time $T_r$ and the retained earlier root has emission time $T_t$.

##### Definition (The Fundamental Symmetry Group)
The background substrate and the master equation interaction kernel
$$
\mathbf A_{ij}(T) \propto
\frac{W_{ij}^{\mathrm{acc}}(T;T_t)}
{\|\mathbf X_i(T) - \mathbf X_j(T_t)\|^3}
\left(\mathbf X_i(T) - \mathbf X_j(T_t)\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2fc690245b5bb8d4)

(regularized by $\eta$) respect the group:
$$
G_{\text{fund}} = E(3) \times \mathbb{R}_{\text{time}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-583b437b0adbc430)

where $E(3) = \mathbb{R}^3 \rtimes O(3)$ is the Euclidean group of spatial translations and rotations, and $\mathbb{R}_{\text{time}}$ denotes time translation.

##### Theorem (Invariance of the Equations of Motion)
Let $\mathbf X(T)$ be a solution to the master equation.
1. **Time Translation:** For any $\Delta T \in \mathbb{R}$, $\mathbf Y(T) = \mathbf X(T + \Delta T)$ is also a solution.
2. **Spatial Isometry:** For any $R \in O(3)$ and $\mathbf b \in \mathbb{R}^3$, $\mathbf Y(T) = R\mathbf X(T) + \mathbf b$ is also a solution.

*Proof.*
For time translation, set $\mathbf Y_i(T)=\mathbf X_i(T+\Delta T)$. If $T_t\in\mathcal{C}_{ij}^X(T+\Delta T)$ for the original solution, then $T_t-\Delta T\in\mathcal{C}_{ij}^Y(T)$ because
$$
\|\mathbf Y_i(T)-\mathbf Y_j(T_t-\Delta T)\|
=\|\mathbf X_i(T+\Delta T)-\mathbf X_j(T_t)\|
=c_f[(T+\Delta T)-T_t]
=c_f[T-(T_t-\Delta T)]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c58e41463f3593a5)

Hence the same branch contributions appear with shifted times, and $\frac{d^2\mathbf Y_i}{dT^2}(T)=\frac{d^2\mathbf X_i}{dT^2}(T+\Delta T)$ satisfies the same acceleration law.

For spatial isometries, set $\mathbf Y_i(T)=R\mathbf X_i(T)+\mathbf b$, $R\in O(3)$. Distances are preserved:
$$
\|\mathbf Y_i(T)-\mathbf Y_j(T_t)\|
=\|R(\mathbf X_i(T)-\mathbf X_j(T_t))\|
=\|\mathbf X_i(T)-\mathbf X_j(T_t)\|
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ca2338bae35b3213)

so causal-root times are unchanged. Unit directions transform covariantly: $\hat{\mathbf{r}}_{ij}^Y=R\hat{\mathbf{r}}_{ij}^X$. The dot products defining $D_t$, $D_r$, and $W^{\mathrm{acc}}$ are preserved by the same spatial isometry. Therefore each acceleration term transforms as $\mathbf A_{ij}^Y=R\mathbf A_{ij}^X$, and
$$
\frac{d^2\mathbf Y_i}{dT^2}(T)=R\frac{d^2\mathbf X_i}{dT^2}(T)
=\sum_j\sum_{T_t\in\mathcal{C}_{ij}(T)}
\kappa\sigma_{ij}\frac{|q_iq_j|\,W_{ij}^{\mathrm{acc}}(T;T_t)}
{r_{ij}^2}\,\hat{\mathbf{r}}_{ij}^Y
$$

[View →](../../../../../equation-mapping.html#corpus-equation-56c453325c784131)

Thus $\mathbf Y$ solves the same equations. $\square$

**Implication:** In an action-derived regularization, these symmetries correspond to exact history-space integrals of motion. Because the interaction is nonlocal in time, those integrals must include wake-history boundary terms rather than only instantaneous mechanical coordinates.

---

#### Conservation of Generalized Momentum

As a standard instantaneous-interaction comparison, equal bookkeeping weights would give $\mu_{\text{arch}}\mathbf A_{12}(T)=-\mu_{\text{arch}}\mathbf A_{21}(T)$. The delayed system does not generally satisfy that equal-time relation: $\mathbf A_{12}(T)$ samples architrino 2 at $T-\Delta_1$, while $\mathbf A_{21}(T)$ samples architrino 1 at $T-\Delta_2$. This comparison does not introduce force as a substrate quantity; the Master Equation remains acceleration-first.

##### Definition (Mechanical Momentum)
The instantaneous mechanical momentum is:
$$
\mathbf{P}_{\text{mech}}(T) = \sum_{i} \mu_{\text{arch}} \mathbf V_i(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-80d5ba33852e8a56)

This is the mechanical momentum of the optional quadratic kinetic proxy. On a general primitive kinetic-scalar chart, each $\mu_{\text{arch}}\mathbf V_i$ is replaced by the declared conjugate momentum $\mathbf p_i=P(\|\mathbf V_i\|)\hat{\mathbf V}_i$, with $P'(s)=K'(s)/s$ as specified in [Energy](../../../../markdown/aaa/dynamics/energy.md#kinetic-energy-and-momentum-of-a-single-architrino). Neither construction assigns primitive mass to an architrino.

Because of the delay, $\frac{d}{dT}\mathbf{P}_{\text{mech}} \neq 0$ generally.

##### Conservation Target (Total Momentum Functional)
For an action-derived delayed model with translation symmetry, there exists a functional $\mathbf{P}_{\text{wake}}[\mathbf X_T]$ representing the momentum flux encoded in the active causal wake surfaces such that the total momentum:
$$
\mathbf{P}_{\text{tot}} = \mathbf{P}_{\text{mech}}(T) + \mathbf{P}_{\text{wake}}[\mathbf X_T]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2d7f5b32fa849f58)

is conserved. For working regularized models, this same expression is a validation diagnostic unless the chosen regularization preserves the translation symmetry of the underlying action.

**Explicit Form (Weak Coupling Limit):** For $\eta \to 0$, the wake momentum can be approximated by integrating the acceleration impulse over the delay time:
$$
\mathbf{P}_{\text{wake}} \approx \sum_{i \neq j} \int_{T - \Delta_{ij}(T)}^{T} \mu_{\text{arch}}\mathbf A_{ij}^{\text{emit}}(T') \, dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-09d0270897868038)

*Physical interpretation:* The "missing" momentum is accounted for by the causal wake surfaces currently traversing the space between transmitters and receivers in an action-derived model; otherwise this balance is the momentum diagnostic to verify.

> Claim grade: guessed for the displayed weak-coupling wake-momentum formula. Falsifier: derive the translation charge from an action that reproduces the canonical Master Equation and obtain a different leading history term, sign, or integration interval.

**Center-of-response target.** The equal-coefficient mechanical midpoint is $\mathbf C_{\mathrm{mech}}=(\mathbf X_1+\mathbf X_2)/2$; it is not a primitive center of mass. On an exactly symmetric circle $\mathbf X_{1,2}=\mathbf C\pm\boldsymbol\rho$, this midpoint equals $\mathbf C$ identically. Omitting wake momentum cannot make that geometric center oscillate. In a general history, a candidate response center requires its actual assembly weights and wake account as described in [Energy](../../../../markdown/aaa/dynamics/energy.md#energy-conservation-and-exchange). Conservation of total momentum alone does not bound its mechanical part when the wake part can compensate it. No-runaway conclusions require separate bounds or a coercive conserved energy; the physical assembly-mass map remains open.

---

#### Energy and The Lyapunov Functional

A conserved energy can bound speeds only when its kinetic term is coercive and its interaction term has a lower bound.

##### Definition (The History Hamiltonian)
For an action-derived delayed model with time-translation symmetry, the target conserved quantity $\mathcal{H}$ is a history functional. For state-dependent delays, the useful comparison object is a **Lyapunov-Krasovskii-style functional**:
$$
\mathcal{H}(\mathbf X_T) = K(T) + \mathcal{U}_{\text{history}}(\mathbf X_T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b85f9571774650f8)

1. **Kinetic Energy:** $K(T) = \sum \frac{1}{2} \mu_{\text{arch}} \|\mathbf V_i(T)\|^2$.
2. **Potential Functional:** $\mathcal{U}_{\text{history}}$ accumulates the assembly-level work bookkeeping from the delayed acceleration contributions. Unlike an instantaneous potential $V(r)$, this depends on the configuration of all active wake surfaces.

##### Trajectory Identity (Energy Balance)
$$
\frac{dK}{dT} = \sum_{i} \mu_{\text{arch}}\mathbf V_i(T) \cdot \mathbf A_i(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9a8dc6555582a60f)

Define the realized-trajectory **interaction work functional** $\mathcal{W}(T)$ by
$$
\mathcal{W}(T) = -\int_{T_{\mathrm{init}}}^T \sum_i \mu_{\text{arch}}\mathbf V_i(T') \cdot \mathbf A_i(T') \, dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-baaa1f0c2124b785)

This functional is nonlocal in time: it accumulates deferred work along the path-history of wakes and is not an instantaneous potential $U(r)$. Then, by construction along the realized trajectory, $\mathcal{E}_{\text{tot}} = K(T) + \mathcal{W}(T)$ is constant. It is an exact Noether charge only when $\mathcal{W}$ is the boundary term of the same symmetry-preserving delayed action; otherwise it is a diagnostic reconstruction.

That distinction is decisive for the circular tangential channel. A $\mathcal W$ obtained by integrating the same $\mathbf A\cdot\mathbf V$ record cannot test whether the record contains persistent forward tangential acceleration; it assigns the opposite change to $\mathcal W$ by definition. Independent circular energy closure requires the action-derived boundary charge or a separately derived finite-window wake account.

##### Lemma (Conditional Work-Rate Bound)

Assume that the total acceleration of each of $N$ architrinos satisfies $\|\mathbf A_i\|\le A_{\max}(\eta)$ and that every speed satisfies $\|\mathbf V_i\|\le V_{\max}$. Then Cauchy-Schwarz gives

$$
\left|\frac{dK}{dT}\right|
\le \sum_i\mu_{\text{arch}}\|\mathbf V_i\|\,\|\mathbf A_i\|
\le N\mu_{\text{arch}}V_{\max}A_{\max}(\eta).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-02e103cb9089a138)

Spatial confinement alone does not imply the required speed bound.

##### Conditional Target (No-Runaway Criterion)
This criterion is not a completed theorem until the same symmetry-preserving regularized action supplies $\mathcal{W}$ on the retained branch chart and a lower bound is proven for that branch. Under those hypotheses, in an action-derived master-equation branch with fixed $\eta>0$, an isolated binary cannot undergo runaway acceleration ($\|\mathbf V\| \to \infty$) *unless* the action-compatible potential energy functional $\mathcal{W}(T)$ diverges to $-\infty$.

*Proof Logic:* Since $\mathcal{E}_{\text{tot}}$ is constant:
$$
K(T) = \mathcal{E}_{\text{tot}} - \mathcal{W}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bc09cddcdde16f33)

For $K(T)$ to diverge, $\mathcal{W}(T)$ must decrease without bound.
1. **Partner attraction:** $q_1q_2<0$ gives an attractive acceleration channel. An instantaneous inverse-distance potential would be unbounded below at coincidence, but that comparison does not establish an instantaneous potential for the delayed theory.
2. **Self-hit repulsion:** $q_1q_1>0$ gives acceleration away from the earlier emission point. Calling its contribution a positive potential-energy hill requires the still-missing action-derived history functional. A finite emitted-wake budget would bound extractable energy only after that budget and its boundary term have been derived.

**Conclusion:** on an action-compatible branch with a positive quadratic kinetic coefficient and a lower-bounded interaction charge, conserved total energy bounds every speed. For a general kinetic scalar, the same inference requires coercivity: $K(s)\to\infty$ as $s\to\infty$. Without these conditions a failed conservation diagnostic is not an exhaustive explanation of runaway behavior, and bounded energy alone is not a speed bound.

### Summary

The principal partner hit gives a forward tangential acceleration. At $s\approx3.07036$, summing all three partner hits and the positive-delay self-hit at each receiver cancels the tangential acceleration and supplies the inward acceleration of an exact periodic binary. Rotational symmetry sustains this balance for the entire circular history under the unchanged Master Equation. The scan with an inertially extrapolated emission site found no corresponding circular balance for $1<s<20$ under that change of direction.

The exact circle has two growing linear modes. Compatible disturbances can carry the binary away from the orbit while all eight hits persist, so this circle cannot serve as a stable maximum-curvature binary. How a slower pair could reach above-wake-speed motion, and whether a departing pair remains bound, are separate dynamical questions.

### References

- Hans-Otto Walther, “The solution manifold and $C^1$-smoothness for differential equations with state-dependent delay,” *Journal of Differential Equations* 195 (2003): 46–65, [doi:10.1016/j.jde.2003.07.001](https://doi.org/10.1016/j.jde.2003.07.001).
- Emmy Noether, “Invariante Variationsprobleme,” *Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257, [original publication](https://eudml.org/doc/59024).

## Causal Action Functional

This chapter defines a scalar statistic for comparing delayed histories under the [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#the-master-equation-canonical-form). An architrino is a primitive pointlike entity carrying one polarity. Its [causal wake](../../../../markdown/aaa/foundations/architrino.md#the-wake-is-geometry-not-fluid) is the expanding geometric record emitted along its path. A receiver samples earlier emissions where those wakes intersect its current position. The statistic sums the magnitudes of these retained hits after removing their polarity, coupling scale, and acceleration direction.

A scalar comparison can help organize candidate histories, but the full retained record remains essential: different root geometries can produce the same scalar value. The vector acceleration law determines motion; this statistic is not a proved variational action for that law.

### Problem Statement and Goal

A retained branch record identifies continuously tracked causal roots together with the transmitter and receiver histories used to evaluate them. This chapter defines a finite comparison on regular branches, a projected crossing statistic, and a candidate excess saddle height between histories. These objects describe the supplied histories. Their connection to physical stability, transitions, or effective assembly response requires a separate derivation.

The active branch strength is
$$
W_{ij}^{\mathrm{acc}}(T_r;T_t)
=
\frac{c_f}{|D_{t,ij}(T_r;T_t)|},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-590fe06025cd1656)

with
$$
D_{t,ij}
=
c_f-\mathbf V_j(T_t)\cdot\hat{\mathbf r}_{ij}(T_r;T_t),
\qquad
D_{r,ij}
=
c_f-\mathbf V_i(T_r)\cdot\hat{\mathbf r}_{ij}(T_r;T_t).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8a6251085e86126c)

Here $i$ is the receiver, $j$ is the transmitter, $T_r$ is reception time, $T_t<T_r$ is emission time, and $\hat{\mathbf r}_{ij}$ points from the emission position to the reception position. Both $D_t$ and $D_r$ have speed units; $W^{\mathrm{acc}}$ is dimensionless. The transmitter factor measures how emission times bunch near a received root. The signed derivative $dT_t/dT_r=D_r/D_t$ instead describes playback of that root as reception time advances.

On a differentiable history with an interior simple root, $D_t\ne0$ permits local continuation by the implicit-function theorem. Recording $D_r$ supplies the playback derivative; its absence from a numerical record does not invalidate that theorem, but leaves the playback value unverified. Neither the acceleration nor this scalar statistic acquires an extra factor $D_r/D_t$ by default.

### Core Functional Definitions

Fix a finite set of $N$ architrinos, a history horizon $h>0$, and an absolute-time reception window $[T_0,T_1]$, with $T_{\mathrm{win}}=T_1-T_0>0$. Their compatible position and velocity histories cover $[T_0-h,T_1]$. On the regular retained chart $\mathfrak B$, each active root has strict delay $0<T_r-T_t<h$, positive chord length $r_{ij}$, and $D_t\ne0$. Zero-delay self coincidence is excluded. Assume a uniform finite root count, positive separation and transmitter-Jacobian floors, and positive margins from the retained delay endpoints throughout this window.

Choose a fixed comparison length $\epsilon_c\ge0$. The receiver-time average of branch magnitudes is
$$
\bar{\mathcal A}_{\mathrm{rec}}[\mathfrak B]
=
\frac{1}{T_{\mathrm{win}}}
\int_{T_0}^{T_1}
\sum_{i,j}
\sum_{T_t\in\mathcal C_{ij}(T_r)}
\frac{W_{ij}^{\mathrm{acc}}(T_r;T_t)}
{r_{ij}^2(T_r;T_t)+\epsilon_c^2}
\,dT_r.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1dd1374a989fc66f)

This statistic is sign-blind and coupling-normalized: it suppresses $\kappa$, $|q_iq_j|$, and the polarity sign $\sigma_{ij}=\mathrm{sign}(q_iq_j)$. Each distinct ordered transmitter-to-receiver root is counted once. Opposite directions and polarities add in magnitude. The result has inverse-area units, not units of physical action or energy. It differs from the [candidate causal-delay variational scaffold](../../../../markdown/aaa/dynamics/master-equation.md#candidate-causal-delay-fokker-type-interaction-term), whose variation still has to reproduce the Master Equation.

The regular-domain assumptions make this integral finite. If at most $M$ total roots are retained at any reception time, $r\ge d_{\min}>0$, and $|D_t|\ge d_t>0$, then each summand is at most $c_f/[d_t(d_{\min}^2+\epsilon_c^2)]$ and the average is at most $Mc_f/[d_t(d_{\min}^2+\epsilon_c^2)]$. This is a derived bound for the declared finite chart; it says nothing about an infinite assembly or a chart losing its floors.

A positive $\epsilon_c$ softens only this scalar's distance denominator. It changes the comparison statistic and does not define a physical core or alter the vector EOM. Comparisons hold the member set, length units, reception window, memory horizon, and $\epsilon_c$ fixed. Doubling a record by duplicate entries doubles its sum, while rescaling all lengths and $\epsilon_c$ by a factor $a$ rescales the statistic by $a^{-2}$ when dimensionless root geometry is held fixed. Neither change establishes a physical transition cost.

The normalized directional acceleration kernel is
$$
\frac{W_{ij}^{\mathrm{acc}}}{r_{ij}^2}
\hat{\mathbf r}_{ij}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1c3f87e44bcd0f9a)

and the complete per-hit acceleration is $\kappa\sigma_{ij}|q_iq_j|$ times this vector. The total acceleration sums every retained hit. A candidate action must produce that law through its variation; the displayed acceleration kernel is not thereby an action integrand. An extremum of $\bar{\mathcal A}_{\mathrm{rec}}$ is an optional search criterion, with its variation space and constraints stated, rather than a necessary condition for a physical solution.

The proposed response application is at the effective assembly level. No physical mass belongs to an individual architrino, and this inverse-area scalar supplies no quantitative mass map. An inertial-response, energy-equivalent, or gravitational interpretation requires its own defined assembly probe and derivation; these channels cannot be identified merely because they use the same retained history. [Energy](../../../../markdown/aaa/dynamics/energy.md#kinetic-energy-and-momentum-of-a-single-architrino) explains the distinction between primitive kinetic bookkeeping and candidate assembly mass.

#### Limits at Singular Events

The definition above excludes caustics where $D_t=0$. A finite distance denominator does not regularize that factor. For an ordinary fold crossed transversely in reception time, a branch-pair magnitude proportional to $|T_r-T_*|^{-1/2}$ is locally integrable. A different approach can fail: the local root family $g(x;T)=x^2-T^2$ has roots $\pm|T|$ and pair weight $1/|T|$, whose integral diverges at zero. This is a mathematical counterexample to automatic integrability, not an asserted EOM trajectory.

No finite-width parameter $\eta$ enters the displayed statistic. A singular extension must separately define its mollified functional, coincidence treatment, event convention, and limiting topology, and prove that its regular-root limit agrees with the statistic where that comparison is intended. The existence of such an extension is open here. A calculation at a persistent circular tangency, where $D_t=0$ throughout the window, cannot be reported as a finite value of the present formula.

### Geometric/Topological Framework

The causal root locus is defined by
$$
g_{ij}(T_r,T_t)
=
\|\mathbf X_i(T_r)-\mathbf X_j(T_t)\|-c_f(T_r-T_t)=0.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-40b63d537ff1ba90)

This equation states that a wake emitted at $T_t$ reaches its receiver at $T_r$. On the regular chart, $\partial_{T_t}g_{ij}=D_{t,ij}\ne0$. Smooth histories and strict margins from coincidence and both delay endpoints let that root continue locally. The scalar is evaluated on this root family; it does not reconstruct the family from its value.

A numerical root enclosure must prove existence and uniqueness, not merely contain zero in an interval evaluation of $g$. For example, $g(x)=x-x+1+0.1x$ has exact range $[1,1.2]$ on $[0,2]$, although direct interval arithmetic gives $[-1,3.2]$. Thus a zero-containing interval can coexist with a nonzero derivative and no root. A sign-changing bracket with a derivative of fixed nonzero sign supplies an elementary existence-and-uniqueness certificate. More general enclosures need an equally applicable argument and bounds on input, truncation, and rounding errors. Outward rounding alone covers only rounding error.

Excluded roots also require coverage of the entire remaining delay domain, after the active-root neighborhoods and declared endpoint exclusions have been removed. Continuation between overlapping enclosures must match the same root uniquely. Changing an enclosing box is a numerical representation change; it does not itself change the physical root. Conversely, two distinct roots can lie in the same large box.

Interior folds, memory-boundary entry or exit, and the excluded zero-delay self endpoint are distinct events. A generic interior fold requires a nonzero second root derivative and a transverse parameter unfolding; it creates or removes a pair. A memory-boundary crossing can change the retained count while $D_t$ stays nonzero. A change of reduced-angle label can leave the physical count unchanged. The [Binary Dynamics root atlas](../../../../markdown/aaa/dynamics/binary-dynamics.md#root-multiplicity-vs-speed) illustrates all three distinctions.

### Causal Writhe and Topological Use

To define a projected crossing statistic, first supply an oriented three-dimensional realization of the retained causal-locus strands and a regular projection onto an oriented plane. This realization and projection are additional comparison data; they are not determined by the scalar magnitude. Require finitely many transverse double crossings, with a specified over/under strand at each crossing and no projected triple points or tangencies. Fix the causal-admissibility rule that selects which crossings are included before evaluating the sum.

Let $\mathcal E(\mathfrak B)$ be the finite set of individual crossing events, counting each event once even when the same two strands cross repeatedly. Define
$$
Wr_c(\mathfrak B)
=
\sum_{e\in\mathcal E(\mathfrak B)}
\operatorname{sgn}(e)\,\chi_{\mathrm{causal}}(e).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d01dac9d72a83d7d)

Here $\operatorname{sgn}(e)$ is the sign of the determinant of the projected oriented over-strand and under-strand tangents in the declared plane orientation. The indicator $\chi_{\mathrm{causal}}(e)$ is one exactly for events admitted by the declared rule, and zero otherwise. Self-crossings of a strand use its two distinct parameter locations; a coincident parameter paired with itself is not a crossing. Subdividing a strand does not change the event set or count an event twice.

This definition gives a diagram statistic relative to the supplied realization, projection, orientation, and selection rule. It is unchanged under deformations that preserve the selected crossings and their signs. It is not asserted invariant under arbitrary projection changes, crossing births, or changes of framing. If the realization or selection rule is unspecified, $Wr_c$ has no determined value.

The statistic is not automatically the geometric writhe in the framed relation $Lk=\operatorname{Wr}+\operatorname{Tw}$ discussed in [Constructing the Absolute Frame](../../../../markdown/aaa/foundations/constructing-the-absolute-frame.md#parity-convention-and-dynamical-chirality) and [Architrino](../../../../markdown/aaa/foundations/architrino.md#provenance-and-persistence). Linking numbers require their own curve and closure definitions. Any connection to spin, protected chirality, or confinement needs a separate invariance and physical-response derivation; a crossing count supplies neither acceleration strength nor an assembly mass.

### Circular Benchmark (Branch-Count Theorem)

Consider a family of prescribed, non-translating, uniform circular histories. On each member of the family, radius $R>0$ and angular rate $\omega\ne0$ are constant over the entire relevant lookback. Define the positive speed ratio
$$
\beta_f=\frac{|\omega|R}{c_f}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dbf48509e929cd9b)

The family parameter is distinct from absolute reception time. The root count of each uniform circular history is constant in reception time when the retained window is fixed. If every family member has $\beta_f\le\beta_{\max}<\infty$, its full nontrivial self-root count satisfies
$$
N_{\mathrm{self}}(\beta_f)
\le
\frac{2\beta_{\max}}{\pi}+C_{\mathrm{circ}},
\qquad C_{\mathrm{circ}}=2.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a320e7a66f6e837c)

A finite retained horizon can only reduce this full count. The full absolute-sine chart has asymptotic count $N_{\mathrm{self}}(\beta_f)=2\beta_f/\pi+O(1)$. On the positive-sine subchart alone,
$$
N_{\mathrm{self}}^{(+)}(\beta_f)=\frac{\beta_f}{\pi}+O(1).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2376285d1dd4b77c)

To prove these statements, let $\xi=|\omega|(T_r-T_t)/2>0$. The full root equation is $\beta_f|\sin\xi|=\xi$, hence $0<\xi\le\beta_f$. The first sine half-wave contributes at most one positive root; each subsequent half-wave contributes at most two because $\beta_f|\sin\xi|-\xi$ is strictly concave inside it. At most $\lfloor\beta_f/\pi\rfloor+1$ half-waves intersect this interval, giving $N_{\mathrm{self}}\le2\lfloor\beta_f/\pi\rfloor+1\le2\beta_f/\pi+1$ whenever roots exist. The stated constant also covers the empty-root regime.

For the matching asymptotic lower bound, every later complete half-wave whose midpoint lies below $\beta_f$ has negative values at both endpoints and a positive value at its midpoint, so it contributes two roots. Only a bounded number of end half-waves escape this argument. Half of the sine half-waves have positive sine, which gives the one-sign asymptotic above. This sign is the sine-lobe sign of the full half-angle, not the reduced-angle orientation label in the binary atlas.

Higher interior pair births occur at tangencies with $D_t=0$. The principal self onset at $\beta_f=1$ is an excluded coincident endpoint. The principal root's later passage through full delay angle $\pi$ at $\beta_f=\pi/2$ has $J=1$ and changes only its signed representation. The root-count theorem includes distinct geometric roots at tangency, but evaluating the causal-root magnitude there lies outside the regular scalar domain.

On a regular uniform non-translating circular root, $D_r=D_t$ and the playback ratio is one, whereas the acceleration weight is $W^{\mathrm{acc}}=c_f/|D_t|=1/|J|$, with $J=D_t/c_f$. At a tangency the playback quotient is not evaluated as $0/0$; the known circular root family must be treated separately. The detailed geometry is given in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md) and [Binary Dynamics](../../../../markdown/aaa/dynamics/binary-dynamics.md#root-multiplicity-vs-speed).

> Claim grade: derived for the prescribed uniform circular family. A count exceeding $2\beta_f/\pi+2$ or an unbounded discrepancy from $2\beta_f/\pi$ would refute the respective bound or asymptotic statement. This result establishes no dynamical circular solution, action extremum, or stability property.

The uniform-history restriction is essential. For varying angular rate, the delayed angle is $\int_{T_t}^{T_r}\omega(u)du$, not $\omega(T_r)(T_r-T_t)$; varying radius also changes the chord. With $c_f=R=1$ and prescribed $\theta(T)=(\pi/3)T^2$, emission at zero and reception at one have chord one and delay one. The instantaneous uniform-circle substitution instead gives chord $\sqrt3$. Thus a bound on instantaneous speed alone does not supply this proof for nonuniform histories.

### Branch Barrier and Transition Cost

Fix the member set, history horizon, reception window, units, and $\epsilon_c$ used in the scalar comparison. Let $\mathcal D$ be a declared subset of compatible $C^1$ position histories on $[T_0-h,T_1]$ satisfying the regular-domain assumptions above, including complete root identification. Give it the induced $C^1$ topology after fixing length and time units. State any additional physical constraints defining this subset; membership in $\mathcal D$ alone does not mean that a history solves the EOM.

For two histories in $\mathcal D$, let $\Gamma$ range over all continuous paths in this specified space connecting them, with matched roots continued through overlapping charts. The current domain permits no singular or memory-boundary transition; an extension allowing such events needs an explicit new event prescription and a well-defined scalar on it. Define the excess saddle height
$$
B_{\mathrm{rec}}(\lambda_0,\lambda_1)
=
\inf_{\Gamma:\mathfrak B_{\lambda_0}\to\mathfrak B_{\lambda_1}}
\sup_{\lambda\in[\lambda_0,\lambda_1]}
\left[
\bar{\mathcal A}_{\mathrm{rec}}[\mathfrak B_\lambda]
-
\max\!\left(
\bar{\mathcal A}_{\mathrm{rec}}[\mathfrak B_{\lambda_0}],
\bar{\mathcal A}_{\mathrm{rec}}[\mathfrak B_{\lambda_1}]
\right)
\right]_+
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7f3f13319fb1edf1)

where $[x]_+=\max(x,0)$ and the infimum over an empty path class is $+\infty$. That value means the chosen admissible domain has no connecting path; it does not prove a physical impossibility. Continuous monotone reparametrizations covering the same path leave its supremum unchanged. The formula is symmetric in the endpoints when the path class is closed under reversal.

Subtracting the larger endpoint value makes this an excess height, not a directional activation cost. A monotone scalar path from zero to ten has zero excess. One exhibited path gives an upper bound on $B_{\mathrm{rec}}$; a positive lower bound requires an argument covering every admissible connecting path. The height retains inverse-area units and is not a transition energy. An integral cost would additionally require a path measure, such as arclength in a specified metric. Its relation to a physical transition remains an inferred application target, falsified by a transition class that violates the proposed response relation.

### Reduced Branch-Certificate Targets

The full retained record accompanies every scalar value. It contains the histories, uniquely identified roots, excluded-root coverage, interior and Jacobian margins, transmitter/receiver factors, and comparison conventions. A numerical approximation also states its error bounds. Equivalent overlapping enclosures can represent one record; unrelated histories or regulator conventions cannot be silently combined.

Scalar stationarity is an optional search hypothesis. A first-variation claim must specify its admissible variations, and a finite discrete comparison establishes only the values actually compared. The Master Equation does not imply stationarity of this chosen statistic. Vector consistency instead requires the complete signed acceleration residual; a small numerical residual alone does not prove the existence or stability of an exact solution.

Conservation requires an independently constructed motion, wake, and boundary account. For a chosen quadratic kinetic proxy, defining $U(T)=-\int\sum_i\mu_{\mathrm{arch}}\mathbf A_i\cdot\mathbf V_i\,dT$ makes $K+U$ constant along the supplied trajectory by construction. This identity is useful for work bookkeeping, but provides no independent Noether charge. Momentum and angular-momentum reconstructions have the same limitation. A Noether charge requires a compatible variational action and its symmetry and boundary derivation; another constructive wake-balance route must establish its own conservation identity independently. [Energy](../../../../markdown/aaa/dynamics/energy.md#energy-conservation-and-exchange) and [Delay Dynamics Energy](../../../../markdown/aaa/validation/simulations/action-energy/delay-dynamics-energy.md#accepted-construction-routes) explain these separate roles.

### What the Functional Establishes

The regular scalar measures the received branch-magnitude density of the supplied history in fixed comparison conventions. The full record retains root topology, identity, and event information; the scalar value alone does not. The circular theorem bounds a prescribed uniform history's root count, the crossing definition gives a projection-dependent statistic, and the minimax formula defines an excess height on a specified admissible space. None of these constructions derives a variational generator, a physical mass map, or a stability and conservation theorem. Those conclusions require their own dynamical, response, and independent charge derivations.

## Effective Lagrangian

This chapter asks whether the delayed Master Equation of Motion can be recovered from an action principle. An action is a scalar assigned to an entire trial history; a Lagrangian is the quantity integrated to obtain it. In ordinary local mechanics, requiring the action to be stationary under small fixed-endpoint path changes gives the equations of motion. In $\mathbb{A}\mathbb{A}\mathbb{A}$ the target is harder because the functional must retain delayed causal roots, transmitter identities, boundary terms, and transmitter-side acceleration weight. A causal root is an earlier emission event whose expanding wake reaches the receiver at the event being evaluated.

The validity condition is exact: any variational scaffold in this chapter that does not produce transmitter-side acceleration weight is invalid as closure evidence. The required path-history functional must reduce to an acceleration law carrying $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$ on the same retained roots as the Master Equation. Here $c_f$ is the causal-wake propagation speed and $D_t$ measures how the transmitter crosses the causal-root condition. The transmitter-side factor determines the acceleration weight on a simple retained root. The receiver-side factor separately determines root playback; recovering the acceleration law from an action requires the complete variation and its boundary terms.

Variational proof work therefore begins from this canonical receiver-side target. No prior action stationarity, energy balance, or Noether wake-history verdict is inherited unless the same derivation reproduces the receiver-side branch law on the retained record.

The bridge is deliberately conditional. The Master EOM remains the primary dynamics at the substrate level; an action or Lagrangian chart becomes theorem-grade only after its variation, boundary, and conservation residuals close on the retained branch chart. Until then, the effective Lagrangian is a disciplined inference device rather than an independent ontology.

### Ordinary Lagrangian Orientation

In a standard comparison form for ordinary local mechanics, one chooses generalized coordinates $q_{\mathrm{std}}^a(t_{\mathrm{std}})$ and writes a Lagrangian $L_{\mathrm{std}}(q_{\mathrm{std}},dq_{\mathrm{std}}/dt_{\mathrm{std}},t_{\mathrm{std}})$, often in the simple form
$$
L_{\mathrm{std}} = K - V
$$

[View →](../../../../../equation-mapping.html#corpus-equation-87d3a21a45134235)

where $K$ is kinetic energy and $V$ is potential energy. The corresponding action is
$$
S_{\mathrm{std}}[q_{\mathrm{std}}]=\int_{t_{\mathrm{std},a}}^{t_{\mathrm{std},b}}L_{\mathrm{std}}\!\left(q_{\mathrm{std}},\frac{dq_{\mathrm{std}}}{dt_{\mathrm{std}}},t_{\mathrm{std}}\right)\,dt_{\mathrm{std}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-34b0c8d6f27f9862)

and fixed-endpoint stationarity,
$$
\delta S_{\mathrm{std}}=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c6139ede77af1ab2)

gives the Euler-Lagrange equation
$$
\frac{d}{dt_{\mathrm{std}}}\frac{\partial L_{\mathrm{std}}}{\partial (dq_{\mathrm{std}}^a/dt_{\mathrm{std}})}
-
\frac{\partial L_{\mathrm{std}}}{\partial q_{\mathrm{std}}^a}
=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d885015918a12c61)

for each coordinate $q_{\mathrm{std}}^a$. This equation is not a separate force postulate. It is the recovery condition that the chosen scalar $L_{\mathrm{std}}$ must satisfy if the action is to generate the equations of motion.

Operationally, stationarity is tested by nearby trial paths $q_{\mathrm{std},\epsilon}^a(t_{\mathrm{std}})=q_{\mathrm{std}}^a(t_{\mathrm{std}})+\epsilon\xi^a(t_{\mathrm{std}})$ with $\xi^a(t_{\mathrm{std},a})=\xi^a(t_{\mathrm{std},b})=0$. Because $\xi^a$ is otherwise arbitrary, setting the first variation of $S_{\mathrm{std}}$ to zero forces the Euler-Lagrange expression itself to vanish. The action is therefore a history functional with units of energy times time, not an instruction to minimize instantaneous energy.

A minimal recovery check is the one-dimensional harmonic oscillator. In the standard comparison form, for a mass $m$ attached to an ideal spring of stiffness $k$ with displacement $x_{\mathrm{std}}(t_{\mathrm{std}})$,
$$
L_{\mathrm{std}}\!\left(x_{\mathrm{std}},\frac{dx_{\mathrm{std}}}{dt_{\mathrm{std}}}\right)
=
\frac{1}{2}m\left(\frac{dx_{\mathrm{std}}}{dt_{\mathrm{std}}}\right)^2-\frac{1}{2}kx_{\mathrm{std}}^2
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f73274cc845a9a02)

so the Euler-Lagrange equation gives
$$
\frac{d}{dt_{\mathrm{std}}}\left(m\frac{dx_{\mathrm{std}}}{dt_{\mathrm{std}}}\right)-(-kx_{\mathrm{std}})=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-96b5c507dc3ce54f)

or equivalently
$$
m\frac{d^2x_{\mathrm{std}}}{dt_{\mathrm{std}}^2}=-kx_{\mathrm{std}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-dd9f79c7c52bcad6)

which is the same equation obtained from Newton's law and Hooke's law. The value of the example is not that Lagrangian mechanics replaces the tested motion, but that it recovers the same equation from an energy scalar and generalizes cleanly to many coordinates.

The $\mathbb{A}\mathbb{A}\mathbb{A}$ correction to this toy example is more informative than the recovery itself. A real assembly-level spring is a delayed restoring channel, so the first effective model is not exactly $m_{\mathrm{eff}}d^2x_{\mathrm{eff}}/dt_{\mathrm{eff}}^2=-k_{\mathrm{eff}}x_{\mathrm{eff}}$ but

$$
m_{\mathrm{eff}}\frac{d^2x_{\mathrm{eff}}}{dt_{\mathrm{eff}}^2}(t_{\mathrm{eff}})
=
-k_{\mathrm{eff}}\,x_{\mathrm{eff}}(t_{\mathrm{eff}}-\Delta_{\mathrm{eff}})
+\cdots
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1b343e799bfe0b84)

for an effective causal-wake delay $\Delta_{\mathrm{eff}}$ across the assembly. Expanding the delayed displacement gives

$$
\left(
m_{\mathrm{eff}}+\frac{1}{2}k_{\mathrm{eff}}\Delta_{\mathrm{eff}}^2
\right)
\frac{d^2x_{\mathrm{eff}}}{dt_{\mathrm{eff}}^2}
-
k_{\mathrm{eff}}\Delta_{\mathrm{eff}}\frac{dx_{\mathrm{eff}}}{dt_{\mathrm{eff}}}
+
k_{\mathrm{eff}}x_{\mathrm{eff}}
=
O\!\left(k_{\mathrm{eff}}\Delta_{\mathrm{eff}}^3\frac{d^3x_{\mathrm{eff}}}{dt_{\mathrm{eff}}^3}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5ac5ba28c095b6b8)

on a slowly varying branch. The leading correction is sign-definite once the branch delay orientation is fixed. For the causal restoring convention displayed above it is anti-damping: the velocity term feeds the motion rather than opposing it. The mass-like coefficient is also shifted by the delayed response. This toy expansion does not prove the assembly mass map. It shows only that one delayed effective restoring channel produces linked inertia-like and anti-damping coefficients instead of two independent constants.

The two displayed corrections are not independent parameters. They are the first even and odd moments of the same delayed restoring channel:

$$
m_{\mathrm{delay}}
\sim
\frac{1}{2}k_{\mathrm{eff}}\Delta_{\mathrm{eff}}^2,
\qquad
\Gamma_{\mathrm{delay}}
\sim
k_{\mathrm{eff}}\Delta_{\mathrm{eff}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7ee267c26da2a4e8)

where $m_{\mathrm{delay}}$ denotes the mass-like shift and $\Gamma_{\mathrm{delay}}$ denotes the signed anti-damping coefficient for this convention. On a fixed branch, their ratio is a kernel-shape consequence of the same causal-wake delay, not two fitted material constants. This toy calculation is the finite-dimensional seed of the continuum statement below: even-frequency kernel moments feed inertia-like response, while odd-frequency moments feed dissipation or anti-damping channels.

Historically, the route into this form matters. Newtonian force balance can be projected along fixed-endpoint variations as virtual work. For conservative interactions, $\mathbf{F}=-\nabla V$ turns the work term into a variation of potential energy, while the inertial term supplies a variation of kinetic energy plus an endpoint term. When the endpoint variation vanishes, the construction developed by [Hamilton (1834)](https://doi.org/10.1098/rstl.1834.0017) turns that differential relation into stationary action. The useful condition is therefore stationarity, not a literal minimum in every case.

The same idea survives in $\mathbb{A}\mathbb{A}\mathbb{A}$ only after changing the object being varied. The Master EOM is not local in the instantaneous native variables $(\mathbf X_i(T),\mathbf V_i(T))$: receiver acceleration depends on delayed transmitter coordinates, causal-root branches, transmitter-side acceleration weights, and the retained causal-wake history. A local expression $L(\mathbf X,\mathbf V,T)$ therefore cannot be the substrate-level action for the exact law. The appropriate candidate is a multi-time path-history functional whose variation must reproduce the delayed receiver-side branch law.

The operational bridge is:

1. ordinary mechanics uses $L_{\mathrm{std}}(q_{\mathrm{std}},dq_{\mathrm{std}}/dt_{\mathrm{std}},t_{\mathrm{std}})$ and tests $\delta S_{\mathrm{std}}=0$;
2. $\mathbb{A}\mathbb{A}\mathbb{A}$ uses a regularized delayed action $S_\eta[\{\mathbf X_i\}]$ over path history;
3. the action is accepted as a generator only if its variation yields the Master EOM on the retained branch chart;
4. failure is measured by the complete action residual, with the scale-only diagnostic and its window summary defined below; the displayed scale comparison is not itself a complete Euler derivative.

Thus the Lagrangian question in $\mathbb{A}\mathbb{A}\mathbb{A}$ is not whether one can write a familiar-looking $T-V$ expression. The question is whether a delayed action with the same causal-root, transmitter-side factor, transmitter-side acceleration-weight, boundary, and wake-history conventions as the Master EOM has a stationary variation whose residual closes. Only then do Noether-style energy, momentum, and angular-momentum statements become theorem-grade rather than diagnostic.

### Ordinary Hamiltonian Orientation

Hamiltonian mechanics repackages the same standard comparison dynamics into coordinates and canonical momenta. Starting from a local Lagrangian $L_{\mathrm{std}}(q_{\mathrm{std}},dq_{\mathrm{std}}/dt_{\mathrm{std}},t_{\mathrm{std}})$, define the canonical momentum
$$
p_a\equiv\frac{\partial L_{\mathrm{std}}}{\partial (dq_{\mathrm{std}}^a/dt_{\mathrm{std}})}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-08dbb70e53657502)

and, when the velocity-momentum map can be inverted, define the Hamiltonian by the Legendre transform
$$
H_{\mathrm{std}}(q_{\mathrm{std}},p,t_{\mathrm{std}})=p_a\frac{dq_{\mathrm{std}}^a}{dt_{\mathrm{std}}}-L_{\mathrm{std}}\!\left(q_{\mathrm{std}},\frac{dq_{\mathrm{std}}}{dt_{\mathrm{std}}},t_{\mathrm{std}}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-b129e45a1f0edf36)

with the velocities rewritten in terms of $(q_{\mathrm{std}},p,t_{\mathrm{std}})$. Hamilton's equations are
$$
\frac{dq_{\mathrm{std}}^a}{dt_{\mathrm{std}}}=\frac{\partial H_{\mathrm{std}}}{\partial p_a},
\qquad
\frac{dp_a}{dt_{\mathrm{std}}}=-\frac{\partial H_{\mathrm{std}}}{\partial q_{\mathrm{std}}^a}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8dd2f4e54fcdbbd3)

so one second-order equation in $q_{\mathrm{std}}^a$ becomes a first-order flow on phase space $(q_{\mathrm{std}}^a,p_a)$. In simple time-independent mechanical systems $H_{\mathrm{std}}$ is often the total energy $K+V$, but the defining statement is the Legendre transform and the canonical flow, not the energy slogan by itself.

The same equations can also be read from the phase-space action
$$
S_H[q_{\mathrm{std}},p]=\int_{t_{\mathrm{std},a}}^{t_{\mathrm{std},b}}\left(p_a\frac{dq_{\mathrm{std}}^a}{dt_{\mathrm{std}}}-H_{\mathrm{std}}(q_{\mathrm{std}},p,t_{\mathrm{std}})\right)dt_{\mathrm{std}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-eb1d4529cd8f5d09)

when variations in both $q_{\mathrm{std}}^a$ and $p_a$ are admitted and endpoint variations of $q_{\mathrm{std}}^a$ vanish. Variation with respect to $p_a$ gives $dq_{\mathrm{std}}^a/dt_{\mathrm{std}}=\partial H_{\mathrm{std}}/\partial p_a$, while variation with respect to $q_{\mathrm{std}}^a$ gives $dp_a/dt_{\mathrm{std}}=-\partial H_{\mathrm{std}}/\partial q_{\mathrm{std}}^a$. This is the action-level form of the canonical flow, and it is the part that matters when asking whether a reduced $\mathbb{A}\mathbb{A}\mathbb{A}$ chart is genuinely Hamiltonian rather than only an energy-like fit.

The conjugate momenta are more than bookkeeping in ordinary mechanics. When a coordinate is cyclic, the corresponding conjugate momentum is conserved; the same coordinate-momentum pairing later becomes the classical object used in Bohr-Sommerfeld action integrals and in canonical commutation rules. In $\mathbb{A}\mathbb{A}\mathbb{A}$ these are recovery targets for a reduced effective chart, not permission to quantize the substrate variables directly.

This matters for $\mathbb{A}\mathbb{A}\mathbb{A}$ because the exact Master EOM is a delayed path-history law, not an ordinary finite-dimensional phase-space law. The instantaneous pair $(\mathbf X_i(T),\mathbf P_i(T))$ does not contain all active causal-root, boundary, and wake-history data. A Hamiltonian chart is therefore an effective reduction: it is admissible only when a coarse-graining compresses the retained path history into coordinates and momenta while preserving the comparison invariants. The test is not merely that an expression called $H_{\text{eff}}$ can be written, but that the induced return map preserves the relevant measure, symplectic form, or Poisson-bracket structure to the declared tolerance.

Canonical transformations sharpen the same test. In ordinary Hamiltonian mechanics, a change from $(q,p)$ to $(Q,P)$ is not automatically an equivalent mechanics; it is canonical only when the new variables preserve Hamilton's equation form, equivalently the symplectic form or Poisson brackets on the admitted phase-space functions. Generating functions are useful because they construct such transformations and can expose cyclic coordinates, conserved momenta, action-angle variables, or Hamilton-Jacobi constants. In $\mathbb{A}\mathbb{A}\mathbb{A}$ this remains an effective-chart claim: a reduced chart may be transformed for calculation only while the same branch record keeps the canonical-chart, bracket, or symplectic residual controlled. Otherwise the transformation is a coordinate fit that has lost causal-wake history, not a bridge to operator recovery.

For $\mathbb{A}\mathbb{A}\mathbb{A}$, the strongest phase-space use case is therefore not an arbitrary instantaneous snapshot. It is a replayable or phase-locked branch chart: a reduced description in which the retained internal motion returns to a comparable section despite bounded surrounding influences. If a retained assembly is modeled by coarse coordinates $Q^A$ and by phase-bearing sub-assemblies indexed by $\alpha=1,\ldots,N_{\mathrm{ph}}$, the candidate chart has the form
$$
z_{\mathfrak B}=(Q^A,\Pi_A,\theta^\alpha,I_\alpha)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7c787d8a7da2b0a9)

where $\theta^\alpha$ records the sub-assembly phase and $I_\alpha$ is the conjugate action variable for that phase. Each retained phase-locked sub-assembly adds its own phase-action pair. Surrounding influences are admissible only when they are represented as fixed branch data, slow parameters, or additional coordinates over the comparison window; otherwise the chart is a driven open system rather than a closed Hamiltonian phase space.

On a single periodic channel, the action variable is not an arbitrary label once the chart is required to be canonical and the angle is required to advance uniformly. With the local $2\pi$ convention, the reduced action is the closed-cycle integral of the canonical one-form,
$$
I_\alpha
=
\frac{1}{2\pi}
\oint_{\gamma_\alpha}\Pi\,dQ
$$

[View →](../../../../../equation-mapping.html#corpus-equation-23ef1ea9c1ab82a4)

and the frequency readout is
$$
\omega_\alpha
=
\frac{\partial H_{\mathrm{eff}}}{\partial I_\alpha}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9700d8bcef28fc29)

on that reduced chart. The value of this comparison is methodological: a replayable branch can expose frequency and harmonic content before the full path-history solution is written, but only if the same causal-root ledger and retained branch record make the closed-cycle integral and canonical residual stable.

The action variables are local objects unless the phase torus is globally unobstructed. For a three-binary orthogonal-axis three-binary chart, the indexed phase circles need not form a trivial $T^3$ bundle over the retained branch family. Choose any declared ordering $(a,b,c)$ of the persistent binary indices. A retained return cycle of binary $a$ can carry a phase-entry degree pair rather than a single scalar winding. With $\rho_a:S^1_a\to\mathfrak B$ denoting that return cycle,

$$
c_1[\theta^a,\theta^b,\theta^c]
=
\left(
\operatorname{deg}(\theta^b\circ\rho_a),\,
\operatorname{deg}(\theta^c\circ\rho_a)
\right)
=(m,n)
\in\mathbb{Z}^2
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a0bfe0d7c31089ab)

when the relative phase connection closes on the branch. This is the topological content of integer resonance lock: the lock ratios $(m,n)$ in [Three-Binary 4:2:1 Frequency Lock](../../../../markdown/aaa/noether-braid/three-binary-4-2-1-frequency-lock.md) make the phase-entry data integral rather than irrationally drifting. The symbol $c_1$ is retained as the established phase-entry notation, but here it means return-map degree data, not a scalar curvature integral. Resonance-locked branches are a useful restricted domain for testing whether a returned phase torus and causal-root ledger close together; resonance is not established here as necessary for every global Hamiltonian chart. Off-lock, global validity and any monodromy must be tested for the actual branch rather than inferred from phase drift alone.

The proposed global interpretation is that the action variables $I_\alpha$ form sections of a flat action bundle over the retained branch family. This interpretation is not derived by the local action-angle construction. It requires the return holonomy to be trivial on the admitted observables and the phase-return degree pair to close by integer multiples of $2\pi$ on the same causal-root ledger. A Bohr-Sommerfeld-like condition is admissible only after those conditions have been established:

$$
\oint_{\gamma_\alpha}\Pi\,dQ
\in
2\pi\hbar_{\mathrm{eff}}\mathbb{Z}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-23c2058112f4157f)

Outside that locus, global action integrals and any return-map monodromy must be tested on the actual branch. Incommensurate phase motion does not by itself make an action integral multivalued or invalidate a Hamiltonian chart. An invariant integer-action condition still requires its independently established phase transport and holonomy data; a local chart alone does not supply that recovery result.

> Claim grade: guessed for the flat-bundle and trivial-holonomy identification. Falsifier: a branch with the stated integer phase return but nontrivial action-variable holonomy, or a branch with trivial observable holonomy that fails the proposed phase-degree condition, would refute the claimed equivalence. The displayed integral is a recovery condition, not a derived quantization law.

### Regularized Nonlocal Action and Variation

The Master Equation of Motion for architrinos is non-Markovian, driven by intersections between receiver trajectories and past causal wake surfaces. Consequently, any action-level scaffold for this law cannot be a local integral over instantaneous states. It must be a multi-time functional over path history, and its variation residual must be identified before the scaffold is treated as an exact action derivation. If that residual does not vanish or reduce to a declared boundary term, the proposed action does not derive the Master EOM.

For a finite, isolated set of architrinos parameterized by absolute time $T$ in the Euclidean void, consider the $\eta>0$ auxiliary delayed action below. Recovery of the exact causal selector as $\eta\to0^+$ requires coverage of every contributing root and control of omitted history. The admissible causal-root interaction sum excludes the exact zero-delay endpoint; nontrivial self hits have $T-T_t>0$. A fixed cutoff $T-T_t\ge\Delta_{\min}>0$ is auxiliary localization: shrinking $\eta$ does not restore roots below that cutoff. A claim about the Master Equation therefore needs the omitted interval to be root-free or its contributions restored or bounded within the claimed error. A spatial core regulator is a separate auxiliary choice and does not admit the excluded instantaneous endpoint into the Master Equation.

The $\eta\to0^+$ statement is a weak or distributional scaling claim over declared observables unless a stronger topology is explicitly supplied. A finite-regulator trend supports this action scaffold only after the observable map, normalization, admissible test functions, and uniform control needed for the limit are stated. It is not by itself a proof of the exact causal-wake action.

$$
S_\eta[\{\mathbf X_i\}]
=
\int dT \sum_i \frac{1}{2} \mu_{\text{arch}} \|\mathbf V_i(T)\|^2
- \frac{1}{2}\sum_{i,j}^{\mathrm{adm}}\mu_{\text{arch}}\kappa \, \sigma_{ij} |q_i q_j|
\int dT \int_{-\infty}^{T} dT_t\,
\frac{\phi_\eta\!\big(\tilde g_{ij}(T,T_t)\big)}{r_{ij}(T;T_t)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-cefa429262156257)

$$
\tilde g_{ij}(T,T_t)\equiv T-T_t-\frac{r_{ij}(T;T_t)}{c_f},
\qquad
r_{ij}(T;T_t)=\|\mathbf X_i(T)-\mathbf X_j(T_t)\|,
\qquad
\phi_\eta\equiv\delta_\eta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2fdd1b274a404efb)

With $[\tilde g]=T$ and $[\delta(\tilde g)]=T^{-1}$, the coefficient $\mu_{\text{arch}}\kappa$ gives the interaction term the same action dimension as the quadratic bookkeeping term. A factor $\kappa/c_f$ would instead leave the kernel with acceleration dimensions before time integration.

The same universal conversion used in the kinetic row must also multiply the interaction row; dividing by the wake speed does not repair the units.

The displayed action uses the quadratic bookkeeping kinetic Lagrangian $\ell_\mu(s)=\frac12\mu_{\text{arch}}s^2$. It therefore derives only the quadratic conjugate momentum $\mu_{\text{arch}}\mathbf V$ on the charts where the complete delayed variation succeeds. For a general kinetic-energy scalar $K(s)$, [Energy](../../../../markdown/aaa/dynamics/energy.md#kinetic-energy-and-momentum-of-a-single-architrino) owns the work-power compatibility conditions and the reconstruction $\ell_K(s)=sP(s)-K(s)$.

The energy scalar $K$ cannot be substituted directly for the kinetic Lagrangian. A generalized kinetic chart must use the reconstructed $\ell_K$ and then rederive the complete action variation, including the interaction normalization, constraint residual, boundary charge, and momentum and energy functionals. No general conservation claim follows from the quadratic calculation without that revariation.

Here:
- $\mathbf X_i(T)$ is the trajectory of architrino $i$.
- $T$ is the generic dummy variable of the action integral. At a retained causal hit it takes the receiver role $T_r$, while $T_t$ remains the transmitter emission time.
- $\mu_{\text{arch}}$ is the universal kinetic/action bookkeeping coefficient, not a particle-specific inertial mass.
- $r_{ij}(T;T_t)$ is the Euclidean separation between reception and emission events.
- $\delta_\eta$ is a mollified delta function of width $\eta > 0$. It supports Lipschitz control only together with the collision floor, finite-branch, transversality, and integrability assumptions below.
- $\sigma_{ij} = \mathrm{sign}(q_i q_j)$ enforces attraction for opposite polarities and repulsion for like polarities.

#### Regularization and Admissibility Assumptions

The derivation below is valid under:

- **(EL1)** $\mathbf X_i\in C^2([T_a,T_b];\mathbb{R}^3)$ and variations $\boldsymbol{\xi}_i$ are $C^1$ with $\boldsymbol{\xi}_i(T_a)=\boldsymbol{\xi}_i(T_b)=0$.
- **(EL2)** $\phi_\eta$ is a normalized $C^1$ approximate identity: either $\phi_\eta\in C_c^1(\mathbb{R})$, $\phi_\eta\ge0$, $\int\phi_\eta(s)\,ds=1$, or a Gaussian/sufficiently fast-decaying mollifier with an explicit tail bound on the chosen analysis window.
- **(EL3)** Collision and trivial-self exclusion on active support, or on the tail-controlled analysis window for noncompact mollifiers: $r_{ij}(T;T_t)\ge r_{\min}>0$ whenever the retained window admits $\phi_\eta(\tilde g_{ij}(T,T_t))$, and for $i=j$ the retained window also satisfies $T-T_t\ge\Delta_{\min}>0$. A separately declared core-regularized functional may replace these support floors only if its kernel and required derivatives satisfy the bounds used in the variation. Neither choice removes the root-coverage obligation for recovery of the Master Equation.
- **(EL4)** Delay-root transversality on active branches: $\partial_{T_t}\tilde g_{ij}(T,T_t)\neq0$ when $\tilde g_{ij}(T,T_t)=0$.
- **(EL5)** Integrability on the chosen history window, either by finite support or sufficient tail falloff, so differentiation under the time integrals is justified.
- **(EL6)** Delayed branch convention: only $T_t\le T$ contributes (equivalently, the $\Theta(T-T_t)$ branch of the causal selector).

#### Kernel Variation and Branch Reduction

This subsection isolates the exact step at which a variational scaffold can fail. Set $\mathbf X_i^\varepsilon=\mathbf X_i+\varepsilon\boldsymbol{\xi}_i$ and differentiate at $\varepsilon=0$.

Kinetic term:
$$
\delta S_{\eta,\text{kin}}
=
\sum_i\int_{T_a}^{T_b} \mu_{\text{arch}}\mathbf V_i\cdot\frac{d\boldsymbol{\xi}_i}{dT}\,dT
=
-\sum_i\int_{T_a}^{T_b} \mu_{\text{arch}}\mathbf A_i\cdot\boldsymbol{\xi}_i\,dT
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6b659d874841901a)

For the interaction kernel
$$
\mathcal{K}_{ij}(T,T_t)\equiv \frac{\phi_\eta(\tilde g_{ij}(T,T_t))}{r_{ij}(T;T_t)},
\qquad
\hat{\mathbf{r}}_{ij}\equiv\frac{\mathbf X_i(T)-\mathbf X_j(T_t)}{r_{ij}(T;T_t)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f46e64acd074075b)

the receiver-coordinate gradient is
$$
\nabla_{\mathbf X_i(T)}\mathcal{K}_{ij}
=
-\hat{\mathbf{r}}_{ij}
\left[
\frac{\phi_\eta(\tilde g_{ij})}{r_{ij}^2}
+
\frac{\phi_\eta'(\tilde g_{ij})}{c_f\,r_{ij}}
\right]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-deecf3fbaf475319)

This receiver-side gradient is one ingredient in a complete first variation, but it is not the complete Euler-Lagrange expression. The term proportional to $\phi_\eta'(\tilde g_{ij})$ is an action-variation residual. It is not an independently justified architrino acceleration. An action candidate succeeds only if its complete variation reproduces the Master EOM and converts every additional interior contribution into a valid boundary term or a vanishing residual under the declared endpoint convention.

On charts where the constraint-variation residual is boundary-only, or is cancelled by an explicitly declared regularized action-level term, the branch-reduced target is the transmitter-side delayed acceleration law
$$
\mathbf A_i(T)
=
\sum_j \kappa \, \sigma_{ij}|q_i q_j|
\sum_{T_t\in\mathcal{C}_{ij}(T)}
\frac{
W_{ij}^{\mathrm{acc}}(T;T_t)\,
\hat{\mathbf{r}}_{ij}(T;T_t)
}
{r_{ij}(T;T_t)^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-2219499d5f2ea7af)

where $W_{ij}^{\mathrm{acc}}=c_f/\lvert D_{t,ij}\rvert$ is computed on the same retained root record. This includes nontrivial self-hit branches $j=i$ when the trivial coincidence root is excluded.

The branch collapse used here is an $\eta\to0^+$ simple-root statement, not an identity at arbitrary finite $\eta$. Since
$$
\partial_{T_t}\tilde g_{ij}(T,T_t)
=
-\left(1-\frac{\hat{\mathbf{r}}_{ij}(T;T_t)\cdot\mathbf V_j(T_t)}{c_f}\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6e473cc76623b4ad)

any branch-local smooth $f$ satisfies
$$
\lim_{\eta\to0^+}\int_{-\infty}^{T} f(T_t)\phi_\eta\!\big(\tilde g_{ij}(T,T_t)\big)\,dT_t
=
\sum_{T_t\in\mathcal{C}_{ij}(T)}
\frac{f(T_t)}{
\left|1-\hat{\mathbf{r}}_{ij}(T;T_t)\cdot\mathbf V_j(T_t)/c_f\right|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-412295f81bc71acc)

provided the active roots are simple and separated from collision support.

For comparison, define the finite-$\eta$ branch-selector surrogate acceleration by
$$
\mathbf A_i(T)
=
\sum_j \kappa \, \sigma_{ij}|q_i q_j|
\int_{-\infty}^{T}dT_t\,
\frac{\hat{\mathbf{r}}_{ij}(T;T_t)}{r_{ij}(T;T_t)^2}\,
\phi_\eta\!\big(\tilde g_{ij}(T,T_t)\big)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e3232fa0259734af)

where $\mathbf A_i(T)$ in this auxiliary calculation denotes the surrogate's acceleration, not an assertion of equality with the Master Equation at positive width. Its weak limit must be recomputed on the complete admitted root record so that the recovered branch law carries the transmitter-side factor $W^{\mathrm{acc}}$. The derivative term in $\nabla_{\mathbf X_i}\mathcal{K}_{ij}$ is cleared only after the full delayed variation is assembled and the branch reduction is performed. If it survives in the interior, this action candidate fails to derive the Master EOM.

A derivation, reduction, or simulation that claims action-derived dynamics must therefore distinguish the scale-only diagnostic below from the complete Euler derivative. The scale-only row checks agreement with the desired native acceleration scale, but a small value does not establish that the candidate action varies to that law, because receiver, transmitter, constraint, self-history, and boundary terms may remain. Define $\mathbf A_{i,\mathrm{scale}}^{(\eta)}=\sum_j\kappa\sigma_{ij}|q_iq_j|\mathbf A_{ij,\mathrm{scale}}^{(\eta)}$ for the scale-only normalizer. Separately, where the complete first variation admits the split $\delta S_\eta=-\sum_i\int\mu_{\mathrm{arch}}(\mathbf A_i-\mathbf A_{i,\mathrm{act}}^{(\eta)})\cdot\boldsymbol\xi_i\,dT+\delta S_{\eta,\mathrm{boundary}}$, it defines the complete action acceleration $\mathbf A_{i,\mathrm{act}}^{(\eta)}$. Every receiver, transmitter, constraint and self-history term must be included. Define $\mathbf R_{\mathrm{EL},i}^{(\eta)}=\mathbf A_i-\mathbf A_{i,\mathrm{act}}^{(\eta)}$ on that chart. This complete Euler residual is distinct from the scale-only $\mathbf R_{A,i}^{(\eta)}$ displayed below; their equality requires a separate proof. [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#action-level-wake-energy-functional-at-a-time-boundary) writes this complete residual as $\mathbf R_{A,i}^{(\eta)}$; in this chapter that symbol denotes only the scale-only comparison. If the complete split has not been established, the charge-balance tests have not been supplied for that candidate.
$$
\mathbf{R}_{A,i}^{(\eta)}(T)
=
\mathbf A_i(T)
-
\sum_j\kappa\,\sigma_{ij}|q_iq_j|
\mathbf{A}_{ij,\mathrm{scale}}^{(\eta)}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-898560791bbbde22)

using the scale term and constraint residual defined in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#candidate-nonlocal-lagrangian-and-its-variation-obstruction). The dimensionless window diagnostic is
$$
\epsilon_{\mathrm{var}}^{(\eta)}(W)
=
\frac{
\sum_i\int_W\|\mathbf{R}_{A,i}^{(\eta)}(T)\|\,dT
}{
\sum_i\int_W
\left(
\|\mathbf A_i(T)\|
+
\|\mathbf{A}_{i,\mathrm{scale}}^{(\eta)}(T)\|
\right)dT
+
\varepsilon_A
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3c8b7f134ec4fa3a)

For a candidate that matches the Master Equation's acceleration scale, this scale-only residual must tend to zero in the justified recovery limit, or lie within a proved error bound at finite resolution. That is a necessary diagnostic condition, not a sufficient action derivation. Establishing the transmitter-side branch target on $W$ requires the complete delayed variation, including receiver, transmitter, constraint, self-history, and boundary contributions, to yield the Master Equation on the complete admitted root record. Any regulator limit used in that derivation must be justified on the same history domain. Until these conditions are established, the local effective Lagrangian remains a candidate or fitted chart. The surviving derivative-of-constraint term is evidence against this action candidate; it does not license a new acceleration term, a vector potential, or a magnetic-like mechanism.

The same-support local scalar route and its finite delta-jet extension are ruled out under the restricted assumptions in [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#candidate-nonlocal-lagrangian-and-its-variation-obstruction): cancelling the derivative residual forces the counterterm to change the accepted inverse-square scale term. A useful receiver-coordinate identity is obtained by integrating along the causal characteristic. With
$$
u=\tilde g+\frac{r}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4ab76a315be4dffa)

the endpoint-clear candidate is
$$
K_{\mathrm{eff}}^{(\eta)}(r,\tilde g)
=
\int_{-\infty}^{\tilde g}
\frac{\delta_\eta(s)}
{c_f(u-s)^2}
ds
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a07a5490ecc8bcab)

or the finite-endpoint variant with lower limit $-h_{+}$ after the characteristic gauge has cancelled the endpoint-clearance term. It satisfies
$$
\left(
\partial_r-\frac{1}{c_f}\partial_{\tilde g}
\right)
K_{\mathrm{eff}}^{(\eta)}
=
-
\frac{\delta_\eta(\tilde g)}{r^2}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7a782c98fe0924b5)

so the receiver-coordinate derivative contains the accepted inverse-square scale term without a derivative-of-constraint remainder.

The operator in this identity is the derivative along the causal characteristic. With
$$
D_{\mathrm{char}}
\equiv
\partial_r-\frac{1}{c_f}\partial_{\tilde g},
\qquad
u=\tilde g+\frac{r}{c_f},
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fcf20579bf465a11)

one has $D_{\mathrm{char}}u=0$. The kernel is therefore a characteristic integral of the regularized hit density along $u=\mathrm{const}$. This establishes a local receiver-gradient construction only. It is not an accepted action, a causal-wake update, or a source of Noether charges. Effective Lagrangian reductions therefore inherit the Master EOM from retained solutions and must derive any action and conservation boundary functional independently.

### Symmetries and History-Aware Conservation Laws

The regularized action $S_\eta$ is invariant under the fundamental symmetry group of the substrate when the mollifier, history window, and self-branch cutoff preserve those symmetries: the Euclidean group $E(3)$ and absolute time translations $\mathbb{R}_{\text{time}}$; the exact statement is recovered in the $\eta\to0^+$ limit. If the regularization is inserted only at the equation-of-motion level or uses a non-invariant window, the associated energy, momentum, and angular-momentum expressions become diagnostics rather than proved Noether charges.

Any Noether charges independently constructed for this nonlocal action are history-aware boundary functionals. Their interaction and endpoint content must follow from the complete variation; nonlocality alone does not specify a conserved charge.

Here symmetry means an active transformation of the retained physical record, not merely a passive relabeling of coordinates. A passive relabeling is a representation check: the same assembly, causal-wake history, and Noether sea record should not acquire a different physical meaning because the chart changed. An active transformation asks whether the transformed branch record obeys the same action principle. Only the active question produces a Noether conservation statement.

The ordinary boundary-term identity makes the recovery burden precise. For a first-derivative local action, $\delta q_{\mathrm{std}}^a$ is the interior variation at fixed time, while $\Delta q_{\mathrm{std}}^a=\delta q_{\mathrm{std}}^a+\dot q_{\mathrm{std}}^a\delta t_{\mathrm{std}}$ is the total endpoint displacement. The first variation splits into the interior Euler-Lagrange term and moving-endpoint term,
$$
\delta S_{\mathrm{std}}
=
\int_{t_{\mathrm{std},a}}^{t_{\mathrm{std},b}}
\left(
\frac{\partial L_{\mathrm{std}}}{\partial q_{\mathrm{std}}^a}
-
\frac{d}{dt_{\mathrm{std}}}\frac{\partial L_{\mathrm{std}}}{\partial (dq_{\mathrm{std}}^a/dt_{\mathrm{std}})}
\right)\delta q_{\mathrm{std}}^a\,dt_{\mathrm{std}}
+
\left[p_a\Delta q_{\mathrm{std}}^a-H_{\mathrm{std}}\delta t_{\mathrm{std}}\right]_{t_{\mathrm{std},a}}^{t_{\mathrm{std},b}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-55035c3eafba0d92)

with
$$
p_a=\frac{\partial L_{\mathrm{std}}}{\partial (dq_{\mathrm{std}}^a/dt_{\mathrm{std}})},
\qquad
H_{\mathrm{std}}=p_a\frac{dq_{\mathrm{std}}^a}{dt_{\mathrm{std}}}-L_{\mathrm{std}}.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a1670016d06beaff)

On a stationary path, the interior term vanishes. Spatial translation symmetry then compares endpoint momentum, while absolute-time translation symmetry compares the Hamiltonian energy. This is the variational symmetry route established by [Noether (1918)](https://eudml.org/doc/59024): a conserved quantity is the boundary charge induced by a continuous symmetry of the action, not an independently imposed storage rule.

In $\mathbb{A}\mathbb{A}\mathbb{A}$ this identity is a recovery template, not a substrate replacement. A delayed action is accepted as a generator only if the same split appears on the retained causal-root chart: the interior term must reduce to the Master EOM residual, and the endpoint term must become the wake-history boundary functional on the same branch record. Spatial translation invariance then protects $\mathbf{P}_{\mathrm{mech}}+\mathbf{P}_{\mathrm{wake}}$ only when the wake momentum record is retained, and absolute-time translation protects $K+E_{\mathrm{wake}}$ only when the endpoint leakage record is declared. Dropping the interior residual, the wake-history endpoint term, or the boundary flux turns the Noether statement back into a diagnostic comparison.

For a local first-derivative action, the following vertical Noether formula concerns infinitesimal active coordinate transformations at fixed time:
$$
q_{\mathrm{std}}^a\mapsto q_{\mathrm{std}}^a+\epsilon X^a(q_{\mathrm{std}},t_{\mathrm{std}})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-ec8d962586991540)

Assume the prolonged coordinate variation changes the Lagrangian only by the total derivative
$$
\delta L
=
\epsilon\frac{dG}{dt_{\mathrm{std}}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-509138bb258fe13d)

On stationary paths this gives the conserved charge
$$
\frac{d}{dt_{\mathrm{std}}}\left(p_aX^a-G\right)=0
$$

[View →](../../../../../equation-mapping.html#corpus-equation-44f731886c2fe3a9)

Spatial translations with $G=0$ recover momentum, and rotations recover angular momentum. The displayed vertical formula has no time generator and does not cover a change of the time coordinate. Time-translation symmetry uses the moving-endpoint identity above; for a time-independent local Lagrangian it conserves the Hamiltonian. In a delayed chart, each generator, boundary term and charge requires a separate history-aware derivation on the retained causal-root record.

**Energy Functional:** Invariance under absolute time translation yields a conserved total energy only for the symmetry-preserving action-derived model:
$$
E_{\text{tot}}(T)=K(T)+E_{\text{wake}}(T)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-8a6963cef3c0a396)

Here $E_{\text{wake}}$ denotes the independently derived wake contribution required by the conservation target; no formula for that charge is established here. The following received-interaction statistic from [Master Equation](../../../../markdown/aaa/dynamics/master-equation.md#action-level-wake-energy-functional-at-a-time-boundary) is a different object. To distinguish it from the receiver-gradient kernel and a conserved energy, write
$$
\mathcal{K}_{ij}^{\mathrm{stat}}(T_1,T_t)
=
\mu_{\text{arch}}\kappa\,\sigma_{ij}\,|q_iq_j|
\Theta(T_1-T_t)
\frac{\delta\!\big(\tilde g_{ij}(T_1,T_t)\big)}
{r_{ij}(T_1,T_t)}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-98c72a643a2228d4)

Then:

$$
E_{\mathrm{stat}}(T)
=
-\frac{1}{2}\sum_{i,j}
\int_{-\infty}^{T} dT_t
\int_{T}^{\infty} dT_1\,
\partial_{T_1}\mathcal{K}_{ij}^{\mathrm{stat}}(T_1,T_t)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6da92b5088a86221)

The outer minus sign gives correct static normalization: for a stationary pair at separation $R$, the statistic is $C/R$, with $C=\mu_{\mathrm{arch}}\kappa\sigma_{12}|q_1q_2|$. With vanishing upper reception-time boundary, the composed derivative integrates to half the ordered interaction contributions received at the current time. That normalization does not establish conservation. With $c_f=1$, move only one receiver locally at radial speed $\epsilon$ while preserving the incoming emission histories of a static pair. Then $E_{\mathrm{stat}}'=-C\epsilon/(2R^2)+O(\epsilon^2)$, whereas negative action-derived mechanical power is $-C\epsilon/R^2+O(\epsilon^2)$. This factor-of-two mismatch rules out identifying the displayed statistic with the required wake charge under that account. This is a prescribed-history test of the candidate functional and account, not an evolved Master Equation solution or a verdict that the Master Equation violates conservation.

A genuine boundary charge requires an independent derivation with the units, sign and endpoint terms of the same generating action. The displayed statistic is not substituted for $E_{\text{wake}}$ in the conservation tests.

For compatible trajectory reconstruction one may use the work-integral form
$$
U(T)=U_\ast-\int_{T_\ast}^{T}\sum_i \mu_{\text{arch}}\,\mathbf A_i(T')\cdot\mathbf V_i(T')\,dT'
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5c605fb8c4cd0e0e)

when it is derived from the same action-level acceleration law and boundary convention. Otherwise $U(T)$ is a diagnostic history functional, not an independently proved Noether charge.

The corresponding finite-window energy residual is
$$
\epsilon_E^{(\eta)}(W)
=
\frac{
\left|
\Delta_W\left(K+E_{\text{wake}}^{(\eta)}\right)
-
\int_W\sum_i\mu_{\text{arch}}\,\mathbf V_i\cdot\mathbf{R}_{\mathrm{EL},i}^{(\eta)}\,dT
-
\int_W\mathcal{B}_E^{(\eta)}\,dT
\right|
}{
\left|\Delta_W K\right|
+
\left|\Delta_W E_{\text{wake}}^{(\eta)}\right|
+
\varepsilon_E
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4a57b4bb29eb73f9)

Here $\mathcal{B}_E^{(\eta)}$ is signed endpoint or period-cut power leakage. Momentum and angular-momentum leakages have units of momentum per time and angular momentum per time. The positive denominator floors $\varepsilon_A$, $\varepsilon_E$, $\varepsilon_P$, and $\varepsilon_J$ have velocity, energy, momentum, and angular-momentum units, respectively. The three charge balances use the complete $\mathbf R_{\mathrm{EL},i}^{(\eta)}$, not the scale-only $\mathbf R_{A,i}^{(\eta)}$. Vanishing complete Euler residual and leakage support conservation tests only with separately derived charges and balance identities; small scale-only $\epsilon_{\mathrm{var}}^{(\eta)}$ alone is insufficient.

The energy residual is a charge-balance test only after a symmetry-preserving generating action or independently derived causal-wake update supplies the actual energy, complete dynamical residual, endpoint convention, branch floors and signed window leakage. Dimensional weighting alone establishes no charge identity and cannot evaluate an unconstructed Noether test. The work-integral reconstruction $U(T)$ remains a trajectory diagnostic unless independently identified with that construction and boundary account.

**Generalized momentum target.** If a symmetry-preserving delayed action is shown to generate the Master Equation and its boundary variation is retained, spatial translation invariance yields a conserved total momentum of the form $\mathbf{P}_{\text{tot}} = \mathbf{P}_{\text{mech}}(T) + \mathbf{P}_{\text{wake}}(T)$. The wake term must be derived from that same action and cannot be inserted merely to cancel a mechanical residual. Boundedness of a history-aware energy is likewise a diagnostic against runaway behavior only after the energy and its boundary flux have been constructed on the same record.

> Claim grade: inferred as the required Noether form, conditional on an action and boundary functional not yet derived for the canonical Master Equation. Falsifier: a symmetry-preserving generating action whose translation boundary charge cannot be decomposed into the declared mechanical and wake records would refute this form; failure of the present action candidate's variation does not refute the Master Equation.

Derive momentum, angular momentum and their finite-window balances on the same complete branch record. In the quadratic kinetic chart, a valid balance has the following dimensionally weighted form, using the complete acceleration-valued Euler residual defined above:
$$
\epsilon_P^{(\eta)}(W)
=
\frac{
\left\|
\Delta_W\left(\mathbf{P}_{\mathrm{mech}}+\mathbf{P}_{\mathrm{wake}}^{(\eta)}\right)
-
\int_W\sum_i\mu_{\text{arch}}\,\mathbf{R}_{\mathrm{EL},i}^{(\eta)}\,dT
-
\int_W\boldsymbol{\mathcal{B}}_P^{(\eta)}\,dT
\right\|
}{
\left\|\Delta_W\mathbf{P}_{\mathrm{mech}}\right\|
+
\left\|\Delta_W\mathbf{P}_{\mathrm{wake}}^{(\eta)}\right\|
+
\varepsilon_P
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-0ba4bd8ad6f57dca)

and
$$
\epsilon_J^{(\eta)}(W)
=
\frac{
\left\|
\Delta_W\left(\mathbf{J}_{\mathrm{mech}}+\mathbf{J}_{\mathrm{wake}}^{(\eta)}\right)
-
\int_W\sum_i\mu_{\text{arch}}\,\mathbf X_i(T)\times\mathbf{R}_{\mathrm{EL},i}^{(\eta)}\,dT
-
\int_W\boldsymbol{\mathcal{B}}_J^{(\eta)}\,dT
\right\|
}{
\left\|\Delta_W\mathbf{J}_{\mathrm{mech}}\right\|
+
\left\|\Delta_W\mathbf{J}_{\mathrm{wake}}^{(\eta)}\right\|
+
\varepsilon_J
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-99a9f4f7031036a2)

Small $\epsilon_E^{(\eta)}$, $\epsilon_P^{(\eta)}$, and $\epsilon_J^{(\eta)}$ test only the declared charges and balance identities. They are Noether-charge tests only after the same generating action, symmetry variation and boundary account independently establish those identities. Symmetry-preserving regularization is necessary but does not derive the charges or identify the scale-only comparison with the complete Euler residual.

### Coarse-Graining: The Effective Continuum Lagrangian

The continuum Lagrangian belongs to a coarse-grained level. To describe emergent behavior of the Noether sea and complex assemblies, the description passes from discrete trajectories to continuum densities on native slices. Define a coarse-grained architrino polarity density $\rho_q(\mathbf X,T)$ and current density $\mathbf{j}_q(\mathbf X,T)$, smoothed over a scale much larger than the Noether braid scale but smaller than macroscopic gradients. This notation is deliberately distinct from Noether braid density variables such as $\rho_{\text{NS}}$ and $n$.

At the level of a branch-collapsed delayed causal action, the exact multi-time interaction double sum suggests the continuum delayed functional

$$
S_{\text{int}}^{\text{cg}} = - \frac{\mu_{\text{arch}}\kappa}{2} \int dT \int d^3X \int d^3X' \,
\frac{\rho_q(\mathbf X, T) \rho_q(\mathbf X', T - \|\mathbf X-\mathbf X'\|/c_f)}
{\|\mathbf X-\mathbf X'\|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3c5cdf8fe6291707)

with delayed transmitter time
$$
T' = T - \frac{\|\mathbf X-\mathbf X'\|}{c_f}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5bcc1e7cd872a604)

propagation direction
$$
\hat{\mathbf{n}}(\mathbf X,\mathbf X')=
\frac{\mathbf X-\mathbf X'}{\|\mathbf X-\mathbf X'\|}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-1b972556a7cd8af2)

coarse transport velocity
$$
\mathbf{u}(\mathbf X',T')
=
\frac{\mathbf{j}_q(\mathbf X',T')}{\rho_q(\mathbf X',T')}
\qquad (\rho_q\neq 0)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7de07e9ecefe01d1)

Here $\rho_q$ has polarity-density units. The emission-time delta collapse has already been absorbed into the delayed Eulerian density, and the discrete action uses the time-normalized causal constraint. No additional $1/c_f$ therefore remains in the continuum prefactor; the same universal $\mu_{\text{arch}}\kappa$ conversion that supplies the discrete interaction action supplies this coarse-grained row.

This Eulerian double-space functional is a continuum inheritance target for the discrete delayed causal $1/r$ action kernel. The proposed reading contains no additional transmitter-side factor because the delayed density $\rho_q(\mathbf X',T')$ is intended to carry the compression or dilation produced by the Lagrangian-to-Eulerian coarse-graining. That inheritance has not yet been derived for the full branch-changing dynamics. For a point transmitter, the transmitter-velocity factor appears when the particle delta is collapsed through its emission-time root; it is not an extra denominator to multiply into an already collapsed Eulerian density kernel. A valid continuum action must reproduce the canonical inverse-square acceleration density weighted by $W^{\mathrm{acc}}=c_f/|D_t|$. Receiver velocity may enter the full variation, root playback, and conserved accounts, but it may not reappear as an extra multiplier on the instantaneous acceleration.

> Claim grade: guessed for the continuum inheritance of transmitter-side compression by $\rho_q$. Falsifier: a controlled discrete-to-continuum limit in which the pushed-forward density fails to reproduce $c_f/|D_t|$, or reproduces it only after an additional factor, would reject this kernel as written.

The remaining action correction is also one continuum location where delayed pairwise mechanical acceleration fails to cancel. The branch chart must distinguish transmitter-side acceleration weight from receiver-side root playback, so the receiver/transmitter exchange is not represented by a symmetric mechanical stress alone. Translation invariance still protects total momentum when the wake momentum is included, but the mechanical current must split as

$$
\Pi_q^{ij}
=
\Pi_{q,\mathrm{sym}}^{ij}
+
\Pi_{q,J}^{ij},
\qquad
\Pi_{q,J}^{[ij]}
\equiv
\frac{1}{2}
\left(
\Pi_{q,J}^{ij}
-
\Pi_{q,J}^{ji}
\right)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d8ef06242754fe6e)

where $\Pi_{q,J}^{[ij]}$ is a candidate antisymmetric branch-correction contribution. It is not a new substrate acceleration term. A continuum simulation may test this effective description only after $\Pi_{q,J}^{[ij]}$ has been derived from the same delayed branch record and shown to close the relevant wake-history account.

The continuum variables are admitted only through balance laws inherited from resolved histories. A coarse polarity density and current must satisfy
$$
\partial_T\rho_q+\nabla_{\mathbf X}\cdot\mathbf{j}_q
=
R_{\rho}^{\mathrm{cg}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-69a0d2ac8a3910ec)

and the first two kinetic moments must close through a declared momentum-current tensor and energy-flux vector,
$$
\partial_T(\rho_q u^i)
+\partial_{X^j}\Pi_q^{ij}
=
f_q^i+R_{P,q}^i
$$

[View →](../../../../../equation-mapping.html#corpus-equation-56f42458a943fe02)

$$
\partial_T e_q
+\nabla_{\mathbf X}\cdot\mathbf{J}_{e,q}
=
\mathbf{f}_q\cdot\mathbf{u}
+R_{E,q}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-5062ac5690b6ba0a)

Here $\Pi_q^{ij}$ and $\mathbf{J}_{e,q}$ are coarse-history summaries of the retained causal-wake record, not new substrate fields. The effective action is a valid continuum chart only when $R_{\rho}^{\mathrm{cg}}$, $R_{P,q}^i$, and $R_{E,q}$ are small under history, spatial, and regulator refinement. Otherwise the chart has reproduced only low-order moments while leaving unresolved memory in the omitted kinetic hierarchy.

For near-equilibrium reductions, a constitutive response may be written schematically as
$$
\Pi_q^{ij}
=
\Pi_{\mathrm{rev}}^{ij}
-
2\eta_{\mathrm{cg}}
\left(
E^{ij}-\frac{1}{3}(\nabla_{\mathbf X}\cdot\mathbf{u})h^{ij}
\right)
-
\zeta_{\mathrm{cg}}(\nabla_{\mathbf X}\cdot\mathbf{u})h^{ij}
+\Pi_{\mathrm{mem}}^{ij}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-09968b456a04e06c)

where $E^{ij}=\frac{1}{2}(\partial_{X^i}u^j+\partial_{X^j}u^i)$ and $\mathring E^{ij}=E^{ij}-\frac{1}{3}(\nabla_{\mathbf X}\cdot\mathbf{u})h^{ij}$ is the deviatoric strain-rate tensor. This is a comparison form borrowed from continuum mechanics and kinetic theory. In $\mathbb{A}\mathbb{A}\mathbb{A}$ it becomes native only after $\eta_{\mathrm{cg}}$, $\zeta_{\mathrm{cg}}$, and $\Pi_{\mathrm{mem}}^{ij}$ are derived from the same delayed branch record that supplies the acceleration law. The subscript in $\eta_{\mathrm{cg}}$ marks a coarse-grained viscosity-like coefficient and is distinct from the regulator $\eta$ in $\delta_\eta$.

The constructive route is to read the transport coefficients as low-frequency moments of the delayed response kernel, not as independent material constants. If $\widetilde K_{\mathrm{shear}}(\omega)$ and $\widetilde K_{\mathrm{bulk}}(\omega)$ are the shear and bulk projections of the same branch-derived causal kernel, then the leading near-equilibrium coefficients have the schematic form

$$
\eta_{\mathrm{cg}}
\sim
\lim_{\omega\to0}
\frac{
\operatorname{Im}\widetilde K_{\mathrm{shear}}(\omega)
}{
\omega
},
\qquad
\zeta_{\mathrm{cg}}
\sim
\lim_{\omega\to0}
\frac{
\operatorname{Im}\widetilde K_{\mathrm{bulk}}(\omega)
}{
\omega
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-9b2d16601638704f)

and $\Pi_{\mathrm{mem}}^{ij}$ carries the finite-frequency remainder. In this expansion the viscosity-like channel is an odd-frequency readout of the delayed acceleration kernel. A derived ratio between $\eta_{\mathrm{cg}}$, $\zeta_{\mathrm{cg}}$, and the acceleration-law coupling $\kappa$ would therefore have to follow from the kernel shape on a certified branch; no such universal ratio has been established here.

This is the continuum version of the delayed oscillator expansion. A branch-derived response kernel has one Taylor structure:

$$
\widetilde K(\omega)
=
\widetilde K_{\mathrm{even}}(\omega)
+
\widetilde K_{\mathrm{odd}}(\omega)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-33d24372e957ca14)

Its even part supplies candidate inertia-like and mass-renormalization coefficients; its odd-frequency part supplies candidate damping or anti-damping and viscosity-like response. Antisymmetric stress requires a separately derived antisymmetric tensor component: temporal frequency parity and interchange of spatial indices are different operations. Ratios such as $\eta_{\mathrm{cg}}/m_{\mathrm{eff}}$ or $\eta_{\mathrm{cg}}/\kappa$ are branch diagnostics computed from the same delayed kernel and comparison window. Calling a ratio invariant additionally requires the specified state or chart transformations to preserve it; independent certification of one value does not establish invariance.

For the comparison window, declare nonoverlapping retained accounts $K_{\mathrm{cg}}$ and $E_{\mathrm{wake}}$. Let $D_{\mathrm{ex}}(W)$ be the signed net transfer out of these accounts into heat or medium-response channels excluded from $E_{\mathrm{wake}}$, positive for outward transfer and negative for return. Let $\mathcal W_{\mathrm{in}}(W)$ be the signed net energy supplied to the retained accounts by external work and the window boundary, positive for input. A separately derived balance then has the comparison residual
$$
\mathcal R_{\mathrm{diss}}(W)
=
\frac{
\left|
\Delta_W K_{\mathrm{cg}}
+\Delta_W E_{\mathrm{wake}}
+D_{\mathrm{ex}}(W)
-\mathcal W_{\mathrm{in}}(W)
\right|
}{
|\Delta_W K_{\mathrm{cg}}|
+|\Delta_W E_{\mathrm{wake}}|
+|D_{\mathrm{ex}}(W)|
+|\mathcal W_{\mathrm{in}}(W)|
+\varepsilon_{\mathrm{diss}}
}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-f7d1b01b63153dd5)

Here $\varepsilon_{\mathrm{diss}}>0$ has energy units. The quadratic constitutive comparison gives $D_{\mathrm{visc}}(W)=\int_W[2\eta_{\mathrm{cg}}\mathring E_{ij}\mathring E^{ij}+\zeta_{\mathrm{cg}}(\nabla_{\mathbf X}\cdot\mathbf u)^2]dT\,dV$. It is guaranteed nonnegative when the coefficients are nonnegative and the metric is positive definite; otherwise its sign must be checked. Its transfer belongs in $D_{\mathrm{ex}}$ only to the extent that it is excluded from the retained wake-energy change; energy already counted in $\Delta_W E_{\mathrm{wake}}$ must not be added again. The boundary and external-input account must use the same retained window and sign convention. This is an accounting comparison pending a derived balance, not a new physical dissipation law.

By defining an effective scalar potential $\Phi_{\text{wake}}(\mathbf X,T)$ and a vector transport potential $\mathbf{A}_{\text{wake}}(\mathbf X,T)$ that track the integrated causal wakes of the continuous medium, the system maps locally onto an effective field theory. These potentials are bookkeeping variables for delayed transport, not additional ontological primitives. The resulting local Lagrangian density $\mathcal{L}_{\text{eff}}$ therefore belongs to a further closure step beyond the exact delayed causal action.

At the standard local-field level, a particle path is replaced by effective fields $\varphi_{\mathrm{eff}}^A(x_{\mathrm{eff}}^i,t_{\mathrm{eff}})$. For the first-derivative density considered here, the action depends on these fields and their first time and spatial derivatives only:
$$
S[\varphi]
=
\int dt_{\mathrm{eff}}\,d^3x_{\mathrm{eff}}\,
\mathcal{L}
\left(
\varphi_{\mathrm{eff}}^A,
\partial_{t_{\mathrm{eff}}}\varphi_{\mathrm{eff}}^A,
\partial_{x_{\mathrm{eff}}^i}\varphi_{\mathrm{eff}}^A
\right).
$$

[View →](../../../../../equation-mapping.html#corpus-equation-de37b7be766d1bc4)

For this first-derivative density, fixed-boundary variation gives the field Euler-Lagrange expression
$$
\frac{\partial \mathcal{L}}{\partial \varphi_{\mathrm{eff}}^A}
-
\partial_{t_{\mathrm{eff}}}
\frac{\partial \mathcal{L}}{\partial(\partial_{t_{\mathrm{eff}}}\varphi_{\mathrm{eff}}^A)}
-
\partial_{x_{\mathrm{eff}}^i}
\frac{\partial \mathcal{L}}{\partial(\partial_{x_{\mathrm{eff}}^i}\varphi_{\mathrm{eff}}^A)}
=0.
$$

[View →](../../../../../equation-mapping.html#corpus-equation-04b6dbbd41f78abe)

This first-derivative expression is a local-field recovery template. Higher-derivative densities require their higher-order Euler derivatives and corresponding boundary data: the comparison density $\tfrac12(\partial_t^2\varphi)^2$ contributes $\partial_t^4\varphi$. Equivalent first-derivative formulations require their own boundary treatment, including for the Einstein-Hilbert comparison. For $\mathbb{A}\mathbb{A}\mathbb{A}$ these templates do not make effective fields substrate objects. A recovered local chart must be checked against the same delayed histories, causal roots, acceleration weights and boundary record.

### Effective Hamiltonian Domain Criterion

A local Hamiltonian or local Lagrangian description is admissible only after the path-history law has been reduced to a finite set of coarse variables that preserve the relevant state-counting measure over the comparison window. This is an inference condition: it tests whether exact histories can be represented by local canonical coordinates without losing the invariants under comparison. Let $\mathcal{Q}$ be the coarse-graining from exact histories $\Gamma(T)$ to effective coordinates $z=(\rho_q,\mathbf{j}_q,\ldots)$, and let $\mathcal{P}_{\Delta T}^{\mathrm{eff}}$ be the induced effective flow. The local canonical approximation must supply a measure $\mu_{\mathcal{Q}}$ such that
$$
(\mathcal{P}_{\Delta T}^{\mathrm{eff}})_*\mu_{\mathcal{Q}}
=
\mu_{\mathcal{Q}}
+O(\epsilon_{\mathcal{Q}})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-debb4171db332304)

on the retained regime. This measure condition is necessary but not sufficient for canonical mechanics. The same handoff must also control a bracket or symplectic residual, for example
$$
\left\|
(\mathcal{P}_{\Delta T}^{\mathrm{eff}})^*\omega_{\mathcal{Q}}
-
\omega_{\mathcal{Q}}
\right\|
\le
\epsilon_{\omega}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-12af1e91038b7a1a)

for the retained two-form $\omega_{\mathcal{Q}}$, or an equivalent Poisson-bracket residual on the admitted observables. If $\epsilon_{\mathcal{Q}}$ or $\epsilon_{\omega}$ is not controlled, the local Hamiltonian is only a fitting chart, not a derived mechanics.

For a replayable branch chart, this measure condition is the $\mathbb{A}\mathbb{A}\mathbb{A}$ analogue of Liouville's theorem. In ordinary finite-dimensional Hamiltonian mechanics the phase-space flow is divergence-free, $\nabla_z\cdot\dot z=0$, so a phase-space volume element may stretch and fold but is not compressed by the exact flow. In the delayed setting, the analogous statement is valid only after $\mathcal{Q}$ retains the phase variables, causal-root ledger, wake-history record, and surrounding context that actually control the return map. Dropping an active sub-assembly phase can make a closed chart look dissipative or probabilistic merely because the chart has thrown away one of the variables that carries the recurrence.

The preserved two-form is likewise not the naive instantaneous form alone. On a delayed branch the candidate symplectic structure is posited to carry a memory correction,

$$
\omega_{\mathcal{Q}}
=
\omega_0+\omega_{\mathrm{mem}},
\qquad
\omega_0
=
\sum_A dQ^A\wedge d\Pi_A
+
\sum_\alpha d\theta^\alpha\wedge dI_\alpha
$$

[View →](../../../../../equation-mapping.html#corpus-equation-4baf6168f27206ec)

with

$$
\omega_{\mathrm{mem}}
=
\int_{-h}^{0}
\mathcal K_{\mathrm{symp}}(\vartheta)\,
\delta\mathbf X(\vartheta)
\wedge
\delta\mathbf V(\vartheta)
\,d\vartheta
$$

[View →](../../../../../equation-mapping.html#corpus-equation-032c65b1cf93ee48)

where $h$ is the retained memory depth and $\mathcal K_{\mathrm{symp}}$ is a candidate memory kernel to be constructed from the same retained branch dynamics. Its descent to the effective chart, closedness, nondegeneracy and relation to boundary flux remain open requirements. Congruent history replay over one return is a useful candidate construction for the selected phase-locked chart: it permits comparison of the same history segment and boundary convention on successive returns. It does not by itself prove preservation of $\omega_0+\omega_{\mathrm{mem}}$, and periodic replay is not established as necessary for every Hamiltonian reduction. Off-lock branches require their own two-form and boundary-flux test; phase drift alone establishes neither symplectic leakage nor energy loss.

For a selected periodic return chart, a derived boundary-flux identity could relate the candidate memory correction to transport through the boundary of the retained interval. Once that identity and its boundary convention are supplied, the corresponding periodic cancellation target is

$$
\oint_{\mathrm{return}}
\omega_{\mathrm{mem},\partial[-h,0]}
=
O(\epsilon_{\omega})
$$

[View →](../../../../../equation-mapping.html#corpus-equation-bc15e350deb87913)

after quotienting only independently verified neutral symmetry directions. The displayed boundary integral remains schematic until its flux form and integration convention are constructed. A secular contribution to that derived flux would require an explicit balance with the retained interior record, omitted history variables and window boundary terms; it would not by itself prove failure of energy conservation. The general validity test remains preservation of the constructed corrected two-form on the admitted chart, rather than instantaneous phase volume alone.

This criterion keeps the exact and effective levels separate. The Master Equation owns the delayed causal dynamics; the effective Hamiltonian owns only those regimes where internal wake memory, branch changes, and unresolved Noether sea exchange have been compressed without losing the observer-level invariants being compared.

The same domain restriction applies before translating an effective Hamiltonian chart into quantum operators. The admissible observable set in [Quantum Operator Mapping](../../../../markdown/aaa/philosophy-history/theory-bridges/quantum-operator-mapping.md#admissible-quantization-domain-guardrail) must be derived from this retained coarse-graining and record window, not chosen afterward as a free quantization convention.

The positive selection rule is that the quantizable algebra is generated by the globally defined branch variables,

$$
\{Q^A,\Pi_A\}
\cup
\{e^{i\theta^\alpha},I_\alpha\}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-40c3f6cf7e8dc650)

not by arbitrary functions on a projected chart. The phases enter through the single-valued observables $e^{i\theta^\alpha}$, while $I_\alpha$ records the corresponding action. A Bohr-Sommerfeld-like integer is admissible only when it is forced by single-valuedness around the resonance-locked phase bundle,

$$
\oint_{\gamma_\alpha}\Pi\,dQ
\in
2\pi\hbar_{\mathrm{eff}}\mathbb{Z}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-23c2058112f4157f-2)

with the integer tied to the phase-return degree pair above. Thus the displayed integer condition is a conditional recovery target on a retained phase-locked bundle, not a derived quantization law or a global quantization convention imposed on every smooth effective observable.

### Topological Constraints and Assembly Stability

The delayed action, after branch reduction to causal-locus and root-ledger data, constrains the allowed topological configurations of architrino assemblies in the Noether sea. Stable assemblies, such as maximum-curvature candidates inside orthogonal-axis three-binary braids, should therefore be treated as theorem targets for localized, phase-locked causal-locus classes rather than as already-proved vortices or continuum topological defects.

The stability of these assemblies must be checked by the nonlinear self-hit feedback embedded in the interaction functional. When internal circulation velocities exceed $c_f$, the non-Markovian repulsion supplies a candidate outward branch barrier, not the centripetal binder. It becomes part of a robust geometric attractor only after the complete signed acceleration ledger, a branch chart, Lyapunov or Floquet diagnostic, and history-aware energy bound are supplied. Likewise, mass-gap language is a closure target tied to discrete admissible branch classes, not an automatic consequence of writing the effective action.

The native topological sector is the stabilized causal-root ledger, not a borrowed field-theory vortex number. The canonical definition is given in [Noether Braid Topological Charge](../../../../markdown/aaa/noether-braid/noether-braid-topological-charge.md); in the effective-action chart, the same assembly topological charge is the retained sector

$$
[\mathfrak B]
=
\left(
N_s,\,
M_p,\,
c_1[\theta_1,\theta_2,\theta_3]
\right)
\in
\mathbb{Z}_{\ge0}\times\mathbb{Z}_{\ge0}\times\mathbb{Z}^2
$$

[View →](../../../../../equation-mapping.html#corpus-equation-c5d4f3b002fd9866)

where $N_s$ counts active self-hit roots, $M_p$ counts active partner-hit roots, and $c_1[\theta_1,\theta_2,\theta_3]$ is the phase-return degree pair of the resonance-locked Noether braid chart in persistent-index order. This class is deformation-stable only inside the nondegenerate branch domain: a causal-root fold, reconnection, or loss of phase-bundle closure changes the sector.

The corresponding computable object is the candidate excess saddle height $B_{\mathrm{rec}}$ defined in [Causal Action Functional](../../../../markdown/aaa/dynamics/causal-action-functional.md#branch-barrier-and-transition-cost). It is the infimum, over regular admissible connecting paths, of the positive part of the path supremum minus the larger endpoint statistic. The memory window, positive Jacobian floor, boundary convention and root identities remain fixed along each admitted path. A root birth or death at a fold has $D_t=0$ and is outside that regular domain. If there is no connecting path, $B_{\mathrm{rec}}=+\infty$ means only that the chosen domain excludes the connection. Because $B_{\mathrm{rec}}$ has inverse-area units and is not a proved action or energy, a physical gap requires a derived dimensional map to an independently defined action-level charge or energy difference.

Let $\mathfrak B_{\lambda_0(\eta)}$ and $\mathfrak B_{\lambda_1(\eta)}$ be regular endpoint records in a declared family of the same comparison domains. Any regulator-dependent identification of those domains must be specified before taking a limit. The regular-domain diagnostic can be written

$$
\Delta_{\mathrm{branch}}^{(\mathrm{rec})}
=
\liminf_{\eta\to0^+}
B_{\mathrm{rec}}(\lambda_0(\eta),\lambda_1(\eta))
\in
[0,+\infty]
$$

[View →](../../../../../equation-mapping.html#corpus-equation-7a787cfbfd45cc1b)

A positive finite value would require independently bounded regular connecting paths and a lower bound covering every admitted path; it would still be a statistic-level excess height rather than a mass or energy gap. Endpoints separated by a fold, phase-lock or frame-degeneracy wall need not have such a path. Finite-regulator endpoints alone supply no scalar on an interpolating singular transition. A fold-crossing extension remains unconstructed: it would need its own finite event functional, admissible path class, regulator limit and independent bounds. No event law or finite cross-sector barrier is supplied by the regular-domain expression.

> Claim grade: derived for the dimensional limitation and the exclusion of folds by the regular-domain floor; guessed for a physical interpretation of the excess-height diagnostic. Falsifier: a constructed and independently bounded singular extension would replace the stated absence of a fold-crossing diagnostic in its own domain; regular admissible paths with excess tending to zero would reject a proposed positive regular barrier. A physical gap still requires the separate dimensional and dynamical map.

### Closure Interface: Action-to-Envelope Reduction

This chapter supplies the variational bridge used by the quantum closure chain. The bridge remains effective and comparative: it tests when a signed polarity/current history can be compressed into a nonnegative envelope without erasing memory terms.

From the regularized nonlocal action, the first step is to derive a continuum effective action in terms of coarse variables $(\rho_q,\mathbf{j}_q)$. The second step tests a phase-amplitude closure ansatz for the retained nonnegative envelope channel:
$$
\rho_{\mathrm{env}}=|\psi|^2,\qquad
\mathbf{j}_{\mathrm{env}}=\frac{\hbar_{\mathrm{eff}}}{m_{\mathrm{eff}}}\Im(\psi^*\nabla_{\mathbf X}\psi)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-e7da832232253a9d)

Here $m_{\mathrm{eff}}$ is the retained envelope mass parameter of the benchmark chart, not a primitive architrino mass. The projection from the signed polarity/current data $(\rho_q,\mathbf{j}_q)$ to the nonnegative envelope channel must be declared before $\rho_{\mathrm{env}}$ is interpreted as $|\psi|^2$.

That projection has a topological cost. The signed polarity density carries a polarity-sign sheet

$$
\sigma(\mathbf X,T)
=
\operatorname{sign}\rho_q(\mathbf X,T)
\qquad
(\rho_q\neq0)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-6165139131460889)

and the interfaces $\rho_q=0$ may serve as candidate polarity domain walls. The envelope projection must retain any polarity information required by the same record. A zero set alone does not define a double cover: ordinary transverse sign crossings of a continuous single-valued real density have even parity on a closed loop. A candidate flat $\mathbb Z_2$ phase bundle instead requires consistent locally constant transition functions taking values $\pm1$ on a declared cover of the retained loop. Let $N_{\mathrm{wall}}(\gamma)\in\{0,1\}$ label the parity of their transition product; it is an additional candidate datum to be reconstructed from the history, not the raw number of density-zero crossings. Choose the loop $\gamma$ within the region where $\rho_{\mathrm{env}}>0$ and the local phases are differentiable. With action-valued local phase $S_{\mathrm{env}}$ and $\hbar_{\mathrm{eff}}>0$, the conditional circulation test is

$$
\frac{1}{\hbar_{\mathrm{eff}}}
\oint_{\gamma}
\nabla_{\mathbf X} S_{\mathrm{env}}\cdot d\boldsymbol{\ell}
=
\pi\,N_{\mathrm{wall}}(\gamma)
\quad
(\mathrm{mod}\ 2\pi)
$$

[View →](../../../../../equation-mapping.html#corpus-equation-d82ceea8512a3fe8)

For locally constant sign transitions, local phases differ on overlaps by constant multiples of $\pi\hbar_{\mathrm{eff}}$, so their gradients agree and the loop integral is evaluated consistently over the local chart segments. Chart-transition phase jumps are not added again to that integral. The left side is dimensionless, consistently with the later phase convention $\exp(iS_{\mathrm{env}}/\hbar_{\mathrm{eff}})$. The displayed relation is a conditional consistency test for the declared flat sign-bundle datum. Deriving that datum and its transport from the retained polarity/current history remains open. A spin-$\tfrac12$-like sign response is a further recovery target requiring the same datum to persist under branch-preserving deformation and agree with the exchange-cycle response.

This is a hard test for the spinor and exchange-statistics program and connects to the [exchange-loop hard wall](../../../../markdown/aaa/foundations/ontology.md#the-fundamental-entity). Relating a consistent double-cover datum to polarity walls is a guessed carrier mechanism. A change of the declared bundle holonomy without a corresponding admitted branch event would reject that proposed identification. Even deformation-stable $\mathbb Z_2$ holonomy would supply only a candidate carrier for the $-1$ sign under an exchange cycle; the exchange response must still be derived from the same signed polarity/current history rather than imposed as a quantum label.

> Claim grade: guessed for deriving the phase-bundle transport datum from polarity/current history and for its relation to spin-$\tfrac12$ exchange. Falsifier: a retained exchange cycle whose sign response disagrees with the proposed bundle holonomy, or a holonomy change without the corresponding admitted branch event, would refute the proposed carrier. Ordinary density-zero crossings alone do not establish this datum.

The handoff must report the continuity residual
$$
R_{\mathrm{cg}}=\partial_T\rho_{\mathrm{env}}+\nabla_{\mathbf X}\cdot\mathbf{j}_{\mathrm{env}},
\qquad
\epsilon_{\mathrm{cg}}=
\frac{\|R_{\mathrm{cg}}\|}
{\|\partial_T\rho_{\mathrm{env}}\|+\|\nabla_{\mathbf X}\cdot\mathbf{j}_{\mathrm{env}}\|+\varepsilon}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-08a294e6fc0fc7dd)

and keep the memory current
$$
\mathbf{j}_{\mathrm{mem}}
=
\mathbf{j}_q-\mathbf{j}_{\mathrm{env}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-fc40dcf37b468c39)

as an explicit residual rather than absorbing it into fitted constants. Equivalently, with $\Delta\rho=\rho_q-\rho_{\mathrm{env}}$,
$$
\partial_T\rho_q+\nabla_{\mathbf X}\cdot\mathbf{j}_q
=
R_{\mathrm{cg}}
+
\partial_T\Delta\rho
+
\nabla_{\mathbf X}\cdot\mathbf{j}_{\mathrm{mem}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-989217797594e8c1)

Thus a small $R_{\mathrm{cg}}$ by itself does not prove envelope closure; the projection mismatch and memory-current divergence must be controlled as well.

For the non-relativistic, fixed-particle-number benchmark, the same envelope must also admit a phase chart
$$
\psi=\sqrt{\rho_{\mathrm{env}}}\,e^{iS_{\mathrm{env}}/\hbar_{\mathrm{eff}}},
\qquad
\mathbf{j}_{\mathrm{env}}=\frac{\rho_{\mathrm{env}}}{m_{\mathrm{eff}}}\nabla_{\mathbf X} S_{\mathrm{env}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-39600a63328a7b86)

Define
$$
K_{\mathrm{env}}=\frac{\|\nabla_{\mathbf X} S_{\mathrm{env}}\|^2}{2m_{\mathrm{eff}}},
\qquad
Q_{\mathrm{env}}
=
-\frac{\hbar_{\mathrm{eff}}^2}{2m_{\mathrm{eff}}}
\frac{\nabla_{\mathbf X}^2\sqrt{\rho_{\mathrm{env}}}}{\sqrt{\rho_{\mathrm{env}}}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-a21c9b500c69bd9c)

and test the corresponding Hamilton-Jacobi residual
$$
R_{\mathrm{HJ}}
=
\partial_T S_{\mathrm{env}}
+K_{\mathrm{env}}
+V_{\mathrm{eff}}
+Q_{\mathrm{env}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-23da802de9bf92c6)

This is a form-level quantum recovery target. The residual-controlled envelope chart has the hydrodynamic Hamilton-Jacobi structure introduced by [Madelung (1927)](https://doi.org/10.1007/BF01400372) for the non-relativistic Schrödinger equation, while the proposed action-bundle single-valuedness condition would supply a Bohr-Sommerfeld integer on a resonance-locked branch. These are chart conditions, not full quantum closure: the Born rule still requires the finite-window basin measure to push forward to $|\psi|^2$ on record-forming apparatus channels, and spin-$\tfrac{1}{2}$ exchange still requires the candidate $\mathbb{Z}_2$ bundle transport datum to be derived from the same retained history and remain deformation-stable; ordinary polarity-domain-wall crossings do not supply it.

The effective Schrödinger/Madelung chart is licensed on a retained window only when
$$
\mathcal{R}_{\mathrm{env}}
=
\max\!\left(
\epsilon_{\mathrm{cg}},
\frac{\|R_{\mathrm{HJ}}\|}
{\|\partial_T S_{\mathrm{env}}\|+\|K_{\mathrm{env}}\|+\|V_{\mathrm{eff}}\|+\|Q_{\mathrm{env}}\|+\varepsilon},
\frac{\|\mathbf{j}_{\mathrm{mem}}\|}{\|\mathbf{j}_q\|+\varepsilon}
\right)
\le\epsilon_{\mathrm{env}}
$$

[View →](../../../../../equation-mapping.html#corpus-equation-3229e5449d3897a5)

This is a comparison residual, not a new ontology. If it fails, the wave function and Hamiltonian remain useful fitting charts for that window rather than an established quantum recovery.

The interface is closed only when:

- the Euler-Lagrange equations of the coarse action reproduce the effective envelope equation used in [pilot-wave-character](../../../../markdown/aaa/philosophy-history/theory-bridges/pilot-wave-character.md);
- the phase-amplitude chart reports $\mathcal{R}_{\mathrm{env}}$ rather than assuming the Schrödinger limit;
- memory contributions $\mathbf{j}_{\mathrm{mem}}$ remain explicit as controlled correction terms rather than hidden parameter absorbs.

### What the Effective Lagrangian Establishes

The exact achievement of this chapter is a set of admissibility and residual tests for candidate delayed actions and effective Hamiltonian charts. The displayed regularized action has not been shown to generate the canonical Master Equation because its complete variation still carries a constraint-derivative obstruction unless that term becomes a valid boundary contribution. Consequently, its energy, momentum, symplectic, quantization, gap, and spin constructions remain conditional recovery structures. They become derived only when one same-record calculation closes the variation, boundary, regulator, and branch residuals without importing an observer-level law as substrate input.

### References

- William Rowan Hamilton, “On a General Method in Dynamics,” *Philosophical Transactions of the Royal Society of London* 124 (1834): 247–308, [doi:10.1098/rstl.1834.0017](https://doi.org/10.1098/rstl.1834.0017).
- Erwin Madelung, “Quantentheorie in hydrodynamischer Form,” *Zeitschrift für Physik* 40 (1927): 322–326, [doi:10.1007/BF01400372](https://doi.org/10.1007/BF01400372).
- Emmy Noether, “Invariante Variationsprobleme,” *Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257, [original publication](https://eudml.org/doc/59024).
