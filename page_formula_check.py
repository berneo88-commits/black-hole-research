#!/usr/bin/env python3
"""page_formula_check.py -- reproduce Page's average-entanglement formula.

Page (1993): for a Haar-random pure state on H_A (x) H_B with m = dim A <= n = dim B,

    <S_A> = digamma(m n + 1) - digamma(n + 1) - (m - 1) / (2 n)

which for m = n = d reduces to  <S_A> ~ ln d - 1/2.

This script samples random pure states, computes the exact von Neumann entropy of rho_A,
and compares the sample mean with the formula. The formula is the analytic answer; the
simulation is the check. Reported: mean, standard error, and the relative gap.
"""
import numpy as np
from scipy.special import digamma

rng = np.random.default_rng(20261201)


def random_pure(dA, dB):
    psi = rng.normal(size=dA * dB) + 1j * rng.normal(size=dA * dB)
    psi /= np.linalg.norm(psi)
    return psi.reshape(dA, dB)


def entropy_A(psi):
    rho = psi @ psi.conj().T
    ev = np.linalg.eigvalsh(rho)
    ev = ev[ev > 1e-14]
    return float(-np.sum(ev * np.log(ev)))


def page_formula(m, n):
    return digamma(m * n + 1) - digamma(n + 1) - (m - 1) / (2 * n)


def check(m, n, samples=200):
    vals = np.array([entropy_A(random_pure(m, n)) for _ in range(samples)])
    mean = vals.mean()
    se = vals.std(ddof=1) / np.sqrt(samples)
    pred = page_formula(m, n)
    return mean, se, pred


if __name__ == "__main__":
    print(f"{'m':>4} {'n':>4} {'samples':>8} {'mean S_A':>10} {'std err':>9} "
          f"{'Page formula':>13} {'gap':>9} {'gap/se':>7}")
    rows = []
    for m, n, S in [(8, 8, 200), (16, 16, 200), (32, 32, 200), (64, 64, 200),
                    (8, 64, 200), (16, 128, 200)]:
        mean, se, pred = check(m, n, S)
        gap = mean - pred
        rows.append((m, n, S, mean, se, pred, gap, gap / se))
        print(f"{m:>4} {n:>4} {S:>8} {mean:>10.5f} {se:>9.5f} {pred:>13.5f} "
              f"{gap:>9.5f} {gap/se:>7.2f}")
    print("\nln(m) - 1/2 reference for the square cases:")
    for m, n, S, mean, se, pred, gap, z in rows:
        if m == n:
            print(f"  d={m:>3}: formula {pred:.4f}   ln d - 1/2 = {np.log(m)-0.5:.4f}")
