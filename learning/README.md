# From permutation symmetry to a purity budget

Begin with the [three-qubit example](../science/README.md). The lost pair can carry spin zero or spin one. If someone announced that value, half the branches would be perfect singlets. Without the announcement the mixture cannot yield even one asymptotically perfect Bell pair. Understanding that difference explains why the order of averaging and measuring matters throughout the proof. Then try the [second channel](../science/unflagged.md), where all qubits arrive and Bob can measure their total spin even though no errors are flagged.

## A route through Watrous

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The links below open the author's [standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Read the indicated sections as the questions arise.

| Question | Book sections | Step in this project |
| --- | --- | --- |
| What can the laboratories do? | [6.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=332) and [6.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=353) | A whole noisy batch supplies one copy of the shared state. Its distillable entanglement is measured before the batch size changes. |
| How can one bound a collective protocol? | [6.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=360) and [6.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=367) | Partial transpose bounds the Bell overlap. For particle loss, a covariant teleportation measurement extends the bound from sector states to any encoded input. |
| How can a bound survive an arbitrary reference? | [3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) | Apply trace duality to the completely bounded trace norm. In the [rotation argument](../science/rotation-bound.md) the dual acts on all of Bob's spin blocks at once. |
| Why do spin labels matter? | [7.1.1–7.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=399) | A permutation-invariant operator may occupy many different spin spaces. Only the largest spin describes entirely symmetric vectors. |
| Why randomize a measurement direction? | [7.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=416) | An average over rotations of a two-level projector becomes a multiple of the identity. This makes a normalized measurement with many equally useful directions. |

## Translate the objects

The two local systems in the book become Alice's retained reference and Bob's surviving register. In the loss model, a particular branch reduces to spin spaces $`V_a`$ and $`V_b`$. The subscripts are angular momenta, so their dimensions are $`2a+1`$ and $`2b+1`$. The multiplicity $`m_n(a)`$ counts how many copies of a spin space fit inside the input. This count survives in the probability formula even though the label identifying an individual copy is lost.

The usual maximally entangled vector on equal-dimensional systems can be changed into a spin singlet by a local unitary. The [channel derivation](../science/channel.md) uses the singlet to identify a physical state. The [spectrum calculation](../science/blocks.md) rotates **after transposition** as a mathematical device. Only the rotation is a physical operation in the [filter](../science/filter.md).

## Work through half loss

The typical survivor spin is about half the input spin. To have $`a+b\gt n/4`$, one therefore wants $`a\gt n/6`$. The fraction of the full input space at or above that spin has leading size $`2^{-n(1-h_2(1/3))}`$. Using $`r'\le r`$ clean slots shrinks the support fraction to $`2^{-r'}`$. Matching the two exponents gives the threshold, but this estimate alone leaves equality undecided.

The [tail proof](../science/threshold.md) controls the amount by which the spin sum can exceed the boundary. The [exponent proof](../science/exponent.md) then weighs the alternative of sending a lower spin and relying on an unusually favorable loss event. These arguments, the spin recurrence and the two-level filter supply the steps beyond the book. The [primary literature](../references/RELATED_WORK.md) gives the other research inputs, including recurrence and hashing.

## What changes when all wires arrive?

In the [unflagged model](../science/unflagged.md), each wire suffers a phase flip with probability $`1/8`$ and then replacement by the maximally mixed state with probability $`1/5`$. The allowance of $`r`$ clean zeros applies to each preparation separately. Here $`s=2j/n`$ denotes the normalized **input spin**. The same multiplicity count gives the cost of selecting a spin, in clean slots per traveller,

```math
I(s)=1-h_2((1+s)/2).
```

The channel shrinks the three Pauli components by $`3/5,3/5,4/5`$. Rotating a code from the equator to the pole now changes the physical experiment. Start with the [two-level recovery](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/c4856041e455de0734dd0d52b2a1a5086fe675b5/science/polarized.md) along the positive x axis. The middle minor after partial transposition changes sign at $`s=4/9`$. Equating the two unwanted populations by a local filter turns every strict excess into a Bell fidelity advantage.

Why can no other code do better at the boundary? In the [uniform bound](../science/rotation-bound.md), follow how the entire output register enters the rotation integral. Maximizing the phase coefficient over directions gives $`9s/4`$. For $`s\le 4/9`$ the transpose norm is at most one up to a vanishing error. The spin tail therefore forces the yield to vanish through the critical clean fraction $`I(4/9)=1-h_2(13/18)`$.

Finally, test whether a large norm is physically attainable. The [Fourier witness](../science/flat-witness.md) starts with unequal Schmidt coefficients. Replacing them by equal coefficients on a suitable subspace makes the witness compatible with unitary preparation. It determines the best limiting logarithmic negativity. The exact positive distillation rate remains open.

## Why does the direction change under partial routing?

Keep the unflagged noise and fix the clean budget at one in five. The equator was best for a **collective spin** after complete shuffling. The new test asks how strongly a **wrong arrival** can bias a nominal pair. The phase axis preserves that bias most effectively. In the [routing calculation](../science/routing.md), put a replacement vector of length $`3/4`$ along that axis and check the middle determinant $`91/10000`$ at 45% hidden pins. Then show that tilting the vector cannot destroy positivity.

Return to Watrous §7.1 for permutation symmetry. A large total spin on a particular complement has an exponentially small weight. To reach the sharp threshold we need one estimate that works **on average** for random pin sets. Track a Gaussian measurement of the mean Pauli vector. Use Watrous §2.2 on channels and Choi matrices to check why averaging opposite rotations preserves a constant share of the true noisy channel even on a reference. The measurement is used only in the proof.

Finally compare the [relative entropy bound](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) to the [deliberate reshuffle](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md). Explain why a positive yield, a bounded yield and a vanishing yield per wire are compatible here.

[Follow the 30 milestones](MILESTONES.md) · [Go to the proofs](../science/README.md)
