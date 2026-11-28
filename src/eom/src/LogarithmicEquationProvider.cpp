#include "architrino/eom/EquationRegistry.hpp"
#include "architrino/eom/CoupledEvolution.hpp"
#include "architrino/eom/SpeedDomain.hpp"
#include "RetainedEquationEvaluation.hpp"
#include "EquationSourceIdentity.hpp"

#include <algorithm>
#include <set>

namespace architrino::eom {

bool logarithmic_equation_selected(const NativeCoupledEvolutionRequest& r) {
  return r.equation_selection && (r.equation_selection->composition_id == "logarithmic/v1" || r.equation_selection->composition_id == "logarithmic-surface/v1");
}
void admit_logarithmic_preparation(const RetainedHistory& h) {
  admit_coherent_ordinary_preparation(h, RadialKernel::logarithmic_inverse_distance);
}
namespace {
class LogarithmicEquationProvider final : public EquationProvider {
 public:
  const EquationProviderDescriptor& descriptor() const noexcept override { return descriptor_; }
  const EquationPlan& plan() const override {
    static const EquationPlan p{"logarithmic-ordinary-acceleration-plan/v1", {
      {"roots", "canonical-euclidean-roots/v1", "retained-history", "complete-root-ledger", {}},
      {"interaction", "logarithmic-inverse-distance/v1", "complete-root-ledger", "acceleration-contributions", {"roots"}},
      {"reduction", "fixed-pairwise-reduction/v1", "acceleration-contributions", "receiver-total", {"interaction"}},
      {"response", "identity-response/v1", "receiver-total", "receiver-total", {"reduction"}},
      {"speed", "shared-speed-domain-halt/v1", "receiver-total", "receiver-total", {"response"}},
      {"constraint", "no-constraint/v1", "receiver-total", "acceleration-snapshot", {"speed"}}}};
    return p;
  }
  void admit(const NativeCoupledEvolutionRequest& r) const override {
    if (!r.equation_selection || r.equation_selection->composition_id != "logarithmic/v1") throw EquationAdmissionError("unknown_provider", "logarithmic/v1 required");
    const auto& s = *r.equation_selection;
    admit_speed_selection(s);
    if (r.error_bound_checking != "strict" && r.error_bound_checking != "none")
      throw EquationAdmissionError("invalid_error_bound_checking", "error-bound checking must be none or strict");
    if (s.constraint != "none" || s.method != "numerical" || r.surface_geometry ||
        r.chart_policy != "sharp")
      throw EquationAdmissionError("unsupported_model_combination", "logarithmic/v1 requires ordinary sharp, free evolution");
    admit_direct_sharp_publication(r);
    if (equation_decimal_identity(r.field_speed) != "1e0")
      throw EquationAdmissionError("invalid_normalized_field_speed", "logarithmic/v1 requires exact field_speed=1");
    if (!(Interval::decimal_token(r.coupling).lower() > 0))
      throw EquationAdmissionError("invalid_logarithmic_coupling", "coupling is positive kappa_log in normalized units");
    // None evaluates supplied point histories without claiming certified
    // preparation or trajectory bounds. Shared transport/root checks remain.
    if (r.error_bound_checking == "none") return;
    for (const auto& path : r.paths) {
      admit_logarithmic_preparation(path.history);
      require_prepared_speed_domain(path.history, s);
    }
  }
  NativeAccelerationSnapshotCertificate evaluate(const EquationEvaluationContext& c) const override {
    admit(c.request);
    std::set<std::string> expected, actual;
    for (const auto& p : c.request.paths) expected.insert(p.path_id);
    for (const auto& p : c.histories) actual.insert(p.path_id);
    if (expected != actual || actual.size() != c.histories.size())
      throw EquationAdmissionError("logarithmic_history_identity_mismatch", "snapshot population differs from request");
    auto result = detail::certify_retained_acceleration_snapshot(c.request, c.histories,
        c.reception_time, c.warm_snapshot, c.warm_histories, c.defer_root_precision_escalation);
    result.schema = "eom_logarithmic_acceleration_snapshot/v1";
    result.selected_model_identity = equation_snapshot_identity(c.request);
    return result;
  }
 private:
  const EquationProviderDescriptor descriptor_{
    "logarithmic/v1", "Logarithmic-potential Master Equation",
    "reference/priorities/master-equation-closure/equation-variants/logarithmic-potential/manuscript.md#master-equation-before-and-after-a-logarithmic-replacement",
    detail::kLogarithmicDefinitionDigest, "logarithmic-ordinary-sharp-method-of-steps/v1",
    "Inverse-distance response with unchanged transmitter weighting and all positive-delay roots. Bounded coherent subwake history chart, separated ordinary partner roots strictly before step start, full-slab inclusion/contraction. No speed response, surface support, singular continuation or physical acceptance."};
};
}
const EquationProvider& require_logarithmic_equation_provider(const NativeCoupledEvolutionRequest& r) {
  static const LogarithmicEquationProvider p; p.admit(r); return p;
}
}

namespace architrino::eom {
std::string logarithmic_capability_json() {
  LogarithmicEquationProvider p;
  const auto& d = p.descriptor();
  return "{\"id\":\"logarithmic/v1\",\"name\":" + equation_json_quote(d.name) +
    ",\"implemented\":true,\"independentlyAccepted\":false,\"scientificAcceptance\":false"
    ",\"definitionDigest\":" + equation_json_quote(d.definition_digest) +
    ",\"evaluationProfile\":" + equation_json_quote(d.evaluation_profile) +
    ",\"acceptanceBoundary\":" + equation_json_quote(d.acceptance_boundary) +
    ",\"constraint\":\"none\",\"method\":\"numerical\",\"defaultSpeedDomain\":\"unrestricted\""
    ",\"speedDomains\":[\"unrestricted\",\"inclusive\",\"strict\"],\"speedModification\":false"
    ",\"executionMethods\":[\"ordinary\"],\"errorBoundChecking\":[\"none\",\"strict\"],\"chartPolicies\":[\"sharp\"]"
    ",\"parameters\":{\"fieldSpeed\":\"exactly-1\",\"coupling\":\"positive-kappa-log;units-length-squared-per-time-squared-per-charge-product\",\"referenceRadius\":\"absent-from-acceleration\"}"
    ",\"numericRoutes\":{\"ordinaryInterval\":\"full-slab-validated-method-of-steps\",\"jointAffine\":false,\"implicitResidual\":false,\"finiteWidthEvents\":false,\"canonicalFarFieldBounds\":false,\"accelerationMpfr\":false,\"rootMpfr\":true}"
    ",\"preparation\":\"Strict: one-exact-affine-segment-or-certified-circular-factory;coherent-speed-strictly-below-1; None: supplied-point-histories\""
    ",\"solutionDomain\":\"Strict: bounded-separated-ordinary-roots;coherent-speed-strictly-below-1;partner-emissions-strictly-before-step-start; None: exploratory-points-without-error-bounds\""
    ",\"checkpoint\":\"v8-revalidated-publication\",\"wireEvolution\":\"v2\"}";
}
}
