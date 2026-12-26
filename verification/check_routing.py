"""Physical matrix checks for the hidden routing proof. Requires NumPy."""

from itertools import combinations, permutations
from math import cos, log2, pi, sin, sqrt

import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
PAULI = (X, Y, Z)


def tensor(factors):
    result = 1
    for factor in factors:
        result = np.kron(result, factor)
    return result


def noise(a):
    flipped = (7 * a + Z @ a @ Z) / 8
    return (4 * flipped + np.trace(flipped) * I / 2) / 5


def choi(channel):
    return np.block([[channel(np.outer(i, j)) for j in I] for i in I]) / 2


def ppt(f, u):
    tau = (I + sum(v * p for v, p in zip(u, PAULI))) / 2
    j = choi(lambda a: noise(f * a + (1 - f) * np.trace(a) * tau))
    return 4 * j.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4)


def root(fun):
    lo, hi = 0., 1.
    for _ in range(55):
        mid = (lo + hi) / 2
        if fun(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def check_restricted_twirl():
    # At m=3 only spin one half survives the cutoff. Keep the whole Choi reference.
    perm = [np.eye(8).reshape(2, 2, 2, 8).transpose(*order, 3).reshape(8, 8)
            for order in permutations(range(3))]
    low = np.eye(8) - sum(perm) / 6
    vectors = [(u @ low).T.ravel() for u in perm]
    j = sum(np.outer(v, v) for v in vectors) / 6
    # Six axial directions reproduce spherical moments through order three.
    q = sum(tensor([(I + sign * p / 3) / 2] * 3)
            for sign in (-1, 1) for p in PAULI) / 6
    weight = np.trace(low @ q).real
    reference = np.kron(np.eye(8), q)
    assert abs(weight - 4/9) < 1e-12
    assert abs(np.linalg.eigvalsh((4 / weight) * reference - j)[0]) < 1e-12
    assert np.linalg.eigvalsh((2 / weight) * reference - j)[0] < -.49


def check_directions():
    def cost(s):
        p = (1 + s) / 2
        return 1 + p * log2(p) + (1 - p) * log2(1 - p)

    radius = root(lambda s: cost(s) - 1/5)
    critical = root(lambda f: -np.linalg.eigvalsh(ppt(f, (0, 0, radius)))[0])
    assert abs(radius - 0.51399229238209) < 1e-12
    assert abs(critical - 0.48089404824812) < 1e-12
    assert np.linalg.eigvalsh(ppt(.45, (0, 0, 1)))[0] < 0
    assert np.linalg.eigvalsh(ppt(critical + .001, (0, 0, radius)))[0] < 0
    for f, s in ((.45, .75), (critical, radius)):
        a, b = .6 * f, .8 * f
        pole = np.linalg.det(ppt(f, (0, 0, s))).real
        for theta in np.linspace(0, pi, 61):
            for phi in (0., .41, 1.8):
                u = s * np.array([sin(theta)*cos(phi), sin(theta)*sin(phi), cos(theta)])
                matrix = ppt(f, u)
                w = np.linalg.norm((1 - f) * np.array([.6, .6, .8]) * u)**2
                z = .8 * (1 - f) * u[2]
                predicted = (1 - b*b - w)**2 - 4*a*a*(1+b)**2 - 4*(b*b-a*a)*z*z
                assert abs(np.linalg.det(matrix) - predicted) < 1e-12
                assert predicted >= pole - 1e-12
                assert np.linalg.eigvalsh(matrix)[0] >= -1e-12
    print(f"Entropy radius {radius:.10f}, critical fraction {critical:.10f}")


def check_weak_measurement():
    nodes, weights = np.polynomial.hermite.hermgauss(48)
    j = choi(noise)
    vals, basis = np.linalg.eigh(j)
    whiten = (basis * vals**(-.5)) @ basis.conj().T
    lower = 1.
    for p in PAULI:
        for n in (1, 2, 3):
            averaged = np.zeros((4**n, 4**n), dtype=complex)
            for node, weight in zip(nodes, weights):
                angle = node / sqrt(2 * n)
                u = cos(angle) * I + 1j * sin(angle) * p
                rotated = choi(lambda a: noise(u @ a @ u.conj().T))
                averaged += weight / sqrt(pi) * tensor([whiten @ rotated @ whiten] * n)
            lower = min(lower, np.linalg.eigvalsh(averaged)[0])

            # Integrate the Gaussian Kraus entries independently of the Choi test.
            spectrum = np.arange(-n, n+1, 2) / n
            delta = spectrum[:, None] - spectrum[None, :]
            kernel = sum(w * np.exp(1j * x * sqrt(n/2) * delta)
                         for w, x in zip(weights, nodes)) / sqrt(pi)
            # Remove the quadrature weight from each pair of Kraus densities.
            shifted = nodes[:, None] - sqrt(n/2) * spectrum
            kraus = np.exp((nodes[:, None]**2 - shifted**2) / 2)
            direct = (kraus.T * weights) @ kraus / sqrt(pi)
            np.testing.assert_allclose(kernel, direct, atol=1e-12, rtol=0)
            np.testing.assert_allclose(direct, np.exp(-n * delta**2 / 8), atol=1e-12, rtol=0)
    assert abs(lower - .68831248) < 1e-8
    print(f"Smallest normalized Choi eigenvalue sampled {lower:.8f}")


def check_sampling(n=5):
    for p in PAULI:
        local = [tensor([I]*i + [p] + [I]*(n-i-1)) for i in range(n)]
        mean = sum(local) / n
        for size in range(1, n+1):
            differences = [sum(group) / size - mean for group in combinations(local, size)]
            actual = sum(d @ d for d in differences) / len(differences)
            predicted = (n-size) * (np.eye(2**n) - mean @ mean) / (size*(n-1))
            np.testing.assert_allclose(actual, predicted, atol=1e-12, rtol=0)
    print("All five-qubit subset operator identities passed.")


if __name__ == "__main__":
    check_restricted_twirl()
    check_directions()
    check_weak_measurement()
    check_sampling()
