# When a Fourier multiport can use partial counts

A three-port Fourier test needs every photon. A six-port test can flag a mismatch even when two photons are missing. The difference has an exact arithmetic criterion.

Use the [single-mismatch model](model.md) with one Fourier network on all $`n`$ inputs. Write $`D_n(\eta)`$ for the probability under the mismatch hypothesis of observing a count pattern impossible for identical photons. This is the best zero-false-alarm decision for that network. Call such a pattern **dark**, and call a pattern of positive null probability **bright**.

**Fourier criterion.** For $`n\ge 2`$ and $`0\lt\eta\lt1`$,

```math
D_n(\eta)\ge (1-1/n)\eta^n.
```

Equality holds exactly when $`n`$ is a prime power. In every other size, a dark record with exactly one missing photon has positive probability under the mismatch hypothesis. At the endpoints $`D_n(0)=0`$ and $`D_n(1)=1-1/n`$ for every size.

## What a complete count reveals

Number modes from zero. Write $`\omega=e^{2\pi i/n}`$ and use

```math
U_{rj}=\frac{\omega^{rj}}{\sqrt n},
\qquad Q(y)=\sum_{r=0}^{n-1} r y_r \pmod n.
```

Cyclically shifting all input indices leaves the identical input unchanged and multiplies the amplitude for a full record $`y`$ by $`\omega^{Q(y)}`$. Thus a nonzero residue certifies a mismatch. The orthogonal photon exits uniformly and independently of the identical photons, so its addition makes the residue uniform. The test succeeds with probability $`1-1/n`$ conditional on all photons surviving.

No further dark full record improves this probability. In the space spanned by the $`n`$ mutually orthogonal inputs with a single tag at a specified site, the uniform mixture contains their normalized equal superposition with weight $`1/n`$. That superposition has a totally symmetric internal state, with the same spatial statistics as identical photons. Indeed, it is obtained by applying the same internal raising operator summed over all sites to the identical input, then normalizing. This operation commutes with the spatial unitary. The symmetric component therefore gives no flags. This is the [lossless single-tag benchmark](../references/README.md).

## Which lost records can help?

Represent an occupation by its multiset of port labels. A partial record is bright exactly when some full bright record contains it. Independent thinning of the output can keep any submultiset with positive probability for $`0\lt\eta\lt1`$. This also proves the reverse implication since the partial law is a nonnegative sum over full records.

[Saied, Marshall, Anand and Rieffel, Theorem III.11](https://arxiv.org/abs/2404.14217v4) prove that the bright full records are precisely the zero-residue records if and only if $`n`$ is a prime power. The underlying circulant results are due to [Thomas](https://arxiv.org/abs/math/0301048) and [Colarte et al.](https://arxiv.org/abs/1806.05905). The link is that the output creation polynomial is proportional to the product of the Fourier linear forms, which is a circulant determinant.

**Prime powers.** Add one photon in the port that cancels the observed residue, then put any remaining photons in port zero. This gives a bright completion of every partial record. [Modak, Triggiani and Lupo, Appendix B, Eqs. (B4)–(B5)](https://arxiv.org/abs/2608.02977) use this completion argument in distributed phase sensing.

**All other sizes.** The support theorem supplies a dark full record of residue zero. Change two nonzero entries $`i,j`$ into $`0,i+j`$ modulo $`n`$, retaining multiplicity. Each move reduces the number of nonzero entries. A residue-zero record cannot have exactly one nonzero entry, so this process ends with all photons in port zero, a bright record.

At the first change from dark to bright, the two records have the form

```math
z+e_i+e_j\quad\text{and}\quad
z+e_0+e_{(i+j)\bmod n},
```

where $`e_r`$ adds one photon at output $`r`$. The partial record $`z+e_i`$ has only one possible zero-residue completion, the dark record on the left. It is therefore dark. To see that the tag can produce it, first observe that $`z`$ is bright by the right-hand completion. Commuting uniform loss to the inputs shows that some set of $`n-2`$ identical inputs can produce $`z`$. Put the tag in one of the two other inputs and lose the remaining photon. The tag has probability $`1/n`$ to leave at $`i`$, including when that port is already occupied. All these events have positive probability. This establishes the strict gain for the single-mismatch test.

## Three ports and six ports

For $`n`$ divisible by six, disjoint three-port Fourier blocks and disjoint balanced pairs use equal photon budgets. Only the block containing the tag can flag. Its size determines the required survival probability. The two success rates are

```math
D_3(\eta)=\tfrac23\eta^3,
\qquad D_2(\eta)=\tfrac12\eta^2.
```

The three-port design wins for $`\eta\gt3/4`$. This gives an upper endpoint for the unresolved crossover in the [all-network bound](bound.md).

The six-port test has the exact law

```math
\begin{aligned}
D_6(\eta)={}&\tfrac56\eta^6
  +\tfrac{11}{9}\eta^5(1-\eta)\\
 &+\tfrac23\eta^4(1-\eta)^2.
\end{aligned}
```

Here is a finite derivation. For each full occupation $`b`$, let $`P_0(b)`$ and $`P_1(b)`$ be the ideal output probabilities with identical photons and with one uniform tag. For a partial occupation $`y`$ of size $`k`$, form

```math
C_h(y)=\sum_{b\ge y}P_h(b)\prod_r\binom{b_r}{y_r},
\qquad h\in\{0,1\}.
```

The probability is $`C_h(y)\eta^k(1-\eta)^{6-k}`$. Thus the coefficients below count all compatible losses. The table lists every orbit with $`C_0(y)=0`$ and $`C_1(y)\gt0`$ for $`k\lt6`$. The digits give the sorted output labels. Adding a common offset modulo six changes only input phases, and negating all labels conjugates amplitudes. Both preserve the probabilities.

| Representative | Distinct records | Coefficient per record |
| --- | ---: | ---: |
| 0124 | 6 | 1/9 |
| 00124 | 12 | 7/324 |
| 00125 | 12 | 1/36 |
| 00133 | 12 | 1/54 |
| 00135 | 6 | 7/324 |
| 00234 | 6 | 7/324 |
| 01234 | 6 | 2/81 |

To reproduce the entries, expand the product of the six unnormalized Fourier linear forms in commuting output variables. For $`P_0(b)`$, square the coefficient modulus, multiply by $`\prod_r b_r!`$ and divide by $`6^6`$. For $`P_1`$, omit the tagged input's form, use the same rule with five photons and denominator $`6^5`$, and add one independent uniform output. Average over the tagged site. All amplitudes before normalization use integer arithmetic with $`\omega^2=\omega-1`$. The [exact enumeration](../verification/verify.py) checks the total probabilities independently of the kernel bound.

At $`\eta=0.9`$, the complete records alone contribute $`0.4428675`$. Including the partial records raises success to $`0.5194125`$. If each Fourier block can flag only when that entire block survives, the best block of any size at this transmission scores $`0.492075`$ at size four. The ratio of successive full-record scores is $`\eta m^2/(m^2-1)`$ from size $`m`$ to $`m+1`$. It crosses one between $`m=3`$ and $`m=4`$.

## Relation to a phase measurement

Consider the [distributed phase experiment](https://arxiv.org/abs/2608.02977) with one phase-encoded input, equal transmission in both sectors and Fourier mixing. Write $`|\pm\rangle=(|a\rangle\pm|b\rangle)/\sqrt2`$ for the two rail superpositions. Each input carries $`|+\rangle`$ at phase zero. Up to a global phase, the marked rail state is

```math
\cos(\phi/2)|+\rangle-i\sin(\phi/2)|-\rangle.
```

The two terms have different numbers of minus photons, which the spatial unitary preserves. Ignoring the rail labels therefore gives the mixture of the null and tagged laws with weights $`\cos^2(\phi/2)`$ and $`\sin^2(\phi/2)`$. The tag may be placed at input zero since cyclic input shifts preserve the spatial statistics. The total probability of dark spatial records is $`D_n(\eta)\sin^2(\phi/2)`$.

Resolving the rails gives the same limiting Fisher information at zero. Every refinement of a bright spatial record is bright at zero because every photon has internal state $`|+\rangle`$ and its rail measurement is fair. Each refined probability is even in phase because conjugating the amplitudes reverses the Fourier input indices, fixes input zero and permutes the equally weighted loss patterns. Bright terms therefore have vanishing limiting information. A dark term starting at $`c\phi^2`$ contributes $`4c`$ in the limit, and higher orders contribute zero. Summing the dark terms yields exactly $`D_n(\eta)`$. This identifies the single-tag statistic for that particular phase experiment and explains the observed six-photon departure from the all-survivor contribution. The phase experiment permits rail detection and has a different general optimization problem.
