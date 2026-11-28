#pragma once

#include "architrino/eom/Decimal.hpp"
#include "architrino/eom/SurfaceGeometry.hpp"

#include <array>
#include <cmath>
#include <numeric>
#include <optional>
#include <stdexcept>

namespace architrino::eom::display_surface {

using Vector = std::array<double, 3>;

inline double inner(const Vector& x, const Vector& y) {
  return std::inner_product(x.begin(), x.end(), y.begin(), 0.0);
}

inline Vector add_scaled(Vector x, const Vector& y, double scale) {
  for (std::size_t k = 0; k < 3; ++k) x[k] += scale * y[k];
  return x;
}

inline double length(const Vector& x) {
  return std::hypot(x[0], x[1], x[2]);
}

inline Vector unit(Vector x) {
  const double magnitude = length(x);
  if (!(magnitude > 0)) throw std::runtime_error("display_surface_singular_chart");
  for (double& coordinate : x) coordinate /= magnitude;
  return x;
}

inline Vector midpoint(const IntervalVector& v) {
  return {v[0].midpoint(), v[1].midpoint(), v[2].midpoint()};
}

inline SurfaceGeometryEvaluation evaluate(const SurfaceGeometry& surface, const Vector& x) {
  return surface.evaluate({Interval::point(x[0]), Interval::point(x[1]), Interval::point(x[2])});
}

// Rotate the entire tangent vector isometrically from one normal to the next.
// The caller splits a near-antipodal rotation through the direction of travel.
inline Vector transport(const Vector& v, const Vector& from, const Vector& to) {
  return add_scaled(v, add_scaled(from, to, 1.0), -inner(v, to) / (1.0 + inner(from, to)));
}

// Return a local correction to the actual surface. Both retractions are exact
// in body coordinates even when an ordinary exploratory step is very large.
inline Vector retract(const SurfaceGeometry& surface, const Vector& start, const Vector& predicted) {
  const auto body = [&](const Vector& world) {
    return midpoint(surface.body_position(
        {Interval::point(world[0]), Interval::point(world[1]), Interval::point(world[2])}));
  };
  const auto& geometry = surface.definition();
  const double radius = parse_finite_double(geometry.radius, "surface radius");
  const Vector y = body(predicted);
  Vector correction;
  if (geometry.kind == "oblate") {
    const double flattening = parse_finite_double(geometry.flattening, "oblate flattening");
    Vector direction = y;
    double radial_length = std::hypot(y[0], y[1], y[2] / flattening);
    if (radial_length == 0.0) {
      direction = body(start);
      radial_length = std::hypot(direction[0], direction[1], direction[2] / flattening);
      correction = add_scaled(Vector{}, direction, radius / radial_length);
    } else {
      correction = add_scaled(Vector{}, direction, (radius - radial_length) / radial_length);
    }
  } else {
    const double major = parse_finite_double(geometry.major_radius, "torus major radius");
    const double rho = std::hypot(y[0], y[1]);
    const Vector azimuth = rho > 0.0 ? Vector{y[0] / rho, y[1] / rho, 0.0} : unit(
        Vector{body(start)[0], body(start)[1], 0.0});
    Vector tube = {rho - major, 0.0, y[2]};
    if (length(tube) == 0.0) {
      const auto previous = body(start);
      tube = {std::hypot(previous[0], previous[1]) - major, 0.0, previous[2]};
    }
    tube = unit(tube);
    const double radial_change = radius * tube[0] - (rho - major);
    correction = {azimuth[0] * radial_change, azimuth[1] * radial_change, radius * tube[2] - y[2]};
  }
  return midpoint(surface.world_vector({Interval::point(correction[0]), Interval::point(correction[1]),
                                        Interval::point(correction[2])}));
}

struct Endpoint {
  Vector displacement;
  Vector velocity;
};

inline Endpoint step(const SurfaceGeometry& surface,
                     const Vector& x, Vector velocity, const IntervalVector& tangent_row, double dt) {
  const auto& geometry = surface.definition();
  const bool ring = geometry.kind == "parallel-rings";
  const bool circular = ring || geometry.kind == "sphere";
  Vector normal, displacement{}, tangent = midpoint(tangent_row);
  double curvature = 0.0;
  std::optional<SurfaceGeometryEvaluation> initial;
  if (circular) {
    Vector radial = x;
    if (ring) {
      const double gap = parse_finite_double(geometry.separation, "ring separation");
      displacement[0] = (x[0] < 0 ? -0.5 : 0.5) * gap - x[0];
      radial[0] = velocity[0] = tangent[0] = 0.0;
    } else {
      for (std::size_t k = 0; k < 3; ++k) {
        radial[k] -= parse_finite_double(geometry.center[k], "sphere center");
      }
    }
    const double radius = parse_finite_double(geometry.radius, "surface radius");
    normal = unit(radial);
    displacement = add_scaled(displacement, normal, radius - length(radial));
    curvature = -1.0 / radius;
  } else {
    initial = evaluate(surface, x);
    normal = unit(midpoint(initial->gradient));
  }
  velocity = add_scaled(velocity, normal, -inner(velocity, normal));
  tangent = add_scaled(tangent, normal, -inner(tangent, normal));
  const Vector predicted_velocity = add_scaled(velocity, tangent, dt);
  const Vector mid_velocity = add_scaled(velocity, tangent, 0.5 * dt);
  const double distance = dt * length(mid_velocity);
  if (distance == 0.0 && circular) return {displacement, predicted_velocity};
  const Vector direction = distance == 0.0 ? Vector{} : unit(mid_velocity);
  if (!circular) {
    Vector hessian_times_direction;
    for (std::size_t k = 0; k < 3; ++k) {
      hessian_times_direction[k] = inner(midpoint(initial->hessian[k]), direction);
    }
    curvature = -inner(direction, hessian_times_direction) / length(midpoint(initial->gradient));
  }

  // Advance along the local osculating circle. The zero-curvature limit is a
  // straight tangent step. Using 2*sin(angle/2)^2 preserves small deflections.
  const double angle = curvature * distance;
  const double sine = std::sin(angle);
  const double half_sine = std::sin(0.5 * angle);
  const double one_minus_cosine = 2.0 * half_sine * half_sine;
  displacement = add_scaled(displacement, direction, angle == 0.0 ? distance : distance * (sine / angle));
  displacement = add_scaled(displacement, normal, angle == 0.0 ? 0.0 : distance * (one_minus_cosine / angle));
  if (circular) {
    const double along = inner(predicted_velocity, direction);
    return {displacement, add_scaled(add_scaled(predicted_velocity, direction, -along * one_minus_cosine),
                                     normal, along * sine)};
  }

  const Vector correction = retract(surface, x, add_scaled(x, displacement, 1.0));
  displacement = add_scaled(displacement, correction, 1.0);
  const Vector endpoint_normal = unit(midpoint(evaluate(surface, add_scaled(x, displacement, 1.0)).gradient));
  if (inner(normal, endpoint_normal) < -0.9) {
    return {displacement, transport(transport(predicted_velocity, normal, direction), direction, endpoint_normal)};
  }
  return {displacement, transport(predicted_velocity, normal, endpoint_normal)};
}

}  // namespace architrino::eom::display_surface
