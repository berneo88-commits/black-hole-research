# Black Hole Research

**Research by Brotherhood Labs · Research by DeepSeek · Video by Codex**

Why does a black hole appear with bright rings? Hot plasma emits the light, and curved spacetime bends it. This explainer connects that image to Schwarzschild thermodynamics and shows how to reproduce two established results.

- [Read the research explainer](Black_Hole_Research_2026-12-01.md) or [download the PDF](Black_Hole_Research_2026-12-01.pdf).
- [Download the animated video](Black_Hole_Explainer.mp4) and [English captions](Black_Hole_Explainer.en.srt). The artwork is a GPT Image illustration, and narration is by Microsoft Edge TTS.

## Reproduce the checks

### Schwarzschild algebra in Lean

In natural units, the model sets the radius to $2M$, the entropy to $A/4$, and the temperature to $1/(8\pi M)$. Lean checks the consequences $A=16\pi M^2$, $S=4\pi M^2$, and $2TS=M$ for nonzero mass. The physics enters through the definitions in [Schwarzschild.lean](Schwarzschild.lean).

With [Elan](https://github.com/leanprover/elan) installed, run:

```sh
lake exe cache get
lake build Schwarzschild
lake env lean CheckSchwarzschild.lean
```

The three axiom reports contain `propext`, `Classical.choice`, and `Quot.sound`.

### Page’s mean entropy

The [Python script](page_formula_check.py) samples 200 Haar-random pure states at each of six dimension pairs and compares the sample means with Page’s analytic expectation. All six estimates were within two estimated standard errors.

```sh
python3 -m pip install -r requirements.txt
python3 page_formula_check.py
```

Run `python3 make_figs.py` and `python3 build_bh_pdf.py` to rebuild the figures and PDF.
