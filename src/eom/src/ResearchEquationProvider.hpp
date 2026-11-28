#pragma once

#include "architrino/eom/EquationProvider.hpp"
#include "architrino/eom/DisplayEvaluation.hpp"

namespace architrino::eom {

const EquationProvider* find_research_equation_provider(
    const NativeCoupledEvolutionRequest& request);
void select_research_display_equation(
    const NativeCoupledEvolutionRequest& request, DisplayEvaluationRequest& display);
std::string research_equation_capabilities_json();

}  // namespace architrino::eom
