#include "ResearchEquationProvider.hpp"

#include "EquationSourceIdentity.hpp"
#include "architrino/eom/CoupledEvolution.hpp"
#include "architrino/eom/SpeedDomain.hpp"

#include <algorithm>
#include <array>

namespace architrino::eom {
namespace {

using Model = DisplayResearchEquation;
constexpr auto kDefinition =
    "reference/priorities/master-equation-closure/equation-variants/manuscript.md";

class ResearchProvider final : public EquationProvider {
 public:
  ResearchProvider(const char* id, const char* name, const char* anchor, Model model,
                   double width = 0, double core = 0)
      : descriptor_{id, name, std::string(kDefinition) + "#" + anchor,
                    detail::kResearchEquationDefinitionDigest,
                    "ordinary-exploratory-point/v1",
                    "Exploratory ordinary point evolution with retained-history domain checks."},
        model_(model), width_(width), core_(core),
        plan_{std::string(id), {
            {"geometry", geometry_id(), "retained-history", "reception-data", {}},
            {"interaction", id, "reception-data", "receiver-accelerations", {"geometry"}},
        }} {}

  const EquationProviderDescriptor& descriptor() const noexcept override { return descriptor_; }
  const EquationPlan& plan() const override { return plan_; }

  bool instantaneous() const {
    return model_ == Model::instantaneous_weber || model_ == Model::darwin;
  }

  bool pair_only() const {
    return instantaneous() || model_ == Model::delayed_weber;
  }

  void admit(const NativeCoupledEvolutionRequest& request) const override {
    const auto& selection = *request.equation_selection;
    admit_speed_selection(selection);
    if (selection.constraint != "none" || selection.method != "numerical" ||
        request.surface_geometry || request.error_bound_checking != "none" ||
        request.chart_policy != "sharp") {
      throw EquationAdmissionError("unsupported_model_combination",
          descriptor_.id + " requires unconstrained ordinary evolution with Error bound checking None.");
    }
    require_native_ordinary_method(request, descriptor_.id.c_str());
    if (equation_decimal_identity(request.field_speed) != "1e0") {
      throw EquationAdmissionError("invalid_normalized_field_speed",
                                   "research equations require exact field_speed=1");
    }
    // Empty histories are allowed for model-only inspection.
    if (request.paths.empty()) return;
    if (pair_only() && request.paths.size() != 2) {
      throw EquationAdmissionError("unsupported_preparation",
                                   descriptor_.id + " requires exactly two paths.");
    }
    if (research_equation_requires_subwake_history(model_) &&
        std::any_of(request.paths.begin(), request.paths.end(), [](const auto& path) {
          return !(path.history.nominal_speed_upper_bound() < 1);
        })) {
      throw EquationAdmissionError("unsupported_preparation",
                                   descriptor_.id + " requires subwake retained histories.");
    }
  }

  NativeAccelerationSnapshotCertificate evaluate(const EquationEvaluationContext&) const override {
    throw EquationAdmissionError("unsupported_model_combination",
                                 "this equation has no certified acceleration snapshot route");
  }

  void configure(DisplayEvaluationRequest& display) const {
    display.research_equation = model_;
    if (model_ == Model::triangular_reception) {
      display.causal_width = width_;
      display.core_scale = core_;
    }
  }

  std::string capabilities() const {
    const auto& d = descriptor_;
    return "{\"id\":" + equation_json_quote(d.id) +
           ",\"name\":" + equation_json_quote(d.name) +
           ",\"definitionDigest\":" + equation_json_quote(d.definition_digest) +
           ",\"implemented\":true,\"independentlyAccepted\":false"
           ",\"constraint\":\"none\",\"method\":\"numerical\",\"errorBoundChecking\":[\"none\"]"
           ",\"speedDomains\":[\"unrestricted\",\"inclusive\",\"strict\"]"
           ",\"defaultSpeedDomain\":\"unrestricted\",\"executionMethods\":[\"ordinary\"]"
           ",\"evaluationProfile\":" + equation_json_quote(d.evaluation_profile) +
           ",\"acceptanceBoundary\":" + equation_json_quote(d.acceptance_boundary) +
           ",\"preparation\":" + equation_json_quote(pair_only() ? "two-path" : "retained-history") +
           ",\"solutionDomain\":" + equation_json_quote(solution_domain()) + "}";
  }

 private:
  const char* geometry_id() const {
    if (instantaneous()) return "same-time-geometry/v1";
    if (model_ == Model::triangular_reception) return "causal-band-integral/v1";
    return "point-causal-roots/v1";
  }

  const char* solution_domain() const {
    if (model_ == Model::darwin) return "two paths, speed at most 0.1 and |signed coupling| / range at most 0.05";
    if (model_ == Model::instantaneous_weber) return "two separated paths with a regular acceleration solve";
    if (model_ == Model::three_halves) return "separated ordinary causal roots";
    if (model_ == Model::triangular_reception) return "subwake retained histories covering the causal band, including self reception";
    return "subwake retained histories with separated, strictly past partner roots";
  }

  EquationProviderDescriptor descriptor_;
  Model model_;
  double width_;
  double core_;
  EquationPlan plan_;
};

const auto& providers() {
  static const std::array providers{
      ResearchProvider("amplitude-gradient/v1", "Amplitude gradient",
                       "6-amplitude-gradient-response-on-the-selected-regular-pair-domain",
                       Model::amplitude_gradient),
      ResearchProvider("maxwell-e/v1", "Maxwell-shaped E",
                       "7-complete-maxwell-shaped-transmitter-response", Model::maxwell_e),
      ResearchProvider("maxwell-e-m/v1", "Maxwell-shaped E+M",
                       "8-complete-maxwell-shaped-receiver-response", Model::maxwell_e_m),
      ResearchProvider("weber-instantaneous/v1", "Weber · instantaneous",
                       "9-weber-inspired-relative-motion-response", Model::instantaneous_weber),
      ResearchProvider("weber-delayed/v1", "Weber · delayed",
                       "9a-selected-delayed-weber-adaptation", Model::delayed_weber),
      ResearchProvider("darwin/v1", "Darwin · low speed",
                       "10-darwin-inspired-low-speed-interaction-comparison", Model::darwin),
      ResearchProvider("radial-three-halves/v1", "Radial · inverse three-halves",
                       "15-other-radial-response-powers", Model::three_halves),
      ResearchProvider("triangular-reception-16-32/v1", "Finite width · 1/16, core 1/32",
                       "11-finite-width-wake-reception", Model::triangular_reception, 1.0/16, 1.0/32),
      ResearchProvider("triangular-reception-16-64/v1", "Finite width · 1/16, core 1/64",
                       "11-finite-width-wake-reception", Model::triangular_reception, 1.0/16, 1.0/64),
      ResearchProvider("triangular-reception-32-32/v1", "Finite width · 1/32, core 1/32",
                       "11-finite-width-wake-reception", Model::triangular_reception, 1.0/32, 1.0/32),
      ResearchProvider("triangular-reception-32-64/v1", "Finite width · 1/32, core 1/64",
                       "11-finite-width-wake-reception", Model::triangular_reception, 1.0/32, 1.0/64),
  };
  return providers;
}

const ResearchProvider* find_provider(const NativeCoupledEvolutionRequest& request) {
  if (!request.equation_selection) return nullptr;
  for (const auto& provider : providers()) {
    if (provider.descriptor().id == request.equation_selection->composition_id) return &provider;
  }
  return nullptr;
}

}  // namespace

const EquationProvider* find_research_equation_provider(const NativeCoupledEvolutionRequest& request) {
  return find_provider(request);
}

void select_research_display_equation(
    const NativeCoupledEvolutionRequest& request, DisplayEvaluationRequest& display) {
  if (const auto* provider = find_provider(request)) provider->configure(display);
}

std::string research_equation_capabilities_json() {
  std::string out;
  for (const auto& provider : providers()) out += "," + provider.capabilities();
  return out;
}

}  // namespace architrino::eom
