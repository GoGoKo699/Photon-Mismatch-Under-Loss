# A single crossover and the structure of equality

Can a network beat pairs at one transmission and lose to pairs again at a higher transmission? With the best zero-false-alarm rule for that network, the answer is no.

## Two counts that every successful record must keep

Fix the interferometer. First generate a full output under the mismatch hypothesis and then lose photons. List the $`n`$ output slots of a full record $`b`$ as $`r_1,\ldots,r_n`$, repeating ports. Let $`V`$ have these rows of $`U`$, and define

```math
B_{ij}=V_{ij}\,\mathrm{per}\, V_{\widehat i,\widehat j}.
```

The hats delete a slot and an input. The probability of $`b`$ under a uniform tag is $`\sum_{ij}|B_{ij}|^2/(n b!)`$. Repeated slots contribute the correct factorial because summing over the $`b_r`$ choices for the tag at port $`r`$ replaces $`b_r!`$ by $`(b_r-1)!`$ in the denominator.

Suppose a subset of retained slots gives a dark record. By [input thinning](model.md), the permanent on those slots and **any** equally sized set of columns vanishes. If slot $`i`$ is outside the retained set, expand the minor in $`B_{ij}`$ along those retained rows. Every term contains one of the vanishing permanents. Therefore the entire row $`B_{i,\cdot}`$ is zero.

It follows that every successful subset must keep all slots indexed by

```math
C_b=\{i:\text{some }B_{ij}\ne0\}.
```

A full record admitting a dark subset is dark itself, by output thinning. Every column of $`B`$ sums to $`\mathrm{per}\,V=0`$. Positive mismatch probability then requires at least two nonzero rows. Thus at least two **specified** slots must survive, even if there are many different ways to obtain a successful partial record.

## Why the advantage persists

For $`0\lt p\lt1`$ the dark records are independent of $`p`$. Their family is closed under adding slots, since a bright completion of a larger record would also complete the smaller one. Condition on keeping $`C_b`$. The remaining slots survive independently and the conditional success probability $`h_b(p)`$ is nondecreasing by coupling. Set $`h_b=0`$ if no success is possible. Consequently

```math
\frac{\beta_U(p)}{p^2}
=\sum_{b} P_1^{\mathrm{full}}(b)\,
p^{|C_b|-2}h_b(p)
```

is nondecreasing, summing only over positive-probability full dark records. The expression extends continuously to $`p=1`$. The [lossless bound](fourier.md) also gives $`\beta_U(p)\le p^2(1-1/n)`$.

Allow the designer to choose any finite even batch size. Define $`p_c`$ as the infimum of transmissions where some network strictly exceeds $`p^2/2`$. By monotonicity each such network wins for all larger transmissions. At the infimum no finite network can win strictly, by continuity. The [row bound](bound.md) and the [three-port construction](fourier.md) give

```math
2-\sqrt2\le p_c\le3/4.
```

Pairs are optimal on the closed interval up to $`p_c`$. Above it some finite design wins. A winning block of odd size can be duplicated, since only the tagged block can flag. The same monotonicity holds for fixed batch size, but a fixed batch need not admit the same competing designs. Determining $`p_c`$ requires more than optimizing the row bounds separately.

## What equality forces in the proved interval

For $`0\lt p\le 2-\sqrt2`$, any finite network attaining $`p^2/2`$ on the [stated experiment](model.md) must effectively compare disjoint balanced pairs. It may distribute each output among several ports. The proof also rules out the apparent four-input tie at the endpoint.

By the walk calculation in [the bound](bound.md), every positive-mass row must have two active inputs, except that four could tie at the endpoint. In fact $`f_4(p)=p^3(1-p/4)`$ reaches $`p^2/2`$ only at the endpoint in this interval.

Fix a tying row with support size $`s`$. At active size $`s-1`$, index subsets by their missing site. The kernel is the orthogonal complement of the conjugated unit row. Its weighted trace is $`1-\sum_i|v_i|^4`$, so attaining $`1-1/s`$ forces flat intensities. Rephase those inputs to make this row constant on its support.

Here is a further necessary condition. At total good-photon count $`t\lt s`$ the diagonal $`W_v`$ is positive definite. Equality in the trace bound requires the selected frame vectors to resolve the kernel projector exactly. Thus each frame vector belongs to the kernel or its orthogonal complement, according to whether the record is selected or rejected. This follows by testing the selected and rejected sums on the opposite subspaces. It remains true on projection to the sector with no spectators, because the kernel projector splits by spectator set.

At $`t=s-1`$, take $`s-2`$ copies of the fixed row and one arbitrary output row restricted to the active inputs, denoted by $`w`$. Its missing-site amplitudes are proportional to $`\sum_j w_j-w_i`$. For these amplitudes to be constant or have sum zero, $`w`$ must be constant or have sum zero.

**Excluding four active inputs.** For $`s=4`$, take two zero-sum restrictions $`w,u`$ at $`t=2`$. Put $`D=\sum_i w_i u_i`$. Up to a common nonzero normalization, the amplitudes indexed by the missing pair $`i,j`$ are

```math
P_{ij}=2w_i u_i+2w_j u_j+w_i u_j+w_j u_i-D.
```

This is the permanent on the two remaining sites, using the zero sums. Kernel membership means every row sum of this off-diagonal array is zero. That sum is $`2w_i u_i-D`$, forcing $`D=0`$ and every $`w_i u_i=0`$. Membership in the orthogonal complement instead means $`P_{ij}=a_i+a_j`$ for some numbers $`a_i`$, by the adjoint of the row-sum map.

Take $`u=w\ne0`$. Only the additive case is possible. Subtracting opposite sums on four distinct indices gives $`(w_i-w_j)(w_k-w_l)=0`$ for every ordering. Any unequal pair forces the other pair equal. Pairing each of the unequal entries with one of the remaining equal entries then shows at least three entries coincide. Thus a nonzero centered row is proportional to a permutation of $`(-3,1,1,1)`$.

The restricted rows span four dimensions by column orthogonality, so there must be two such rows with different exceptional sites. Their coordinatewise products are nonzero, ruling out the kernel. After removing additive terms their cross term is nonzero on just the pair of exceptional sites, violating the four-index identity for an additive array. This rules out support four.

**Two active inputs.** Every restriction to a given active pair is now proportional to $`(1,1)`$ or $`(1,-1)`$. Hence any row touching the pair uses exactly those two sites. The pairs partition all occupied inputs. Column orthonormality makes the total intensity in each of the two normalized directions one. This is exactly a balanced splitter followed by separate isometries distributing its two outputs. Summing the counts in each output group restores the pair test. There is no finite equality case for odd $`n`$ in this positive-transmission interval.

This rigidity concerns exact equality. It supplies no uniform gap for growing devices. The [vanishing-error result](stability.md) addresses a different question about approximate decisions.
