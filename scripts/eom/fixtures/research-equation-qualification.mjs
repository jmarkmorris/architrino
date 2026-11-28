// Manual qualification for the ordinary exploratory v2 profiles.
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { createServer } from 'node:http';
import { resolve } from 'node:path';
import { createEomV2Service } from '../../dev/EomV2Service.mjs';
import { createEomV2HttpClient } from '../../../src/apps/shared/EomV2HttpClient.js';
import { createSurfaceExperiment, updateSurfaceExperiment } from '../../../src/apps/surface/SurfaceExperiment.js';
import { DEFAULT_SURFACE_INITIAL_CONDITIONS, editSurfaceInitialConditions } from '../../../src/apps/surface/SurfaceInitialConditions.js';
import { validateSurfaceRecord, validateSurfaceRequest } from '../../../src/apps/surface/SurfaceRecord.js';
import { createLatticeDisturbanceExperiment } from '../../../src/apps/lattice-lab/LatticeDisturbanceExperiment.js';
import { unconstrainedEquationSelection } from '../../../src/apps/shared/UnconstrainedEquationSelection.js';

const binary = process.argv[2];
if (!binary) throw new Error('Pass the freshly built eom_borg_shadow_cli path.');

function execute(operation, request, extra = {}) {
  const result = spawnSync(binary, ['eom-v2'], {
    input: JSON.stringify({ operation, ...(request ? { request } : {}), ...extra }),
    encoding: 'utf8',
    maxBuffer: 16 * 1024 * 1024,
  });
  assert.ifError(result.error);
  assert.equal(result.status, 0, result.stderr);
  return JSON.parse(result.stdout);
}

function acceleration(result, id) {
  return result.publishedExtensions.find(path => path.pathId === id)
    .segments[0].coefficients.map(row => 2 * Number(row[2]));
}

function close(actual, expected, tolerance = 1e-8) {
  assert.equal(actual.length, expected.length);
  actual.forEach((value, i) => {
    assert.ok(Math.abs(value - expected[i]) <= tolerance, `${actual} != ${expected}`);
  });
}

close(acceleration({ publishedExtensions: [{
  pathId: 'a', segments: [{ coefficients: [[0, 0, 1, 0], [0, 0, -2, 0], [0, 0, 0, 0]] }],
}] }, 'a'), [2, -4, 0]);
console.log('Known polynomial acceleration extraction control passed.');

function path(pathId, charge, coefficients, start = '-8') {
  return { pathId, charge, history: { kind: 'cubic', segments: [{
    start, end: '0', coefficients: coefficients.map(row => row.map(String)),
    positionErrors: ['0', '0', '0'], velocityErrors: ['0', '0', '0'],
  }] } };
}

const stationary = (id, x, charge = '1') =>
  path(id, charge, [[x, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]);
const lowStep = '0.001';
const requestFor = (id, paths, coupling = '1') => ({
  schema: 'eom_evolution_request/v2',
  runId: 'research-qualification',
  model: { ...unconstrainedEquationSelection({ compositionId: id }), fieldSpeed: '1', coupling },
  interval: { start: '0', end: lowStep },
  numerics: { errorBoundChecking: 'none', initialStep: lowStep, maximumStep: lowStep },
  paths,
});

function evolve(request) {
  const result = execute('evolve', request);
  assert.equal(result.status, 'completed', JSON.stringify(result.halt ?? result));
  assert.equal(result.evidence.numericalAcceptance, 'display-only');
  assert.equal(result.resolvedModel.modelBindingId, request.model.compositionId);
  return result;
}

// The stationary limits are derived from the frozen laws. Instantaneous
// Weber divides by 1+2/R, delayed Weber by 1+1/R, and Darwin by 1+1/R
// for this opposite-polarity pair. The finite-width integral of the
// stationary gap window is one, and stationary self displacement is zero.
const pair = [stationary('a', 2), stationary('b', 0, '-1')];
const controls = new Map([
  ['amplitude-gradient/v1', [-1/4, pair]],
  ['maxwell-e/v1', [-1/4, pair]],
  ['maxwell-e-m/v1', [-1/4, pair]],
  ['weber-instantaneous/v1', [-1/8, pair]],
  ['weber-delayed/v1', [-1/6, pair]],
  ['darwin/v1', [-1/(40*41), [
    path('a', '1', [[40, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], '-1'),
    stationary('b', 0, '-1'),
  ]]],
  ['smooth-short-range/v1', [-2 / (5 * Math.sqrt(5)), pair]],
  ['radial-three-halves/v1', [-1 / (2 * Math.sqrt(2)), pair]],
]);
for (const width of [16, 32]) for (const core of [32, 64]) {
  controls.set(`triangular-reception-${width}-${core}/v1`, [-2 / Math.hypot(2, 1/core) ** 3, pair]);
}

const capabilities = execute('capabilities');
const offered = capabilities.compositions.filter(row => controls.has(row.id));
assert.equal(offered.length, controls.size);
const borgMarkup = readFileSync(new URL('../../../borg.html', import.meta.url), 'utf8');
const latticeMarkup = readFileSync(new URL('../../../lattice-lab.html', import.meta.url), 'utf8');
for (const { id, errorBoundChecking, preparation } of offered) {
  assert.deepEqual(errorBoundChecking, id==='smooth-short-range/v1' ? ['none','strict'] : ['none']);
  assert.ok(borgMarkup.includes(`<option value="${id}">`));
  assert.equal(latticeMarkup.includes(`<option value="${id}">`), preparation !== 'two-path');
  const [expected, paths] = controls.get(id);
  const request = requestFor(id, paths);
  const result = evolve(request);
  if (id.startsWith('triangular-reception-')) {
    const [, , width, core] = id.split(/[-/]/);
    assert.equal(Number(result.resolvedModel.parameters.causalWidth), 1 / Number(width));
    assert.equal(Number(result.resolvedModel.parameters.coreScale), 1 / Number(core));
  }
  close(acceleration(result, 'a'), [expected, 0, 0]);
  close(acceleration(result, 'b'), [-expected, 0, 0]);
  const checkpoint = result.checkpoint.data;
  assert.equal(checkpoint.providerState.schema, 'exploratory-point/v1');
  const resumed = execute('resume', request, { checkpoint, endTime: '0.002' });
  assert.equal(resumed.status, 'completed', JSON.stringify(resumed.halt ?? resumed));
  assert.equal(resumed.modelDigest, result.modelDigest);
  assert.equal(resumed.acceptedCoverage.end, '0.002');
  const unsplit = evolve({ ...request, interval: { start: '0', end: '0.002' } });
  for (const extension of resumed.publishedExtensions) {
    assert.deepEqual(extension.segments, unsplit.publishedExtensions
      .find(full => full.pathId === extension.pathId).segments.slice(1));
  }
  const strict = execute('inspect', {
    ...request, numerics: { ...request.numerics, errorBoundChecking: 'strict' },
  });
  if (id==='smooth-short-range/v1') assert.equal(strict.resolvedModel.compositionId,id);
  else assert.equal(strict.code, 'unsupported_model_combination');
}
console.log('Stationary closed forms, v8 split resumes and composition-specific Strict admission passed.');

// Root weights below are 1/(|D| R^(3/2)), with direction fixed by each hit.
const xPath = (id, charge, row, start) => path(id, charge, [row, [0,0,0,0], [0,0,0,0]], start);

// At reception the speed is 1+1/2048. The mean speed on a self chord
// of age d is 1+1/2048-d/2, so the only positive hit has age 1/1024
// and transmitter factor 1/2048. Its unit-coupling acceleration is 2^31.
const youngSelf = requestFor('canonical/v1', [
  xPath('member', '1', [0, 2041/2048, 0.5, 0], '-0.00390625'),
]);
youngSelf.interval.end = '0.000001';
youngSelf.numerics = {
  errorBoundChecking: 'none', rootTolerance: '0.001',
  initialStep: youngSelf.interval.end, maximumStep: youngSelf.interval.end,
  minimumStep: youngSelf.interval.end, maxStepAttempts: 1,
};
const unresolvedSelf = execute('evolve', youngSelf);
assert.equal(unresolvedSelf.status, 'halted');
assert.equal(unresolvedSelf.halt.code, 'display_root_isolation_unresolved');
assert.equal(unresolvedSelf.acceptedStepCount, 0);
assert.equal(unresolvedSelf.acceptedCoverage.end, '0');

const fineSelfRequest = {
  ...youngSelf, numerics: { ...youngSelf.numerics, rootTolerance: '1e-14' },
};
const translatedSelf = structuredClone(fineSelfRequest);
translatedSelf.paths[0].history.segments[0].coefficients[0][0] = String(2**40);
const joinedSelf = structuredClone(fineSelfRequest);
const beforeHit = joinedSelf.paths[0].history.segments[0];
const afterHit = structuredClone(beforeHit);
const joinLocalTime = 3/1024;
beforeHit.end = afterHit.start = String(-1/1024);
afterHit.coefficients[0][0] = String(joinLocalTime * (2041/2048 + joinLocalTime/2));
afterHit.coefficients[0][1] = String(2041/2048 + joinLocalTime);
joinedSelf.paths[0].history.segments.push(afterHit);
for (const request of [fineSelfRequest, translatedSelf, joinedSelf]) {
  const result = execute('evolve', request);
  assert.equal(result.status, 'completed');
  assert.deepEqual(acceleration(result, 'member'), [2**31, 0, 0]);
}

// Constant motion above wake speed has no strictly past hit. At exactly
// wake speed every positive age is a hit and the ordinary row is undefined.
const affineSelf = speed => execute('evolve', {
  ...youngSelf, paths: [xPath('member', '1', [0, speed, 0, 0], '-0.00390625')],
});
const noSelfHit = affineSelf(2);
assert.equal(noSelfHit.status, 'completed');
assert.deepEqual(acceleration(noSelfHit, 'member'), [0, 0, 0]);
const coincidentSpeeds = affineSelf(1);
assert.equal(coincidentSpeeds.status, 'halted');
assert.equal(coincidentSpeeds.acceptedStepCount, 0);
console.log('Canonical short-delay self-hit, unresolved endpoint and affine controls passed.');

const smooth = 'smooth-short-range/v1';
// The exact affine endpoint is 1/8 even though binary64 evaluation of
// the two large terms individually loses that displacement.
const longAffine = path('coaster', '1', [
  ['-4503599627370495.875', '0.5', '0', '0'], [0, 0, 0, 0], [0, 0, 0, 0],
], '-9007199254740992');
const ballistic = evolve(requestFor(smooth, [longAffine]));
close(ballistic.publishedExtensions[0].segments[0].coefficients[0].map(Number),
  [0.125, 0.5, 0, 0], 0);
const smoothSurface = 'smooth-short-range-surface/v1';
const smoothStatic = evolve(requestFor(smooth, pair, '2'));
assert.equal(Number(smoothStatic.resolvedModel.parameters.weakeningLength), 2);
assert.equal(Number(smoothStatic.resolvedModel.parameters.causalWidth), 0);
assert.equal(Number(smoothStatic.resolvedModel.parameters.coreScale), 0);
close(acceleration(smoothStatic, 'a'), [-1 / (4 * Math.sqrt(2)), 0, 0]);
for (const k of ['0', '-1']) assert.equal(execute('inspect', requestFor(smooth, pair, k)).code, 'invalid_smooth_coupling');
assert.equal(execute('inspect', requestFor(smooth, [stationary('a', 1, '2')])).code, 'invalid_polarity');

// The short self chord above has range 1/1024 and inverse transmitter factor 2048.
// At a crossing the partner at the same point sees the identical positive-age hit.
const smoothSelf = structuredClone(fineSelfRequest);
smoothSelf.model.compositionId = smooth;
const selfExpected = 2 / (1 + 2**-20)**1.5;
close(acceleration(evolve(smoothSelf), 'member'), [selfExpected, 0, 0]);
const crossing = structuredClone(smoothSelf);
const t = 1/256;
crossing.paths.push(stationary('other', t*(2041/2048+t/2), '-1'));
const crossed = evolve(crossing);
close(acceleration(crossed, 'other'), [-selfExpected, 0, 0]);
close(acceleration(crossed, 'member'), [selfExpected, 0, 0]);

// Two affine paths at speed 2. Only the trailer receives, at ages D and D/3.
// The closed relative equation changes sign at the independently derived gap.
const equilibrium = Math.sqrt(3**(2/3) * (1 + 3**(2/3)));
for (const gap of [1, equilibrium, 4]) {
  const request = requestFor(smooth, [
    xPath('leader', '1', [-16,2,0,0], '-8'),
    xPath('trailer', '-1', [-16-gap,2,0,0], '-8'),
  ]);
  request.numerics.rootTolerance = '1e-12';
  const result = evolve(request);
  const gapAcceleration = gap*((1+gap*gap)**-1.5 - 3*(9+gap*gap)**-1.5);
  close(acceleration(result, 'leader'), [0,0,0]);
  close(acceleration(result, 'trailer'), [-gapAcceleration,0,0]);
}

// At the inner turning gap of the independently integrated axial orbit,
// the next positive-to-negative gap velocity marks the outer turn and
// the subsequent negative-to-positive crossing completes a full cycle.
const turningGap = 1.6431157622;
const quadraturePeriod = 27.4770176592;
let previousError = Infinity;
for (const step of [0.125, 0.0625, 0.03125]) {
  const request = requestFor(smooth, [
    xPath('leader', '1', [-16,2,0,0], '-8'),
    xPath('trailer', '-1', [-16-turningGap,2,0,0], '-8'),
  ]);
  request.interval.end = '29';
  request.numerics.initialStep = request.numerics.maximumStep = String(step);
  request.numerics.rootTolerance = '1e-11';
  const result = evolve(request);
  const [leader, trailer] = result.publishedExtensions.map(path => path.segments);
  const innerReturns = [];
  for (const [i, segment] of leader.entries()) {
    // The free ordinary point step has constant acceleration on each published segment.
    const a = segment.coefficients[0].map(Number), b = trailer[i].coefficients[0].map(Number);
    assert.equal(a[3], 0);
    assert.equal(b[3], 0);
    const velocity = a[1] - b[1], slope = 2*(a[2] - b[2]);
    const duration = Number(segment.end) - Number(segment.start);
    if (velocity < 0 && velocity + duration*slope >= 0)
      innerReturns.push(Number(segment.start) - velocity/slope);
  }
  assert.equal(innerReturns.length, 1);
  const error = Math.abs(innerReturns[0] - quadraturePeriod);
  assert.ok(error < previousError && error < 1.7*step);
  previousError = error;
  console.log('Smooth translating pair: step', step, 'return time', innerReturns[0]);
}

// The unique initial emission is s=-1/2 on x(s)=7/16+(s+1)^2/4.
// The leftward chord has length 1/2, transmitter speed 1/4 and Jacobian 5/4.
const curvedSource = xPath('b', '-1', [7/16, 0, 1/4, 0], '-1');
const constantPast = stationary('b', 7/16, '-1').history.segments[0];
constantPast.end = '-1';
curvedSource.history.segments.unshift(constantPast);
const curved = requestFor(smooth, [stationary('a', 0), curvedSource]);
curved.resources = { memoryBytes: 1073741824 };
curved.numerics = { ...curved.numerics, errorBoundChecking: 'strict',
  minimumStep: '.000001', rootTolerance: '1e-9', accelerationTolerance: '.01',
  positionTolerance: '.00001', velocityTolerance: '.0001', maxStepAttempts: 64 };
const strictCurved = execute('evolve', curved);
assert.equal(strictCurved.status, 'completed', JSON.stringify(strictCurved.halt ?? strictCurved));
const [curveLo, curveHi] = strictCurved.ledgers.ordinarySolutions
  .find(row => row.pathId === 'a').accelerationBound[0].map(Number);
const atRelease = .5 / (Math.pow(1.25, 1.5) * 1.25);
assert.ok(curveLo < atRelease && atRelease < curveHi && curveHi < 1);
const uncertain = structuredClone(curved);
uncertain.paths[1].history.segments[1].positionErrors[0] = '.00001';
const refused = execute('evolve', uncertain);
assert.equal(refused.code ?? refused.halt?.code, 'smooth_preparation_not_certified');

const strictLatitude=updateSurfaceExperiment(createSurfaceExperiment({errorBoundChecking:'strict',population:2,duration:lowStep,step:lowStep}), 'equation-variant', smoothSurface);
const latitudeResult=execute('evolve',validateSurfaceRequest(strictLatitude));
assert.equal(latitudeResult.status,'completed',JSON.stringify(latitudeResult.halt??latitudeResult));
assert.equal(latitudeResult.evidence.numericalAcceptance,'constrained_solution_enclosure');
assert.ok(latitudeResult.ledgers.surfaceSolutions.every(row=>row.certified));
// At release each of these antipodal moving latitude histories has one past
// partner. Solve the emission directly from its analytic circle, including the
// transmitter Jacobian. K=0.1 at radius 0.1 distinguishes the radial kernels.
const movingLatitude=createSurfaceExperiment({compositionId:smoothSurface,errorBoundChecking:'strict',
    population:2,duration:'0.0001',step:'0.0001',radius:'0.1',speed:'0.01',coupling:'0.1'});
const movingResult=execute('evolve',movingLatitude);
assert.equal(movingResult.status,'completed');
const sourcePhase=Number(movingLatitude.paths[1].history.phase);
const rayAt=age=>{
  const angle=sourcePhase-0.1*age;
  return {r:[0.1*(1-Math.cos(angle)),-0.1*Math.sin(angle),0],v:[-0.01*Math.sin(angle),0.01*Math.cos(angle),0]};
};
let earlier=0,later=.25;
for(let i=0;i<50;i++){
  const age=(earlier+later)/2;
  if(age<Math.hypot(...rayAt(age).r))earlier=age;else later=age;
}
const age=(earlier+later)/2,{r:chord,v:sourceV}=rayAt(age);
const jacobian=1-chord.reduce((sum,value,i)=>sum+value*sourceV[i],0)/age;
const expected=chord.map(value=>-.1*value/(Math.pow(age*age+.01,1.5)*jacobian));
const firstMoving=movingResult.surfaceDiagnostics.find(row=>row.pathId==='p0');
for(const [field,vector] of Object.entries({netInteraction:expected,tangentInteraction:[0,expected[1],0],
    support:[-0.001-expected[0],0,0]})){
  for(const [axis,val] of vector.entries()){
    const [lo,hi]=firstMoving[field][axis].map(Number);
    assert.ok(lo-1e-13<=val && val<=hi+1e-13,`${field}[${axis}]: ${val} outside [${lo},${hi}]`);
  }
}
const sphereRequest = updateSurfaceExperiment(createSurfaceExperiment({ errorBoundChecking: 'none' }),
    'equation-variant', smoothSurface);
assert.equal(sphereRequest.numerics.errorBoundChecking, 'none');
sphereRequest.model.geometry.radius = '1';
sphereRequest.model.coupling = '1';
sphereRequest.interval.end = sphereRequest.numerics.initialStep = sphereRequest.numerics.maximumStep = lowStep;
sphereRequest.paths = [stationary('a', 1), path('b', '1', [[0,0,0,0],[1,0,0,0],[0,0,0,0]])];
validateSurfaceRequest(sphereRequest);
const sphere = evolve(sphereRequest);
const witness = 1/(3*Math.sqrt(3));
const first = sphere.surfaceDiagnostics.find(row => row.pathId === 'a');
for (const [key, expected] of Object.entries({
  netInteraction: [witness,-witness,0], tangentInteraction: [0,-witness,0], support: [-witness,0,0],
})) {
  for (const endpoint of [0,1]) close(first[key].map(bounds=>Number(bounds[endpoint])), expected);
}
const sphereResume = execute('resume', sphereRequest, { checkpoint: sphere.checkpoint.data, endTime: '0.002' });
assert.equal(sphereResume.status, 'completed');
assert.equal(sphere.modelDigest, sphereResume.modelDigest);
validateSurfaceRecord({schema:'surface_playback_record/v1', request:sphereRequest, results:[sphere,sphereResume]});
const seedSurface = createSurfaceExperiment({compositionId:smoothSurface, population:2, duration:lowStep, step:lowStep});
for (const kind of ['oblate','ring-torus','parallel-rings']) {
  const {request} = editSurfaceInitialConditions(seedSurface, DEFAULT_SURFACE_INITIAL_CONDITIONS, 'shape', kind);
  const result = evolve(validateSurfaceRequest(request));
  assert.equal(result.resolvedModel.parameters.surfaceGeometry.kind, kind);
  assert.equal(result.surfaceDiagnostics.length, 2);
}
const strictSphere = structuredClone(sphereRequest);
strictSphere.numerics.errorBoundChecking = 'strict';
assert.throws(()=>validateSurfaceRequest(strictSphere), /latitude circles/);
assert.equal(execute('inspect', strictSphere).code,'surface_preparation_not_certified');
console.log('Smooth short-range coupling, self/crossing, translating equilibrium and projected sphere controls passed.');

const atOrigin = stationary('a', 0);
const cubicSource = xPath('b', '1', [3.4, 0.1, -0.6, 0.1], '-4');
const threeRoots = evolve(requestFor('radial-three-halves/v1', [atOrigin, cubicSource]));
close(acceleration(threeRoots, 'a'), [-5 - 10/2**1.5 - 5/3**1.5, 0, 0]);
// Equal endpoint signs with two simple roots, then a double root at -1.5.
const twoCrossings = xPath('b', '1', [4.75,-1.625,0.125,0], '-4');
close(acceleration(evolve(requestFor('radial-three-halves/v1', [atOrigin, twoCrossings])), 'a'),
      [-8 - 8/2**1.5, 0, 0]);
const tangent = xPath('b', '1', [4.78125,-1.625,0.125,0], '-4');
assert.equal(execute('evolve', requestFor(smooth, [atOrigin,tangent])).halt.code, 'display_singular_chart');
assert.equal(execute('evolve', requestFor('radial-three-halves/v1', [atOrigin, tangent])).halt.code,
             'display_singular_chart');
for (const start of [-3, -4]) {
  const affine = xPath('b', '1', [2 + 2*start, 2, 0, 0], String(start));
  affine.history.segments[0].end = '-1';
  affine.history.segments.push(xPath('b', '1', [0,2,0,0], '-1').history.segments[0]);
  const result = evolve(requestFor('radial-three-halves/v1', [atOrigin, affine]));
  close(acceleration(result, 'a'), [1/2**1.5 - 1/(3*(2/3)**1.5), 0, 0]);
}

for (const origin of [0, 1e12]) {
  const paths = [stationary('a', 2), xPath('b', '1', [-2,0.25,0,0], '-8')];
  for (const member of paths) {
    member.history.segments[0].start = String(origin - 8);
    member.history.segments[0].end = String(origin);
  }
  const request = requestFor('maxwell-e/v1', paths);
  request.interval = { start: String(origin), end: String(origin + 0.01) };
  request.numerics.initialStep = request.numerics.maximumStep = '0.01';
  request.numerics.rootTolerance = '1e-8';
  close(acceleration(evolve(request), 'a'), [(1 - 0.25**2)/4, 0, 0]);
}

for (const start of [-4, -5]) {
  const t = start + 2;
  const source = path('b', '1', [[t*t/64,t/32,1/64,0], [t*t/128,t/64,1/128,0], [0,0,0,0]], String(start));
  source.history.segments[0].end = '-2';
  source.history.segments.push(xPath('b', '1', [0,0,0,0], '-2').history.segments[0]);
  close(acceleration(evolve(requestFor('maxwell-e/v1', [stationary('a', 2), source])), 'a'), [0.25,0,0]);
}

const deepPair = structuredClone(pair);
for (const member of deepPair) member.history.segments[0].start = '-1e20';
close(acceleration(evolve(requestFor('triangular-reception-16-32/v1', deepPair)), 'a'),
      [-2/Math.hypot(2,1/32)**3,0,0]);
const deceleration = requestFor('maxwell-e/v1',
    [xPath('a','1',[0.2,0.8,0,0],'-2.25'), stationary('b',0,'-1')], '8');
deceleration.interval.end = '0.24';
deceleration.numerics.initialStep = deceleration.numerics.maximumStep = '0.12';
const slowed = evolve(deceleration);
assert.equal(slowed.acceptedStepCount, 2);
close(acceleration(slowed, 'a'), [-2,0,0]);
const boundaryPair = [stationary('a',20), stationary('b',0)];
close(acceleration(evolve(requestFor('darwin/v1', boundaryPair)), 'a'), [1/(20*19),0,0]);
boundaryPair[1].charge = '-1';
assert.equal(execute('evolve', requestFor('darwin/v1', boundaryPair)).halt.code, 'display_darwin_domain');
// Endpoints above 20 enclose an interior approach below the allowed range.
const grazing = requestFor('darwin/v1', [xPath('a','1',[20.00103,-0.001,0,0],'-1'), stationary('b',0)]);
grazing.interval.end = grazing.numerics.initialStep = grazing.numerics.maximumStep = '1';
assert.equal(execute('evolve', grazing).halt.code, 'display_darwin_domain');
console.log('Seven defect regressions passed, including all causal hits, clock translation, join sidedness, complete causal band and both Darwin boundary directions.');

// The independently authored Maxwell history instrument uses this transverse
// acceleration control with a source emission at -2, position and velocity
// zero there, and a receiver velocity of (0.2, 0.3).
const accelerated = [
  path('a', '1', [[0.4, 0.2, 0, 0], [-2.4, 0.3, 0, 0], [0, 0, 0, 0]]),
  path('b', '1', [[0, 0, 0, 0], [0.54, -0.18, 0.015, 0], [0, 0, 0, 0]]),
];
close(acceleration(evolve(requestFor('amplitude-gradient/v1', accelerated)), 'a'), [0.25, 0, 0]);
close(acceleration(evolve(requestFor('maxwell-e/v1', accelerated)), 'a'), [0.25, -0.015, 0]);
close(acceleration(evolve(requestFor('maxwell-e-m/v1', accelerated)), 'a'), [0.2455, -0.012, 0]);

// The frozen Darwin mirror circle has u² = 1/(2R+1/2). Its
// initial centripetal acceleration is u²/(R/2), with R=100.
const circularSpeed = 1 / Math.sqrt(200.5);
const darwinCircle = [
  path('a', '1', [[50, 0, 0, 0], [-circularSpeed, circularSpeed, 0, 0], [0, 0, 0, 0]], '-1'),
  path('b', '-1', [[-50, 0, 0, 0], [circularSpeed, -circularSpeed, 0, 0], [0, 0, 0, 0]], '-1'),
];
close(acceleration(evolve(requestFor('darwin/v1', darwinCircle)), 'a'),
  [-circularSpeed*circularSpeed/50, 0, 0]);

// For a source with longitudinal acceleration 0.02 at the root,
// zero delayed velocity and a receiver at rest, delayed Weber's
// implicit radial equation is (1+1/2) A = -(1-2*0.02)/4.
const weberAccelerated = [
  stationary('a', 2),
  path('b', '-1', [[0.36, -0.12, 0.01, 0], [0, 0, 0, 0], [0, 0, 0, 0]]),
];
close(acceleration(evolve(requestFor('weber-delayed/v1', weberAccelerated)), 'a'), [-0.16, 0, 0]);

// With a single affine, moving source the self contribution is nonzero.
// In age a, the gap is -(1-v)a, displacement is va, and the support
// ends at h/(1-v). A midpoint integral gives an independent control.
const v = 0.2, width = 1/16, core = 1/32, limit = width/(1-v), slices = 20000;
let expectedSelf = 0;
for (let i = 0; i < slices; i++) {
  const age = (i+0.5)*limit/slices;
  expectedSelf += (1-age/limit)/width * v*age/Math.hypot(v*age, core)**3 * limit/slices;
}
const moving = path('a', '1', [[0, v, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]);
close(acceleration(evolve(requestFor('triangular-reception-16-32/v1', [moving])), 'a'),
  [expectedSelf, 0, 0], 1e-6);
const short = path('a', '1', [[0, v, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], '-0.01');
assert.equal(execute('evolve', requestFor('triangular-reception-16-32/v1', [short])).halt.code,
  'display_insufficient_history_depth');

const lattice = createLatticeDisturbanceExperiment({
  compositionId: 'maxwell-e-m/v1', preparation: 'pulse', side: 2, spacing: 16,
  duration: '0.01', errorBoundChecking: 'none',
}, 'lattice-patch-research-qualification');
assert.equal(evolve(lattice).publishedExtensions.length, 8);
console.log('Moving Maxwell, Darwin, delayed Weber and finite-width controls, missing causal-band support, and the Lattice Lab pulse passed.');

const scratch = resolve('.tmp');
mkdirSync(scratch, { recursive: true });
const checkpointRoot = mkdtempSync(resolve(scratch, 'research-eom-wire-'));
const service = createEomV2Service({
  prepareBinary: () => resolve(binary),
  checkpointRoot,
  recordRoot: resolve(checkpointRoot, 'records'),
});
const server = createServer(async (request, response) => {
  if (!await service.serve(request, response)) response.writeHead(404).end();
});
try {
  await new Promise((ready, fail) => server.listen(0, '127.0.0.1', ready).once('error', fail));
  const endpoint = `http://127.0.0.1:${server.address().port}/api/eom/v2`;
  const client = createEomV2HttpClient({ endpoint });
  const choices = await client.modelOptions({ errorBoundChecking: 'none' });
  assert.equal(choices.filter(choice => controls.has(choice.id)).length, controls.size);
  const surfaces = await client.modelOptions({ constraint:'surface', errorBoundChecking:'none' });
  assert.ok(surfaces.some(choice=>choice.id===smoothSurface));
  const smoothLattice = createLatticeDisturbanceExperiment({
    compositionId:smooth, preparation:'pulse', side:2, spacing:16, duration:'0.01', errorBoundChecking:'none',
  }, 'lattice-patch-smooth');
  const smoothStream = await client.evolveStreamRecord(smoothLattice);
  assert.equal(smoothStream.status, 'completed');
  assert.equal(smoothStream.resolvedModel.compositionId, smooth);
  assert.equal(smoothStream.publishedExtensions.length, 8);
  const strictRecord=await client.evolveStreamRecord(strictLatitude);
  validateSurfaceRecord({schema:'surface_playback_record/v1',request:strictLatitude,results:[strictRecord]});
  for (const preparation of ['held', 'pulse']) {
    const strictLattice = createLatticeDisturbanceExperiment({
      compositionId: smooth, preparation, side: 2, spacing: 16,
      duration: '.01', errorBoundChecking: 'strict',
    }, 'lattice-patch-smooth-strict-' + preparation);
    const result = await client.evolveStreamRecord(strictLattice);
    assert.equal(result.status, 'completed', JSON.stringify(result.halt));
    const accepted = result.record.acceptedOrdinary;
    assert.equal(accepted.certifiedCount, accepted.certificateCount);
    assert.ok(accepted.certifiedCount >= 8);
  }
  let events = 0;
  const result = await client.evolveStreamRecord(lattice, { onPaths: () => { ++events; } });
  assert.equal(result.status, 'completed');
  assert.ok(result.checkpoint.durable);
  assert.ok(events > 0);
  await client.dispose();
} finally {
  await service.dispose();
  if (server.listening) await new Promise(done => server.close(done));
  rmSync(checkpointRoot, { recursive: true });
}
console.log('Browser transport discovered all unconstrained research profiles and streamed a Maxwell E+M lattice run.');
