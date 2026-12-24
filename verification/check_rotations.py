"""Deterministic checks of the unflagged channel bound and norm witness."""
from math import erf, exp, pi, sqrt

import numpy as np


def factors():
    """The Pauli attenuation, commutator and two transverse noise widths."""
    A = np.array([1-2/8, 1-2/8, 1.0]) * (1-1/5)
    D = 1-A**2
    cof = np.roll(A, 1)*np.roll(A, -1)
    t = np.sqrt(D)*(A+cof)/sqrt(D.prod())
    np.testing.assert_allclose(t, [9/4, 9/4, 29/16], atol=1e-14, rtol=0)
    # The Jacobian in the equatorial witness uses both transverse gains.
    assert abs(np.prod(A[1:]/np.sqrt(D[1:])) - 1) < 1e-14
    return t


def verify_kernel(t):
    """Recover the twisted Gaussian from displaced number-state overlaps."""
    z = np.array([[0., 0.], [.15, 0.], [0., .15], [.7, -.4], [-.2, .3]])
    d2 = ((z[:, None] - z[None, :])**2).sum(axis=2)
    area = z @ np.array([[0, 1], [-1, 0]]) @ z.T
    target = np.exp(-d2/2 - 1j*t*area)
    eig = np.linalg.eigvalsh(target)[0]
    if t <= 1:
        assert eig >= -1e-12
        return
    assert eig < -1e-5
    q = (1-t)/(1+t)
    result = np.zeros_like(target)
    total = 0
    previous, current = np.zeros_like(d2), np.ones_like(d2)
    phase = np.exp(-t*d2/2 - 1j*t*area)
    for h in range(48):
        weight = (1-q)*q**h
        gram = phase*current
        assert np.linalg.eigvalsh(gram)[0] >= -1e-12
        result += weight*gram
        total += abs(weight)
        previous, current = current, ((2*h+1-t*d2)*current-h*previous)/(h+1)
    np.testing.assert_allclose(result, target, atol=1e-13, rtol=0)
    assert abs(total-t) < 1e-13


def overlap(side, k):
    """Integral of exp(-k x^2) times the relative overlap of two intervals."""
    return sqrt(pi/k)*erf(side*sqrt(k)) + (exp(-k*side**2)-1)/(side*k)


def check_windows():
    s = 1/2
    t = 9*s/4
    last = last_purity = 0
    for power in [2, 6, 10, 14, 18]:
        d = 2**power
        side = sqrt(pi*d/s)
        witness = t*overlap(side, .5)**2/(2*pi)
        scaled_purity = (s/pi)*overlap(side, s*(3/4)**2)*overlap(side, s*(4/3)**2)
        assert last < witness < t and last_purity < scaled_purity < 1
        print(f"rank {d:6d}   witness {witness:.8f}   scaled purity {scaled_purity:.8f}")
        last, last_purity = witness, scaled_purity
    assert t-last < .002 and 1-last_purity < .002


if __name__ == "__main__":
    print("Axial factors", factors())
    for s in [2/5, 4/9, 1/2, 1]:
        verify_kernel(9*s/4)
    check_windows()
    print("Rotation checks passed.")
