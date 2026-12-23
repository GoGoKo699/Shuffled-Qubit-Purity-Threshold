"""Compare the fixed-loss exponent with a two-dimensional numerical search."""

from math import log, log1p

import numpy as np


def rate(x):
    """I(x) from natural logarithms, converted to bits."""
    if abs(x) == 1:
        return 1.0
    return ((1 + x) * log1p(x) + (1 - x) * log1p(-x)) / (2 * log(2))


def bisect(func, left, right):
    """Zero of a continuous increasing function, with endpoint roots allowed."""
    if func(left) > 1e-14 or func(right) < -1e-14:
        raise ValueError("Root is not bracketed")
    for _ in range(65):
        middle = (left + right) / 2
        if func(middle) < 0:
            left = middle
        else:
            right = middle
    return (left + right) / 2


def stationary_point(q):
    # Apply tanh to the stationarity equation to avoid atanh(1).
    def residual(x):
        u = (2 * x - q) / q
        v = (q - x) / (1 - q)
        return 2 * u / (1 + u * u) - v

    return bisect(residual, max(q / 2, 2 * q - 1), q / (2 - q))


def formula(q, rho):
    x_star = q / (2 - q)
    if rho >= rate(x_star):
        return x_star, q - x_star, 0.0
    x_rho = bisect(lambda x: rate(x) - rho, 0, x_star)
    x = max(stationary_point(q), x_rho)
    y = q - x
    exponent = (1 - q) * rate(y / (1 - q)) + q * rate((x - y) / q) - rho
    return x, y, exponent


def grid_rate(x):
    """Compute 1 - binary entropy directly on an array, including endpoints."""
    p = np.clip((1 - x) / 2, 0, 1)
    tiny = np.finfo(float).tiny
    return (1 + p * np.log2(np.maximum(p, tiny))
            + (1 - p) * np.log2(np.maximum(1 - p, tiny)))


def numerical_search(q, rho):
    """Search the entire feasible region, then refine near the best grid point.

    Variable s parametrizes y along each feasible vertical slice. The grid
    does not use the stationary point, I inverse, or the purity threshold.
    """
    xmin = max(0, 2 * q - 1)
    xlo, xhi, slo, shi = xmin, 1.0, 0.0, 1.0
    for step in range(12):
        xs, dx = np.linspace(xlo, xhi, 129, retstep=True)
        ss, ds = np.linspace(slo, shi, 129, retstep=True)
        x = xs[:, None]
        ymin = np.abs(x - q)
        ymax = np.minimum(x + q, 1 - q)
        y = ymin + ss[None, :] * (ymax - ymin)
        cost = ((1 - q) * grid_rate(y / (1 - q))
                + q * grid_rate((x - y) / q)
                - np.minimum(rho, grid_rate(x)))
        i, j = np.unravel_index(np.argmin(cost), cost.shape)
        xlo, xhi = max(xmin, xs[i] - 2 * dx), min(1, xs[i] + 2 * dx)
        # A small change in x can move the optimum far along a short slice.
        # Keep each full vertical range for the first three scans.
        if step >= 2:
            slo, shi = max(0, ss[j] - 2 * ds), min(1, ss[j] + 2 * ds)
    return xs[i], y[i, j], cost[i, j]


def compare(q, rho):
    expected = formula(q, rho)
    observed = numerical_search(q, rho)
    if not np.isclose(expected[2], observed[2], atol=1e-10, rtol=0):
        raise AssertionError((q, rho, expected, observed))
    # Above threshold multiple minimizers can attain zero.
    if rho < rate(q / (2 - q)):
        np.testing.assert_allclose(expected[:2], observed[:2], atol=2e-7, rtol=0)
    return expected, observed


def main():
    cases = 0
    for q in (0.05, 0.125, 0.25, 0.4, 0.5, 0.625, 0.75, 0.875, 0.95):
        crossover = rate(stationary_point(q))
        threshold = rate(q / (2 - q))
        for rho in (0, crossover / 2, crossover, (crossover + threshold) / 2,
                    threshold, (threshold + 1) / 2):
            compare(q, rho)
            cases += 1

    q, rho = 0.5, 0.075
    predicted, grid = compare(q, rho)
    threshold = rate(q / (2 - q))
    np.testing.assert_allclose(threshold, 0.08170416594551, atol=1e-13, rtol=0)
    np.testing.assert_allclose(predicted[2], 0.00136024736545, atol=1e-13, rtol=0)
    print(f"Two-dimensional search passed for {cases + 1} parameter pairs.")
    print(f"Purity threshold at q = {q}: {threshold:.14f}")
    print(f"q = {q}, rho = {rho}")
    print(f"  Formula minimizer: x = {predicted[0]:.10f}, y = {predicted[1]:.10f}")
    print(f"  Formula exponent:  {predicted[2]:.14f}")
    print(f"  Grid exponent:     {grid[2]:.14f}")


if __name__ == "__main__":
    main()
