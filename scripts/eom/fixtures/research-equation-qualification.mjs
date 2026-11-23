// Manual qualification for the ordinary exploratory v2 profiles.
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { createServer } from 'node:http';
import { resolve } from 'node:path';
import { createEomV2Service } from '../../dev/EomV2Service.mjs';
import { createEomV2HttpClient } from '../../../src/apps/shared/EomV2HttpClient.js';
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
  assert.deepEqual(errorBoundChecking, ['none']);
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
  assert.equal(strict.code, 'unsupported_model_combination');
}
console.log('All eleven stationary closed-form controls, v8 split resumes and Strict refusals passed.');

// Root weights below are 1/(|D| R^(3/2)), with direction fixed by each hit.
const xPath = (id, charge, row, start) => path(id, charge, [row, [0,0,0,0], [0,0,0,0]], start);
const atOrigin = stationary('a', 0);
const cubicSource = xPath('b', '1', [3.4, 0.1, -0.6, 0.1], '-4');
const threeRoots = evolve(requestFor('radial-three-halves/v1', [atOrigin, cubicSource]));
close(acceleration(threeRoots, 'a'), [-5 - 10/2**1.5 - 5/3**1.5, 0, 0]);
// Equal endpoint signs with two simple roots, then a double root at -1.5.
const twoCrossings = xPath('b', '1', [4.75,-1.625,0.125,0], '-4');
close(acceleration(evolve(requestFor('radial-three-halves/v1', [atOrigin, twoCrossings])), 'a'),
      [-8 - 8/2**1.5, 0, 0]);
const tangent = xPath('b', '1', [4.78125,-1.625,0.125,0], '-4');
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
console.log('Browser transport discovered all eleven profiles and streamed a Maxwell E+M lattice run.');
