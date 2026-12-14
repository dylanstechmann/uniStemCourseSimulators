# Case Analysis: Pole–Zero Degeneracy, Aliasing Ambiguity, and Model Identifiability in Synthetic LTI Systems

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or clinical-device claims.

## 1. Why Scalar or Magnitude-Only Observations Fail Uniqueness

Matching a single summary metric—such as DC gain, one sinusoidal amplitude, or one aliased frequency peak—never uniquely identifies a linear system or its underlying input spectrum. Three structural degeneracies recur across signals and systems:

1. **Pole-Order / Bandwidth Degeneracy:** A first-order model $H_1(s) = \frac{K \omega_1}{s + \omega_1}$ and a second-order model $H_2(s) = \frac{K \omega_2^2}{(s + \omega_2)^2}$ share identical DC gain $K$, and at any chosen probe frequency $\omega_0$, choosing $\omega_2$ appropriately matches $|H_1(j\omega_0)| = |H_2(j\omega_0)|$ too. Multi-frequency sweeps across decades (separating $-20\text{ dB/dec}$ from $-40\text{ dB/dec}$ roll-off) break this magnitude degeneracy.
2. **Minimum-Phase vs. All-Pass Phase Degeneracy:** Multiplying a minimum-phase transfer function $H_{\min}(s)$ by a causal right-half-plane-zero all-pass factor $H_{\text{ap}}(s) = \frac{a - s}{a + s}$ ($a > 0$) preserves **exact magnitude equality** $|H_{\text{total}}(j\omega)| = |H_{\min}(j\omega)|$ across **all frequencies** $\omega \in (-\infty, \infty)$! No magnitude-only Bode measurement can distinguish them. Only phase, group-delay ($\tau_{\text{ap}}(0) = 2/a\text{ s}$), or step-response initial-undershoot probes break minimum-phase vs. non-minimum-phase equivalence.
3. **Single-Rate Aliasing Degeneracy:** Sampling a high-frequency real cosine $\cos(2\pi f_0 t)$ at a single fixed rate $f_{s,1}$ yields identical sample values $x[n]$ to a baseband cosine $\cos(2\pi f_{\text{alias}} t)$ whenever $f_0 = k f_{s,1} \pm f_{\text{alias}}$. Acquiring a second synchronized capture at a coprime or shifted rate $f_{s,2}$ separates the folded trajectory ($|f_0 - k' f_{s,2}| \neq f_{\text{alias}}$) unless $f_0$ happens to satisfy both congruences simultaneously.

## 2. Worked Example: Breaking Magnitude and Aliasing Degeneracies

1. **First- vs. Second-Order Separation:** Compare $H_1(s) = \frac{50}{s + 50}$ and $H_2(s) = \frac{2500}{(s + 50)^2}$. Both give DC gain $1.0$, yet at $\omega = 150\text{ rad/s}$ ($\omega / 50 = 3$), $|H_1(j150)| = 1/\sqrt{10}$ while $|H_2(j150)| = 1/10$, separating by $20\log_{10}(\sqrt{10}) = 10.0\text{ dB}$.
2. **All-Pass Group Delay Probe:** Augmenting $H_1(s)$ with $H_{\text{ap}}(s) = \frac{100 - s}{100 + s}$ leaves $|H(j\omega)|$ unchanged at every frequency while adding $2/100 = 20.0\text{ ms}$ of excess low-frequency group delay.
3. **Dual-Rate Aliasing Probe:** Tones at $f_0 = 1250\text{ Hz}$ and $f_1 = 250\text{ Hz}$ both alias to $250\text{ Hz}$ at $f_{s,1} = 1000\text{ Hz}$. Re-sampling at $f_{s,2} = 1100\text{ Hz}$ moves $1250\text{ Hz}$ to $|1250 - 1100| = 150\text{ Hz}$ while $250\text{ Hz}$ stays at $250\text{ Hz}$, creating a $100\text{ Hz}$ separation.

## 3. Model Assumptions and Scope Boundaries

Dual-rate disambiguation assumes stationary tone frequencies across consecutive captures and ignores clock phase noise. All identifiability tests apply strictly to mathematical synthetic models and make no claims about physical hardware validation, RF spectrum authorization, or clinical signal diagnosis.
