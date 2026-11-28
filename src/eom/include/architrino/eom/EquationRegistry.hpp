#pragma once

#include "architrino/eom/EquationProvider.hpp"
#include "architrino/eom/RadialKernel.hpp"

namespace architrino::eom {
class RetainedHistory;

[[nodiscard]] bool logarithmic_equation_selected(const NativeCoupledEvolutionRequest&);
[[nodiscard]] bool smooth_reception_selected(const NativeCoupledEvolutionRequest&);
[[nodiscard]] RadialKernel selected_sharp_radial_kernel(const NativeCoupledEvolutionRequest&);
[[nodiscard]] bool retained_publication_required(const NativeCoupledEvolutionRequest&);
void admit_surface_geometry_and_preparation(const NativeCoupledEvolutionRequest&);
void admit_logarithmic_preparation(const RetainedHistory&);
void admit_coherent_ordinary_preparation(const RetainedHistory&, RadialKernel kernel);
void admit_direct_sharp_publication(const NativeCoupledEvolutionRequest&);

struct ResolvedEquationModel {
  const std::string canonical_json;
  const std::string digest;
};

// Only built-in registered providers can be selected. Unknown or currently
// unavailable combinations throw EquationAdmissionError before computation.
[[nodiscard]] const EquationProvider& require_equation_provider(
    const NativeCoupledEvolutionRequest& request);
// V7 checkpoints and canonical event maps retain their own admission boundary.
void require_canonical_equation_operation(const NativeCoupledEvolutionRequest&);
void require_legacy_checkpoint_equation(const NativeCoupledEvolutionRequest&);
[[nodiscard]] std::string equation_snapshot_identity(const NativeCoupledEvolutionRequest&);
[[nodiscard]] ResolvedEquationModel inspect_equation_model(
    const NativeCoupledEvolutionRequest& request);
[[nodiscard]] std::string equation_capabilities_json();
[[nodiscard]] std::string equation_build_identity_json();

}  // namespace architrino::eom
