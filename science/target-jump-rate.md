# How fast can the jumps act on a nearly stationary target?

A target with a singular marginal can sometimes be stabilized exactly. The [stationary error floor](converse.md) then vanishes. With a fixed Hamiltonian, a different quantity can still be controlled. A nearby stationary state forces the total jump rate on the target to be small, even on a long chain with an extensive strength budget.

## Rate bound

Use the [finite-dimensional Lindblad equation](model.md#admissible-generators). Fix a unit vector $`d`$ and a representation satisfying

```math
Hd=E d,\qquad \langle d|J_\ell|d\rangle=0.
```

These conditions hold **together**. Shifting jumps by scalars in a given generator generally changes the Hamiltonian in the resulting representation. We make no such change.

Assign each jump to one allowed region $`i`$ on which it acts. Suppose the sum of squared operator norms on each region is at most $`b`$. Partition the regions into $`c`$ classes, each consisting of pairwise disjoint regions. Write $`P=|d\rangle\langle d|`$, and let $`m`$ be a positive lower bound on the **nonzero** eigenvalues of every regional marginal of $`P`$. This differs from the [minimum including zeros](model.md#the-target-invariant).

Let $`\sigma`$ be any stationary density operator. Define

```math
p=\langle d|\sigma|d\rangle=1-\eta,\qquad
K=\sum_\ell J_\ell^\dagger J_\ell,\qquad
A=\langle d|K|d\rangle .
```

Then

```math
\sqrt{pA}\ \le\
2\sqrt{\eta/3}\left(\sqrt{cb}+\sqrt{A/m}\right).
```

In particular, when the denominator below is positive,

```math
\boxed{\displaystyle
\sqrt A\le
\frac{2\sqrt{cb\eta/3}}{\sqrt p-2\sqrt{\eta/(3m)}} .}
```

For bounded $`b,c`$ and $`\eta=o(m)`$, this gives $`A=O(\eta)`$ with no factor counting the regions. Attraction and uniqueness are unnecessary. The result is homogeneous under time rescaling.

## Population and coherence

The usual [spectral balance](converse.md#stationary-population-balance) tests an eigenvector of the stationary density matrix. Here the Hamiltonian eigenvector $`d`$ is prescribed. It may have coherences in $`\sigma`$. Set

```math
Q=I-P,\quad w=Q\sigma d,\quad R=Q\sigma Q,\quad
g=\sum_\ell\mathrm{Tr}(R J_\ell^\dagger P J_\ell).
```

Positivity gives $`ww^\dagger\le pR`$ by Cauchy–Schwarz in the form defined by $`\sigma`$, and $`\mathrm{Tr}R=\eta`$. In the target population equation the Hamiltonian term vanishes. Centering removes both cross terms from the recycling part. The anticommutator retains a cross term, giving

```math
pA=g-\mathrm{Re}\langle d|K|w\rangle .
```

For region $`i`$, let $`W_i`$ project onto the support of the target's **exterior** marginal, tensored with the identity on the region. Each jump there commutes with $`W_i`$. Both $`d`$ and $`J_\ell d`$ lie in its range, with $`J_\ell d`$ orthogonal to $`d`$. In sums below $`i=i(\ell)`$. Put

```math
M=\left\|\sum_\ell J_\ell^\dagger W_i J_\ell\right\|.
```

The gain and the cross term use orthogonal parts of this same output space. Thus

```math
\begin{aligned}
|\langle d|K|w\rangle|^2
&\le A\sum_\ell\|(W_i-P)J_\ell w\|^2\\
&\le pA\sum_\ell\mathrm{Tr}
 (R J_\ell^\dagger(W_i-P)J_\ell)\\
&\le pA(\eta M-g).
\end{aligned}
```

Using $`\sqrt{xy}\le x/4+y`$ with $`x=pA`$ and $`y=\eta M-g`$ yields $`3pA/4\le\eta M`$. Treating $`g`$ and the cross term as independent would lose this cancellation.

## Why disjoint regions share one budget

Let $`S_i`$ be the projector onto the **local** support of the target marginal, lifted by the exterior identity, and $`T_i=I-S_i`$. The operator from $`x`$ to the direct sum of vectors $`(W_i J_\ell x)_\ell`$ has norm $`\sqrt M`$. Split its input separately in each component by $`S_i+T_i`$.

On the supported part, the marginal dominates $`m S_i`$ in local coordinates. Consequently

```math
\sum_\ell\|J_\ell S_i\|^2
\le \frac{1}{m}\sum_\ell\|J_\ell d\|^2=A/m .
```

Indeed the squared local operator norm is at most the squared local Frobenius norm. This bounds the supported contribution to the direct-sum norm by $`\sqrt{A/m}`$.

On the kernel part, $`W_i J_\ell T_i=J_\ell T_i W_i`$. For disjoint regions $`i,j`$ one has $`W_i\le S_j`$. The exterior of $`i`$ contains $`j`$, and the exterior state has zero weight in the kernel at $`j`$. Hence the projections $`T_i W_i`$ and $`T_j W_j`$ have orthogonal ranges. Summing within each disjoint class gives

```math
\sum_\ell\|W_i J_\ell T_i x\|^2
\le b\sum_i\|T_i W_i x\|^2
\le bc\|x\|^2 .
```

The triangle inequality proves $`\sqrt M\le\sqrt{A/m}+\sqrt{bc}`$ and completes the rate bound. Without the exterior projection many disjoint kernels could fire on the same state. For example, with target $`|0\rangle^{\otimes n}`$ every single-site kernel contains the corresponding factor of $`|1\rangle^{\otimes n}`$.

## Two checks and a chain application

Take $`d=|0\rangle`$, $`H=0`$, real $`s\gt0`$ and

```math
J=\begin{pmatrix}0&1\\s&1\end{pmatrix},\qquad
\sigma=\frac{1}{2+s^2}
\begin{pmatrix}2&-s\\-s&s^2\end{pmatrix}.
```

The density matrix is proportional to $`(J^\dagger J)^{-1}`$, so the recycling and anticommutator terms cancel. Here $`g=\eta=s^2/(2+s^2)`$, whereas $`pA=2\eta`$. This [check](../verification/verify_target_rate.py) refutes omission of the coherence and shows why a uniform little-oh bound on $`A`$ relative to $`\eta`$ would fail even with bounded strength.

The [positive GHZ wall](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/22271b5523f6876bc85967f1d718dfbb3644e05e/science/boundary-mixing.md) has a zero eigenvalue on every adjacent pair. At designed GHZ infidelity $`1/8`$ its positive weights admit $`m=1/[16(n-1)]`$. With two bond classes, $`b=6`$ and $`\eta\le 1/(8n^3)`$, the denominator exceeds $`0.64`$ and $`A\le40\eta`$.

[Local GHZ Stabilization](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/main/science/robust-mixing.md) proves that marginal estimate, bounds the jump rate on the first excitation and obtains optimal worst-input mixing time of order $`n^3`$ at trace distance $`1/4`$. The rate argument here supplies the stationary step. The chain result also needs the fixed excitation profile and a matching construction. This does not give a mixing law for arbitrary Hamiltonians or a new stationary fidelity floor.
