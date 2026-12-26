# Thirty milestones

The first thirteen milestones build the operational and spin language needed to read a single conditional state. The next twelve follow the loss calculation to a preparation rule. The last five ask how the rule changes when all wires arrive with unflagged noise. Section numbers refer to [Watrous and the reading guide](README.md). The project links supply the derivations beyond the textbook.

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

### M13 · When can one resource model all inputs?

Relate a channel's action on half a Bell pair to teleportation with a covariance correction. Identify which rotations must commute with particle loss. Explain why different attenuation along different axes requires a fresh argument for an arbitrary reference.

Builds on M05, M08, M11, M12 · Watrous §§3.3, 6.3.1, 7.2.1 · [Source and channel](../science/channel.md)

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

### M21 · How does a negative eigenvector guide the filter?

Normalize the first party's covariant projection, count every accepted direction and attenuate one magnetic level to match the negative eigenvector. Show why choosing just one direction in advance would lose a dimension factor.

Builds on M07, M12, M19, M20 · Watrous §§6.2.3, 7.2.1 · [Distillation protocol](../science/filter.md)

### M22 · When does packing whole spin copies give a positive rate?

Fill the support with complete spin copies and a remainder that Alice can identify. Follow a fixed relative spin excess through filtering, recurrence and hashing. Explain why a single lattice step of excess need not give a uniform fidelity advantage.

Builds on M03, M06, M14, M21 · Watrous §§6.2.2, 7.1.2 · [Packing](../science/channel.md) · [Distillation](../science/filter.md)

### M23 · How many clean slots does half loss require?

Compare the survivor spin to sampling without replacement. Use its typical value to find the critical input spin $`n/6`$. Match the dimension of the spin tail to the preparation rank and compare the predictions at 7.5% and 9% clean slots.

Builds on M10, M15, M20, M22 · Watrous §7.1.2 · [Threshold proof](../science/threshold.md)

### M24 · Why is equality insufficient even for a shrinking loss fraction?

Bound a whole spin band using magnetic-number tails and a tilted distribution. Integrate the excess above threshold to prove extinction at equality. Expand the entropy for $`\sqrt n\ll k\ll n`$ to obtain $`k^2/(8n\ln 2)`$ clean slots.

Builds on M14, M17, M20, M23 · Watrous §§6.2.2, 7.1.2 · [Tail estimates](../science/threshold.md)

### M25 · Why does the fixed-loss exponent bend?

Minimize the two spin costs with a probability cap. Explain how the optimizing compromise between a large input spin and a rare survivor spin changes with purity. Check why rounding upward matters on the spin lattice.

Builds on M14, M22, M23, M24 · Watrous §6.2.2 · [Decay law](../science/exponent.md)

## Phase flips and unflagged replacement

### M26 · Can a unitary place a Bell qubit at a chosen pole?

Apply the two noise probabilities to derive the Pauli multipliers $`3/5,3/5,4/5`$. Write $`s=2j/n`$. Count how many copies of the same two-dimensional subspace fit in the spin multiplicity. Recover the clean fraction cost $`I(s)=1-h_2((1+s)/2)`$.

Builds on M03, M10, M14 · Watrous §7.1 · [Spin cost and construction](../science/unflagged.md)

### M27 · At what spin do two levels suffice?

Use the top two x levels. Compare the sign of the transposed minor at $`s=2/5`$ and $`s=1/2`$. Explain how balancing the mismatch populations gives Bell fidelity above one half for every fixed $`s\gt4/9`$, and charge both projection and balancing failures.

Builds on M06, M07, M22, M26 · Watrous §6.2.2 · [Unflagged recovery](../science/unflagged.md) · [Two-level calculation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/c4856041e455de0734dd0d52b2a1a5086fe675b5/science/polarized.md)

### M28 · Why does the equator set the critical budget?

Follow the reversed product in the dual rotation formula and explain why the coefficient estimate allows an arbitrary reference. Compute $`9s/4`$ at the equator and $`29s/16`$ at the pole. Maximize over inclinations and combine the uniform bound with the rank cap to deduce extinction through $`I(4/9)`$.

Builds on M08, M13, M14, M19, M26, M27 · Watrous §§3.3, 6.2.2, 7.1 · [Rotation bound](../science/rotation-bound.md) · [Threshold](../science/unflagged.md)

### M29 · Can the source attain the limiting transpose norm?

Cancel the rotation phase with a Fourier test on a square. Use the largest eigenvalue and purity of the probe’s spin marginal to show that the largest $`d`$ Schmidt weights carry almost all the mass. Explain why flattening them allows unitary preparation, and which additional work would be needed to turn the norm into an exact distillation rate.

Builds on M03, M08, M26, M28 · Watrous §§3.3, 6.2.2 · [Flat witness](../science/flat-witness.md)

### M30 · Can more correct slots give unbounded yield?

At 45% hidden pins and 20% clean slots, bound the shuffled complement's spin tail above $`3/4`$ and check the replacement channel in every direction. Explain where a polynomial comparison loses a logarithm. Recover the sharper radius by averaging over pin sets and justify the Gaussian measurement using Choi matrices. Compare the resulting constant bound with deliberate reshuffling.

Builds on M04, M06, M07, M14, M26, M27 · Watrous §§2.2, 6.2.2, 7.1 · [Polarization and routing](../science/routing.md) · [Learning guide](README.md)
