cmake_minimum_required(VERSION 3.20)
project(architrino_eom_native LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

option(
  EOM_ENABLE_SANITIZERS
  "Build the EOM solver and fixtures with AddressSanitizer and UndefinedBehaviorSanitizer"
  OFF
)
if(EOM_ENABLE_SANITIZERS)
  if(CMAKE_CXX_COMPILER_ID MATCHES "Clang|GNU")
    add_compile_options(-fsanitize=address,undefined -fno-omit-frame-pointer)
    add_link_options(-fsanitize=address,undefined -fno-omit-frame-pointer)
  else()
    message(FATAL_ERROR
      "EOM_ENABLE_SANITIZERS requires a Clang or GNU-compatible compiler")
  endif()
endif()

find_package(Threads REQUIRED)
find_path(MPFR_INCLUDE_DIR mpfr.h REQUIRED)
find_library(MPFR_LIBRARY mpfr REQUIRED)
find_library(GMP_LIBRARY gmp REQUIRED)
find_path(EOM_BOOST_INCLUDE_DIR boost/json.hpp HINTS ${MPFR_INCLUDE_DIR} REQUIRED)
find_library(EOM_BOOST_JSON_LIBRARY boost_json REQUIRED)
include(cmake/EquationSourceIdentity.cmake)

add_library(eom_native STATIC
  src/Interval.cpp
  src/History.cpp
  src/BlockExclusion.cpp
  src/CertifiedTraversal.cpp
  src/CenteredAffine.cpp
  src/ExactPairBatch.cpp
  src/CertifiedAcceleration.cpp
  src/MultiprecisionAcceleration.cpp
  src/CoupledEvolution.cpp
  src/DelayedRootSensitivity.cpp
  src/DisplayEvaluation.cpp
  src/DisplayEvolution.cpp
  src/JointState.cpp
  src/JointAffineHistory.cpp
  src/JointAccelerationSnapshot.cpp
  src/JointEndpointCorrector.cpp
  src/JointRootBracket.cpp
  src/JointSharpRow.cpp
  src/Krawczyk.cpp
  src/RootTimeBudget.cpp
  src/SharpAccelerationSensitivity.cpp
  src/ShadowAffineDiagnostic.cpp
  src/Checkpoint.cpp
  src/EquationPlan.cpp
  src/EquationProvider.cpp
  src/ResearchEquationProvider.cpp
  src/EquationRegistry.cpp
  src/SurfaceGeometry.cpp
  src/SurfaceConstraint.cpp
  src/RetainedPublication.cpp
  src/LogarithmicEquationProvider.cpp
  src/SurfaceEquationProvider.cpp
  src/SpeedDomain.cpp
  src/ProviderTransport.cpp
  src/MatchedPairEnclosure.cpp
  src/ValidatedFarStep.cpp
  src/ValidatedEvolution.cpp
  src/ValidatedRunRecord.cpp
  src/ValidatedOrdinaryBridge.cpp
)
target_include_directories(eom_native
  PUBLIC include
  PRIVATE ${MPFR_INCLUDE_DIR} ${EOM_GMP_INCLUDE_DIR} ${EOM_BOOST_INCLUDE_DIR} "${EOM_IDENTITY_INCLUDE_DIR}"
)
target_link_libraries(eom_native PUBLIC Threads::Threads ${MPFR_LIBRARY} ${GMP_LIBRARY} ${EOM_BOOST_JSON_LIBRARY})
target_compile_options(
  eom_native PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

add_executable(eom_equation_inspect_cli native/eom_equation_inspect_cli.cpp)
add_executable(eom_provider_transport_fixture_cli native/eom_provider_transport_fixture_cli.cpp)
target_link_libraries(eom_provider_transport_fixture_cli PRIVATE eom_native)
target_compile_options(eom_provider_transport_fixture_cli PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)
add_executable(eom_surface_fixture_cli native/eom_surface_fixture_cli.cpp)
target_link_libraries(eom_surface_fixture_cli PRIVATE eom_native)
target_compile_options(eom_surface_fixture_cli PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)
target_link_libraries(eom_equation_inspect_cli PRIVATE eom_native)
target_compile_options(eom_equation_inspect_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)

# Focused Stage A contract fixture; no additional recurring test enrollment.
add_executable(eom_equation_provider_fixture_cli
  native/eom_equation_provider_fixture_cli.cpp)
target_link_libraries(eom_equation_provider_fixture_cli PRIVATE eom_native)
target_compile_options(eom_equation_provider_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)

add_executable(eom_native_fixture_cli native/eom_native_fixture_cli.cpp)
target_link_libraries(eom_native_fixture_cli PRIVATE eom_native)
target_compile_options(
  eom_native_fixture_cli PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

add_executable(eom_recursive_block_benchmark_cli
  native/eom_recursive_block_benchmark_cli.cpp
)
target_link_libraries(eom_recursive_block_benchmark_cli PRIVATE eom_native)
target_compile_options(eom_recursive_block_benchmark_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

add_executable(eom_history_profile_cli
  native/eom_history_profile_cli.cpp
)
target_link_libraries(eom_history_profile_cli PRIVATE eom_native)
target_compile_options(eom_history_profile_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

find_path(F5_ADAPTER_BOOST_INCLUDE_DIR boost/property_tree/json_parser.hpp
  HINTS ${MPFR_INCLUDE_DIR} REQUIRED
)
add_executable(eom_f5_enclosed_root_cli native/eom_f5_enclosed_root_cli.cpp)
target_include_directories(eom_f5_enclosed_root_cli PRIVATE ${F5_ADAPTER_BOOST_INCLUDE_DIR})
target_link_libraries(eom_f5_enclosed_root_cli PRIVATE eom_native)
target_compile_options(eom_f5_enclosed_root_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

# Manual fixture: inline outward rounding equals the libm nextafter steps
# bit for bit; no recurring test enrollment.
add_executable(eom_interval_rounding_fixture_cli
  native/eom_interval_rounding_fixture_cli.cpp)
target_link_libraries(eom_interval_rounding_fixture_cli PRIVATE eom_native)
target_compile_options(eom_interval_rounding_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)

# Focused matched-pair enclosure fixture; no recurring test enrollment.
add_executable(eom_matched_pair_fixture_cli
  native/eom_matched_pair_fixture_cli.cpp
)
target_link_libraries(eom_matched_pair_fixture_cli PRIVATE eom_native)
target_compile_definitions(eom_matched_pair_fixture_cli
  PRIVATE EOM_MATCHED_PAIR_SNAPSHOT_FIXTURE)
target_compile_options(eom_matched_pair_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

# Manual validated far-step producer and tube-consumer fixture; no recurring
# test enrollment.
add_executable(eom_validated_far_step_fixture_cli
  native/eom_validated_far_step_fixture_cli.cpp
)
target_link_libraries(eom_validated_far_step_fixture_cli PRIVATE eom_native)
target_compile_options(eom_validated_far_step_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

# Manual validated evolution driver fixture; no recurring test enrollment.
add_executable(eom_validated_evolution_fixture_cli
  native/eom_validated_evolution_fixture_cli.cpp
)
target_link_libraries(eom_validated_evolution_fixture_cli PRIVATE eom_native)
target_compile_options(eom_validated_evolution_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

add_executable(eom_native_acceleration_fixture_cli
  native/eom_native_acceleration_fixture_cli.cpp
)
target_link_libraries(eom_native_acceleration_fixture_cli PRIVATE eom_native)
target_compile_options(eom_native_acceleration_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

add_executable(eom_native_evolution_fixture_cli
  native/eom_native_evolution_fixture_cli.cpp
)

add_executable(eom_stationary_joint_frontier_fixture_cli
  native/eom_stationary_joint_frontier_fixture_cli.cpp
)

add_executable(eom_borg_shadow_cli native/eom_borg_shadow_cli.cpp)
target_link_libraries(eom_borg_shadow_cli PRIVATE eom_native)
target_compile_options(
  eom_borg_shadow_cli PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)
target_link_libraries(eom_native_evolution_fixture_cli PRIVATE eom_native)
target_compile_options(eom_native_evolution_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)
target_link_libraries(
  eom_stationary_joint_frontier_fixture_cli PRIVATE eom_native
)
target_compile_options(eom_stationary_joint_frontier_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off
)

enable_testing()
add_test(NAME eom_native_fixture COMMAND eom_native_fixture_cli all)
add_test(
  NAME eom_native_acceleration_fixture
  COMMAND eom_native_acceleration_fixture_cli all
)
add_test(
  NAME eom_history_pin_lifetime
  COMMAND eom_history_profile_cli pin-lifetime
)
add_test(
  NAME eom_history_terminal_state_equivalence
  COMMAND eom_history_profile_cli terminal-state-equivalence
)
add_test(
  NAME eom_native_evolution_fixture
  COMMAND eom_native_evolution_fixture_cli all
)
add_test(
  NAME eom_stationary_joint_frontier_fixture
  COMMAND eom_stationary_joint_frontier_fixture_cli
)
add_test(
  NAME eom_borg_shadow_protocol_version
  COMMAND eom_borg_shadow_cli print-protocol-version
)
set_tests_properties(
  eom_borg_shadow_protocol_version
  PROPERTIES PASS_REGULAR_EXPRESSION "^EOM_BORG_NATIVE_V11"
)

# Focused fixture for gate O1 of the ordinary integration; no recurring
# suite enrollment.
add_executable(eom_validated_ordinary_fixture_cli
  native/eom_validated_ordinary_fixture_cli.cpp)
target_link_libraries(eom_validated_ordinary_fixture_cli PRIVATE eom_native)
target_compile_options(eom_validated_ordinary_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)

# Focused fixture for gate O2 of the ordinary integration; no recurring
# suite enrollment.
add_executable(eom_validated_persistence_fixture_cli
  native/eom_validated_persistence_fixture_cli.cpp)
target_link_libraries(eom_validated_persistence_fixture_cli PRIVATE eom_native)
target_include_directories(eom_validated_persistence_fixture_cli
  PRIVATE ${EOM_BOOST_INCLUDE_DIR})
target_compile_options(eom_validated_persistence_fixture_cli
  PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)

# Explicit-use logarithmic qualification; no recurring test enrollment.
add_executable(eom_logarithmic_fixture_cli native/eom_logarithmic_fixture_cli.cpp)
target_link_libraries(eom_logarithmic_fixture_cli PRIVATE eom_native)
target_compile_options(eom_logarithmic_fixture_cli PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)

# Explicit-use independent control for exploratory acceleration weighting.
add_executable(eom_error_bound_choice_fixture_cli native/eom_error_bound_choice_fixture_cli.cpp)
target_link_libraries(eom_error_bound_choice_fixture_cli PRIVATE eom_native)

# Explicit-use equation/surface composition control; no recurring enrollment.
add_executable(eom_surface_variants_fixture_cli native/eom_surface_variants_fixture_cli.cpp)
target_link_libraries(eom_surface_variants_fixture_cli PRIVATE eom_native)
target_compile_options(eom_surface_variants_fixture_cli PRIVATE -Wall -Wextra -Wpedantic -ffp-contract=off)
