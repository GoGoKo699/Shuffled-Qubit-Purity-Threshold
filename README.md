# Shuffled Qubit Purity Threshold

**How many clean qubits does a sender need to preserve entanglement when the link shuffles the carriers and loses some of them?**

Suppose a link shuffles every batch of qubits and drops exactly half. If the sender fills every slot with half of a Bell pair, the recoverable entanglement decays exponentially in the batch size. Replacing **9%** of the travelling halves with clean qubits and applying a joint unitary before transmission keeps the yield bounded away from zero.

The critical clean fraction at half loss is **8.1704166%** (rounded). The yield still vanishes at the exact boundary. The guarantee above it concerns ebits per batch, even as the number of qubits in a batch grows.

## What if every qubit arrives?

A different link applies a phase flip with probability $`1/8`$ and then replaces the qubit by the maximally mixed state with probability $`1/5`$, independently on every wire. It reveals no error flags. The [critical clean fraction](science/unflagged.md) is **14.759482%** (rounded), with vanishing yield at equality. A 15% budget suffices.

[Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation) derives the [two-level recovery](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/c4856041e455de0734dd0d52b2a1a5086fe675b5/science/polarized.md) on a spin polarized perpendicular to the phase axis. Here we determine the cost of preparing that spin and [bound every encoder](science/rotation-bound.md), including protocols that use all of Bob's spin information. The [optimal logarithmic negativity](science/flat-witness.md) gives a sharp test for when the yield vanishes. The exact positive rate remains open.

## Can 45% correct routing make the yield grow?

With the same unflagged noise and a clean budget of one slot in five, **the yield stays between positive constants**. Each batch fixes a uniform hidden set of $`\lceil9n/20\rceil`$ slots, then uniformly shuffles the rest. A deliberate second shuffle already gives a positive yield. Keeping the partial order cannot make that yield unbounded.

The [polarization bound](science/routing.md) gives a sharp transition as the fixed fraction varies. The yield remains bounded through **48.089405%** (rounded) and grows linearly above the exact boundary. [Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) controls correlations with the retained reference. [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md) gives the protocols on both sides.

## The law for a fixed number of lost qubits

Alice retains the references. Of $`n`$ travelling qubits she may initialize up to $`r`$ in $`|0\rangle`$ and use Bell halves for the others. She encodes on these wires alone. Each independent batch undergoes a fresh hidden uniform permutation and loses $`k`$ qubits. After transmission the two laboratories may distill jointly across many batches using local operations and two-way classical communication. Every failed trial counts.

Write $`D`$ for the optimal asymptotic ebits per batch, taking the many-batch limit first. For $`k/n\to q`$ with $`0\lt q\lt1`$, the critical fraction is

```math
\rho_*(q)=1-h_2\left(\frac{1}{2-q}\right),
```

where $`h_2`$ is binary entropy in bits. When $`r/n\to\rho`$, the yield tends to zero for $`\rho\le\rho_*(q)`$ and has positive lower limit for $`\rho\gt\rho_*(q)`$.

| Fraction lost | Critical clean fraction |
| ---: | ---: |
| 10% | 0.200% |
| 25% | 1.477% |
| 50% | 8.170% |
| 75% | 27.807% |

For $`\sqrt n\ll k\ll n`$, the critical **number** of clean slots is asymptotic to $`k^2/(8n\ln 2)`$. The [threshold proof](science/threshold.md) covers both regimes. The [decay law](science/exponent.md) determines how rapidly useful entanglement disappears below a fixed-fraction threshold. Simply subtracting the clean fraction from the original decay exponent gives the wrong answer.

## How the encoder works

Clean slots reduce the dimension occupied by the input. Alice packs whole spaces of high total spin into the code, keeping a local record in her reference. The shuffle erases labels but leaves the spin degree of freedom intact. If $`a`$ is the input spin and $`b`$ the survivor spin, the conditional resource has partial transpose trace norm

```math
\max\left\{1,\frac{a+b+1}{k/2+1}\right\}.
```

Above the spin boundary one party measures a direction, the other aligns to it, and each retains two levels. The [filter](science/filter.md) succeeds with probability at least a quarter for qualifying blocks with $`k\ge2`$. A fixed relative excess gives a uniform fidelity advantage, which distillation converts into a positive rate. The [converse](science/channel.md) covers every permitted unitary, including encoders that mix spin sectors.

The clean allowance applies separately to every preparation. The exact yield above threshold and the circuit cost of optimal finite-size encoding remain open here.

## Read and reproduce

* [Scientific account](science/README.md) with the model, proofs and a three-qubit example.
* [Learning guide](learning/README.md) and [30 milestones](learning/MILESTONES.md).
* [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib).
* [Verification guide](verification/README.md) with expected results and numerical limits.

From the repository root with Python 3.10 or later and NumPy installed, run

```sh
python3 -B verification/check_blocks.py
python3 -B verification/check_exponent.py
python3 -B verification/check_routing.py
python3 -B verification/check_rotations.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
