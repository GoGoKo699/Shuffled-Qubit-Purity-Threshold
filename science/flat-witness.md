# Attaining the bound with a flat travelling marginal

The [uniform converse](rotation-bound.md) gives an upper bound on logarithmic negativity. We show that the bound is sharp even under the [unitary-only preparation constraint](unflagged.md). The construction first attains a large transpose norm with a convenient reference, then replaces its Schmidt coefficients by equal ones. That last step is needed because a unitary on the travellers preserves the input spectrum.

Assume $`s_\rho\gt4/9`$ and fix $`4/9\lt s\lt s_\rho`$. Take allowed spins with $`2j/n\to s`$ and put $`t=9s/4`$. We use the matrices $`D,W,R`$ and the kernel $`H_j`$ of the [rotation proof](rotation-bound.md).

## A test on a square

Let $`Q`$ be a square centered at the origin in the plane, of area $`S`$. For $`z=(z_1,z_2)`$ define

```math
\begin{aligned}
X_z&=D^{-1/2}(0,z_1,z_2)^T,\\
g_z&=\exp(i\,\sigma\cdot X_z/\sqrt n),\\
\psi_z&=W(g_z)^*|j,+x\rangle.
\end{aligned}
```

The pole vector is the highest weight vector along $`+x`$. Consider the unit vector function $`z\mapsto\psi_z/\sqrt S`$ on $`L^2(Q)\otimes V_j`$. Its reference is convenient for computing integrals. Its Schmidt rank is at most $`2j+1`$, so the reference and the test below can be compressed to the finite Schmidt support without changing their pairing.

Use Lebesgue measure on $`Q`$ and $`z\wedge z'=z_1z'_2-z_2z'_1`$. The test on reference and output has kernel

```math
\frac{t}{2\pi}e^{it z\wedge z'}R(g_z^{-1}g_{z'}).
```

The representation factor equals $`R(g_z)^* R(g_{z'})`$. Removing these pointwise unitaries leaves the compression to $`Q`$ of a scaled two-dimensional Fourier transform with a quarter-turn of the coordinates. Its norm is at most one by Plancherel, with the prefactor accounting for the dilation by $`t`$ in two dimensions.

Pair the test with the output after partial time reversal. The dual sends the representation factor to $`F_j(g_z^{-1}g_{z'})`$, so the spin matrix element is

```math
\langle j,+x|H_j(g_z,g_{z'})|j,+x\rangle .
```

For fixed $`Q`$ it converges uniformly to

```math
e^{-|z-z'|^2/2-it z\wedge z'}.
```

Indeed the scalar part tends to the real Gaussian. The residual fundamental rotation has logarithm $`-i\,\sigma\cdot v/n+O_Q(n^{-3/2})`$, where

```math
\begin{aligned}
v&=(A+\mathrm{cof}(A))(X_z\times X_{z'}),\\
v_x&=(9/4)z\wedge z'.
\end{aligned}
```

The spin-$`1/2`$ expectation at the pole is $`1-i v_x/n+O_Q(n^{-3/2})`$. Raising it to the power $`2j`$ gives the stated phase. This sign is what allows the phase of the test to cancel.

By trace duality the norm of the partially transposed output is at least the absolute test expectation. The expectation tends to

```math
\frac{t}{2\pi S}
 \int_{Q\times Q} e^{-|z-z'|^2/2}\,dz\,dz'.
```

As the square grows this quantity tends to $`t`$. For any fixed displacement the overlap area of the square and its translate, divided by $`S`$, tends to one. The Gaussian is integrable with integral $`2\pi`$, so dominated convergence applies.

## Why the spectrum becomes flat

Let $`d`$ run through powers of two and set $`S=\pi d/s`$. Take $`n\to\infty`$ at fixed $`d`$ first, then $`d\to\infty`$. The marginal on the input spin is

```math
\rho_Q=\frac1S\int_Q|\psi_z\rangle\langle\psi_z|\,dz.
```

We need both an upper bound on its largest eigenvalue and a lower bound on its purity. Together these ensure that much of the trace cannot sit on a long tail of tiny eigenvalues.

### Area controls the largest eigenvalue

The coherent direction $`u(z)`$ of $`\psi_z`$ is obtained by acting on the pole with $`k_-(g_z)^{-1}`$. In the tangent plane its first-order displacement is a quarter-turn up to sign of $`2B_\perp z/\sqrt n`$, where

```math
B_\perp=\mathrm{diag}(3/4,4/3).
```

The factor two comes from the Bloch rotation angle of a Pauli exponential. The remaining factors come from $`AD^{-1/2}`$ restricted to the transverse plane. The determinant of $`B_\perp`$ is one.

On each fixed square, the tangent projection scaled by $`\sqrt n/2`$ converges in value and first derivatives to this invertible linear map up to rotation. It is injective for large $`n`$. In fact the error has Lipschitz constant below the smallest singular value of the limiting map, by integration along each line segment in the square. The directions stay in one hemisphere, and the ratio of surface area to tangent projection area tends uniformly to one. The surface-area Jacobian is therefore $`(4/n)(1+o(1))`$.

Integrating the coherent projectors over the full sphere in surface area gives $`4\pi I/(2j+1)`$ by rotation invariance and trace. Positivity bounds the integral over the image of our square by the full integral. Changing variables gives

```math
\begin{aligned}
\|\rho_Q\|&\le\frac{n(1+o(1))}{4S}
                  \frac{4\pi}{2j+1}\\
           &=\frac{1+o(1)}d.
\end{aligned}
```

### Overlaps control the purity

Two spin coherent vectors along $`u,v`$ have squared overlap $`((1+u\cdot v)/2)^{2j}`$, by taking tensor powers of the spin-$`1/2`$ vectors. For $`u(z),u(z')`$ it tends to

```math
e^{-s|B_\perp(z-z')|^2}.
```

Indeed $`(1+u\cdot v)/2=1-|u-v|^2/4`$, and the tangent calculation gives the first nonzero term of the squared distance. Integrating the squared overlap against $`dz\,dz'/S^2`$ gives $`\mathrm{Tr}(\rho_Q^2)`$. The same growing-square argument as for the test yields

```math
\begin{aligned}
&\lim_{d\to\infty}\lim_{n\to\infty}
 d\,\mathrm{Tr}(\rho_Q^2)\\
&\quad=\frac s\pi\int_{\mathbb R^2}
 e^{-s|B_\perp z|^2}\,dz=1.
\end{aligned}
```

## Replacing the Schmidt coefficients

Order the eigenvalues $`\lambda_i`$ of $`\rho_Q`$ decreasingly and write the cap as $`(1+\epsilon_n)/d`$ with $`\epsilon_n\ge0`$ tending to zero for fixed $`d`$. The dot product of this list with any probability vector obeying the cap is maximized by filling the largest entries first. That maximizing vector uses at most $`d`$ entries. Taking the original list itself as an admissible vector shows

```math
\sum_{i\le d}\lambda_i
 \ge\frac{d\,\mathrm{Tr}(\rho_Q^2)}{1+\epsilon_n}.
```

For fixed $`d`$ and sufficiently large $`n`$ the spin has at least $`d`$ dimensions. Replace the probe by the equal superposition of its top $`d`$ Schmidt pairs, extending bases if needed. Its overlap with the original is

```math
\sum_{i\le d}\sqrt{\lambda_i/d}
\ge\frac{\sum_{i\le d}\lambda_i}{\sqrt{1+\epsilon_n}}.
```

This tends to one in the stated order of limits. For two pure states with overlap $`a`$ the trace norm of their difference is $`2\sqrt{1-|a|^2}`$. The [uniform bound](rotation-bound.md) multiplies that difference by at most $`\max\{1,9s_j/4\}+o(1)`$ after the channel and partial time reversal, including the reference. Thus the same test approaches $`t`$ on the flat input.

## Returning to the travelling register

For every fixed $`d`$, the [multiplicity construction](unflagged.md) realizes this flat spin input for all sufficiently large $`n`$. A reference basis change is local. No additional clean slots or selection on a rare branch are needed. Given a target accuracy one can first choose a sufficiently large fixed square and then use the construction for all sufficiently large batch sizes.

Finally let $`s`$ approach $`s_\rho`$ from below. Together with the uniform upper bound this gives the exact limiting optimal logarithmic negativity

```math
\log_2\max\{1,9s_\rho/4\}.
```

For $`s_\rho\le4/9`$ the matching lower bound follows from trace one. The Fourier test establishes a trace norm. The [two-level recovery](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/376f9e5c49564f12ed6e20b9a70b6d77d2bd57c4/science/polarized.md) gives the operational positive-rate protocol.

[Threshold theorem](unflagged.md) · [Science guide](README.md)
