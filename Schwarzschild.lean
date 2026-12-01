/-
  Black hole thermodynamics: the ALGEBRA layer, kernel-checked.

  Natural units G = c = hbar = k_B = 1. What this proves: the defining relations of a
  Schwarzschild black hole are mutually consistent — area, entropy, temperature, and the
  Smarr relation M = 2 T S. What it cannot prove: the Penrose singularity theorem, the area
  theorem, or anything about the information paradox. Mathlib has no Lorentzian geometry;
  those are cited in the survey, not formalised.

  The `1/4` in the entropy is the load-bearing number and it is checked here, exactly.
-/
import Mathlib

namespace Claims

noncomputable section

/-- Schwarzschild radius, `r_s = 2 M` in units `G = c = 1`. -/
def schwarzschildRadius (M : ℝ) : ℝ := 2 * M

/-- Horizon area, `A = 4 pi r_s^2`. -/
def horizonArea (M : ℝ) : ℝ := 4 * Real.pi * (schwarzschildRadius M) ^ 2

/-- Bekenstein–Hawking entropy, `S = A / 4`. -/
def bekensteinHawkingEntropy (M : ℝ) : ℝ := horizonArea M / 4

/-- Hawking temperature, `T = 1 / (8 pi M)`. -/
def hawkingTemperature (M : ℝ) : ℝ := 1 / (8 * Real.pi * M)

/-- The area is `16 pi M^2`. -/
theorem horizonArea_eq (M : ℝ) : horizonArea M = 16 * Real.pi * M ^ 2 := by
  unfold horizonArea schwarzschildRadius
  ring

/-- The entropy is `4 pi M^2` — the `1/4` applied to the area. -/
theorem entropy_eq (M : ℝ) : bekensteinHawkingEntropy M = 4 * Real.pi * M ^ 2 := by
  unfold bekensteinHawkingEntropy horizonArea schwarzschildRadius
  ring

/-- Smarr relation: `M = 2 T S` for Schwarzschild. -/
theorem smarr (M : ℝ) (hM : M ≠ 0) :
    2 * hawkingTemperature M * bekensteinHawkingEntropy M = M := by
  unfold hawkingTemperature bekensteinHawkingEntropy horizonArea schwarzschildRadius
  field_simp
  ring

end
end Claims
