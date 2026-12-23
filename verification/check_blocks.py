"""Compare direct qubit permutations and traces with the spin formulas.

Only NumPy is required. All local spin labels p, r, t in code are doubled.
Rows of a pure-state coefficient matrix index the untouched reference.
"""

from functools import lru_cache
from itertools import permutations
from math import comb, factorial, sqrt

import numpy as np


TOL = 1e-9


def check(observed, predicted):
    np.testing.assert_allclose(observed, predicted, rtol=0, atol=TOL)


def spins(n):
    return range(n % 2, n + 1, 2)


def multiplicity(n, p):
    if not 0 <= p <= n or (n - p) % 2:
        return 0
    h = (n - p) // 2
    return comb(n, h) - (comb(n, h - 1) if h else 0)


def singlet(p):
    """Spin-p/2 singlet in descending magnetic bases."""
    return np.fliplr(np.diag((-1.0) ** np.arange(p + 1))) / sqrt(p + 1)


def probe(n, p):
    """Entangle the reference with p symmetric qubits and pair off the rest."""
    dicke = np.zeros((p + 1, 2**p))
    for state in range(2**p):
        h = state.bit_count()
        dicke[h, state] = 1 / sqrt(comb(p, h))
    coeff = singlet(p) @ dicke
    for _ in range((n - p) // 2):
        coeff = np.kron(coeff, [0, 1 / sqrt(2), -1 / sqrt(2), 0])
    return coeff


def physical_output(coeff, n, k):
    """Average all n! reorderings after tracing the final k qubits of each."""
    dim = len(coeff) * 2**(n - k)
    result = np.zeros((dim, dim), dtype=coeff.dtype)
    tensor = coeff.reshape((len(coeff),) + (2,) * n)
    for order in permutations(range(1, n + 1)):
        amplitude = tensor.transpose((0,) + order).reshape(dim, 2**k)
        result += amplitude @ amplitude.conj().T
    return result / factorial(n)


@lru_cache(None)
def copies(n, p):
    """Find real spin embeddings from the physical J^2 and lowering operator."""
    dim = 2**n
    lower = np.zeros((dim, dim))
    z = np.array([n / 2 - i.bit_count() for i in range(dim)])
    for i in range(dim):
        for bit in range(n):
            if not i & (1 << bit):
                lower[i | (1 << bit), i] = 1
    casimir = lower @ lower.T + np.diag(z * (z + 1))
    top = np.flatnonzero(z == p / 2)
    values, vectors = np.linalg.eigh(casimir[np.ix_(top, top)])
    bases = []
    for vec in vectors[:, abs(values - p / 2 * (p / 2 + 1)) < TOL].T:
        basis = np.zeros((dim, p + 1))
        basis[top, 0] = vec
        for h in range(1, p + 1):
            basis[:, h] = lower @ basis[:, h - 1] / sqrt(h * (p + 1 - h))
        bases.append(basis)
    check(len(bases), multiplicity(n, p))
    return bases


def reduce_to_spin(state, ref_dim, n, r):
    """Project onto output spin r/2 and sum over its multiplicity index."""
    result = 0
    for basis in copies(n, r):
        embed = np.kron(np.eye(ref_dim), basis)
        result += embed.T @ state @ embed
    return result


@lru_cache(None)
def total_spins(p, r):
    """Diagonalize J^2 directly on the two abstract spin spaces."""
    def local(label):
        h = np.arange(label)
        plus = np.diag(np.sqrt((h + 1) * (label - h)), 1)
        return plus, np.diag(label / 2 - np.arange(label + 1))

    a, az = local(p)
    b, bz = local(r)
    cross = np.kron(a, b.T)
    offset = (p * (p + 2) + r * (r + 2)) / 4
    casimir = offset * np.eye(len(cross)) + 2 * np.kron(az, bz) + cross + cross.T
    eigenvalues, vectors = np.linalg.eigh(casimir)
    labels = np.rint(np.sqrt(1 + 4 * eigenvalues) - 1).astype(int)
    check(eigenvalues, labels * (labels + 2) / 4)
    return labels, vectors


def predicted_block(n, k, p, r):
    """Return the sector probability and conditional W/Z, if supported."""
    z = sum(multiplicity(k, t) for t in range(abs(p - r), p + r + 1, 2))
    if not z:
        return 0.0, None
    probability = multiplicity(n - k, r) * z / multiplicity(n, p)
    labels, vectors = total_spins(p, r)
    eig = [multiplicity(k, int(t)) / ((t + 1) * z) for t in labels]
    return probability, (vectors * eig) @ vectors.T


def check_filter(block, p, r, k):
    """Compress the physical block to two levels and check the full filter."""
    if p < r:
        block = block.reshape(p + 1, r + 1, p + 1, r + 1).transpose(1, 0, 3, 2)
        block = block.reshape((p + 1) * (r + 1), -1)
        p, r = r, p
    a, b, K = p / 2, r / 2, k / 2
    A = a + b
    # Rotation by pi about y maps level h to level r-h with phase (-1)^h.
    rotation = np.flipud(np.diag((-1.0) ** np.arange(r + 1)))
    compress = np.kron(np.eye(p + 1)[:2], rotation[:2])
    pair = compress @ block @ compress.T
    check(pair[0, 0], 1 / (A + K + 1))
    diagonal = np.diag([1, 1, sqrt(b / a), sqrt(b / a)])
    output = (p + 1) / 2 * (diagonal @ pair @ diagonal)
    probability = np.trace(output)
    bell = np.array([1, 0, 0, 1]) / sqrt(2)
    fidelity = bell @ output @ bell / probability
    gain = (2 * a + 1) * A * (A - K) / (4 * a * (A + K) * (A + K + 1))
    check(probability * (fidelity - 0.5), gain)
    if not 0.25 - TOL <= probability <= 1 + TOL:
        raise AssertionError(f"Success probability {probability}")
    if fidelity < 0.5 + (A - K) / (8 * (A + K)) - TOL:
        raise AssertionError(f"Bell fidelity {fidelity}")


def check_probes():
    blocks = filters = 0
    for n in range(1, 7):
        for p in spins(n):
            coeff = probe(n, p)
            for k in range(n + 1):
                state = physical_output(coeff, n, k)
                weight = 0.0
                for r in spins(n - k):
                    block = reduce_to_spin(state, p + 1, n - k, r)
                    probability, predicted = predicted_block(n, k, p, r)
                    weight += np.trace(block)
                    check(np.trace(block), probability)
                    if predicted is None:
                        check(block, 0)
                        continue
                    block /= np.trace(block)
                    check(block, predicted)
                    pt = block.reshape(p + 1, r + 1, p + 1, r + 1)
                    pt = pt.transpose(0, 3, 2, 1).reshape(block.shape)
                    norm = np.abs(np.linalg.eigvalsh(pt)).sum()
                    check(norm, max(1, (p + r + 2) / (k + 2)))
                    blocks += 1
                    if k >= 2 and p + r > k:
                        check_filter(block, p, r, k)
                        filters += 1
                check(weight, 1)
    print(f"Physical checks passed for {blocks} supported blocks and {filters} filters.")


def check_encoding():
    """Five transmitted qubits, three logical qubits, two pure ancillas."""
    n, ref_dim = 5, 8
    ancillas = np.array([sqrt(3), 1j, 0, 0]) / 2
    coeff = np.kron(ancillas, np.eye(ref_dim)) / sqrt(ref_dim)
    check(coeff @ coeff.conj().T, np.eye(ref_dim) / ref_dim)

    # Each spin component of the encoded vector equals a reference-side
    # linear map applied to a spin singlet. Extract those maps before loss.
    maps, weights = {}, []
    for p in spins(n):
        parts = [coeff @ basis for basis in copies(n, p)]
        weights.append(sum(np.linalg.norm(part)**2 for part in parts))
        maps[p] = [(p + 1) * part @ singlet(p).T for part in parts]
    check(weights, [9 / 32, 1 / 2, 7 / 32])

    comparisons = 0
    for k in range(n + 1):
        state = physical_output(coeff, n, k)
        for r in spins(n - k):
            observed = reduce_to_spin(state, ref_dim, n - k, r)
            predicted = np.zeros_like(observed)
            for p in spins(n):
                probability, block = predicted_block(n, k, p, r)
                if block is None:
                    continue
                for matrix in maps[p]:
                    extended = np.kron(matrix, np.eye(r + 1))
                    predicted += probability * (extended @ block @ extended.conj().T)
            check(observed, predicted)
            comparisons += 1
    print(f"Rank-8 encoding passed for {comparisons} output sectors.")
    print("Input spin weights (1/2, 3/2, 5/2) = (9/32, 1/2, 7/32).")


if __name__ == "__main__":
    check_probes()
    check_encoding()
