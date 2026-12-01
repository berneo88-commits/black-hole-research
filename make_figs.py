#!/usr/bin/env python3
"""make_figs.py -- regenerate the figures used by the black hole PDF.

fig1_thermo.png : Hawking temperature T = 1/(8 pi M) and entropy S = 4 pi M^2 vs mass
                  (Planck units; logarithmic mass axis on the left panel).
fig2_page.png   : the Page curve — Hawking's monotonic radiation entropy vs unitary
                  evaporation. Schematic: the axes are in units of the evaporation time
                  and the Bekenstein-Hawking entropy, so only the SHAPE is meaningful.

Run:  python3 make_figs.py
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9})

# ---- Fig 1 -----------------------------------------------------------------
M = np.logspace(-1, 2, 400)
T = 1.0 / (8 * np.pi * M)
S = 4 * np.pi * M ** 2

fig, ax = plt.subplots(1, 2, figsize=(11.0, 3.9))
ax[0].loglog(M, T, lw=2, color="#8a2b1f")
ax[0].set_xlabel("mass  M  [Planck masses]")
ax[0].set_ylabel("Hawking temperature  T  [Planck units]")
ax[0].set_title("T = 1/(8πM)   — smaller holes are hotter")
ax[0].grid(True, which="both", alpha=0.25)


ax[1].plot(M, S, lw=2, color="#1f4e8a")
ax[1].set_xlabel("mass  M  [Planck masses]")
ax[1].set_ylabel("entropy  S = A/4")
ax[1].set_title("S = 4πM²   — the area law, quadratic in mass")
ax[1].grid(True, alpha=0.25)
fig.tight_layout()
fig.savefig("fig1_thermo.png", dpi=200)
print("fig1_thermo.png")

# ---- Fig 2 (schematic: shape only) -----------------------------------------
tau = 1.0
t = np.linspace(0, tau, 400)
hawking = t / tau
page = np.minimum(t / (tau / 2), (1 - t / tau) / (tau / 2))

fig, ax = plt.subplots(figsize=(7.2, 3.8))
ax.plot(t, hawking, lw=2, ls="--", color="#8a2b1f",
        label="Hawking 1976 — radiation entropy rises, never returns")
ax.plot(t, page, lw=2.2, color="#1f4e8a", label="unitary evaporation — Page curve")
ax.axvline(tau / 2, color="#444", ls=":", lw=1)
ax.text(tau / 2 + 0.01, 0.06, "Page time", fontsize=8, color="#444")
ax.set_xlabel("schematic time (fraction of evaporation time)")
ax.set_ylabel("radiation entropy (normalized)")
ax.set_title("Schematic radiation entropy during evaporation")
ax.set_xlim(0, tau)
ax.set_ylim(0, 1.1)
ax.legend(fontsize=8, loc="upper center", frameon=False)
ax.grid(True, alpha=0.25)
fig.tight_layout()
fig.savefig("fig2_page.png", dpi=200)
print("fig2_page.png")

# ---- Fig 3: Page's formula vs simulation ------------------------------------
from scipy.special import digamma  # noqa: E402

d = np.array([4, 8, 16, 32, 64, 128])
pred = digamma(d ** 2 + 1) - digamma(d + 1) - (d - 1) / (2 * d)
# measured means from page_formula_check.py (200 samples each, seed 20261201)
meas_d = np.array([8, 16, 32, 64])
meas = np.array([1.58450, 2.27553, 2.96846, 3.65861])
err = np.array([0.00416, 0.00207, 0.00117, 0.00056])

fig, ax = plt.subplots(figsize=(7.2, 3.9))
ax.plot(d, pred, lw=2, color="#1f4e8a", label="Page formula: $\\langle S_A\\rangle$")
ax.plot(d, np.log(d) - 0.5, lw=1, ls=":", color="#444", label="asymptote  ln d − 1/2")
ax.errorbar(meas_d, meas, yerr=err, fmt="o", ms=5, color="#8a2b1f",
            capsize=3, label="simulation, 200 random pure states")
ax.set_xscale("log")
ax.set_xlabel("subsystem dimension  d   (m = n = d)")
ax.set_ylabel("entanglement entropy  $S_A$  [nats]")
ax.set_title("Mean entropy of Haar-random pure states")
ax.grid(True, which="both", alpha=0.25)
ax.legend(fontsize=8, frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig("fig3_page_formula.png", dpi=200)
print("fig3_page_formula.png")

# ---- Fig 4: temperature crossover and idealized mass loss -------------------
from evaporation_check import (
    CMB_TEMPERATURE,
    SOLAR_MASS,
    crossover_mass,
    mass_fraction,
    temperature,
)

mass = np.logspace(3, 40, 650)
elapsed = np.linspace(0, 0.999, 600)
remaining = mass_fraction(elapsed)

fig, ax = plt.subplots(1, 2, figsize=(11.0, 3.9))
ax[0].loglog(mass, temperature(mass), lw=2, color="#8a2b1f")
ax[0].axhline(CMB_TEMPERATURE, color="#555", ls=":", lw=1, label="Present CMB: 2.725 K")
ax[0].scatter(crossover_mass(CMB_TEMPERATURE), CMB_TEMPERATURE, color="#8a2b1f", zorder=4)
ax[0].scatter(SOLAR_MASS, temperature(SOLAR_MASS), color="#1f4e8a", zorder=4, label="One solar mass")
ax[0].set(xlabel="Mass (kg)", ylabel="Hawking temperature (K)", title="Smaller black holes are hotter")
ax[0].legend(fontsize=8, loc="upper right")

ax[1].plot(elapsed, remaining, lw=2, color="#1f4e8a", label="Mass / initial mass")
ax[1].plot(elapsed, 1 / remaining, lw=2, ls="--", color="#8a2b1f", label="Temperature / initial temperature")
ax[1].set(xlabel="Fraction of idealized lifetime elapsed", ylabel="Relative to initial value",
          title="Idealized mass loss and heating", yscale="log")
ax[1].legend(fontsize=8, loc="upper left")
for panel in ax:
    panel.grid(True, which="both", alpha=0.22)
fig.tight_layout()
fig.savefig("fig4_evaporation.png", dpi=200)
print("fig4_evaporation.png")
