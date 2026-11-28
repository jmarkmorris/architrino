# Two merging reception folds in a spatial quartet

A small transverse displacement changes how many emissions from one member of a freely released quartet reach another at the same time. In a reconstructed four-member flight, the EOM solver certifies an increase from one emission to three followed by a return to one, with the two changes separated by $1.23\times10^{-8}$ in time. A slightly larger displacement reduces that interval to about $3.20\times10^{-10}$. The EOM solver reports an unresolved transmitter factor at three neighboring ordinary receiving times in this second case. Independent exact rational root isolation on the identical histories establishes all three counts, including the two extra rays. These are finite reconstructed-history results. The existence of an exactly tuned multiple root on the actual freely evolved spatial trajectory remains inferred.

The selected scenario uses the universal smooth short-range response on sharp positive-age roots, with $K=c_f=\ell=1$. Free-path evolution comes from the [three-dimensional panel calculation](../../../../../scripts/collinear-research/smooth-spatial-formation.cpp). The [unperturbed and small-displacement quartet](stationary-four-spatial-prefix-2026-11-23.md) gives the separate formation theorem.

## The spatial release

The four members start at rest with signs $(+,-,-,+)$ and sites

$$
(0,0,0),\quad (2,0,0),\quad (2+\tfrac14\cos\eta,\tfrac14\sin\eta,0),\quad (4.25,-0.3\eta,0.7\eta).
$$

Member 2 receives the emissions from member 3 in question. For receiver time $t$, emission time $s<t$, and chord $r=X_2(t)-X_3(s)$, set

$$
G(t,s)=(t-s)^2-|r|^2,\qquad J=1-\widehat r\cdot X'_3(s).
$$

On this root $G_s=-2(t-s)J$. An ordinary fold also has $G_s=0$, $G_{ss}\ne0$ and $G_t\ne0$. The [geometric fit](../../../../../scripts/collinear-research/smooth-reception-quartet-cusp.py) uses $s$ as the independent coordinate and follows the approaching reception where $G_t>0$. Along that graph it maximizes $-J$ and, on the side with a positive maximum, finds its two zeros. A quadratic prescribed source with an exact triple root and known sides of the fold merger checks the instrument before the quartet.

Both integration steps $1/32768$ and $1/65536$ put the maximum above zero at $\eta=0.001404$ and below zero at $0.001405$. Every reported causal reception lies inside the retained sample. A longer integration through time $2.484375$ also covers the auxiliary crossing of longitudinal projections used to initialize the fit. It reproduces both signs and the two fold times at $0.001404$ within $5\times10^{-16}$. The longer-domain receipt is `cusp-longer-domain-65536.jsonl`. The finer source reconstruction has a cubic Hermite knot every $1/8192$ over the relevant emission and reception window. The receiving times sampled straddle both fitted folds when they exist.

| $\eta$ | Finer maximum of $-J$ | Fitted time between folds | EOM counts into member 2 from member 3 | Exact rational counts on the same inputs |
| --- | ---: | ---: | --- | --- |
| 0.001400 | $6.0413\times10^{-5}$ | $1.2313\times10^{-8}$ | 1, 3, 1 | 1, 3, 1 |
| 0.001404 | $5.3005\times10^{-6}$ | $3.2026\times10^{-10}$ | unresolved at each time | 1, 3, 1 |
| 0.001405 | $-8.4687\times10^{-6}$ | no folds in the measured window | 1, 1, 1 | 1, 1, 1 |
| 0.001410 | negative | no folds in the measured window | 1, 1, 1 | 1, 1, 1 |

At $\eta=0.001404$ the three receiving times are $2.4641309379592826$, $2.4641309382261625$ and $2.4641309384930423$ to the precision shown. At the middle time the ages are approximately $0.00742827449$, $0.00725776545$ and $0.00708996811$. The signed values $-J$ there are $-1.044\times10^{-5}$, $+5.300\times10^{-6}$ and $-1.077\times10^{-5}$. The rational calculation covers all sixteen directed rows at each of the twelve receiving times. It gives totals $16,18,16$ at each of the two smaller displacements and $16,16,16$ at each of the two larger displacements. All nine successful full EOM censuses agree.

Between the last measured two-fold history and the first measured zero-fold history, the geometric fit places the candidate at $t\simeq2.464131$, $s\simeq2.456873$, with $G_t\simeq0.0313$ and $G_{sss}\simeq-16.1$. A validated true-history enclosure of the displacement-dependent paths and their relevant derivatives would be needed to prove a cubic merger on this particular release family. Either a changed root census on these exact inputs, or a changed bracket on independently enclosed true paths, tests the corresponding claim.

## A prescribed cusp with an exact strength

A separate complete history has an analytically known cubic reception. Put $w=5/4$, $a=45/64$. Keep the receiver at $(-4/5,3/5,0)$ and prescribe the source at $(-ws-as^2/2,0,0)$ for $s\ge-1/2$, with its tangent affine past before $-1/2$. That past is subwake. At $(t,s)=(1,0)$ the age is one, $G_t=2$, and

$$
G(1,s)=-wa s^3-\tfrac14a^2s^4.
$$

The other algebraic root of this quartic lies outside the quadratic part. At the affine join $t-s>|r|$ and the absolute source speed on the older segment is less than one, excluding an older positive-age hit. For $t$ near one the local root obeys $s^3\sim2(t-1)/(wa)$. Since $|J|=|G_s|/[2(t-s)]$ on that root, the signed acceleration for opposite polarities along $(4/5,-3/5,0)$ has the asymptotic form

$$
a_{\parallel}(t)\sim C\,|t-1|^{-2/3},\qquad C=\frac{1}{6\sqrt2}\left(\frac{2}{wa}\right)^{1/3}=0.1550111361\ldots.
$$

The acceleration integral across a time window of radius $\delta$ is $O(\delta^{1/3})$. An ordinary pointwise acceleration value is undefined at the exact event. The cubic exponent follows from the smooth path geometry and $G_tG_{sss}\ne0$. It entails no added event impulse or response rule.

| Distance of receiving time from 1 | EOM ordinary directed result | Exact rational result |
| --- | --- | --- |
| $2^{-12},2^{-18},2^{-24}$ on either side | one simple root | one simple root |
| $2^{-30}$ on either side | transmitter sign unresolved | one simple root, $|J|$ between $2.17\times10^{-6}$ and $2.18\times10^{-6}$ |
| exact event | transmitter sign unresolved | one triple root at age one |

At $1\pm2^{-24}$ the EOM row multiplied by $|t-1|^{2/3}$ projects to about $0.15521$ on the earlier side and $0.15480$ on the later side. All five mathematically identical representations of the quadratic (one long segment, then divisions 2, 16, 128 and 1024 per unit time) give the same ordinary-versus-unresolved classification at the selected receiving times. At $1\pm2^{-30}$, reducing the EOM root tolerance from $5\times10^{-9}$ to $10^{-12}$ and $10^{-15}$ reaches the default 200,000-cell budget on the single-segment quadratic. At the true triple root the ordinary sharp-row refusal is appropriate. At the two neighboring simple roots the refusal is a false unresolved result. The solver fails closed throughout.

## Reproducible solver comparison

The [rational history reference](../../../../../scripts/eom/smooth-cusp-polynomial-reference.py) works directly on the exact decimal coefficients supplied to the EOM solver. At fixed receiving time an emitting cubic gives a rational polynomial of degree at most six in local emission time. The reference first excludes intervals whose rational polynomial enclosure has a strict sign. On the remaining segments it isolates the real algebraic roots, retains multiplicities and enforces positive age, assigning a join to its right-hand segment. It verifies that the affine subwake past is already within the wake radius at the earliest supplied emission time. The simplest controls are one stationary ray exactly on a join, self exclusion at time zero, and prescribed double and triple roots. Brackets for the signed transmitter factor come from the exact derivative over the isolated emission interval. No acceleration regularization enters the reference.

The retained Mac Studio reproducer is under `.local-data/smooth-reception-flight-2026-11-23/axial/cusp-repro/`. It contains the three exact represented quartet inputs as compressed files `mesh-65536-.001404-{0,1,2}.dat.gz`, the centered, earlier and later prescribed cubic inputs, and a SHA-256 manifest for the uncompressed bytes. The midpoint quartet input has digest `c9eeab92817797d7b3d36165bfb2083fbf51fa64caa42cb7e323c473bf89ac79`. From the repository root the following commands reproduce the exact census on either the retained inputs or a fresh quartet generation. Use the project's shared Python environment.

```sh
raw=.local-data/smooth-reception-flight-2026-11-23/axial
work=.tmp/quartet-cusp-reproduction
mkdir -p "$work"
for f in "$raw"/cusp-repro/*.dat.gz
do
  name=$(basename "$f" .gz)
  gzip -dc "$f" > "$work/$name"
done
py="${AAA_VENV:-../.venv}/bin/python"
"$py" scripts/eom/smooth-cusp-polynomial-reference.py --controls
"$py" scripts/eom/smooth-cusp-polynomial-reference.py --all-pairs \
  --files "$work"/mesh-*.dat --out "$work/quartet-rational.jsonl"
"$py" scripts/eom/smooth-cusp-polynomial-reference.py \
  --files "$work"/cubic-*.dat --out "$work/prescribed-rational.jsonl"
```

The [EOM research wrapper](../../../../../scripts/eom/smooth-reception-exact-pair-flight.cpp) links the existing EOM library and evaluates the selected response only after its root service certifies completeness. Its own `--controls` checks stationary and two-root affine rays. With its executable denoted by `$pair`, the command `"$pair" --ensemble-trace "$work/mesh-65536-.001404-1.dat" 5e-9 +--+ 3` reproduces the ordinary refusal on the target row. The [production root service](../../../../../src/eom/src/ExactPairBatch.cpp) emits `caustic_route_required` with `numeric_transmitter_factor_sign_uncertified` when the transmitter enclosure straddles zero on an unresolved cell at the requested width. A proposed investigation of an exact-polynomial fallback is recorded in the [EOM work queue](../../../app-solver/work-queue.md#exact-cubic-histories-near-coalescing-roots). Its general cost and applicability to histories with interpolation-error bounds are open.

The [geometric instrument](../../../../../scripts/collinear-research/smooth-reception-quartet-cusp.py) regenerates the quartet samples using `--prepare --panel "$panel" --folder "$work" --mesh 65536 --etas .001400 .001404 .001405 .001410`, where `$panel` is the spatial instrument compiled with `clang++ -std=c++17 -O3 -ffp-contract=off`. A fresh build of the current source reproduced the entire finer $\eta=0.001404$ trace and all three retained solver inputs byte for byte. The receipt is `cusp-repro/current-rebuild.json`. Run each instrument's `--controls` first. Then use the same mesh, displacement list and folder with `--fitted-eom "$pair" --scratch "$work/census" --out "$work/fitted.jsonl"` in place of the preparation options. The prescribed test runs with `--cusp-eom "$pair" --scratch "$work/prescribed" --out "$work/prescribed.json"`. Retained results include `quartet-cusp-refine-{32768,65536}.jsonl`, `eom-cusp-fitted-65536.jsonl`, `cusp-fitted-rational-all.jsonl`, `eom-exact-cubic-cusp.json` and `cusp-prescribed-rational-roots.jsonl` in the raw directory.

## An isolated centered-residual experiment

The squared polynomial supplied the independent answer. A smaller experimental change also recovers the five ordinary inputs that the EOM solver declined. For its signed residual $H(s)=|X_i(t)-X_j(s)|-c_f(t-s)$ the production service already encloses $H'(s)=c_f-\widehat r\cdot X'_j(s)$. Consider an emitting-time interval $I$ with midpoint $m$, where $H'(I)$ contains zero. The mean-value theorem gives the additional enclosure

$$
H(I)\subset H(m)+H'(I)(I-m).
$$

A narrowly varying residual can keep a strict sign on an interval containing a stationary point. The displayed test discards a cell only if its right side excludes zero. It does not divide by the derivative. A genuine root in the cell prevents this exclusion, including a multiple root. The [isolated comparison build](../../../../../scripts/eom/smooth-cusp-centered-comparison.py) inserts this one additional test immediately before the existing MPFR subdivision or caustic disposition. Its admission is limited to distinct paths, positive enclosed separation and exact position and velocity errors of zero on both segments. The script compiles a scratch source copy against the ordinary EOM library. Production sources retain the existing behavior.

The [independent differential audit](../../../../../scripts/eom/smooth-cusp-centered-audit.py) uses exact polynomial brackets and 160-bit Arb acceleration components. It checks positive ages, complete counts and containment of every acceleration component for each successful complete census. Its known controls include an analytically signed stationary response and deliberate incorrect count, bracket and acceleration outputs. A prescribed superwake affine emitter with a quadratic launch adds a true positive-age double root and two ordinary times on its sides to the prescribed cubic-cusp controls. For this case the source rests at $x=3w/4$ before $s=-1$, follows $x=3w/4-w(s+1)^2$ to $s=-1/2$, then follows $x=-ws$. At the same receiver and $(t,s)=(1,0)$ its residual has $G_{ss}=2(1-w^2)=-9/8$. An older ordinary ray persists through the double-root reception. All 24 inputs were run three times per build in shuffled order. There are twelve quartet inputs and twelve two-member inputs, including the exact double and triple tangencies.

| Input group | Ordinary EOM service | Isolated centered test | Median wall seconds, ordinary / centered | Median child CPU seconds, ordinary / centered |
| --- | --- | --- | ---: | ---: |
| Three quartet times at $\eta=0.001404$ | all three unresolved | all three certified | 0.7000 / 0.1075 | 0.6823 / 0.1042 |
| Nine other quartet times | all nine certified | all nine certified | 0.0957 / 0.0963 | 0.0933 / 0.0933 |
| Two cubic-cusp neighbors at $1\pm2^{-30}$ | both unresolved | both certified | 1.0557 / 0.0261 | 1.0378 / 0.0244 |
| Exact double root | caustic route | caustic route | 0.0227 / 0.0186 | 0.0064 / 0.0055 |
| Exact triple root | caustic route | caustic route | 1.0707 / 0.1413 | 1.0494 / 0.1259 |

Both builds agree with the exact algebraic references on every accepted row. The centered build certifies all 22 ordinary inputs, preserves the two genuine singular dispositions, and passes all 192 quartet row comparisons. The production build certifies 17 of the 22 ordinary inputs. The two existing repository fixture programs were separately linked against the ordinary and research libraries. Their full 20-case acceleration packet is byte-identical. In the root fixture packet, recursive JSON comparison finds differences only in the visited, reevaluated and excluded cell counters for the difficult-close-roots, automatic-MPFR and memory-boundary cases. The measured timings and containment checks apply to the stated exact-history cases. A near-tangent solver fallback for generated histories with uncertainty remains open.

A further exact-history calculation measures where the centered exclusion itself stops certifying ordinary rows. At requested emission-time width $5\times10^{-9}$ it certifies both sides of the prescribed cusp at $|t-1|=2^{-36},2^{-42}$ and reports unresolved geometry at $2^{-48},2^{-54},2^{-60}$. At width $10^{-12}$ it certifies each of these ten ordinary receiving times, including the age and all signed acceleration components, and retains the true triple-root caustic. Production reaches the 200,000-cell budget on all eleven inputs at $10^{-12}$. The receipts are `cusp-centered-limits-{5e-9,1e-12}.jsonl`. The geometric instrument regenerates these histories with `--prescribed-files --powers 36 42 48 54 60`.

The [comparison build script](../../../../../scripts/eom/smooth-cusp-centered-comparison.py) accepts `--archive` pointing to the rebuilt EOM static library and `--scratch` pointing to an empty work directory. It also runs the known stationary and two-root affine controls. The geometrical instrument's `--fold-files --scratch "$work/affine-fold"` generates the independent exact fold fixture. Run the rational reference with `--all-pairs` on each fixture or quartet input set and give those JSONL records to the audit's `--truth` option. The audit also takes `--baseline`, `--centered`, `--files`, `--repeats` and `--out`. The Mac Studio timing and disposition receipt is `cusp-eom-centered-audit.jsonl`. The corresponding baseline and research fixture outputs are `cusp-{baseline,centered}-eom_native_{fixture,acceleration_fixture}_cli.json`. General throughput for other histories and production integration remain unevaluated.
