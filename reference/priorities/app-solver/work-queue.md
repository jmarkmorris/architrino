# EOM Work Queue

This is the canonical execution ledger for accepted App Solver work. [priorities.md](priorities.md) owns the solver contract, architecture, and acceptance boundary; this file owns locally ranked implementation and verification tasks.

## Next real work

`EOM-007` — complete the solver-owned bounded-population run and inspection surface.

## Rules

The [stationary fixture obligation repair](analysis/saturday-stationary-fixture-obligations-codex-review-2026-10-11.md#corrected-byte-disposition--october-11-2325z) is completed and is not a new live implementation task. Minimum reach and ordinary/joint atomic rejection replace an exact natural-frontier pin. The remaining true-history, consumer and scientific acceptance obligations below are unchanged; the repair does not complete EOM-006 or the matched-pair generated-history work.

1. Rank each live unresolved object by marginal ROI; item 1 is the local winner.
2. Keep scientific campaign ownership outside this queue.
3. Use `Queued`, `In progress`, `Awaiting verification`, `Verified`, `Superseded`, or `Withdrawn`; place contractual later-scale work in the deferred/blocked section.
4. Require an independent oracle or theorem for numerical-correctness claims.

## Ranked Next Objects

1. `eom_application_surface` — [EOM-007](#eom-007--eom-application-surface). Status: `Queued`.
2. `first_binary_and_claim_outcome_gates` — [EOM-006](#eom-006--first-binary-and-claim-outcome-gates). Status: `Deferred / blocked`.
3. `performance_architecture_survey_and_baseline` — [EOM-008](#eom-008--performance-architecture-survey-and-baseline). Status: `Deferred / blocked`.
4. `large_population_algorithmic_scaling` — [EOM-009](#eom-009--large-population-algorithmic-scaling). Status: `Deferred / blocked`.
5. `gpu_multi_gpu_and_heterogeneous_execution` — [EOM-010](#eom-010--gpu-and-heterogeneous-execution). Status: `Deferred / blocked`.
6. `distributed_history_streaming_and_restart` — [EOM-011](#eom-011--distributed-history-streaming-and-restart). Status: `Deferred / blocked`.
7. `million_path_performance_and_acceptance_gate` — [EOM-012](#eom-012--million-path-performance-and-acceptance-gate). Status: `Deferred / blocked`.
8. `eom_solver_manuscript_development` — [EOM-015](#eom-015--eom-solver-manuscript-development). Status: `Queued`; incremental documentation, especially alongside EOM-010.

## Discussion-scoped

### EOM-013 — Safety-zone speed and accuracy assessment

- **Status:** discussion-scoped; assessment only, implementation requires an operator decision.
- **Priority object:** `architrino_safety_zone_assessment`; unranked pending an agreed operational scope, with the existing ranked next objects unchanged.
- **Request / acceptance:** Consider a numerical safety or exclusion zone around each architrino as a possible way to simulate much faster. Compare the potential speed benefit with accuracy loss when an unchanged-law trajectory would enter the zone, and with the cost of detecting and handling entry. Treat speedup and acceptable accuracy as unmeasured hypotheses, not established benefits or a physical size assigned to an architrino.
- **Operational questions:** Define the zone's shape, radius and any adaptive rule; distinguish separation at the same absolute time from receiver-to-delayed-emission separation; specify treatment of partner and self-history interactions. Define boundary equality, overlapping zones, and entry detection throughout a timestep, including interpolation uncertainty. Compare stopping or refining at entry with explicitly approximate continuation; select no clipping, softening, reflection, or omitted interaction by this task alone.
- **Evidence / blocker:** No zone definition or speed/accuracy measurement is accepted. Inspect the actual close-approach and root-evaluation paths against the [evolution contract](contracts/evolution-contract-v1.md), distinguishing the proposed zone from existing certified block exclusion. Any later authorized experiment must use $c_f=1$, matched initial histories and simulated duration, measured wall time and resource use, and independently checked unchanged-law controls both with and without zone entry. Test smaller radii and tighter timesteps; report path, acceleration, root-accounting and downstream fate differences, and mark any altered continuation's claim boundary explicitly.
- **Completion / falsifier:** Return a pros-and-cons assessment, a precise proposed operational definition, a reproducible comparison plan, and an operator decision to reject, defer, or authorize a bounded experiment. A later speed/accuracy claim fails if measured savings disappear after zone-handling costs, entries or roots are missed, or discrepancies exceed the declared accuracy budget. Implementation, contract changes, and braid-fate acceptance remain separately authorized work.

Plainly: the task asks whether avoiding expensive close encounters is worth the information lost, and exactly what the solver would do when a path reaches the proposed zone. It does not assume that keeping paths outside the zone reproduces the original motion.

### Exact cubic histories near coalescing roots

Assess the centered residual enclosure on ambiguous cells of zero-error cubic histories, using exact-polynomial isolation as an independent reference and a possible further fallback. In the [quartet reproducer and prescribed cubic control](../master-equation-closure/collinear-research/analysis/smooth-reception-cubic-fold-2026-11-23.md#reproducible-solver-comparison), the EOM solver fails closed with an unresolved transmitter sign on known ordinary roots. Exact rational isolation gives one, three and one roots on the three quartet inputs and correctly identifies the separate true triple-root control. The midpoint quartet input is retained as `axial/cusp-repro/mesh-65536-.001404-1.dat.gz` under the named flight evidence directory.

An [isolated research build](../master-equation-closure/collinear-research/analysis/smooth-reception-cubic-fold-2026-11-23.md#an-isolated-centered-residual-experiment) adds the mean-value enclosure of the residual on an ambiguous source-time cell. It certifies all 22 ordinary inputs, including the five falsely unresolved inputs, while retaining the true double- and triple-root dispositions. Before production adoption, assess broader resource cost, admission of exact versus error-carrying histories, strict-past and join semantics, and complement coverage under the existing service contract. A general exact-polynomial fallback also requires its own cost and contract assessment.

The [expanded preparation survey](analysis/smooth-short-range-trajectory-qualification-2026-11-23.md#singularities-and-next-qualification) now covers 120 exact cubics and 48 error-carrying histories. The [free ordinary affine-source check](analysis/ordinary-affine-fold-2026-11-23.md) now detects proven finite-age transverse folds on a proposed quadratic receiver step. Its local supports include self and partner arrivals. General accelerated emitters, unresolved near-grazing cases, whole-step complement coverage, constrained candidates and their cost remain open.

## Queued

### EOM-007 — EOM application surface

- **Status:** Queued
- **Priority object:** `eom_application_surface`
- **Request / acceptance:** Complete retained-history import, duration/step controls, precision display, progress, cancellation, checkpointing, convergence, failure diagnostics, and provenance for bounded populations.
- **Shared mode-design dependency (operator-selected 2026-10-10):** Specify solver-owned alternative Master Equation and speed-regime selection, with canonical interaction and no speed limit as the default. Keep optional geometric constraints separate, preserve mode identity through requests, output and restart, reject unsupported combinations, and retain existing canonical behavior through an explicit contract extension or successor. [The common design](manuscript.md#9-equation-modes-and-precise-analytical-methods) also permits independently checked precise analytical results/reductions when their measured cost is substantially lower. Surface consumes this capability; it does not implement a separate solver. This adds a design dependency without reporting implementation or changing local/global ranking.
- **Selected provider interface:** The [reviewed implementation design](contracts/equation-provider-design-v1.md) supplies the full provider/Surface roadmap. Stage A retains its [compatibility receipt](analysis/equation-provider-stage-a-inventory-2026-10-10.md), and [Stage B](analysis/equation-provider-stage-b-2026-10-10.md) supplies typed constrained evolution with its [separate review](analysis/equation-provider-design-review-2026-10-10.md). Operator-selected [Stage C](analysis/equation-provider-stage-c-2026-10-11.md) delivers three domain/halt selections, consumer-neutral [v2 transport](contracts/evolution-contract-v2.md), durable cancellation and model/preparation-bound v8 restart. [Stage D](analysis/equation-provider-stage-d-2026-10-11.md), with its [separate review](analysis/equation-provider-stage-d-review-2026-10-11.md), qualifies one bounded spherical 3:3 calculation in the declared memory and ordinary chart. [Stage E](analysis/equation-provider-stage-e-2026-10-11.md) supplies bounded shared consumer records, the spherical app and desktop/narrow viewport verification with separate source/receipt review. These completed subdependencies do not complete EOM-007 or authorize later scientific extensions.
- **Selected logarithmic increment (operator-selected 2026-11-01):** ✓ Done at bounded numerical/engineering grade — `logarithmic/v1` uses the shared ordinary host, whole-slab inclusion/derivative proof, exact affine or certified circular preparation, coherent speed strictly below one, separated strictly-past partner roots, capability-driven Node/browser selection and v8 publication reconstruction. The [manuscript](manuscript.md#logarithmic-provider-and-its-bounded-ordinary-root-domain) binds the exact law, limitations and independent controls; the [qualification record](work-log.md#logarithmic-provider-qualification--2026-11-01) owns reproduction and measured results. Unsupported combinations decline. This completes this selected dependency, not EOM-007, canonical adoption or physical assembly acceptance.
- **Evidence / blocker:** Borg already provides the current run-control consumer surface. Queue remaining surface work behind the coupled retained-history and precision acceptance boundary.
- **Exploratory equation increment:** ✓ Done for the eleven bounded v2 profiles recorded in the [work log](work-log.md#2026-11-23--exploratory-equation-provider-expansion). Their uncovered boundary and certified routes are listed with the [solver interface](../../../src/eom/README.md#exploratory-research-equations).
- **Completion:** The run/inspect surface exposes no app-local solver path and passes focused consumer integration checks.

### EOM-015 — EOM solver manuscript development

- **Status:** Queued
- **Priority object:** `eom_solver_manuscript_development`
- **Request / acceptance:** Expand the operator-requested [brief manuscript outline](manuscript.md) into a coherent account of delayed-history computation, complete roots, coupled evolution, error and precision, independent validation, performance architecture and evidence interpretation. The 2026-09-10 operator decision accepts the outline for the current manuscript campaign and queues full development here.
- **Mode and method treatment:** Include the 2026-10-10 operator-selected shared equation/speed-mode requirement, canonical/unrestricted default, versioned contract boundary and precise analytical methods, preserving the distinction between accepted design, implemented capability and measured cost.
- **Timing / dependencies:** Develop incrementally as the implementation and evidence mature. Revisit the manuscript when EOM-008 or EOM-009 produces accepted architecture evidence and especially when EOM-010 GPU work starts; develop its GPU chapter alongside that work. This documentation task does not reactivate deferred accelerator or scale execution and does not displace EOM-007 as the immediate task.
- **GPU emphasis:** Explain kernel decomposition, irregular root workloads, history and certificate layout, device memory, transfers, synchronization, deterministic reductions, precision escalation, CPU fallback and multi-GPU boundaries. Require independent references as well as CPU agreement, and report measured end-to-end wall time and resource use on matched workloads, including certification, transfer and fallback costs. Use $c_f=1$ in new numerical examples; do not present exploratory kernels as accepted EOM evolution.
- **Evidence / blocker:** The outline is a plan, not a full source audit or capability claim. Before making implementation-status statements, reconcile live contracts, code and dated evidence, including historical compatibility language and negative results. Inventory source coverage and preserve established distinctions between numerical acceptance and physical conclusions.
- **Completion / falsifier:** Produce the developed explanation with source coverage and independent fidelity review; identify each implemented, proposed and unresolved method at its supported grade. The GPU chapter must track the actual architecture and acceptance evidence, or state exactly which obligations remain open. Reopen any passage whose cited source version, independent control or measured performance envelope no longer supports it.

## Deferred / blocked

### EOM-006 — First binary and claim outcome gates

- **Status:** Deferred / blocked
- **Priority object:** `first_binary_and_claim_outcome_gates`
- **Request / acceptance:** Apply the base EOM contract to a complete binary/claim run with histories, partner/self roots, event routes, long-horizon evolution, convergence, and perturbation stability.
- **Evidence / blocker:** EOM-002 is complete; this depends on EOM-003 through EOM-005. Scientific fate booking belongs to Braid Program.
- **Completion:** The run packet passes the frozen contract or returns a declared failure without overclaiming.

### EOM-008 — Performance architecture survey and baseline

- **Status:** Deferred / blocked
- **Priority object:** `performance_architecture_survey_and_baseline`
- **Request / acceptance:** Extend measured CPU, SIMD, hierarchy, precision, storage, and output baselines through $10^4$, $10^5$, and $10^6$ paths after the immediate kernel is executable.
- **Evidence / blocker:** Later-scale contractual goal.
- **Completion:** Reproducible profiles cover the declared ladder and expose dense/noncompressible failures.

### EOM-009 — Large-population algorithmic scaling

- **Status:** Deferred / blocked
- **Priority object:** `large_population_algorithmic_scaling`
- **Selected bounded execution complete (2026-10-12):** The [final independent reconciliation](analysis/matched-pair-review-window-2-closeout-2026-10-12.md) accepts live library-port qualification through bounded Stage 3, including whole-step propagation/grouping, workers and run-record replay. New work stopped early at 21:27Z; preservation/applied stop were confirmed and the heartbeat paused at 21:30Z. Defaults stay one worker and disabled grouping, with its measured accuracy limitation. At that October 12 closeout, ordinary checkpoint/transport adoption remained open; the subsequent [October 14 final acceptance](analysis/matched-pair-review-ordinary-final-live-2026-10-14.md) completes its selected bounded interface/replay scope. Broader EOM-009 scaling remains open; the broader item's ranking/status is unchanged.
- **Request / acceptance:** Extend the certified causal index from block exclusion plus exact surviving-pair evaluation to certified active aggregation for large populations. The target is an FMM-like reduction of both causal-root discovery and acceleration accumulation over receiver membership, source membership, and source-time slabs, while preserving exact fallback and fail-closed dense admission. This is an algorithmic enhancement to the EOM solver, not a change to the Master Equation or an imported physical law.
- **Operator-selected bounded integration (2026-10-11):** ✓ Done — scoping and [Stage 1 live qualification](analysis/matched-pair-review-stage-1-live-2026-10-11.md): the default-disabled complete-common-slab canonical snapshot route has two logical identities, one interval and one two-slice debit, independent containment/negative controls and disabled compatibility. Contract reconciliation and both scratch findings are closed in the bound live state. The [integration scope](contracts/matched-pair-enclosure-integration-scope.md) retains the six-hour serial stages: Claude implements, Codex reviews/coordinates. ✓ Done — [exact piecewise live qualification](analysis/matched-pair-review-stage-2-live-2026-10-11.md), including the independently derived nontrivial causal-root join control. The initially remaining Stage 2 error-carrying/generated-history obligation was subsequently accepted at the selected bounded Stage 3 scope; the [independently accepted canonical control and conditional theorem](analysis/matched-pair-review-stage-3-addendum-1-2026-10-11.md) release a bounded scratch carrier prototype with actual budgets and two-step inheritance checks. The [version 3 independent review](analysis/matched-pair-review-stage-3-addendum-4-2026-10-11.md) closes all three reproduced admission findings and accepts the bounded in-process prototype after independent mutation and rational receipt checks; the [version 2 C++ review](analysis/matched-pair-review-stage-3-cpp-candidate-v2-2026-10-12.md) closes publication/time obligations and independently accepts bounded producer/tube-snapshot evidence; narrow live integration was released within the selected window but was not applied; frozen truths are preserved and that authority expired at cutoff. The renewed-window [live-port/design review](analysis/matched-pair-review-stage-3-live-port-and-design-2026-10-12.md) accepts the bounded live library port and releases serial validated accepted-state evolution without grouping; the [final renewed-window closeout](analysis/matched-pair-review-window-2-closeout-2026-10-12.md) subsequently accepts the bounded live validated evolution route, whole-step grouping, deterministic workers and run-record replay. The [October 13 substantive review](evidence/ops-032-solver-substantive-review-2026-10-13.md) records this control reconciliation. Defaults remain one worker and disabled grouping; the [October 14 final acceptance](analysis/matched-pair-review-ordinary-final-live-2026-10-14.md) subsequently completes selected O0–O4 ordinary bridge/persistence/shared-transport integration at bounded interface/replay grade. Unsupported geometries and physical trajectory acceptance remain open. Broader scaling remains deferred; neither ranking nor EOM-009's full completion gate changes.
- **Selected ordinary integration complete (2026-10-14), ✓ Done — bounded interface/replay grade:** [Independent final acceptance](analysis/matched-pair-review-ordinary-final-live-2026-10-14.md) closes O0–O4 and [peer stop/preservation](evidence/matched-pair-ordinary-integration-closeout-2026-10-14.md) verifies applied stop and exact owned compute clear. Automation PAUSED at 15:36Z; current ordinary-integration action is retired. Broader EOM-009 scaling/unsupported-domain/physical/cost work remains deferred. Defaults, frozen truth and Surface controls persist; three declared interface differences, worker metadata exception and detailed configure-log gap remain explicit.
- **Mathematical target:** For receiver $i$ at accepted time $T$, every contributing source-history branch must satisfy $g_{ij}(T,S)=\lVert\mathbf X_i(T)-\mathbf X_j(S)\rVert-c_f(T-S)=0$. An admitted active source block $B$ must return a certified enclosure $\mathbf A_{iB}\in\widetilde{\mathbf A}_{iB}+\mathcal E_{iB}$ for each receiver, where $\mathcal E_{iB}$ covers root-count and branch-topology uncertainty, source-history approximation, kernel approximation, expansion or interpolation truncation, rounding, and deterministic reduction. Apply $c_f=1$ in every numerical fixture and benchmark.
- **Algorithmic precedent and boundary:** Use Greengard and Rokhlin, [“A Fast Algorithm for Particle Simulations”](https://doi.org/10.1016/0021-9991(87)90140-9) (1987), and Carrier, Greengard, and Rokhlin, [“A Fast Adaptive Multipole Algorithm for Particle Simulations”](https://doi.org/10.1137/0909044) (1988), as comparison precedents for hierarchical spatial clustering, admissibility, expansion, translation, and exact near-block evaluation. Those methods address an instantaneous spatial kernel; they do not certify delayed path-history roots, branch creation or loss, source-time boundaries, or EOM correctness.
- **Independent reference first:** Before changing the production aggregation path, freeze separately authored small-population controls: exhaustive ordered-pair root enumeration and acceleration summation, plus analytically known stationary and linear-history cases where available. Production and reference implementations must not be modified together to manufacture agreement. Each check must identify whether it establishes root completeness, branch identity, acceleration enclosure, accepted-state agreement, or only deterministic replay.
- **Certified admission work:** Define receiver/source/history block bounds strong enough to prove causal ordering and a stable contributing-root/branch ledger across the whole admitted block. A block containing a possible zero of its residual enclosure, a root birth or merger, a fold or near-multiple ambiguity, a source-history endpoint crossing, a sharp-chart boundary, or an unresolved self-history case must subdivide or route to exact evaluation. Point estimates, distance cutoffs, occupancy, and density alone cannot admit or exclude a block.
- **Active representation work:** Evaluate multipole, interpolation, low-rank, and kernel-independent representations only on blocks that passed causal and branch certification. Record expansion order or numerical rank, source-time resolution, coefficient/remainder bounds, validity interval, and reconstructible receiver/source/history membership. Reuse across accepted steps is allowed only while those certificates remain valid; invalidation must be deterministic and recorded.
- **Parallel execution work:** Parallelize certified-index construction, traversal, admissible-block transforms, and exact fallback tiles with bounded workers, deterministic receiver ownership, fixed reduction order, cancellation, and single-worker replay. Keep the algorithm and certificate format backend-neutral; EOM-010 owns GPU or heterogeneous realization, and EOM-011 owns distributed history placement and restart.
- **Complete-accounting invariant:** For every accepted step, every ordered relationship, including self-history, must appear exactly once in a disjoint route: certified exclusion, certified active aggregation, exact evaluation, or unresolved failure. The compact ledger must reconstruct each block's membership, time slab, certificate, error debit, fallback reason, and reduction position. No approximation may silently omit a relationship or collapse distinct causal branches.
- **Benchmark and break-even packet:** Compare direct exhaustive evaluation, the current certified-exclusion-plus-exact-fallback route, and the proposed active-aggregation route on matched stationary, linear, and evolved histories across uniform, clustered, sparse, adversarial, and dense populations. Measure accepted simulated time per wall-clock second, root and branch counts, index nodes visited, excluded and aggregated blocks, exact-pair fallback rate, subdivision depth, expansion order or rank, worker scaling, peak resident memory, history traffic, certificate overhead, and total error-budget use. Report the measured break-even population and geometry; asymptotic notation or reduced pair counts alone do not establish lower cost.
- **Dependencies / blocker:** EOM-002 must supply accepted coupled histories and complete ordered-pair semantics; EOM-004 must supply composable precision and failure budgets; EOM-005 supplies the bounded deterministic CPU execution baseline; and EOM-008 supplies the representative scaling profiles. The accepted [million-path execution architecture](contracts/million-path-certified-execution-architecture.md), [million-path amendment](contracts/evolution-contract-v1-amendment-1-million-path-scale.md), and [far-field contribution enclosure](contracts/far-field-contribution-enclosure.md) own the existing certificate and fallback boundaries. Sparse accelerating ladders and per-pair enclosures do not yet establish evolved-history active aggregation or a million-path route.
- **Completion:** An independent small-population packet establishes the same complete root/branch ledger and encloses the exhaustive acceleration and accepted state; results remain within the declared budget across worker counts and checkpoint continuation; the accounting ledger is complete and reconstructible; representative workloads show a measured break-even benefit; and dense or noncompressible cases subdivide, fall back, or stop without silently advancing. EOM-012 remains the separate million-path performance and acceptance gate.
- **Falsifier:** Reject or redesign the enhancement if any ordered relationship or causal branch is missing or duplicated, an independent-reference acceleration falls outside the declared enclosure, block reuse crosses a certificate boundary, worker count or restart changes a discrete accepted decision beyond policy, measured certificate/fallback overhead removes the claimed benefit, or a workload advances after its completeness or precision budget is unresolved.

Plainly: ordinary FMM groups distant particles using their positions at one time. This task may group work only after proving that an entire receiver/source/history block has the same safe causal structure. Ambiguous blocks return to smaller blocks or exact pair evaluation, so speed never comes from guessing away a delayed interaction.

### EOM-010 — GPU and heterogeneous execution

- **Status:** Deferred / blocked
- **Priority object:** `gpu_multi_gpu_and_heterogeneous_execution`
- **Request / acceptance:** Promote accelerator kernels and return paths only through deterministic reductions, convergence, CPU-reference agreement, and independent-oracle acceptance.
- **Evidence / blocker:** Does not block bounded-population CPU acceptance.
- **Completion:** Every used backend satisfies the declared precision and replay policy.

### EOM-011 — Distributed history streaming and restart

- **Status:** Deferred / blocked
- **Priority object:** `distributed_history_streaming_and_restart`
- **Request / acceptance:** Add distributed immutable history ownership, causal prefetch, atomic manifests, streamed output, and restart.
- **Evidence / blocker:** Depends on accepted local checkpoint/resume and scale architecture.
- **Completion:** Distributed restart reproduces uninterrupted execution within the declared budget.

### EOM-012 — Million-path performance and acceptance gate

- **Status:** Deferred / blocked
- **Priority object:** `million_path_performance_and_acceptance_gate`
- **Request / acceptance:** Pass the million-path amendment with complete compact accounting, nested controls, heterogeneous parity, distributed restart, and dense-workload evidence requiring verification before advancement.
- **Evidence / blocker:** Later capability claim; it does not gate bounded-population migration.
- **Completion:** The amendment’s full acceptance matrix passes.

## Awaiting verification

No rows.

## Verified

### EOM-014 — GPU harness static test reads a removed document

- **Status:** Verified, 2026-09-06; routed here on 2026-09-06 from [OPS-020](../aaa-operations/work-queue.md#ops-020--release-gate-profile-coverage). Repository-state defect only; no solver claim is affected.
- **Priority object:** `gpu_harness_static_test_repair`; unranked, small.
- **Defect:** `tests/solver-gpu-harness-static.test.js` reads `reference/priorities/app-solver/gpu-feasibility-harness.md` at load time and asserts that `priorities.md` links to it. Commit `4ea188081` (2026-07-16) deleted that document, and `priorities.md` no longer links it, so the test has failed with `ENOENT` for seven weeks. Its other two tests, which check that `solver-gpu-harness.html` and `src/apps/solver-gpu-harness/main.js` keep CPU parity and WebGPU detection explicit, never run because the read happens at module scope. Grade: measured on 2026-09-06 by running the file, `git show --name-status 4ea188081`, `find reference -name gpu-feasibility-harness.md`, and `grep` over `priorities.md`. The file is not among the 27 the PR gate can reach, which is why the deletion passed.
- **Decision needed:** Whether the harness's exploratory, non-authoritative status is now stated somewhere else in this lane that the test should read instead, or whether the third test is dropped and the first two kept. Do not restore the deleted document to satisfy the test.
- **Completion:** The file passes with its wiring and parity assertions intact, and the status assertion either points at the live owner of that statement or is removed with the reason recorded here.
- **Repaired, 2026-09-06.** The deleted document's three statements — learning harness, WebGPU `f32` output non-authoritative for precision claims, CPU path the precision authority — have one live owner: decision 12 of [priorities.md](priorities.md), which keeps GPU and accelerator paths as research lanes whose promotion depends on agreement with the independent oracle and declared precision budgets. The test now reads only `priorities.md` and asserts that decision plus the EOM sole-production-target sentence; the wiring and CPU/GPU-parity assertions over `solver-gpu-harness.html` and `main.js` are unchanged. The deleted document was not restored. Result: 3 of 3 tests pass. Grade: measured, by running the file on 2026-09-06.


## Superseded / withdrawn

No rows.


## Recursive Block Exclusion Accelerating-Population Ladder

Folded on 2026-09-05 from `app-solver/analysis/recursive-block-exclusion-accelerating-population-ladder.md`, which was a separate file that had no reader and no promotion route. Content is unchanged apart from heading depth.

#### Status

- Packet id: `eom_recursive_block_exclusion_accelerating_population_ladder/v0`
- Date opened: 2026-07-16
- Claim level: `derived-and-measured-bounded-cpu-evidence`
- Implementation status: `complete-for-declared-accelerating-population-ladder`
- Production authority: none
- Parent packet: [Recursive Block Exclusion Moving-Population Ladder](#recursive-block-exclusion-moving-population-ladder)
- Evidence: [eom-recursive-block-exclusion-accelerating-population-apple-m3-2026-07-16.md](evidence/eom-recursive-block-exclusion-accelerating-population-apple-m3-2026-07-16.md)

#### Closure Target

Measure the unchanged deterministic recursive causal index on accepted accelerating piecewise-cubic retained histories. The round succeeds only if the joined histories retain complete pair accounting, independent exclusion correctness, deterministic membership, full-interval exact fallback, and a measured sparse wall-time advantage over exhaustive exact certification where the control fits the declared envelope.

#### Accelerating-History Fixture Contract

Every receiver and source path contains two contiguous cubic segments over $[0,1]$ and $[1,2]$. Position and velocity agree exactly at the join. Every segment has a nonzero quadratic or cubic position coefficient, so no path is stationary or merely linear. Receiver and source coefficients vary by path, and the second segment changes the acceleration polynomial rather than repeating the first segment.

The sparse fixture contains a small causally active accelerating source band and a far accelerating root-free population. Its root node must remain inconclusive and force deterministic receiver, source, and emission subdivision. The dense fixture must remain noncompressible through the leaf policy and route every admitted relationship to exact fallback or reject the population at resource preflight.

#### Unchanged Correctness And Approximation Boundary

- Build authoritative bounds only from histories explicitly marked accepted.
- Account for every ordered receiver-transmitter relationship, including self-pairs when receiver and source membership share an identity.
- Preserve `logical = excluded + exact + enclosed + unresolved`, with `enclosed = 0` for this path and `unresolved = 0` before acceptance.
- If any emission cell survives exclusion, search that pair's complete retained interval, including both sides of the segment join, exactly.
- Preserve causal ordering and the canonical coincident-endpoint convention.
- Treat every inconclusive block by subdivision, exact fallback, or unresolved rejection.
- Do not add a distance cutoff, sampled-residual decision, neighbor rule, density assumption, active aggregation, multipole, or other approximation.

#### Independent Validation

Use the independently authored decimal interval and exact-pair oracle without modifying it. On a nested small accelerating population:

- expand every `excluded` node into its ordered pairs and emission interval;
- require the decimal oracle to certify zero roots for every expanded row;
- require at least one independently certified active root among exact- fallback pairs over the complete $[0,2]$ interval;
- require at least one excluded or exact search interval to cross the segment join at $S=1$;
- retain coincident geometry and accelerating same-history self-pair controls;
- require identical membership and accounting under repeated runs and the permitted exact-batch thread counts.

#### Performance Ladder

Rebuild before measurement and record source, library, and binary times. Run accelerating sparse populations at $N=128$, $512$, $2{,}048$, and $10{,}000$. The final stage has a declared 120-second wall and 2 GiB resident-memory ceiling. Time traversal plus complete exact certification of every fallback pair.

Run matched one-thread exhaustive controls at $N=128$ and $512$, then stop exhaustive evaluation above its declared one-million-pair ceiling. Report wall seconds, logical pairs, visited blocks, excluded pairs, exact fallback pairs, exclusion ratio, exact-search reduction, peak resident memory, seconds per logical pair, membership fingerprint, and complete-path speedup.

Run the accelerating dense control at $N=128$ and $512$, then apply the same one-million-pair preflight at $N=2{,}048$. Stop the dense ladder at the first resource rejection. Long runs emit heartbeats and remain observed. Cost claims come only from matched end-to-end wall timing.

#### Stop Conditions And Falsifiers

Stop without weakening the certificate if an independently detected root lies in an excluded accelerating block, accounting overlaps or omits membership, an accepted result has nonzero unresolved membership, a retained-history join is not continuous, the sparse complete path fails to outperform matched exhaustive certification, or the declared wall or memory ceiling is exceeded.

Correctness is overturned by any such observation or by any permitted- schedule membership difference. Performance is overturned if the matched sparse advantage disappears under the declared repeat protocol. This packet cannot establish arbitrary evolved-history, million-path, GPU, distributed, active-aggregation, or production-evolution performance.

#### Deliverables

- scoped accelerating benchmark fixtures and tests;
- a focused evidence record under `evidence/`;
- a concise dated [work-log.md](work-log.md) entry;
- measured sparse and dense accelerating-population ladders;
- claim grades and explicit falsifiers.


## Deterministic Recursive Block-Exclusion First Path

Folded on 2026-09-05 from `app-solver/analysis/recursive-block-exclusion-first-path.md`, which was a separate file that had no reader and no promotion route. Content is unchanged apart from heading depth.

#### Status

- Packet id: `eom_recursive_block_exclusion_first_path/v0`
- Date opened: 2026-07-16
- Claim level: `priority-design`
- Implementation status: `complete-for-declared-first-path-round`
- Production authority: none
- Governing contracts: [evolution-contract-v1-amendment-1-million-path-scale.md](contracts/evolution-contract-v1-amendment-1-million-path-scale.md) and [million-path-certified-execution-architecture.md](contracts/million-path-certified-execution-architecture.md)

#### Closure Target

Implement and measure the first deterministic recursive large-population block-exclusion path over accepted retained histories. The path must prove complete ordered-pair accounting and measure the exact pair searches avoided on a staged population ladder. This round ends at CPU recursive exclusion, complete exact surviving-pair fallback, independent correctness controls, and matched performance evidence. It does not include GPU, distributed execution, active-contribution aggregation, or million-path production integration.

#### Required Traversal Contract

The causal index is bounded by a declared node, exact-pair, wall-time, and memory envelope. Each visited receiver-membership, source-membership, and emission-interval block returns exactly one route:

1. `excluded`: an outward-rounded residual enclosure proves the complete block root free;
2. `subdivide`: the enclosure is inconclusive and deterministic child blocks remain;
3. `exact_tile`: the declared leaf policy has been reached, so every covered ordered pair is promoted to complete retained-interval exact certification;
4. `unresolved`: certification or the resource envelope fails, rejecting the candidate window.

Splits are deterministic and may divide receiver membership, source membership, or emission interval. Traversal preserves causal ordering and the canonical coincident-endpoint convention. Authoritative bounds use only accepted retained histories; predictor or rejected candidate histories cannot enter the index.

#### Complete Pair Accounting

Every ordered receiver-transmitter relationship is present, including self-pairs. The disjoint relationship ledger obeys

$$
P_{\mathrm{logical}}
=
P_{\mathrm{excluded}}
+P_{\mathrm{exact}}
+P_{\mathrm{enclosed}}
+P_{\mathrm{unresolved}}.
$$

This first path has no active-contribution enclosure, so $P_{\mathrm{enclosed}}=0$. Acceptance requires $P_{\mathrm{unresolved}}=0$. Time-cell decisions collapse to one complete relationship outcome: if any time cell for a pair survives exclusion, that pair's complete retained interval enters exact certification and the pair is counted only in $P_{\mathrm{exact}}$.

Membership records must be deterministic, complete, and nonoverlapping. An inconclusive block subdivides or falls back to exact evaluation; it is never classified as inactive.

#### Exclusion Implication To Prove

For receiver membership $R$, source membership $B$, emission interval $I$, positive field speed $c_f$, separation enclosure $\mathcal D_{RB}(I)=[d^-_{RB},d^+_{RB}]$, and causal-delay enclosure $\Delta_{RB}(I)=[\Delta^-_{RB},\Delta^+_{RB}]$, the outward residual enclosure is

$$
\mathcal G_{RB}(I)
=
\left[
d^-_{RB}-c_f\Delta^+_{RB},
d^+_{RB}-c_f\Delta^-_{RB}
\right].
$$

The implementation evidence must state the inclusion proof: every covered pair-time residual lies in $\mathcal G_{RB}(I)$; therefore, if $0\notin\mathcal G_{RB}(I)$, no covered pair-time point satisfies the causal root equation. The proof must identify the outward-rounding implementation and the accepted-history inputs that support the bounds.

#### Prohibited Approximations

This path cannot use distance cutoffs, sampled-residual decisions, neighbor heuristics, average-density assumptions, active-force aggregation, multipoles, or another approximation. It cannot silently drop a retained-history contribution. A resource or certification failure produces `unresolved` and rejects the candidate result.

#### Independent Validation Matrix

Do not modify an independent oracle in the same change as the EOM solver implementation. Compare the block results against the existing independently authored decimal-interval and exact-pair oracles and against analytically known constant-history cases.

Required adversarial controls are:

- a root-free block;
- an active-root block;
- interval overlap near zero;
- coincident geometry;
- self-pairs;
- a dense noncompressible population.

The controls must show that no independently detected active root lies inside an `excluded` block. Repeated runs and every permitted thread count must emit byte-identical membership and accounting.

#### Performance Ladder

Rebuild before measurement and record source, static-library, and executable timestamps. Run staged populations such as $N=128$, $512$, $2{,}048$, and $10{,}000$, stopping safely when the declared wall-time or memory ceiling is reached. Use both sparse/root-free and dense/inconclusive populations.

Where exhaustive exact-pair evaluation is feasible, compare it with recursive block traversal under matched histories, reception time, emission interval, numeric policy, thread count, and host load. Report:

- wall seconds;
- logical pairs;
- visited blocks;
- excluded pairs;
- exact fallback pairs;
- exclusion ratio;
- exact-search reduction;
- peak memory;
- seconds per logical pair.

Cost conclusions come only from matched wall timing, not from block or cell counts. Long runs emit a heartbeat and remain observed until completion or a declared stop.

#### Stop Conditions

Stop and report without weakening the certificate if:

- an independently detected root lies in an `excluded` block;
- membership accounting is incomplete or overlapping;
- the dense workload does not fit the declared resource envelope; or
- recursive traversal does not outperform exhaustive evaluation on the intended sparse case.

#### Deliverables And Falsifiers

The round delivers a scoped EOM solver implementation and tests, a focused record under `evidence/`, a concise dated entry in [work-log.md](work-log.md), measured compression and performance results, and claim grades on every conclusion.

Correctness is overturned by any independently detected root inside an `excluded` membership, any duplicate or missing ordered pair, any accepted result with nonzero unresolved membership, any nonaccepted history used to build an authoritative bound, or any permitted schedule that changes the membership ledger. Performance is overturned when a matched sparse control does not reduce wall time relative to exhaustive exact-pair certification, or when the reported advantage disappears under the declared repeat protocol.


## Recursive Block Exclusion Moving-Population Ladder

Folded on 2026-09-05 from `app-solver/analysis/recursive-block-exclusion-moving-population-ladder.md`, which was a separate file that had no reader and no promotion route. Content is unchanged apart from heading depth.

#### Status

- Packet id: `eom_recursive_block_exclusion_moving_population_ladder/v0`
- Date opened: 2026-07-16
- Claim level: `derived-and-measured-bounded-cpu-evidence`
- Implementation status: `complete-for-declared-moving-population-ladder`
- Production authority: none
- Parent packet: [Deterministic Recursive Block-Exclusion First Path](#deterministic-recursive-block-exclusion-first-path)
- Evidence: [eom-recursive-block-exclusion-moving-population-apple-m3-2026-07-16.md](evidence/eom-recursive-block-exclusion-moving-population-apple-m3-2026-07-16.md)

#### Closure Target

Measure the existing deterministic recursive causal index on accepted nonstationary retained histories without changing its exclusion implication, relationship accounting, exact-fallback rule, or prohibited-approximation boundary. The round succeeds only if moving sparse populations retain complete pair accounting, independent exclusion correctness, deterministic membership, and a measured wall-time advantage over exhaustive exact certification where that control fits the declared envelope.

#### Moving-History Fixture Contract

Every receiver and source path has a continuous accepted retained history with nonzero velocity over the searched interval. The primary ladder uses distinct linear histories, which are exact degree-one members of the existing piecewise-cubic representation. Receiver and source velocities vary by path so the block position hulls and exact causal residuals genuinely depend on emission time; a translated stationary population does not satisfy this packet.

The sparse fixture contains a small causally active moving source band and a far moving root-free population. Its root block must be inconclusive, forcing recursive receiver, source, and emission subdivision before the index can separate exclusions from complete exact fallback. The dense fixture keeps the declared leaf population inconclusive and must either send all relationships to exact fallback or reject the population at resource preflight.

#### Unchanged Correctness Boundary

- Build authoritative bounds only from histories explicitly marked accepted.
- Account for every ordered receiver-transmitter relationship, including self-pairs when receiver and source membership share an identity.
- Preserve `logical = excluded + exact + enclosed + unresolved`, with `enclosed = 0` for this path and `unresolved = 0` before acceptance.
- If any emission cell survives exclusion, search that pair's complete declared retained interval exactly.
- Preserve causal ordering and the canonical coincident-endpoint convention.
- Treat every inconclusive block by subdivision, exact fallback, or unresolved rejection.
- Do not add a distance cutoff, sampled-residual decision, neighbor rule, density assumption, active aggregation, multipole, or other approximation.

#### Independent Validation

Use the independently authored decimal-interval and exact-pair oracle without modifying it. On a nested small moving population:

- expand every `excluded` block into its covered ordered pairs and emission interval;
- require the decimal oracle to certify zero roots for every expanded row;
- require at least one independently certified active root among the pairs promoted to exact fallback;
- include moving coincident geometry and a moving same-history self-pair in the retained regression set;
- require byte-identical membership and accounting across repeated runs and the permitted exact-batch thread counts.

#### Performance Ladder

Rebuild before measurement and record source, library, and binary times. Run moving sparse populations at $N=128$, $512$, $2{,}048$, and $10{,}000$, with a declared 90-second wall and 2 GiB resident-memory ceiling for the final stage. Time the complete path: recursive traversal plus complete exact certification of every fallback pair.

Run matched one-thread exhaustive exact-pair controls at $N=128$ and $512$, then stop exhaustive evaluation when its declared one-million-pair ceiling is exceeded. Report wall seconds, logical pairs, visited blocks, excluded pairs, exact fallback pairs, exclusion ratio, exact-search reduction, peak resident memory, seconds per logical pair, membership fingerprint, and complete-path speedup.

Run the moving dense control at $N=128$ and $512$, then apply the same one-million-pair preflight at $N=2{,}048$. Stop the dense ladder at the first resource rejection and do not launch a later dense stage.

Long runs emit a heartbeat and remain observed. Cost conclusions come only from matched end-to-end wall timing.

#### Stop Conditions And Falsifiers

Stop without weakening the certificate if an independently detected root lies in an excluded moving block, pair accounting overlaps or omits membership, an accepted result has nonzero unresolved membership, the moving sparse complete path fails to outperform matched exhaustive certification, or the declared wall or memory ceiling is exceeded.

Correctness is overturned by any such observation or by any difference in membership under a repeated permitted schedule. Performance is overturned if the matched moving sparse advantage disappears under the declared repeat protocol. No result from this packet establishes arbitrary accelerating- history, million-path, GPU, distributed, or production-evolution performance.

#### Deliverables

- scoped moving-population benchmark fixtures and tests;
- a focused evidence record under `evidence/`;
- a concise dated [work-log.md](work-log.md) entry;
- measured sparse and dense moving-population ladders;
- claim grades and explicit falsifiers.
