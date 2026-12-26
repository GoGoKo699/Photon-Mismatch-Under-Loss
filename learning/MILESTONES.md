# From a two-photon coincidence to a limit on every passive network

The first ten milestones build the rules for assigning probabilities to a detector record. The remaining twenty use those rules to choose a receiver and prove what its competitors can achieve. The split comes where we change from predicting counts to optimizing decisions.

## Phase I · Background

### M01 · Which paths lead to a coincidence?

Draw the two ways that one photon per input can give one photon per output at a balanced splitter. Keep the reflection phases. Their relative sign explains why a coincidence can disappear.

Start with the [Tichy reading guide](ANCHOR.md).

### M02 · When do the paths interfere?

Give one photon an orthogonal internal label. Trace out the labels and compare coincidence probabilities with and without the label. This explains how a detector blind to the label can still sense it.

Builds on M01 · [Two-photon interference](ANCHOR.md)

### M03 · What does a passive network preserve?

Follow a photon through a spatial unitary with extra vacuum inputs. Show that the occupied columns remain orthonormal and that their squared row norms sum to the number of launched photons. This will normalize the network bound.

Builds on M01 · [Experiment](../science/model.md#experiment)

### M04 · How does bunching change an amplitude?

Expand two input creation operators in output modes. Compare one photon in each of two ports with both in one port. Recover the square root of the occupation factorial needed to normalize the bunched state.

Builds on M02, M03 · [Optical amplitudes](ANCHOR.md)

### M05 · How do we compute a many-photon probability?

Form the matrix with one column per surviving input and one row per observed photon, repeating rows as required. Derive the normalized permanent amplitude. This puts collisions and collision-free records in the same calculation.

Builds on M04 · [Many-particle interference](ANCHOR.md) · [Count amplitudes](../science/bound.md#1-removing-one-count)

### M06 · Where can losses be placed?

Couple each mode to vacuum with the same transmission. Move the unitary through these couplings and trace out the lost outputs. The two equivalent descriptions let us switch between random input subsets and thinning output counts. When a port contains two photons, count the two ways to retain just one of them.

Builds on M03, M05 · [Two views of loss](../science/model.md#two-views-of-loss)

### M07 · What does the total count reveal?

Condition on exactly $`k`$ detections. Derive the uniform distribution on surviving input sets and the probability $`k/n`$ that a uniformly placed tag survives. This identifies the information that a count supplies about missing inputs.

Builds on M06 · [Loss record](../science/model.md#why-the-loss-record-matters)

### M08 · Which records may trigger a conclusive alarm?

Write both alarm probabilities as sums over counts. Show why zero false alarms exclude every record possible under matching inputs from the flag set. Explain why a symmetric internal state gives the same output law even if its slots are entangled.

Builds on M05, M07 · [Decision rule](../science/model.md#experiment) · [Symmetric sources](ANCHOR.md#which-defect-is-hardest-to-see)

### M09 · How can we track all possible inputs?

At fixed count, arrange the amplitudes for one record into a vector indexed by input subsets. Use orthogonality of the propagated input states to show that summing the outer products over all records gives the identity.

Builds on M03, M05, M07 · [Subset vectors](../science/bound.md#1-removing-one-count)

### M10 · How does a cyclic shift affect a count?

Shift every Fourier input by one port. Compute the phase picked up by a full output amplitude and identify the weighted sum of port numbers modulo the array size. This gives a direct test for a forbidden record.

Builds on M05, M08 · [Complete counts](../science/fourier.md#what-a-complete-count-reveals)

## Phase II · The research argument

### M11 · What does a single tagged pair buy?

Apply the two-photon calculation to disjoint pairs. Count both required survivors and sum over all records of the other pairs. Recover unconditional success $`p^2/2`$ for even batches and specify the detectors needed.

Builds on M02, M06, M08 · [Pair test](../science/model.md#the-pair-test)

### M12 · How well can a lossless array perform?

Use the tag's uniform Fourier output to obtain detection probability $`1-1/n`$. Isolate the equal superposition of tag positions inside the uniform mixture. Explain why its spatial statistics prevent any further improvement. At six inputs identify the remaining five dimensions and name a symmetry type that a single tag cannot probe.

Builds on M02, M10 · [Symmetric component](../science/fourier.md#what-a-complete-count-reveals) · [Six-slot sectors](../science/sectors.md)

### M13 · How valuable would a monitor be?

Imagine knowing the surviving ports before choosing the interferometer. Apply M12 on those ports and average over their number, including vacuum. Compare this benchmark with M11 to see why the timing of the information matters.

Builds on M07, M11, M12 · [Flagged loss](../science/model.md#why-the-loss-record-matters)

### M14 · What does darkness force after removing one count?

Remove a count at port $`r`$ and expand the original permanent along that row. Recover the occupation factor and show that every accepted residual vector lies in the kernel of the row's site-addition map.

Builds on M08, M09 · [Row reduction](../science/bound.md#1-removing-one-count)

### M15 · What weight does a surviving tag contribute?

Sum the possible input intensities for a tag exiting at the removed port. Exclude inputs used by matching photons. Explain why an extra multiplicity factor would overcount this contribution and bound the accepted effect by the kernel projector.

Builds on M02, M09, M14 · [Tagged counts](../science/bound.md#1-removing-one-count)

### M16 · How large is the row kernel?

Freeze spectators outside the row's support. For equal active coefficients, compute the raising and lowering commutator on each subset size. Use complementation to handle upper levels. Diagonal rescaling extends the rank calculation to unequal nonzero coefficients.

Builds on M14 · [Kernel dimension](../science/bound.md#2-how-many-independent-cancellations-are-possible)

### M17 · Can a concentrated row exploit the same dimension?

Track the diagonal weights of the rescaled kernel projector. Differentiate the log Gram determinant of a rescaled kernel basis with respect to the log intensities. Use symmetry and convexity to order the derivatives, then explain which direction this pushes the tag weight.

Builds on M15, M16 · [Weighted trace](../science/bound.md#3-why-an-unbalanced-row-cannot-increase-the-trace)

### M18 · How does a row bound become a network bound?

Sum over spectators and recognize a binomial average depending only on support size. Use the row masses from M03 to obtain a weighted average of these bounds. Identify where treating each row separately might lose sharpness.

Builds on M03, M07, M17 · [Support bound](../science/bound.md#4-averaging-the-hidden-subset)

### M19 · Where does the transmission guarantee come from?

Derive $`2-\sqrt2`$ by turning the binomial excess into a biased walk. At critical transmission, check the two-step changes starting at zero and two. Then use coupling above that point and normalization by squared transmission below it to bound every support size.

Builds on M18 · [Scalar optimization](../science/bound.md#5-optimizing-over-row-sizes)

### M20 · When does a receiver attain the bound?

Match M11 to M19 for even batches. Rule out the apparent four-input tie by testing whether one network can realize all required kernel projections. Explain what disjoint balanced pairs imply for odd batches.

Builds on M11, M17, M19 · [Equality](../science/crossover.md) · [Odd batches](../science/model.md#the-pair-test)

### M21 · Why is there only one crossover?

Show that every successful subset of a given full record must retain two specified counts. Couple the remaining losses to prove that an advantage over pairs persists. Compare three-port blocks against pairs on six inputs to bound the crossover from above.

Builds on M11, M12, M20 · [Persistent advantage](../science/crossover.md#why-the-advantage-persists) · [Block comparison](../science/fourier.md#three-ports-and-six-ports)

### M22 · Why are partial counts useless at prime-power sizes?

Given an incomplete Fourier record, add one count to cancel its residue and place remaining photons at port zero. Identify precisely where the prime-power support theorem is needed to make this completion bright.

Builds on M06, M10 · [Bright completions](../science/fourier.md#which-lost-records-can-help)

### M23 · How does the opposite direction produce a detectable event?

Start from a dark full record of zero residue. Merge two nonzero labels while preserving the residue. At the first bright record, construct a dark partial record and show that the surviving tag can actually produce it. For 0124, list all completions of zero residue and check that each amplitude vanishes.

Builds on M07, M22 · [First bright completion](../science/fourier.md#which-lost-records-can-help)

### M24 · How much do partial records contribute at six ports?

Reproduce the four-count contribution from the orbit of 0124. Sum the five-count orbits, add the full records and evaluate at 90% transmission. Compare with the best Fourier block requiring all its photons to survive.

Next let the internal state be arbitrary and shuffle the inputs uniformly. Check that there are 6, 54 and 394 forbidden records with four, five and six counts. For $`(4,2)`$ weight the corresponding conditional probabilities $`2/27`$, $`25/81`$ and $`68/81`$ by the binomial count probabilities. Compare the sum with the result obtained by averaging over surviving inputs first.

Builds on M21, M23 · [Orbit table](../science/fourier.md#three-ports-and-six-ports) · [Exact enumeration](../verification/verify.py) · [Sector responses](../science/sectors.md)

### M25 · What sensitivity does the tag describe?

Expand a weak impurity mixture to first order at fixed batch size. Then decompose a phase-marked rail state into matching and orthogonal components. Identify the extra symmetry needed to relate dark records to limiting phase information.

Builds on M02, M12, M24 · [Impurity slope](../science/model.md#what-the-single-tag-measures) · [Phase measurement](../science/fourier.md#relation-to-a-phase-measurement)

### M26 · Why can a small false-alarm allowance matter?

Unbalance a splitter slightly and compute both alarm probabilities. Check the increase above the pair value. Explain why continuity for one fixed network leaves open the possibility of a growing array with many almost forbidden records.

Builds on M11, M20 · [Uniform limit](../science/stability.md#uniform-limit)

### M27 · What replaces the exact kernel?

Express both alarm probabilities using a Bernoulli-weighted trace. Discard rows of large false-alarm contribution by weight. Split the remaining effect at a small squared singular value and identify the term controlled by the false-alarm budget.

Builds on M15, M26 · [Row effects](../science/stability.md#from-counts-to-a-single-output-row)

### M28 · How much tag weight can concentrate near zero?

Commute a single site addition through the row operator. Account for the change in Bernoulli weight between adjacent levels. Use two spectral cutoffs to recover the factor of the loss probability in the limiting weighted mass.

Builds on M16, M27 · [Spectral mass](../science/stability.md#how-much-weight-can-lie-near-zero)

### M29 · How can the batch grow without evading the bound?

Sort the row intensities and separate the three possible limits. Explain when a finite kernel suffices, when to recurse downwards from the highest occupied level, and when the tail commutator permits an upwards recursion. Handle half transmission by thinning.

Builds on M17, M19, M28 · [Three limiting cases](../science/stability.md#three-ways-the-input-weights-can-behave)

### M30 · Which receiver would you choose?

At half transmission compare paired, broadly mixed and monitored receivers as the batch grows. At 90% compare the verified six-port rate with the universal ceiling. Identify which statements prove optimality and which leave room for a better design.

For the correlated-source question divide the single-tag rate by $`5/6`$ before comparing it with the weakest six-slot sector. Explain why the separate block flag probabilities alone cannot determine the probability of any flag in a twelve-input experiment.

Builds on M13, M20, M24, M25, M29 · [Broad mixing](../science/stability.md#consequence-for-broadly-mixed-inputs) · [Fourier rates](../science/fourier.md) · [Universal bound](../science/bound.md) · [Correlated defects](../science/sectors.md)
