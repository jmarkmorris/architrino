# Binary Dynamics

This chapter starts with the simplest possible assembly question: what happens when one electrino and one positrino try to stay together under delayed causal wakes? An [architrino](../foundations/architrino.md) is a primitive pointlike entity carrying one polarity; an electrino carries negative polarity and a positrino carries positive polarity. Each emits a causal wake, the expanding path-history record that can later intersect a receiver. The resulting motion is not ordinary central-force orbit mechanics because each architrino responds to the partner's emission event rather than to the partner's equal-time position.

That delay makes the binary the first serious test of the Master Equation. Partner hits already make the dynamics non-Markovian because the next acceleration depends on retained path history rather than on the instantaneous state alone. Self-hits add same-transmitter feedback and additional root branches. Branch birth, caustic onset, circular anti-damping, non-circular spiral hypotheses, and maximum-curvature analysis all appear here before they are used in larger Noether braid structures. Stability or attractor claims remain guessed unless an explicit retained-history certificate establishes them.

Read the chapter as a branch atlas, not as a single orbit story. The partner-only contribution shows why ordinary circular central-force intuition fails and already makes the dynamics path-history dependent. The self-hit records add same-transmitter feedback and new root branches. The maximum-curvature and spiral sections are candidate ways to control that delayed feedback, and each must close its own root, action, wake, and stability ledger before it can become an assembly building block.

Explicit evidence blocks use the corpus-wide labels `derived`, `measured`, `inferred`, and `guessed`. A derived statement follows from the declared circular or history-space equations on its stated chart. A measured statement names its instrument and domain. An inferred statement identifies the additional step beyond its premises. A guessed statement proposes an unproved mechanism or interpretation.

This chapter is the foundational precursor to [Planar (2D) Braid Assemblies](../noether-braid/2d-braid-assemblies.md), [Coincident-Midpoint Orthogonal-Axis Braid Dynamics](../noether-braid/zero-axial-offset-three-binary-dynamics-and-interpretation.md#zero-axial-offset-three-binary-dynamics-and-interpretation), [Three-Binary 4:2:1 Frequency Lock](../noether-braid/three-binary-4-2-1-frequency-lock.md), [Master Equation](master-equation.md), and the assembly-level [Noether Braid](../noether-braid/noether-braid.md). Planar (2D) Braid Assemblies carries the complete-root circular benchmark into balanced many-member rings while keeping their braid-taxonomy status explicit. The primitive-entity ontology in [Architrino](../foundations/architrino.md) points here once the discussion becomes a behavioral regime or assembly-stability mechanism.

## The Spiral Orbiting Binary and the Contraction Phase

An orbiting binary is the simplest candidate assembly, consisting of two architrinos of opposite polarity: an electrino and a positrino. With polarities $-\epsilon$ and $+\epsilon$, its net polarity is zero. This system is the first teaching case for delayed causal wakes, partner-hit motion, and the self-hit onset boundary; binding and stability are questions to be established rather than consequences of neutrality.

Consider the ideal case of a symmetric orbit in a universe with no other architrinos. In general, each architrino is subject to a superposition of external causal wake contributions from all other transmitters; the analysis below isolates the binary by setting those external contributions to zero.

Let the electrino be architrino 1 and the positrino be architrino 2.

-  **Positions:** $\mathbf X_1(T)$ and $\mathbf X_2(T)$
-  **Polarities:** $q_1 = -\epsilon$ and $q_2 = +\epsilon$

The motion of each architrino receives a contribution from the wake emitted by the other at a delayed time. The contribution to architrino 1 at absolute time $T$ is selected by the positrino's emission time $T_t$ through the causal condition
$$
\|\mathbf X_1(T) - \mathbf X_2(T_t)\| = c_f(T - T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-0d3a5068ed97efb1)

The partner acceleration contribution is attractive and points toward the positrino's emission position:
$$
\mathbf A_1(T) \propto -\hat{\mathbf{r}}_{21} = - \frac{\mathbf X_1(T) - \mathbf X_2(T_t)}{\|\mathbf X_1(T) - \mathbf X_2(T_t)\|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-02fabdc1ab817101)

The electrino's emissions govern the positrino's symmetric response through the corresponding partner equation.

On a history whose speed remains strictly below $c_f$, nontrivial self-hit roots are absent. At the equality boundary $\|\mathbf V\|=c_f$, a grazing or degenerate record requires separate treatment. In the strictly sub-field-speed partner-only regime, a constant-speed circular orbit is impossible because the attractive acceleration points to the partner's emission position rather than along the equal-time separation. The principal circular branch proves a sharper direction diagnostic: the partner line of action has a forward tangential projection, so the partner-only near-circular ledger is anti-damped rather than a contraction proof. This diagnostic is not a receiver-side acceleration-balance certificate. A logarithmic inward spiral can still be used as a separate non-circular ansatz or capture target, but its radial tightening must be certified by solving that branch chart with same-record transmitter-side acceleration weight; it is not implied by the principal circular sign.

The receiver-side reduction makes the direction test exact. The signed pitch $p=-\dot r/(r\omega)$ is positive while the binary spirals inward and negative while it spirals outward. The [closed spiral-direction flow](master-equation.md#closed-spiral-direction-flow) computes how that sign changes from the radial and azimuthal wake contributions.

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

[View →](../../../../equation-mapping.html#corpus-equation-76f4af57d07f67ed)

For the unlike-polarity pair, the acceleration is opposite the outward chord. Its kinematic angular-change direction is therefore
$$
-\mathbf r_{12}^{\mathrm{eq}}(T)\times\widehat{\mathbf r}_{12}(T;T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-d395058f3a923c57)

which is generically nonzero because the emission point differs from the equal-time partner position. This sign refers to a kinematic cross product; a physical angular-momentum account requires its kinetic and wake-history definitions. The standard central-force comparison uses the effective potential
$$
V_{\mathrm{eff}}(r)=V(r)+\frac{L^2}{2\mu r^2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-184fcbda3dfe0a02)

where $L$ is ordinary orbital angular momentum and $\mu$ is the reduced mass in the standard comparison. This expression cannot be imported as the binary's governing reduction. A conserved angular-momentum-like quantity, if present, must include the causal-wake history term that balances the delayed torque.

**Circular root-playback simplification for the sub-field partner contribution.** In units with $c_f=1$, the circular speed is $s=R\omega$. On the non-translating symmetric circular chart, the transmitter and receiver velocity projections on every retained chord are equal. If two points on the circle have angles $a$ and $b$, then
$$
\mathbf e_\theta(a)\cdot(\mathbf e_r(a)-\mathbf e_r(b))
=
\sin(a-b)
=
\mathbf e_\theta(b)\cdot(\mathbf e_r(a)-\mathbf e_r(b)).
$$

[View →](../../../../equation-mapping.html#corpus-equation-9ad3da309fb63960)

Thus $D_r=D_t$ and the signed root-playback derivative is one for every retained root on this chart. The acceleration weight is instead $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert=1/|J^t|$. The circular partner contribution gives
$$
T_p=
\frac{\kappa\epsilon^2}{4R^2}
\frac{\sin(\delta_p/2)}{\cos^2(\delta_p/2)J_p},
\qquad J_p=1+s\sin(\delta_p/2)>1,
\quad 0<\delta_p<\pi
$$

[View →](../../../../equation-mapping.html#corpus-equation-eae7bd168382c02e)

where $\delta_p$ is the partner delay angle. This is a canonical acceleration contribution only for the non-translating symmetric circular benchmark; deformed, translating, or non-circular histories must recompute the same-record $D_t$, $D_r$, and $W^{\mathrm{acc}}$ before any acceleration-balance conclusion is accepted.

-  The circular geometry gives a positive tangential acceleration contribution for the partner-only ledger.
-  The radial component points inward, but inward radial pull plus positive tangential work does not by itself prove a tightening spiral.

With the opposed-position symmetry specified below, the electrino and positrino paths are related by a rotation through $\pi$ about the fixed midpoint. If the branch begins as a radial fall or enters a non-circular capture basin, it may still contract, but that is a separate branch-history statement. Emission cadence and intrinsic per-wavefront amplitude remain constant, while the **received** acceleration is velocity-dependent because the causal-delay Jacobian compresses or dilates the causal flux along each active branch. For action or wake-history rates accumulated along a moving receiver path, the same root also carries the receiver-side factor $dT_{t,\ell}/dT=(c_f-\hat{\mathbf r}\cdot\mathbf V_i(T))/(c_f-\hat{\mathbf r}\cdot\mathbf V_j(T_{t,\ell}))$. The evolution is therefore driven by delay geometry, branch bunching, receiver-path sampling, and, once active, self-interaction.

As long as the complete relevant histories of both architrinos remain strictly below the wake propagation speed $c_f$, only partner roots contribute. The equality case is a separate grazing boundary rather than part of the regular partner-only chart. The total acceleration is then the partner contribution:
$$
\mathbf A_{1, \text{total}}(T) = \mathbf A_{1,2}(T) \quad \text{and} \quad \mathbf A_{2, \text{total}}(T) = \mathbf A_{2,1}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-341b78634c74be5b)

During this partner-only phase, the retained circular contribution has an inward radial component and a forward tangential work term. That combination is anti-damping: it accelerates the orbiting motion and prevents a partner-only constant-speed circle. Any sub-field-speed contraction claim must come from a certified non-circular branch, a capture basin, or an explicit finite-window wake-history account.

### Ideal Symmetric Spiral Ansatz

The ideal binary spiral is a symmetric logarithmic-spiral ansatz, distinct from the later circular benchmark. Its equal-time positions satisfy $\mathbf X_2(T)-\mathbf C=-(\mathbf X_1(T)-\mathbf C)$ about a fixed midpoint $\mathbf C$. In the orbital plane this is a rotation by $\pi$, which preserves orientation. It is not an orientation-reversing reflection, and the two spiral curves need not coincide.

This matters because the ideal spiral is a **transient, scale-similar contraction ansatz**, not a consequence of the principal circular calculation. Within a fixed velocity regime and fixed active-root ledger, the model assumes that the local acceleration geometry repeats after a scale change and phase advance: radii shrink by a common factor, speeds rise according to the same delayed-geometry rule, and the partner/self branch structure is symmetric between the two architrinos. When the trajectory crosses a threshold such as $\|\mathbf V\|=c_f$ or a higher root-birth boundary, that scale-similar description must be re-matched on a new branch chart.

By contrast, the maximum-curvature binary section studies a **uniform circular benchmark**: fixed $R$, fixed $s$, and a single circular path geometry used to compute closed-form delay angles, branch Jacobians, and per-hit acceleration components. That circular model is useful as a limiting or diagnostic case, and it gives the anti-damping obstruction that any non-circular contraction story must beat. The detailed non-circular benchmark for the symmetric logarithmic spiral belongs in [Master Equation](master-equation.md#symmetric-delayed-spiral-advanced-non-circular-benchmark); this chapter uses it only as the conceptual two-body entry point.

### Translating Binary Trace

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

[View →](../../../../equation-mapping.html#corpus-equation-d21026dd32a1ca98)

When $\mathbf{V}$ is parallel to $\mathbf{n}$, each architrino draws a constant-pitch helical trace with pitch $2\pi\|\mathbf{V}\|/\omega$ per binary cycle. At a tilted orientation, the absolute-history trace combines longitudinal pitch $2\pi|\mathbf{V}\cdot\mathbf{n}|/\omega$ with the transverse group-velocity component $\mathbf{V}-(\mathbf{V}\cdot\mathbf{n})\mathbf{n}$. This trace is a visualization and solver diagnostic, not a stability proof: the dynamical question is still whether the translated path-history ledger retains the same active causal roots, Jacobian floors, energy/action records, and branch identity.

### Collision-Free Single-Circle Winding Lemma

Let $M\ge 2$ continuous labeled worldlines remain on one fixed nondegenerate circle for a common labeled period $P>0$, with $\mathbf X_i(P)=\mathbf X_i(0)$ for every label and $\mathbf X_i(T)\ne\mathbf X_j(T)$ for every $i\ne j$ and every $T\in[0,P]$. Choose one orientation for the circle and continuous lifts $\theta_i:[0,P]\to\mathbb R$ of that common angular coordinate. Each label then has an integer signed winding number

$$
w_i=\frac{\theta_i(P)-\theta_i(0)}{2\pi}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-ceb41420e72a533c)

For a pair of labels, $\delta_{ij}=\theta_i-\theta_j$ is continuous and avoids $2\pi\mathbb Z$ because the paths never coincide. It therefore remains in one connected component of $\mathbb R\setminus2\pi\mathbb Z$. Both endpoint values lie in the same open interval of width $2\pi$, while

$$
\delta_{ij}(P)-\delta_{ij}(0)=2\pi(w_i-w_j).
$$

[View →](../../../../equation-mapping.html#corpus-equation-d983a9fef902c818)

The left side has magnitude less than $2\pi$ and the right side is an integer multiple of $2\pi$, so $w_i=w_j$. Hence every labeled architrino has the same signed net lap count and the same signed mean angular rate over the common period.

> Claim grade: derived. The lemma permits unequal instantaneous angular velocities, including temporary reversals, because it constrains only the net winding. It does not establish acceleration balance, retention, or stability. It excludes collisions or collision continuations, return only as an unlabeled set modulo permutation, a collapsed or changing circle, departure from the circle, and paths without a common labeled period. Falsifier: a continuous collision-free labeled common-period family on one fixed nondegenerate circle with unequal winding numbers would refute the result.

## Candidate Spiral Momentum Budget Across the Hinge

This subsection records a modeling hypothesis rather than a derived law. The desired closure would link the spiral path, the per-hit acceleration law, and the angular-momentum budget across the full velocity range. Below the wake speed, the binary feels only partner hits, and the principal circular branch has positive tangential work. A contraction ansatz must therefore explain how radial tightening survives that anti-damping record through non-circular geometry, wake-flux export, or a later multi-root ledger. The per-cycle gain parameter $\Delta L_c$ is only a provisional bookkeeping variable for that unresolved branch-history calculation.

**Branch-birth jump target:** a smooth doubling rule is too strong unless the active causal-root ledger stays unchanged. On a fixed signed branch chart $b(s)$, the per-cycle escaped angular-momentum entry should instead be written
$$
\Delta L_{\mathrm{cycle}}(s)
=
\sum_{\rho\in b(s)}
\ell_{\rho}^{\mathrm{esc}}(s),
$$

[View →](../../../../equation-mapping.html#corpus-equation-f9340e93e3880a6c)

Here $\rho$ ranges over the retained root records assigned an escaped angular-momentum entry by a separately constructed boundary account. A root birth changes the available entries, but does not by itself imply a discontinuity in the integrated cycle charge. If the pre-existing partner cycle account has equal one-sided limits, no other channel changes, and the new self contribution has an accepted finite limit, the proposed hinge balance reduces to
$$
\Delta L_{\mathrm{cycle}}(1^+)-\Delta L_{\mathrm{cycle}}(1^-)
=
\ell_{\mathrm{self},0}^{\mathrm{esc}}(1^+),
$$

[View →](../../../../equation-mapping.html#corpus-equation-c23a0717c77b6a1a)

The one-sided limits use the same finite-$\eta$ event prescription and cycle normalization. Equality of the new self export with the pre-hinge partner export is a separate hypothesis; no doubling rule follows from root count. To distinguish local acceleration from export, define the kinematic self angular increment
$$
\Delta\ell_{\mathrm{kin,self}}
=
\lim_{\eta\to0^+}\int_{T^-}^{T^+}
R(T)A_{\mathrm{self},0,\eta}^{\mathrm{tan}}(T)\,dT
$$

[View →](../../../../equation-mapping.html#corpus-equation-7e7f7eabed7564de)

when the declared transit has a finite regulator-independent limit. For a quadratic kinetic proxy, multiplication by $\mu_{\mathrm{arch}}$ gives the per-member mechanical angular increment. It is not automatically escaped angular momentum: an independent wake charge and conservation equation must relate the two accounts, with signs, endpoints, and both binary members included. If the limit fails, neither an accepted impulse nor a jump in the physical cycle charge has been established.

This section treats an exponential-in-angle spiral (logarithmic spiral) as a **modeling assumption** rather than a derived law. It sets the bookkeeping target: a path-history acceleration sum whose signed branch-birth increments and boundary wake fluxes yield the spiral contraction. Near $s=1^+$ the principal self branch approaches the coincident endpoint caustic displayed below, and the canonical acceleration weight is $W^{\mathrm{acc}}=1/|J_s|$. This is not a generic interior fold. Its divergent contribution requires an accepted event treatment.

## Circular Self-Hit Threshold at the Wake Speed

On the uniform circular chart, $\|\mathbf V\|=c_f$ is a branch threshold rather than a symmetry point. Strictly below it, a history that has always remained sub-field-speed has no nontrivial self-hit root. Strictly above it, the circular geometry admits a principal self branch. Equality is a grazing endpoint and requires its own event treatment. This result is branch-specific: uniform rectilinear motion at speed different from $c_f$ has no nontrivial self root, because its chord speed never equals $c_f$. A nonuniform straight history still requires the full root test. On the principal circular branch, with full delay angle $0<\delta_s<2\pi$, the self-delay equation is
$$
\delta_s = 2s\sin(\delta_s/2), \qquad s=\frac{\|\mathbf V\|}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-7af528a44359dc7c)

Writing $s=1+\mu$ with $\mu>0$ small, the principal root satisfies
$$
\delta_s \sim \sqrt{24\mu},
\qquad
\sin(\delta_s/2)\sim \sqrt{6\mu}
$$

[View →](../../../../equation-mapping.html#corpus-equation-3bc38b3b7bfc47bf)

The associated branch Jacobian is
$$
J_s = 1-s\cos(\delta_s/2)=1-\frac{\delta_s}{2}\cot(\delta_s/2)\sim 2\mu
$$

[View →](../../../../equation-mapping.html#corpus-equation-b3bf24b912c47c07)

The transmitter-side root-density diagnostics therefore scale as
$$
\frac{1}{\sin(\delta_s/2)|J_s|}\sim\frac{1}{2\sqrt6}\mu^{-3/2},
\qquad
\frac{1}{\sin^2(\delta_s/2)|J_s|}\sim\frac{1}{12}\mu^{-2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-f24fd137abed9a1c)

This is the first major consequence of the transmitter-side Jacobian: the hinge is not merely a change in root count but a genuine **caustic onset** for transmitter-emission density and action counting. On the non-translating symmetric circular chart the equal-projection lemma gives $D_r=D_t$, but $W^{\mathrm{acc}}=1/|J_s|$. The canonical self-hit acceleration components therefore scale as
$$
\frac{1}{\sin(\delta_s/2)|J_s|}\sim\frac{1}{2\sqrt6}\mu^{-3/2},
\qquad
\frac{1}{\sin^2(\delta_s/2)|J_s|}\sim\frac{1}{12}\mu^{-2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-c15fe92f2b57d467)

The principal self branch therefore has a non-integrable coincident-birth warning in the current analytic control. A formation history that crosses this boundary needs a finite continuation through the event. An all-time circle above wake speed can have ordinary self-hits at every phase without crossing the boundary.

## Self-Hit: Definition and Diagnostics

Partner delay already makes architrino dynamics path-history dependent. A self-hit adds same-transmitter feedback: an architrino receives a causal wake that it emitted earlier along its own worldline.

**Geometric condition (absolute coordinates):** For a given architrino with trajectory $\mathbf X(T)$, a self-hit event is a pair of times $(T_t, T_{\mathrm{hit}})$ with $T_{\mathrm{hit}} > T_t$ such that
$$
\|\mathbf X(T_{\mathrm{hit}}) - \mathbf X(T_t)\| = c_f (T_{\mathrm{hit}} - T_t)
$$

[View →](../../../../equation-mapping.html#corpus-equation-4c581ca6c1e9cf32)

and the architrino is the transmitter of the causal wake surface emitted at $T_t$.

**Terminology split:** Hit type is determined by **transmitter identity**. A **self-hit** has the same transmitter and receiver; a **partner hit** has a different transmitter and receiver. Root count is a separate question: either transmitter can contribute one active causal root or multiple active roots at the same reception time. Thus "self-hit" does not mean "multi-hit," and "partner hit" does not mean "single-hit."

**Dynamical role:**
- On any interval with strict sub-field-speed motion, self-hit is absent by the triangle-inequality root test, unless older path-history emissions from a prior super-field-speed interval remain active.
- As velocities exceed $c_f$ on curved histories, emitted causal wake surfaces can catch up with the transmitter's future positions, generating candidate nonlocal feedback and effective restoring or destabilizing accelerations depending on configuration.
- In generic trajectories, once an architrino has exceeded $c_f$ and emitted wakes in that regime, it can later slow below $c_f$ and still experience self-hits from those earlier emissions because the active record is non-Markovian.
- For binary and Noether braid assemblies, repeated outward self-hit contributions are candidate ingredients of a lower-radius barrier. Stable radii, frequencies, limit cycles, and attractors require separate tangential, radial, wake-boundary, and return-map closure.

For the circular-geometry details (principal angles, winding numbers, discrete self-hit branches), see **Setup and Notation (Symmetric Frame)** in **Maximum-Curvature Binary — Circular**.

## Post-Threshold Self-Hit Phase

Once the circular branch admits same-transmitter roots, the architrinos interact with their own earlier, repulsive wakes. The total acceleration on each architrino then becomes a superposition of attraction from its partner and self-repulsion. For the electrino:
$$
\mathbf A_{1, \text{total}}(T) = \mathbf A_{1,2}(T) + \mathbf A_{1,1}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-9a69dd9bee7ee82e)

In the circular benchmark, the principal self-hit branch ($m=0$) becomes available only on the super-field-speed side; at higher speeds, additional self-hit and partner-hit roots can turn on (see **Root Multiplicity vs. Speed**). The new self-repulsive term, $\mathbf A_{1,1}(T)$, grows rapidly as the path curvature increases and changes the tangential ledger. On the same-sheet principal chart that tangential contribution is forward; in the full signed ledger, older sheets can contribute with the opposite tangential sign. This post-threshold phase is therefore a branch-certificate target, not a generic tightening law: any radial arrest or continued contraction must be decided by the signed multi-root ledger, wake-history accounting, and stability certificate described below.

## Maximum-Curvature Binary — Circular

The circular acceleration components use the transmitter-side weight $W^{\mathrm{acc}}=c_f/\lvert D_t\rvert$. On the unregularized circular chart, a numerical scan locates balance points, and a separate interval proof establishes an exact periodic history at the first listed speed.

Once self-hit turns on, the natural question is whether the dynamics converge to a limiting curvature. The candidate limit is called the **maximum-curvature binary (MCB)**. This section collects the circular two-body self-hit analysis, including delay geometry, acceleration components, and the criteria a later stability calculation must satisfy. It does not establish an MCB attractor.

For a proposed MCB in a finite-width wake model, stability analysis requires a well-posed state-dependent delay system at fixed width $\eta>0$. Extending that analysis to $\eta\to0$ requires a separate limit argument. The formal state-space framework appears in **State Space and Well-Posedness of the Two-Body Delay System**. The instability result for the exact circle instead follows directly on its ordinary-root chart under the unchanged equation.

The section characterizes a circular, constant-speed, constant-radius ansatz for two opposite-polarity architrinos and asks where curvature $1/R$ is maximized. It uses normalized wake-speed units with $c_f=1$ and the canonical delayed per-hit law with radial line of action and transmitter-side acceleration weight.

The geometric question is whether an opposite-polarity pair can trace a smallest-radius steady circle when its only acceleration contributions come from delayed partner and self hits. In the canonical law, each retained hit carries $c_f/|D_t|$ as its acceleration weight and $D_r/D_t$ separately for root playback.

### Foundational Context (Ontological Clarification)

#### The Maximum-Curvature Binary (MCB) as Fundamental Unit

The architecture hypothesizes that the **maximum-curvature binary (MCB)** would be reachable first by one declared persistent binary index of a candidate Noether braid. On the super-field-speed circular chart, certified same-transmitter roots supply outward radial contributions but do not by themselves establish a lower-radius barrier; centripetal and tangential closure must come from the complete signed ledger. This mechanism does not by itself assign a braid-taxonomy member. If the branch is certified as a stable and reproducible attractor, it would supply candidate **fundamental physical units** (length and time); see **Emergent Properties and Measurement Standards** below for the explicit definitions.

**Universal cap target:** a stable circular branch provides a local candidate radius and speed. A unique global curvature cap additionally requires comparison with every admitted circular and noncircular binary family, including other attractors and their basins. Local attraction and reproducibility alone do not exclude a smaller-radius branch.

If realized, the MCB radius $r_{\text{min}}$ is expected to be determined by the balance of:
1. opposite-polarity causal-wake attraction, with the stripped inverse-square surrogate scaling as $\epsilon^2/r^2$,
2. self-hit repulsion (non-Markovian feedback when same-transmitter roots exist; super-field-speed circular history is the relevant branch),
3. the inward acceleration required by the circular kinematics.

The architecture requires more than an isolated periodic solution: it hypothesizes a robust MCB attractor. After the neutral time-shift direction and any exact symmetry directions are quotiented, the nontrivial Floquet multipliers must lie strictly inside the unit circle, and the basin must have nonzero measure under a declared preparation measure. Neutrality or instability would reject the MCB as the attractor used by the candidate orthogonal-axis three-binary ladder; it would not by itself authorize an undeclared change to the interaction law.

> Claim grade: guessed for MCB attractor status. Falsifier: absence of a full-vector circular balance, a nontrivial Floquet multiplier on or outside the unit circle, or a zero-measure basin under the declared preparation would reject the attractor claim.

### Setup and Notation (Symmetric Frame)

- **Two architrinos** with polarity bookkeeping labels $q_1 = -\epsilon$ and $q_2 = +\epsilon$ (where $\epsilon = |e|/6$).
- **Equal-time positions** (in absolute time $T$) are diametrically opposite on a circle of radius $R$ about the midpoint.
- **Uniform circular motion**: Angular speed $\omega$, constant tangential speed $s = R\omega$.
- **Non-translating binary**: Circle center (midpoint) is fixed in Euclidean 3D space; no net translation.

### Translating Binary Handoff to Lorentz Closure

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

[View →](../../../../equation-mapping.html#corpus-equation-116ae71707d08388)

where $\boldsymbol{\rho}_0$ is the circular branch studied here and $\boldsymbol{\rho}_u$ is the deformed periodic orbit, if it exists, on the retained moving branch chart.

This is a direct delayed-root calculation, not a coordinate boost imposed on the answer. The root equations must be solved again with the transmitter positions, transmitter velocities, partner-hit records, self-hit records, and Jacobian factors evaluated on the translating history. The decisive outputs are the moving period $P_u$ and the projected size ratio $L_{\parallel}(u)/L_{\perp}(u)$. In primitive units the Lorentz target is
$$
\frac{P_u}{P_0}=\gamma_f(u),
\qquad
\frac{L_{\parallel}(u)}{L_{\perp}(u)}=\frac{1}{\gamma_f(u)},
\qquad
\gamma_f(u)=\left(1-\frac{u^2}{c_f^2}\right)^{-1/2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-ed308a8866ffe052)

Here $P_0$ is the reference cycle period of the same declared clock branch.

The exact residual definitions and Theorem G role are recorded in [Lorentz Kinematics](../spacetime/lorentz-kinematics.md#translating-binary-benchmark). A Lorentzian result would make the two-body branch the first derived substrate clock. A non-Lorentzian residual would be equally informative because it would identify the first place where the primitive two-body kernel pressures the larger Lorentz-closure program.

Two conditional results constrain this handoff without producing a moving branch. First, for the exactly circular planar rest record, full spatial equivariance, global polarity-reversal invariance, smooth group velocity dependence, and local branch uniqueness modulo center and phase imply $P(\mathbf u)=P(-\mathbf u)$, so the first-order period coefficient vanishes. This fails as a branch statement if the symmetry exchanges two inequivalent moving branches, the rest record is chiral or nonplanar, or the retained-history rule distinguishes group velocity directions.

Second, no real linear map of the restricted form

$$
T'=\alpha T+\lambda x_\parallel,
\qquad
x_\parallel'=\frac{x_\parallel}{\gamma_f}+\beta T,
\qquad
\mathbf x_\perp'=\mathbf x_\perp
$$

[View →](../../../../equation-mapping.html#corpus-equation-ec622d7b2b0d86e0)

preserves every causal-root quadratic at nonzero group velocity, because coefficient matching requires $c_f^2\lambda^2=\gamma_f^{-2}-1=-u^2/c_f^2<0$. This is an exact no-go only for that complete map class; a wider class that also changes transverse lengths lies outside the claim. Neither result is evidence that a translating branch exists.

Symmetry therefore removes one inexpensive linear-period test, and the restricted map cannot manufacture the desired branch. The delayed dynamics still has to find or reject the branch directly.

The moving-branch test also requires root retention. Write $\mathbf X_i(T)=uT\hat{\mathbf e}+\boldsymbol\rho_i(T)$. For a receiver ahead of its transmitter in the co-moving history, assume $\hat{\mathbf e}\cdot[\boldsymbol\rho_i(T)-\boldsymbol\rho_j(T-\Delta)]\ge d_{\min}>0$. Projecting the causal chord onto $\hat{\mathbf e}$ gives $(c_f-u)\Delta\ge d_{\min}$, hence for $0\le u<c_f$,
$$
\Delta_{\mathrm{forward}}(u)\geq \frac{d_{\min}}{c_f-u}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-bfe09dc75a000d92)

This divergence is stronger than the Lorentz factor divergence,
$$
\gamma_f(u)\sim\sqrt{\frac{c_f}{2}}\,(c_f-u)^{-1/2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4b089642eac934b5)

as $u\to c_f^-$, provided the leading separation floor stays uniformly positive. If the moving branch shrinks that floor, the delay bound must be reevaluated with its actual $u$ dependence. Showing a stretched period alone does not establish retention of the forward root. One diagnostic is
$$
\mathcal{R}_{\mathrm{Lor\text{-}root}}(u)
=
\frac{\Delta_{\mathrm{forward}}(u)/P_u}
{M_b^{\mathrm{mem}}(u)+\epsilon_h},
\qquad
M_b^{\mathrm{mem}}(u)=\frac{h_b^{\mathrm{lock}}(u)}{P_u},
$$

[View →](../../../../equation-mapping.html#corpus-equation-e324194a02a56819)

where $h_b^{\mathrm{lock}}$ is the declared retained-history depth of the moving branch and $\epsilon_h>0$ is a fixed normalization floor. If this residual diverges on the finite-$\eta$ moving chart, the two-body branch has run out of retained causal roots before it has derived Lorentz closure; the handoff must then move to a Noether-sea or larger assembly response rather than being booked as a bare-binary result.

For the more restrictive chasing-root asymptotics $r\sim c_fd_{\min}/(c_f-u)$ and $D_t\sim c_f-u$, the companion contribution scales as

$$
\frac{1}{r^2}\frac{c_f}{|D_t|}
\sim
\frac{c_f-u}{c_fd_{\min}^2}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-e96c7e69227c7e82)

Under those asymptotics the hit weakens linearly while its delay diverges. Smoothness and $D_t\ne0$ alone do not establish either estimate. A finite history boundary can remove a weak root discontinuously. This calculation fixes neither the branch period nor a physical memory law, and a different approach to a transmitter fold requires its own asymptotics.

An older forward hit can become weaker while remaining necessary to the declared ledger. Losing it at a finite window is a separate boundary event.

The branch-qualified symbol matters: $h_b^{\mathrm{lock}}$ is the measured retained-history depth of this locked moving branch, whereas bare $h$ later denotes a generic history-space horizon. A translating-branch certificate must report $h_b^{\mathrm{lock}}$ rather than silently substituting the generic horizon.

For fixed positive $d_{\min}$ and retained depth $h_b^{\mathrm{lock}}$, requiring $\Delta<h_b^{\mathrm{lock}}$ gives the necessary speed bound $u<u_{\mathrm{crit}}$, where
$$
u_{\mathrm{crit}}
=
c_f-\frac{d_{\min}}{h_b^{\mathrm{lock}}},
$$

[View →](../../../../equation-mapping.html#corpus-equation-a12c1a15fd910bca)

This is an exclusion bound, not the exact first exit speed. At or above it, the required root cannot remain inside the strict memory window; below it, retention still needs the actual delay. For example, with $c_f=1$, stationary separation $(1,3,0)$ has forward floor one but delay $\sqrt{10}$, so a depth of two already misses the root despite satisfying the speed bound. The [Master Equation starvation result](master-equation.md#delay-map-theorem-pack-formalized) separates this memory-boundary event from an interior fold.

Let $C_i(T_t)$ denote a wake emitted by member $i$. For the circle, the full delay angle is $\phi=\omega\Delta>0$. Each root has its own $\phi$; the full equations are $\phi=2s|\sin(\phi/2)|$ for self hits and $\phi=2s|\cos(\phi/2)|$ for partner hits. Reduced angles and winding labels describe these roots locally but do not generate all of them by adding $2\pi m$ to one common principal root.

#### Phase Angles and Delays

In the following principal positive-sheet formulas, $\delta_s\in(0,\pi]$ and $\delta_p\in(0,\pi)$ are full delay angles. The self chart covers $1<s\le\pi/2$; continuation beyond it uses the signed atlas below. The chord formulas in this subsection apply on these domains:
- **Self** (same architrino): Current position -> its own past emission position that hits "now."
  - Causal delay: $\Delta_s$; angular separation: $\delta_s = \omega \Delta_s$.
  - Chord length: $r_s = 2R \sin(\delta_s / 2)$.
 
- **Partner** (other architrino): Current position -> partner's past emission position that hits "now."
  - Causal delay: $\Delta_p$; angular separation: $\delta_p = \omega \Delta_p$.
  - Chord length: $r_p = 2R \cos(\delta_p / 2)$.

#### Causal-Time Constraints in Normalized Field-Speed Units

For a signal to travel from emission point to reception point:
$$
r = c_f \cdot \Delta \quad \Rightarrow \quad r = \Delta \quad \text{(in units where } c_f = 1\text{)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-5d72250b685366bf)

This yields two delay equations:

1. **Self-hit**:
  $$
  \delta_s = \omega \Delta_s = \omega \cdot r_s = \omega \cdot 2R \sin(\delta_s / 2) = 2s \sin(\delta_s / 2)
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-679084cba0182b7a)

2. **Partner hit**:
  $$
  \delta_p = \omega \Delta_p = \omega \cdot r_p = \omega \cdot 2R \cos(\delta_p / 2) = 2s \cos(\delta_p / 2)
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-c0098e33ef4500fd)

These equations determine the principal positive-sheet roots on the stated domains. The full absolute-chord equations determine every older root and the continued principal self root.

**Circular-branch threshold**: On this uniform circular branch, self-hit roots exist only when $s > 1$ (i.e., $\|\mathbf V\| > c_f$). For $s \le 1$, no self-hit roots occur on the circular chart. This is a branch-specific root result, not a general speed-only criterion for arbitrary histories.

---

#### Principal Partner-Root Certificate

For the partner branch, write the full delay angle as
$$
\phi=\omega\Delta
$$

[View →](../../../../equation-mapping.html#corpus-equation-f2f257da55db47df)

and the chapter speed ratio as
$$
\beta_f=\frac{\omega R}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-19e481375424b42f)

In this non-translating circular certificate, $\beta_f$ is the same speed ratio denoted $s$ elsewhere in the chapter. The principal partner-root equation is
$$
2\beta_f\cos\frac{\phi}{2}=\phi,
\qquad
0<\phi<\pi
$$

[View →](../../../../equation-mapping.html#corpus-equation-dd3c84cc0800fa6e)

The function $F(\phi)=2\beta_f\cos(\phi/2)-\phi$ satisfies $F(0)=2\beta_f>0$, $F(\pi)=-\pi$, and
$$
F'(\phi)=-\beta_f\sin\frac{\phi}{2}-1<0
$$

[View →](../../../../equation-mapping.html#corpus-equation-ca2a51f9363e76b5)

on $(0,\pi)$. Therefore the principal partner root exists and is unique for every $\beta_f>0$.

The same conclusion gives a derived transversality floor. On the principal partner branch,
$$
J_p=1+\beta_f\sin\frac{\phi}{2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-c58a6a7553be6587)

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

[View →](../../../../equation-mapping.html#corpus-equation-03f0682d60a16f1c)

This floor is not an admissibility parameter for the principal branch; it is a computed property of the circular geometry. It certifies that the simple-root chart cannot fail by partner-root tangency on the principal partner branch.

The instantaneous radial-balance equation is also closed form. Setting the inward partner radial acceleration equal to the required centripetal acceleration gives
$$
\frac{\beta_f^2c_f^2}{R}
=
\frac{\kappa\epsilon^2}
{4R^2\cos(\phi/2)J_p}
$$

[View →](../../../../equation-mapping.html#corpus-equation-0d4201e774ca3534)

and therefore, with $R_*=\kappa\epsilon^2/c_f^2$,
$$
\frac{R}{R_*}
=
\frac{1}
{4\beta_f^2\cos(\phi/2)J_p}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4fad02f6365fca11)

As $\beta_f\to0$, the root satisfies $\phi\sim2\beta_f$, and the balance reduces to
$$
\omega^2R^3=\frac{\kappa\epsilon^2}{4}
$$

[View →](../../../../equation-mapping.html#corpus-equation-874ac7b8086a1de5)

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

[View →](../../../../equation-mapping.html#corpus-equation-f18f2f353f33b583)

and the instantaneous work rate satisfies $A_\theta^{(\mathrm{part})}R\omega>0$. Thus the principal branch has positive tangential work in the partner-only circular reduction: it gives the radial family above, but it also pumps tangential energy. A constant-speed circular binary therefore requires a signed multi-root tangential residual
$$
\sum_{T_t\in\mathcal{C}_{12}(T)}A_\theta^{(12)}(T;T_t)
+
\sum_{T_t\in\mathcal{C}_{11}(T)}A_\theta^{(11)}(T;T_t)
=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-6d474b13a9ba4ecb)

pointwise on the complete acceleration ledger. A wake-energy balance is an additional requirement and cannot cancel acceleration unless an actual extra interaction contributes the corresponding term to the same EOM. The self-hit barrier candidate therefore lies above the circular self threshold, while its tangential balance remains an independent condition.

Additional partner roots are not speculative. The full delay-angle equation is
$$
\phi=2\beta_f\left|\cos\frac{\phi}{2}\right|,
\qquad
\phi>0,
$$

[View →](../../../../equation-mapping.html#corpus-equation-3e24b4ed75e3a368)

and the retained ledger must record the sheet sign
$$
\sigma_p=\operatorname{sign}\!\left(\cos\frac{\phi}{2}\right).
$$

[View →](../../../../equation-mapping.html#corpus-equation-5e86613c4eaf9f85)

Positive-cosine and negative-cosine windows both contain admissible partner sheets. The principal root lies on the positive sheet in $(0,\pi)$. Higher positive-sheet pairs appear when the corresponding window maximum reaches zero:
$$
\sqrt{\beta_f^2-1}
+
\arcsin\frac{1}{\beta_f}
=
2\pi k
$$

[View →](../../../../equation-mapping.html#corpus-equation-1b5263e714814f61)

for $k\ge1$. At equality the two roots are born at a tangency; above it they thicken the partner-hit ledger. Negative-sheet partner roots are represented by $\phi=2\pi m-\alpha_p$ in the signed-sheet notation below. The first such branch is born at the minimum of
$$
\beta_-(\alpha_p)
=
\frac{2\pi-\alpha_p}{2\cos(\alpha_p/2)},
\qquad
0<\alpha_p<\pi,
$$

[View →](../../../../equation-mapping.html#corpus-equation-f5b62cfd3e5010ef)

whose tangency condition is $\tan(\alpha_p/2)=2/(2\pi-\alpha_p)$. It carries the opposite tangential sign. The root census is therefore a computed signed branch diagram rather than a positive-window-only conjecture.

#### Signed Root Census and Speed Ladder

**Root**: An emission time $T_t < T_r$ (from either self or partner) that satisfies the causal constraint $r = c_f (T_r - T_t)$ and produces a hit at reception time $T_r$.

**Integer-indexed older roots (winding numbers)**:

On a positive orientation sheet, reduced angles $\tilde\delta_s\in(0,\pi]$ and $\tilde\delta_p\in[0,\pi)$ determine chord geometry. An older partner root may have $\tilde\delta_p=0$ with winding $m\ge1$: its chord is the diameter, not a coincidence. The principal partner root has strictly positive reduced angle. Every angle must carry its root index; two roots can occur within one $(m,\sigma)$ window.

The positive-sheet equations are

- **Self**: 
 $$
 \delta_s(m) = \tilde{\delta}_s + 2\pi m = 2s \sin(\tilde{\delta}_s / 2), \quad m = 0, 1, 2, \dots
 $$

 [View →](../../../../equation-mapping.html#corpus-equation-6b3508d6d529e695)
 
- **Partner**: 
 $$
 \delta_p(m) = \tilde{\delta}_p + 2\pi m = 2s \cos(\tilde{\delta}_p / 2), \quad m = 0, 1, 2, \dots
 $$

 [View →](../../../../equation-mapping.html#corpus-equation-d24b00d3b8013558)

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

[View →](../../../../equation-mapping.html#corpus-equation-4b8936a3ab67cdda)

Here $k$ enumerates distinct roots in a window, ordered by full delay. The signed circular equations are
$$
2\pi m+\sigma\alpha_s=2s\sin(\alpha_s/2),
\qquad
2\pi m+\sigma\alpha_p=2s\cos(\alpha_p/2)
$$

[View →](../../../../equation-mapping.html#corpus-equation-5cbb5c55957b27ff)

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

[View →](../../../../equation-mapping.html#corpus-equation-9221dccabe0a9274)

The first negative self sheet, $m=1,\sigma=-1$, obeys
$$
2\pi-\alpha=2s\sin(\alpha/2)
$$

[View →](../../../../equation-mapping.html#corpus-equation-ff6bb373ed56f825)

and is the continuation of the principal self root above $s=\pi/2$. At the shared endpoint, a wake crosses the diameter $2R$ while the transmitter travels half a circumference, giving $s=\pi/2$ and $J_s=1$. The root count does not change. Its tangential projection is negative above this value. Below it, the complete circular ledger contains only positive tangential contributions, including the strictly positive principal partner contribution. Consequently:

> Derived on the complete unregularized circular chart: no isolated constant-speed circular binary closes for $0<s\le\pi/2$. The principal partner contribution is strictly positive; the sole self contribution, when present, is nonnegative. The equality endpoint is regular for the noncoincident self root. This conclusion does not cover noncircular histories or additional interactions.

The root equations and positive principal-partner term supply this sign proof. A negative root contribution or a zero complete tangential sum on this same domain would falsify it. Energy exported through the boundary cannot change that kinematic requirement without a corresponding acceleration in the EOM.

Above $\pi/2$, signed tangential cancellation becomes possible. A uniform circular history solves the Master Equation when the complete sum vanishes tangentially and supplies the required inward radial acceleration at every phase. A conserved energy for that history requires its own derivation.

---

### Per-Hit Directions and Acceleration Components

#### Local Coordinate Frame at Receiver

- **Radial outward**: $\hat{e}_r$ (from rotation center toward receiver).
- **Tangential**: $\hat{e}_t$ (direction of motion along circle).

#### Unit Directions from Emission to Reception

**Self-hit**:
$$
\hat{u}_s = \sin(\delta_s / 2) \, \hat{e}_r + \cos(\delta_s / 2) \, \hat{e}_t
$$

[View →](../../../../equation-mapping.html#corpus-equation-d528317cc5516f91)

**Partner hit** (geometric chord across circle):
$$
\hat{u}_p = \cos(\delta_p / 2) \, \hat{e}_r - \sin(\delta_p / 2) \, \hat{e}_t
$$

[View →](../../../../equation-mapping.html#corpus-equation-999fc8e5bd526ce2)

#### Canonical Per-Hit Accelerations

Using the delayed law with line-of-action direction and transmitter-side acceleration weight (where $\kappa$ is a coupling constant and $\epsilon = |e|/6$), define the same-root factors

$$
W_s^{\mathrm{acc}}=\frac{c_f}{|D_{t,s}|},
\qquad
W_p^{\mathrm{acc}}=\frac{c_f}{|D_{t,p}|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-345420b59d5b4f34)

The canonical per-hit acceleration contributions are

$$
\mathbf A_s = +\kappa \epsilon^2 \frac{W_s^{\mathrm{acc}}}{r_s^2} \hat{u}_s,
\qquad
\mathbf A_p = -\kappa \epsilon^2 \frac{W_p^{\mathrm{acc}}}{r_p^2} \hat{u}_p.
$$

[View →](../../../../equation-mapping.html#corpus-equation-8283dd3ffa815b21)

On the non-translating circular chart, $D_r=D_t$ on each retained chord, so root playback is one. The following principal positive-sheet expressions use $W_s^{\mathrm{acc}}=1/|J_s|$ and $W_p^{\mathrm{acc}}=1/J_p$ with $J_p>0$. For all signed sheets the denominator is $|J_p|$, and directions use the signed reduced angles as specified in the full branch packet.

$$
\mathbf A_s = +\kappa \epsilon^2 \frac{1}{r_s^2|J_s|} \hat{u}_s,
\qquad
\mathbf A_p = -\kappa \epsilon^2 \frac{1}{r_p^2J_p} \hat{u}_p.
$$

[View →](../../../../equation-mapping.html#corpus-equation-46fc98c0ea86dc48)

The transmitter-side factors remain the root-density and transversality diagnostics:

$$
J_s \equiv 1-\frac{\mathbf V_{\text{self}}(T_t)\cdot \hat{u}_s}{c_f},
\qquad
J_p \equiv 1-\frac{\mathbf V_{\text{partner}}(T_t)\cdot \hat{u}_p}{c_f}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-222a78eb8bf4caf1)

---

#### Explicit Circular Jacobians

For the symmetric circular geometry, the transmitter velocities can be resolved exactly against the line-of-action directions:
$$
\mathbf V_{\text{self}}(T_t)\cdot \hat{u}_s = s\cos(\delta_s/2),
\qquad
\mathbf V_{\text{partner}}(T_t)\cdot \hat{u}_p = -s\sin(\delta_p/2)
$$

[View →](../../../../equation-mapping.html#corpus-equation-3f67145e70534eba)

Hence the branch Jacobians reduce to
$$
J_s = 1-s\cos(\delta_s/2),
\qquad
J_p = 1+s\sin(\delta_p/2)
$$

[View →](../../../../equation-mapping.html#corpus-equation-a1fa1ea81d573082)

Using the delay constraints gives equivalent forms
$$
J_s = 1-\frac{\delta_s}{2}\cot(\delta_s/2),
\qquad
J_p = 1+\frac{\delta_p}{2}\tan(\delta_p/2)
$$

[View →](../../../../equation-mapping.html#corpus-equation-e20a3822a1516ea4)

These formulas make the transmitter-side transversality asymmetry between the two branch types explicit:

- The principal positive partner branch has $J_p>1$. A negative partner sheet has $J_p=1-s\sin(\alpha_p/2)$, which can be negative or approach zero. Its acceleration uses $|J_p|$.
- The self branch can satisfy $J_s \to 0^+$, producing the causal bunching that sharpens self-hit into a null-separatrix wall for root density, action counting, and finite-$\eta$ branch certification.

---

#### Transmitter-Side Radial and Tangential Diagnostics

Define **inward radial** as positive (toward center) and **tangential** as positive in direction of motion.

These are canonical per-hit acceleration components on the stated principal positive circular chart: the root geometry and transmitter weight have already been included. A translating or deformed history must recompute them. The displayed net rows include one partner and one self root only; the full ledger sums all active roots and their signed directions.

**Chord lengths**:
$$
r_s = 2R \sin(\delta_s / 2), \quad r_p = 2R \cos(\delta_p / 2)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2aa860050763be5e)

**Inward radial diagnostic components**:

- **Self** (repulsive -> outward -> negative):
 $$
	 A_{s,\text{rad}}^{t} = -\kappa \epsilon^2 \frac{\sin(\delta_s / 2)}{r_s^2\,|J_s|} = -\frac{\kappa \epsilon^2}{4R^2 \sin(\delta_s / 2)\,|J_s|}
 $$

 [View →](../../../../equation-mapping.html#corpus-equation-ec403851e72cedfe)

- **Partner** (attractive -> inward -> positive):
 $$
	 A_{p,\text{rad}}^{t} = +\kappa \epsilon^2 \frac{\cos(\delta_p / 2)}{r_p^2\,|J_p|} = +\frac{\kappa \epsilon^2}{4R^2 \cos(\delta_p / 2)\,|J_p|}
 $$

 [View →](../../../../equation-mapping.html#corpus-equation-3aa80ae0062942b8)

**Net inward radial diagnostic**:
$$
A_{\text{rad}}^{t} = \frac{\kappa \epsilon^2}{4R^2} \left( \frac{1}{\cos(\delta_p / 2)\,|J_p|} - \frac{1}{\sin(\delta_s / 2)\,|J_s|} \right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-49d425561ed2044a)

**Tangential diagnostic components**:

- **Self**:
 $$
	 T_s^{t} = +\kappa \epsilon^2 \frac{\cos(\delta_s / 2)}{r_s^2\,|J_s|} = \frac{\kappa \epsilon^2 \cos(\delta_s / 2)}{4R^2 \sin^2(\delta_s / 2)\,|J_s|}
 $$

 [View →](../../../../equation-mapping.html#corpus-equation-9b5af381c8c1e16e)

- **Partner**:
 $$
	 T_p^{t} = +\kappa \epsilon^2 \frac{\sin(\delta_p / 2)}{r_p^2\,|J_p|} = \frac{\kappa \epsilon^2 \sin(\delta_p / 2)}{4R^2 \cos^2(\delta_p / 2)\,|J_p|}
 $$

 [View →](../../../../equation-mapping.html#corpus-equation-84fa67ffb7a47f8f)

**Net tangential diagnostic**:
$$
T^{t} = T_s^{t} + T_p^{t}
$$

[View →](../../../../equation-mapping.html#corpus-equation-2a5247be966ed03d)

---

#### Sub-Field-Speed Simplification

When $s \le 1$, self-hits do not occur ($\delta_s$ has no solution). Only the partner contributes to this transmitter-side diagnostic:

$$
T^{t}(s \le 1) = T_p^{t} = \frac{\kappa \epsilon^2}{4R^2} \frac{\sin(\delta_p / 2)}{\cos^2(\delta_p / 2)\,|J_p|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-1d7442a967d9b4c9)

Using the delay relation $\delta_p = 2s \cos(\delta_p / 2)$:

$$
T^{t}(s \le 1) = \frac{\kappa \epsilon^2 s^2}{R^2} \frac{\sin(\delta_p / 2)}{\delta_p^2\,|J_p|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-7e6136bf8133adc8)

Because $J_p = 1+s\sin(\delta_p/2) > 1$, the transmitter-side delay geometry weakens the canonical contribution relative to a stripped inverse-square surrogate by the factor $1/J_p$. Its tangential sign remains positive. For $s\le1$, the full signed census contains only this principal partner root: no self root, older positive partner root, or negative sheet is active. A particle-only constant-speed circular orbit is therefore excluded on the full circular root ledger throughout the sub-field-speed regime. A causal retained-history account is still required for any broader conservation claim.

---

### Requirements for True Circular Orbit (Working Hypothesis)

For uniform circular motion at fixed radius $R$ and constant speed $s$:

1. **Receiver-side centripetal balance**:
  $$
A_{\mathrm{rad}}^{\mathrm{tot}}(T)=\frac{s^2}{R},
\qquad A_{\mathrm{tan}}^{\mathrm{tot}}(T)=0\quad\text{for every }T
$$

  [View →](../../../../equation-mapping.html#corpus-equation-a0642be4451c6de4)

2. **Finite-window energy balance**:
  $$
\left\langle\frac{d}{dT}\left(K_\mu+E_{\mathrm{wake},W}\right)\right\rangle_W
+\left\langle\Phi_{\mathrm{wake},\partial W}\right\rangle_W=0
$$

  [View →](../../../../equation-mapping.html#corpus-equation-26557bc502288453)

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

  [View →](../../../../equation-mapping.html#corpus-equation-9ad8965a858b7e5b)

  For a circular constant-speed benchmark, $\mathbf V_i$ is tangent to the orbit and the radial record does no instantaneous work, so
  $$
\left\langle P_{b,\mathrm{work}}^{(\eta)}\right\rangle_{P_b}
=\mu_{\mathrm{arch}}s_b\sum_{i=1}^{2}
\left\langle A_{i,b}^{\mathrm{tan}}\right\rangle_{P_b}
$$

  [View →](../../../../equation-mapping.html#corpus-equation-7fb3fe13d2d79f07)

  for the quadratic proxy, with $A_{i,b}^{\mathrm{tan}}$ the per-member component. Equal symmetric components give twice the single-member power. A physical constant-speed circle has zero total tangential acceleration on each member, not merely zero cycle average. For a general kinetic scalar, replace the coefficient inside the member sum by its work-power factor $\mu_K(\|\mathbf V_i\|)$; this factor is not physical architrino mass.

---

#### Tangential Drive and Wake Escapement

**Theorem (Same-sheet no-go for constant-speed circular orbit in the bare two-body kernel).** In the symmetric, non-translating circular binary with canonical delayed radial acceleration contributions only, and with active roots restricted to the same-sheet principal branch chart defined above, the net tangential acceleration is strictly positive whenever at least one causal root contributes.

$$
T_{\mathrm{net}}
=
\sum_{m\in\mathcal{M}_p} w_{p,m} T_{p,m}
\;+\;
\sum_{m\in\mathcal{M}_s} w_{s,m} T_{s,m}
>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-ed91b29f8aba3607)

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

[View →](../../../../equation-mapping.html#corpus-equation-5c31b988a2090bd0)

and for any active self branch (when present),
$$
T_{s,m}
=
\frac{\kappa\epsilon^2}{4R^2}
\frac{\cos(\tilde{\delta}_{s,m}/2)}{\sin^2(\tilde{\delta}_{s,m}/2)}
\ge0,
\qquad \tilde{\delta}_{s,m}\in(0,\pi]
$$

[View →](../../../../equation-mapping.html#corpus-equation-cd922f4c09761daf)

The sign is branch-invariant on this same-sheet chart because winding changes timing, not chord orientation. Therefore each summand in $T_{\mathrm{net}}$ is nonnegative. The always-present principal partner root is strictly positive, including when a self branch sits at its endpoint with zero tangential projection. Hence $T_{\mathrm{net}}>0$ on the certified chart. $\square$

**Corollary.**  
Within the positive-sheet bare two-body kernel, exact constant-speed circular motion is impossible because the total tangential acceleration is positive. Signed roots or additional physical interactions may alter that sum. A wake boundary charge can complete energy accounting, but cannot rescue the circle by bookkeeping alone.

**Interpretation.** The positive tangential component is not merely an obstruction to be erased. In a finite local window, partner and self wakes are continually emitted while only a subset of their causal wake surfaces later hit a local receiver. A local binary can be called conservative only if the retained causal wake state, its boundary exchange, and the active-root record close energy, momentum, and angular momentum on the same update.

**Cycle-integral reading.** On a prescribed circle, let $\theta$ be receiver phase and define
$$
\omega_T^{(b)} = R\,T_{\mathrm{net}}^{(b)}(\theta)\,d\theta
$$

[View →](../../../../equation-mapping.html#corpus-equation-19c31bb40d3a5aef)

as the tangential work one-form per unit quadratic bookkeeping coefficient, since arc length is $R\,d\theta$. Its integral is work per coefficient, not angular impulse. The positive-sheet record has
$$
\oint_{S^1}\omega_T^{(b)}>0,
$$

[View →](../../../../equation-mapping.html#corpus-equation-bcd3689fdb93dd85)

A one-form on a circle is the derivative of a single-valued function only if its full-cycle integral vanishes. Thus the nonzero period defines a nontrivial class in $H^1(S^1)$, the space of one-forms modulo exact derivatives. A proposed total work account may seek
$$
\left[\omega_T^{(b)}
+\omega_{\partial W}^{(b)}
+\omega_{\mathrm{wake}}^{(b)}
+\omega_{\mathrm{multi}}^{(b)}
\right]=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-ae449c3f33bf0eff)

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

[View →](../../../../equation-mapping.html#corpus-equation-5ee2d900406f5b30)

Here $h_{\mathrm{act}}$ is a declared action unit and $T_{\mathrm{net}}$ is the per-member tangential acceleration; sum member increments for a binary total. The second equality assumes uniform $\omega_b$. This mechanical proxy is not an escaped angular charge without a separate conservation derivation. For general $\mathbf p=P(s)\hat{\mathbf V}$, longitudinal momentum response is $P'(s)=\mu_K(s)$ but transverse response is $P(s)/s$; differentiating $\mathbf X\times\mathbf p$ determines the correct angular account. A blanket substitution of $\mu_K$ into the angular formula is therefore invalid.

The positive-sheet chart supplies persistent tangential acceleration. The stability question begins only after actual signed roots or additional interactions satisfy the circular vector equation. Independent wake charges then test conservation on that solution.

---

### What "Maximum Curvature" Demands

**Mechanism summary (self-hit balance):** once $s>1$, each self-hit contributes a **repulsive acceleration away from its own past emission point**. In the symmetric circular geometry that repulsion has a radial outward component and a signed tangential component. As the radius shrinks, both partner attraction and self-hit repulsion scale like $1/R^2$ times their transmitter-side weights $1/|J|$. A circular curvature candidate requires the inward partner sum minus the outward self sum to equal $s^2/R$, with zero total tangential acceleration, and the coincident self-root birth must first have a finite accepted event treatment.

The non-translating symmetric circular radial target is therefore the transmitter-side weighted acceleration contribution:

$$
A_{\text{rad}} = \frac{\kappa \epsilon^2}{4R^2} \left( \frac{1}{\cos(\delta_p / 2)J_p} - \frac{1}{\sin(\delta_s / 2)|J_s|} \right).
$$

[View →](../../../../equation-mapping.html#corpus-equation-9aef3ea1a516f4b5)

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

### Emergent Properties and Measurement Standards

If a stable MCB exists, it provides a concrete **rod** and **clock** defined entirely by the two-body delay dynamics. Let
$$
d_0 := R_{\text{MCB}}, \qquad P_0 := \frac{2\pi}{\omega_{\text{MCB}}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-1f72dd4e4e729012)

The natural Layer-I two-body units are
$$
R_*=\frac{\kappa\epsilon^2}{c_f^2},
\qquad
T_*=\frac{R_*}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-a18476ab029c629b)

so the first MCB outputs are the dimensionless ratios
$$
\frac{R_{\mathrm{MCB}}}{R_*},
\qquad
\frac{P_0}{T_*},
\qquad
\beta_{\mathrm{MCB}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-e6cca7d00e47ed2e)

rather than additional fitted constants. Once $(c_f,\kappa,\epsilon)$ fixes the length, time, and polarity units, the signed-root ledger and stability problem must compute those ratios as pure numbers.

Then $d_0$ is the candidate fundamental length scale of the architecture, and $P_0$ is the candidate fundamental time scale. Their comparison with the wake propagation speed is the dimensionless MCB speed factor
$$
\beta_{\mathrm{MCB}}
=
\frac{R_{\mathrm{MCB}}\omega_{\mathrm{MCB}}}{c_f}
=
\frac{2\pi d_0}{c_fP_0}
$$

[View →](../../../../equation-mapping.html#corpus-equation-0259af4b1bc11ab2)

so the wake propagation speed is not an imposed architrino-speed limit. It is the propagation reference used to compare the MCB rod and clock, while individual architrinos may enter super-field-speed regimes with
$$
\|\mathbf V\|>c_f
$$

[View →](../../../../equation-mapping.html#corpus-equation-159a10b5ae5d31fe)

A stable reproducible attractor supplies local dynamical reference units. The stronger claim that every assembly ruler and clock reduces to fixed multiples of $(d_0,P_0)$ remains a universality hypothesis requiring a derivation of the other assemblies and their selection of this reference branch.

A circular branch also carries an oriented normal. In its plane define
$$
\hat{\mathbf n}_{\mathrm{MCB}}
=
\hat{\mathbf r}\times\hat{\mathbf V},
$$

[View →](../../../../equation-mapping.html#corpus-equation-b1bce6b032776b52)

with $\hat{\mathbf r}$ pointing from the center to one chosen polarity and $\hat{\mathbf V}$ along its motion. This is an axial vector relative to the spatial frame, not a protected two-valued chirality of the isolated circle. A continuous rotation through $\pi$ about an in-plane axis takes the normal to its negative while preserving every distance, causal root, transmitter ordering, and Jacobian dot product. The chapter's spatial covariance guarantees that this rotation preserves the circular equations.

A protected handedness label would require additional physically retained framing, such as an enclosing assembly orientation, and a proof that admissible deformations cannot reverse that relative label. The isolated circular normal alone does not supply such an invariant or two disconnected basins.

If the MCB does not exist as a stable attractor, these emergent standards must be replaced by whatever stable limit structure the dynamics actually support.

### Root Multiplicity vs. Speed

This section separates the two terminology axes used throughout the chapter:

- **Transmitter identity**: self-hit ($j=i$) or partner hit ($j\ne i$).
- **Root count**: single-root or multi-root on the current branch chart.

The self-hit onset is dynamically special because it introduces same-transmitter feedback and an outward self-repulsive channel. Partner multi-hit is still part of the same super-field-speed root topology: at higher speeds, older partner wake surfaces can also satisfy the causal-root condition and contribute additional inward channels.

In the same-sheet uniform circular, non-translating geometry, admissible self-roots are indexed by winding number $m \ge 0$ and minimal angular separation $\tilde{\delta}_s \in (0, \pi]$:

$$
\delta_s = \tilde{\delta}_s + 2\pi m = 2s \sin(\tilde{\delta}_s / 2)
$$

[View →](../../../../equation-mapping.html#corpus-equation-f28884b49ad67b66)

#### Counting Self-Hits by Winding Index

For fixed winding $m \ge 0$, define
$$
f_m(\delta;s)=2s\sin(\delta/2)-\delta-2\pi m,
\qquad \delta\in(0,\pi]
$$

[View →](../../../../equation-mapping.html#corpus-equation-aac7e4226c4dbf5c)

An $m$-branch same-sheet self-hit exists exactly when $f_m(\delta;s)=0$ has a solution in $(0,\pi]$.

- For the principal branch $m=0$, the threshold is sharp:
  $$
  s_0^\star = 1
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-f6c717f00f8d3a75)

- For higher winding numbers $m\ge 1$, the appearance threshold is determined by the tangency condition at the interior maximizer $f_m'(\delta;s)=0$, namely
  $$
  \cos(\delta^\star_m/2)=\frac{1}{s},
  \qquad
  \sqrt{(s_m^\star)^2-1}-\arccos\!\left(\frac{1}{s_m^\star}\right)=\pi m
  $$

  [View →](../../../../equation-mapping.html#corpus-equation-1f9c6d29dc1762e6)

Higher positive-sheet self pairs are born at these tangencies. The principal positive representation exists only for $1<s\le\pi/2$ and then continues on a negative sheet without changing the full root count. Each older pair requires two root indices until one member passes a shared representation boundary.

For large winding number $m$, the threshold has the asymptotic form
$$
s_m^\star = \pi m + \frac{\pi}{2} + O\!\left(\frac{1}{m}\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-bfea2a29a2e9a7c7)

so the equally spaced picture is recovered only as a high-speed approximation.

**Uniform rectilinear comparison:** constant-speed straight motion with $s\ne1$ has no nontrivial self hit. Curvature is not necessary for arbitrary nonuniform histories: with $c_f=1$, the prescribed path $X(T)=(T^2,0,0)$ from zero to one has a self chord of length one over a delay of one. This is a geometric counterexample, not a claimed free EOM solution.

The self-hit root count is therefore a genuine branch-bifurcation diagram for the circular benchmark. Here
$$
s=\frac{\|\mathbf V\|}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-3549cb7a383b91c5)

is the chapter's speed ratio. Physical root counts are constant between true birth/death or retained-boundary events. Changes of reduced-angle representation at $s=\pi/2$ or $s=m\pi$ do not create roots. Higher interior births have $J=0$; the principal self birth is instead an excluded coincident endpoint.

#### Root Counts and Signed Degree

For a fixed reception event on a one-parameter family of branch histories, write the root function as
$$
F_{ij}(T_t;s)
=
\|\mathbf X_i(T;s)-\mathbf X_j(T_t;s)\|
-c_f(T-T_t).
$$

[View →](../../../../equation-mapping.html#corpus-equation-e039ae2ca69de5bd)

Active causal roots are zeros of $F_{ij}$ within the retained emission interval. A generic interior fold in a one-parameter family requires
$$
F_{ij}=0,\quad \partial_{T_t}F_{ij}=0,\quad
\partial_{T_t}^2F_{ij}\ne0,\quad \partial_s F_{ij}\ne0
$$

[View →](../../../../equation-mapping.html#corpus-equation-5ae7567fc04d918b)

Away from those folds, the signed degree
$$
D_{ij}(s)
=
\sum_{T_t\in\mathcal{C}_{ij}(T;s)}
\operatorname{sign}\!\left(\partial_{T_t}F_{ij}(T_t;s)\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-c7591e4bdb50ca80)

is locally constant provided roots are finite, the interval endpoints stay nonzero, and no singular event occurs. A generic interior fold creates or removes two roots of opposite derivative sign, preserving this degree. A root leaving the memory boundary can change it; the coincident self endpoint needs its own event rule. These integers are root counts and signed degrees. Calling them a Morse complex additionally requires chain groups and boundary maps, which are not constructed here. The [assembly topological-charge discussion](../noether-braid/noether-braid-topological-charge.md) uses these data as inputs, not as a replacement for their event definitions.

#### Parameter-Free Circular Branch Packet

The circular two-body benchmark can now be stated as a parameter-free branch record. Use the Layer-I units
$$
R_*=\frac{\kappa\epsilon^2}{c_f^2},
\qquad
\rho=\frac{R}{R_*},
\qquad
s=\frac{R\omega}{c_f}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4f1f4bf1ed5e3967)

and factor out the acceleration scale $c_f^2/R_*$. The remaining equations depend only on the dimensionless radius $\rho$, the speed ratio $s$, and the signed causal-root ledger.

For the principal partner branch, let $\xi_p=\delta_p/2$. The delay equation is
$$
\cos\xi_p=\frac{\xi_p}{s},
\qquad
0<\xi_p<\frac{\pi}{2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-cfa3ec6a61efb761)

with
$$
J_p=1+s\sin\xi_p
$$

[View →](../../../../equation-mapping.html#corpus-equation-969e1e922d667c33)

as the transmitter-side transversality diagnostic. For a general signed partner branch $\alpha_p=(\xi,\sigma,m)$, use
$$
2\pi m+2\sigma\xi=2s\cos\xi,
\qquad
J_p(\xi,\sigma;s)=1+\sigma s\sin\xi.
$$

[View →](../../../../equation-mapping.html#corpus-equation-6fb95ab7bbce2f30)

The canonically weighted circular acceleration coefficients are
$$
P_{\mathrm{rad}}(\xi,\sigma;s)=\frac{1}{\cos\xi\,|J_p|},
\qquad
P_{\mathrm{tan}}(\xi,\sigma;s)=\frac{\sigma\sin\xi}{\cos^2\xi\,|J_p|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4422a91942b79d59)

where radial is measured inward and tangential is measured in the direction of motion.

For the self packet, change explicitly to the full delay half-angle $\xi=\phi_s/2>0$ and the sine-lobe sign $\sigma_{\sin}=\operatorname{sign}(\sin\xi)$. This sign differs from the reduced-angle orientation $\sigma$ above. The equations are
$$
\sigma_{\sin}\sin\xi=\frac{\xi}{s},
\qquad
\sigma_{\sin}=\operatorname{sign}(\sin\xi)
$$

[View →](../../../../equation-mapping.html#corpus-equation-48786dfa3d2c7508)

with
$$
J_s(\xi,\sigma_{\sin};s)=1-s\sigma_{\sin}\cos\xi
$$

[View →](../../../../equation-mapping.html#corpus-equation-0c217ffbd2986532)

as the transmitter-side transversality diagnostic. The outward radial and signed tangential canonical circular coefficients are
$$
S_{\mathrm{rad}}(\xi,\sigma_{\sin};s)=\frac{s}{\xi\,|J_s|},
\qquad
S_{\mathrm{tan}}(\xi,\sigma_{\sin};s)=\frac{s^2\sigma_{\sin}\cos\xi}{\xi^2\,|J_s|}
$$

[View →](../../../../equation-mapping.html#corpus-equation-dac177081b1631e8)

Higher self-root births occur at tangencies:
$$
\tan\xi^\star=\xi^\star,
\qquad
s^\star=|\sec\xi^\star|
$$

[View →](../../../../equation-mapping.html#corpus-equation-16c46242ccebe455)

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

[View →](../../../../equation-mapping.html#corpus-equation-5ad6daf7ca9c08c6)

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

[View →](../../../../equation-mapping.html#corpus-equation-e03435a2612340e5)

Here $b_p$ and $b_s$ are the partner-hit and self-hit entries in the signed causal-root ledger. The equations are parameter-free because $\kappa$, $\epsilon$, and $c_f$ have already been absorbed into $R_*$ and the acceleration scale. A common zero of these two residuals is only an algebraic circular MCB candidate; acceptance as a stable branch still requires the finite-window return-map certificate, positive Jacobian floors, and energy record described below.

#### Circular Self-Hit Sign Theorem and Complete-Ledger Measurement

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

[View →](../../../../equation-mapping.html#corpus-equation-7637a296378ff6bd)

Every nondegenerate self-hit therefore has a strictly outward radial projection. On the principal branch $\xi\in(0,\pi)$, the tangential projection changes from forward to backward exactly at
$$
\xi=\frac{\pi}{2},
\qquad
s=\frac{\pi}{2}
$$

[View →](../../../../equation-mapping.html#corpus-equation-48fd5d41c94a7b8e)

This is exact on the uniform-circular chart, not a general threshold for non-circular histories. The derivation and falsifiers are given in [Master Equation](master-equation.md#super-field-speed-single-architrino-uniform-circular-self-hit).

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

[View →](../../../../equation-mapping.html#corpus-equation-36d4a8566bb7167a)

The next pair is born at $s_2^\star\approx7.7897057675$. At $s=8$, the complete self ledger contains five roots, with full delay angles approximately $319.2409^\circ$, $413.6433^\circ$, $632.7112^\circ$, $859.1794^\circ$, and $911.8419^\circ$. A three-root census at that speed has omitted the alternating-sine pair.

> Claim grade: derived for the sign and birth equations; measured for the numerical values below by the [circular self-hit analyzer](../../../../scripts/equation-mapping/analyze-circular-self-hit-binary.mjs). It brackets monotone half-lobes, checks roots against direct Euclidean chord geometry, and evaluates acceleration from circular position/velocity vectors. Its default scan uses $1<s<20$, 4,000 samples per regular interval, a root tolerance of $2\times10^{-14}$, and fold offsets of $2\times10^{-8}$. A finite scan is not an interval proof of all zeros. Falsifier: a missed root, failed chord check, or disagreement with the separately derived component formula invalidates the corresponding measurement; matching saved outputs alone establishes reproduction.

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

[View →](../../../../equation-mapping.html#corpus-equation-2022ac7e8e371495)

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

The autonomous wake-state reduction in [Master Equation](master-equation.md#autonomous-emission-labeled-wake-transport) resolves the regular-domain ontology dependency under the present postulates. A fixed emission-site center with radius growing at absolute speed $c_f$ has the canonical emission-site normal and the canonical $c_f/|D_t|$ weight. Redirecting only the acceleration is not a surface-normal response; moving the emitted center inertially changes absolute propagation speed, causal support, and root weight. The extrapolated calculation measures how the balance depends on that change of direction.

The local departure result applies to the isolated circular pair at the first tabulated speed. Noncircular contraction, the symmetric logarithmic spiral, multi-architrino braids and configurations embedded in the Noether sea have different delayed histories and require their own acceleration and stability analyses.

---

### Discrete Azimuth Pattern of Circular Hits

**Context**: Non-translating, uniform circular binary at fixed speed $s$. Receiver "now" at azimuth $\theta = 0$.

The emission points on the circle that can produce hits "now" form a **finite, discrete set** of azimuths determined by the delay equations--**not arbitrary locations**. Because roots are indexed by winding number $m$ and, in the full ledger, sheet sign $\sigma$, multiple hits at the same "now" can occur for different signed windings, but the admissible azimuths remain a finite comb and never fill the circle.

#### Partner Hits

- Reduced partner angle: $\tilde\delta_p\in[0,\pi)$, with zero admitted only for an older positive representation.
- The signed causal delays and their allowed windings are those in the **Signed Root Census and Speed Ladder** above.

- **Emission azimuth** at reception:
 $$
 \varphi_p^{\sigma,m}(s) = \pi-\sigma\tilde{\delta}_p^{\sigma,m}(s)
 $$

 [View →](../../../../equation-mapping.html#corpus-equation-1bcd94b7531bdac6)

- **Events:** negative-sheet pairs arise at interior tangencies. A member can cross $\alpha_p=0$ at $s=m\pi$ into an older positive representation; this is a regular chart change, not another birth.
- At fixed speed only finitely many windings occur. Along a fixed older positive representation as speed increases, its reduced angle and emission azimuth must be obtained from its own root equation; increasing the winding at fixed speed is not an infinite-angle limit.
- Partner multi-hit means $M_p(s)>1$: the base partner branch plus one or more older partner roots. These additional roots affect the inward partner-root ledger, but they do not create same-transmitter feedback.

#### Self-Hits

- Minimal angular separation: $\tilde{\delta}_s \in (0, \pi]$.
- The signed causal delays and their allowed windings are those in the **Signed Root Census and Speed Ladder** above.

- **Emission azimuth** at reception:
 $$
 \varphi_s^{\sigma,m}(s) = -\sigma\tilde{\delta}_s^{\sigma,m}(s)
 $$

 [View →](../../../../equation-mapping.html#corpus-equation-74fcfe83066fcbb3)

- **Existence windows**:
 - The full principal self root exists for every $s>1$. Its positive $m=0$ representation covers $1<s\le\pi/2$, with $\tilde\delta_s\to0^+$ at onset.
 - Above $s=\pi/2$, that same root has the negative $m=1$ representation. The shared endpoint is counted once.
 - For older positive sheets with $m \ge 1$, the branch appears only when the self-delay equation develops an interior tangency. The exact threshold $s_m^\star$ is determined in **Counting Self-Hits by Winding Index** above.
 - A positive-sheet fold creates two roots whose reduced angles initially move in opposite directions. The root that reaches $\alpha_s=\pi$ continues on a negative representation. For a fixed winding at large speed, the appropriate reduced angle approaches zero, and its emission azimuth approaches zero modulo $2\pi$, not $-\pi$.

---

### Super-Field-Speed Root Ledgers and Resonance Lock

The super-field-speed regime is not merely the same spiral at a larger speed. It changes the root topology of the binary. Once
$$
\|\mathbf V\|>c_f
$$

[View →](../../../../equation-mapping.html#corpus-equation-159a10b5ae5d31fe-2)

the receiver can intersect multiple older causal wake surfaces from both its own path and its partner's path. In the circular reduced model, these intersections are counted by two integer ledgers:
$$
N_s(s)=\#\left\{\phi>0:\phi=2s|\sin(\phi/2)|\right\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-fcd6561e8a6c2301)

$$
M_p(s)=\#\left\{\phi>0:\phi=2s|\cos(\phi/2)|\right\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-521f686be8eefbf0)

The self-ledger
$$
N_s
$$

[View →](../../../../equation-mapping.html#corpus-equation-a6a99a74942169d4)

tracks outward self-hit channels. The partner-ledger
$$
M_p
$$

[View →](../../../../equation-mapping.html#corpus-equation-576a149f2fb73f35)

tracks inward partner-hit channels. Both are integer-valued because a causal root either exists or it does not. As
$$
s
$$

[View →](../../../../equation-mapping.html#corpus-equation-6eed536a611d6853)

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

[View →](../../../../equation-mapping.html#corpus-equation-22fc4463538b634d)

with each sum enumerating every root and $A_s^{\mathrm{rad}}$ denoting the positive outward magnitude in this balance. Uniform circular motion additionally requires the complete tangential acceleration to vanish pointwise. Its period average is the necessary diagnostic
$$
\left\langle
\sum_{\rho\in b} T_\rho(R,s;\eta)
\right\rangle_{P_b}
=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-c06daf1549fd17c5)

where $P_b$ is the candidate period. On the exactly uniform non-translating circular chart the sum is constant in phase, so its zero average is equivalent to pointwise zero. That equivalence must not be carried over to arbitrary deformed histories. Older signed roots are included before any full-ledger claim.

Equivalently, on a fixed signed ledger $b$, the circular MCB search is the intersection problem
$$
G_{\mathrm{rad}}^{(b)}(R,s)=0,
\qquad
G_{\mathrm{tan}}^{(b)}(R,s)=0
$$

[View →](../../../../equation-mapping.html#corpus-equation-333b6fba15075b4f)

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

[View →](../../../../equation-mapping.html#corpus-equation-9911c5b04660eb1d)

and
$$
G_{\mathrm{tan}}^{(b)}(R,s)
\equiv
\left\langle
\sum_{\alpha\in b}T_\alpha(R,s;\eta)
\right\rangle_{P_b}
$$

[View →](../../../../equation-mapping.html#corpus-equation-10d46f86a116af12)

with $b_p$ and $b_s$ denoting the partner-hit and self-hit entries inside the signed ledger $b$. The first curve enforces inward/outward radial balance, while the second enforces finite-window tangential closure. In the natural Layer-I units, the search lives in $(R/R_*,s)$, so any intersection is a parameter-free candidate point for that ledger. It is still only an algebraic MCB candidate until the fixed-ledger return map proves stability, positive Jacobian floors, and persistence under perturbation.

This gives a precise, conditional meaning to binary resonance lock. A stable slot would be a region of history space in which the integer pair
$$
(N_s,M_p)
$$

[View →](../../../../equation-mapping.html#corpus-equation-62b23a38136d33e4)

is fixed, the branch Jacobians stay transversal, and perturbations that approach a root threshold are pushed back into the same ledger rather than escaping to a neighboring one. If such a self-map certificate exists, the discreteness of
$$
N_s
\quad\text{and}\quad
M_p
$$

[View →](../../../../equation-mapping.html#corpus-equation-8fa572c7b03fcbbb)

would label dynamically retained root classes. Integer counts alone do not quantize radii or frequencies: a fixed ledger can persist on an open interval. Discrete geometric outputs require isolated solutions of the full balance and return equations, together with the physical preparation and selection mechanism. A continuous solution family within one ledger would falsify the count-only quantization claim.

This statement is deliberately conditional. This chapter derives the discrete root ledgers and the radial balance target, but the stability and quantization claims require the missing full-history certificate: finite active branches, positive Jacobian floors, transmitter-side acceleration-weight floors, returned-history closure, and a monodromy or boundary-trapping argument. In practice, that certificate may close first in a collinear breather or Noether braid setting rather than in the bare circular two-body kernel.

#### Branch Stability Target (Hessian Bridge)

The standard equilibrium test in central-force mechanics uses the Hessian of an instantaneous effective potential. If $q_\star$ is an equilibrium, the matrix
$$
H_{ab}(q_\star)=\partial_a\partial_b V_{\mathrm{eff}}(q_\star)
$$

[View →](../../../../equation-mapping.html#corpus-equation-936d35dcd5f53639)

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

[View →](../../../../equation-mapping.html#corpus-equation-894223f7794f8693)

Here $U_{\eta,b}^{\mathrm{hist}}$ must have a stated variational meaning; a work reconstruction alone does not supply a restoring operator. The sign of this averaged matrix has no general necessary or sufficient implication for delayed or gyroscopic stability. A relation to the full linearized history dynamics must be proved before using either positive or negative stiffness as a verdict.

The actual branch certificate must be delayed-history and Floquet-style. Let
$$
\mathcal{P}_b:\mathcal{N}_b\subset\mathcal{H}\to\mathcal{H}
$$

[View →](../../../../equation-mapping.html#corpus-equation-4ee26b2542ac95ef)

advance an admissible history by one candidate cycle while the signed causal-root ledger remains fixed. A stable branch requires the return map to stay inside the same branch neighborhood,
$$
\mathcal{P}_b(\mathcal{N}_b)\subset\mathcal{N}_b,
\qquad
\inf_{\phi\in\mathcal{N}_b}|J(\phi)|\ge J_{\min}>0
$$

[View →](../../../../equation-mapping.html#corpus-equation-c04f4f985bc8860c)

and the non-symmetry Floquet multipliers of $D\mathcal{P}_b[\mathbf{X}_b]$ to satisfy
$$
|\mu_\alpha|<1
$$

[View →](../../../../equation-mapping.html#corpus-equation-92a6df169651777e)

At an actual periodic orbit of a differentiable history evolution, a rigorously bounded spectral radius below one on the true transverse space is a local attraction criterion. An approximate orbit requires an existence enclosure first. A grazing orbit also needs a well-defined event derivative or other continuation analysis; a persistent Conley index alone supplies neither periodicity nor attraction.

#### Finite-dimensional projection caveat

The circular formulas below use reduced coordinates; stability in the full history space remains a separate proof obligation.

#### Two-Body Closure Packet (Theorem Target)

The practical standard is replayability. A binary branch is not accepted because the picture is circular, compact, or suggestive. It is accepted only when the same finite record supplies the motion, active roots, excluded roots, return map, energy record, and residuals needed to reproduce the branch under the delayed law.

A nontrivial electrino:positrino binary is accepted only through a replayable finite-$\eta$ record, not by the circular ansatz alone. For a fixed signed causal-root ledger $b$, the binary closure record is

$$
\mathfrak{C}_{2\mathrm{B}}^{(\eta)}
=
\left(
b,\mathbf{X}_b,P_b,R_b,s_b,\mathfrak{B}_b,\mathcal{P}_b,\mathcal{E}_b
\right),
$$

[View →](../../../../equation-mapping.html#corpus-equation-4d6d25495c77af1e)

where $\mathbf X_b(T)$ is the two-body history, $P_b$ is its return period, $R_b$ and $s_b$ are the circular benchmark radius and speed when that reduction is valid, $\mathfrak{B}_b$ is the branch chart of active and excluded roots, $\mathcal{P}_b$ is the history-space return map, and $\mathcal{E}_b$ is the constructive energy record of [Delay-Dynamics Energy](../validation/simulations/action-energy/delay-dynamics-energy.md). These residuals define a numerical diagnostic record. Mathematical certification additionally requires an existence enclosure and verified bounds for the actual retained evolution.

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

[View →](../../../../equation-mapping.html#corpus-equation-1c4ed318198bb04c)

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

[View →](../../../../equation-mapping.html#corpus-equation-31d98afbd185e844)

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

[View →](../../../../equation-mapping.html#corpus-equation-28b8761149423402)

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

[View →](../../../../equation-mapping.html#corpus-equation-c8a829ee02417622)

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

[View →](../../../../equation-mapping.html#corpus-equation-877ef7a82a571b89)

Here $J_\rho$ is an active-root Jacobian. The inactive labels must describe a finite covering of the entire complementary delay domain, not a selection of test points: $|g_\rho|$ denotes a certified lower bound on each excluded interval after the active-root neighborhoods and declared endpoint exclusions are removed. Without that covering, undeclared roots remain possible. A vanishing floor invalidates the smooth fixed-ledger certificate and requires an event treatment; it is not itself a proof that no continued branch exists.

The same active records must also certify a nonvanishing lower acceleration-weight margin
$$
\nu_{\mathrm{rec}}^{2\mathrm{B}}(b,\eta)
=
\inf_{\rho\in b,\ 0\leq T\leq P_b}
W_{\rho}^{\mathrm{acc}}(T)
>0.
$$

[View →](../../../../equation-mapping.html#corpus-equation-a003897847428110)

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

[View →](../../../../equation-mapping.html#corpus-equation-2907bc9136459a5f)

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

[View →](../../../../equation-mapping.html#corpus-equation-747f7330dc2f2b26)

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

[View →](../../../../equation-mapping.html#corpus-equation-175a787e6ac22ab7)

and must satisfy

$$
\epsilon_E^{(\eta)}(W_b;\mathfrak{B}_b)\leq \epsilon_E^\star,
\qquad
\Delta_{\mathrm{E,cross}}^{(\eta)}(W_b;\mathfrak{B}_b)
\leq \epsilon_{\mathrm{cross}}^\star,
\qquad
E_{\mathrm{wake},b}^{(\eta)}(T)\geq U_{\min,b}^{(\eta)}
$$

[View →](../../../../equation-mapping.html#corpus-equation-5ae980f445ac0e3f)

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

[View →](../../../../equation-mapping.html#corpus-equation-c539e6904ab9c89b)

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

[View →](../../../../equation-mapping.html#corpus-equation-c7fd891b38fac32d)

when the circular reduction is claimed. For a noncircular branch, $\omega_b=2\pi/P_b$ remains the fundamental return frequency, but the $s_b/R_b$ comparison is inadmissible unless an effective radius and speed have been independently defined. A breather or spiral candidate must instead report its harmonic-extraction rule on the retained history record and compare the extracted fundamental or locked harmonic to $2\pi/P_b$.

The numerical acceptance target is:

> A finite-$\eta$ record with small EOM, period, balance, and frequency residuals, complete root coverage, positive smooth-chart floors, a numerical transverse spectral margin, and an independently checked energy account is a candidate for validation. To certify a nearby periodic binary, additionally prove an a posteriori existence result on the declared history space, with nonlinear error bounds and a validated return operator at that orbit. Local attraction then requires the verified transverse spectral bound or another applicable stability theorem. Small residuals alone do not supply these conclusions.

No such existence-and-stability certificate is supplied here. A return map whose derivative is small at one approximate state need not have a fixed point. A suitable route is an enclosure on which a return or periodic-boundary operator satisfies a proved fixed-point theorem, with complete root exclusion and bounded nonlinear errors. The zero-width limit, basin measure, and universal clock/matter interpretation remain separate obligations.

## State Space and Well-Posedness of the Two-Body Delay System

### Introduction and Scope

In first-order variables $\mathbf Z=(\mathbf X,\mathbf V)$, the Master Equation is a state-dependent delay differential equation: its delayed arguments are selected by the evolving positions, while its highest derivative appears only at the current reception time. It is therefore not a neutral delay equation in this representation. A neutral classification would require delayed occurrences of the highest derivative, which the canonical acceleration law does not contain.

Unlike an ordinary differential equation, whose state is a point in $\mathbb R^{6N}$, this system requires a segment of past positions and velocities. The classification matters because existence and uniqueness must be established on a history space, and because a smooth finite-width wake model and the root-resolved Master Equation have different regularity burdens.

---

### Functional Phase Space

Defining the evolution at time $T$ requires the trajectory over an interval $[T-\Delta_{\max},T]$, where $\Delta_{\max}$ is the maximum causal lookback time retained by the model.

#### Definition 1 (History Space)

Let $h>0$ be the declared finite history horizon. For the first-order state $\mathbf Z=(\mathbf X,\mathbf V)$, the base history space is
$$
\mathcal H_0=C\left([-h,0];(\mathbb R^3)^N\times(\mathbb R^3)^N\right).
$$

[View →](../../../../equation-mapping.html#corpus-equation-eb7232637fc1adee)

For a trajectory $\mathbf Z:[-h,\infty)\to(\mathbb R^3)^N\times(\mathbb R^3)^N$, its history at time $T$ is
$$
\mathbf Z_T(\theta)=\mathbf Z(T+\theta),\qquad \theta\in[-h,0].
$$

[View →](../../../../equation-mapping.html#corpus-equation-f157ade25feabdc3)

The norm is the uniform norm on both components. Histories representing differentiable trajectories also satisfy the compatibility condition $d\mathbf X/dT=\mathbf V$ on smooth arcs. The finite-width integral below is naturally defined on $\mathcal H_0$; extracting and differentiating individual causal roots generally requires a smoother history chart.

Finite impulses require a different limiting class. Bounded velocity and a uniform bound on $\int\|\mathbf A\|\,dT$ support bounded variation of velocity, not a uniform bound on its derivative. A candidate finite-window space for event limits is
$$
\mathcal H_*
=\left\{(X,V):X\in W^{1,\infty}([-h,0];(\mathbb R^3)^N),
\ V\in BV([-h,0];(\mathbb R^3)^N),\quad \dot X=V\ \text{a.e.}\right\}
$$

[View →](../../../../equation-mapping.html#corpus-equation-baba0dacd7bb9adf)

Here $BV$ means finite total variation; its velocity derivative may be a finite measure with atoms representing impulses. For an integrable ordinary acceleration, velocity is absolutely continuous, a narrower class. For example, $A(T)=T^{-1/2}$ gives $V(T)=2\sqrt T$, which has finite impulse but is not Lipschitz at zero. A candidate zero-width limit statement must name its topology, such as uniform position convergence, $L^1$ velocity convergence, and weak convergence of acceleration measures under uniform variation bounds. It must also specify one-sided velocity evaluations at event times. These are a proposed solution framework, not a proved limit of the present kernel.

Below, $\mathcal H$ denotes the stated chart. The fixed-width local theorem uses continuous histories $\mathcal H_0$. Differentiating simple causal roots uses a compatible $C^1$ chart and roots strictly inside the retained interval. Event limits use the declared weaker class and event prescription; convergence in $W^{1,\infty}$ for the velocity is not inferred from finite impulse.

---

### The Regularized Interaction Functional

The causal-root map and the finite-width integral must be distinguished. Root differentiability is needed for the former, while the latter can be evaluated without extracting individual roots.

#### Definition 2 (Causal Constraint Functional)
For receiver $i$ at reception time $T_r$ and transmitter $j$, let $\phi=(\phi_X,\phi_V)$ be a sufficiently smooth history. A **causal root** is a value $\Delta>0$ satisfying
$$
g_{ij}(\Delta,\phi)\equiv\|\phi_{X,i}(0)-\phi_{X,j}(-\Delta)\|-c_f\Delta=0.
$$

[View →](../../../../equation-mapping.html#corpus-equation-14f4055b5329f20d)

#### Lemma 1 (Regularity of the Delay Map)
*Statement.* On a compatible $C^1$ history chart, a simple root with $0<\Delta^*<h$ and positive separation has a unique continuously differentiable local continuation inside the retained interval. The interior margin matters: a root at $h$ can leave the history domain under arbitrarily small perturbations.

*Proof.*  
Define
$$
g_{ij}(\Delta,\phi)=\|\phi_{X,i}(0)-\phi_{X,j}(-\Delta)\|-c_f\Delta
$$

[View →](../../../../equation-mapping.html#corpus-equation-8d9a7e52353d7a9d)

Because the position history is $C^1$, the evaluation maps are continuously differentiable. At a root $(\Delta^*,\phi)$,
$$
\partial_\Delta g_{ij}
=\hat{\mathbf r}_{ij}\!\cdot\!\phi_{V,j}(-\Delta^*)-c_f,
\quad
\hat{\mathbf r}_{ij}
\equiv
\frac{\phi_{X,i}(0)-\phi_{X,j}(-\Delta^*)}{\|\phi_{X,i}(0)-\phi_{X,j}(-\Delta^*)\|}.
$$

[View →](../../../../equation-mapping.html#corpus-equation-9dad0a59feb16019)

Equivalently, $\partial_\Delta g_{ij}=-D_{t,ij}$. The simple-root condition is therefore the transmitter-side transversality condition $D_{t,ij}\ne0$. The implicit-function theorem then supplies the local branch continuation. $\square$

#### Definition 3 (Regularized Acceleration Functional)
Surface smoothing alone does not regularize self coincidence. At $j=i,\theta=0$ the separation vanishes, and near that endpoint the inverse-square amplitude can be nonintegrable even for a smooth $\delta_\eta$. For the following auxiliary local theorem, declare fixed $C^1$ support masks $\chi_{ij}(\theta)\in[0,1]$. Their support must have a positive separation floor throughout the history neighborhood. In particular, self support excludes a whole interval next to zero delay; other near-coincidences are likewise outside the admitted support. Define the integrand as zero off that support. The restricted functional is
$$
\mathcal A_i^{(\eta)}(\phi)
=\sum_j\kappa\sigma_{ij}|q_iq_j|\int_{-h}^{0}
\chi_{ij}(\theta)
\frac{\phi_{X,i}(0)-\phi_{X,j}(\theta)}
{\|\phi_{X,i}(0)-\phi_{X,j}(\theta)\|^3}
 c_f\delta_\eta\!\left(\|\phi_{X,i}(0)-\phi_{X,j}(\theta)\|+c_f\theta\right)d\theta
$$

[View →](../../../../equation-mapping.html#corpus-equation-e3a7f07a7a30e112)

For an isolated simple root on which $\chi_{ij}=1$, zero-width delta collapse gives the canonical $c_f/|D_{t,ij}|$ weight. A sufficient condition for term-by-term recovery of the complete Master Equation acceleration is that the mask equals one at every contributing root and the omitted history contains no contributing roots. Under those conditions the mask is exact localization: removing a root-free near-zero interval does not remove a physical hit. A mask that attenuates an actual root changes that contribution. At positive $\eta$, root-free regions can still contribute to the integral, so recovering an unmasked finite-width calculation requires their contributions or explicit error bounds, including any omitted past tail. With fixed $\eta>0$, bounded $C^1$ masks and mollifier, and the stated support separation floor, the restricted integral is locally Lipschitz on $\mathcal H_0$ without extracting roots.

The following theorem proves local well-posedness of this auxiliary functional, not removal of its masks, finite memory, or finite width. A Master Equation recovery argument must establish the complete root sum and control the omitted contributions; matching the weight at one retained root is insufficient. Each simple root carries $W_{ij}^{\mathrm{acc}}=c_f/\lvert D_{t,ij}\rvert$. The same record carries $D_{r,ij}/D_{t,ij}$ for signed root playback, but that ratio does not multiply the instantaneous acceleration. No choice of mask supplies a self-coincidence continuation.

Passing from this continuous finite-width model to an event history requires uniform total-variation bounds, a convergent acceleration measure, and explicit root evaluation at event times. Finite impulse alone does not establish that limit or uniqueness in $\mathcal H_*$.

---

### Local Well-Posedness

#### Proposition 1 (Local Well-Posedness of the Finite-Width, Finite-Window Model)
**Assumptions:**
1. $\eta>0$; the mollifier and the fixed support masks are $C^1$ with bounded values and derivatives.
2. Initial history $\phi^0 \in \mathcal{H}_0$ is admissible: there exists $d_{\min}>0$ such that all interaction channels used by Definition 3 satisfy
   $$
   \|\phi_{X,i}(0)-\phi_{X,j}(\theta)\|\ge d_{\min},\qquad \theta\in\operatorname{supp}\chi_{ij}
   $$

   [View →](../../../../equation-mapping.html#corpus-equation-9996ca4c48763e5f)

   on a neighborhood of $\phi^0$.
3. Couplings and polarity magnitudes are finite.
4. The finite interval $[-h,0]$ is the model's declared memory window; an unbounded-memory claim requires a separate limit.

**Statement:** Let $\mathbf Z=(\mathbf X,\mathbf V)$ and write the system in first-order form
$$
\frac{d\mathbf Z}{dT}=\mathcal{G}(\mathbf Z_T),\qquad
\mathbf Z_{T_{\mathrm{init}}}=\phi^0.
$$

[View →](../../../../equation-mapping.html#corpus-equation-b2a556fd2efbe164)

Then there exists $\Delta T>0$ and a unique local solution on $[T_{\mathrm{init}}-h,T_{\mathrm{init}}+\Delta T)$. Equivalently, there is a unique maximal solution interval
$$
[T_{\mathrm{init}}-h,T_{\max}),\qquad T_{\max}>T_{\mathrm{init}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-31fdd6129fc2f986)

*Proof.*  
Define
$$
\mathcal{G}(\phi)=\left(\phi_V(0),\mathcal A^{(\eta)}(\phi)\right).
$$

[View →](../../../../equation-mapping.html#corpus-equation-42e5134853c2c76e)

Here $\mathcal A^{(\eta)}$ collects the components from Definition 3.

1. By Assumption 2, every denominator in the interaction kernel is bounded away from zero on the admissible neighborhood; therefore the map
   $$
   (\mathbf{u},\mathbf{w})\mapsto \frac{\mathbf{u}-\mathbf{w}}{\|\mathbf{u}-\mathbf{w}\|^3}
   $$

   [View →](../../../../equation-mapping.html#corpus-equation-86f76f80fa7dd382)

   is $C^1$ there with bounded derivative.
2. By Assumption 1, composition with $\delta_\eta$ preserves continuous differentiability and bounded derivatives on that neighborhood.
3. Finite summation and integration over $[-h,0]$ preserve local Lipschitz continuity; hence $\mathcal{G}$ is locally Lipschitz on an open subset of $\mathcal{H}_0$ containing $\phi^0$.
4. The standard local existence and uniqueness result for a locally Lipschitz finite-delay functional differential equation then gives the claimed local solution and maximal continuation; the solution-manifold framework of [Walther (2003)](https://doi.org/10.1016/j.jde.2003.07.001) supplies a stronger smooth setting when compatibility and differentiability of the history functional are required.

This proves the proposition only for the auxiliary finite-width, finite-window model with the declared support exclusions. It does not prove well-posedness of the Master Equation. $\square$

> Claim grade: derived, conditional on the stated finite-width, finite-window, smoothness, and separation-floor assumptions. Falsifier: exhibit two solutions from the same admissible history, or show that $\mathcal G$ is not locally Lipschitz on the stated neighborhood.

---

### Continuation Boundaries

Local existence does not by itself imply global existence. For the finite-width model, continuation is available while the history remains bounded and stays inside an admissible neighborhood with a positive separation floor. For the root-resolved Master Equation, additional boundaries include loss of transversality, root accumulation, and unbounded active-root count.

These are possible continuation failures, not an exhaustive theorem for the Master Equation:

1. **Collision support:** the separation floor tends to zero on a retained channel.
2. **Unbounded state:** position or speed leaves every bounded admissible set on a finite interval.
3. **Causal-root fold:** $D_{t,ij}\to0$ for a root-resolved contribution. This is not a singularity of the fixed-$\eta$ integral itself, but it obstructs the simple-root reduction and may produce a singular zero-width limit.
4. **Root accumulation or memory escape:** the active branch count becomes uncontrolled, or relevant wake support leaves the declared finite history window.

> Claim grade: inferred for this list as the boundary atlas of the binary Master Equation. Falsifier: a certified solution of the Master Equation fails at finite time while all four controls remain uniformly bounded away from their stated boundaries.

---

## Symmetry, Conservation, and Lyapunov Functionals

### Introduction

Noether's theorem links continuous symmetries of an action to conservation laws. In this delayed setting, the acceleration at absolute time $T$ depends on the phase-space trajectory over the interval $[T-h,T]$, so any action-derived charge is generally a history functional rather than an instantaneous particle sum.

For an action-derived, symmetry-preserving delayed model, symmetries of the substrate (Euclidean void + absolute time) imply conservation laws, but the conserved quantities are no longer simple functions of the instantaneous state $(\mathbf X, \mathbf V)$. Instead, they are **functionals on the history space** $\mathcal{H}$. For a working regularized kernel not yet derived from an action, the same expressions function as validation diagnostics rather than established Noether charges.

This section proves the Euclidean and time-translation invariance of the equation, then states conditional conservation targets. It does not derive the missing action-compatible wake charges.

---

### The Global Symmetry Group

Consider the regularized two-body system in the Euclidean void $\mathbb{R}^3$ with metric $\delta_{ij}$ and absolute time $T$.

In this symmetry proof, bare $T$ is intentionally the generic absolute-time parameter transformed by time translation. When one delayed term is read as a causal hit, that evaluation event has reception time $T_r$ and the retained earlier root has emission time $T_t$.

#### Definition (The Fundamental Symmetry Group)
The background substrate and the master equation interaction kernel
$$
\mathbf A_{ij}(T) \propto
\frac{W_{ij}^{\mathrm{acc}}(T;T_t)}
{\|\mathbf X_i(T) - \mathbf X_j(T_t)\|^3}
\left(\mathbf X_i(T) - \mathbf X_j(T_t)\right)
$$

[View →](../../../../equation-mapping.html#corpus-equation-2fc690245b5bb8d4)

(regularized by $\eta$) respect the group:
$$
G_{\text{fund}} = E(3) \times \mathbb{R}_{\text{time}}
$$

[View →](../../../../equation-mapping.html#corpus-equation-583b437b0adbc430)

where $E(3) = \mathbb{R}^3 \rtimes O(3)$ is the Euclidean group of spatial translations and rotations, and $\mathbb{R}_{\text{time}}$ denotes time translation.

#### Theorem (Invariance of the Equations of Motion)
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

[View →](../../../../equation-mapping.html#corpus-equation-c58e41463f3593a5)

Hence the same branch contributions appear with shifted times, and $\frac{d^2\mathbf Y_i}{dT^2}(T)=\frac{d^2\mathbf X_i}{dT^2}(T+\Delta T)$ satisfies the same acceleration law.

For spatial isometries, set $\mathbf Y_i(T)=R\mathbf X_i(T)+\mathbf b$, $R\in O(3)$. Distances are preserved:
$$
\|\mathbf Y_i(T)-\mathbf Y_j(T_t)\|
=\|R(\mathbf X_i(T)-\mathbf X_j(T_t))\|
=\|\mathbf X_i(T)-\mathbf X_j(T_t)\|
$$

[View →](../../../../equation-mapping.html#corpus-equation-ca2338bae35b3213)

so causal-root times are unchanged. Unit directions transform covariantly: $\hat{\mathbf{r}}_{ij}^Y=R\hat{\mathbf{r}}_{ij}^X$. The dot products defining $D_t$, $D_r$, and $W^{\mathrm{acc}}$ are preserved by the same spatial isometry. Therefore each acceleration term transforms as $\mathbf A_{ij}^Y=R\mathbf A_{ij}^X$, and
$$
\frac{d^2\mathbf Y_i}{dT^2}(T)=R\frac{d^2\mathbf X_i}{dT^2}(T)
=\sum_j\sum_{T_t\in\mathcal{C}_{ij}(T)}
\kappa\sigma_{ij}\frac{|q_iq_j|\,W_{ij}^{\mathrm{acc}}(T;T_t)}
{r_{ij}^2}\,\hat{\mathbf{r}}_{ij}^Y
$$

[View →](../../../../equation-mapping.html#corpus-equation-56c453325c784131)

Thus $\mathbf Y$ solves the same equations. $\square$

**Implication:** In an action-derived regularization, these symmetries correspond to exact history-space integrals of motion. Because the interaction is nonlocal in time, those integrals must include wake-history boundary terms rather than only instantaneous mechanical coordinates.

---

### Conservation of Generalized Momentum

As a standard instantaneous-interaction comparison, equal bookkeeping weights would give $\mu_{\text{arch}}\mathbf A_{12}(T)=-\mu_{\text{arch}}\mathbf A_{21}(T)$. The delayed system does not generally satisfy that equal-time relation: $\mathbf A_{12}(T)$ samples architrino 2 at $T-\Delta_1$, while $\mathbf A_{21}(T)$ samples architrino 1 at $T-\Delta_2$. This comparison does not introduce force as a substrate quantity; the Master Equation remains acceleration-first.

#### Definition (Mechanical Momentum)
The instantaneous mechanical momentum is:
$$
\mathbf{P}_{\text{mech}}(T) = \sum_{i} \mu_{\text{arch}} \mathbf V_i(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-80d5ba33852e8a56)

This is the mechanical momentum of the optional quadratic kinetic proxy. On a general primitive kinetic-scalar chart, each $\mu_{\text{arch}}\mathbf V_i$ is replaced by the declared conjugate momentum $\mathbf p_i=P(\|\mathbf V_i\|)\hat{\mathbf V}_i$, with $P'(s)=K'(s)/s$ as specified in [Energy](energy.md#kinetic-energy-and-momentum-of-a-single-architrino). Neither construction assigns primitive mass to an architrino.

Because of the delay, $\frac{d}{dT}\mathbf{P}_{\text{mech}} \neq 0$ generally.

#### Conservation Target (Total Momentum Functional)
For an action-derived delayed model with translation symmetry, there exists a functional $\mathbf{P}_{\text{wake}}[\mathbf X_T]$ representing the momentum flux encoded in the active causal wake surfaces such that the total momentum:
$$
\mathbf{P}_{\text{tot}} = \mathbf{P}_{\text{mech}}(T) + \mathbf{P}_{\text{wake}}[\mathbf X_T]
$$

[View →](../../../../equation-mapping.html#corpus-equation-2d7f5b32fa849f58)

is conserved. For working regularized models, this same expression is a validation diagnostic unless the chosen regularization preserves the translation symmetry of the underlying action.

**Explicit Form (Weak Coupling Limit):** For $\eta \to 0$, the wake momentum can be approximated by integrating the acceleration impulse over the delay time:
$$
\mathbf{P}_{\text{wake}} \approx \sum_{i \neq j} \int_{T - \Delta_{ij}(T)}^{T} \mu_{\text{arch}}\mathbf A_{ij}^{\text{emit}}(T') \, dT'
$$

[View →](../../../../equation-mapping.html#corpus-equation-09d0270897868038)

*Physical interpretation:* The "missing" momentum is accounted for by the causal wake surfaces currently traversing the space between transmitters and receivers in an action-derived model; otherwise this balance is the momentum diagnostic to verify.

> Claim grade: guessed for the displayed weak-coupling wake-momentum formula. Falsifier: derive the translation charge from an action that reproduces the canonical Master Equation and obtain a different leading history term, sign, or integration interval.

**Center-of-response target.** The equal-coefficient mechanical midpoint is $\mathbf C_{\mathrm{mech}}=(\mathbf X_1+\mathbf X_2)/2$; it is not a primitive center of mass. On an exactly symmetric circle $\mathbf X_{1,2}=\mathbf C\pm\boldsymbol\rho$, this midpoint equals $\mathbf C$ identically. Omitting wake momentum cannot make that geometric center oscillate. In a general history, a candidate response center requires its actual assembly weights and wake account as described in [Energy](energy.md#energy-conservation-and-exchange). Conservation of total momentum alone does not bound its mechanical part when the wake part can compensate it. No-runaway conclusions require separate bounds or a coercive conserved energy; the physical assembly-mass map remains open.

---

### Energy and The Lyapunov Functional

A conserved energy can bound speeds only when its kinetic term is coercive and its interaction term has a lower bound.

#### Definition (The History Hamiltonian)
For an action-derived delayed model with time-translation symmetry, the target conserved quantity $\mathcal{H}$ is a history functional. For state-dependent delays, the useful comparison object is a **Lyapunov-Krasovskii-style functional**:
$$
\mathcal{H}(\mathbf X_T) = K(T) + \mathcal{U}_{\text{history}}(\mathbf X_T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-b85f9571774650f8)

1. **Kinetic Energy:** $K(T) = \sum \frac{1}{2} \mu_{\text{arch}} \|\mathbf V_i(T)\|^2$.
2. **Potential Functional:** $\mathcal{U}_{\text{history}}$ accumulates the assembly-level work bookkeeping from the delayed acceleration contributions. Unlike an instantaneous potential $V(r)$, this depends on the configuration of all active wake surfaces.

#### Trajectory Identity (Energy Balance)
$$
\frac{dK}{dT} = \sum_{i} \mu_{\text{arch}}\mathbf V_i(T) \cdot \mathbf A_i(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-9a8dc6555582a60f)

Define the realized-trajectory **interaction work functional** $\mathcal{W}(T)$ by
$$
\mathcal{W}(T) = -\int_{T_{\mathrm{init}}}^T \sum_i \mu_{\text{arch}}\mathbf V_i(T') \cdot \mathbf A_i(T') \, dT'
$$

[View →](../../../../equation-mapping.html#corpus-equation-baaa1f0c2124b785)

This functional is nonlocal in time: it accumulates deferred work along the path-history of wakes and is not an instantaneous potential $U(r)$. Then, by construction along the realized trajectory, $\mathcal{E}_{\text{tot}} = K(T) + \mathcal{W}(T)$ is constant. It is an exact Noether charge only when $\mathcal{W}$ is the boundary term of the same symmetry-preserving delayed action; otherwise it is a diagnostic reconstruction.

That distinction is decisive for the circular tangential channel. A $\mathcal W$ obtained by integrating the same $\mathbf A\cdot\mathbf V$ record cannot test whether the record contains persistent forward tangential acceleration; it assigns the opposite change to $\mathcal W$ by definition. Independent circular energy closure requires the action-derived boundary charge or a separately derived finite-window wake account.

#### Lemma (Conditional Work-Rate Bound)

Assume that the total acceleration of each of $N$ architrinos satisfies $\|\mathbf A_i\|\le A_{\max}(\eta)$ and that every speed satisfies $\|\mathbf V_i\|\le V_{\max}$. Then Cauchy-Schwarz gives

$$
\left|\frac{dK}{dT}\right|
\le \sum_i\mu_{\text{arch}}\|\mathbf V_i\|\,\|\mathbf A_i\|
\le N\mu_{\text{arch}}V_{\max}A_{\max}(\eta).
$$

[View →](../../../../equation-mapping.html#corpus-equation-02e103cb9089a138)

Spatial confinement alone does not imply the required speed bound.

#### Conditional Target (No-Runaway Criterion)
This criterion is not a completed theorem until the same symmetry-preserving regularized action supplies $\mathcal{W}$ on the retained branch chart and a lower bound is proven for that branch. Under those hypotheses, in an action-derived master-equation branch with fixed $\eta>0$, an isolated binary cannot undergo runaway acceleration ($\|\mathbf V\| \to \infty$) *unless* the action-compatible potential energy functional $\mathcal{W}(T)$ diverges to $-\infty$.

*Proof Logic:* Since $\mathcal{E}_{\text{tot}}$ is constant:
$$
K(T) = \mathcal{E}_{\text{tot}} - \mathcal{W}(T)
$$

[View →](../../../../equation-mapping.html#corpus-equation-bc09cddcdde16f33)

For $K(T)$ to diverge, $\mathcal{W}(T)$ must decrease without bound.
1. **Partner attraction:** $q_1q_2<0$ gives an attractive acceleration channel. An instantaneous inverse-distance potential would be unbounded below at coincidence, but that comparison does not establish an instantaneous potential for the delayed theory.
2. **Self-hit repulsion:** $q_1q_1>0$ gives acceleration away from the earlier emission point. Calling its contribution a positive potential-energy hill requires the still-missing action-derived history functional. A finite emitted-wake budget would bound extractable energy only after that budget and its boundary term have been derived.

**Conclusion:** on an action-compatible branch with a positive quadratic kinetic coefficient and a lower-bounded interaction charge, conserved total energy bounds every speed. For a general kinetic scalar, the same inference requires coercivity: $K(s)\to\infty$ as $s\to\infty$. Without these conditions a failed conservation diagnostic is not an exhaustive explanation of runaway behavior, and bounded energy alone is not a speed bound.

## Summary

The principal partner hit gives a forward tangential acceleration. At $s\approx3.07036$, summing all three partner hits and the positive-delay self-hit at each receiver cancels the tangential acceleration and supplies the inward acceleration of an exact periodic binary. Rotational symmetry sustains this balance for the entire circular history under the unchanged Master Equation. The scan with an inertially extrapolated emission site found no corresponding circular balance for $1<s<20$ under that change of direction.

The exact circle has two growing linear modes. Compatible disturbances can carry the binary away from the orbit while all eight hits persist, so this circle cannot serve as a stable maximum-curvature binary. How a slower pair could reach above-wake-speed motion, and whether a departing pair remains bound, are separate dynamical questions.

## References

- Hans-Otto Walther, “The solution manifold and $C^1$-smoothness for differential equations with state-dependent delay,” *Journal of Differential Equations* 195 (2003): 46–65, [doi:10.1016/j.jde.2003.07.001](https://doi.org/10.1016/j.jde.2003.07.001).
- Emmy Noether, “Invariante Variationsprobleme,” *Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse* (1918): 235–257, [original publication](https://eudml.org/doc/59024).
