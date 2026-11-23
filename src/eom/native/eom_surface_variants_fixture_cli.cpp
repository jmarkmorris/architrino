#include "architrino/eom/CoupledEvolution.hpp"
#include "architrino/eom/EquationRegistry.hpp"
#include "architrino/eom/MatchedPairEnclosure.hpp"
#include "architrino/eom/ProviderTransport.hpp"
#include <cmath>
#include <iostream>
#include <stdexcept>
using namespace architrino::eom;
namespace {
void check(bool condition, const char* message) {
  if (!condition) throw std::runtime_error(message);
}

NativeCoupledPathInput linear_path(const std::string& start, const std::string& end,
    const std::string& x, const std::string& y, const std::string& vy = "0") {
  CubicCoefficientTokens coefficients{{{x,"0","0","0"},{y,vy,"0","0"},{"0","0","0","0"}}};
  return {"a", "1", RetainedHistory("a", {CubicHistorySegment(start, end, coefficients)})};
}

void check_ring_restart(NativeCoupledEvolutionRequest r) {
  r.surface_geometry->kind = "parallel-rings";
  r.surface_geometry->radius = r.surface_geometry->separation = "1";
  r.paths = {linear_path("-2", "0", "-0.5", "1")};
  r.maximum_step = r.initial_step = r.end_time = "0.125";
  const auto prefix = evolve_native_coupled_histories(r);
  check(prefix.status == "completed", "ring prefix failed");
  const auto checkpoint = create_provider_checkpoint(r, prefix);
  const auto resumed = resume_provider_checkpoint(r, checkpoint, "0.25");
  r.end_time = "0.25";
  const auto full = evolve_native_coupled_histories(r);
  check(full.status == "completed" && resumed.status == "completed" &&
      resumed.accepted_end_time == "0.25" && resumed.accepted_step_count == 2 &&
      resumed.histories[0].history.provenance_fingerprint() == full.histories[0].history.provenance_fingerprint(),
      "ring restart did not reproduce the complete two-step history");
  check(resumed.histories[0].history.nominal_position(0.25) == std::array<double,3>{-0.5,1,0},
      "stationary ring path moved on restart");
}

void check_display_clock(NativeCoupledEvolutionRequest r) {
  r.start_time = "+1e12";
  r.end_time = "1000000000000.02";
  r.initial_step = "0.02";
  r.maximum_step = "1e-2";
  r.paths = {linear_path("999999999999", r.start_time, "1", "0")};
  const auto full = evolve_native_coupled_histories(r);
  check(full.status == "completed" && full.accepted_step_count == 2 &&
      full.histories[0].history.segments().pin(1)->t_end_token() == "1000000000000.01" &&
      full.accepted_end_time == r.end_time, "display clock skipped the intermediate boundary");
  r.initial_step = "1e-5";
  const auto stalled = evolve_native_coupled_histories(r);
  check(stalled.halt_code == "display_time_resolution_exhausted" && stalled.accepted_step_count == 0 &&
      stalled.accepted_end_time == r.start_time, "sub-resolution step advanced the clock");
}

void check_projected_speed(NativeCoupledEvolutionRequest r) {
  r.initial_step = r.maximum_step = r.end_time = "0.5";
  r.paths = {linear_path("-2", "0", "1", "-1.821", "0.9105")};
  r.equation_selection->speed_domain = "strict";
  r.equation_selection->boundary_policy = "halt";
  const auto safe = evolve_native_coupled_histories(r);
  check(safe.status == "completed", "sub-boundary projected velocity was rejected");
  const auto v = safe.histories[0].history.nominal_velocity(0.5);
  // Unit circle: the tangent component has magnitude |x cross v| / |x|
  // at the predicted position (1 - h^2 u^2 / 2, h u), h=0.5, u=0.9105.
  check(std::abs(std::hypot(v[0],v[1],v[2]) - 0.999499543) < 1e-8, "unexpected projected speed");
  r.paths = {linear_path("-2", "0", "1", "-1.84", "0.92")};
  const auto unsafe = evolve_native_coupled_histories(r);
  check(unsafe.halt_code == "speed_domain_point_boundary" && unsafe.accepted_step_count == 0 &&
      unsafe.histories[0].history.t_end() == 0, "super-boundary projected velocity was published");
}

void check_logarithmic_admission(NativeCoupledEvolutionRequest r) {
  r.equation_selection->composition_id = "logarithmic-surface/v1";
  r.far_field_enclosure_fraction = "0e-10";
  (void)require_equation_provider(r);
  const auto expect_rejection = [](const NativeCoupledEvolutionRequest& request) {
    try { (void)require_equation_provider(request); }
    catch (const EquationAdmissionError& e) {
      check(e.code() == "unsupported_model_combination", "unexpected logarithmic admission error");
      return;
    }
    throw std::runtime_error("canonical enclosure admitted for logarithmic interaction");
  };
  r.error_bound_checking = "strict";
  r.far_field_enclosure_fraction = "0.5";
  expect_rejection(r);
  r.far_field_enclosure_fraction = "0";
  r.matched_pair_enclosure_policy = kMatchedPairPolicySnapshotSingleSlab;
  expect_rejection(r);
}
}
int main(){
  // Independent stationary-source control on the unit sphere. Receiver (1,0,0),
  // transmitter (0,1,0), both positive: separation sqrt(2), source factor 1.
  // Tangent y acceleration is -1/(2 sqrt(2)) canonical, -1/2 logarithmic.
  const auto stationary=[](const std::string& id,const std::string& x,const std::string& y){
    return RetainedHistory(id,{CubicHistorySegment("-10","0",{{{x,"0","0","0"},{y,"0","0","0"},{"0","0","0","0"}}},"0","0")});
  };
  NativeCoupledEvolutionRequest r;
  r.run_id="surface-variant-known";r.surface_geometry.emplace();r.field_speed="1";r.coupling="1";
  r.start_time="0";r.end_time="0.000001";r.initial_step="0.000001";r.maximum_step="0.000001";r.minimum_step="0.000001";
  r.root_tolerance="1e-12";r.error_bound_checking="none";
  r.paths={{"receiver","1",stationary("receiver","1","0")},{"source","1",stationary("source","0","1")}};
  for(const auto& id:{"canonical-surface/v1","logarithmic-surface/v1"}){
    r.equation_selection=EquationSelection{id,"unrestricted","none","surface","numerical"};
    const auto result=evolve_native_coupled_histories(r);
    if(result.status!="completed"||result.exploratory_surface_diagnostics.empty())throw std::runtime_error("stationary known case did not complete");
    const double expected=std::string(id)=="canonical-surface/v1"?-1/(2*std::sqrt(2.)):-.5;
    const auto& d=result.exploratory_surface_diagnostics.front();
    if(std::abs(d.tangent_interaction[1].midpoint()-expected)>1e-10||std::abs(d.total_acceleration[1].midpoint()-expected)>1e-10)throw std::runtime_error("independent tangent acceleration failed");
    if(std::abs(d.tangent_interaction[0].midpoint())>1e-10)throw std::runtime_error("normal interaction was not projected out");
    std::cout<<"PASS "<<id<<" independent stationary-sphere tangent acceleration "<<expected<<'\n';
  }
  for (const auto& id : {"canonical-surface/v1", "logarithmic-surface/v1"}) {
    r.equation_selection->composition_id = id;
    check_ring_restart(r);
    check_display_clock(r);
    check_projected_speed(r);
  }
  check_logarithmic_admission(r);
  std::cout << "PASS ring checkpoint restart, shifted step boundaries, projected speed and logarithmic admission\n";
}
