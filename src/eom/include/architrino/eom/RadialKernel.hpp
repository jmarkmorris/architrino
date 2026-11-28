#pragma once
#include "architrino/eom/Interval.hpp"
#include <stdexcept>

namespace architrino::eom {
// Complete registered radial responses, not an arbitrary power-law selector.
enum class RadialKernel { canonical_inverse_square, logarithmic_inverse_distance, smooth_short_range };

inline Interval radial_squared_base(RadialKernel kernel, const Interval& separation,
                                    const Interval& weakening_length) {
  if (kernel == RadialKernel::smooth_short_range) {
    if (!(weakening_length.lower() > 0))
      throw std::invalid_argument("positive weakening length required for smooth short-range reception");
    return interval_square(separation) + interval_square(weakening_length);
  }
  return interval_square(separation);
}

inline Interval radial_denominator(RadialKernel kernel, const Interval& base, const Interval& separation) {
  if (kernel == RadialKernel::logarithmic_inverse_distance) return base;
  return base * (kernel == RadialKernel::smooth_short_range ? interval_sqrt(base) : separation);
}
}
