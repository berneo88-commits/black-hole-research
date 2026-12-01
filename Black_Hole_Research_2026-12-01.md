# Black Hole Research — what is proved, what is modelled, what is still open (2026-12-01)

**Research by Brotherhood Labs. Research by DeepSeek. Video by Codex.**

This explainer surveys established results and reproduces two of them: three algebraic identities for a Schwarzschild black hole checked in Lean, and a numerical test of the mean entanglement entropy of Haar-random quantum states. It also works through a simplified evaporation model and explains where its predictions stop.

## 1. Classical theorems and semiclassical predictions

| result | author / year | status |
|---|---|---|
| **Singularity theorem** — a closed trapped surface implies future null geodesic incompleteness under the null convergence and global assumptions, including a noncompact Cauchy surface | Penrose 1965 (Nobel 2020) | **theorem** |
| **Area theorem** — event horizon area is nondecreasing under suitable global conditions and the null energy condition | Hawking 1971 | **theorem** under energy conditions |
| **Four laws of black hole mechanics** (analogy with thermodynamics) | Bardeen–Carter–Hawking 1973 | **theorem** (classical) |
| **Bekenstein–Hawking entropy** — `S = k_B·A/(4ℓ_P²)` | Bekenstein 1973; Hawking 1974 | **established** as a formula; a full statistical derivation in general is **not** |
| **Hawking radiation** — Schwarzschild temperature `T_H = ℏc³/(8πGMk_B)` | Hawking 1974–75 | **semiclassical prediction**, unobserved for astrophysical black holes |
| **Kerr metric** — uniqueness for stationary, asymptotically flat vacuum black holes under the regularity and horizon hypotheses of the relevant theorem | Kerr 1963; uniqueness theorems 1970s | **theorems** |

Solar-mass scale for orientation: `r_s = 2GM/c² ≈ 2.95 km` for 1 M☉; `T_H ≈ 6.2×10⁻⁸ K`
(M/M☉)⁻¹ — far below the cosmic microwave background for a solar-mass black hole.

## 2. Thermodynamics

```
dM = (κ/8π) dA + Ω dJ + Φ dQ        (first law)
S  = k_B A / (4 ℓ_P²)               (entropy)
T  = κ / (2π)                      (temperature in natural units)
```

The first law uses G = c = 1. The temperature written above additionally sets ℏ = k_B = 1, while the entropy equation displays those constants through k_B and the Planck length. The plots use natural units throughout.

![Fig. 1 - Hawking temperature and the area law. Left: T = 1/(8πM), so smaller holes are hotter. Right: S = 4πM², quadratic in mass.](fig1_thermo.png)

## 3. The information paradox — the central open problem

- **Hawking 1976:** the semiclassical calculation leads to an approximately thermal spectrum, with greybody corrections. If evaporation ends completely and the outgoing state retains the mixed-state character of the semiclassical description, a pure initial state would evolve to a mixed state.
- **The tension:** unitary quantum evolution preserves purity. The semiclassical evaporation argument points toward a mixed final radiation state under its assumptions.
- **Page curve (1993):** for a typical pure state and complete evaporation, Page’s argument motivates a radiation entropy that grows and then falls back to zero. The time profile depends on the model.
- **Island formula / replica wormholes (2019–2020):** Penington; Almheiri–Engelhardt–Marolf–Maxfield;
  Almheiri–Hartman–Maldacena–Shaghoulian–Tajdini. In controlled models, island calculations recover the expected Page curve for the radiation entropy. Some models separately give information reconstruction results under additional assumptions.
- **Status:** the paradox is *resolved in models* (holographic and toy gravities) and **not**
  resolved for the real 4D theory. "Solved" is an overclaim; "understood in a tractable class" is
  accurate.

![Fig. 2 - schematic Page curves. Dashed: semiclassical expectation. Solid: unitary evaporation from a pure initial state. The slopes and peak location are illustrative.](fig2_page.png)

## 4. Holography — why black holes became central to quantum information

- **AdS/CFT (Maldacena 1997):** a black hole in AdS is dual to a thermal state in the CFT. Thermal entropy in the boundary theory accounts for black-hole entropy in suitable holographic examples. Strominger and Vafa independently derived the area law for a class of extremal black holes.
- **Ryu–Takayanagi (2006):** in the static leading-order setting, the entanglement entropy of a CFT region is the area of the relevant minimal surface divided by 4G in the dual bulk. Quantum information became geometric.
- **Error correction:** the bulk is encoded in the boundary like a quantum error-correcting code
  (Almheiri–Dong–Harlow 2014). This is the current best picture of how information can be both
  "inside" and "recoverable".

## 5. Observations — what we have actually seen

| observation | year | what it shows |
|---|---|---|
| **LIGO/Virgo mergers** | 2015– | gravitational waves from black hole binaries; ringdown consistent with Kerr |
| **EHT M87\*** | 2019 | emission ring consistent with the predicted shadow, with inferred mass (6.5 ± 0.7)×10⁹ M☉ |
| **EHT Sgr A\*** | 2022 | emission ring consistent with Kerr for the ~4×10⁶ M☉ galactic centre object |
| **S-stars / GRAVITY** | 2018– | orbits consistent with a compact mass at Sgr A* |

The observations support the black-hole interpretation and constrain deviations from Kerr under the adopted models. The EHT measures emission and infers shadow properties by comparing with models. A global event horizon cannot be directly established from these observations.

## 6. Open problems — stated so they could be closed

| problem | status | what would close it |
|---|---|---|
| **Cosmic censorship** (singularities hidden) | **open** — no proof in general | a proof or a counterexample meeting the hypotheses of a precise formulation |
| **Singularity resolution** | **open** | a controlled quantum-gravity model that resolves the classical breakdown and recovers the expected semiclassical regime |
| **Information paradox in 4D** | **open** for the real theory | a controlled derivation for realistic four-dimensional evaporation |
| **Firewall paradox** (AMPS 2012) | **open** — complementarity vs monogamy | a consistent resolution or an experiment (none feasible) |
| **Final state of evaporation** | **open** — remnant / complete evaporation / information | theory |
| **Statistical derivation of `S = A/4`** | **partial** — exact in special cases (Strominger–Vafa), not general | a general counting |

## 7. Evidence ledger

| claim | class |
|---|---|
| Schwarzschild algebra (`A = 16πM²`, `S = 4πM²`, `M = 2TS`) | **proved**, kernel-checked in Lean 2026-12-01 (§8) |
| Penrose singularity theorem | **proved** (mathematics); **not** formalised |
| area theorem, four laws | **proved** under stated energy conditions |
| `S = A/4` | **established formula**; derivation exact only in special cases |
| Hawking radiation | **semi-classical result**, not observed |
| Page curve in holographic models | **computed in models** |
| information recovery in models | **computed in models** |
| cosmic censorship | **conjecture** |
| firewall | **paradox**, not resolved |

## 8. Checking Schwarzschild algebra in Lean

The Lean module defines the radius, area, entropy, and temperature in natural units. It checks consequences of those definitions over the real numbers. From the repository root, run:

```
lake build Schwarzschild
lake env lean CheckSchwarzschild.lean

#print axioms Claims.horizonArea_eq   ->  [propext, Classical.choice, Quot.sound]
#print axioms Claims.entropy_eq       ->  [propext, Classical.choice, Quot.sound]
#print axioms Claims.smarr            ->  [propext, Classical.choice, Quot.sound]

sorry count: 0
```

| theorem | statement |
|---|---|
| `horizonArea_eq` | `A = 16πM²` |
| `entropy_eq` | `S = 4πM²` — the `1/4` applied to the area |
| `smarr` | `M = 2TS` for Schwarzschild, exactly (`M ≠ 0`) |

### Scope of the formal proof

| layer | Lean | why |
|---|---|---|
| Schwarzschild algebra (`A`, `S`, `T`, Smarr) | **checked** | exact algebra over ℝ |
| Penrose singularity theorem and area theorem | Literature results | The module takes its physical formulas as inputs |
| Information paradox and island formula | Literature results | The module contains algebra over the real numbers |

## 9. Reproducing Page’s mean-entropy formula

Page conjectured the exact average entanglement entropy of a subsystem of a Haar-random pure state in 1993. Sen proved the formula in 1996. We compare it with a seeded Monte Carlo estimate.

### The formula

For a Haar-random pure state on `H_A ⊗ H_B`, with `m = dim A ≤ n = dim B`:

```text
<S_A> = digamma(m n + 1) - digamma(n + 1) - (m - 1) / (2 n)
```

For `m = n = d` this is `<S_A> ≈ ln d − 1/2`.

### The check

`page_formula_check.py`: 200 random complex Gaussian states per case, numerically evaluated von Neumann entropy
of the reduced density matrix, compared with the formula.

| m | n | mean S_A | std err | Page formula | gap | gap/se |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 8 | 1.58450 | 0.00416 | 1.58853 | −0.00403 | −0.97 |
| 16 | 16 | 2.27553 | 0.00207 | 2.27487 | +0.00066 | 0.32 |
| 32 | 32 | 2.96846 | 0.00117 | 2.96631 | +0.00216 | 1.85 |
| 64 | 64 | 3.65861 | 0.00056 | 3.65903 | −0.00042 | −0.74 |
| 8 | 64 | 2.01914 | 0.00072 | 2.01794 | +0.00120 | 1.66 |
| 16 | 128 | 2.71042 | 0.00037 | 2.71034 | +0.00008 | 0.23 |

Every sample mean lies within two estimated standard errors of the analytic mean. The largest discrepancy is 1.85 standard errors.

![Fig. 3 - Page's formula vs simulation. The line is the analytic average over Haar-random states; the points are 200-state sample means with standard errors. Figure shows the four equal-dimension cases.](fig3_page_formula.png)

The computation checks agreement with the known finite-dimensional expectation at six dimension pairs. Each case samples quantum states at fixed dimensions. An evaporation model would also need dynamics and a physical account of how the radiation couples to the remaining black hole.

## 10. How black holes grow and merge

Far from a black hole, its mass largely determines the strength of its gravitational pull. A star can stay in orbit, as observations of S-stars around Sgr A* show. Matter can fall directly on a capture trajectory. In an accretion disk, interactions transfer angular momentum outward so some matter can spiral inward. The bright disk is powered by the energy released outside the horizon.

A compact binary loses orbital energy to gravitational waves as it spirals inward. Other processes, including dynamical friction, can help bring massive objects together at larger separations. In GW150914, black holes with inferred masses of about 36 and 29 solar masses merged to form a remnant of about 62 solar masses. The gravitational waves carried energy equivalent to roughly three solar masses. [LIGO–Virgo discovery paper](https://doi.org/10.1103/PhysRevLett.116.061102)

The remnant rings down toward a stationary rotating black hole. A binary black hole in vacuum has no matter to eject. In a gas-rich environment the surrounding matter may produce a flare. No confirmed electromagnetic counterpart was found for GW150914. A flare associated with GW190521 was proposed as a candidate. [GW150914 follow-up](https://doi.org/10.3847/2041-8205/829/2/L28) · [GW190521 candidate](https://arxiv.org/abs/2006.14122)

## 11. Mergers, stars and the long-term fate of black holes

| Event | What happens |
|---|---|
| Black hole–black hole merger in vacuum | The remnant forms and settles while emitting gravitational waves. |
| Neutron star–black hole merger | If the neutron star is disrupted outside the horizon, some matter can escape and power a kilonova. Direct capture can leave little observable ejecta. |
| Gas-rich galaxy merger | Gas can compress and form many stars if it cools and fragments. Heating or removal of gas can suppress star formation. |

The first confirmed neutron star–black hole mergers, GW200105 and GW200115, had no detected electromagnetic counterpart. This illustrates why matter-rich progenitors alone do not guarantee a luminous transient. [LIGO–Virgo–KAGRA observations](https://ligo.org/detections/gw200105-gw200115/)

Black hole growth depends on the supply of matter and companions. In long-term cosmological scenarios, the supply dwindles and the cosmic background cools. A sufficiently isolated black hole then loses mass through Hawking radiation. [Adams and Laughlin, long-term evolution of astrophysical objects](https://arxiv.org/abs/astro-ph/9701131)

## 12. Why a black hole heats up as it evaporates

A black hole with the Sun’s mass has a Hawking temperature of only about 6.17 × 10⁻⁸ K. In an idealized thermal bath at today’s cosmic microwave background temperature of 2.725 K, a Schwarzschild black hole of roughly 4.50 × 10²² kg would be at the crossover between net absorption and net emission. For a one-solar-mass black hole, the background must fall to about 6.17 × 10⁻⁸ K, assuming its mass stays close to one solar mass and other incoming radiation and matter are negligible.

### The model

The Hawking temperature applies to a Schwarzschild black hole. For the power estimate, apply the Stefan–Boltzmann law to the horizon area as if it were a perfect blackbody. Integrating the resulting loss of mass-energy in vacuum gives the idealized lifetime and the remaining mass at time t.

```text
T(M)    = ℏ c³ / (8π G M k_B)
P(M)    = ℏ c⁶ / (15360π G² M²)
τ(M₀)   = 5120π G² M₀³ / (ℏ c⁴)
M(t)    = M₀ (1 − t/τ)^(1/3)
```

More detailed emission calculations use transmission probabilities called greybody factors and account for the particle species available at each temperature. Those effects change the predicted power and lifetime. [Hawking’s radiation calculation](https://doi.org/10.1007/BF02345020) · [Page’s emission-rate calculation](https://doi.org/10.1103/PhysRevD.13.198)

| Example | Mass (kg) | Hawking temperature (K) | Idealized power (W) | Idealized vacuum lifetime (years) |
|---|---:|---:|---:|---:|
| One solar mass | 1.99 × 10³⁰ | 6.17 × 10⁻⁸ | 9.00 × 10⁻²⁹ | 2.10 × 10⁶⁷ |
| Intermediate mass | 1.99 × 10³³ | 6.17 × 10⁻¹¹ | 9.00 × 10⁻³⁵ | 2.10 × 10⁷⁶ |
| Supermassive | 1.99 × 10³⁹ | 6.17 × 10⁻¹⁷ | 9.00 × 10⁻⁴⁷ | 2.10 × 10⁹⁴ |
| Hypothetical primordial | 1.00 × 10¹¹ | 1.23 × 10¹² | 3.56 × 10¹⁰ | 2.67 × 10⁹ |

Within this model, halving the mass doubles the temperature and quadruples the power. At half the original mass, one-eighth of the model lifetime remains. The black hole has negative heat capacity because its temperature increases as its mass-energy decreases.

![Fig. 4 - Left: Schwarzschild temperature with the present CMB crossover and one-solar-mass markers. Right: the idealized vacuum model through 99.9% of its lifetime.](fig4_evaporation.png)

### Where the calculation stops

Extrapolating the model toward zero mass makes the temperature and power diverge. Near the Planck scale, the semiclassical description loses reliability. The increasing power earlier in evaporation therefore gives no reliable prediction of a final burst. Whether the black hole evaporates completely or leaves a remnant remains open, as does the full account of how quantum information is preserved. [Semiclassical treatment of the endpoint](https://escholarship.org/uc/item/22v9z9n0)

## References

- [Penrose, Gravitational Collapse and Space-Time Singularities (1965)](https://doi.org/10.1103/PhysRevLett.14.57)
- [Hawking, Gravitational Radiation from Colliding Black Holes (1971)](https://doi.org/10.1103/PhysRevLett.26.1344)
- [Bardeen, Carter and Hawking, The Four Laws of Black Hole Mechanics (1973)](https://doi.org/10.1007/BF01645742)
- [Bekenstein, Black Holes and Entropy (1973)](https://doi.org/10.1103/PhysRevD.7.2333)
- [Smarr, Mass Formula for Kerr Black Holes (1973)](https://doi.org/10.1103/PhysRevLett.30.521)
- [Hawking, Particle Creation by Black Holes (1975)](https://doi.org/10.1007/BF02345020)
- [Hawking, Breakdown of Predictability in Gravitational Collapse (1976)](https://doi.org/10.1103/PhysRevD.14.2460)
- [Page, Average Entropy of a Subsystem (1993)](https://arxiv.org/abs/gr-qc/9305007)
- [Sen, Average Entropy of a Quantum Subsystem (1996)](https://arxiv.org/abs/hep-th/9601132)
- [Strominger and Vafa, Microscopic Origin of the Bekenstein–Hawking Entropy (1996)](https://arxiv.org/abs/hep-th/9601029)
- [Maldacena, The Large N Limit of Superconformal Field Theories and Supergravity (1997)](https://arxiv.org/abs/hep-th/9711200)
- [Ryu and Takayanagi, Holographic Derivation of Entanglement Entropy from AdS/CFT (2006)](https://arxiv.org/abs/hep-th/0603001)
- [Almheiri, Dong and Harlow, Bulk Locality and Quantum Error Correction in AdS/CFT (2014)](https://arxiv.org/abs/1411.7041)
- [Penington, Entanglement Wedge Reconstruction and the Information Paradox (2019)](https://arxiv.org/abs/1905.08255)
- [Almheiri et al., Replica Wormholes and the Entropy of Hawking Radiation (2019)](https://arxiv.org/abs/1911.12333)
- [EHT, First M87 Results I (2019)](https://doi.org/10.3847/2041-8213/ab0ec7)
- [EHT, First Sagittarius A* Results VI (2022)](https://arxiv.org/abs/2311.09484)
- [GRAVITY, Detection of Gravitational Redshift in the Orbit of S2 (2018)](https://doi.org/10.1051/0004-6361/201833718)
- [LVK, GW250114 Black Hole Spectroscopy](https://dcc.ligo.org/LIGO-P2500461-v7/public)
