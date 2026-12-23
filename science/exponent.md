# Decay exponent at a fixed loss fraction

Below the [purity threshold](threshold.md), two events determine how often the parties can distill. The encoder must reach a sufficiently large input spin. Given that spin, the survivors must retain enough angular momentum. More clean qubits can increase the probability of the first event only up to one. This cap determines where the decay law departs from a straight line.

## Result

Let $`D(n,k,r)`$ be the optimal two-way yield in ebits per batch, with the many-batch limit taken first. Write $`q_n=k/n`$ and $`\rho_n=r/n`$. Assume $`q_n\to q\in(0,1)`$ and $`\rho_n\to\rho\in[0,1]`$. Use binary entropy in bits and define

```math
\begin{aligned}
I(x)&=1-h_2((1-x)/2),\qquad -1\le x\le 1,\\
x_*&=\frac{q}{2-q},\qquad \rho_*=I(x_*).
\end{aligned}
```

We use the increasing branch of $`I^{-1}`$ on $`[0,1]`$. For $`\max(0,2q-1)\le x\le x_*`$, set

```math
\begin{aligned}
u&=\frac{q-x}{1-q},\qquad v=\frac{2x-q}{q},\\
F_q(x)&=(1-q)I(u)+qI(v).
\end{aligned}
```

Let $`v_0`$ be the unique root in $`(0,1)`$ of

```math
q(1-v_0)(1+v_0^2)=4(1-q)v_0.
```

Put $`x_0=q(1+v_0)/2`$ and $`\rho_0=I(x_0)`$. Then $`0\lt\rho_0\lt\rho_*`$.

**Theorem.** The limit

```math
E(q,\rho)=\lim_{n\to\infty}-\frac1n\log_2 D(n,k,r)
```

exists and equals

```math
\boxed{
\begin{aligned}
E(q,\rho)&=F_q(w)-\min(\rho,\rho_*),\\
w&=\min\{x_*,\max\{x_0,I^{-1}(\rho)\}\}.
\end{aligned}}
```

For $`\rho\le\rho_0`$, each additional clean qubit reduces the leading negative log yield by one bit. Between $`\rho_0`$ and $`\rho_*`$, the optimal input spin increases with the budget. At and above $`\rho_*`$ the exponent is zero. At equality the yield still tends to zero by the threshold theorem.

For $`q_n`$ in any compact subinterval of $`(0,1)`$ and all $`0\le r\le n`$, the theorem has the uniform finite-size form

```math
-\log_2 D(n,k,r)=n E(q_n,\rho_n)+O(\log n).
```

## What it costs to reach a spin pair

Write $`a,b`$ for the input and surviving spins. For this calculation set $`x=2a/n`$ and $`y=2b/n`$. Use $`q,\rho`$ temporarily for the exact fractions $`q_n,\rho_n`$. A supported pair with a negative partial transpose satisfies

```math
\begin{aligned}
0\le x\le 1,\quad &0\le y\le 1-q,\\
|x-y|\le q,\quad &x+y\gt q.
\end{aligned}
```

The last inequality is the [block criterion](blocks.md). Denote this region with the last inequality relaxed to $`x+y\ge q`$ by $`\mathcal C_q`$. On the closed region define

```math
\begin{aligned}
J_q(x,y)&=(1-q)I\left(\frac y{1-q}\right)
             +qI\left(\frac{x-y}{q}\right),\\
H_{q,\rho}(x,y)&=J_q(x,y)-\min\{I(x),\rho\}.
\end{aligned}
```

Convexity gives $`J_q(x,y)\ge I(x)`$, since the weighted mean of the two arguments is $`x`$. Thus $`H_{q,\rho}`$ is nonnegative.

The [channel decomposition](channel.md) bounds the input probability of spin $`a`$ by

```math
B_a=\min\left\{1,\frac{(2a+1)m_n(a)}{2^{n-r}}\right\}.
```

The conditional probability of $`b`$ is the same for every encoder within spin $`a`$. For $`a+b\gt k/2`$ the multiplicities in $`Z`$ telescope, giving

```math
p(b\mid a)=\frac{m_{n-k}(b)}{m_n(a)}
                  \binom{k}{k/2-|a-b|}.
```

To estimate these probabilities uniformly, use

```math
\begin{aligned}
m_N(j)&=\frac{2j+1}{N/2+j+1}\binom{N}{N/2-j},\\
\frac{2^{N h_2(t/N)}}{N+1}
 &\le\binom Nt\le 2^{N h_2(t/N)}.
\end{aligned}
```

The binomial bounds follow because $`t`$ is a mode for $`N`$ Bernoulli draws with success probability $`t/N`$. Its probability lies between $`1/(N+1)`$ and one, including the deterministic endpoints. The multiplicity prefactor lies in the same range. Consequently,

```math
\begin{aligned}
-\log_2 B_a
 &=n\max\{I(x)-\rho,0\}+O(\log n),\\
-\log_2 p(b\mid a)
 &=n[J_q(x,y)-I(x)]+O(\log n).
\end{aligned}
```

Adding gives $`nH_{q,\rho}(x,y)+O(\log n)`$ for the negative log of $`B_a p(b\mid a)`$. The cap on $`B_a`$ is responsible for the minimum in $`H_{q,\rho}`$.

## From probabilities to the optimal yield

For any allowed encoder, the [simulation by spin blocks](channel.md) and [partial-transpose norm](blocks.md) bound the yield by

```math
\log_2\left(
1+\sum_{a+b\gt k/2}
 B_a p(b\mid a)\frac{a+b-k/2}{k/2+1}
\right).
```

Here the sum runs over supported pairs. The logarithm bounds collective distillation across all flags, even when protocols process different flags together. Its excess over zero is bounded by the sum divided by $`\ln 2`$. There are at most $`(n+1)^2`$ terms and the spin ratio is bounded for loss fractions bounded away from zero. This proves

```math
-\log_2 D(n,k,r)
\ge n\min_{\mathcal C_q}H_{q,\rho}-O(\log n).
```

For the reverse bound, fix any supported lattice pair with $`a+b\gt k/2`$. Choose

```math
s=\min\{r,n-\lceil\log_2(2(n+1))\rceil\}
```

for sufficiently large $`n`$. This keeps the source rank at least $`2(n+1)`$ while sacrificing at most $`O(\log n)`$ clean slots. Apply the [packing construction](channel.md) to the full collection of copies of spin $`a`$, of total rank $`L=(2a+1)m_n(a)`$. The probability of a successful input flag is at least

```math
\tfrac12\min\{1,L/2^{n-s}\}
\ge 2^{s-r-1}B_a .
```

Select the specified surviving spin $`b`$ with conditional probability $`p(b\mid a)`$. Even on the nearest allowed lattice point above the boundary, $`a+b-k/2`$ is a positive integer. Thus $`a+b\ge (1+1/n)k/2`$. In the [two-level distillation protocol](filter.md), take $`\delta=1/n`$. The initial fidelity excess is at least $`1/(24n)`$, so the protocol uses at most $`O(\log n)`$ recurrence rounds. Each retains at least a quarter of its inputs asymptotically. Including the initial filter and final hashing, the per-block yield is at least $`n^{-O(1)}`$.

The many-batch limit at fixed $`n`$ lets the parties count even exponentially rare flags at their actual frequencies. Charging every input batch therefore gives

```math
-\log_2 D(n,k,r)\le n H_{q,\rho}(x,y)+O(\log n).
```

It remains to minimize the continuous function and show that a strictly admissible lattice pair reaches its minimum to the required accuracy.

## Solving the minimization

For fixed $`x`$, the unconstrained minimum of $`J_q`$ in $`y`$ occurs at $`y=(1-q)x`$, where its two entropy arguments coincide. This point satisfies all constraints in $`\mathcal C_q`$ precisely when $`x\ge x_*`$. Over that range the cheapest choice is $`x=x_*`$, with cost $`\max\{\rho_*-\rho,0\}`$.

For $`x\lt x_*`$, the feasible interval in $`y`$ starts above the unconstrained minimum, so convexity selects $`y=q-x`$. Such a point exists exactly for $`x\ge\max(0,2q-1)`$ in this range. Including the common endpoint $`x_*`$, the remaining objective is

```math
F_q(x)-\min\{I(x),\rho\}.
```

The function $`F_q`$ is strictly convex. On the interior of the interval,

```math
\begin{aligned}
I'(z)&=\frac12\log_2\frac{1+z}{1-z},\\
F_q'(x)&=-I'(u)+2I'(v).
\end{aligned}
```

The derivative of $`F_q`$ tends to negative infinity at the left endpoint, where either $`v=-1`$ or $`u=1`$. At $`x_*`$ it equals $`I'(x_*)\gt 0`$. The unique stationary point therefore lies strictly inside. There $`I'(u)=2I'(v)`$ forces $`v\gt 0`$ and $`u=2v/(1+v^2)`$. Substitution gives the cubic in the theorem and $`x=x_0`$. Its left side decreases strictly on $`[0,1]`$ while the right side increases, proving uniqueness of the stated root.

To the left of $`x_*`$ the arguments satisfy $`v\lt x\lt u`$, so

```math
(F_q-I)'(x)=-I'(u)+2I'(v)-I'(x)\lt 0 .
```

Thus where $`I(x)\le\rho`$ the objective decreases up to the largest allowed $`x`$ in that part. Where $`I(x)\ge\rho`$ it is $`F_q(x)-\rho`$, minimized as close as possible to $`x_0`$ on that interval. Combining the cases gives the stated $`w`$. Since $`F_q(x_*)=I(x_*)`$, this also covers the optimum for $`x\ge x_*`$. For $`\rho\lt\rho_*`$ the minimum is strictly positive because $`J_q=I(x)`$ would require $`x\ge x_*`$ and hence $`I(x)\gt\rho`$.

### Rounding the optimal pair

The minimizing pair $`(w,q-w)`$ lies on the line $`x+y=q`$, which itself gives no negative partial transpose. Round $`nw/2`$ and $`n(q-w)/2`$ **strictly upward** to the next spin in the respective input and survivor grids. Each spin increases by at most one. Indeed, for $`x_0\le w\le x_*`$ we have

```math
0\lt w\lt 1,\qquad
0\lt q-w\lt 1-q,\qquad |2w-q|\lt q.
```

The margins here are uniform for $`q`$ in a compact subinterval of $`(0,1)`$, by continuity of $`x_0`$ and $`x_*`$. The parity of each grid ensures $`k/2-|a-b|`$ is an integer. For all large $`n`$ this gives a supported pair strictly above the line. All entropy arguments stay in a compact subset of $`(-1,1)`$, so the rounding changes $`H_{q,\rho}`$ by $`O(1/n)`$ even at the switch in the minimum.

Applying the achievable bound to this pair proves the finite-size estimate. Restoring $`q_n,\rho_n`$ and using continuity of the formula for $`E`$ gives the limit, including $`\rho=0`$ and $`\rho=1`$.

## Why simple subtraction fails

For $`q=1/2`$ the formulas give the following values, rounded to nine decimal places.

| Quantity | Value |
| --- | ---: |
| $`x_0`$ | 0.301695874 |
| $`\rho_0`$ | 0.066691505 |
| $`E(1/2,0)=F_{1/2}(x_0)`$ | 0.073857003 |
| $`\rho_*`$ | 0.081704166 |

The estimate $`\max\{E(q,0)-\rho,0\}`$ would predict a zero exponent at $`\rho=0.075`$. At this budget the bound on the probability of reaching $`x_0`$ has already saturated. The optimizer moves to $`w=I^{-1}(0.075)\approx0.319620849`$, giving

```math
E(1/2,0.075)\approx0.001360247\gt 0 .
```

The yield therefore still decays exponentially.

## Approach to the threshold

Near $`\rho_*`$ from below, $`E(q,\rho)=(F_q-I)(I^{-1}(\rho))`$. At $`x_*`$, both $`F_q-I`$ and its first derivative vanish. With $`\epsilon=\rho_*-\rho\gt 0`$, Taylor expansion gives

```math
\begin{aligned}
E(q,\rho)&=c_q\epsilon^2+O(\epsilon^3),\\
c_q&=\frac{I''(x_*)}{2I'(x_*)^2}
\left(\frac{1}{1-q}+\frac4q-1\right)\gt 0 .
\end{aligned}
```

Equality of the limiting fractions alone does not prescribe a universal power law. For example, take $`k=\lfloor qn\rfloor`$ and round $`r`$ to the nearest integer to $`n(\rho_*-1/\ln n)`$. Then the finite-size estimate gives

```math
-\log_2 D(n,k,r)=(c_q+o(1))\,n/(\ln n)^2.
```

For $`r`$ nearest to $`n\rho_*`$ instead, the same estimate gives $`-\log_2 D(n,k,r)=O(\log n)`$. In both sequences the yield vanishes and its exponent is zero.
