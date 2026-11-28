# Do close triples in the periodic population persist on their own?

Two triples of fixed identities contract inside the simulated population and expand after their closest approach. Removing every other source from the first triple produces separations tens of times its initial diameter. The second triple roughly doubles its diameter within one wake-time unit of removal. Both exhibit substantial internal interactions, and both receive substantial differential acceleration from the surrounding population. The actual population histories extend only slightly past these encounters. Their subsequent fate in that population remains open.

## What the comparison changes

The scenario uses the proposed `smooth-short-range/v1` equation at $c_f=K=\ell=1$, a cubic periodic cell of side $20.1587367983$, and its zero-spatial-mean field. The randomized velocities come from a prescribed coast of duration $0.75$ after a stationary remote past. The two 1,025-member samples below have one excess positive member. The 1,024-member sibling of seed 203 shares its first 1,024 launch sites and velocities with the odd sample in the same cell. Identities below are zero-based.

At a selected time, the [intervention instrument](../../../../../scripts/lattice-research/smooth-cube-subsystem-replay.cpp) retains each selected member's stationary source position, complete coast, and reconstructed trajectory up to that time. Between recorded positions and velocities it uses cubic Hermite interpolation and bounds the speed on each retained span. It then evolves these members under their own delayed field. The periodic intervention retains their images and the original side length. The open intervention picks consistent lifts near the cluster at the cut and evolves the finite set in Euclidean space. Each removes the entire source history of every excluded member, including emissions still in flight. A further intervention evolves one chosen unlike pair and one singleton independently. These counterfactuals measure autonomy at the selected state. Removing an externally important member can change even a genuinely collective assembly.

Let $P a_i=a_i-\sum_j a_j/m$ for a selected group of $m$ members. We measure the instantaneous effect of removing the environment by $\|P(a_{\rm retained}-a_{\rm population})\|/\|P a_{\rm population}\|$, using all $3m$ components. For a partition into a pair and a singleton, the denominator is instead $\|P a_{\rm retained}\|$, and the numerator compares that partition with the retained triple. The norm ratios can exceed one when contributions partially cancel. The table reports Euclidean distances in open space and minimum-image distances inside the cell. The radius of gyration of a locally lifted triple obeys $R_g^2=(d_{12}^2+d_{13}^2+d_{23}^2)/9$.

## Seed 203: an exchange of nearest partners

The measured triple consists of $135^-,263^-,278^+$. In the refined complete population its launch diameter was $2.1340$. The positive member came within $0.0960$ of 263 at $t=3.5$. The radius of gyration reached a sampled minimum of $0.4568$ at $3.8125$. By $4.875$, the positive member was closer to 135 ($0.6463$) than to 263 ($0.9591$). The ambient computation reached $5.015625$ before its population speed guard.

| History and time | $d_{135,263}$ | $d_{135,278}$ | $d_{263,278}$ |
|---|---:|---:|---:|
| Population at excision, $3.75$ | 0.9411 | 0.9740 | 0.2264 |
| Population at $4.875$ | 1.2210 | 0.6463 | 0.9591 |
| Retained triple in the same periodic cell, $12$ | 8.8053 | 3.9889 | 4.9417 |
| Retained triple in open space, $64$ | 63.9422 | 43.8256 | 23.0813 |
| Retained triple in open space, $256$ | 252.8246 | 223.4125 | 29.6287 |

Removing the environment in the periodic cell changed **51.0%** of the instantaneous differential acceleration. At $3.75$, keeping only the closer unlike pair (263,278) and the singleton removed **91.3%** of the retained triple's differential acceleration. Choosing the other unlike pair (135,278) removed **95.4%**. The mutual influence of all three is measurable during the encounter. Across the short window shared with the original population, the RMS difference across the three gaps was $0.067$ for the periodic retained triple and $0.110$ for the closer-pair partition. The corresponding open triple on the neutral sibling reached gaps $46.9706,20.0899,47.0574$ at $64$, with a $51.8\%$ instantaneous environmental contribution at its cut.

These measurements rule out persistent compactness at the observed scale for these isolated releases. The open triple's smaller unlike separation decreased between $128$ and $256$ while member 135 continued to separate. The open run stopped at the $0.975$ speed guard near $256.94$. The evidence does not establish permanent three-way escape or the eventual fate of the remaining unlike pair.

## Seed 216: a second transient with shorter follow-up

Members $485^-,612^+,613^-$ had launch diameter $2.4601$. At $3.875$, the time of minimum sampled radius of gyration ($0.3094$), their three gaps were $0.5265,0.5375,0.5437$, respectively ordered as 485–612, 485–613, 612–613. In the actual population they reached $1.2470,0.7366,0.5897$ at $5.0625$. The refined population run ended at $5.09375$.

After excision at the minimum, the open triple reached gaps $1.3223,0.5455,0.7986$ by $4.859375$. Its periodic counterpart reached $1.3211,0.5455,0.7975$ at the same time. At excision the environment changed **45.1%** of the periodic triple's differential acceleration and **45.3%** of the open triple's. The two unlike-pair choices changed the open triple's differential acceleration by **113.0%** and **90.1%**. The retained triple expanded as a three-body encounter. Its speed guard curtailed the follow-up within one time unit, before any later recurrence or sustained dispersal could be established.

## Other candidates and controls

- Three dense 256-member samples supplied shorter geometric candidates at $t=0.625$. In the original cell the retained diameter changed from $0.0686$ to $0.4063$ by $4$ for seed 205 and from $0.0739$ to $0.1707$ for seed 208. Removing the environment changed the differential acceleration by $86.8\%$ and $90.1\%$. In open space seed 205 reached gaps $5.79,6.18,0.49$ by $24.30$, leaving one compact unlike pair relative to the departing third on that interval. For seed 206 all three members had the same polarity, and its retained periodic diameter grew from $0.0779$ to $0.2715$ by $4$.
- In the earlier four-member periodic seed 707, the entire four-member replay from $8$ to $14$ reproduced the six ambient pair gaps with an RMS difference of $1.1\times10^{-7}$ or less. Independently evolving the two reciprocal unlike pairs (0,3) and (1,2) gave an RMS discrepancy of $0.228$ and changed $43.5\%$ of the instantaneous differential acceleration. The within-family replay checks history reconstruction. The partition measures substantial coupling between the two pairs in this window.
- Before the target runs the executable returned the closed-form signed acceleration $1/(2\sqrt2)$ for two stationary unlike members at unit separation, exact ballistic drift for an isolated single member to $10^{-13}$, and equilibrium for two periodically antipodal unlike members to $10^{-12}$ in velocity. The analysis wrapper passed exact wrapped/unwrapped gap and translation-invariance controls. The larger-cell static-grid branch subsequently passed a separate antipodal two-member equilibrium through $t=1$ with zero reported gap error.
- For seed 203 the open coarse source and intervention ($h_{\rm population}=1/32$, $h_{\rm intervention}=1/128$) gave $t=64$ gaps $63.8354,43.7588,23.0475$. The refined source and intervention ($1/64$, $1/256$) gave the table above. With the refined population, changing the periodic replay from $(h,k_{\max})=(1/256,16)$ to $(1/512,22)$ shifted all three $t=12$ gaps by less than $2.4\times10^{-5}$. Holding the same static-grid spacing while varying the spectral cutoff checks this particular refinement. The intervention reuses the ambient solver's causal-root primitives. Agreement between the two computations is a numerical consistency check, with the independent analytical controls stated above.

## Reproduction and falsification

The [replay source](../../../../../scripts/lattice-research/smooth-cube-subsystem-replay.cpp) and [partition and measurement driver](../../../../../scripts/lattice-research/smooth-cube-partition-check.py) run against the [population experiment](../../../../../scripts/lattice-research/smooth-periodic-cube-dilute.py). From the checkout root build with `clang++ -std=c++20 -O2 -I/opt/homebrew/include scripts/lattice-research/smooth-cube-subsystem-replay.cpp -o .tmp/smooth-six-hour/partition/replay-grid`, then run the executable with `--controls` and the Python driver with `--known`. The retained local data live under `.local-data/smooth-six-hour/periodic-cube-many/`. The `dilute/` directory contains the population trajectories and their guard status. The `partition/` directory contains every counterfactual trajectory and summary, including `refine-1025-203-long.json`, `refine-1025-203-p.json`, `check-1025-203-alt.json`, `check-1024-203-neutral.json`, `check-1025-216-pa.json`, `check-1025-216-pb.json`, `d205.json`, `d206.json`, `d208.json` and `seeds707.json`. Use a fresh output label for a rerun.

For example, with `RAW=.local-data/smooth-six-hour/periodic-cube-many`, the following bounded reproduction compares the alternative unlike pair against the complete retained triple.

```sh
"${AAA_VENV:-../.venv}/bin/python" scripts/lattice-research/smooth-cube-partition-check.py \
  --binary .tmp/smooth-six-hour/partition/replay-grid \
  --trajectory "$RAW/dilute/stratified-a2-N1025-s203-fine.csv" \
  --L 20.158736798317967 --coast .75 --h .001953125 --cut 3.75 --end 12 \
  --sample .015625 --K 22 --ids 135 263 278 --blocks 135,278 263 \
  --geometry periodic --workers 1 --out "$RAW/partition" --label repeat-alternate
```

A refined retained trajectory that keeps all three gaps near unity throughout the horizons tabulated above would overturn the measured loss of compactness. An earlier or later population state could support a bound triple, as could a different selected group. Demonstrating such an outcome calls for several internal returns under continued observation, stable membership and a dynamical test of the role of the surrounding population.
