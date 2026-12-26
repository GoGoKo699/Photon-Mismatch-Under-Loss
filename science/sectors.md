# Six photons with arbitrary internal correlations

At transmission $`\eta=0.9`$ a uniformly rewired six-port Fourier interferometer guarantees

```math
\Pr(\mathrm{flag})\ge 0.562788\,(1-F).
```

Here $`F`$ is the weight of the internal state on the totally symmetric subspace. The constant is exact. The least detectable nonsymmetric sector has shape $`(4,2)`$, which already occurs with two internal levels. Uniformly rewired balanced pairs give $`0.486`$ in the same normalization. The [many-block proof](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/604f2e05fab6fa8425baa51b2a23c8a8ce13caee/science/random-blocks.md) explains why the minimizing sector changes when a second block is added.

Use one photon per input. Fix any joint internal state before choosing the random permutation. Keep the [optics and loss assumptions](model.md), including independent transmission $`\eta`$, vacuum auxiliaries, number counts with no internal resolution, no loss flags and no dark counts. For the ratio take $`F\lt1`$. A symmetric state must never produce a flag.

## The decision from the observed ports

Write a record as a sorted word of output labels 0 through 5, repeating a label for each photon. A translate adds the same integer to all labels modulo six, then sorts again. Let $`H`$ contain the twelve translates of `001245` and `001335` combined.

| Photons seen | Flag exactly when | Number of such records |
| ---: | --- | ---: |
| 6 | The sum is nonzero modulo six or the word belongs to $`H`$. | 394 |
| 5 | Appending the unique label that cancels the sum gives a word in $`H`$. | 54 |
| 4 | The word is a translate of `0124`. | 6 |
| 0 to 3 | Never. | 0 |

Every slot permutation acts as the identity on the symmetric subspace, so its output law is the identical-photon law. The [Fourier support argument](fourier.md) gives a finite way to reproduce the rule. Set $`\omega=e^{2\pi i/6}`$. Expand

```math
\prod_{j=0}^5\left(\sum_{r=0}^5\omega^{jr}x_r\right)
```

using $`\omega^2=\omega-1`$. Of 462 occupations, 68 have nonzero coefficients. Of the 80 with sum zero modulo six, exactly those in $`H`$ have zero coefficient. Delete slots in every possible way from the 68 bright words. Their subwords exhaust the bright partial records since uniform loss can be applied to the outputs. Taking complements gives the table. This argument applies for $`0\lt \eta\lt1`$. At either endpoint use only the row that can occur.

The missing photon in a five-count event can change the residue. Applying the full residue test directly to those five counts would flag a symmetric input with conditional probability $`5/6`$. Indeed the missing output label is uniform by the flat single-photon intensities. Checking the possible completion avoids this error.

## Why the answer depends on a partition

The internal slots carry a representation of the permutation group $`S_6`$. Its irreducible types are indexed by partitions $`\lambda`$ of six. Write $`\chi_\lambda`$ for the character, the trace of a permutation on that type, and $`d_\lambda=\chi_\lambda(e)`$ for its dimension.

For a full word $`y`$, let $`m_r`$ count its copies of output $`r`$. An assignment $`\pi`$ sends input $`\pi(i)`$ to output slot $`i`$. Its spatial amplitude is $`6^{-3}\omega^{h(\pi)}`$, where

```math
h(\pi)=\sum_{i=0}^5 y_i\pi(i).
```

The assignment also permutes the internal factors into output order. Squaring the coherent sum and tracing those factors pairs each assignment with another by a relative permutation. Divide by $`\prod_r m_r!`$ for permutations of repeated slots. The resulting count effect is a linear combination of permutations. Input rewiring averages its conjugates, so the average is central and is scalar on each type, including all copies. Conjugation preserves the trace on each type. Its normalized trace gives the full probability

```math
P_\lambda(y)=
\frac{\sum_{\pi,\sigma\in S_6}
 \omega^{h(\pi)-h(\sigma)}
 \chi_\lambda(\sigma^{-1}\pi)}
 {6^6 d_\lambda\prod_r m_r!}.
```

Relative permutations related by inversion or conjugation have the same cycle type here. The [exact calculation](../verification/sectors.py) groups the terms by setting $`\sigma=g\pi`$. As $`\pi`$ varies, the phase differences use every ordering of $`j-g(j)`$ modulo six with multiplicity. It computes characters by the Frobenius coefficient formula and checks orthogonality, nonnegativity and normalization. The trivial type reproduces the support above.

## What each surviving size contributes

Let $`N_k(y)`$ count the subsets of $`k`$ slots that leave a flagged word. Different copies of one port give distinct choices. Define $`c_k=\sum_y P_\lambda(y)N_k(y)`$. The sector response is

```math
q_\lambda(\eta)=\eta^4\big[c_4(1-\eta)^2+c_5\eta(1-\eta)+c_6\eta^2\big].
```

The coefficients already include the binomial multiplicities. Divide $`c_k`$ by $`\binom{6}{k}`$ for a probability conditional on observing $`k`$ photons. Shape `42` means $`(4,2)`$, and likewise for the other rows. Decimals are exact.

| Shape | $`c_4`$ | $`c_5`$ | $`c_6`$ | $`q_\lambda(0.9)`$ |
| --- | ---: | ---: | ---: | ---: |
| 6 | 0 | 0 | 0 | 0 |
| 51 | 4/5 | 22/15 | 1 | 0.623295 |
| 42 | 10/9 | 50/27 | 68/81 | 0.562788 |
| 411 | 7/5 | 32/15 | 13/15 | 0.5957388 |
| 33 | 6/5 | 28/15 | 13/15 | 0.5786802 |
| 321 | 3/2 | 7/3 | 11/12 | 0.63477675 |
| 3111 | 11/5 | 3 | 9/10 | 0.6698781 |
| 222 | 8/5 | 14/5 | 4/5 | 0.6009876 |
| 2211 | 20/9 | 10/3 | 26/27 | 0.723168 |
| 21111 | 18/5 | 22/5 | 1 | 0.8148762 |
| 111111 | 6 | 6 | 1 | 0.925101 |

The flag probability is the sum of these responses weighted by the state's sector populations. Dividing by $`1-F`$ leaves a convex combination of the nonsymmetric rows. Any state supported on a minimizing type attains its value. The same table gives $`q_\lambda\ge(4/5)q_{51}`$ for every nonsymmetric type by coefficient comparison, a useful bound for combining blocks.

At $`\eta=0.9`$ the three contributions in row `42` are $`0.00729`$, $`0.10935`$ and $`0.446148`$. Discarding partial counts would lose to pairs even on this row. With all types available the full-count minimum would be $`0.4251528`$ on `222`.

A uniform single tag occupies the six-dimensional point representation, with weight $`1/6`$ on the symmetric line and $`5/6`$ on the standard type `51`. Hence the [single-tag probability](fourier.md) is $`D_6=(5/6)q_{51}`$, giving $`0.5194125`$ at this transmission. Its normalized response probes only one nonsymmetric row.

## Where the six-photon comparison changes

At positive transmission only the nonsymmetric rows `51`, `42` and `222` can minimize the response. Every other row dominates `42` coefficient by coefficient. The two differences satisfy

```math
\begin{aligned}
405(q_{51}-q_{42})/\eta^4 &=95\eta^2+96\eta-126,\\
405(q_{42}-q_{222})/\eta^4 &=2(101\eta^2+6\eta-99).
\end{aligned}
```

Both expressions increase on the unit interval. Their zeros are about 0.75236 and 0.96079. The minimum moves from `51` to `42` to `222`, with ties at the transitions. If only two internal levels are available, `222` is absent and `42` remains the minimum after the first transition.

The random-pair guarantee at six is $`3\eta^2/5`$. The ratios $`q_{51}/\eta^2`$ and $`q_{42}/\eta^2`$ increase strictly for positive transmission, as differentiation of their table entries shows. The last branch satisfies $`q_{222}/\eta^2=\eta^2(8-2\eta-2\eta^2)/5\gt3/5`$ throughout $`[0.96,1]`$. Thus the six-port test beats pairs exactly above the unique root in the unit interval of

```math
40\eta^4-150\eta^3+450\eta^2-243=0.
```

That root, about 0.8295831062, lies on the `42` branch. Both tests vanish at zero. This comparison concerns two fixed measurement designs. The [optimization over all networks for a single tag](crossover.md) has a different objective.
