# What the purity constraint changes

## Loss of ordering information

[Eisert et al.](https://arxiv.org/pdf/quant-ph/9907021) treat lost ordering on one side of Bell pairs. For an even number of qubit pairs their equations (17)–(19) give the exact average log dimension of the spin spaces. This is the zero-clean, zero-particle-loss endpoint of the present model. [Jones et al.](https://arxiv.org/pdf/quant-ph/0608056) discuss the separation of angular momentum and permutation degrees of freedom under symmetry restrictions. We use that decomposition on the transmitted half of an encoded state.

[Entanglement Matching Metadata](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/f55c80a4a14f5a9626eac41a5ba8235b49fa692c/science/achievability.md) studies a helper who knows the matching. Here a pure slot restricts the support of the input **before** the shuffle and cannot describe its independent realization. The zero-error classical message counts of [Diebra et al.](https://arxiv.org/pdf/2605.28945) address a different output criterion.

## Why a capacity bound leaves a gap

[Quantum Permutation Noise Limits](https://github.com/GoGoKo699/Quantum-Permutation-Noise-Limits/blob/1ae12780408c9b120a90a6dd55b1ea1fe74d62cd/science/erasure_capacities.md) optimizes over unrestricted encodings with independent flagged loss. Its symmetric-sector code and [all-sector reduction](https://github.com/GoGoKo699/Quantum-Permutation-Noise-Limits/blob/1ae12780408c9b120a90a6dd55b1ea1fe74d62cd/science/schur_reduction.md) motivate our comparison. Conditioning on a loss count explains why a maximally entangled symmetric input can still give a constant yield at fixed loss fraction. But its travelling marginal has rank only $`n+1`$. With $`s`$ clean slots the required rank is $`2^{n-s}`$. The symmetric sector alone cannot accommodate that marginal when the clean fraction stays bounded away from one.

A lower spin can be realized using a symmetric core and local singlet padding. Bounding the output by first giving the receiver the surviving core and then simulating the padding loses information about the actual shuffle. For example take $`n=6`$, input spin one and $`k=2`$. The survivor spins zero, one and two have probabilities $`2/9,2/3,1/9`$. The [norm formula](../science/blocks.md) gives mean partial transpose norm $`13/9`$. If the two core positions were identified, the core would lose zero, one or two qubits with probabilities $`6/15,8/15,1/15`$. The corresponding norms $`3,5/3,1`$ average to $`97/45`$. Treating that bound as equality would change the channel. The calculation here keeps the hidden lost spin mixed inside each observed block.

[Baghali Khanian, Leung and Smith](https://arxiv.org/abs/2610.02176) constrain input marginals for memoryless channels. Averaging the **joint state** of reference and transmitted systems over permutations on the latter has an additional effect. Even the maximally mixed marginal is invariant while its purification can lose almost all of its entanglement under the shuffle.

## Unflagged phase and replacement noise

[Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/cafe68e2df0e763baccfb05178787e08ddd66d27/science/model.md) fixes the links, the missing records and the many-batch convention. Its [unencoded threshold](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/cafe68e2df0e763baccfb05178787e08ddd66d27/science/recovery.md) implies extinction for constant replacement probability when every input is a Bell half. With zeros, a unitary can concentrate weight on a linear spin. The companion [polarized calculation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/c4856041e455de0734dd0d52b2a1a5086fe675b5/science/polarized.md) derives the measured spin weights and a balanced two-level recovery for that regime.

[Ahmed et al.](https://arxiv.org/pdf/2612.35474) derive oscillator limits of qubit channels on symmetric inputs for coherent information. Their earlier [depolarizing analysis](https://arxiv.org/abs/2609.39747) treats isotropic noise. In the present source, limiting attention to the largest spin would discard almost all weight at any fixed clean fraction below one. A local Gaussian limit for a fixed code also leaves open the uniform converse over all spin inputs and all reference dimensions.

The [rotation bound](../science/rotation-bound.md) controls the full output algebra, including Bob's measured spin. The determinant factors from singlets outside the symmetric core enter its noise scale. The [flat witness](../science/flat-witness.md) shows that the best logarithmic negativity reaches the resulting bound even under the unitary preparation rule. Only the zero versus positive distinction transfers directly to the optimized distillation rate. The fixed-loss decay exponent below concerns a separate physical channel.

## Tools and scope of the fixed-loss result

* [Livine and Terno](https://arxiv.org/abs/quant-ph/0502043) and [Moharramipour et al.](https://arxiv.org/abs/2406.08542) analyze entanglement of invariant mixtures. We use the familiar singlet reduction. A cut of the full invariant state and a pair of surviving spin spaces coupled to an unobserved third spin have different spectra.
* The covariant LOCC simulation in [the channel proof](../science/channel.md) uses the irreducible teleportation principle, in particular [Pirandola, Appendix B.1, Lemma 3](https://arxiv.org/pdf/2610.06832). That paper studies an energy budget for bosonic channels. Here the hard rank cost selects which spin sectors can supply appreciable probability.
* [Vidal and Werner](https://arxiv.org/abs/quant-ph/0102117) give the logarithmic negativity upper bound. [Bennett et al.](https://arxiv.org/pdf/quant-ph/9604024), sections 3.2.1 and 3.2.3, supply recurrence and hashing. We evaluate the transposed spectrum and give the filter that turns an excess of surviving spin into a quantitative input to those protocols.
* [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830), section 6 and Theorem 4, supplies the comparison between sampling with and without replacement used for the survivor tail. The input tail estimate uses the ordinary binomial exponential bound and a change of measure.

The contribution is the combined [purity threshold](../science/threshold.md) and [subthreshold exponent](../science/exponent.md) for a unitary encoder with a per-batch budget, supported by exact conditional spin calculations. No priority claim is needed for Schur decomposition, the spin weights, or PPT as an obstruction. The argument does not determine the exact two-way yield above threshold.

[Structured bibliography](references.bib) · [Science guide](../science/README.md)

## Repeated batches with hidden pins

The [new polarization estimate](../science/routing.md) concerns the mean spin of a random subset. [Barnea, Renou, Fröwis and Gisin](https://arxiv.org/abs/1605.05956) study collective measurements of noncommuting observables. Here the readings are auxiliary. Positive order on the noisy channel with a reference is needed to return to the actual experiment. [Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) uses the estimate in a relative entropy argument. [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md) constructs both achievable orders.
