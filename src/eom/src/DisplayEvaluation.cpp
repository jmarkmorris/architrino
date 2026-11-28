#include "architrino/eom/DisplayEvaluation.hpp"
#include <boost/math/tools/cubic_roots.hpp>

#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstddef>
#include <condition_variable>
#include <cstdlib>
#include <exception>
#include <functional>
#include <limits>
#include <mutex>
#include <numbers>
#include <numeric>
#include <optional>
#include <stdexcept>
#include <string>
#include <thread>
#include <utility>
#include <vector>

namespace architrino::eom {
namespace {

using Clock = std::chrono::steady_clock;
using Vector = std::array<double, 3>;

constexpr std::array<double, 8> kGaussNodes{
    0.09501250983763744, 0.28160355077925891,
    0.45801677765722739, 0.61787624440264375,
    0.75540440835500303, 0.86563120238783174,
    0.94457502307323258, 0.98940093499164993};
constexpr std::array<double, 8> kGaussWeights{
    0.18945061045506850, 0.18260341504492359,
    0.16915651939500254, 0.14959598881657673,
    0.12462897125553387, 0.09515851168249278,
    0.06225352393864789, 0.02715245941175409};

double seconds_since(const Clock::time_point& start) {
  return std::chrono::duration<double>(Clock::now() - start).count();
}

bool finite_vector(const Vector& value) {
  return std::isfinite(value[0]) && std::isfinite(value[1]) &&
      std::isfinite(value[2]);
}

Vector add(const Vector& left, const Vector& right) {
  return {left[0] + right[0], left[1] + right[1], left[2] + right[2]};
}

Vector subtract(const Vector& left, const Vector& right) {
  return {left[0] - right[0], left[1] - right[1], left[2] - right[2]};
}

Vector scale(double factor, const Vector& value) {
  return {factor * value[0], factor * value[1], factor * value[2]};
}

double dot(const Vector& left, const Vector& right) {
  return left[0] * right[0] + left[1] * right[1] +
      left[2] * right[2];
}

double norm(const Vector& value) {
  return std::hypot(value[0], value[1], value[2]);
}

Vector evaluate_history(
    const RetainedHistory& history,
    double time,
    bool velocity) {
  Vector result{};
  try {
    result = velocity
        ? history.nominal_velocity(time)
        : history.nominal_position(time);
  } catch (const std::out_of_range&) {
    throw std::runtime_error("display_insufficient_history_depth");
  }
  if (!finite_vector(result)) {
    throw std::runtime_error("display_nonfinite_state");
  }
  return result;
}

struct SourceSummary {
  double speed_upper = 0.0;
  bool sub_field_speed = false;
};

SourceSummary summarize_source(
    const RetainedHistory& history,
    double field_speed) {
  SourceSummary summary{
      .speed_upper = history.nominal_speed_upper_bound(),
      .sub_field_speed = false,
  };
  summary.sub_field_speed = summary.speed_upper < field_speed;
  return summary;
}

struct RootSample {
  double residual = 0.0;
  double source_normal = 0.0;
  Vector source_position{};
  Vector source_velocity{};
  Vector source_acceleration{};
  Vector displacement{};
  double separation = 0.0;
};

struct ReceptionPoint {
  const Vector& position;
  std::optional<double> chord_segment_start;
};

ReceptionPoint reception_point(const DisplayEvaluationRequest& request,
                               const DisplayEvaluationPath& receiver, const DisplayEvaluationPath& source,
                               const Vector& position, const Vector& source_position) {
  // At an exact partner crossing the smooth law also excludes the zero-age
  // endpoint. Its positive-age displacement is the source's own chord.
  if (receiver.path_id != source.path_id &&
      !(request.research_equation == DisplayResearchEquation::smooth_short_range && position == source_position))
    return {position, std::nullopt};
  const auto index = source.history->segment_index_at(request.reception_time);
  return {position, source.history->segments().pin(index)->t_start()};
}

struct EmissionPoint {
  HistorySegmentSequence::PinnedSegment segment;
  double local;
};

EmissionPoint locate_emission(const RetainedHistory& history, double reception, double offset) {
  auto segment = history.segments().pin(history.segment_index_at_offset(reception, offset));
  const double local = offset - (segment->t_start() - reception);
  return {std::move(segment), local};
}

Vector emission_position(const RetainedHistory& history, double reception, double offset) {
  const auto point = locate_emission(history, reception, offset);
  return point.segment->position_at_local_time(point.local);
}

RootSample sample_root(
    const DisplayEvaluationRequest& request,
    const RetainedHistory& source_history,
    const ReceptionPoint& receiver_position,
    double emission_offset) {
  RootSample sample;
  const auto point = locate_emission(source_history, request.reception_time, emission_offset);
  sample.source_position = point.segment->position_at_local_time(point.local);
  sample.source_velocity = point.segment->velocity_at_local_time(point.local);
  sample.source_acceleration = point.segment->acceleration_at_local_time(point.local);
  Vector direction{};
  if (receiver_position.chord_segment_start == point.segment->t_start()) {
    // Difference the cubic analytically so translating a short self chord
    // far from the origin cannot erase it by subtracting rounded positions.
    const double u = request.reception_time - point.segment->t_start();
    const auto velocity = point.segment->velocity_at_local_time(u);
    const auto acceleration = point.segment->acceleration_at_local_time(u);
    Vector mean_velocity{};
    for (std::size_t i = 0; i < 3; ++i) {
      const double cubic = point.segment->coefficient_values()[i][3];
      mean_velocity[i] = velocity[i] + emission_offset *
          (0.5 * acceleration[i] + emission_offset * cubic);
    }
    const double age = -emission_offset;
    const double mean_speed = norm(mean_velocity);
    sample.displacement = scale(age, mean_velocity);
    sample.separation = age * mean_speed;
    sample.residual = age * (mean_speed - request.field_speed);
    if (mean_speed > 0.0) {
      for (std::size_t i = 0; i < 3; ++i) direction[i] = mean_velocity[i] / mean_speed;
    }
  } else {
    sample.displacement = subtract(receiver_position.position, sample.source_position);
    sample.separation = norm(sample.displacement);
    sample.residual = sample.separation + request.field_speed * emission_offset;
    if (sample.separation > 0.0) {
      direction = scale(1.0 / sample.separation, sample.displacement);
    }
  }
  if (!std::isfinite(sample.separation)) {
    throw std::runtime_error("display_nonfinite_state");
  }
  sample.source_normal = request.field_speed -
      dot(direction, sample.source_velocity);
  if (!std::isfinite(sample.residual) ||
      !std::isfinite(sample.source_normal)) {
    throw std::runtime_error("display_nonfinite_state");
  }
  return sample;
}

std::optional<double> solve_bracket(
    const DisplayEvaluationRequest& request,
    const RetainedHistory& source_history,
    const ReceptionPoint& receiver_position,
    double lower,
    double upper,
    double lower_residual,
    double upper_residual) {
  if (lower_residual == 0.0) return lower;
  if (upper_residual == 0.0) return upper;
  if ((lower_residual < 0.0) == (upper_residual < 0.0)) {
    return std::nullopt;
  }
  const bool lower_negative = lower_residual < 0;
  double point = std::midpoint(lower, upper);
  for (std::size_t iteration = 0U; iteration < 96U; ++iteration) {
    const RootSample sample = sample_root(
        request, source_history, receiver_position, point);
    const double scale = std::max(1.0, std::abs(point));
    if (std::abs(sample.residual) <= request.root_relative_tolerance *
            std::max(1.0, request.field_speed * std::abs(point)) ||
        upper - lower <= request.root_relative_tolerance * scale) {
      return point;
    }
    if ((sample.residual < 0.0) == lower_negative) {
      lower = point;
    } else {
      upper = point;
    }
    const double newton = sample.source_normal == 0.0
        ? std::numeric_limits<double>::quiet_NaN()
        : point - sample.residual / sample.source_normal;
    point = std::isfinite(newton) && newton > lower && newton < upper
        ? newton
        : std::midpoint(lower, upper);
  }
  return std::nullopt;
}

std::optional<double> solve_stationary_bracket(
    const DisplayEvaluationRequest& request,
    const RetainedHistory& source_history,
    const ReceptionPoint& receiver_position,
    double lower,
    double upper,
    double lower_normal,
    double upper_normal) {
  if (lower_normal == 0.0) return lower;
  if (upper_normal == 0.0) return upper;
  if ((lower_normal < 0.0) == (upper_normal < 0.0)) {
    return std::nullopt;
  }
  for (std::size_t iteration = 0U; iteration < 96U; ++iteration) {
    const double midpoint = std::midpoint(lower, upper);
    const double midpoint_normal = sample_root(
        request, source_history, receiver_position, midpoint).source_normal;
    if (midpoint_normal == 0 || upper - lower <= request.root_relative_tolerance *
        std::max(1.0, std::abs(midpoint))) return midpoint;
    if ((lower_normal < 0.0) == (midpoint_normal < 0.0)) {
      lower = midpoint;
      lower_normal = midpoint_normal;
    } else {
      upper = midpoint;
      upper_normal = midpoint_normal;
    }
  }
  return std::nullopt;
}

struct PairRoots {
  // Signed emission offsets from reception. A strictly past hit is negative.
  std::vector<double> roots;
  std::string failure_code;
};

double acceleration_upper_bound(
    const CubicHistorySegment& segment,
    double lower_local,
    double upper_local) {
  Vector component_bounds{};
  for (std::size_t axis = 0U; axis < 3U; ++axis) {
    const auto& coefficient = segment.coefficient_values()[axis];
    const double lower_acceleration =
        2.0 * coefficient[2] + 6.0 * coefficient[3] * lower_local;
    const double upper_acceleration =
        2.0 * coefficient[2] + 6.0 * coefficient[3] * upper_local;
    component_bounds[axis] = std::max(
        std::abs(lower_acceleration), std::abs(upper_acceleration));
  }
  return norm(component_bounds);
}

// For two times on one cubic, divide the self displacement by its strictly
// positive age. A delayed hit requires the resulting mean speed to equal
// field speed. This test stays meaningful all the way down to zero age.
bool self_chord_excludes_hit(const CubicHistorySegment& segment,
                             double reception_local, const Interval& offset,
                             double field_speed) {
  const Interval u = Interval::point(reception_local);
  const Interval two = Interval::point(2.0);
  const Interval three = Interval::point(3.0);
  Interval speed_squared = Interval::point(0.0);
  for (const auto& component : segment.coefficient_values()) {
    const Interval linear = Interval::point(component[1]);
    const Interval quadratic = Interval::point(component[2]);
    const Interval cubic = Interval::point(component[3]);
    const Interval velocity = linear + u * (two * quadratic + three * u * cubic);
    const Interval half_acceleration = quadratic + three * u * cubic;
    const Interval mean_velocity = velocity + offset * (half_acceleration + offset * cubic);
    speed_squared = speed_squared + interval_square(mean_velocity);
  }
  return (speed_squared - interval_square(Interval::point(field_speed))).excludes_zero();
}

double normal_variation_upper_bound(
    const RootSample& midpoint_sample,
    const CubicHistorySegment& segment,
    double lower_local,
    double upper_local,
    double half_width) {
  const double acceleration_bound =
      acceleration_upper_bound(segment, lower_local, upper_local);
  const double midpoint_speed = norm(midpoint_sample.source_velocity);
  const double speed_bound =
      midpoint_speed + acceleration_bound * half_width;
  const double separation_lower =
      midpoint_sample.separation - speed_bound * half_width;
  if (!(separation_lower > 0.0) || !std::isfinite(separation_lower)) {
    return std::numeric_limits<double>::infinity();
  }
  const double source_normal_derivative_bound =
      acceleration_bound + speed_bound * speed_bound / separation_lower;
  return std::nextafter(
      half_width * source_normal_derivative_bound * (1 + 64 * std::numeric_limits<double>::epsilon()),
      std::numeric_limits<double>::infinity());
}

PairRoots find_roots(
    const DisplayEvaluationRequest& request,
    const DisplayEvaluationPath& source,
    const RetainedHistory& source_history,
    const SourceSummary& source_summary,
    const ReceptionPoint& receiver_position) {
  PairRoots result;
  const double lower = source.history->t_start() - request.reception_time;
  const double upper = std::nextafter(0.0, -std::numeric_limits<double>::infinity());
  if (!(lower < upper) || upper > source.history->t_end() - request.reception_time) {
    result.failure_code = "display_insufficient_history_depth";
    return result;
  }
  if (receiver_position.chord_segment_start && source_summary.sub_field_speed) {
    return result;
  }
  const double lower_residual = sample_root(
      request, source_history, receiver_position, lower).residual;
  const double upper_residual = sample_root(
      request, source_history, receiver_position, upper).residual;
  if (source_summary.sub_field_speed) {
    if (lower_residual > 0.0) {
      // This is missing numerical input, not a certification obligation. Do
      // not silently discard the delayed interaction even at display grade.
      result.failure_code = "display_insufficient_history_depth";
      return result;
    }
    // The residual is monotone. Locate its segment first so a root at a
    // join is returned exactly and selects the right-hand acceleration.
    std::size_t first = 0, last = source_history.segments().size() - 1;
    while (first < last) {
      const auto mid = first + (last - first) / 2;
      const double join = source_history.segments().pin(mid)->t_end() - request.reception_time;
      if (join >= upper || sample_root(request, source_history, receiver_position, join).residual >= 0)
        last = mid;
      else first = mid + 1;
    }
    const auto segment = source_history.segments().pin(first);
    const double lo = segment->t_start() - request.reception_time;
    const double hi = std::min(upper, segment->t_end() - request.reception_time);
    const auto root = solve_bracket(request, source_history, receiver_position, lo, hi,
        lo == lower ? lower_residual : sample_root(request, source_history, receiver_position, lo).residual,
        hi == upper ? upper_residual : sample_root(request, source_history, receiver_position, hi).residual);
    if (!root.has_value()) {
      result.failure_code = "display_root_solve_not_converged";
      return result;
    }
    result.roots.push_back(*root);
    return result;
  }

  const bool coincident = receiver_position.chord_segment_start.has_value();
  for (const auto& segment : source_history.segments()) {
    const double segment_lower = segment.t_start() - request.reception_time;
    const double segment_upper = std::min(upper, segment.t_end() - request.reception_time);
    if (!(segment_lower < segment_upper)) continue;
    struct Cell {
      double lower;
      double upper;
      double lower_residual;
      double upper_residual;
      std::size_t depth;
    };
    std::vector<Cell> pending{{
        segment_lower, segment_upper,
        sample_root(request, source_history, receiver_position, segment_lower)
            .residual,
        sample_root(request, source_history, receiver_position, segment_upper)
            .residual,
        0U}};
    constexpr std::size_t kMaximumCellsPerSegment = 4096U;
    constexpr std::size_t kMaximumDepth = 48U;
    std::size_t visited_cells = 0U;
    const double residual_lipschitz =
        request.field_speed + source_summary.speed_upper;
    while (!pending.empty()) {
      const Cell cell = pending.back();
      pending.pop_back();
      if (++visited_cells > kMaximumCellsPerSegment) {
        result.failure_code = "display_root_isolation_unresolved";
        return result;
      }
      const double midpoint = std::midpoint(cell.lower, cell.upper);
      const auto midpoint_sample = sample_root(request, source_history, receiver_position, midpoint);
      const double midpoint_residual = midpoint_sample.residual;
      const double half_width = 0.5 * (cell.upper - cell.lower);
      const double time_tolerance = request.root_relative_tolerance * std::max(1.0, std::abs(midpoint));
      const double residual_tolerance = request.root_relative_tolerance *
          std::max(1.0, request.field_speed * std::abs(midpoint));
      if (receiver_position.chord_segment_start == segment.t_start() &&
          self_chord_excludes_hit(segment, -segment_lower,
                                  Interval(cell.lower, cell.upper), request.field_speed)) {
        continue;
      }
      if (coincident && -cell.lower <= 8 * time_tolerance) {
        result.failure_code = "display_root_isolation_unresolved";
        return result;
      }
      const double normal_variation = normal_variation_upper_bound(midpoint_sample, segment,
          cell.lower - segment_lower, cell.upper - segment_lower, half_width);
      const bool monotone = std::abs(midpoint_sample.source_normal) > normal_variation;
      const bool sign_change =
          (cell.lower_residual <= 0.0 && cell.upper_residual >= 0.0) ||
          (cell.lower_residual >= 0.0 && cell.upper_residual <= 0.0);
      if (monotone && !sign_change) continue;
      // A sign change guarantees existence; the derivative bound gives
      // uniqueness. Subdivide an ambiguous crossing before counting it.
      if (sign_change && monotone) {
        const auto root = solve_bracket(
            request, source_history, receiver_position,
            cell.lower, cell.upper,
            cell.lower_residual, cell.upper_residual);
        if (!root.has_value()) {
          result.failure_code = "display_root_solve_not_converged";
          return result;
        }
        if (coincident &&
            upper - *root <= 8.0 * time_tolerance) {
          result.failure_code = "display_root_isolation_unresolved";
          return result;
        }
        const double dedup = request.root_relative_tolerance *
            std::max(1.0, std::abs(*root));
        const auto insertion = std::lower_bound(
            result.roots.begin(), result.roots.end(), *root);
        const bool duplicate =
            (insertion != result.roots.end() &&
             std::abs(*insertion - *root) <= 8.0 * dedup) ||
            (insertion != result.roots.begin() &&
             std::abs(*std::prev(insertion) - *root) <= 8.0 * dedup);
        if (!duplicate) result.roots.insert(insertion, *root);
        continue;
      }
      const RootSample lower_sample = sample_root(
          request, source_history, receiver_position, cell.lower);
      const RootSample upper_sample = sample_root(
          request, source_history, receiver_position, cell.upper);
      const bool stationary_sign_change =
          (lower_sample.source_normal <= 0.0 &&
           upper_sample.source_normal >= 0.0) ||
          (lower_sample.source_normal >= 0.0 &&
           upper_sample.source_normal <= 0.0);
      if (stationary_sign_change) {
        const auto stationary = solve_stationary_bracket(
            request, source_history, receiver_position,
            cell.lower, cell.upper,
            lower_sample.source_normal, upper_sample.source_normal);
        if (stationary.has_value() &&
            !(coincident && -*stationary <= 8 * time_tolerance)) {
          const RootSample stationary_sample = sample_root(
              request, source_history, receiver_position, *stationary);
          if (std::abs(stationary_sample.residual) <= residual_tolerance) {
            const double dedup_guard = 8.0 * time_tolerance;
            const auto insertion = std::lower_bound(
                result.roots.begin(), result.roots.end(), *stationary);
            const bool duplicate =
                (insertion != result.roots.end() &&
                 std::abs(*insertion - *stationary) <= dedup_guard) ||
                (insertion != result.roots.begin() &&
                 std::abs(*std::prev(insertion) - *stationary) <= dedup_guard);
            if (!duplicate) result.roots.insert(insertion, *stationary);
            // A multiple root creates a residual-tolerance plateau much
            // wider than the time tolerance. Once its stationary contact is
            // located, grow a symmetric exclusion neighborhood until both
            // sides leave that plateau. Any additional contact inside it is
            // indistinguishable at the declared display root resolution.
            double left_guard = dedup_guard;
            double right_guard = dedup_guard;
            for (std::size_t expansion = 0U; expansion < 64U; ++expansion) {
              bool expanded = false;
              const double left_probe = *stationary - left_guard;
              if (left_probe > cell.lower && std::abs(sample_root(
                      request, source_history, receiver_position, left_probe)
                      .residual) <= residual_tolerance) {
                left_guard *= 2.0;
                expanded = true;
              }
              const double right_probe = *stationary + right_guard;
              if (right_probe < cell.upper && std::abs(sample_root(
                      request, source_history, receiver_position, right_probe)
                      .residual) <= residual_tolerance) {
                right_guard *= 2.0;
                expanded = true;
              }
              if (!expanded) break;
            }
            const double left_upper = *stationary - left_guard;
            const double right_lower = *stationary + right_guard;
            if (right_lower < cell.upper) {
              pending.push_back({
                  right_lower, cell.upper,
                  sample_root(
                      request, source_history, receiver_position, right_lower)
                      .residual,
                  cell.upper_residual, cell.depth + 1U});
            }
            if (cell.lower < left_upper) {
              pending.push_back({
                  cell.lower, left_upper, cell.lower_residual,
                  sample_root(
                      request, source_history, receiver_position, left_upper)
                      .residual,
                  cell.depth + 1U});
            }
            continue;
          }
        }
      }
      const double residual_variation = half_width * std::min(residual_lipschitz,
          std::abs(midpoint_sample.source_normal) + 0.5 * normal_variation);
      if (std::abs(midpoint_residual) >
          residual_variation + residual_tolerance) {
        continue;
      }
      if (cell.depth >= kMaximumDepth || half_width <= time_tolerance) {
        result.failure_code = "display_root_isolation_unresolved";
        return result;
      }
      pending.push_back({
          midpoint, cell.upper, midpoint_residual, cell.upper_residual,
          cell.depth + 1U});
      pending.push_back({
          cell.lower, midpoint, cell.lower_residual, midpoint_residual,
          cell.depth + 1U});
    }
  }
  return result;
}

Vector finite_width_integrand(
    const DisplayEvaluationRequest& request,
    const DisplayEvaluationPath& receiver,
    const DisplayEvaluationPath& source,
    const RetainedHistory& source_history,
    const Vector& receiver_position,
    const Vector& receiver_velocity,
    double emission) {
  const auto displacement = subtract(receiver_position,
      emission_position(source_history, request.reception_time, emission));
  const double separation = norm(displacement);
  const double radial_square = separation * separation +
      request.core_scale * request.core_scale;
  const double radial_denominator = radial_square * std::sqrt(radial_square);
  if (!(radial_denominator > 0.0) || !std::isfinite(radial_denominator)) {
    throw std::runtime_error("display_nonfinite_state");
  }
  Vector direction{};
  if (separation > 0.0) {
    direction = scale(1.0 / separation, displacement);
  }
  // The receiver factor belongs to root playback, not acceleration weighting.
  (void)receiver_velocity;
  const double residual = separation + request.field_speed * emission;
  const double width_square = request.causal_width * request.causal_width;
  const double mollifier = std::exp(
      -residual * residual / (2.0 * width_square)) /
      (std::sqrt(2.0 * std::numbers::pi) * request.causal_width);
  const double factor = request.coupling * receiver.charge * source.charge *
      request.field_speed * mollifier / radial_denominator;
  const Vector value = scale(factor, displacement);
  if (!finite_vector(value)) {
    throw std::runtime_error("display_nonfinite_state");
  }
  return value;
}

Vector regulated_pair_acceleration(
    const DisplayEvaluationRequest& request,
    const DisplayEvaluationPath& receiver,
    const DisplayEvaluationPath& source,
    const RetainedHistory& source_history,
    const ReceptionPoint& receiver_position,
    const Vector& receiver_velocity,
    const std::vector<double>& roots) {
  std::vector<std::pair<double, double>> windows;
  const double lower = source.history->t_start() - request.reception_time;
  const double upper = std::nextafter(0.0, -std::numeric_limits<double>::infinity());
  const auto append_window = [&](double center, double source_normal) {
    const double speed_floor = std::max(
        std::abs(source_normal), 0.25 * request.field_speed);
    const double half_width = std::max(
        8.0 * request.causal_width / speed_floor,
        4.0 * request.core_scale / request.field_speed);
    windows.emplace_back(
        std::max(lower, center - half_width),
        std::min(upper, center + half_width));
  };
  for (const double root : roots) {
    append_window(
        root,
        sample_root(
            request, source_history, receiver_position, root)
            .source_normal);
  }
  if (windows.empty()) {
    append_window(upper, request.field_speed);
  }
  std::sort(windows.begin(), windows.end());
  std::vector<std::pair<double, double>> merged;
  for (const auto& window : windows) {
    if (!(window.first < window.second)) continue;
    if (merged.empty() || window.first > merged.back().second) {
      merged.push_back(window);
    } else {
      merged.back().second = std::max(merged.back().second, window.second);
    }
  }
  Vector total{};
  for (const auto& [start, end] : merged) {
    const double midpoint = 0.5 * (start + end);
    const double radius = 0.5 * (end - start);
    for (std::size_t index = 0U; index < kGaussNodes.size(); ++index) {
      for (const double sign : {-1.0, 1.0}) {
        const double emission = midpoint + sign * radius * kGaussNodes[index];
        total = add(total, scale(
            radius * kGaussWeights[index],
            finite_width_integrand(
                request, receiver, source, source_history, receiver_position.position,
                receiver_velocity, emission)));
      }
    }
  }
  return total;
}

using ResearchModel = DisplayResearchEquation;

// On the proposed step r(t) = r + t*b + t^2*c, with t normalized to [0,1].
// Interior extrema of squared distance solve r(t) dot r'(t) = 0.
double minimum_candidate_range(const Vector& r, const Vector& b, const Vector& c) {
  double minimum = std::min(norm(r), norm(add(r, add(b, c))));
  for (const double t : boost::math::tools::cubic_roots(2 * dot(c, c), 3 * dot(b, c),
           dot(b, b) + 2 * dot(r, c), dot(r, b))) {
    if (t > 0 && t < 1) minimum = std::min(minimum, norm(add(r, scale(t, add(b, scale(t, c))))));
  }
  return minimum;
}

// Instantaneous pair laws solve the accelerations at both ends together.
std::array<Vector, 2> instantaneous_pair(
    const DisplayEvaluationRequest& request, const Vector& displacement,
    const Vector& u, const Vector& v) {
  const double range = norm(displacement);
  const double coupling = request.coupling * request.paths[0].charge * request.paths[1].charge;
  if (!(range > 0)) throw std::runtime_error("display_singular_chart");
  const Vector n = scale(1 / range, displacement);
  const Vector w = subtract(u, v);
  const double s = dot(w, n);
  const Vector transverse = subtract(w, scale(s, n));
  const double g = coupling / (range * range);
  const double b = coupling / range;
  if (request.research_equation == ResearchModel::instantaneous_weber) {
    const double denominator = 1 - 2 * b;
    if (std::abs(denominator) <= std::sqrt(std::numeric_limits<double>::epsilon())) {
      throw std::runtime_error("display_singular_acceleration_solve");
    }
    const Vector a = scale(g * (1 - s*s/2 + dot(transverse, transverse)) / denominator, n);
    return {a, scale(-1, a)};
  }

  if (norm(u) > 0.1 || norm(v) > 0.1 || std::abs(b) > 0.05) {
    throw std::runtime_error("display_darwin_domain");
  }
  // The cross block of the velocity Hessian is B = b (I + nn^T)/2.
  const double nu = dot(u, n);
  const double nv = dot(v, n);
  const Vector gradient = scale(g / 2,
      subtract(add(scale(nv, u), scale(nu, v)),
               scale(dot(u, v) + 3 * nu * nv, n)));
  const auto block_derivative = [&](const Vector& x) {
    return scale(g / 2, add(scale(-s, add(x, scale(dot(n, x), n))),
        add(scale(dot(n, x), transverse), scale(dot(transverse, x), n))));
  };
  const Vector direct = add(scale(g, n), gradient);
  const Vector rhs_a = subtract(direct, block_derivative(v));
  const Vector rhs_b = subtract(scale(-1, direct), block_derivative(u));
  const auto inverse = [&](const Vector& rhs, double sign) {
    const Vector radial = scale(dot(rhs, n), n);
    return add(scale(1 / (1 + sign * b), radial),
               scale(1 / (1 + sign * b / 2), subtract(rhs, radial)));
  };
  const Vector sum = inverse(add(rhs_a, rhs_b), 1);
  const Vector difference = inverse(subtract(rhs_a, rhs_b), -1);
  return {scale(0.5, add(sum, difference)), scale(0.5, subtract(sum, difference))};
}

Vector research_root_acceleration(
    const DisplayEvaluationRequest& request, const Vector& u, const RootSample& sample, double coupling) {
  const double range = sample.separation;
  const double d = sample.source_normal;
  if (request.research_equation == ResearchModel::smooth_short_range) {
    // In normalized units the weakening length is K, independent of the polarity product.
    const double length = std::hypot(range, request.coupling);
    const Vector radial = {sample.displacement[0] / length, sample.displacement[1] / length,
                           sample.displacement[2] / length};
    return scale((coupling / length) / length / std::abs(d), radial);
  }
  const Vector n = scale(1 / range, sample.displacement);
  if (request.research_equation == ResearchModel::three_halves) {
    return scale(coupling / (std::abs(d) * range * std::sqrt(range)), n);
  }
  const auto& v = sample.source_velocity;
  const auto& a = sample.source_acceleration;
  if (request.research_equation == ResearchModel::delayed_weber) {
    const double p = (1 - dot(n, u)) / d;
    const Vector w = subtract(u, scale(p, v));
    const Vector transverse = subtract(w, scale(dot(w, n), n));
    const double curvature = (dot(transverse, transverse) - range * p*p * dot(n, a)) / d;
    const double denominator = 1 - coupling / (range * d*d);
    if (std::abs(denominator) <= std::sqrt(std::numeric_limits<double>::epsilon())) {
      throw std::runtime_error("display_singular_acceleration_solve");
    }
    return scale(coupling / (range * range * d) *
        (1 - (1-p)*(1-p)/2 + curvature) / denominator, n);
  }

  const double velocity_factor = 1 - dot(v, v);
  const double multiplier = coupling / (range * range * d*d*d);
  const double radial_acceleration = dot(n, a);
  if (request.research_equation == ResearchModel::amplitude_gradient) {
    return scale(multiplier, subtract(scale(velocity_factor + range * radial_acceleration, n),
                                     scale(d, v)));
  }
  const Vector electric = scale(multiplier,
      subtract(scale(velocity_factor + range * radial_acceleration, subtract(n, v)),
               scale(range * d, a)));
  if (request.research_equation == ResearchModel::maxwell_e) return electric;
  return add(scale(1 - dot(u, n), electric), scale(dot(u, electric), n));
}

// On a nominal subwake history the gap increases strictly with emission
// time. Locate the two support edges and the triangular window's apex.
Vector triangular_pair_acceleration(
    const DisplayEvaluationRequest& request, const RetainedHistory& source,
    const Vector& receiver_position, double coupling) {
  const double width = request.causal_width;
  const double core = request.core_scale;
  const double start = source.t_start() - request.reception_time;
  const double end = 0;
  const auto displacement = [&](double emission) {
    return subtract(receiver_position, emission_position(source, request.reception_time, emission));
  };
  const auto gap = [&](double emission) {
    return norm(displacement(emission)) + emission;
  };
  const double first_gap = gap(start);
  const double last_gap = gap(end);
  if (first_gap > -width) throw std::runtime_error("display_insufficient_history_depth");
  const auto crossing = [&](double target) {
    if (target >= last_gap) return end;
    double lower = start;
    double upper = end;
    while (true) {
      const double middle = std::midpoint(lower, upper);
      if (middle == lower || middle == upper)
        return std::abs(gap(lower) - target) < std::abs(gap(upper) - target) ? lower : upper;
      const double value = gap(middle);
      if (value == target) return middle;
      if (value < target) lower = middle;
      else upper = middle;
    }
  };
  const auto integrate = [&](double lo, double hi) {
    const double radius = (hi - lo) / 2;
    const double middle = lo + radius;
    Vector sum{};
    for (std::size_t i = 0; i < kGaussNodes.size(); ++i) {
      for (const double sign : {-1.0, 1.0}) {
        const double emission = middle + sign * radius * kGaussNodes[i];
        const Vector r = displacement(emission);
        const double softened = std::hypot(norm(r), core);
        const double window = std::max(0.0, 1 - std::abs(norm(r) - (end - emission)) / width) / width;
        sum = add(sum, scale(radius * kGaussWeights[i] * window /
                            (softened * softened * softened), r));
      }
    }
    return sum;
  };
  const auto adaptive = [&](auto&& self, double lo, double hi, Vector coarse,
                            unsigned depth) -> Vector {
    const double mid = lo + (hi - lo) / 2;
    const Vector left = integrate(lo, mid);
    const Vector right = integrate(mid, hi);
    const Vector fine = add(left, right);
    if (norm(subtract(fine, coarse)) <= 1e-9 * std::max(1.0, norm(fine))) return fine;
    if (depth == 12 || mid == lo || mid == hi) {
      throw std::runtime_error("display_causal_band_quadrature_unresolved");
    }
    return add(self(self, lo, mid, left, depth + 1),
               self(self, mid, hi, right, depth + 1));
  };
  const std::array edges{crossing(-width), crossing(0), crossing(width)};
  if (!(edges[0] < edges[1]) || (last_gap > 0 && !(edges[1] < edges[2])))
    throw std::runtime_error("display_causal_band_quadrature_unresolved");
  Vector total{};
  for (std::size_t side = 0; side + 1 < edges.size(); ++side) {
    double lo = edges[side];
    const double end_side = edges[side + 1];
    if (!(lo < end_side)) continue;
    auto index = source.segment_index_at_offset(request.reception_time, lo);
    while (lo < end_side) {
      const double hi = std::min(end_side, source.segments().pin(index++)->t_end() - request.reception_time);
      if (lo < hi) total = add(total, adaptive(adaptive, lo, hi, integrate(lo, hi), 0));
      lo = hi;
    }
  }
  return scale(coupling, total);
}

struct PairWork {
  PairRoots roots;
  Vector acceleration{};
  bool regulated = false;
  double emission_to_current_source_ratio_max = 0.0;
  double emission_to_current_source_ratio_sum = 0.0;
  std::size_t emission_to_current_source_ratio_sample_count = 0U;
  std::string failure_code;
};

class DisplayParallelExecutor {
 public:
  explicit DisplayParallelExecutor(std::size_t thread_count) {
    const std::size_t helper_count = thread_count > 1U
        ? thread_count - 1U : 0U;
    helpers_.reserve(helper_count);
    for (std::size_t index = 0U; index < helper_count; ++index) {
      helpers_.emplace_back([this]() { helper_loop(); });
    }
  }

  ~DisplayParallelExecutor() {
    {
      std::lock_guard<std::mutex> lock(mutex_);
      stopping_ = true;
      ++generation_;
    }
    ready_.notify_all();
    for (auto& helper : helpers_) helper.join();
  }

  void run(
      std::size_t count,
      const std::function<void(std::size_t)>& function) {
    if (helpers_.empty() || count < 2U) {
      for (std::size_t index = 0U; index < count; ++index) function(index);
      return;
    }
    {
      std::lock_guard<std::mutex> lock(mutex_);
      function_ = function;
      count_ = count;
      next_.store(0U);
      completed_ = 0U;
      ++generation_;
    }
    ready_.notify_all();
    consume();
    std::unique_lock<std::mutex> lock(mutex_);
    complete_.wait(lock, [&]() { return completed_ == helpers_.size(); });
    function_ = {};
  }

 private:
  void consume() {
    while (true) {
      const std::size_t index = next_.fetch_add(1U);
      if (index >= count_) return;
      function_(index);
    }
  }

  void helper_loop() {
    std::size_t observed_generation = 0U;
    while (true) {
      {
        std::unique_lock<std::mutex> lock(mutex_);
        ready_.wait(lock, [&]() {
          return stopping_ || generation_ != observed_generation;
        });
        if (stopping_) return;
        observed_generation = generation_;
      }
      consume();
      {
        std::lock_guard<std::mutex> lock(mutex_);
        ++completed_;
      }
      complete_.notify_one();
    }
  }

  std::vector<std::thread> helpers_;
  std::mutex mutex_;
  std::condition_variable ready_;
  std::condition_variable complete_;
  std::function<void(std::size_t)> function_;
  std::atomic<std::size_t> next_{0U};
  std::size_t count_ = 0U;
  std::size_t completed_ = 0U;
  std::size_t generation_ = 0U;
  bool stopping_ = false;
};

}  // namespace

DisplayEvaluationResult evaluate_display_acceleration(
    const DisplayEvaluationRequest& request) {
  const auto total_start = Clock::now();
  DisplayEvaluationResult result;
  result.status = "failed";
  if (request.paths.empty() || !(request.field_speed > 0.0) ||
      !(request.root_relative_tolerance > 0.0) ||
      !(request.causal_width > 0.0) || !(request.core_scale > 0.0) ||
      request.thread_count == 0U) {
    result.failure_code = "display_invalid_evaluation_request";
    return result;
  }
  try {
    const std::size_t path_count = request.paths.size();
    const std::size_t pair_count = path_count * path_count;
    std::vector<Vector> receiver_positions(path_count);
    std::vector<Vector> receiver_velocities(path_count);
    std::vector<SourceSummary> source_summaries;
    source_summaries.reserve(path_count);
    const auto model = request.research_equation;
    const bool instantaneous =
        model == ResearchModel::instantaneous_weber || model == ResearchModel::darwin;
    const bool causal_band = model == ResearchModel::triangular_reception;
    const bool subwake = research_equation_requires_subwake_history(model);
    if ((instantaneous || model == ResearchModel::delayed_weber) && path_count != 2) {
      throw std::runtime_error("display_variant_requires_two_paths");
    }
    if (model != ResearchModel::none && (request.field_speed != 1 || request.allow_regulation)) {
      throw std::runtime_error("display_invalid_evaluation_request");
    }
    for (std::size_t index = 0U; index < path_count; ++index) {
      const auto& path = request.paths[index];
      if (path.history == nullptr || !std::isfinite(path.charge)) {
        throw std::runtime_error("display_nonfinite_state");
      }
      receiver_positions[index] = evaluate_history(
          *path.history, request.reception_time, false);
      receiver_velocities[index] = evaluate_history(
          *path.history, request.reception_time, true);
      source_summaries.push_back(summarize_source(
          *path.history, request.field_speed));
      if (subwake && !source_summaries.back().sub_field_speed) {
        throw std::runtime_error("display_variant_subwake_history_required");
      }
    }
    if (instantaneous) {
      const Vector r = subtract(receiver_positions[0], receiver_positions[1]);
      const auto a = instantaneous_pair(request, r, receiver_velocities[0], receiver_velocities[1]);
      const double h = request.step_duration;
      const double reach = h * (norm(subtract(receiver_velocities[0], receiver_velocities[1])) +
                                h * norm(subtract(a[0], a[1])) / 2);
      const double coupling = request.coupling * request.paths[0].charge * request.paths[1].charge;
      const double distance = norm(r);
      if (model == ResearchModel::instantaneous_weber &&
          (distance <= reach || std::abs(distance - 2*coupling) <= reach)) {
        throw std::runtime_error("display_singular_acceleration_solve");
      }
      if (model == ResearchModel::darwin) {
        double minimum = distance - reach;
        if (!(minimum > 0 && std::abs(coupling) <= 0.05 * minimum)) {
          minimum = minimum_candidate_range(r, scale(h, subtract(receiver_velocities[0], receiver_velocities[1])),
                                            scale(h*h/2, subtract(a[0], a[1])));
        }
        if (!(minimum > 0 && std::abs(coupling) <= 0.05 * minimum) ||
            norm(add(receiver_velocities[0], scale(h, a[0]))) > 0.1 ||
            norm(add(receiver_velocities[1], scale(h, a[1]))) > 0.1)
          throw std::runtime_error("display_darwin_domain");
      }
      for (std::size_t i = 0; i < path_count; ++i) {
        if (!finite_vector(a[i])) throw std::runtime_error("display_nonfinite_state");
        result.receiver_accelerations.push_back({request.paths[i].path_id, a[i]});
      }
      result.status = "display_evaluated";
      result.total_wall_seconds = seconds_since(total_start);
      return result;
    }

    std::vector<PairWork> pairs(pair_count);
    DisplayParallelExecutor executor(request.thread_count);
    const auto root_start = Clock::now();
    if (!causal_band) executor.run(pair_count, [&](std::size_t pair_index) {
      const std::size_t receiver_index = pair_index / path_count;
      const std::size_t source_index = pair_index % path_count;
      auto& pair = pairs[pair_index];
      try {
        pair.roots = find_roots(
            request, request.paths[source_index], *request.paths[source_index].history,
            source_summaries[source_index],
            reception_point(request, request.paths[receiver_index], request.paths[source_index],
                            receiver_positions[receiver_index], receiver_positions[source_index]));
        pair.failure_code = pair.roots.failure_code;
        if (subwake && receiver_index != source_index) {
          if (norm(subtract(receiver_positions[receiver_index], receiver_positions[source_index]))
              <= 2 * request.step_duration) {
            pair.failure_code = "display_variant_step_reaches_unretained_emission";
          } else if (pair.failure_code.empty() && pair.roots.roots.size() != 1) {
            pair.failure_code = "display_insufficient_history_depth";
          }
        }
      } catch (const std::runtime_error& error) {
        pair.failure_code = error.what();
      } catch (const std::exception&) {
        pair.failure_code = "display_nonfinite_state";
      }
    });
    result.root_wall_seconds = seconds_since(root_start);

    for (const auto& pair : pairs) {
      if (!pair.failure_code.empty()) {
        result.failure_code = pair.failure_code;
        result.total_wall_seconds = seconds_since(total_start);
        return result;
      }
    }

    const auto acceleration_start = Clock::now();
    executor.run(pair_count, [&](std::size_t pair_index) {
      const std::size_t receiver_index = pair_index / path_count;
      const std::size_t source_index = pair_index % path_count;
      auto& pair = pairs[pair_index];
      try {
        const auto& receiver = request.paths[receiver_index];
        const auto& source = request.paths[source_index];
        const Vector& receiver_position = receiver_positions[receiver_index];
        const Vector& receiver_velocity = receiver_velocities[receiver_index];
        const Vector& current_source_position = receiver_positions[source_index];
        const double signed_coupling = request.coupling * receiver.charge * source.charge;
        if (causal_band) {
          pair.acceleration = triangular_pair_acceleration(
              request, *source.history, receiver_position, signed_coupling);
          if (!finite_vector(pair.acceleration)) throw std::runtime_error("display_nonfinite_state");
          return;
        }
        bool regulated = false;
        const auto reception = reception_point(request, receiver, source, receiver_position, current_source_position);
        for (const double root : pair.roots.roots) {
          const RootSample sample = sample_root(
              request, *request.paths[source_index].history,
              reception, root);
          if (sample.separation > 0.0) {
            const double ratio = norm(subtract(
                current_source_position, sample.source_position)) /
                sample.separation;
            if (!std::isfinite(ratio)) {
              throw std::runtime_error("display_nonfinite_state");
            }
            pair.emission_to_current_source_ratio_max = std::max(
                pair.emission_to_current_source_ratio_max, ratio);
            pair.emission_to_current_source_ratio_sum += ratio;
            ++pair.emission_to_current_source_ratio_sample_count;
          }
          const double caustic_floor = std::max(
              request.source_normal_floor,
              std::sqrt(std::numeric_limits<double>::epsilon()) *
                  std::max(request.field_speed, norm(sample.source_velocity)));
          if ((request.allow_regulation && sample.separation <= request.core_scale) ||
              std::abs(sample.source_normal) <= caustic_floor) {
            regulated = true;
            break;
          }
        }
        if (receiver.path_id != source.path_id) {
          const double endpoint_separation = norm(subtract(
              receiver_position,
              evaluate_history(
                  *request.paths[source_index].history, request.reception_time,
                  false)));
          regulated = regulated || (request.allow_regulation && endpoint_separation <= request.core_scale);
        }
        pair.regulated = regulated;
        if (regulated) {
          if (!request.allow_regulation || request.radial_kernel != RadialKernel::canonical_inverse_square)
            throw std::runtime_error("display_singular_chart");
          pair.acceleration = regulated_pair_acceleration(
              request, receiver, source, *request.paths[source_index].history,
              reception,
              receiver_velocity, pair.roots.roots);
          return;
        }
        Vector acceleration{};
        for (const double root : pair.roots.roots) {
          const RootSample sample = sample_root(
              request, *request.paths[source_index].history,
              reception, root);
          if (!(sample.separation > 0.0) || sample.source_normal == 0.0) {
            throw std::runtime_error("display_nonfinite_state");
          }
          if (model != ResearchModel::none) {
            acceleration = add(acceleration, research_root_acceleration(
                request, receiver_velocity, sample, signed_coupling));
            continue;
          }
          const double factor = signed_coupling * request.field_speed / std::abs(sample.source_normal) /
              (sample.separation * sample.separation *
               (request.radial_kernel == RadialKernel::canonical_inverse_square ? sample.separation : 1.0));
          acceleration = add(
              acceleration, scale(factor, sample.displacement));
        }
        if (!finite_vector(acceleration)) {
          throw std::runtime_error("display_nonfinite_state");
        }
        pair.acceleration = acceleration;
      } catch (const std::runtime_error& error) {
        pair.failure_code = error.what();
      } catch (const std::exception&) {
        pair.failure_code = "display_nonfinite_state";
      }
    });
    result.acceleration_wall_seconds = seconds_since(acceleration_start);

    result.receiver_accelerations.reserve(path_count);
    result.pair_root_counts.reserve(pair_count);
    for (std::size_t receiver_index = 0U;
         receiver_index < path_count; ++receiver_index) {
      Vector total{};
      for (std::size_t source_index = 0U;
           source_index < path_count; ++source_index) {
        const auto& pair = pairs[receiver_index * path_count + source_index];
        if (!pair.failure_code.empty()) {
          result.failure_code = pair.failure_code;
          result.total_wall_seconds = seconds_since(total_start);
          return result;
        }
        if (!causal_band) {
          ++result.root_pair_count;
          result.root_count += pair.roots.roots.size();
          result.pair_root_counts.push_back({
              request.paths[receiver_index].path_id,
              request.paths[source_index].path_id,
              pair.roots.roots.size()});
        }
        total = add(total, pair.acceleration);
        result.emission_to_current_source_ratio_max = std::max(
            result.emission_to_current_source_ratio_max,
            pair.emission_to_current_source_ratio_max);
        result.emission_to_current_source_ratio_sum +=
            pair.emission_to_current_source_ratio_sum;
        result.emission_to_current_source_ratio_sample_count +=
            pair.emission_to_current_source_ratio_sample_count;
        if (pair.regulated) {
          result.regulated_pairs.emplace_back(
              request.paths[receiver_index].path_id,
              request.paths[source_index].path_id);
        }
      }
      if (!finite_vector(total)) {
        result.failure_code = "display_nonfinite_state";
        result.total_wall_seconds = seconds_since(total_start);
        return result;
      }
      result.receiver_accelerations.push_back({
          request.paths[receiver_index].path_id, total});
    }
    result.status = "display_evaluated";
    result.failure_code.clear();
  } catch (const std::runtime_error& error) {
    result.failure_code = error.what();
  } catch (const std::exception&) {
    result.failure_code = "display_nonfinite_state";
  }
  result.total_wall_seconds = seconds_since(total_start);
  return result;
}

}  // namespace architrino::eom
