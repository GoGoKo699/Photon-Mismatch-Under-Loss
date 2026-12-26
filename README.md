# Photon Mismatch Under Loss

**When should you compare photons two at a time?** Send one photon into each input port. Either all their wave packets match or one randomly placed photon is in an orthogonal mode. The detectors can count photons but cannot read their wave packets or identify which inputs were lost.

For an even batch, independent transmission $`p\le 2-\sqrt2\approx58.58\%`$ and zero false alarms, **balanced beam splitters in disjoint pairs are optimal** among all fixed passive networks with vacuum auxiliaries. Their probability of detecting the mismatch per launched batch is

```math
\beta_{\mathrm{opt}}(p)=p^2/2 .
```

Only the tagged pair has to reach the detectors intact. If it does, the photons leave by different outputs half the time. Matching photons never give that coincidence. At 50% transmission the test succeeds once in eight trials, whether the batch contains two photons or two thousand.

## What changes with transmission?

| Experiment | Detection probability | Scope |
| --- | ---: | --- |
| Independent pairs | $`p^2/2`$ | Even batch, one layer, threshold detectors |
| Groups of three | $`2p^3/3`$ | Beats pairs above 75% for batches divisible by six |
| One lossless Fourier network | $`1-1/n`$ | Optimal at unit transmission |
| Any fixed passive network | $`\le\max\{p^2/2,2p-1\}`$ | Upper bound with full photon counts |

**There is one crossover.** If a design beats pairs, it stays ahead at higher transmission. Allowing any finite even batch, the last transmission at which pairs are optimal lies between $`2-\sqrt2`$ and $`3/4`$. Its exact value remains open.

Two further results explain the role of loss.

- [Allowing rare false alarms](science/stability.md) preserves the low-transmission optimum in the limit, even for growing networks. At or below 50% transmission, detection probability tends to zero if the largest normalized input intensity in any output row tends to zero.
- [Fourier multiports](science/fourier.md) gain information from incomplete counts exactly when their size is not a prime power and transmission is strictly between zero and one. With six ports at 90% transmission, these counts lift detection from 44.28675% to 51.94125%.

## Does one mismatched photon predict the worst case?

At six inputs it misses the hardest defect. Allow an arbitrary joint internal state fixed before a uniform shuffle. Measure the fraction of its weight outside the symmetric subspace that a conclusive flag detects. At 90% transmission the [complete six-port calculation](science/sectors.md) guarantees **0.562788** per unit of that weight. Three random balanced pairs guarantee **0.486**. Keeping only complete records would lose this advantage.

The [correlated-block theorem in Photon Indistinguishability Certification](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/604f2e05fab6fa8425baa51b2a23c8a8ce13caee/science/random-blocks.md) uses this spectrum to show that one orthogonal photon *does* attain the worst ratio when two or more six-ports are randomly wired together. For every multiple of six with at least twelve inputs the ratio is $`0.5194125 n/(n-1)`$. Here the tag's symmetric weight is $`1/n`$. This comparison between designs leaves the single-tag optimization over all passive networks open at high transmission.

## Read or reproduce

Start with the [scientific guide](science/README.md) or go directly to the [model](science/model.md), [universal bound](science/bound.md) and [crossover proof](science/crossover.md). The [related work](references/README.md) separates the lossless benchmark, Fourier suppression theorems and earlier phase-sensing results from this optimization.

For a first encounter, use the [worked example](learning/ANCHOR.md), [30 milestones](learning/MILESTONES.md) or [reading guide](llms.txt).

Run the [exact finite checks](verification/README.md) from the repository root with Python 3.10 or newer.

```bash
python3 verification/verify.py
python3 verification/sectors.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
