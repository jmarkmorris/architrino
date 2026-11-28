#pragma once

#include "architrino/eom/DisplayEvolution.hpp"
#include "architrino/eom/DisplayEvaluation.hpp"
#include "architrino/eom/MatchedPairEnclosure.hpp"
#include <numeric>
#include <string_view>

namespace architrino::eom::display_fold {

inline bool nonfinite_enclosure(const std::invalid_argument& error) {
  const std::string_view message(error.what());
  return message == "interval lower bound must be finite" || message == "interval upper bound must be finite";
}

inline bool supported(const DisplayEvaluationRequest& request) {
  using Model = DisplayResearchEquation;
  return !request.allow_regulation && (request.research_equation == Model::none ||
      request.research_equation == Model::three_halves || request.research_equation == Model::smooth_short_range);
}

inline bool zero_column(const CubicHistorySegment& segment, std::size_t degree) {
  for (std::size_t k = 0; k < 3; ++k) {
    const auto& token = segment.coefficient_tokens()[k][degree];
    if (segment.coefficient_values()[k][degree] != 0 ||
        (token != "0" && !exact_decimal_token_is_zero(token))) return false;
  }
  return true;
}

inline IntervalVector column(const CubicHistorySegment& segment, std::size_t degree) {
  const auto& c = segment.coefficient_tokens();
  return {Interval::decimal_token(c[0][degree]), Interval::decimal_token(c[1][degree]),
          Interval::decimal_token(c[2][degree])};
}

inline Interval squared_norm(const IntervalVector& v) {
  return interval_square(v[0]) + interval_square(v[1]) + interval_square(v[2]);
}

struct Line {
  Interval origin;
  IntervalVector position, velocity;
};

inline std::optional<Line> affine_source(const CubicHistorySegment& segment) {
  if (!zero_column(segment, 2) || !zero_column(segment, 3)) return std::nullopt;
  auto v = column(segment, 1);
  if (squared_norm(v).lower() <= 1) return std::nullopt;
  return Line{segment.t_start_interval(), column(segment, 0), v};
}

// The index is only a rejection filter. Its boxes include every supported
// affine piece and the fine check always returns to a single immutable piece.
struct SourceIndex {
  std::size_t scanned = 0, first = 0, last = 0;
  std::optional<Line> hull;
  bool hull_is_finite = true;
  void extend(const HistorySegmentSequence& segments) {
    for (; scanned < segments.size(); ++scanned) {
      const auto item = segments.pin(scanned);
      std::optional<Line> line;
      try {
        line = affine_source(*item);
      } catch (const std::invalid_argument& error) {
        // Outward arithmetic can exceed the finite binary64 interval domain.
        if (!nonfinite_enclosure(error)) throw;
        continue;
      }
      if (!line) continue;
      last = scanned;
      if (!hull) {
        first = scanned;
        hull = line;
      } else if (hull_is_finite) {
        IntervalVector position = line->position;
        try {
          position = add(position, scale(hull->origin - line->origin, line->velocity));
        } catch (const std::invalid_argument& error) {
          if (!nonfinite_enclosure(error)) throw;
          // An unrepresentable aggregate must not exclude later pieces.
          hull_is_finite = false;
          continue;
        }
        for (std::size_t k = 0; k < 3; ++k) {
          hull->position[k] = hull->position[k].hull(position[k]);
          hull->velocity[k] = hull->velocity[k].hull(line->velocity[k]);
        }
      }
    }
  }
};

struct Receiver {
  Interval t0, h;
  IntervalVector x, v, c2;
  explicit Receiver(const CubicHistorySegment& seg)
      : t0(seg.t_start_interval()), h(seg.t_end_interval() - t0),
        x(column(seg, 0)), v(column(seg, 1)), c2(column(seg, 2)) {}
};

// g is the displacement from the extrapolated source at reception t.
// For age d the squared cone equation is alpha*d²+2*(v.g)*d+g.g=0.
struct Cone {
  const Receiver& receiver;
  const Line& line;
  Interval alpha;
  IntervalVector c0, c1, c2;
  Cone(const Receiver& r, const Line& s)
      : receiver(r), line(s), alpha(squared_norm(s.velocity) - Interval::point(1)),
        c0(subtract(subtract(r.x, s.position), scale(r.t0 - s.origin, s.velocity))),
        c1(scale(r.h, subtract(r.v, s.velocity))), c2(scale(interval_square(r.h), r.c2)) {}
  IntervalVector chord(const Interval& u) const {
    return add(c0, scale(u, add(c1, scale(u, c2))));
  }
  Interval discriminant(const IntervalVector& g) const {
    return interval_square(dot(line.velocity, g)) - alpha * squared_norm(g);
  }
  Interval half_derivative(const Interval& u, const IntervalVector& g) const {
    const auto derivative = add(c1, scale(Interval::point(2)*u, c2));
    return dot(line.velocity, g)*dot(line.velocity, derivative) - alpha*dot(g, derivative);
  }
  Interval emission(const Interval& u, const Interval& beta) const {
    return receiver.t0 + u * receiver.h + beta / alpha;
  }
};

struct SourceDomain {
  const HistorySegmentSequence& segments;
  std::size_t index;
  const CubicHistorySegment& piece;
  std::optional<bool> joins_left, joins_right;

  bool encloses(const Interval& time) {
    if (time.lower() <= piece.t_start_interval().upper()) {
      if (index == 0) return false;
      const auto prev = segments.pin(index - 1);
      if (time.lower() <= prev->t_start_interval().upper()) return false;
      if (!joins_left) joins_left = prev->continues_same_nominal_affine(piece);
      if (!*joins_left) return false;
    }
    if (time.upper() >= piece.t_end_interval().lower()) {
      if (index + 1 == segments.size()) return false;
      const auto next = segments.pin(index + 1);
      if (time.upper() >= next->t_end_interval().lower()) return false;
      if (!joins_right) joins_right = piece.continues_same_nominal_affine(*next);
      if (!*joins_right) return false;
    }
    return true;
  }
};

// A strict sign change gives an interior zero by continuity. Nonzero D'
// gives a transverse ordinary two-root transition. Strict positive age and
// an emission strictly inside this same affine piece certify both nearby
// roots of the unsquared, past light-cone equation.
inline bool crossing(const Cone& cone, SourceDomain& source,
                     double lo, double hi, unsigned depth, unsigned& visits) {
  if (visits == 0) return false;
  --visits;
  const Interval u(lo, hi);
  const auto g = cone.chord(u);
  if (cone.discriminant(g).excludes_zero()) return false;
  const auto beta = dot(cone.line.velocity, g);
  if (beta.lower() >= 0) return false;
  const auto s = cone.emission(u, beta);
  if (s.upper() < source.piece.t_start_interval().lower() || s.lower() > source.piece.t_end_interval().upper())
    return false;
  const auto derivative = cone.half_derivative(u, g);
  const int sign_lo = cone.discriminant(cone.chord(Interval::point(lo))).strict_sign();
  const int sign_hi = cone.discriminant(cone.chord(Interval::point(hi))).strict_sign();
  if (derivative.excludes_zero()) {
    if (sign_lo != 0 && sign_lo == sign_hi) return false;
    if (sign_lo * sign_hi < 0 && beta.upper() < 0 && source.encloses(s))
      return true;
  }
  if (depth == 0) return false;
  const double mid = std::midpoint(lo, hi);
  // The central bracket also covers an exactly dyadic zero on the child join.
  if (cone.discriminant(cone.chord(Interval::point(mid))).contains_zero() &&
      crossing(cone, source, std::midpoint(lo, mid), std::midpoint(mid, hi), depth - 1, visits)) return true;
  return crossing(cone, source, lo, mid, depth - 1, visits) ||
         crossing(cone, source, mid, hi, depth - 1, visits);
}

inline bool pair_crosses(const Receiver& receiver, const CubicHistorySegment& candidate,
                         const HistorySegmentSequence& source, const SourceIndex& index, bool self) {
  const Interval whole(0, 1);
  std::size_t begin = index.first, end = index.last + 1;
  std::optional<Interval> times;
  if (index.hull_is_finite) {
    try {
      const Cone broad(receiver, *index.hull);
      const auto g = broad.chord(whole);
      if (broad.discriminant(g).excludes_zero()) return false;
      const auto beta = dot(broad.line.velocity, g);
      if (beta.lower() >= 0) return false;
      if (broad.alpha.lower() > 0) times = broad.emission(whole, beta);
    } catch (const std::invalid_argument& error) {
      if (!nonfinite_enclosure(error)) throw;
    }
  }
  if (times) {
    // Search only pieces whose closed time range could contain the emission.
    while (begin < end) {
      const auto mid = std::midpoint(begin, end);
      if (source.pin(mid)->t_end_interval().upper() < times->lower()) begin = mid + 1;
      else end = mid;
    }
  }
  for (std::size_t j = begin; j <= index.last; ++j) {
    if (self && j + 1 == source.size()) continue; // Within one affine worldline, only zero age.
    const auto piece = source.pin(j);
    if (times && piece->t_start_interval().lower() > times->upper()) break;
    if (zero_column(candidate, 2)) {
      bool same_velocity = true;
      for (std::size_t k = 0; k < 3; ++k)
        same_velocity &= compare_exact_decimal_tokens(candidate.coefficient_tokens()[k][1],
                                                       piece->coefficient_tokens()[k][1]) == 0;
      if (same_velocity) continue; // D is constant, including identically zero.
    }
    try {
      const auto line = affine_source(*piece);
      if (!line) continue;
      unsigned visits = 128;
      SourceDomain domain{source, j, *piece, {}, {}};
      if (crossing(Cone(receiver, *line), domain, 0, 1, 24, visits)) return true;
    } catch (const std::invalid_argument& error) {
      if (!nonfinite_enclosure(error)) throw;
    }
  }
  return false;
}

inline bool step_crosses(const std::vector<NativePublishedPath>& paths, std::vector<SourceIndex>& sources) {
  sources.resize(paths.size());
  bool has_affine_source = false;
  for (std::size_t i = 0; i < paths.size(); ++i) {
    sources[i].extend(paths[i].history.segments());
    has_affine_source |= sources[i].hull.has_value();
  }
  if (!has_affine_source) return false;
  for (std::size_t i = 0; i < paths.size(); ++i) {
    const auto& segments = paths[i].history.segments();
    const auto candidate = segments.pin(segments.size()-1);
    try {
      const Receiver receiver(*candidate);
      for (std::size_t j = 0; j < sources.size(); ++j) {
        if (sources[j].hull &&
            pair_crosses(receiver, *candidate, paths[j].history.segments(), sources[j], i == j)) return true;
      }
    } catch (const std::invalid_argument& error) {
      if (!nonfinite_enclosure(error)) throw;
    }
  }
  return false;
}

}  // namespace architrino::eom::display_fold
