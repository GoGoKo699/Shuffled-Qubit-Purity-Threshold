# How much polarization can hidden routing exploit?

At a budget of one clean qubit in five, **45% hidden pins still give only a bounded number of ebits per batch**. The distinction is between a fixed positive yield and a yield that grows with the number of travellers. A bound excluding only a positive rate per wire would leave that question open.

## Model and result

Alice sends $`n`$ qubits, using $`r'\le\lfloor n/5\rfloor`$ clean zeros and otherwise halves of Bell pairs. Her unitary acts on the travellers alone. She keeps the other halves. A uniform hidden subset of $`k=\lceil fn\rceil`$ slots stays fixed. The other $`m=n-k`$ slots receive a uniform permutation, which can have additional fixed points. Each wire independently suffers a $`Z`$ flip with probability $`1/8`$ and then unflagged replacement by $`I_2/2`$ with probability $`1/5`$. The resulting channel $`\mathcal N`$ has Pauli multipliers $`(3/5,3/5,4/5)`$. It commutes with routing when applied on every wire.

The draws are fresh on independent preparations. For each fixed $`n`$ take the many-batch limit with two-way local operations and classical communication after delivery. Count all supplied batches, including failures. Let $`D_n(f)`$ be the optimal yield in ebits per batch. For fixed $`0\le f\le1`$, define

```math
\begin{aligned}
I(s)&=1-h_2((1+s)/2),\\
I(s_*)&=1/5,\quad 0\lt s_*\lt1,\\
g_f(s)&=(1-4f/5)^2-(6f/5)^2\\
&\quad -(4(1-f)s/5)^2.
\end{aligned}
```

Here $`h_2`$ is binary entropy in bits. The unique zero of $`g_f(s_*)`$ in $`f\in[0,1]`$ is $`f_*`$. Indeed the function starts positive, finishes negative and has negative derivative throughout. Numerically $`s_*\simeq0.5139922924`$ and $`f_*\simeq0.4808940482`$. The result is

```math
D_n(f)=
\begin{cases}
\Theta(1), & f\le f_*,\\
\Theta(n), & f\gt f_*.
\end{cases}
```

The exact yield within these bounds remains open. The rounding and fixed-$`f`$ convention matter. This statement makes no claim about sequences approaching the transition from above.

* Here we prove the polarization bounds with Alice's reference present and explain why an auxiliary measurement costs only a constant in the converse.
* [Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) bounds the relative entropy of the measured output to a separable state. It keeps the pin count exact and permits a joint decoder.
* [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md) gives the lower bounds. Bob can always reshuffle deliberately. Above the transition, Alice can reserve Bell signals and polarize the remaining travellers.

## First test on the shuffled complement

The [flat-rank constraint](unflagged.md) gives the travelling marginal $`P/2^{n-r'}`$ for a projector $`P`$ of rank $`2^{n-r'}`$. For **each** fixed pin set with complement $`C`$, partial trace gives

```math
\rho_C\le 2^{r'-m} I_C.
```

The spin-$`j`$ projector on $`m`$ qubits has rank at most $`(m+1)\binom{m}{m/2-j}`$. This follows by subtracting neighboring magnetic-level counts to find the spin multiplicity and then multiplying by $`2j+1`$. Thus for $`m\ge1`$ and $`0\le a\le1`$,

```math
\Pr(2j/m\gt a)
\le (m+1)^2\,2^{r'-mI(a)}.
```

At $`f=9/20`$ the choice $`a=3/4`$ gives exponential decay. The exponent in this upper bound per supplied wire tends to $`(11/20)I(3/4)-1/5\simeq0.05104`$ in bits.

The probability calculation uses only the marginal. The conclusion holds on the joint state. Twirling the complement kills coherences between different spins, leaves the spin factors intact and replaces their multiplicity factors by maximally mixed states. This follows from Schur's lemma applied entry by entry against **both** the reference and the pinned inputs. The high-spin part is therefore a positive summand of the indicated trace. Within a retained spin the mean Pauli vector has length at most $`2j/m`$, by testing its component along every unit direction.

This argument controls collective polarization. A single labelled qubit in the input can still be pure. Even a low-spin shuffled state can have correlations with Alice. Replacing it by independent qubits for free would lose those correlations.

### A restricted comparison that preserves the reference

There is a direct completely positive comparison at this first cutoff. It also shows where a polynomial cost enters. Retain only spins with $`s_j=2j/m\le3/4`$. For each such spin put $`d=2j+1`$, $`l=m/2-j`$ and $`h=d\binom{m}{l}/(m-l+1)`$. The twirl restricted to that input block passes the spin and discards and refills the multiplicity. Its unnormalized Choi matrix, up to reordering, is

```math
|\Gamma_d\rangle\langle\Gamma_d|
\otimes I_h\otimes I_h/h,
\qquad
|\Gamma_d\rangle=\sum_{i=1}^d |ii\rangle .
```

It has norm $`d/h`$. Compare with replacement of the whole complement by $`Q_j`$, the uniform directional average of $`\tau_{s_j e}^{\otimes m}`$ over unit vectors $`e`$, where $`\tau_u=(I_2+u\cdot\sigma)/2`$. This state is scalar on each spin block by rotation and permutation symmetry. Its spin-$`j`$ weight $`p_j`$ includes the highest magnetic level in all $`h`$ copies. Thus

```math
\begin{aligned}
p_j&\ge h(1-l/m)^{m-l}(l/m)^l\\
&\ge \frac{d}{(m-l+1)(m+1)}.
\end{aligned}
```

The first line uses the common eigenvalue at magnetic weight $`l`$ inside the spin block in the polarization basis. For the second, $`l`$ is a mode of the binomial distribution with success probability $`l/m`$. Its probability is at least $`1/(m+1)`$.

The replacement Choi matrix is $`I_{\mathrm{in}}\otimes Q_j`$, scalar $`p_j/(dh)`$ on the relevant output block. Multiplying it by $`d^2/p_j`$ dominates the restricted twirl Choi matrix. Summing over spins shows that the retained twirl is dominated in completely positive order by $`(m+1)^5`$ times replacement with the uniform mixture of these $`Q_j`$. Tensoring with the identity on pins and the reference preserves this order. This adapts the [full-twirl comparison](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/90085aa49e6fdf6ff8159196ad33426b2143ce39/science/converse.md) with the replacement radii restricted by the source.

This comparison pays a logarithmic cost in bits. We next remove that cost using the physical noise and a common estimate. The new argument treats the whole state, including its spin tail.

## The effective channel in every direction

For a Bloch vector $`u`$ let $`\tau_u=(I_2+u\cdot\sigma)/2`$. The comparison channel is

```math
\mathcal E_{f,u}(X)
=\mathcal N\big(fX+(1-f)\mathrm{Tr}(X)\tau_u\big).
```

For a qubit channel the normalized Choi state is separable exactly when its partial transpose is positive, and separability is equivalent to breaking entanglement with every reference. See the [channel test](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/main/science/model.md). Axial symmetry allows $`u_y=0`$ after rotation. Write

```math
\begin{aligned}
a&=3f/5,\qquad b=4f/5,\\
x&=3(1-f)u_x/5,\\
z&=4(1-f)u_z/5,\quad w=x^2+z^2.
\end{aligned}
```

Four times the partially transposed Choi state is

```math
\begin{pmatrix}
1+b+z & x & 0 & 0\\
x & 1-b-z & 2a & 0\\
0 & 2a & 1-b+z & x\\
0 & 0 & x & 1+b-z
\end{pmatrix}.
```

Expanding its determinant gives

```math
\begin{aligned}
(1-b^2-w)^2
&-4a^2(1+b)^2\\
&-4(b^2-a^2)z^2.
\end{aligned}
```

For $`|u|\le s`$ we have $`w\le[4(1-f)s/5]^2`$ and $`1-b^2-w\gt0`$. Both $`w`$ and $`z^2`$ attain their maxima at the pole. There the determinant is $`[(1+b)^2-w]g_f(s)`$. If $`g_f(s)\gt0`$, the matrix is positive definite at the pole and cannot acquire a zero eigenvalue anywhere in the connected ball. Equality follows by continuity from smaller $`f`$. A strictly negative value gives a negative eigenvalue at the pole.

For $`f=9/20`$ and $`s=3/4`$, the middle two-by-two determinant at the pole is $`91/10000`$. Every direction passes. Extending this test to every possible replacement state would fail, since $`g_{9/20}(1)=-0.0756`$. The smaller radius $`s_*`$ needed at the sharp transition requires the randomness of the pin locations.

## A common estimate before the pins are chosen

We need one estimate $`u`$ common to all pin sets. Otherwise the comparison channel could carry information about the hidden set. The following measurement is a proof device. Its results are integrated out and neither laboratory receives a record.

Write $`S_a=n^{-1}\sum_{i=1}^n\sigma_a^{(i)}`$ for $`a\in\{x,y,z\}`$. Apply three Gaussian measurements successively in that order, with Kraus densities

```math
K_a(t)=
\left(\frac{n}{2\pi}\right)^{1/4}
\exp\big[-n(tI-S_a)^2/4\big].
```

In an eigenbasis of $`S_a`$, integration gives $`\int K_a(t)^2\,dt=I`$ and mean squared residual $`I/n`$ for $`S_a-tI`$. On forgetting the result, a matrix entry between eigenvalues $`v,v'`$ is multiplied by $`e^{-n(v-v')^2/8}`$. Thus the unconditioned channel $`\mathcal D_a`$ is the average of conjugations by

```math
U_\theta^{\otimes n},\quad
U_\theta=e^{i\theta\sigma_a},\qquad
\theta\sim\mathcal N(0,1/(4n)).
```

Here the last expression denotes a real Gaussian distribution. Let $`t=(t_x,t_y,t_z)`$ be the outcomes and $`\eta_t`$ the normalized conditional input including the reference. When bounding the earlier residuals, average the later outcomes. A rotation through parameter $`\theta`$ changes any $`S_a`$ by at most $`2|\theta|`$ in operator norm. The operator inequality $`(A+B)^2\le2A^2+2B^2`$ for Hermitian matrices sends a residual bound $`B_0/n`$ to $`(2B_0+2)/n`$ at each later measurement. Hence

```math
\mathbb E_t\sum_a
\mathrm{Tr}\,\eta_t(S_a-t_a I)^2
\le (10+4+1)/n.
```

### Clipping exactly at the entropy radius

Every $`K_a(t)`$ commutes with total spin squared. Averaging the outcomes preserves the original spin distribution. Apply the rank estimate above to the full input of size $`n`$. With $`v_j=2j/n`$ and $`d=I'(s_*)\gt0`$, convexity gives, for $`0\le h\le1-s_*`$,

```math
\Pr(v_j\gt s_*+h)
\le\min\{1,(n+1)^2 2^{-ndh}\}.
```

Taking $`h=4\log_2(n+1)/(nd)`$ for large $`n`$ bounds the expected squared excess by $`h^2+(n+1)^{-2}=O(1/n)`$. This step uses the stated per-preparation budget. The conditional states need not have flat spectra.

Let $`v(t)`$ be the vector of conditional means of the three $`S_a`$. The component along any unit direction is at most $`v_j`$ on spin $`j`$. Consequently $`|v(t)|\le\mathbb E[v_j\mid t]`$. Jensen's inequality bounds the average squared distance of $`v(t)`$ to the ball of radius $`s_*`$ by the expected squared spin excess. The residual estimate bounds $`\mathbb E|t-v(t)|^2`$ by $`15/n`$. Projecting $`t`$ onto this ball gives $`u=u(t)`$ with $`\mathbb E|t-u|^2=O(1/n)`$. Applying the squared-sum inequality again yields

```math
\mathbb E_t\sum_a
\mathrm{Tr}\,\eta_t(S_a-u_a I)^2
=O(1/n).
```

No fixed enlargement of the ball is needed. This is why the conclusion includes $`f=f_*`$.

### Passing to any number of shuffled sites

Choose the pins uniformly and uniformly order the complement. Any designated $`L`$ of the ordered complement sites, for $`1\le L\le m`$, form a uniform $`L`$-subset $`T`$ of all inputs upon averaging the pins. Put $`S_{a,T}=L^{-1}\sum_{i\in T}\sigma_a^{(i)}`$. For $`n\ge2`$ the inclusion probabilities of one and two distinct indices give

```math
\begin{aligned}
\mathbb E_T S_{a,T}&=S_a,\\
\mathbb E_T(S_{a,T}-S_a)^2
&=\frac{n-L}{L(n-1)}(I-S_a^2).
\end{aligned}
```

The variance vanishes for the sole subset at $`n=1`$. The estimate precedes the pin choice, so the mixed term has zero mean. We obtain uniformly in the encoder and in $`L`$

```math
\mathbb E_{t,T}\sum_a
\mathrm{Tr}\,\eta_t(S_{a,T}-u_a I)^2
\le C/L.
```

Equivalently one can keep the pinned inputs and reference, twirl the complement and test the first $`L`$ remaining sites. The average over pin sets is essential at the smaller radius. The [entropy argument](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) uses the bound for successive untouched sets. The replacement noise makes the accumulated cost bounded. Without that step, summing $`1/L`$ down to a single site would allow logarithmic growth.

## Returning to the actual channel

A measurement can destroy entanglement. A bound on its output needs a separate argument to control the original output. Here the local replacement makes the Choi matrix $`J=J(\mathcal N)`$ positive definite. For one of the three axes write

```math
X(\theta)=
J^{-1/2}J(\mathcal N\circ\mathrm{Ad}_{U_\theta})J^{-1/2},
```

where $`\mathrm{Ad}_U`$ denotes unitary conjugation. This is smooth near zero and $`X(0)=I`$. The linear terms cancel in $`X(\theta)^{1/2}X(-\theta)X(\theta)^{1/2}`$. A bounded second derivative on a small compact interval gives

```math
X(-\theta)\ge(1-c\theta^2) X(\theta)^{-1}.
```

Shrink the interval so the scalar is positive. Tensor the inequality and put $`Y=X(\theta)^{\otimes n}`$. Diagonalizing $`Y`$ gives

```math
\begin{aligned}
\frac{Y+X(-\theta)^{\otimes n}}2
&\ge\frac{Y+(1-c\theta^2)^n Y^{-1}}2\\
&\ge(1-c\theta^2)^{n/2} I.
\end{aligned}
```

Restrict to $`|\theta|\le b_0/\sqrt n`$ for a sufficiently small fixed $`b_0\gt0`$. This interval has constant Gaussian probability and the last scalar is bounded below uniformly in $`n`$. Averaging the two signs, discarding the positive contribution outside and undoing the Choi congruence prove, for some $`c_0\gt0`$ independent of $`n`$ and the axis,

```math
\mathcal N^{\otimes n}\circ\mathcal D_a
\succeq_{\mathrm{CP}} c_0\mathcal N^{\otimes n}.
```

This order means the difference is completely positive. Compose on the right with the earlier measurements and repeat for all three axes. Collective rotations commute with every routing permutation. Thus the delivered state $`\Omega`$ averaged over measurement outcomes dominates $`p\omega`$ for $`p=c_0^3\in(0,1)`$, where $`\omega`$ is the true delivered state, including Alice's full reference.

For any comparison state $`\zeta`$ with finite relative entropy, write $`\Omega=p\omega+(1-p)\xi`$. The entropy of this mixture exceeds the average entropy by at most the binary entropy of its label. Using base-two relative entropy gives

```math
pD(\omega\Vert\zeta)
\le D(\Omega\Vert\zeta)+h_2(p).
```

The companion proof constructs a separable $`\zeta`$ with $`D(\Omega\Vert\zeta)=O(1)`$ when $`f\le f_*`$. This inequality transfers its bound to the physical output before the many-batch limit. It neither assumes that the estimated state is a product nor gives the decoder an estimate.

[Finite checks](../verification/README.md) · [Full-shuffle model](unflagged.md) · [Learning guide](../learning/README.md)
