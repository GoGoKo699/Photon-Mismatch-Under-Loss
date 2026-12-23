# One different photon, no loss record

Imagine a source intended to emit the same wave packet on every use. A detector can count photons at each spatial output, but cannot read the wave packet. In a lossless experiment a large Fourier interferometer can flag a single orthogonal packet almost every time. How much of that advantage survives when the input positions of missing photons are unknown?

## Experiment

Place one photon in each of $`n\ge2`$ input ports. Under $`H_0`$ all have internal state $`|a\rangle`$. Under $`H_1`$ choose one input uniformly and replace its state with $`|b\rangle`$, where $`\langle a|b\rangle=0`$. The choice is a classical mixture. We call this photon the tag. All probabilities below include the choice of site.

A fixed lossless passive interferometer acts on the spatial modes in the same way for every internal state. Extra inputs may contain vacuum. The occupied columns form an isometry $`U`$ with $`U^\dagger U=I_n`$. For instance, a photon with label $`a`$ at input $`j`$ maps to a superposition of output photons with amplitudes $`U_{rj}`$ and unchanged label. There is no feedforward, additional light or measurement of the loss environment.

Every photon survives independently with probability $`p=\eta`$. We count the photons in each spatial output without resolving the labels. The record is an occupation vector $`y`$ of total size $`k=|y|`$. A decision $`0\le g(y)\le1`$ is the probability of flagging a mismatch. Write

```math
\alpha=\mathbb E_0 g(Y),\qquad
\beta=\mathbb E_1 g(Y).
```

Our first question maximizes $`\beta`$ subject to $`\alpha=0`$. For a fixed network, flag every **dark** record, one with $`P_0(y)=0`$. No event with positive null probability can be used. The [stability theorem](stability.md) considers small positive $`\alpha`$. Independent random choices of networks announced to the reader of the counts are also harmless by averaging, with high-error choices discarded by Markov's inequality in the limiting theorem.

### Two views of loss

Uniform loss is equivalent to a splitter coupling each mode to a vacuum port with amplitudes $`\sqrt p`$ and $`\sqrt{1-p}`$. Mixing the lost modes by the same interferometer leaves their trace unchanged. Thus loss can be put before or after the network. Write $`q=1-p`$.

| Position of loss | What to average | What it reveals |
| --- | --- | --- |
| Before mixing | Each specific surviving input set of size $`k`$ has weight $`p^k q^{n-k}`$. | A dark record must vanish on **every** possible survivor set. |
| After mixing | Each output bin is independently thinned. | A partial record is dark exactly when it has no bright full completion. |

Both support statements assume $`0\lt p\lt1`$. At unit transmission only full records occur, and at zero transmission only vacuum occurs. No successful run is divided by a coincidence probability.

## The pair test

For even $`n`$, route disjoint pairs through balanced beam splitters. Flag if any splitter has clicks in both outputs. A pair of identical photons cannot split because the direct and exchanged amplitudes have opposite signs. The tagged pair splits with probability one half because the two label assignments are orthogonal. Both photons from that pair must survive. The other pairs need no particular record. Thus

```math
\alpha=0,\qquad \beta_{\mathrm{pair}}=p^2/2.
```

One layer of $`n/2`$ splitters and $`n`$ threshold detectors suffices. The upper bound grants every competitor photon-number resolution. At $`p=1/2`$ the tagged pair survives one time in four, giving a flag one time in eight. An odd batch can leave one input untested and attain $`(n-1)p^2/(2n)`$. We do not assert odd-size optimality.

## Why the loss record matters

Suppose a monitor could instead identify the surviving input ports **before** mixing. Conditional on $`k\ge1`$ survivors, the tag is present with probability $`k/n`$. Conditional on presence it is uniform on those ports. The [lossless symmetry bound and Fourier test](fourier.md) give exactly $`1-1/k`$ conditional success. Averaging gives

```math
\beta_{\mathrm{flagged}}
=\frac{\mathbb E[(K-1)_+]}{n}
=p-\frac{1-q^n}{n},
\qquad K\sim\mathrm{Bin}(n,p).
```

This approaches $`p`$ at fixed transmission. It is also an upper bound if the monitor is absent. A passive network fixed before the losses cannot select a new Fourier transform for the actual survivors. Merely knowing their number after detection does not supply that ability.

## What the single tag measures

With one uniformly chosen input in a pure state overlapping $`a`$ by amplitude $`c`$, the output law is the mixture of $`P_0`$ and $`P_1`$ with weights $`|c|^2`$ and $`1-|c|^2`$. Cross terms vanish after tracing the labels, including those in the lost light. A dark flag probability therefore scales by $`1-|c|^2`$.

For independent source impurities of probability $`u`$ per input, each in a state supported orthogonally to $`a`$, let $`F(u)`$ be the probability of a zero-false-alarm flag. The one-error term in the mixture gives

```math
F(u)=nu(1-u)^{n-1}\beta+O(n^2u^2),
\qquad F'(0)/n=\beta.
```

The remainder is bounded by the probability of at least two errors, at most $`\binom n2u^2`$. Thus the same optimum governs an initial slope per prepared photon. The derivative is taken at fixed apparatus and batch size. Several mismatches at finite density pose a different optimization.

[Continue to the universal bound](bound.md) · [Scientific guide](README.md)
