const researchEquations = new Map([
  ['smooth-short-range/v1', { strictSupported: true }],
  ['amplitude-gradient/v1', {}],
  ['maxwell-e/v1', {}],
  ['maxwell-e-m/v1', {}],
  ['weber-instantaneous/v1', { pairOnly: true }],
  ['weber-delayed/v1', { pairOnly: true }],
  ['darwin/v1', { pairOnly: true }],
  ['radial-three-halves/v1', {}],
  ['triangular-reception-16-32/v1', { causalWidth: 1/16 }],
  ['triangular-reception-16-64/v1', { causalWidth: 1/16 }],
  ['triangular-reception-32-32/v1', { causalWidth: 1/32 }],
  ['triangular-reception-32-64/v1', { causalWidth: 1/32 }],
]);

export function unconstrainedResearchEquation(compositionId) {
  return researchEquations.get(compositionId);
}

export function usesRetainedStrictPublication(compositionId) {
  return compositionId === 'logarithmic/v1' || researchEquations.get(compositionId)?.strictSupported === true;
}

export function unconstrainedEquationSelection({
  compositionId = 'canonical/v1', speedDomain = 'unrestricted',
} = {}) {
  if (!['canonical/v1', 'logarithmic/v1'].includes(compositionId) && !researchEquations.has(compositionId))
    throw new Error('Choose a supported master equation variant.');
  if (!['unrestricted', 'inclusive', 'strict'].includes(speedDomain))
    throw new Error('Choose a supported speed domain.');
  return { compositionId, constraint: 'none', speedDomain, boundaryPolicy: speedDomain === 'unrestricted' ? 'none' : 'halt' };
}
