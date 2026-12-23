# How a missing photon changes an interference test

Use Malte C. Tichy's tutorial [*Interference of Identical Particles from Entanglement to Boson-Sampling*](https://arxiv.org/abs/1312.4266v2), version 2, 8 May 2014. The [open text](https://arxiv.org/pdf/1312.4266v2) develops the optical rules. We use them to ask which detector outcomes still certify a mismatch after loss.

| Read | Extract | Use here |
| --- | --- | --- |
| Sections 2.1–2.2, pp. 4–9 | Two alternatives can cancel when the labels agree. | A balanced pair gives a forbidden coincidence. |
| Sections 3.1–3.2, pp. 13–15 | Mode transformations, occupation lists and the bosonic sum over paths in Eq. (40). | Turn a possible input set into a normalized count amplitude. |
| Section 3.7.1, pp. 23–24 | A cyclic shift gives a Fourier phase constraint. | Find forbidden complete records, then ask about their partial records. |

## A two-photon calculation

Take the balanced splitter with rows $`(1,1)/\sqrt2`$ and $`(1,-1)/\sqrt2`$. One photon enters each port. For an output coincidence, the amplitudes of the two assignments are $`-1/2`$ and $`1/2`$. With matching photons their sum vanishes. With orthogonal labels they describe orthogonal final states. The probability is then $`1/4+1/4=1/2`$.

At half transmission, both photons arrive in one quarter of the runs. The coincidence rate with a tag is therefore one eighth. Either single click could also come from an identical pair that bunched and lost one photon. A single click cannot certify a mismatch.

## A three-photon contrast

Number the Fourier ports 0, 1, 2. Three matching photons, one per input, can produce only full records whose port labels sum to zero modulo three. Observing 0, 0, 1 certifies a mismatch. Observing just 0, 1 leaves open a lost photon at 2. In fact 0, 1, 2 is bright. Its permanent has three terms of each nontrivial cube root of unity, divided by $`3\sqrt3`$, so the probability is $`1/3`$.

Every two-count record in this three-port example has a bright completion. A six-port device can flag the four-count record 0, 1, 2, 4. The [Fourier argument](../science/fourier.md) explains the difference. Proving that every zero-residue record is bright requires an additional support theorem at prime powers. A symmetry rule alone only excludes nonzero residues.

## From the tutorial notation to the bound

The tutorial uses occupation lists for both ends of the interferometer. Here an input has at most one photon per port, so its occupation list is a subset $`T`$. Use $`U_{ri}`$ for propagation from input $`i`$ to output $`r`$ and record the output as $`z`$. The tutorial's sum over indistinguishable assignments becomes the permanent with repeated output rows. Dividing by $`\sqrt{\prod_r z_r!}`$ converts the repeated-row permanent to the amplitude for a normalized output state.

Now hold the observed record fixed and put the amplitudes for **all** possible input sets into a vector. This is the change of viewpoint in [the first proof](../science/bound.md#1-removing-one-count). With only one good count at the second output of the balanced splitter above, the vector is $`(1,-1)/\sqrt2`$. Adding the other output row produces a cancellation on the only possible two-site set. Replacing that addition by an orthogonal tag removes the interference. The general proof measures how much probability can fit into these cancellation spaces.

The tutorial provides the optical prerequisites. The hidden-subset average, weighted kernel estimate, crossover and stability analysis are developed in this repository. Use [M01–M10](MILESTONES.md) for the optical foundations and M11–M30 for the research argument.
