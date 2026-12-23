# How many clean slots keep the yield positive?

In the [batch model](channel.md) let $`D=D(n,k,r)`$ be the optimum two-way ebits per batch. The [partial transpose](blocks.md) yields no usable contribution for $`a+b\le k/2`$. The [filter](filter.md) gives a uniform positive rate whenever this sum exceeds the boundary by a fixed factor. How often can an encoder reach such spins?

## The threshold theorem

Assume $`k/\sqrt n\to\infty`$ and $`k/n\to q\in[0,1)`$. Use binary entropy $`h_2`$ in bits with $`0\log_2 0=0`$. Define

```math
\begin{aligned}
q_n&=k/n,\quad x_n=q_n/(2-q_n),\\
I(x)&=1-h_2((1-x)/2),\\
r_*(n,k)&=n I(x_n).
\end{aligned}
```

For integer budgets $`0\le r\le n`$ the following statements hold.

* If $`\limsup r/r_*\le 1`$, then $`D\to0`$.
* If $`\liminf r/r_*\gt 1`$, then $`\liminf D\gt0`$.

For fixed limiting loss fraction $`0\lt q\lt1`$, the critical fraction is $`1-h_2(1/(2-q))`$. At half loss this is about 0.0817042. For $`\sqrt n\ll k\ll n`$, Taylor expansion gives

```math
r_*(n,k)\sim\frac{k^2}{8n\ln 2}.
```

A finite batch below threshold can still provide distillable entanglement. At equality the limiting yield vanishes although its exponential decay rate is zero.

## Survivor spin follows input spin

Put $`f=1-k/n`$ and $`K=k/2`$. Uniformly in input spin $`a`$, the [branching law](channel.md) satisfies

```math
\Pr\{|b-fa|\ge t\mid a\}
\le 2(n+1)e^{-2t^2/k}\qquad(k\gt0).
```

Indeed, the telescoping multiplicities give $`Z_{ab}\le\binom{k}{k/2+a-b}`$. Bound the numerator multiplicity by its leading binomial and the denominator below by its leading binomial divided by $`n+1`$. This gives

```math
p(b\mid a)\le(n+1)
\frac{\binom{n-k}{(n-k)/2+b}\binom k{k/2+a-b}}
{\binom n{n/2+a}} .
```

The quotient is the probability of $`k/2+a-b`$ successes when drawing $`k`$ items without replacement from $`n`$ items with $`n/2+a`$ successes. The deviation from the mean is $`fa-b`$. Summing distinct terms and applying [Hoeffding's inequality](../references/RELATED_WORK.md) proves the bound. A deviation of any fixed positive multiple of $`k`$ costs exponentially small probability in $`k`$ even after multiplication by powers of $`n`$ in this regime.

The typical input spin at the boundary is consequently

```math
a_*=\frac{K}{1+f}=\frac{nx_n}{2}.
```

## A tail estimate without a logarithmic penalty

Under the maximally mixed spin law $`\pi_n`$ let $`J`$ be the spin and $`M_z`$ its magnetic number. Given $`J`$, the magnetic number is uniform from $`-J`$ to $`J`$ in unit steps. Unconditionally it is the sum of $`n`$ independent fair signs of magnitude $`1/2`$. For $`u\gt 0`$ and $`0\lt\eta\lt1`$,

```math
\begin{aligned}
\Pr(M_z\ge u)&\le\Pr(J\ge u),\\
\Pr(J\ge u)&\le(4/\eta)\Pr(M_z\ge(1-\eta)u).
\end{aligned}
```

Indeed at least an $`\eta/4`$ fraction of magnetic numbers lie in the top interval of length $`\eta J`$ when $`J\ge1/2`$. The binomial Chernoff bound gives $`\Pr(M_z\ge u)\le 2^{-n I(2u/n)}`$ up to $`u=n/2`$, and the probability is zero above it.

For any fixed $`c\gt0`$ with $`\lim c x_n\lt1`$, we claim

```math
-\log_2\Pr(J\ge c a_*)=
nI(c x_n)+o(r_*).
```

To obtain the Chernoff bound, apply Markov’s inequality to $`e^{t M_z}`$ whose mean is $`\cosh(t/2)^n`$, then minimize over positive $`t`$. At an interior cutoff the minimizing value satisfies $`\tanh(t/2)=2u/n`$. For the upper probability estimate take fixed $`\eta`$ first, then send it to zero. Indeed, $`I(c x_n)/I(x_n)`$ tends to $`I(c x)/I(x)`$ for $`x=q/(2-q)\gt0`$, and to $`c^2`$ for $`x=0`$.

For the lower probability estimate tilt the signs so that $`M_z`$ has mean $`u+\sqrt n`$, with $`u=c a_*`$. Variance at most $`n/4`$ puts at least $`3/4`$ of the tilted probability between $`u`$ and $`u+2\sqrt n`$. At the tilted mean the log likelihood ratio of tilted to fair, in bits, is $`nI(2(u+\sqrt n)/n)`$. As a function of magnetic number it is affine with slope

```math
\log_2\frac{1+z}{1-z},
\qquad z=2(u+\sqrt n)/n .
```

Since $`z`$ stays below one by a fixed margin, this slope is $`O(z)`$. Throughout this interval the log ratio is at most $`nI(2u/n)+O(1+u/\sqrt n)`$. The error is $`o(r_*)`$ since $`k/\sqrt n\to\infty`$ and $`r_*`$ is of order $`k^2/n`$. Changing measure proves the claim. A single spin can lose a polynomial factor in dimension. The whole tail avoids that problem even when $`r_*`$ grows more slowly than $`\log n`$.

## Converse, including the boundary

Take fixed small $`\epsilon\gt0`$ and set $`u=(1+\epsilon)a_*`$, so $`\lim 2u/n\lt1`$. Choose $`\eta`$ with $`(1-\eta)(1+\epsilon)\gt1`$. For $`v\ge u`$ up to the maximum spin the rank cap and magnetic tail give

```math
\Pr_{\rm enc}(a\ge v)
\le (4/\eta)\,2^{r-nI(2(1-\eta)v/n)}.
```

When $`\limsup r/r_*\le1`$, the exponent at $`u`$ is at most $`-\gamma r_*`$ for some fixed $`\gamma\gt0`$ eventually. As $`v`$ increases the cost grows at least linearly with slope bounded below by a positive constant times $`k/n`$, by convexity and $`I'(z)\ge z/\ln 2`$ for positive $`z`$. Integrating the bound gives

```math
\frac{\mathbb E_{\rm enc}(a-u)_+}{k}
=O\left(\frac{n}{k^2}2^{-\gamma r_*}\right)=o(1).
```

This integration avoids a spurious factor $`n/k`$ from charging all rare events at maximum spin. The survivor tail gives $`\mathbb E|b-fa|/k=o(1)`$ uniformly by splitting at any fixed multiple of $`k`$ and then shrinking that multiple. Since

```math
(a+b-K)_+\le
\epsilon K+(1+f)(a-u)_+ + |b-fa|,
```

the [upper bound on yield](channel.md) satisfies $`\limsup \sup_p G_p\le\epsilon`$. Sending $`\epsilon`$ to zero proves the converse.

## Achievability

If $`\liminf r/r_*\gt 1`$, choose a fixed $`\epsilon\gt0`$ small enough that $`nI((1+\epsilon)x_n)`$ is below the budget by a fixed multiple of $`r_*`$ eventually. Set

```math
s=\min\{r,n-\lceil\log_2(2(n+1))\rceil\}.
```

The cap preserves a strict margin because $`q\lt1`$ and $`\epsilon`$ is sufficiently small. Select all spin copies with $`a\ge(1+\epsilon)a_*`$. Their total dimension divided by the source rank is

```math
2^s\Pr_{\pi_n}\{J\ge(1+\epsilon)a_*\}\to\infty .
```

[Whole-copy packing](channel.md) puts at least half the probability in these copies. Except with uniformly vanishing probability, $`b\ge fa-\epsilon K/2`$. Therefore $`a+b\ge(1+\epsilon/2)K`$ on that event. The fixed-gap filter, recurrence and hashing give a positive constant per original batch after charging all failures. This proves the theorem.

## Decay when the loss fraction tends to zero

Assume now $`\sqrt n\ll k\ll n`$ and $`r/r_*\to\lambda`$ finite. In natural logarithms,

```math
\boxed{\lim_{n\to\infty}-\frac n{k^2}\ln D
=\frac{(1-\lambda)_+}{8}.}
```

Write $`S=k^2/n`$. For the lower bound on yield, repeat the packing argument for any fixed excess $`\epsilon`$. The selected probability is at least

```math
\tfrac12\min\{1,2^s\Pr(J\ge(1+\epsilon)a_*)\}.
```

Here $`s=r`$ eventually. The remaining conditional success and rate have a positive lower bound depending only on $`\epsilon`$. Thus the limsup of the negative log divided by $`S`$ is at most $`((1+\epsilon)^2-\lambda)_+/8`$.

For the converse use $`u=(1-\epsilon)a_*`$ with $`0\lt\epsilon\lt1`$. Below $`u`$ a positive excess requires a survivor deviation at least $`\epsilon K`$, costing $`\exp[-\Omega(k)]`$ even including the largest possible spin factor and polynomial prefactors. Since $`k/S\to\infty`$, it is negligible on this scale. Above $`u`$, use $`b\le a+K`$ to bound the numerator in $`G_p`$ by $`2a`$. Its contribution is at most twice $`u\Pr(a\ge u)+\mathbb E(a-u)_+`$ divided by $`K+1`$. The same integrated tail bound as before gives, for fixed $`\eta`$,

```math
\begin{aligned}
G_p &\le e^{-\Omega(k)}+ O(1+1/S)\,2^{r-nI(z_n)},\\
z_n&=(1-\eta)(1-\epsilon)x_n .
\end{aligned}
```

For $`\lambda\lt1`$ choose $`\eta,\epsilon`$ small, use $`D\le\sup_p G_p/\ln2`$ and send both to zero. For $`\lambda\ge1`$, $`D=O(1)`$ for bounded $`\lambda`$ by the same tail integration at a sufficiently large fixed multiple of $`a_*`$ and the bound $`b\le a+K`$. Thus the liminf is at least zero. This proves the boxed limit.

[Next · How the exponent changes at fixed loss](exponent.md)
