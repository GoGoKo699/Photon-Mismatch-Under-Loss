# From a missing photon to a receiver limit

A count pattern can certify a mismatch if identical photons could never have produced it. A lost photon makes that condition harder to satisfy. An apparent violation of an interference rule may have come from an ordinary full record with one count erased.

## Proof route

1. [The experiment](model.md) defines one hidden label, loss and the two hypotheses. The pair calculation gives a lower bound. Revealing the survivors before mixing gives an instructive upper benchmark.
2. [The passive-network bound](bound.md) removes a possible tag count. All remaining amplitudes must lie in a kernel. Its dimension, its weighting by the tag and a biased walk give the sharp low-transmission answer.
3. [The crossover and equality](crossover.md) identify two counts that every successful subrecord of a given full record must keep. This proves monotonicity after dividing by squared transmission. Returning to the kernel conditions shows why a four-input row tied in the calculation cannot realize equality.
4. [Fourier networks](fourier.md) provide the high-transmission competitor. The support of a circulant determinant determines whether incomplete counts can help. The six-port example can be reproduced with [integer arithmetic](../verification/README.md).
5. [Stability](stability.md) replaces a kernel by a small-singular-value subspace. It addresses the possibility of choosing a larger interferometer each time the permitted false-alarm probability decreases.

## From one tag to correlated defects

The [six-photon sector analysis](sectors.md) uses the same impossible records and lets the internal state vary before random wiring. The ratio per unit of nonsymmetric weight tests more than the single-tag direction. The 90% six-port minimum occurs in a sector with two boxes below the first row. This calculation supplies the local input to the [many-block comparison](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/604f2e05fab6fa8425baa51b2a23c8a8ce13caee/science/random-blocks.md).

## What the bounds leave open

At fixed transmission $`p`$, write $`b(p)`$ for the supremum of zero-false-alarm power over finite even batches. A block of any size can be repeated twice to give an even batch. The results imply

```math
\max\{p^2/2,\,2p^3/3,\,D_6(p)\}
\le b(p)\le\max\{p^2/2,\,2p-1\}.
```

At $`p=0.9`$ this places $`b(p)`$ between $`0.5194125`$ and $`0.8`$. The upper calculation optimizes a different cancellation space at each output. A physical detector must use a single network and one decision for a count pattern regardless of which output contained the tag. Compatibility of these decisions is the unresolved issue.

The bounds assume the spatial modes can be synchronized and mixed as specified. Nonuniform losses, flagged erasures, multiple defects, auxiliary photons, and adaptive optical circuits can change the experiment. The vanishing-error theorem concerns the probability of a false decision under the stated null. It does not model arbitrary detector faults.

[Research context](../references/README.md) · [Learning route](../learning/MILESTONES.md) · [Overview](../README.md)
