# Partial transpose of a spin block

Fix a nonzero block from [the sector decomposition](channel.md). Write $`V_a`$ and $`V_b`$ for the two local spin spaces and set

```math
A=a+b,\qquad d=|a-b|,\qquad K=k/2.
```

The total spins $`t=d,d+1,\ldots,A`$ occur once each in $`V_a\otimes V_b`$. Let $`\Pi_t`$ denote the corresponding projections. The multiplicity of spin $`t`$ in $`k`$ qubits is

```math
m_k(t)=\binom{k}{K-t}-\binom{k}{K-t-1},
```

where a binomial coefficient vanishes for a lower index outside $`\{0,\ldots,k\}`$. Put

```math
\begin{aligned}
W&=\sum_{t=d}^A\frac{m_k(t)}{2t+1}\Pi_t,\\
Z&=\mathrm{Tr}\,W=\sum_{t=d}^A m_k(t),\\
\rho_{ab}&=W/Z.
\end{aligned}
```

Here and below the sums advance by one. The condition $`Z\gt 0`$ says exactly that $`d\le K`$ and $`K-d`$ is an integer. In particular, if $`A\gt K`$ then $`K`$ itself occurs among the total spins.

**Proposition.** The trace norm after partial transpose on Bob is

```math
\boxed{\displaystyle
\|\rho_{ab}^{T_B}\|_1
=\max\left\{1,\frac{A+1}{K+1}\right\}.}
```

## A recurrence before partial transpose

Let $`S_i,T_i`$ be the Cartesian spin generators on Alice and Bob, respectively, in units with $`\hbar=1`$. Write $`J_i=S_i+T_i`$ and $`J^2=\sum_i J_i^2`$. On spin $`t`$, the eigenvalues of $`J^2`$ and $`W`$ are $`t(t+1)`$ and $`w_t=m_k(t)/(2t+1)`$. For $`t\le K`$,

```math
w_t=\frac{k!}{(K-t)!(K+t+1)!}.
```

For $`t\gt K`$ we have $`w_t=0`$. Thus for every adjacent pair $`t-1,t`$,

```math
(K+1-t)w_{t-1}=(K+1+t)w_t.
```

This includes the cutoff $`t=K+1`$, where both sides vanish.

The operators $`S_i`$ connect only spins differing by at most one. Indeed, $`S_i`$ transform as a vector under joint rotations, so the map $`e_i\otimes v\mapsto S_i v`$ intertwines $`V_1\otimes V_t`$ with the joint representation. The assertion follows by adding spin one to spin $`t`$.

Moreover, for every adjacent pair at least one $`\Pi_t S_i\Pi_{t-1}`$ is nonzero. Otherwise the sum of the spin spaces below $`t`$ would be invariant under all $`S_i`$ and all $`J_i`$, hence also under all $`T_i`$. This contradicts irreducibility under independent local rotations. In fact, any nonzero invariant subspace contains a joint eigenvector of $`S_z,T_z`$, and the two sets of raising and lowering operators then generate the whole product basis.

With $`\{P,Q\}=PQ+QP`$, the scalar recurrence therefore gives

```math
(K+1)[S_i,W]
+\tfrac12\{[S_i,J^2],W\}=0.
```

To check it, project on spin $`t`$ from the left and $`t-1`$ from the right. The coefficient of $`\Pi_t S_i\Pi_{t-1}`$ is

```math
(K+1)(w_{t-1}-w_t)-t(w_{t-1}+w_t).
```

The reverse matrix element follows by taking adjoints. The diagonal blocks vanish, and the selection rule excludes all other pairs.

## Reversing Bob’s spin

Take the transpose in Bob’s standard magnetic basis and conjugate by a rotation through $`\pi`$ about his $`y`$ axis. Denote the resulting linear map by $`\Theta`$ and put $`Y=\Theta(W)`$. Explicitly,

```math
\begin{aligned}
R&=\exp(-\mathrm i\pi T_y),\\
Y&=R W^{T_B}R^\dagger,
\end{aligned}
```

where the identity on Alice is implicit. Thus $`\mathrm{Tr}\,Y=Z`$ and $`\|Y\|_1=\|W^{T_B}\|_1`$. On Bob’s factor the transpose reverses product order and changes the sign of $`T_y`$ alone. The rotation changes the signs of $`T_x,T_z`$, so $`\Theta(T_i)=-T_i`$ for all three components. Consequently

```math
\begin{aligned}
\Theta([S_i,W])&=[S_i,Y],\\
\Theta([T_i,W])&=[T_i,Y].
\end{aligned}
```

Since $`[J_i,W]=0`$, also $`[J_i,Y]=0`$. Multiplicity one gives $`Y=\sum_{t=d}^A\mu_t\Pi_t`$ with real $`\mu_t`$.

The reversal of product order contributes one extra commutator. To track it, set

```math
\begin{aligned}
X_i&=\sum_{j,\ell}\epsilon_{ij\ell}S_jT_\ell,\\
[S_i,J^2]&=-2\mathrm i X_i.
\end{aligned}
```

For each product in the sum,

```math
\begin{aligned}
\Theta(\{S_jT_\ell,W\})
&=-S_jYT_\ell-T_\ell YS_j\\
&=-\{S_jT_\ell,Y\}\\
&\quad+[S_j,[T_\ell,Y]].
\end{aligned}
```

Now $`[T_\ell,Y]=-[S_\ell,Y]`$. Antisymmetry and the spin commutation relations give

```math
\begin{aligned}
&\sum_{j,\ell}\epsilon_{ij\ell}[S_j,[S_\ell,Y]]\\
&=\tfrac12\sum_{j,\ell}\epsilon_{ij\ell}[[S_j,S_\ell],Y]\\
&=\mathrm i[S_i,Y].
\end{aligned}
```

Combining these identities gives

```math
\Theta(\{X_i,W\})=-\{X_i,Y\}-\mathrm i[S_i,Y].
```

In the operator recurrence the anticommutator term is $`-\mathrm i\{X_i,W\}`$. Its image therefore contributes $`-\,[S_i,Y]`$ in addition to $`\mathrm i\{X_i,Y\}`$, leaving

```math
K[S_i,Y]-\tfrac12\{[S_i,J^2],Y\}=0.
```

Projecting onto each adjacent pair and using the nonzero coupling proved above gives, for $`d\lt t\le A`$,

```math
\boxed{(K+t)\mu_{t-1}=(K-t)\mu_t.}
```

## Summing the spectrum

If $`A\le K`$, the downward recurrence has nonnegative multipliers. Since $`\mathrm{Tr}\,Y=Z\gt 0`$, the top eigenvalue is positive and every eigenvalue is nonnegative. This includes $`A=K`$, where any lower eigenvalues vanish, and $`A=d`$, where there is only one spin. The normalized trace norm is one.

Suppose $`A\gt K`$. If $`d\lt K`$, the step at $`t=K`$ sets $`\mu_{K-1}=0`$ and all remaining lower eigenvalues vanish. When $`d=K`$ there are no lower terms. Above $`K`$ the sign alternates at every step.

For the signed sum put $`F_t=(K+t+1)\mu_t`$. At the lower endpoint $`F_K=(2K+1)\mu_K`$. For $`t\gt K`$,

```math
\begin{aligned}
F_t-F_{t-1}
&=(K+t+1)\mu_t\\
&\quad-(K-t)\mu_t\\
&=(2t+1)\mu_t.
\end{aligned}
```

Thus the multiplicities telescope to give

```math
\begin{aligned}
Z&=F_K+\sum_{t=K+1}^A(F_t-F_{t-1})\\
&=F_A=(K+A+1)\mu_A.
\end{aligned}
```

In particular $`\mu_A\gt 0`$. For the absolute sum set

```math
G_t=\frac{(K+t+1)(t+1)}{K+1}|\mu_t|.
```

Now $`G_K=(2K+1)|\mu_K|`$. For $`t\gt K`$ the absolute recurrence reads $`(K+t)|\mu_{t-1}|=(t-K)|\mu_t|`$. Therefore

```math
\begin{aligned}
G_t-G_{t-1}
&=\frac{(K+t+1)(t+1)}{K+1}|\mu_t|\\
&\quad-\frac{t(t-K)}{K+1}|\mu_t|\\
&=(2t+1)|\mu_t|.
\end{aligned}
```

The second telescoping sum gives

```math
\begin{aligned}
\|Y\|_1
&=G_K+\sum_{t=K+1}^A(G_t-G_{t-1})\\
&=G_A=\frac{A+1}{K+1}Z.
\end{aligned}
```

Dividing by $`Z`$ proves the proposition. Both sums include the endpoint $`K=0`$ without a division by $`K`$. In that case $`a=b`$ and the formula gives $`2a+1`$, as expected for a pure spin singlet.

## Consequences for distillation

For $`A\le K`$ the partial transpose is positive (PPT). Tensor products preserve this property. So does every branch of local operations and classical communication, because partial transposition replaces Bob’s local Kraus operators by their complex conjugates. A PPT output $`\sigma`$ has overlap at most $`1/D`$ with a maximally entangled state of dimension $`D`$ on each side. Indeed, the partial transpose of its target projector $`\Phi_D`$ is the swap $`F`$ divided by $`D`$, so

```math
\mathrm{Tr}(\Phi_D\sigma)
=\frac{\mathrm{Tr}(F\sigma^{T_B})}{D}
\le\frac1D.
```

Even a single Bell pair cannot be approached with fidelity tending to one. The block therefore has zero distillable entanglement.

For $`A\gt K`$, the two highest spins satisfy

```math
\begin{aligned}
\mu_A/Z&=1/(K+A+1),\\
\mu_{A-1}/\mu_A&=-(A-K)/(A+K).
\end{aligned}
```

An eigenvector for the negative eigenvalue $`\mu_{A-1}`$ is the highest weight vector of spin $`A-1`$. Writing $`|r,s\rangle`$ for $`|a,a-r\rangle\otimes|b,b-s\rangle`$, it is

```math
\frac{\sqrt b\,|1,0\rangle-\sqrt a\,|0,1\rangle}
{\sqrt A}.
```

The joint raising operator annihilates this vector, and both coefficients are nonzero since $`A\gt K\ge d`$. It has Schmidt rank two. Undoing Bob’s rotation gives a witness for the ordinary partial transpose. The [local filter](filter.md) uses these two levels on each side to obtain a quantitative distillation bound.
