#pragma once

#include "architrino/eom/History.hpp"
#include "architrino/eom/RadialKernel.hpp"

#include <array>
#include <cstddef>
#include <string>
#include <utility>
#include <vector>

namespace architrino::eom {

enum class DisplayResearchEquation {
  none,
  amplitude_gradient,
  maxwell_e,
  maxwell_e_m,
  instantaneous_weber,
  delayed_weber,
  darwin,
  three_halves,
  smooth_short_range,
  triangular_reception,
};

constexpr bool research_equation_requires_subwake_history(DisplayResearchEquation equation) {
  using Model = DisplayResearchEquation;
  return equation == Model::amplitude_gradient || equation == Model::maxwell_e ||
      equation == Model::maxwell_e_m || equation == Model::delayed_weber ||
      equation == Model::triangular_reception;
}

struct DisplayEvaluationPath {
  std::string path_id;
  double charge = 0.0;
  const RetainedHistory* history = nullptr;
};

struct DisplayEvaluationRequest {
  std::vector<DisplayEvaluationPath> paths;
  double reception_time = 0.0;
  double field_speed = 0.0;
  double coupling = 0.0;
  double root_relative_tolerance = 1e-9;
  double source_normal_floor = 0.0;
  double causal_width = 0.0;
  double core_scale = 0.0;
  std::size_t thread_count = 1U;
  bool allow_regulation = true;
  RadialKernel radial_kernel = RadialKernel::canonical_inverse_square;
  DisplayResearchEquation research_equation = DisplayResearchEquation::none;
  double step_duration = 0.0;
};

struct DisplayReceiverAcceleration {
  std::string receiver_path_id;
  std::array<double, 3> acceleration{};
};

struct DisplayPairRootCount {
  std::string receiver_path_id;
  std::string source_path_id;
  std::size_t root_count = 0U;
};

struct DisplayEvaluationResult {
  std::string status;
  std::string failure_code;
  std::vector<DisplayReceiverAcceleration> receiver_accelerations;
  std::vector<DisplayPairRootCount> pair_root_counts;
  std::vector<std::pair<std::string, std::string>> regulated_pairs;
  std::size_t root_pair_count = 0U;
  std::size_t root_count = 0U;
  double emission_to_current_source_ratio_max = 0.0;
  double emission_to_current_source_ratio_sum = 0.0;
  std::size_t emission_to_current_source_ratio_sample_count = 0U;
  double root_wall_seconds = 0.0;
  double acceleration_wall_seconds = 0.0;
  double total_wall_seconds = 0.0;
};

// Display evaluation is deliberately not a certificate. It uses binary64
// point arithmetic, an uncertified root search, and a fixed-order regulated
// quadrature. Its result is suitable only for non-evidence display output.
[[nodiscard]] DisplayEvaluationResult evaluate_display_acceleration(
    const DisplayEvaluationRequest& request);

}  // namespace architrino::eom
