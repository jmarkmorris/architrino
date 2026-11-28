#include "architrino/eom/EquationRegistry.hpp"
#include "architrino/eom/Checkpoint.hpp"
#include "architrino/eom/Decimal.hpp"
#include "EquationSourceIdentity.hpp"
#include "ResearchEquationProvider.hpp"

namespace architrino::eom {
std::string logarithmic_capability_json();
std::string logarithmic_surface_capability_json();

bool smooth_reception_selected(const NativeCoupledEvolutionRequest& r) {
  return r.equation_selection && (r.equation_selection->composition_id == "smooth-short-range/v1" ||
      r.equation_selection->composition_id == "smooth-short-range-surface/v1");
}

RadialKernel selected_sharp_radial_kernel(const NativeCoupledEvolutionRequest& r) {
  if (smooth_reception_selected(r)) return RadialKernel::smooth_short_range;
  if (logarithmic_equation_selected(r)) return RadialKernel::logarithmic_inverse_distance;
  return RadialKernel::canonical_inverse_square;
}

bool retained_publication_required(const NativeCoupledEvolutionRequest& r) {
  return r.surface_geometry.has_value() || logarithmic_equation_selected(r) ||
      (smooth_reception_selected(r) && r.error_bound_checking == "strict");
}

void admit_coherent_ordinary_preparation(const RetainedHistory& history, RadialKernel kernel) {
  const bool smooth = kernel == RadialKernel::smooth_short_range;
  const char* code = smooth ? "smooth_preparation_not_certified" : "logarithmic_preparation_not_certified";
  const bool circular = history.uniform_circular_endpoint_certificate().has_value();
  if (!circular && !smooth && history.segments().size() != 1)
    throw EquationAdmissionError(code, "use one exact affine segment or a certified circular factory history");
  for (const auto& segment : history.segments()) {
    if (!circular) {
      // RetainedHistory checks exact decimal joins of both state components.
      // Zero error bounds make that check equality for each prepared cubic.
      for (std::size_t k = 0; k < 3; ++k) {
        if (equation_decimal_identity(segment.position_error_tokens()[k]) != "0" ||
            equation_decimal_identity(segment.velocity_error_tokens()[k]) != "0")
          throw EquationAdmissionError(code, "prepared polynomial segments require exact zero errors");
        if (!smooth && (equation_decimal_identity(segment.coefficient_tokens()[k][2]) != "0" ||
                        equation_decimal_identity(segment.coefficient_tokens()[k][3]) != "0"))
          throw EquationAdmissionError(code, "logarithmic polynomial preparation requires a single exact affine segment");
      }
    }
    const Interval domain(segment.t_start_interval().lower(), segment.t_end_interval().upper());
    if (!(norm(segment.velocity_interval(domain)).upper() < 1))
      throw EquationAdmissionError(code, "ordinary retained history requires certified speed below one");
  }
}

void admit_direct_sharp_publication(const NativeCoupledEvolutionRequest& r) {
  if (r.integration_method != kOrdinaryIntegrationSelection || r.chart_policy != "sharp" ||
        !r.joint_histories.empty() || !r.joint_root_point_states.empty() ||
        !r.adjudicated_finite_width_pairs.empty() || r.joint_state_fallback_already_applied ||
        r.allow_pending_finite_width_exit || r.use_synchronized_multirate_publication ||
        r.use_quarter_step_publication || r.use_certificate_cost_feedback ||
        r.force_event_precision_escalation || r.matched_pair_enclosure_policy != "disabled" ||
        r.validated_population_evidence || equation_decimal_identity(r.far_field_enclosure_fraction) != "0")
    throw EquationAdmissionError("unsupported_model_combination",
        "selected interaction requires direct ordinary sharp rows and synchronized two-half publication");
}

void require_canonical_equation_operation(const NativeCoupledEvolutionRequest& r) {
  const auto& p = require_equation_provider(r);
  if (p.descriptor().id != "canonical/v1")
    throw EquationAdmissionError("unsupported_model_combination", "this event/checkpoint operation is canonical-only; selected providers require their supported provider-aware routes");
}
void require_legacy_checkpoint_equation(const NativeCoupledEvolutionRequest& r) {
  require_canonical_equation_operation(r);
  if (r.equation_selection && r.equation_selection->speed_domain != "unrestricted")
    throw EquationAdmissionError("unsupported_model_combination", "v7 binds legacy unrestricted canonical evolution only; selected domains require v8");
}
std::string equation_snapshot_identity(const NativeCoupledEvolutionRequest& r) {
  if (retained_publication_required(r)) return retained_request_identity(r);
  if (r.equation_selection && r.equation_selection->speed_domain != "unrestricted") return inspect_equation_model(r).digest;
  return {};
}

std::string equation_build_identity_json() {
  return "{\"buildDigest\":" +
      equation_json_quote(detail::kEquationBuildDigest) +
      ",\"configurationDigest\":" +
      equation_json_quote(detail::kEquationConfigurationDigest) +
      ",\"sourceDigest\":" + equation_json_quote(detail::kEquationSourceDigest) +
      "}";
}

ResolvedEquationModel inspect_equation_model(
    const NativeCoupledEvolutionRequest& request) {
  const auto& provider = require_equation_provider(request);
  const auto& descriptor = provider.descriptor();
  const auto& plan = provider.plan();
  const EquationSelection selected =
      request.equation_selection.value_or(EquationSelection{});
  const auto number = [](const std::string& token) {
    return equation_json_quote(equation_decimal_identity(token));
  };
  const bool surface = request.surface_geometry.has_value();
  const bool logarithmic = logarithmic_equation_selected(request);
  const bool legacy = descriptor.id == "canonical/v1" && selected.speed_domain == "unrestricted";
  DisplayEvaluationRequest display_model;
  select_research_display_equation(request, display_model);
  const bool causal_band = display_model.research_equation == DisplayResearchEquation::triangular_reception;
  const bool smooth = display_model.research_equation == DisplayResearchEquation::smooth_short_range;
  const std::string model_binding = smooth ? descriptor.id : surface
      ? (logarithmic ? "logarithmic_surface/v1" : "master_equation_surface/v1")
      : logarithmic ? "logarithmic-potential/v1"
      : descriptor.id == "canonical/v1" ? "master_eom_binding/v1" : descriptor.id;
  const std::string json =
      "{\"build\":" + equation_build_identity_json() +
      ",\"compositionId\":" + equation_json_quote(descriptor.id) +
      ",\"contractId\":\"eom_evolution_contract/v2\"" +
      ",\"definition\":{\"digest\":" +
      equation_json_quote(descriptor.definition_digest) +
      ",\"path\":" + equation_json_quote(descriptor.scientific_definition) +
      "},\"executionProfile\":" +
      equation_json_quote(descriptor.evaluation_profile) +
      ",\"identityScope\":\"resolved-model-bound-by-v8-with-original-preparation-and-numerics;v7-unchanged\"" +
      ",\"legacyModelFingerprint\":" +
      (legacy ? equation_json_quote(native_evolution_model_fingerprint(request)) : "null") +
      ",\"modelBindingId\":" + equation_json_quote(model_binding) +
      ",\"parameters\":{\"causalWidth\":" + number(causal_band
          ? finite_double_token(display_model.causal_width) : smooth ? "0" : request.causal_width) +
      ",\"chartPolicy\":" + equation_json_quote(causal_band ? "triangular_reception" : request.chart_policy) +
      ",\"coreScale\":" + number(causal_band
          ? finite_double_token(display_model.core_scale) : smooth ? "0" : request.core_scale) +
      ",\"coupling\":" + number(request.coupling) +
      ",\"fieldSpeed\":" + number(request.field_speed) +
      (smooth ? ",\"weakeningLength\":" + number(request.coupling) : "") +
      (surface ? ",\"surfaceGeometry\":" + SurfaceGeometry(*request.surface_geometry).canonical_json() +
          ",\"surfaceNumerics\":{\"maximumCells\":" + std::to_string(request.surface_numerics.maximum_cells) +
          ",\"maximumDepth\":" + std::to_string(request.surface_numerics.maximum_depth) +
          ",\"positionTolerance\":" + number(request.surface_numerics.position_tolerance) +
          ",\"tangentVelocityTolerance\":" + number(request.surface_numerics.tangent_velocity_tolerance) + "}" : "") +
      "},\"plan\":" + plan.canonical_json() +
      ",\"planDigest\":" + equation_json_quote(plan.digest()) +
      ",\"schema\":\"eom_resolved_model/v1\""
      ",\"selection\":{\"boundaryPolicy\":" +
      equation_json_quote(selected.boundary_policy) +
      ",\"constraint\":" + equation_json_quote(selected.constraint) +
      ",\"method\":" + equation_json_quote(selected.method) +
      ",\"speedDomain\":" + equation_json_quote(selected.speed_domain) +
      "}}";
  return {json, equation_identity_sha256(json)};
}

std::string equation_capabilities_json() {
  NativeCoupledEvolutionRequest default_request;
  const auto& canonical = require_equation_provider(default_request);
  const auto& descriptor = canonical.descriptor();
  return "{\"build\":" + equation_build_identity_json() +
      ",\"compositions\":[{\"acceptanceBoundary\":" +
      equation_json_quote(descriptor.acceptance_boundary) +
      ",\"constraint\":\"none\",\"evaluationProfile\":" +
      equation_json_quote(descriptor.evaluation_profile) +
      ",\"id\":\"canonical/v1\",\"implemented\":true"
      ",\"independentlyAccepted\":false,\"method\":\"numerical\",\"name\":" +
      equation_json_quote(descriptor.name) +
      ",\"numericRoutes\":{\"availability\":\"existing-canonical-gates-only\""
      ",\"generalStageInterpreter\":false,\"implicitResidual\":false"
      ",\"jointAffine\":\"existing-domain-exclusions-unchanged\""
      ",\"mpfrReplay\":\"existing-domain-exclusions-unchanged\""
      ",\"ordinaryInterval\":\"existing-domain-exclusions-unchanged\"}"
      ",\"defaultSpeedDomain\":\"unrestricted\",\"speedDomains\":[\"unrestricted\",\"inclusive\",\"strict\"]},"
      "{\"definitionDigest\":" +
      equation_json_quote(detail::kSurfaceDefinitionDigest) +
      ",\"id\":\"canonical-surface/v1\",\"implemented\":true"
      ",\"independentlyAccepted\":false,"
      "\"name\":\"Canonical Master Equation with a surface constraint\",\"errorBoundChecking\":[\"none\",\"strict\"]"
      ",\"numericRoutes\":{\"ordinaryInterval\":\"validated-sharp-method-of-steps\",\"jointAffine\":false,\"finiteWidthEvents\":false}"
      ",\"geometries\":[\"sphere\",\"oblate\",\"ring-torus\",\"parallel-rings\"]"
      ",\"preparation\":\"exactly-admitted-circular-factory-family\""
      ",\"solutionDomain\":\"coherent-subwake-paths-and-strictly-past-partner-roots\""
      ",\"speedDomains\":[\"unrestricted\",\"inclusive\",\"strict\"],\"speedModification\":false"
      ",\"checkpoint\":\"v8-revalidated-publication\",\"wireEvolution\":\"v2\""
      ",\"reason\":\"Full-slab root, derivative, inclusion, contraction and dense geometry gates; coherent subwake chart remains required\"}," + logarithmic_capability_json() + "," + logarithmic_surface_capability_json() + research_equation_capabilities_json() + "]"
      ",\"executionMethods\":[{\"method\":\"ordinary\",\"default\":true,\"requestSchema\":\"eom_evolution_request/v2\""
      ",\"responseSchema\":\"eom_evolution_response/v2\",\"checkpointSchema\":\"eom_provider_checkpoint/v8\"},"
      "{\"method\":\"canonical_validated_far_step_evolution/v1\",\"default\":false,\"optIn\":\"execution.method\""
      ",\"requestSchema\":\"eom_evolution_request/v3\",\"inspectionSchema\":\"eom_inspection/v3\""
      ",\"responseSchema\":\"eom_evolution_response/v3\",\"contractId\":\"eom_evolution_contract/v3\""
      ",\"checkpointSchema\":\"eom_provider_checkpoint/v9\",\"compositions\":[\"canonical/v1\"]"
      ",\"speedDomains\":[\"unrestricted\"],\"constraint\":\"none\""
      ",\"domain\":\"Bounded canonical far-step execution; evolve and resume run origin preflight and accepted-step producer admission for retained-past speed, separation, whole-step reception-time and receiver-box coverage, and past emission-root coverage. Unsupported origins decline without validated publication; a later refusal retains only the previously accepted prefix. Inspection does not run origin preflight.\""
      ",\"pairPolicies\":[\"disabled\",\"canonical_whole_step_piecewise_tube/v1\"],\"defaultPairPolicy\":\"disabled\",\"defaultThreadCount\":1"
      ",\"limits\":{\"maximumAcceptedSteps\":[1,1000000],\"maxAttemptsPerStep\":[1,1024],\"maxLowerSignRetries\":[0,1024],\"growthCooldownSteps\":[0,1024]}"
      ",\"requiredControls\":[\"numerics.initialStep\",\"numerics.minimumStep\",\"model.coupling\",\"execution.positionIncrementBudget\",\"execution.velocityIncrementBudget\",\"execution.maximumAcceptedSteps\"]"
      ",\"ordinaryControlRestrictions\":{\"numerics.maximumStep\":\"absent or equal to numerics.initialStep\",\"numerics.maxStepAttempts\":\"absent or 10000\",\"numerics.maxRejectedSteps\":\"absent or 1000\",\"otherwise\":\"refused by name\"}"
      ",\"runtimeOverride\":{\"operation\":\"resume\",\"fields\":[\"threadCount\"],\"evolve\":\"refused\"}"
      ",\"scopesOutsideExecutionDigest\":[\"execution.maximumAcceptedSteps (per invocation)\",\"runtime.threadCount (resume worker override)\"]"
      ",\"restart\":\"full replay from the original request and origin with the record identity; no partial restore; uploaded hashes are never evidence\""
      ",\"resourceBound\":\"admission estimate, not a measured resident-set cost\""
      ",\"capabilityMeaning\":\"interface capability only; not a per-request or physical certification\""
      ",\"independentlyAccepted\":false,\"scientificAcceptance\":false}]"
      ",\"inspectionScope\":\"selection-model-controls-and-supplied-preparation-admission\""
      ",\"providerAwareCheckpoint\":true"
      ",\"schema\":\"eom_equation_capabilities/v1\""
      ",\"speedDomains\":[{\"domain\":\"unrestricted\",\"implemented\":true},"
      "{\"domain\":\"inclusive\",\"implemented\":true,\"boundaryPolicy\":\"halt\"},"
      "{\"domain\":\"strict\",\"implemented\":true,\"boundaryPolicy\":\"halt\"}]"
      ",\"checkpointSchema\":\"eom_provider_checkpoint/v8\""
      ",\"wireLimits\":{\"requestBytes\":33554432,\"maximumDepth\":64,\"population\":1024,\"combinedHistorySegments\":100000,\"memoryBytes\":2147483648,\"concurrentWorkers\":4}"
      ",\"stage\":\"C\",\"v2Evolution\":true}";
}

}  // namespace architrino::eom
