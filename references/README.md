# What changes when the lost inputs are unknown?

The [problem](../science/model.md) is a single-trial test for one uniformly placed orthogonal defect. Its figure of merit is an unconditional probability. Three distinctions matter when comparing related results.

## The lossless benchmark

[Stanisic and Turner](https://arxiv.org/abs/1806.01236) formulate unambiguous discrimination of photon distinguishability and give the symmetric-sector obstruction. They exclude loss. [Sanz et al.](https://arxiv.org/abs/2601.10289), Appendix B.3, establish the Fourier benchmark for one-bad-photon partition inputs. [Len](https://arxiv.org/abs/2109.07430), Eqs. (43)–(47), investigates the related near-pure limit in a Bell multiport. [Robbio et al.](https://arxiv.org/abs/2609.37620) develop Fourier and randomized fidelity certification with ideal counting. We use the lossless one-tag probability as a starting point.

Conditioning on the full surviving input set would allow a different interferometer for every set. In this experiment all possible sets of a given size must share the same decision. The resulting [row kernel and weighted trace](../science/bound.md) bound all passive isometries, and the [stability argument](../science/stability.md) handles decisions with vanishing false alarms uniformly over apparatus size.

## Fourier support and missing counts

[Thomas](https://arxiv.org/abs/math/0301048) proves the prime-power circulant support result. [Colarte et al.](https://arxiv.org/abs/1806.05905) prove the converse. [Saied et al.](https://arxiv.org/abs/2404.14217v4), Theorem III.11, translate the full support criterion to Fourier photon counts. These are imported inputs to the [Fourier proof](../science/fourier.md).

[Modak, Triggiani and Lupo](https://arxiv.org/abs/2608.02977), Appendix B, use a bright completion to rule out informative partial counts at prime-power sizes in a distributed phase experiment. They also report a departure at six photons. The final section of our Fourier proof identifies the local phase information for one encoded photon and equal transmission with the tag statistic. The converse here constructs an informative one-loss record at **every** non-prime-power size. The step from a forbidden full pattern to a partial one that can actually be produced by a single tag is essential. The six-port orbit table resolves the gain by number of survivors.

## Different tasks under loss

[Van den Hoven et al.](https://arxiv.org/abs/2512.04903v2) compare multiphoton devices with pairwise measurements using a Fisher matrix for several unknown overlaps. [Shchesnovich](https://arxiv.org/abs/2610.25471v2) extracts indistinguishability from marginal bunching statistics even with loss. A change in the frequency of an already possible record can inform these procedures. Such a record cannot by itself raise a conclusive alarm here.

[Photon Distillation Yield Limits](https://github.com/GoGoKo699/Photon-Distillation-Yield-Limits/blob/fe017c578b3f9451195a5acf9d18090539e9a2ae/science/THEOREM.md) separates one-error amplitudes to optimize a designated surviving photon. Our receiver measures all outputs. [Photonic Cycle Phase Cost](https://github.com/GoGoKo699/Photonic-Cycle-Phase-Cost/blob/c7acf68ee5ca7040dae024cbd5bb9898a6395233/science/model.md) has identical loss sectors for its two phase hypotheses because every proper subset breaks the cycle. In the mismatch problem a proper subset can itself carry a certificate.

[Bibliography](sources.bib) · [Optics tutorial](../learning/ANCHOR.md) · [Scientific guide](../science/README.md)

## Correlated inputs and random wiring

[Photon Indistinguishability Certification](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/604f2e05fab6fa8425baa51b2a23c8a8ce13caee/science/random-blocks.md) supplies the symmetric-weight criterion and the proof for several blocks. The [local spectrum](../science/sectors.md) here gives the full six-input table for that proof. Schur averaging and the Frobenius character formula are standard representation theory, as in Bruce E. Sagan, *The Symmetric Group*, second edition, Chapters 2 and 4. The distinction from the single-tag experiment is visible already at six inputs, where the standard representation does not minimize detection at 90% transmission.
