"""Build an isolated research version of the EOM row service with one extra cell exclusion."""
import argparse
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]

# The MPFR loop works on one retained cubic at a time. Restrict this
# experiment to distinct paths with exactly prescribed positions and speeds.
BEFORE = """    if (!geometry.transmitter_factor.has_value() ||
        geometry.transmitter_factor->contains_zero()) {
      if (mp_width_within(cell.lower, cell.upper, tolerance) ||
"""
AFTER = """    if (!geometry.transmitter_factor.has_value() ||
        geometry.transmitter_factor->contains_zero()) {
      const auto exact_segment = [](const MpCompiledSegment& segment) {
        const auto zero_error = [](const MpInterval& error) {
          return error.lower().compare_zero() == 0 &&
              error.upper().compare_zero() == 0;
        };
        return std::all_of(segment.position_errors.begin(), segment.position_errors.end(), zero_error) &&
            std::all_of(segment.velocity_errors.begin(), segment.velocity_errors.end(), zero_error);
      };
      if (!same_retained_history && geometry.transmitter_factor.has_value() &&
          exact_segment(transmitter_segment) && exact_segment(receiver_segment)) {
        const auto center = MpInterval::point(mp_midpoint(cell.lower, cell.upper));
        const auto at_center = mp_geometry(
            receiver_state, transmitter_segment, reception, center, field_speed);
        const auto residual_range =
            at_center.residual + *geometry.transmitter_factor * (emission - center);
        if (residual_range.excludes_zero()) {
          ++attempt.excluded_cells;
          return;
        }
      }
      if (mp_width_within(cell.lower, cell.upper, tolerance) ||
"""


def build(scratch, archive):
    scratch.mkdir(parents=True, exist_ok=True)
    raw = (ROOT/'src/eom/src/ExactPairBatch.cpp').read_text()
    if raw.count(BEFORE) != 1:
        raise RuntimeError('inspect the current MPFR classification loop before repeating the experiment')
    modified = scratch/'ExactPairCenteredResearch.cpp'
    modified.write_text(raw.replace(BEFORE, AFTER))
    executable = scratch/'eom-centered-research'
    subprocess.run(['clang++','-std=c++20','-O3','-DNDEBUG','-ffp-contract=off',
                    '-I'+str(ROOT/'src/eom/include'),'-I/opt/homebrew/include',
                    str(modified),str(ROOT/'scripts/eom/smooth-reception-exact-pair-flight.cpp'),
                    str(archive),'-L/opt/homebrew/lib','-lmpfr','-lgmp','-o',str(executable)],check=True)
    subprocess.run([str(executable.resolve()),'--controls'],check=True)
    return executable


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--scratch', type=Path, required=True)
    parser.add_argument('--archive', type=Path, required=True)
    args = parser.parse_args()
    print(build(args.scratch, args.archive))
