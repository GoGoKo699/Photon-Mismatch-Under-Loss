# Why pairs can be optimal against every passive network

Under the [one-tag model](model.md), let $`\beta_U(p)`$ be the probability that the tag produces a record impossible under the null. For every finite isometry on the occupied inputs,

```math
\begin{aligned}
\beta_U(p)&\le\sum_{r:a_r>0}\frac{a_r}{n}f_{s_r}(p)
\le B(p),\\
f_s(p)&=\frac1s\mathbb E[(2K_s-s-1)_+],
\qquad K_s\sim\mathrm{Bin}(s,p),\\
B(p)&=\max\{p^2/2,\,2p-1\}.
\end{aligned}
```

Here $`a_r=\sum_i |U_{ri}|^2`$ and $`s_r`$ counts the nonzero entries in that row. The positive part of a real number is its maximum with zero. Since $`\sum_r a_r=n`$, the row bound is an average. **For even $`n`$ the optimum is $`p^2/2`$ whenever $`0\le p\le 2-\sqrt2`$.** Balanced pairs attain it. The second branch of the bound need not be attainable.

The proof looks at one output of the tag at a time. Remove that count from a dark record. Adding it back as an identical photon must give zero amplitude for every possible input set. Adding it back as a tag instead contributes a sum of probabilities. The space where the first sum cancels controls the second.

## 1. Removing one count

Use $`0\lt p\lt1`$ and write $`q=1-p`$. For each good-photon record $`z`$, assemble its amplitudes into a vector on input subsets of size $`|z|`$,

```math
x_z(T)=\frac{\mathrm{per}\, U[z,T]}{\sqrt{z!}},
\qquad z!=\prod_r z_r!.
```

Repeat output rows according to $`z`$ and take input columns in $`T`$. The permanent sums products over all assignments with positive signs. The factorial normalizes repeated outputs. Input occupations are zero or one. The vacuum amplitude is one. Unitarity on each photon-number sector gives

```math
\sum_{|z|=t}x_zx_z^\dagger=I_t .
```

Indeed the outgoing states of different input sets are orthonormal in the full count basis. This argument also works for extra vacuum ports.

Fix row $`r`$ of positive mass and write $`v_i=U_{ri}/\sqrt{a_r}`$. Let $`R_i`$ add input $`i`$ to a subset, returning zero if it is already present. Put

```math
L_v=\sum_i v_iR_i,\qquad
W_v(T)=\sum_{i\notin T}|v_i|^2.
```

We also use $`W_v`$ for the corresponding diagonal operator. If $`y=z+e_r`$, expansion along one copy of row $`r`$ gives

```math
\sqrt{a_r}\,L_v x_z=\sqrt{y_r}\,x_y.
```

A dark $`y`$ has $`x_y=0`$ since every survivor set of that size has positive weight. Thus $`x_z\in\ker L_v`$.

If the tag is lost it cannot trigger a dark event. If it survives and exits at $`r`$, a specific good input set $`T`$ and tag site $`i\notin T`$ contribute

```math
\frac{p^{|T|+1}q^{n-|T|-1}}n
|U_{ri}|^2 |x_z(T)|^2.
```

There is no factor $`y_r`$ in this probability. The tag occupies a separate internal mode, even when good photons share its output. Different possible tag outputs are orthogonal before the labels are discarded.

At each size the sum of $`x_zx_z^\dagger`$ over the selected records is bounded by the kernel projector $`\Pi_v`$. It has range inside the kernel and is bounded by the identity by completeness. Define $`\tau(X)`$ to be the sum of its subset diagonal entries weighted by $`p^{|T|}q^{n-|T|}`$. Summing over sites and records bounds the contribution of row $`r`$ by

```math
\frac{a_r}{n}\frac pq\,\tau(W_v\Pi_v).
```

The full-set term vanishes since $`W_v`$ is zero there. This step relaxes the measurement separately for each row. It gives no reason to expect simultaneous saturation.

## 2. How many independent cancellations are possible?

Keep the $`s`$ active inputs where $`v_i\ne0`$. All other sites are spectators. For each fixed spectator subset, consider $`t`$ occupied active sites. The dimension of the kernel there is

```math
d_t=\left[\binom st-\binom s{t+1}\right]_+ .
```

To prove it, first use the unweighted sum $`J=\sum_{i=1}^s R_i`$. On level $`t`$ the commutator is

```math
J^\dagger J-JJ^\dagger=(s-2t)I .
```

Terms from different sites commute, and each single-site difference is plus one on empty sites and minus one on occupied sites. Below half filling this proves injectivity. For $`t\ge s/2`$ with $`t\lt s`$, taking complements exchanges the adjoint on level $`t+1`$ with the same raising map on level $`s-t-1`$, which is injective. This gives surjectivity. The top level maps to zero.

For nonzero coefficients put $`D_t(T,T)=\prod_{i\in T}v_i`$ on the active coordinates. Then $`L_v D_t=D_{t+1}J`$. Thus the weighted kernel is the unweighted kernel multiplied by $`D_t`$, with unchanged dimension.

## 3. Why an unbalanced row cannot increase the trace

Dimension alone would overcount. We must show, on each active level,

```math
\mathrm{Tr}(W_v\Pi_v)\le (1-t/s)d_t.
```

The flat row attains equality. For $`d_t>0`$ let the columns of $`C`$ be an orthonormal basis of the unweighted kernel and put $`u_i=\log |v_i|^2`$. Consider the function

```math
H(u)=\log\det(C^\dagger D_t^\dagger D_t C).
```

Cauchy–Binet expands the determinant into a sum over sets of $`d_t`$ rows of $`C`$. Each term is a squared minor times the exponential of a linear function of $`u`$. The logarithm is convex, since its Hessian is the covariance of those linear coefficients under the normalized summands. It is symmetric because input permutations preserve the unweighted kernel and only change its orthonormal basis by a unitary.

The projector onto the columns of $`M=D_tC`$ is $`M(M^\dagger M)^{-1}M^\dagger`$. Differentiating the log determinant gives

```math
\ell_i=\partial_i H
=\sum_{T\ni i}(\Pi_v)_{TT},
\qquad \sum_i\ell_i=t d_t .
```

Swapping coordinates $`i,j`$ in the supporting-plane inequality for $`H`$ gives $`(u_i-u_j)(\ell_i-\ell_j)\ge0`$. Thus large intensities and large occupied weights are similarly ordered. Summing the nonnegative pairwise products of their differences gives

```math
\sum_i |v_i|^2\ell_i\ge\frac{t d_t}{s}.
```

Subtract this from $`d_t`$ to obtain the claimed trace bound. For example, a two-site row of intensities $`u,1-u`$ gives trace $`2u(1-u)`$ at level one. The dimension stays one while the weighted trace changes.

## 4. Averaging the hidden subset

The spectator weights sum to one. The remaining trace is bounded by

```math
\begin{aligned}
\frac pq\tau(W_v\Pi_v)
&\le\sum_{t=0}^{s-1}p^{t+1}q^{s-t-1}(1-t/s)d_t\\
&=\sum_{k=1}^s\binom sk p^k q^{s-k}
  \frac{[2k-s-1]_+}{s}=f_s(p).
\end{aligned}
```

The substitution is $`k=t+1`$. This proves the row bound. At $`p=0`$ the power is zero. At $`p=1`$ the same proof uses only the full record and the level with one site missing. Only missing active sites have positive weight, giving $`f_s(1)=1-1/s`$ directly.

## 5. Optimizing over row sizes

Set $`p_*=2-\sqrt2`$, the root in the unit interval of $`p^2/2=2p-1`$. Let $`S_s=2K_s-s`$ be a walk with steps $`+1,-1`$ of probabilities $`p,q`$. Put $`\mu=2p-1`$ and $`L_s=\mathbb E[(1-S_s)_+]`$. For $`s\ge1`$,

```math
f_s(p)=\mu+\frac{L_s-1}{s}.
```

At $`p=p_*`$ we have $`q^2=\mu=p^2/2`$. Start from an even time. The following are the conditional changes of the expected shortfall over the next two steps, obtained by adding two, zero or minus two to the current position.

| Current position | At most −2 | 0 | 2 | At least 4 |
| --- | ---: | ---: | ---: | ---: |
| Expected change | $`-2\mu`$ | 0 | $`\mu`$ | 0 |

The binomial law gives $`\Pr(S_s=2)=2\Pr(S_s=-2)`$. Hence

```math
\begin{aligned}
L_{s+2}-L_s&=-2\mu\Pr(S_s\le-4),\\
L_{s+1}-L_s&=-\mu\Pr(S_s\le0).
\end{aligned}
```

The second identity follows by one step from the same even time. Since $`L_0=1`$, all $`L_s\le1`$, with equality among positive sizes only at two and four.

For higher transmission couple the steps using the same uniform random variables. This only decreases $`L_s`$, so $`f_s(p)\le2p-1`$. For lower transmission let $`h(k)=[2k-s-1]_+`$. Differentiating the binomial polynomial gives

```math
p s f_s'(p)=\mathbb E[K_s(h(K_s)-h(K_s-1))]
\ge 2\mathbb E h(K_s).
```

For $`h(k)=1`$ we have $`k\ge2`$. For $`h(k)\ge2`$ the difference is two and $`h(k)\le k`$. All other terms vanish. Thus $`f_s(p)/p^2`$ is nondecreasing, so its value below $`p_*`$ is at most one half. Finally $`f_2=p^2/2`$ and $`f_s\to[2p-1]_+`$ by the law of large numbers. This optimizes the **bounds** over all row sizes.

A dense network with every entry nonzero has only $`s=n`$ rows. Below half transmission its exact dark probability is exponentially small in $`n`$ by the binomial upper tail. [Stability](stability.md) explains which version survives small false alarms.

[Equality and the crossover](crossover.md) · [Fourier examples](fourier.md) · [Scientific guide](README.md)
