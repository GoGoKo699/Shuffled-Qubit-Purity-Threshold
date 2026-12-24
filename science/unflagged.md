# When all the qubits arrive

Each qubit is independently flipped by $`Z`$ with probability $`1/8`$ and then replaced by $`I_2/2`$ with probability $`1/5`$, independently of the flip. The link delivers every wire in a fresh, uniformly random order. It reveals neither the permutation nor any error locations. Identical local noise commutes with the shuffle. Measuring the output spin is still allowed.

We use the [same source and rate convention](channel.md) as for particle loss. Alice has $`n`$ travellers, at most $`r`$ clean zeros and otherwise halves of ideal Bell pairs. She retains the other halves and applies a unitary to the travellers alone. There is no pre-shared entanglement. The laboratories may use a common basis, arbitrary local operations and two-way classical communication after delivery. At fixed batch size they process many independent preparations, aiming at a fixed number of Bell pairs with error tending to zero. Every failed trial counts. The clean allowance applies to each preparation separately.

This combines the purity constraint with the [unflagged noise model](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/cafe68e2df0e763baccfb05178787e08ddd66d27/science/recovery.md) of Anonymous Bell Distillation. That result gives extinction for this fixed replacement probability without clean slots. Here the encoder can choose a spin and a polarization.

## The threshold and a sharp upper bound

Let $`D_{n,r}`$ denote optimal distillable ebits per supplied batch. For $`r/n\to\rho`$ define the increasing cost function on $`[0,1]`$, its inverse at the budget, and the critical fraction by

```math
\begin{aligned}
I(s)&=1-h_2((1+s)/2),\\
s_\rho&=I^{-1}(\rho),\\
\rho_c&=I(4/9)\\
      &=1-h_2(13/18).
\end{aligned}
```

Binary entropy is in bits. The critical fraction is about **14.759482%**. Equality belongs to the vanishing-yield regime.

* If $`\rho\le\rho_c`$, then $`D_{n,r}\to0`$.
* If $`\rho\gt\rho_c`$, then $`\liminf_n D_{n,r}\gt0`$.

For each delivered state, take the base-two logarithm of the trace norm of its partial transpose. Let $`E_{n,r}`$ be the supremum of this **logarithmic negativity** over permitted encoders. Its limit is

```math
\lim_{n\to\infty} E_{n,r}
=\log_2\max\{1,9s_\rho/4\}.
```

This quantity bounds the rate from above. The exact positive distillation rate remains open.

## Which spins can the encoder afford?

With $`r'`$ zeros the travelling marginal is $`P/M`$, where $`P`$ is a rank-$`M`$ projector and $`M=2^{n-r'}`$. Every such support is accessible by extending a basis map to a unitary. The [shuffle reduction](channel.md) removes coherences between input spins and decouples each multiplicity register even from the reference. A spin $`j`$ has dimension $`2j+1`$ and multiplicity

```math
m_n(j)=\frac{2j+1}{n/2+j+1}
  \binom n{n/2-j}.
```

Use $`j=n/2,n/2-1,\ldots`$ down to zero or one half. For $`s_j=2j/n`$, the probability of that spin satisfies

```math
\begin{aligned}
p_j&\le 2^{r-n}(2j+1)m_n(j)\\
   &\le (n+1)2^{r-nI(s_j)}.
\end{aligned}
```

The first inequality bounds the trace of the sector projector against $`P/M`$ by its dimension divided by $`M`$. The second uses the entropy bound on a binomial coefficient. Thus every fixed excess above $`s_\rho`$ has exponentially small total probability. Conversely the lower binomial bound, within a factor $`n+1`$ of the entropy estimate, gives

```math
m_n(j)=2^{n(1-I(s_j))+O(\log n)}.
```

Fix $`0\lt s\lt s_\rho`$. Choose $`I(s)\lt\rho'\lt\rho`$, take $`r'=\lfloor n\rho'\rfloor`$ and round $`sn/2`$ to the nearest allowed spin. For every fixed power of two $`d`$, there are eventually at least $`M/d`$ multiplicity labels and at least $`d`$ spin levels. Use the same $`d`$-dimensional spin subspace on each of those labels. The input then factors into a maximally entangled spin pair of dimension $`d`$ and a maximally entangled label pair. Discarding the label after the shuffle leaves the desired spin input on every trial.

## Recovery from two levels

Choose $`d=2`$ and the two highest magnetic levels along $`+x`$. Bob measures his spin $`\ell`$ and retains its highest two levels in the same direction, rejecting $`\ell=0`$ and every unsuccessful projection. The [full recovery calculation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/c4856041e455de0734dd0d52b2a1a5086fe675b5/science/polarized.md) derives the limiting matrix by rotation inversion and sums over the physical spin probabilities. These are pooled results before additional filtering. The minor is divided by the square of the unnormalized $`00`$ population.

| $`s`$ | Success | Bell fidelity | Transposed minor |
| ---: | ---: | ---: | ---: |
| $`2/5`$ | 0.653953 | 0.479748 | $`171/3424`$ |
| $`4/9`$ | 0.675932 | 0.499348 | $`0`$ |
| $`1/2`$ | 0.699623 | 0.522206 | $`-153/2744`$ |

To see why the minor matters, divide the pooled state by its $`00`$ population and denote the $`01,10,11`$ populations by $`b,d,w`$ respectively, reusing $`d`$ here as a population. The real $`00,11`$ coherence $`h`$ is positive. In the limit

```math
bd-h^2=
-\frac{9(9s-4)(9s+4)}
       {8(3s+2)(31s+9)}.
```

The coherence moves into the middle block on partial transposition. The unfiltered fidelity exceeds one half only when $`2h\gt b+d`$. For example, at $`s=0.445`$ it is about $`0.499585`$. Since $`0\lt b\le d`$, Alice may apply the successful Kraus operator $`\mathrm{diag}(1,t)`$ with $`t=\sqrt{b/d}`$. This balances the two middle populations. The resulting fidelity is

```math
F=\frac12+\frac{th-b}{1+2b+t^2w}.
```

It exceeds one half exactly when the minor is negative. The example now gives $`0.500235`$. For any fixed $`4/9\lt s\lt s_\rho`$ the success probability and fidelity advantage stay bounded away from zero for large batches.

Twirling and a fixed number of [recurrence rounds followed by hashing](filter.md) then give positive yield. In detail, from Bell weights $`(f,u,u,u)`$ with $`u=(1-f)/3`$ one round keeps a fraction $`P/2`$ and updates the fidelity by

```math
\begin{aligned}
P&=(f+u)^2+4u^2,\\
f'&=(f^2+u^2)/P,\\
f'-f&=\frac{(1-f)(4f-1)(2f-1)}{9P}.
\end{aligned}
```

Retwirl after each round. Any fixed starting advantage reaches fidelity at least $`0.9`$ in finitely many rounds, where hashing gives over $`0.37`$ ebits per survivor. Taking quotas slightly below the success frequencies and supplying a dummy output on shortage makes the requested output length fixed with vanishing error in the many-batch limit.

## Why spin-dependent decoding cannot move the boundary

A finite batch may contain useful spins even when the pooled test fails. The [uniform rotation bound](rotation-bound.md) retains Bob's entire direct sum of spins. It bounds the partial transpose norm in each input spin by $`\max\{1,9s_j/4\}+o(1)`$, uniformly over input states, reference dimensions and spins. Convexity therefore gives

```math
\begin{aligned}
\|\omega_{AB}^{T_B}\|_1
&\le \sum_j p_j\max\{1,9s_j/4\}\\
&\quad+o(1).
\end{aligned}
```

Split the sum at $`s_\rho+\delta`$ for a fixed positive $`\delta`$, use the exponential tail, then let $`\delta`$ decrease to zero. This gives the claimed upper bound even for sequences approaching the critical fraction from above.

For $`N`$ independent batches and a Bell target of rank $`K`$, the squared overlap is at most

```math
\frac{\|\omega_{AB}^{T_B}\|_1^N}{K}.
```

Indeed, conjugating Bob's local Kraus operators gives a trace-preserving protocol on the transposed input. Trace norm contracts on Hermitian matrices, the initial norm multiplies, and the transposed target is swap divided by $`K`$. Taking logarithms proves extinction through equality.

Trace one supplies the matching lower bound on the norm through the threshold. Above it, the [flat input construction](flat-witness.md) reaches the limiting norm by using larger spin subspaces. The two-level protocol already settles which budgets have positive distillable yield.

[Science guide](README.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
