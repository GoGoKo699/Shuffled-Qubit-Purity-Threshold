# Thirty milestones

The first thirteen milestones build the operational and spin language needed to read a single conditional state. The remaining seventeen follow the proof from that state to a preparation rule. Section numbers refer to [Watrous and the reading guide](README.md). The project links supply the derivations beyond the textbook.

## Background and preliminaries

### M01 · What counts as one ebit?

Explain how a local Bell pair can become a shared pair by sending one half. Count only entanglement across the two laboratories. Sets the unit for every rate.

Starting point · Watrous §6.2.2 · [Source and channel](../science/channel.md)

### M02 · How does a pure slot change the input?

Trace out Alice's reference for two Bell halves and then for one Bell half alongside a zero. The ranks are four and two. Connects local preparation to a constraint on the transmitted state.

Builds on M01 · Watrous §6.2.2 · [Source and channel](../science/channel.md)

### M03 · Why can the sender choose a subspace?

Extend a map between orthonormal frames to a unitary. Explain how the travelling eigenvalues remain fixed while the support changes. Turns a count of pure slots into a geometric encoding problem.

Builds on M02 · Watrous §6.2.1 · [Source and channel](../science/channel.md)

### M04 · What information does the channel remove?

Distinguish tracing out the last k outputs of a hidden shuffle from erasing k known input positions. Identify which reference labels Alice can still read. Fixes the physical channel on a purification.

Builds on M01, M03 · Watrous §7.1.2 · [Source and channel](../science/channel.md)

### M05 · Which actions can depend on a flag?

Describe a local measurement followed by an announced outcome and a conditional operation. Check that the outcome really is accessible. Defines the recovery resources and rules out a hidden helper.

Builds on M04 · Watrous §6.1.2 · [Physical interpretation](../science/README.md)

### M06 · How is a rare success counted?

Explain how concentration of successes at fixed batch size gives a fixed output length, including a fallback when too few trials succeed. Connects probabilistic filters to deterministic asymptotic rates.

Builds on M01, M05 · Watrous §6.2.2 · [Distillation protocol](../science/filter.md)

### M07 · What does partial transpose detect?

Transpose one side of a Bell projector to obtain half the swap. Use its negative eigenvalue to distinguish it from a PPT state. Introduces the observable algebra used by the converse.

Builds on M01, M05 · Watrous §6.2.3 · [Spin spectrum](../science/blocks.md)

### M08 · Why use a trace norm?

Bound a maximally entangled overlap by the transposed norm divided by target rank. Explain why tensor products multiply norms. Converts a one-batch calculation to a bound on collective recovery.

Builds on M06, M07 · Watrous §6.2.2–3 · [Source and channel](../science/channel.md)

### M09 · What can survive permutation averaging?

Contrast symmetric vectors with invariant density operators using the singlet projector of two qubits. Makes room for every spin sector in the converse.

Builds on M04 · Watrous §7.1.1–2 · [Source and channel](../science/channel.md)

### M10 · Why do spins appear more than once?

Count states at a prescribed magnetic number. Subtract the neighboring count to obtain the multiplicity of a spin. Links binomial dimensions to angular momentum.

Builds on M09 · Watrous §7.1.2 · [Source and channel](../science/channel.md)

### M11 · How do the kept and lost spins couple?

List the possible total spins of two spin halves. Generalize using the triangle inequalities, parity and unit spacing. Prepares the branching law without assigning classical labels to the lost spin.

Builds on M10 · Watrous §7.1.2 · [Source and channel](../science/channel.md)

### M12 · What does averaging over directions do?

Show that rotating a projector throughout an irreducible space gives a scalar average. Fix the scalar by tracing. Explains how many rotated projections can make one normalized measurement.

Builds on M09, M10 · Watrous §7.2.1 · [Distillation protocol](../science/filter.md)

### M13 · How can one resource model all inputs?

Relate a channel's action on half a Bell pair to teleportation with a covariance correction. Identify which correlations a simulation must retain. Combines the symmetry, allowed controls and rate test into the framework for the proof.

Builds on M05, M08, M11, M12 · Watrous §6.3.1, 7.2.1 · [Source and channel](../science/channel.md)

## The threshold argument and its consequences

### M14 · What is the maximum weight of an input spin?

Use the flat support and the sector rank to derive the capped probability bound. Explain why it also covers coherent encoders. Locates the only entry point of the preparation budget in the converse.

Builds on M03, M10, M13 · Watrous §7.1.2 · [Source and channel](../science/channel.md)

### M15 · What is the survivor spin distribution?

Count copies of each input spin inside the product of surviving and lost registers. Check normalization by summing over the survivor. Converts physical particle loss into a conditional probability law.

Builds on M11, M14 · Watrous §7.1.2 · [Source and channel](../science/channel.md)

### M16 · Which state goes with a measured spin pair?

Couple a reference singlet to the two output spins and trace the lost register. Average the projectors with the correct multiplicity weights. Explains the physical difference between losing a spin and learning its value.

Builds on M05, M13, M15 · Watrous §6.3.1 · [Source and channel](../science/channel.md)

### M17 · How does covariance close the converse?

Use the channel simulation on the measured input branch and average the transposed norms before taking a logarithm. Protects the upper bound against arbitrary joint distillation.

Builds on M08, M13, M16 · Watrous §6.2.3, 6.3.1 · [Source and channel](../science/channel.md)

### M18 · Why do neighboring spins control the spectrum?

Translate the factorial ratio of coupled weights into a commutator identity and justify the absence of longer-range spin transitions. Replaces a change of coupling basis by a short recurrence.

Builds on M11, M16 · Watrous §7.1.2 · [Spin spectrum](../science/blocks.md)

### M19 · Where does the sign change enter?

Track Bob's reversed product order under transpose. Identify the extra commutator and derive the downward ratio. Locates the boundary at half the number lost.

Builds on M07, M18 · Watrous §6.2.3 · [Spin spectrum](../science/blocks.md)

### M20 · How large is the surviving signal?

Telescope the signed and absolute multiplicity sums separately. Check the formula at the boundary and at zero loss. Provides the quantitative control needed when the excess is small.

Builds on M17, M19 · Watrous §6.2.3 · [Spin spectrum](../science/blocks.md)

### M21 · Can a two-level measurement retain a constant share?

Normalize the first party's covariant projection and include every direction in the success calculation. Avoids paying an inverse-dimension penalty for selecting just one direction.

Builds on M12, M20 · Watrous §7.2.1 · [Distillation protocol](../science/filter.md)

### M22 · Why attenuate one magnetic level?

Match the filtered two-qubit singlet to the negative eigenvector. Convert the expectation to an excess of Bell fidelity. Turns the spectral test into a specified local operation.

Builds on M07, M19, M21 · Watrous §6.2.3 · [Distillation protocol](../science/filter.md)

### M23 · When is the yield uniformly positive?

Follow twirling, recurrence and hashing through their success probabilities. Distinguish a fixed spin excess ratio from an excess of a single lattice step. Supplies a usable positive rate and a polynomial bound for rare branches.

Builds on M06, M22 · Watrous §6.2.2 · [Distillation protocol](../science/filter.md)

### M24 · How does a unitary realize the desired spin law?

Pack full copies of large spins, fill the leftover rank and show how Alice identifies the complete copies. Gives a feasible source for the same resources used in the converse.

Builds on M03, M14, M23 · Watrous §7.1.2 · [Source and channel](../science/channel.md)

### M25 · Which input spin is typically needed?

Compare the survivor distribution to sampling without replacement. Solve for the input spin that puts the typical sum at the boundary. Turns the conditional spin criterion into a preparation target.

Builds on M15, M20 · Watrous §7.1.2 · [Threshold proof](../science/threshold.md)

### M26 · How much space is available in that tail?

Bound the spin tail by magnetic-number tails and reverse the estimate by tilting the signs. Explain why a full band matters. Prices the source even when the budget grows more slowly than a logarithm.

Builds on M10, M24, M25 · Watrous §7.1.2 · [Threshold proof](../science/threshold.md)

### M27 · What happens exactly at the threshold?

Integrate the tail of the excess and bound all exceptional survivor outcomes. Compare with packing at a fixed relative margin. Separates a nonzero chance of a good flag from a nonvanishing average yield.

Builds on M17, M20, M23, M26 · Watrous §6.2.2–3 · [Threshold proof](../science/threshold.md)

### M28 · What if the loss fraction vanishes?

Expand the spin entropy, compare the input and survivor tail scales and translate between natural logarithms and bits. Explains the quadratic clean-slot law and its regime of validity.

Builds on M25, M26, M27 · Watrous §6.2.2 · [Threshold proof](../science/threshold.md)

### M29 · Why does the fixed-loss exponent bend?

Minimize the two spin costs with a probability cap. Explain the change of optimizer and why the boundary must be rounded upward. Connects exponentially rare flags to the best possible decay rate.

Builds on M14, M23, M25, M27 · Watrous §6.2.2 · [Decay law](../science/exponent.md)

### M30 · What should a sender conclude at half loss?

Compare no clean slots, 7.5%, the exact boundary and 9%. State what the exponent, the yield and the required number of repeated batches each tell us. Combines the protocol, the converse and the caveats into one operational conclusion.

Builds on M06, M24, M27, M28, M29 · Watrous §6.2.2, 7.1.2 · [Physical interpretation](../science/README.md)
