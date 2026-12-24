# A bound that retains every output spin

A successful projection at one pole gives a lower bound on the yield. To exclude better encoders we need a bound that is uniform over the whole input spin space. In the [unflagged model](unflagged.md), Bob's spin can carry information about the input. The proof below includes every spin and allows a different test in each output block.

## The exact rotation formula

Write $`V_j`$ for the spin-$`j`$ space and $`U_j`$ for its rotation representation. After the shuffle and identical local noise, each output multiplicity register is independently maximally mixed conditional on its spin. This follows from permutation invariance, including on matrix entries against the reference. Discarding and locally restoring these registers preserves the partial transpose norm. Let $`\Phi_j`$ denote the channel from $`V_j`$ to Bob's direct sum of spin blocks. Each output block includes its probability.

Use $`G=\mathrm{SU}(2)`$ with probability Haar measure. For $`g=u_0 I_2+i u\cdot\sigma`$, the real coordinates satisfy $`u_0^2+|u|^2=1`$ and $`\sigma`$ is the ordered Pauli triple. The flip attenuates the transverse components by $`3/4`$. Replacement attenuates all components by $`4/5`$. Put

```math
\begin{aligned}
A&=\mathrm{diag}(3/5,3/5,4/5),\\
D&=I_3-A^2,\\
d(g)&=\sqrt{1-u^TDu},\\
k_\pm(g)&=\frac{u_0I_2\pm i(Au)\cdot\sigma}{d(g)}.
\end{aligned}
```

The single-site dual sends $`g`$ to $`d(g)k_+(g)`$. Take its tensor power and restrict to input spin $`j`$. For the direct sum over physical output spins,

```math
\begin{aligned}
R(g)&=\bigoplus_\ell U_\ell(g),\\
\Phi_j^*(R(g))&=d(g)^n U_j(k_+(g)).
\end{aligned}
```

On each output block let $`\Theta`$ transpose in the usual magnetic basis and conjugate by a rotation through $`\pi`$ about $`y`$. This sends the spin generators to their negatives and $`U_\ell(g)`$ to $`U_\ell(g^{-1})`$. It is self-adjoint for the trace pairing and changes the transposed matrix only by a local unitary. Thus

```math
\begin{aligned}
T_j&=(\Theta\Phi_j)^*,\\
W(g)&=U_j(k_-(g)),\\
F_j(g)&=T_j(R(g))=d(g)^nW(g).
\end{aligned}
```

The completely bounded norm $`\|T_j\|_{\rm cb}`$ is the supremum of the operator norms of $`\mathrm{id}_q\otimes T_j`$ with both matrix spaces in operator norm, over all finite $`q`$. By trace duality it bounds the trace norm after partial transposition for every input state with a reference. We prove, uniformly for $`s_j=2j/n`$,

```math
\begin{aligned}
M_j&=\max\{1,9s_j/4\},\\
\|T_j\|_{\rm cb}&\le M_j+o(1).
\end{aligned}
```

## A coefficient estimate

Every block matrix is an integral of $`f(g)R(g)`$ with $`f`$ in the span of conjugated entries of physical spins. Indeed

```math
f(g)=(2\ell+1)\overline{[U_\ell(g)]_{ab}}
```

picks out the matrix unit $`E_{ab}`$ on block $`\ell`$ by Schur orthogonality. This prescription is unique on the chosen span. For an operator-valued function $`F`$, consider the rule replacing $`R`$ by $`F`$ in those integrals. Suppose

```math
F(g)=\int_G B(x)^* C(xg)\,dx,
```

where both factors map $`V_j`$ to a common Hilbert space. The completely bounded norm of the rule is at most the product of

```math
\left\|\int B^*B\right\|^{1/2},
\qquad
\left\|\int C^*C\right\|^{1/2}.
```

To prove this, map $`\xi`$ to the vector function $`x\mapsto C(x)\xi`$, apply right translation by $`g`$, and apply the adjoint of the analogous map for $`B`$. The integral of right translation against $`f`$ acts on $`L^2(G)`$ as copies of the physical blocks and zeros. In fact, the entries of each irreducible representation with a fixed left index transform as one copy under right translation. They exhaust the space by the Peter–Weyl theorem. The same calculation holds for matrix-valued $`f`$ on an arbitrary auxiliary space. Taking operator norms gives the estimate. We can add the costs of a sum of such rules.

## Removing the rapid rotations

Define a kernel on two group variables by

```math
H_j(x,y)=W(x)F_j(x^{-1}y)W(y)^*.
```

Changing the sign of either argument leaves it unchanged, since $`2j`$ and $`n`$ have the same parity. We first work near the two central points $`\pm I_2`$. Fix $`L\ge1`$ and take $`n`$ large compared with $`L^2`$. Choose a real smooth bump $`w`$ of $`L^2(G)`$ norm one supported in the two balls of radius $`L/\sqrt n`$. Use the same rescaled radial profile at both points, so $`w(-x)=w(x)`$. Put

```math
\varphi(g)=\int w(x)w(xg)\,dx.
```

If $`H_j(x,y)=B_0(x)^* C_0(y)`$ on this support with both factors bounded by $`\sqrt{M_j}`$, the coefficient estimate bounds the rule for $`\varphi F_j`$ by $`M_j`$. Use $`B=wB_0W`$ and $`C=wC_0W`$. We will obtain this factorization up to an error tending to zero with four derivatives in the first scaled variable. We then bound the remaining rule for $`(1-\varphi)F_j`$ separately.

### The small rotation that remains

Take $`x=\exp(i X\cdot\sigma/\sqrt n)`$ and $`y=\exp(i Y\cdot\sigma/\sqrt n)`$ for bounded real three-vectors. Changing signs covers the other chart. Write $`B=A+\mathrm{cof}(A)`$, where the cofactor matrix sends $`X\times Y`$ to $`AX\times AY`$. Set

```math
\begin{aligned}
P(x,y)&=k_-(x)k_-(x^{-1}y)k_-(y)^{-1},\\
v&=B(X\times Y).
\end{aligned}
```

The Pauli product identity gives

```math
\log P=-i\,\sigma\cdot v/n+O_L(n^{-3/2}).
```

Indeed the exponential coordinate of $`x^{-1}y`$ through second order is $`(Y-X)/\sqrt n+(X\times Y)/n`$. The map $`k_-`$ acts as $`-A`$ through this order, since its coordinate map is odd. Multiplying the three rotations cancels the first-order terms and adds $`-AX\times AY/n`$ to the second-order vector. Also, with $`\Delta=X-Y`$,

```math
d(x^{-1}y)^n\to e^{-\Delta^TD\Delta/2}.
```

Both Taylor estimates hold with derivatives through order four on every fixed larger chart. This follows by expanding the smooth coordinate maps in $`1/\sqrt n`$, using $`n\log d`$ for the scalar.

### Controlling all input levels at once

Let $`|j,u\rangle`$ be the highest weight vector along unit direction $`u`$ and use probability surface measure. The coherent-state map

```math
(V\xi)(u)=\sqrt{2j+1}\langle j,u|\xi\rangle
```

is an isometry by rotation invariance and trace. For multiplication by the coordinate $`u_i`$ it obeys

```math
V^*u_iV=J_i/(j+1),
```

where $`J_i`$ is a spin generator. For $`j\gt0`$ a vector operator occurs once in $`V_j\otimes V_j^*`$, so covariance gives proportionality. Tracing against $`J_i`$ fixes the constant using $`\langle j,u|J_i|j,u\rangle=ju_i`$ and $`\mathrm{Tr}(J_i^2)=(2j+1)j(j+1)/3`$. At spin zero both sides vanish. Consequently

```math
\begin{aligned}
E_i&=ju_iV-VJ_i,\\
\sum_i E_i^*E_i&=jI.
\end{aligned}
```

Here we used $`\sum_iJ_i^2=j(j+1)I`$. Hence $`V(2J_i/n)`$ differs from $`s_ju_iV`$ by at most $`2\sqrt j/n`$ in operator norm. The fundamental rotation in $`P`$ acts on the spin space with generators $`2J_i`$. Its logarithm remainder costs $`O_L(jn^{-3/2})`$. For the leading exponential, insert the intertwining estimate in each power by telescoping. The generators scaled by $`2/n`$ have norm at most one. On a fixed chart the exponential series still converges absolutely after the polynomial factors in the power index from telescoping and four differentiations.

It follows that $`H_j`$ differs by $`O_L(n^{-1/2})`$ from $`V^*G_uV`$, uniformly in spin, with four scaled derivatives. Here $`G_u`$ acts by scalar multiplication in the direction variable,

```math
G_u(X,Y)=e^{-\Delta^TD\Delta/2-i s_j u^Tv}.
```

### The worst direction

Change coordinates by $`D^{1/2}`$ to make the real Gaussian isotropic. The cross product transforms by the cofactor matrix. After a rotation of axes the phase lies in a plane, with strength

```math
\begin{aligned}
t&=s_j\frac{|D^{1/2}B^Tu|}{\sqrt{\det D}},\\
t^2&=s_j^2\big[(9/4)^2(u_x^2+u_y^2)\\
   &\qquad\quad +(29/16)^2u_z^2\big].
\end{aligned}
```

The largest coefficient is $`9/4`$ at the equator. This calculation retains all three coordinates, including the direction along the mean output spin.

### Factoring the planar Gaussian

The third coordinate contributes a positive Gaussian with unit diagonal, the Gram kernel of scalar phases under a standard normal measure. For the plane write $`z\wedge z'=z_1z'_2-z_2z'_1`$ and $`a=|z-z'|^2`$. We need factors for

```math
K_t(z,z')=e^{-a/2-it z\wedge z'}.
```

For $`0\le t\le1`$ the cross term $`z\cdot z'-it z\wedge z'`$ has Hermitian coefficient matrix with eigenvalues $`1\pm t`$. The exponential of that cross term is positive by its power series of Gram kernels. Multiplication on both sides by $`e^{-|z|^2/2}`$ gives a positive kernel with unit diagonal.

For $`t\gt1`$ set $`q=(1-t)/(1+t)`$. Then

```math
\begin{aligned}
K_t&=\sum_{h\ge0}(1-q)q^h K_{t,h},\\
K_{t,h}&=e^{-ta/2-it z\wedge z'}L_h(ta),\\
L_h(b)&=\sum_{p=0}^h\binom hp\frac{(-b)^p}{p!}.
\end{aligned}
```

The expansion follows by summing the polynomial series first over $`h\ge p`$, using $`\sum_{h\ge p}\binom hp q^h=q^p/(1-q)^{p+1}`$. Each $`K_{t,h}`$ is the Gram kernel of displaced oscillator number states. To check the phase, use $`\alpha=\sqrt t(z_1-i z_2)`$ and the displacement

```math
\mathcal D(\alpha)=e^{\alpha b^\dagger-\bar\alpha b},
\qquad [b,b^\dagger]=1.
```

The product $`\mathcal D(\alpha)^*\mathcal D(\alpha')`$ has phase $`e^{i\,\mathrm{Im}(\bar\alpha\alpha')}`$ times displacement by $`\beta=\alpha'-\alpha`$. Normal ordering gives the factor $`e^{-|\beta|^2/2}`$ times the two exponentials of creation and annihilation operators. In the number state $`|h\rangle`$ only matching powers $`p\le h`$ survive, giving exactly $`L_h(|\beta|^2)`$. This proves positivity and unit diagonal.

Split the absolute weights equally between the two factors and place the signs on one side. Their squared norms are $`\sum_h(1-q)|q|^h=t`$. Tensor with the remaining Gaussian factor and integrate the resulting factors against $`V`$ in the direction variable. Plane axes can be chosen measurably by projecting the least aligned coordinate axis and using a cross product. The squared factor norms are at most $`\max\{1,t\}\le M_j`$ pointwise, so the same bound holds after integration by the isometry.

## Why the errors are uniform

### The local error

Cut off the first scaled variable smoothly on a larger fixed cube, keeping the error unchanged on the support of $`w`$. Extend periodically there. Four derivatives bounded by $`\epsilon`$ give Fourier coefficients $`C_m(y)`$, $`m\in\mathbb Z^3`$, satisfying

```math
\sup_y\|C_m(y)\|
\le C_L\epsilon(1+|m|)^{-4}.
```

Apply $`(1-\Delta_X)^2`$, with $`\Delta_X`$ the Laplacian, and integrate by parts in operator norm. Each Fourier term separates into a scalar phase in $`x`$ and a matrix in $`y`$. With the factors $`w,W`$ restored, its cost in the coefficient estimate is at most the displayed supremum. The weights are summable in three dimensions. Parity allows the same expansion at both signs. Thus the rule for $`\varphi F_j`$ costs at most $`M_j+o_L(1)`$, where the error tends to zero at fixed $`L`$ independently of $`j`$.

### The part outside the average

Use a separate smooth bump $`h_n`$ of integral one supported in $`|X|\le1`$ around the identity only. Its scaled derivatives through order four are $`O(n^{3/2})`$ by the three-dimensional volume scaling. Define

```math
\begin{aligned}
E(x,y)&=h_n(x)(1-\varphi(x^{-1}y))\\
      &\qquad{}\times H_j(x,y).
\end{aligned}
```

Then $`(1-\varphi(g))F_j(g)`$ is exactly

```math
\int W(x)^* E(x,xg) W(xg)\,dx .
```

Let $`r`$ be $`\sqrt n`$ times the distance from $`y`$ to the nearer of $`\pm I_2`$ in the unit three-sphere. For $`|\alpha|\le4`$ the bound we need is

```math
\|\partial_X^\alpha E\|
\le \frac{Cn^{3/2}}L(1+r)^C e^{-c r^2}.
```

Here positive constants may change between estimates. They are independent of $`j,L`$ for $`n`$ large compared with $`L^2`$. Three observations prove the bound.

1. The invariant derivatives of order $`p`$ of the normalized bump $`w`$ have $`L^2`$ norm $`O((\sqrt n/L)^p)`$. By evenness we may translate from the nearer central point. The first derivative estimate along a geodesic gives $`|1-\varphi(x^{-1}y)|\le C(1+r)/L`$ since $`|X|\le1`$. Scaled derivatives of positive order through four are $`O(1/L)`$ by Cauchy–Schwarz and the factor $`n^{-1/2}`$ per coordinate derivative.
2. The scalar $`d(x^{-1}y)^n`$ is bounded by $`C e^{-cr^2}`$. Indeed $`D`$ is strictly positive and the vector length in the group coordinate is the sine of the distance to the nearer center. Moving $`x`$ by at most $`1/\sqrt n`$ changes scaled distance by at most one. The first scaled derivative of $`\log d(x^{-1}y)`$ is $`O((1+r)/n)`$ because its first derivative vanishes at the center. Higher scaled derivatives of order $`p`$ are $`O(n^{-p/2})`$ since $`d\ge3/5`$. Differentiating the power thus costs at most a polynomial in $`1+r`$.
3. The fundamental matrix $`P(x,y)`$ has the same derivative bounds. Its first derivative in $`x`$ vanishes at the joint identity, and it is smooth on the compact group and unchanged under either sign change. A bounded mixed derivative therefore gives the first-order estimate uniformly up to the farthest point. The spin matrix is a restriction of a tensor power of $`2j\le n`$ unitary factors. A term differentiating $`k`$ distinct factors has at most $`O(n^k)`$ choices. Each differentiated factor contributes at most $`C(1+r)/n`$ at orders one through four, which pays for the choices.

Finally expand $`E`$ periodically in $`X`$ on a fixed cube containing its support in the interior. The coefficient indexed by $`m`$ has operator norm with $`L^2(dy)`$ norm at most

```math
\frac{Cn^{3/4}}L(1+|m|)^{-4}.
```

This follows from the same integration by parts, since the squared Gaussian times a fixed polynomial integrates to $`O(n^{-3/2})`$ in Haar measure. Multiply the first Fourier phase by the indicator of the cube in the group chart. Its $`L^2(dx)`$ norm is $`O(n^{-3/4})`$. The coefficient estimate cancels these powers of $`n`$, and summing costs $`O(1/L)`$. The unitary factors $`W`$ affect neither norm.

Combining the two rules gives

```math
\|T_j\|_{\rm cb}
 \le M_j+o_L(1)+C/L .
```

First take the large-batch limit for fixed $`L`$, then increase $`L`$. This proves the uniform bound, including spins that grow sublinearly or remain fixed. The [budget argument](unflagged.md) applies it to arbitrary encoders. The [matching construction](flat-witness.md) shows why no smaller leading coefficient works.

[Science guide](README.md) · [Related work](../references/RELATED_WORK.md)
