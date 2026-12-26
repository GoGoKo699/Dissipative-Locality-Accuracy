# Dissipative Locality and Accuracy

**How accurately can local reservoirs stabilize a quantum state when coherent control is unrestricted?** This project characterizes the best stationary approximation to an arbitrary pure target through the spectra of its local reduced states.

Fix a pure target $`|\psi\rangle`$ and a nonempty family $`\mathcal N`$ of allowed reservoir supports. Every effective Lindblad jump must act within one allowed support. The dynamics are time independent, the Hamiltonian may act globally, and no additional ancillas are supplied. Define

```math
\mu_{\mathcal N}(\psi)
=\min_{S\in\mathcal N}\lambda_{\min}(\psi_S),
\qquad
\psi_S=\mathrm{Tr}_{S^c}|\psi\rangle\langle\psi|.
```

The eigenvalue minimum includes zeros. For ordinary target infidelity $`\epsilon=1-\langle\psi|\rho_*|\psi\rangle`$, optimize over generators with a unique globally attractive stationary state. Then

```math
\boxed{
\frac{\mu_{\mathcal N}(\psi)}2
\le\epsilon_{\mathrm{opt}}(\psi,\mathcal N)
\le\mu_{\mathcal N}(\psi)
=\epsilon_{\mathrm{pure,opt}}(\psi,\mathcal N).
}
```

Allowing a mixed steady state can improve infidelity over the best pure steady state by at most a factor of two. The pure optimum is attained by removing one least-weight Schmidt component and using one supported reset channel with an explicit global Hamiltonian. The original target is exactly stabilizable in this model precisely when at least one allowed marginal has a zero eigenvalue.

| Result | Meaning |
|---|---|
| Universal stationary error bound | The converse allows arbitrary coherent strength, arbitrary channel strengths and a mixed stationary output whose eigenvectors may differ from the target. |
| Exact pure-output optimum | The least achievable pure-output error equals the distance to the set of pure states with a rank-deficient allowed marginal. |
| Explicit attractive construction | One local reset and a global path Hamiltonian attain the pure optimum; positivity proves uniqueness and convergence. |
| Finite-accuracy support law | For qubit targets with maximally mixed allowed marginals and largest support size $`k`$, the optimal error lies between $`2^{-k-1}`$ and $`2^{-k}`$. A corresponding Haar statement holds well below half-system support. |

Exact local-rank obstructions, spectral population balance and Hamiltonian-assisted attraction are [established ingredients](references/RELATED_WORK.md). The contribution is the quantitative target-dependent characterization of ordinary stationary fidelity, including the comparison between pure and mixed outputs. The general lower bound is not claimed to give the exact optimal coefficient for every target.

For targets with maximally mixed marginals on every allowed support, let $`d`$ be the largest allowed local dimension. The [flat-marginal theorem](science/flat-marginal-accuracy.md) closes the leading constant of the mixed optimum:

```math
\epsilon_{\rm pure,opt}=\frac1d,\qquad
\epsilon_{\rm opt}=\frac1d-\Theta(d^{-2}).
```

Tracking the smallest and largest eigenvalues of the same active marginal gives the converse. A single supported jump and an explicit global Hamiltonian produce mixed steady states exceeding the pure fidelity ceiling. For a largest support of $`k`$ qubits, that advantage is of order $`4^{-k}`$.

## How stationary accuracy limits speed

Suppose the prescribed target is an eigenvector of the Hamiltonian in a representation whose jumps have zero target expectation. If the supports split into a bounded number of disjoint classes with bounded strength per support, then the [total jump rate on the target](science/target-jump-rate.md) is $`O(\eta)`$ for stationary infidelity $`\eta`$ much smaller than the least **positive** local weight. This conclusion remains useful when the ordinary error floor vanishes.

[Local GHZ Stabilization](https://github.com/GoGoKo699/Local-GHZ-Stabilization) uses the bound to show that for its fixed positive wall at designed GHZ infidelity $`1/8`$, allowing stationary infidelity $`1/(8n^3)`$ to the wall still leaves optimal worst-input mixing time $`\Theta(n^3)`$ at trace distance $`1/4`$. This repository proves the stationary estimate. The companion proves the first-excitation comparison and the time bound.

## Gibbs targets and coherent-control locality

The sister project [Gibbs Cancellation Obstruction](https://github.com/GoGoKo699/Gibbs-Cancellation-Obstruction) applies this repository's inherited pure-target bound to a certified interacting five-qubit ground state. The [Gibbs corollary](science/gibbs-corollary.md) gives a stationary half-trace-distance floor above $`2.9781677008303\times10^{-5}`$ at $`\beta=4`$. The companion's explicit certificate also establishes exact attractive Gibbs preparation with global coherent control for $`0\le\beta\le0.01`$, and excludes genuine dissipative stationarity for every real $`\beta\ge2.4`$ even with that global control. The intermediate interval remains unresolved. Its separate local-Hamiltonian cancellation theorem retains its own support restrictions and temperature quantifiers.

## Read the science

Begin with the [model, conventions and exact theorem](science/model.md), then follow the [stationary-state converse](science/converse.md) and the [attaining construction](science/construction.md). The examples and consequences connect the mathematical invariant to reservoir support and finite accuracy.

| To inspect | Read |
|---|---|
| Allowed dynamics, representations, attraction and fidelity convention | [Model and accuracy theorem](science/model.md) |
| Population balance, moving stationary eigenvectors and the pure-state distance | [Converse and geometry](science/converse.md) |
| One reset, an explicit Hamiltonian, uniqueness and global attraction | [Construction](science/construction.md) |
| Product, Bell, GHZ and graph-state boundaries | [Examples](science/examples.md) |
| Mixed steady-state gain for flat marginals and a one-jump witness | [Flat-marginal accuracy](science/flat-marginal-accuracy.md) |
| Uniform marginals, the Haar probability estimate and accuracy requirements | [Consequences](science/consequences.md) |
| Gibbs approximation floor and local/global coherent-control comparison | [Gibbs corollary](science/gibbs-corollary.md) |
| Hamiltonian control, effective jump locality and preparation resources | [Resource interpretation](science/resources.md) |
| Closest results and inherited proof ingredients | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Reproducible checks and the scope of numerical evidence | [Verification](verification/README.md) |

The [LLM reading guide](llms.txt) maps questions to these authoritative files.

## Learning route

The educational anchor is **Ángel Rivas and Susana F. Huelga, _Open Quantum Systems: An Introduction_ (2012)**, using the fixed [author preprint, arXiv:1104.5242v2](https://arxiv.org/pdf/1104.5242v2). The [source-to-project bridge](learning/ANCHOR.md) selects the relevant sections, translates conventions and develops the steps from open-system dynamics to the locality–accuracy law.

The [30-milestone map](learning/MILESTONES.md) connects the background to the complete argument, its examples and its physical limits. Readers can follow that route or go directly to the scientific statement and proofs above.

## Reproduce the finite checks

From the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/verify.py --no-write
python3 verification/verify_flat_marginals.py
python3 verification/verify_target_rate.py
```

The original suite checks finite pure-output construction instances and structured marginal examples. The target-rate check tests coherences and disjoint exterior supports. The flat-marginal verifier checks the diagonal population equations and finite mixed-output generators at local dimensions three through five. The written proofs establish the error bounds and global attraction.

## Scope and interpretation

The converse remains valid when the Hamiltonian is restricted further. The pure and mixed witnesses use target-dependent global Hamiltonians whose description can grow exponentially in the number of sites. The mixed witness includes a sufficient coherent strength at unit jump norm. Efficient synthesis and a general preparation-time law remain open.

The support assumption concerns the actual effective jump operators. Microscopic local bath couplings, collective sums, auxiliary reset systems and jumps with decaying spatial tails can produce different admissible dynamics. The theorem concerns stabilization on the specified physical system under the [stated model](science/model.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
