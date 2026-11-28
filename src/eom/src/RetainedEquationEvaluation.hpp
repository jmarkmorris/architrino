#pragma once

#include "architrino/eom/CoupledEvolution.hpp"

#include "architrino/eom/EquationProvider.hpp"

namespace architrino::eom::detail {

[[nodiscard]] NativeAccelerationSnapshotCertificate certify_ordinary_model_snapshot(const EquationEvaluationContext&);

// Private implementation seam. Public model-bound APIs perform admission.
[[nodiscard]] NativeAccelerationSnapshotCertificate
certify_retained_acceleration_snapshot(
    const NativeCoupledEvolutionRequest& request,
    const std::vector<NativePublishedPath>& histories,
    const std::string& reception_time,
    const NativeAccelerationSnapshotCertificate* warm_snapshot,
    const std::vector<NativePublishedPath>* warm_histories,
    bool defer_root_precision_escalation);

}  // namespace architrino::eom::detail
