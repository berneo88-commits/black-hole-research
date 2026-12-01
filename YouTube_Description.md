# Why Black Holes Have Bright Rings | Schwarzschild Explained in Lean

Why does a black hole have a bright ring if light cannot escape from inside it? Start with the hot accretion disk and the light bent around the shadow. Then follow the Schwarzschild equations from horizon radius to entropy and temperature, and see how Lean checks the algebra behind the Smarr relation.

Research by Brotherhood Labs  
Research by DeepSeek  
Video by Codex  
Narration by Microsoft Edge TTS  
Artwork generated with GPT Image

## Chapters

00:00 Why the rings shine  
00:10 The accretion disk  
00:24 Shadow and event horizon  
00:44 The Schwarzschild radius  
01:04 Area, entropy, and temperature  
01:25 The Smarr relation  
01:37 The Lean proof  
01:57 Credits

## Sources

- [Luminet, *Image of a spherical black hole with thin accretion disk* (1979)](https://articles.adsabs.harvard.edu/pdf/1979A%26A....75..228L)
- [Event Horizon Telescope, *First M87 Results. I. The Shadow of the Supermassive Black Hole* (2019)](https://doi.org/10.3847/2041-8213/ab0ec7)
- [Bardeen, Carter and Hawking, *The Four Laws of Black Hole Mechanics* (1973)](https://doi.org/10.1007/BF01645742)
- [Hawking, *Particle Creation by Black Holes* (1975)](https://doi.org/10.1007/BF02345020)
- [Smarr, *Mass Formula for Kerr Black Holes* (1973)](https://doi.org/10.1103/PhysRevLett.30.521)

## Reproduce the Lean check

From the repository root, run `lake build Schwarzschild` and then `lake env lean CheckSchwarzschild.lean`. The project pins Lean and Mathlib. The three identities use the standard Lean axioms `propext`, `Classical.choice`, and `Quot.sound`.
