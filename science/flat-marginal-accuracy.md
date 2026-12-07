# Stationary accuracy for flat local marginals

[Model and notation](model.md) · [Population balance](converse.md) · [Pure-output construction](construction.md) · [Finite checks](../verification/README.md#mixed-output-witnesses)

Suppose every allowed target marginal is maximally mixed on its full local space. Let $`d`$ be the largest Hilbert-space dimension of an allowed jump support. In the same autonomous, fixed-system model,

```math
\epsilon_{\rm pure,opt}=\frac1d,\qquad
\epsilon_{\rm opt}=\frac1d-\Theta(d^{-2})
\quad (d\to\infty).
```

More explicitly, for $`d\gt2`$,

```math
\frac1d-\frac1{d(d-2)}
\le \epsilon_{\rm opt}
\le \frac1d-\frac1{2d^2}+O(d^{-5/2}).
```

The asymptotic statement is uniform over the physical system, pure target and support family under the flat-marginal promise. The converse applies to every stationary state of a generator with an admissible nonscalar jump. The upper bound uses one individually supported jump and time-independent global coherent control on the same system. Stationary infidelity is $`1-\langle\psi|\rho_*|\psi\rangle`$. The exact coefficient of the mixed-output gain remains open.

## Two local directions sharpen the converse

Let $`\rho_*=(1-\delta)|\phi\rangle\langle\phi|+R`$ with dominant eigenvalue $`1-\delta\gt1/2`$. A state outside this branch has fidelity at most one half, so its error already exceeds the claimed lower bound. Denote the smallest and largest eigenvalues of an allowed marginal of $`\phi`$ by $`a_S,b_S`$. Center each jump at its expectation in $`\phi`$. The [population balance and Frobenius-norm estimates](converse.md#a-small-eigenvalue-in-an-active-local-marginal) imply that some support with a nonzero centered jump obeys

```math
(1-\delta)a_S\le\delta b_S.
```

Indeed, a strict reverse inequality for every active support would contradict the summed balance. Since $`b_S\gt0`$ and $`\delta\lt1/2`$, the two extremal eigenspaces differ.

Measure in an eigenbasis of that marginal. Let $`x`$ and $`y`$ be the entrywise square roots of its outcome probabilities in $`\phi`$ and $`\psi`$, respectively. They are unit vectors. The associated measurement projectors split the global overlap into orthogonal sectors, so $`|\langle\psi|\phi\rangle|\le x\cdot y`$ by Cauchy–Schwarz in each sector. For the indices $`u,v`$ of the two extremal eigenvectors, put $`s=\sqrt{\delta/(1-\delta)}`$. Then $`x_u\le s x_v`$. Orthogonally projecting $`y`$ onto the half-space $`z_u\le s z_v`$ bounds its inner product with any unit vector in that half-space by the norm of the projection. When the constraint is violated, the discarded vector points along the outward normal and has nonpositive inner product with $`x`$. Hence

```math
|\langle\psi|\phi\rangle|^2
\le 1-\frac{[y_u-sy_v]_+^2}{1+s^2},
\qquad [z]_+=\max\{z,0\}.
```

In particular, for an arbitrary target let $`\mu_S,B_S`$ be the smallest and largest eigenvalues of $`\psi_S`$. Then $`y_u\ge\sqrt{\mu_S}`$ and $`y_v\le\sqrt{B_S}`$. The bound $`R\preceq\delta(I-|\phi\rangle\langle\phi|)`$ gives the following stationary error lower bound for the active support:

```math
\begin{aligned}
\epsilon&\ge g_S(\delta),\\
g_S(\delta)&=\delta+
(1-2\delta)\left[\sqrt{(1-\delta)\mu_S}-\sqrt{\delta B_S}\right]_+^2.
\end{aligned}
```

Taking the minimum over all allowed supports and $`0\le\delta\le1/2`$ gives a computable bound for general target spectra. At $`\delta=1/2`$ its value is one half, so it also covers states whose largest eigenvalue is at most one half. This new bound can be combined with the [universal factor-two bound](converse.md#the-mixed-state-error-bound).

For a flat target on the active support of dimension $`m\le d`$, the squared positive part equals $`[1-2\sqrt{\delta(1-\delta)}]/m`$. Dropping to $`d`$ in the denominator preserves the direction of the bound. Since $`(1-2\delta)\sqrt{\delta(1-\delta)}\le\sqrt\delta`$,

```math
\begin{aligned}
\epsilon
&\ge\delta+\frac{(1-2\delta)(1-2\sqrt{\delta(1-\delta)})}{d}\\
&\ge\frac1d+\left(1-\frac2d\right)\delta-\frac{2\sqrt{\delta}}d\\
&\ge\frac1d-\frac1{d(d-2)}.
\end{aligned}
```

The last line is a completed square in $`\sqrt\delta`$. The first line can give a stronger finite-size number by one-variable minimization. The pure optimum $`1/d`$ follows from the [exact rank-defect construction](construction.md#attained-accuracy-and-the-exact-boundary).

## One jump gives a mixed gain at the second order

Take a largest allowed support $`A`$. Flatness lets us choose physical Schmidt bases with $`|\psi\rangle=d^{-1/2}\sum_{k=0}^{d-1}|kk\rangle`$ across $`A|A^c`$. The complement has dimension at least $`d`$. Define

```math
\begin{aligned}
a&=\frac1{4d^3},&
b&=\frac{1-a}{d-1},\\
|\phi\rangle&=\sqrt a\,|11\rangle+
\sqrt b\sum_{k\ne1}|kk\rangle,&
L&=|0\rangle\langle1|_A\otimes I_{A^c}.
\end{aligned}
```

Let $`X=|01\rangle`$, $`Y=|10\rangle`$ and $`Z=(|00\rangle-\sqrt b\,\phi)/\sqrt{1-b}`$. These form an orthonormal basis of the complement of $`\phi`$ in the four-dimensional subspace $`V=\operatorname{span}\{\phi,X,Y,Z\}`$. The four jump actions are

```math
\begin{aligned}
L\phi&=\sqrt a\,X,&LX&=0,\\
LY&=\sqrt b\,\phi+\sqrt{1-b}\,Z,&
LZ&=\ell X,\qquad \ell=-\sqrt{\frac{ab}{1-b}} .
\end{aligned}
```

This subspace is invariant under $`L`$. Form an orthonormal basis of $`V`$ with $`\phi`$ and

```math
u=cX+sY,\qquad v_\pm=(cY-sX\pm Z)/\sqrt2,\qquad
s^2=\sqrt b,\quad c^2=1-s^2,\quad s,c>0.
```

For a complete basis, project $`|11\rangle`$ onto $`V^\perp`$ and normalize. That projection is nonzero for every $`d\ge3`$ because $`\phi`$ also has Schmidt components with $`k\ge2`$. Begin a complement basis with that vector and multiply its columns by the discrete Fourier matrix of size $`\dim V^\perp`$. Every resulting vector has a nonzero projection onto $`|11\rangle`$. Since $`L^\dagger X=|11\rangle`$, each such basis vector decays into $`V`$ at a strictly positive rate.

For a Hamiltonian diagonal in this complete basis, the dissipator projected onto diagonal matrices is a classical rate matrix $`G`$ with transitions $`j\to i`$ of rate $`|\langle i|L|j\rangle|^2`$ for $`i\ne j`$. The four directions in $`V`$ are a closed communicating class because $`\phi`$ is connected to each of the other three in both directions. All other basis labels are transient. Thus $`G`$ has a unique invariant probability distribution supported on $`V`$.

Write $`p_0,p_u,p_+,p_-`$ for its active probabilities and $`q=p_++p_-`$. Population balances at $`u`$ and $`\phi`$ read

```math
\begin{aligned}
p_u s^2&=p_0 a c^2+q\ell^2c^2/2,\\
p_0 a&=b s^2p_u+b c^2q/2.
\end{aligned}
```

For example, the total rate out of $`u`$ is $`s^2`$, and the rate from each $`v_\pm`$ to $`u`$ is $`\ell^2c^2/2`$. Solving the two balances yields

```math
\frac{q}{p_0}=\frac{2a(1-bc^2)}{bc^2(1+\ell^2)},\qquad
\frac{p_u}{p_0}=\frac{ac^2}{s^2}
+\frac{q}{p_0}\frac{\ell^2 c^2}{2s^2}.
```

Since $`b=d^{-1}+O(d^{-2})`$, $`c^2=1-O(d^{-1/2})`$ and $`\ell^2=O(d^{-4})`$, these expressions and $`p_0+p_u+q=1`$ give

```math
1-p_0=\frac{2a}{b}\,[1+O(d^{-1/2})]
=\frac1{2d^2}+O(d^{-5/2}).
```

The invariant diagonal density matrix $`\sigma`$ therefore has target fidelity at least

```math
\begin{aligned}
\langle\psi|\sigma|\psi\rangle
&\ge p_0|\langle\psi|\phi\rangle|^2,\\
|\langle\psi|\phi\rangle|^2
&=\frac{(\sqrt a+\sqrt{(d-1)(1-a)})^2}{d}
=1-\frac1d+\frac1{d^2}+O(d^{-3}),\\
p_0|\langle\psi|\phi\rangle|^2
&=1-\frac1d+\frac1{2d^2}+O(d^{-5/2}).
\end{aligned}
```

The calculation only needs the leading component's fidelity. It makes no assumption that the target lies entirely in $`V`$.

## Realization by finite, attractive generators

Write $`D=\dim\mathcal H`$. In the constructed basis give $`K`$ levels $`k+2Dk^2`$ for $`0\le k\lt D`$ and use the constant Hamiltonian $`H=MK`$. The ordered nonzero gaps are distinct integers. Equality of two gaps first fixes the signed index difference modulo $`2D`$ and then fixes the index sum. The dissipator $`E=\mathcal D[L]`$ has Frobenius induced norm at most two.

Let $`P`$ project onto matrices diagonal in this basis and $`Q=I-P`$. The unperturbed generator $`-iM[K,\,\cdot\,]`$ is normal, vanishes on $`P`$ and has simple offdiagonal eigenvalues separated from one another and zero by at least $`M`$. Its bounded perturbation has spectrum within radius two of these points, by the normal resolvent bound. For $`M\gt4`$, continuous perturbation from zero dissipator leaves one eigenvalue in each offdiagonal disc. Write $`r_i=\sum_{j\ne i}|L_{ji}|^2`$ for the rate out of basis label $`i`$ and $`r_{\min}=\min_i r_i\gt0`$. Every label has a positive exit rate by the communicating and transient structure above. The real part of the diagonal dissipator element on matrix unit $`ij`$ is

```math
-\frac{r_i+r_j+|L_{ii}-L_{jj}|^2}{2}.
```

Eliminating the other modes uses a resolvent of norm at most $`1/(M-4)`$. With $`\|E\|_{2\to2}\le2`$ on each coupling, the eigenvalue correction is at most $`4/(M-4)`$. Thus $`M\gt4+4/r_{\min}`$ places all offdiagonal-disc eigenvalues in the open left half-plane.

For the disc about zero, let $`G_0`$ be the diagonal rate matrix restricted to traceless diagonal matrices, and define a finite constant

```math
B=\int_0^\infty\|e^{tG_0}\|_{2\to2}\,dt .
```

It is finite because the classical rate matrix has one closed irreducible class and all other labels are transient. The Laplace transform bounds $`\|(\lambda-G_0)^{-1}\|_{2\to2}\le B`$ for $`\operatorname{Re}\lambda\ge0`$. The Schur correction from eliminating the offdiagonal block for $`|\lambda|\le2`$ is at most $`4/(M-4)`$ and preserves tracelessness. A traceless eigenvector with nonnegative real part in this disc would then contradict $`4B/(M-4)\lt1`$. Every generator eigenvector with nonzero eigenvalue is traceless by trace preservation. A stationary density operator exists by time averaging on the compact state space. The absence of traceless zero modes and of other nondecaying eigenvalues proves uniqueness and global attraction.

Finally the stationary equation on $`Q`$ implies $`\|Q\rho_M\|_2\le 2/(M-2)`$, since $`\|P\rho_M\|_2\le1`$. On $`P`$ one has $`G_0(P\rho_M-\sigma)=-PEQ\rho_M`$, which gives the explicit finite-control estimate

```math
|\langle\psi|(\rho_M-\sigma)|\psi\rangle|
\le \|\rho_M-\sigma\|_2
\le \frac{2(1+2B)}{M-2}.
```

This proves the claimed accuracy for a sequence of finite admissible Hamiltonians. It also gives a sufficient finite $`M`$ for any prescribed fidelity discrepancy. The gap spacings are a convenient construction and supply no optimal Hamiltonian strength, preparation time or spatially local synthesis guarantee.

For an explicit estimate on $`B`$, every other active label has a direct rate to $`\phi`$ of at least $`\gamma_A=\min\{bs^2,bc^2/2\}`$. Subtracting uniform resets to $`\phi`$ at that rate leaves a valid active generator. It follows that its probability evolutions contract differences at rate at least $`\gamma_A`$ in $`\ell_1`$. The complement basis chosen above gives an entrance rate from every transient label of at least $`\gamma_C=(1-a/(1-b))/(D-4)`$, by its squared overlap with $`|11\rangle`$. Conditioning on the first entrance into $`V`$ and integrating the subsequent contraction gives $`B\le 2\sqrt D(\gamma_C^{-1}+\gamma_A^{-1})`$. The factor $`2`$ bounds the initial $`\ell_1`$ separation of two distributions and $`\sqrt D`$ converts the domain norm to $`\ell_2`$. In particular $`r_{\min}\ge\min\{a,\gamma_A,\gamma_C\}`$, so every quantity in the sufficient $`M`$ conditions is bounded using the construction's explicit parameters.

## Consequence for reservoir support

For $`k`$ Bell pairs across two blocks, every marginal inside either block is flat. If the reservoir may act on any single permitted region inside a block and can use a full $`k`$-qubit block, then $`d=2^k`$. The leading unavoidable error is $`2^{-k}`$ and the mixed-output gain has order $`4^{-k}`$. More generally, the converse applies to other flat-marginal states with the same support promise and does not constrain the global Hamiltonian. A measured stationary fidelity above this ceiling rules out the stipulated support family for any genuinely dissipative generator under the [model](model.md). The upper construction gives no time or strength guarantee at fixed local hardware constraints.
