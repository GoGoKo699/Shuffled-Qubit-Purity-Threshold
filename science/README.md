# Why giving up Bell pairs can help

Imagine sending one half of each of a large collection of Bell pairs down a link that forgets the order. The receiver can still use collective angular momentum. If the link also loses half of the qubits, the useful entanglement of this source falls exponentially in the batch size. A different source, using nine clean qubits per hundred slots and a joint unitary before transmission, keeps a positive asymptotic yield.

The key resource is the **dimension of the support**. With every travelling qubit maximally entangled, the transmitted register is maximally mixed. No unitary on that register can bias its spin probabilities. Clean slots shrink the support and let the encoder move it into sectors where enough spin survives.

## When the noise leaves no flags

In the [all-arrivals model](unflagged.md), phase flips single out an axis and independent replacement obscures the count. The input rank still limits how much total spin Alice can afford. At spin fraction $`s`$ the best direction gives a transition at $`9s/4=1`$. The [rotation proof](rotation-bound.md) controls arbitrary inputs on the entire spin space. A [flat input](flat-witness.md) attains the limiting partial transpose norm. For positive distillation it suffices to protect two levels in each of many copies of the same spin.

## When some slots stay fixed

With the same unflagged noise and one clean slot in five, a full shuffle already permits a positive yield. Even fixing 45% of slots secretly leaves the optimum bounded in ebits per batch. The [hidden routing proof](routing.md) starts by bounding spin on a fixed complement. It then estimates the polarization of random subsets without revealing the pin locations. This sharper estimate reaches the exact threshold for linear growth.

After reading that proof, follow the [joint entropy comparison](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) and [two constructions](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md). The first keeps every pinned traveller and the whole reference. The second explains why losing additional routing information voluntarily still suffices below the transition.

## Follow the fixed-loss calculation

1. [Source and channel](channel.md) turns the budget into a dimension constraint. Branching gives a conditional state of two spins. Covariance lets the same calculation bound arbitrary inputs.
2. [Partial transpose](blocks.md) evaluates the trace norm of that state. A spin sum below or at half the number lost gives a positive partial transpose. Above it the size of the excess matters.
3. [Local filter](filter.md) chooses a direction by measurement, aligns the other party and balances two magnetic levels. The success probability is at least one quarter in every qualifying block with two or more losses.
4. [Purity threshold](threshold.md) estimates the entire dimension available in useful sectors and proves necessity, sufficiency and the decay exponent for a vanishing loss fraction.
5. [Fixed-loss exponent](exponent.md) solves the competition between atypical input spin and atypical survivor spin. The optimum changes before the positive-yield threshold.

## Two checks on the interpretation

**Hidden spin.** Take three transmitted qubits and lose two. In the branch where input and survivor both have spin one half, the lost pair can have spin zero or one, with equal weights. The state is an equal mixture of a singlet and the normalized triplet projector. Its four Bell probabilities are

```math
(1/2,1/6,1/6,1/6).
```

It is PPT. Giving the parties the lost spin would let them keep a perfect singlet half the time in this branch. That extra record is unavailable.

**The order of limits.** The parties process many independent batches at fixed $`n`$ before increasing $`n`$. This lets an exponentially rare flag contribute its true frequency. At fixed loss fraction the exponent is a statement about the optimum rate, with no guarantee of seeing the selected flag in a polynomial number of batches. The lower bound from recurrence is deliberately conservative.

## Scope

The critical cost concerns a hard clean-slot allowance in each preparation. An average across batches allows time sharing. For example, at half loss a source could spend nine percent on a fixed fraction of the batches, ignoring the rest, and still obtain positive yield with a smaller average. Neither the exact positive-side yield nor the best finite-block circuit is determined. At zero loss the no-purity endpoint is already known, and losing every qubit leaves a product across the laboratories. The threshold theorems exclude both endpoints and do not treat losses of order $`\sqrt n`$ or smaller.

[Prior results](../references/RELATED_WORK.md) · [Finite calculations](../verification/README.md) · [Learning guide](../learning/README.md)
