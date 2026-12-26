# Reproducing the numerical checks

Run the following commands from this directory with Python 3.10 or later and NumPy installed. The four scripts are deterministic, read no external data and write no files. A failed comparison raises an exception.

```sh
python3 -B check_blocks.py
python3 -B check_exponent.py
python3 -B check_rotations.py
python3 -B check_routing.py
```

## All wires arrive

[check_rotations.py](check_rotations.py) tests the [rotation bound](../science/rotation-bound.md) and the [norm witness](../science/flat-witness.md). It computes the axial phase coefficients, reconstructs planar Gram matrices by the signed number-state expansion, and checks the Fourier witness on growing squares. The limiting witness at spin fraction one half is $`9/8`$. These tests check constants and signs. The uniform error bound and the conversion to a flat spin input require the proofs.

For the conditional output states and a physical qubit calculation, see the [recovery checks](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/c4856041e455de0734dd0d52b2a1a5086fe675b5/verification/README.md).

## Hidden correct slots

[check_routing.py](check_routing.py) enumerates all six permutations of three qubits, retaining the spin-one-half inputs and the complete Choi reference. It checks that the replacement comparison holds at factor nine and fails at half that factor. The script then constructs the Choi state directly from the flip and replacement maps. It compares the [directional determinant](../science/routing.md) with matrices at 61 inclinations and three azimuths. It finds the transition by bisecting the smallest eigenvalue at the pole. At 45% it checks that a pure replacement at the pole fails the test even though the radius $`3/4`$ passes.

For each Pauli axis and one to three qubits the script integrates both the Gaussian measurement and its rotation representation with 48-point Gauss–Hermite quadrature. It checks the Choi eigenvalues after normalization by the physical noise. Finally it enumerates all nonempty subsets of five sites and verifies the sampling variance identities as operator equalities, so the input need not be a product.

```text
Entropy radius 0.5139922924, critical fraction 0.4808940482
Smallest normalized Choi eigenvalue sampled 0.68831248
All five-qubit subset operator identities passed.
```

The sampled eigenvalue concerns these finite tests only. The proof gives a uniform positive bound by averaging paired rotations over a shrinking interval. The [entropy argument](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) and [yield constructions](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md) cover the remaining steps.

## Physical qubit matrices

[check_blocks.py](check_blocks.py) tests the [channel decomposition](../science/channel.md), [partial transpose](../science/blocks.md) and [two-level filter](../science/filter.md). It enumerates $`1\le n\le6`$, every input spin $`a`$ and every loss count $`0\le k\le n`$. In this script integer labels `p` and `r` stand for $`2a`$ and $`2b`$.

For the input spin $`a`$, the probe is a singlet between a reference and the symmetric space of $`2a`$ physical qubits. The other qubits form local singlets in pairs. The script enumerates all $`n!`$ permutations of the transmitted qubits, traces out the final $`k`$ in each ordering and averages the density matrices. It recovers survivor spin spaces by diagonalizing the physical total-spin operator and applying the lowering operator.

For every output spin $`b`$, including zero-weight sectors, it compares the observed probability with the multiplicity formula. For positive weights it also checks the full conditional density matrix against $`W/Z`$ and diagonalizes its partial transpose to test

```math
\|\rho_{ab}^{T_B}\|_1
=\max\left\{1,\frac{a+b+1}{k/2+1}\right\}.
```

For $`k\ge2`$ and $`a+b\gt k/2`$, it applies the projected rotation and diagonal filter to the physical block. The test includes the factor for summing over all first-party outcomes. It checks the exact gain $`p(F-1/2)`$, the success probability bound and the Bell fidelity bound.

### A rank-eight encoding

A separate test sends three qubits maximally entangled with an eight-dimensional reference, together with two fixed ancillas in the state

```math
|0\rangle\otimes
\frac{\sqrt3\,|0\rangle+\mathrm i|1\rangle}{2}.
```

This five-qubit code space changes under permutations. Its input spin weights are $`(9/32,1/2,7/32)`$ in increasing spin order. To predict its output, the script resolves the input amplitudes into spin copies. For each copy, let $`C`$ be its matrix of amplitudes with reference rows and spin columns, and let $`S_a`$ be the normalized spin-singlet matrix. The reference map

```math
M=(2a+1) C S_a^\dagger
```

satisfies $`M S_a=C`$. For each surviving spin the script sums the predicted contributions

```math
p(b\mid a)(M\otimes I)\rho_{ab}(M^\dagger\otimes I)
```

over input copies. It compares each resulting **unnormalized reference–spin matrix** with the direct permutation average. This checks the sector weights and the complex off-diagonal entries together. The absolute tolerance for the physical checks is $`10^{-9}`$.

Expected output from the first script is

```text
Physical checks passed for 99 supported blocks and 23 filters.
Rank-8 encoding passed for 12 output sectors.
Input spin weights (1/2, 3/2, 5/2) = (9/32, 1/2, 7/32).
```

## Fixed loss fraction

[check_exponent.py](check_exponent.py) compares the [closed formula](../science/exponent.md) with a numerical search over both coordinates. The formula uses bisection to find the stationary point and invert $`I`$. The search independently evaluates the binary entropy in bits and minimizes

```math
\begin{aligned}
H_{q,\rho}(x,y)
&=(1-q)I\left(\frac{y}{1-q}\right)\\
&\quad+qI\left(\frac{x-y}{q}\right)\\
&\quad-\min\{\rho,I(x)\}.
\end{aligned}
```

The first grid covers the entire closed feasible region. At each $`x`$ its vertical slice is

```math
\begin{aligned}
\max(0,2q-1)&\le x\le1,\\
|x-q|&\le y\le\min(x+q,1-q).
\end{aligned}
```

The search uses twelve successive $`129\times129`$ grids. It refines the horizontal interval around the best point on every pass and keeps the full vertical slices for the first three passes. It allows interior points throughout.

Nine loss fractions from $`0.05`$ through $`0.95`$ are each tested at six purity budgets, including both transition points. The additional example at $`q=1/2`$, $`\rho=0.075`$ has a strictly positive exponent. The two calculations must agree to $`10^{-10}`$ in the objective and, below threshold, to $`2\times10^{-7}`$ in both coordinates. Above threshold the minimum need not be unique.

Expected output from the second script is shown below. The last digits can vary with floating-point arithmetic.

```text
Two-dimensional search passed for 55 parameter pairs.
Purity threshold at q = 0.5: 0.08170416594551
q = 0.5, rho = 0.075
  Formula minimizer: x = 0.3196208494, y = 0.1803791506
  Formula exponent:  0.00136024736545
  Grid exponent:     0.00136024736545
```

The finite checks test specific matrix identities and numerical minima. The proofs in the linked sections establish the asymptotic conclusions. In particular the grid search alone gives no certified global bound, and neither script computes optimal distillable entanglement by simulating many batches.
