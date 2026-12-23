# The source, the shuffle and the surviving spins

## What the sender can change

Alice prepares $`n-s`$ standard Bell pairs locally. She retains one half of each as a reference and places the other halves alongside $`s`$ qubits in $`|0\rangle`$. She may choose any integer $`0\le s\le r\le n`$ and any unitary on the **travelling** register of $`n`$ qubits. No other register participates in that unitary. The channel applies a uniform random permutation, traces out the last $`k`$ outputs and delivers the other $`m=n-k`$ to Bob. Neither party learns the permutation or the lost identities. The parties know $`n,k`$ and the encoding. There is no auxiliary link, pre-shared entanglement or helper.

Repeat independently with the same preparation, fresh shuffle and fixed loss count. After reception the parties may use arbitrary local quantum operations, local ancillas and unlimited two-way classical communication (LOCC) across all repetitions. For $`B`$ batches require a fixed output approaching $`\lfloor B R\rfloor`$ Bell pairs in fidelity as $`B\to\infty`$. Every batch counts, including failed filters. A rate is achievable if the squared overlap with that target tends to one. Let $`D(n,k,r)`$ be the supremum of achievable $`R`$ over encoders. Rates are ebits **per batch**. Large-system limits come afterwards.

A pure slot replaces a potential Bell half. Pooling clean slots across batches, resetting the travelling register during encoding or acting jointly on it and the retained reference would change the budget. We assume ideal, unconstrained local control and a common basis. There is no claim of small circuit depth or bounded decoding memory.

The travelling marginal has the form $`P/M`$ where $`P`$ is a rank-$`M`$ orthogonal projector and $`M=2^{n-s}`$. Conversely, every such subspace is available. Map the occupied computational basis to an orthonormal basis of the chosen subspace and extend to a unitary. The reference purifies the resulting flat state. This equivalence is why a dimension count can give an operational result.

## The exact channel reduction

Use the qubit Schur decomposition

```math
\begin{aligned}
(\mathbb C^2)^{\otimes N}
&=\bigoplus_j V_j\otimes M_{N,j},\\
\dim V_j&=2j+1,\\
m_N(j)=\dim M_{N,j}
&=\binom N{N/2-j}-\binom N{N/2-j-1}.
\end{aligned}
```

Here $`j=N/2,N/2-1,\ldots`$ down to zero or one half. Off this lattice the multiplicity is zero. Counting states with magnetic number $`j`$ and subtracting the count with number $`j+1`$ gives the last line. The empty register has one spin-zero state.

Joint rotations act on $`V_j`$. Permutations act irreducibly and inequivalently on the different multiplicity spaces. Hence the shuffle removes coherences between input spins $`a`$ and replaces each multiplicity by its maximally mixed state, decoupled even from the reference. Tracing out the original multiplicity leaves the spin and its reference correlations intact within that branch. This follows by averaging the permutation representation and applying Schur's lemma to each matrix element on the reference.

Write $`p_a`$ for the sector probabilities and $`\pi_n(a)`$ for the maximally mixed ones. Taking the trace against the sector projector gives

```math
\begin{aligned}
\pi_n(a)&=2^{-n}(2a+1)m_n(a),\\
p_a&\le\min\{1,2^r\pi_n(a)\}.
\end{aligned}
```

This bound also applies to encoders using coherences between spin sectors.

## Branching under particle loss

Decompose the remaining and lost registers separately, with spins $`b`$ and $`t`$. The product $`V_b\otimes V_t`$ contains one copy of $`V_a`$ exactly when the triangle inequalities and parity hold. In the input multiplicity this gives $`m_m(b)m_k(t)`$ copies. Thus, writing $`A=a+b`$, $`d=|a-b|`$ and $`K=k/2`$,

```math
\begin{aligned}
Z_{ab}&=\sum_{t=d}^A m_k(t),\\
p(b\mid a)&=\frac{m_m(b)Z_{ab}}{m_n(a)} .
\end{aligned}
```

In sums over spins use unit steps on the allowed lattice. This law is independent of the encoded state inside $`V_a`$. Given $`a,b`$, the surviving multiplicity is maximally mixed and independent. Bob can measure $`b`$ without disturbing the spin. The hidden label $`t`$ is averaged with weights $`m_k(t)/Z_{ab}`$.

To identify the conditional channel, feed half a maximally entangled state on $`V_a`$ into it. Choose a local basis on the reference so the pair is a spin singlet. For fixed $`t`$, the isometric coupling into $`V_b\otimes V_t`$ is rotation equivariant. The pure state of reference, surviving spin and lost spin is therefore a singlet. To couple to zero with the lost spin, the first two systems must carry spin $`t`$. Tracing out the lost spin leaves the normalized projector on that unique representation. The resulting conditional Choi state, up to the reference basis change, is

```math
\rho_{ab}=\frac{1}{Z_{ab}}\sum_{t=d}^A
             \frac{m_k(t)}{2t+1}\Pi_t^{ab}.
```

The difference between learning and averaging $`t`$ matters. One must perform the average **before** evaluating the recoverable entanglement.

## An upper bound valid for every encoder

For a converse Alice may simulate the shuffle by measuring the spin sector, dropping the multiplicity and sampling the above value of $`b`$. The remaining conditional channel is covariant for spin $`a`$ at the input and spin $`b`$ at the output. It can be simulated by LOCC consuming one $`\rho_{ab}`$. Here is the [irreducible teleportation argument](../references/RELATED_WORK.md).

Undo the reference basis change in the resource so its reference is in standard Choi coordinates. With $`h=2a+1`$ let $`|\Phi_h\rangle`$ be the standard normalized maximally entangled vector. The projectors onto $`(U_a(g)\otimes I)|\Phi_h\rangle`$, multiplied by $`h^2`$ and integrated against normalized Haar measure, sum to the identity by irreducibility. Alice measures this POVM on the input and the Choi reference. Contraction with the Bell vector produces the channel applied to the input conjugated by $`U_a(g)^\dagger`$. Bob corrects with $`U_b(g)`$. This identity holds with an untouched external reference. A finite weighted ensemble giving the same identity exists by convexity in finite dimension.

In this simulation the state on Alice's side before resource consumption is local. LOCC cannot increase the partial transpose trace norm, since conjugating Bob’s Kraus operators gives another trace-preserving channel on the transposed operator. By convexity, the output norm is bounded by the average of the resource norms. On $`B`$ copies this bound is raised to the power $`B`$ by multiplicativity. The overlap with a Bell target of rank $`L`$ is at most the resulting norm divided by $`L`$, by the transposed swap identity. Taking logs and using the [exact block norm](blocks.md) gives

```math
\begin{aligned}
D(n,k,r)&\le \sup_{p}\log_2(1+G_p),\\
G_p&=\mathbb E_p\frac{(a+b-K)_+}{K+1}.
\end{aligned}
```

The supremum may range over **all** probability laws satisfying the sector bound, always using the physical conditional law of $`b`$. Here $`u_+=\max\{u,0\}`$. The norm is averaged before taking the logarithm. This argument requires no conjecture about additivity of distillable entanglement.

## Packing whole spin spaces

Select any collection of copies of spin spaces, with total dimension $`L`$. Each copy uses one multiplicity basis vector. If $`M\ge2(n+1)`$, an encoder can place at least a fraction

```math
\frac12\min\{1,L/M\}
```

of its probability in complete selected copies. Use all if they fit. Otherwise take copies in sequence until the next would overflow. Each has size at most $`n+1`$, so the selected dimension is at least $`M/2`$. Fill any remainder with orthogonal basis states. The extension to a unitary described above uses the sender's prescribed $`n`$ wires only.

Alice can read the selected copy label or the filler flag on her reference after transmission. Within each complete copy the reference is maximally entangled with the spin before the channel. Bob measures $`b`$ and announces it. The parties obtain exactly the resource used in the converse, with known $`a,b`$. The [filter](filter.md) converts a fixed excess of $`a+b`$ above $`K`$ into a uniform positive yield. Filler and unsuccessful trials count in the rate. Using less than the full clean budget keeps $`M`$ large when necessary.

[Next · Partial transpose of a spin block](blocks.md)
