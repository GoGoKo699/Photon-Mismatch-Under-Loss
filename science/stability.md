# What if a false alarm is possible?

A tiny change in a beam splitter can make a previously impossible count pattern possible. This raises a question about the [zero-false-alarm bound](bound.md). Could a growing interferometer exploit many nearly forbidden patterns and beat the bound by a fixed amount while its false-alarm probability tends to zero?

## Uniform limit

Use the [one-mismatch experiment](model.md). Write $`P_0`$ and $`P_1`$ for the output laws without and with a mismatch, and let $`g(y)`$ be the probability of raising the alarm after record $`y`$. Its expectation under the mismatch law is the detection probability, also called the power. Fix the survival probability $`p=\eta`$. Then

```math
\lim_{\alpha\downarrow0}
\sup_{n,U,g:\ \mathbb E_0 g\le\alpha}
\mathbb E_1 g
\ \le\ B(p),
\qquad
B(p)=\max\{p^2/2,2p-1\}.
```

The supremum allows any finite batch size, any number of extra vacuum ports and any randomized decision based on the counts. **For $`p\le 2-\sqrt2`$ equality holds**, since paired comparisons already attain the right side at zero false alarms. The result gives no rate of convergence in $`\alpha`$. It leaves the optimum at larger transmission open.

A two-port example shows why we need the limit. Use a splitter of transmissivity $`1/2+d`$ and flag a coincidence. The two amplitudes for matching photons interfere, giving a false-alarm probability $`4p^2d^2`$. For orthogonal photons the two probabilities add, giving power $`p^2(1/2+2d^2)`$. This exceeds the pair value by half the false-alarm probability.

The main difficulty is uniformity in the number of photons. For a fixed optical network, continuity of the finite experiment suffices. Across networks the relevant singular values can approach zero. We bound the fraction of input space occupied by such small singular values, counting each input subset with its actual loss probability.

## From counts to a single output row

First suppose $`0\lt p\lt1`$ and put $`q=1-p`$. On the space with orthonormal basis indexed by input subsets $`S`$, use the weighted trace

```math
\tau(X)=\sum_{S\subseteq[n]}
p^{|S|}q^{n-|S|}\langle S|X|S\rangle .
```

On operators preserving subset size this is a trace, since the weight is constant within each size. Write $`R_i`$ for adding site $`i`$, with value zero if already occupied, and $`N_i=R_i R_i^\dagger`$ for the occupancy projection. For an output row of squared mass $`a_r\gt0`$ on the occupied inputs, set $`v_i=U_{ri}/\sqrt{a_r}`$ and abbreviate

```math
L=L_v=\sum_i v_iR_i,\qquad
A=L^\dagger L,\qquad
W=W_v=\sum_i |v_i|^2(I-N_i).
```

The vectors $`x_z`$ from the [row argument](bound.md) collect the normalized all-matching amplitudes for the record $`z`$ over all input subsets of size $`|z|`$. They resolve the identity when summed over records in the form $`x_zx_z^\dagger`$. Define the effect

```math
E_r=\sum_{|z|\le n-1}g(z+e_r)x_zx_z^\dagger,
\qquad 0\le E_r\le I .
```

Here $`e_r`$ is a single count at port $`r`$. The operator preserves subset size. Use subscripts $`A_r,W_r`$ to denote the corresponding row operators. If $`K=|Y|`$ photons are detected, the two alarm probabilities satisfy

```math
\begin{aligned}
\sum_r\frac{a_r}{n}\tau(A_r E_r)
&=\frac qp\,\mathbb E_0\!\left[g(Y)\frac K n\right],\\
\mathbb E_1g
&=\mathbb E_0\!\left[g(Y)\left(1-\frac K n\right)\right]\\
&\quad+\frac pq\sum_r\frac{a_r}{n}\tau(W_r E_r).
\end{aligned}
```

For the first line, adding the missing count gives $`\sqrt{a_r}L_v x_{y-e_r}=\sqrt{y_r}x_y`$. Summing $`y_r`$ over rows gives $`K`$. The factor $`q/p`$ changes the subset weight from size $`K`$ to size $`K-1`$. For the second line, a lost tag contributes exactly the first term. For a surviving tag, $`W_r`$ sums its possible input intensities outside the good-photon subset, and $`p/q`$ pays for its survival.

For positive $`\alpha`$, since $`\sum_r a_r/n=1`$, the first identity shows that rows with $`\tau(A_r E_r)\gt\sqrt\alpha`$ have total weight at most $`(q/p)\sqrt\alpha`$. Their contribution vanishes because $`W_r\le I`$. It suffices to prove the following implication for every sequence of unit rows and size-preserving effects $`0\le E\le I`$.

```math
\tau(AE)\longrightarrow0
\quad\Longrightarrow\quad
\limsup\frac pq\tau(WE)\le B(p).
```

Indeed, if the other rows exceeded the bound by a fixed amount on average, one could pick an offending row along a subsequence.

## How much weight can lie near zero?

Let $`P_\delta`$ project onto eigenvalues of $`A`$ at most $`\delta`$. Splitting $`W^{1/2}E^{1/2}`$ at this projection and using the triangle inequality for the norm $`\|X\|_{2,\tau}^2=\tau(X^\dagger X)`$ gives

```math
\sqrt{\tau(WE)}
\le \sqrt{\tau(WP_\delta)}
   +\sqrt{\tau(AE)/\delta}.
```

Indeed $`E\le I`$ controls the part on $`P_\delta`$, and $`W\le I`$ together with $`I-P_\delta\le A/\delta`$ controls the rest.

Pass to a subsequence attaining the limsup. The spectral measures of $`A`$ weighted by $`\tau`$ and by $`\tau(W\,\cdot\,)`$ have weakly convergent subsequences, with limits $`\mu`$ and $`\nu`$ respectively. The first is tight by $`\tau(A)=q`$, and the second is dominated by the first. Put $`m=\mu(\{0\})`$. Taking limits at positive continuity points and then sending $`\delta`$ down to zero yields $`\limsup\tau(WE)\le\nu(\{0\})`$.

We need a further factor of $`q`$. Adding a site commutes with $`L`$, so $`\|L R_iP_\delta\|\le\sqrt\delta`$ in operator norm. For $`0\lt\delta\lt\Delta`$ this implies

```math
\|(I-P_\Delta)R_iP_\delta\|^2\le\delta/\Delta .
```

Within the remaining projection $`P_\Delta`$, move $`R_i`$ across the weighted trace. A raise changes a basis weight by $`p/q`$, so the trace on the input side equals $`q/p`$ times the trace on the output side. Using $`R_iP_\delta R_i^\dagger\le N_i`$ gives

```math
\tau(P_\delta(I-N_i))
\le \frac qp\tau(P_\Delta N_i)+\frac{\delta}{\Delta}.
```

Weight by $`|v_i|^2`$ and sum. First take the subsequence limit, then send $`\delta`$ and finally $`\Delta`$ to zero through continuity points. We obtain

```math
\nu(\{0\})\le\frac qp\big(m-\nu(\{0\})\big),
\qquad \nu(\{0\})\le q m .
```

## Three ways the input weights can behave

Sort the row magnitudes in decreasing order and absorb their phases into the basis. Pad shorter rows by zeros, tensoring the effects with the identity on added sites. This leaves the traces unchanged. Along another subsequence every fixed coordinate converges. We consider the nonzero limiting coordinates and any mass left in the other coordinates.

### 1. Finitely many coordinates carry all the mass

Suppose the first $`s`$ limiting coordinates have total squared norm one. Let $`J`$ denote their limiting raising operator, extended by the identity on the remaining sites. The convergence of rows in Euclidean norm implies $`\tau((L-J)^\dagger(L-J))\to0`$, since cross terms have zero diagonal. Thus $`\tau(J^\dagger J E)\to0`$ by the triangle inequality applied after multiplying by $`E^{1/2}`$. Also $`W`$ converges in operator norm to the corresponding $`W_J`$.

Now $`J^\dagger J`$ has a fixed positive gap above its kernel. The preceding projection estimate with that gap and the [finite kernel bound](bound.md) give

```math
\limsup\frac pq\tau(WE)
\le\frac pq\tau(W_J\Pi_{\ker J})\le f_s(p)\le B(p).
```

### 2. Infinitely many coordinates have positive limits

Fix any $`s`$ of these coordinates, taking the first $`s`$ for convenience. Write $`L=J+T`$, where $`J`$ raises on these sites and $`T`$ on the remaining sites. Decompose an input vector of fixed total size into components $`x_t`$ with $`t`$ occupied among the first $`s`$ sites. Write $`J_t`$ for the restriction at this size. Its nonzero singular values stay above a constant $`c_s\gt0`$ for sufficiently late rows. This follows from convergence on the first $`s`$ sites and the constant rank for nonzero coefficients proved in [the row argument](bound.md).

Impose two linear constraints in each total size. Require $`x_t`$ to be orthogonal to the kernel of $`J_t`$ on the first sites and to lie in the spectral subspace $`T^\dagger T\le M^2`$ on the remaining sites. The weighted fraction of dimensions removed is at most

```math
\gamma_s+\frac{1}{M^2},\qquad
\gamma_s=\sum_{t=0}^s
\left[\binom{s}{t}-\binom{s}{t+1}\right]_+
p^t q^{s-t}.
```

The first term uses the kernel dimensions. The second is Markov's inequality with $`\tau(T^\dagger T)\le1`$. The weights factor across the two sets of sites.

For a vector satisfying both constraints in the range of $`P_\delta`$, we have $`x_s=0`$ and, reading the output at size $`t+1`$ on the first sites,

```math
c_s\|x_t\|\le\|J_t x_t\|
\le\sqrt\delta\,\|x\|+M\|x_{t+1}\|.
```

Recursing downwards gives $`\|x\|\le C(s,M)\sqrt\delta\,\|x\|`$. Thus for small enough fixed $`\delta`$ the intersection is zero. In each total size the dimension of the small-eigenvalue space is at most the codimension of the constraints. Taking the weighted sum, then the subsequence limit and $`M\to\infty`$, gives $`m\le\gamma_s`$.

For $`K_s\sim\mathrm{Bin}(s,p)`$, the coefficient ratio gives

```math
\gamma_s=\mathbb E\frac{[2K_s+1-s]_+}{K_s+1}
\longrightarrow\frac{[2p-1]_+}{p}.
```

This uses the law of large numbers and a ratio bounded by one. Since $`s`$ was arbitrary, $`p m\le[2p-1]_+`$, proving the required bound.

### 3. Finitely many positive limits leave mass spread over the tail

There are $`s\ge0`$ positive limits and the remaining squared mass tends to $`d\gt0`$. Again write $`L=J+T`$. The largest tail intensity tends to zero. For $`p\lt1/2`$ the diagonal commutator

```math
T^\dagger T-TT^\dagger
=\sum_{i\gt s}|v_i|^2(I-2N_i)
```

has mean tending to $`d(1-2p)`$ and variance $`4pq\sum_{i\gt s}|v_i|^4\to0`$ under $`\tau`$. Restrict the tail to basis vectors where the commutator is at least $`c^2=d(1-2p)/2`$. The excluded weighted dimension tends to zero. On this subspace $`\|T x_t\|\ge c\|x_t\|`$. Starting at $`x_{-1}=0`$ and reading the output at size $`t`$ on the first sites gives

```math
c\|x_t\|\le\sqrt\delta\,\|x\|+\|J\|\,\|x_{t-1}\|.
```

Now recurse upwards. Since $`s`$ is fixed and $`\|J\|`$ bounded, the same dimension argument gives $`m=0`$.

For $`p\gt1/2`$, complement all subsets. This exchanges $`L`$ with its adjoint for real coefficients and $`p`$ with $`q`$. The previous argument therefore gives zero limiting mass at zero for $`LL^\dagger`$. Each positive squared singular value occurs in adjacent levels of $`L^\dagger L`$ and $`LL^\dagger`$, with the output level weighted by $`p/q`$ times the input level. Hence

```math
\tau(\mathbf{1}_{LL^\dagger\gt\delta})
=\frac pq\,\tau(\mathbf{1}_{L^\dagger L\gt\delta}).
```

Taking limits gives $`m=1-q/p`$. As in the second case, $`p m\le[2p-1]_+`$.

This proves the uniform bound away from $`p=1/2`$. At half transmission one can start at any $`p'\gt1/2`$ and independently thin the observed counts by retaining each with probability $`1/(2p')`$. This is allowed randomized processing and reproduces both laws at half transmission. Let $`p'`$ decrease to $`1/2`$ and use continuity of $`B`$. The endpoints are immediate from identical vacuum outputs at zero and the probability bound one at unit transmission.

## Consequence for broadly mixed inputs

Suppose the largest normalized intensity across all nonzero output rows tends to zero. For example, each row of an $`n`$-port Fourier network has normalized intensities $`1/n`$. For every sequence of tests with vanishing false alarms,

```math
\limsup\mathbb E_1 g\le [2p-1]_+.
```

Indeed, every selected row falls under the third case above with $`s=0`$ and $`d=1`$. Combining its bound on $`p m`$ with row averaging proves the assertion away from half transmission. Independent thinning gives the same bound at half transmission by continuity. **At or below half transmission the power must vanish**, while a paired array retains power $`p^2/2`$.

Merely having nonzero entries everywhere would be insufficient here. At each even size perturb the paired unitary by an arbitrarily small generic rotation so that every entry becomes nonzero. Probabilities at fixed size are continuous in that rotation. One may therefore keep the same paired coincidence rule and choose the perturbation to change each hypothesis's alarm probability by less than $`1/n`$. Those networks have vanishing false alarms but retain the paired limit.
