# Case Analysis: Cryopreservation Parameter Identifiability, Kinetic Drift & Non-Clinical Scope Audit

## Learning aims

A cryobiology kinetic model that reproduces a single isothermal viability checkpoint to six decimal places can still misidentify the underlying injury exponent completely—and fail catastrophically the moment a protocol scales from $4.0\ \mathrm{M}$ moderate CPA loading up to $6.0\ \mathrm{M}$ vitrification! Across CPA toxicity kinetics, Arrhenius membrane permeability, and Kedem–Katchalsky osmotic transport, biophysicists repeatedly face **structural parameter non-identifiability**: two distinct physical hypotheses (quadratic vs. cubic CPA toxicity order; pre-exponential factor $L_{p,\mathrm{ref}}$ vs. activation energy $E_a$; water permeability $L_p$ vs. solute permeability $P_s$) produce **identical** scalar observables at a single operating point, collapsing the sensitivity Jacobian to rank 1 and rendering the Fisher information matrix singular ($\det \mathbf{F} = 0$).

This culminating case analysis proves Jacobian rank-1 structural non-identifiability across three cryobiological subsystems, computes exact pairwise model-discrimination signal-to-noise ratios ($\mathrm{SNR}_{\mathrm{disc}}$) between two degenerate CPA toxicity models **M1** and **M2** at a high vitrification probe ($6.00\ \mathrm{M}$) versus a near-crossover probe ($4.20\ \mathrm{M}$), designs minimal orthogonal experimental/computational probes to restore full rank, enforces conservative worst-case hold-time bounds under unresolved ambiguity, flags osmotic shock as an unmodeled confounder, and closes the 14-week curriculum with a transparent non-clinical scope audit.

## Case narrative: one clean $4.00\ \mathrm{M}$ toxicity reading, two conflicting kinetic laws

During a synthetic cryobiology calibration run at constant holding temperature $T_0 = 277.15\ \mathrm{K}$ ($4^\circ\mathrm{C}$) and single permeating CPA molarity $C_0 = 4.00\ \mathrm{M}$, the bench records an instantaneous chemical toxicity hazard rate of **$r_{\mathrm{meas}}(4.00\ \mathrm{M}) = 0.0320\ \mathrm{min}^{-1}$** with measurement noise floor $\sigma_r = 0.0010\ \mathrm{min}^{-1}$. Two computational modelers propose structurally different concentration-power laws that **both match $r(4.00\ \mathrm{M}) = 0.0320\ \mathrm{min}^{-1}$ identically**:

- **Model M1 (Quadratic concentration order $\alpha_1 = 2.0$):** Second-order pairwise solute–membrane interaction with prefactor $k_1 = 0.0320 / 4.00^2 = 0.002000\ \mathrm{M^{-2}\cdot min^{-1}}$:
  $$
  r_1(C) = k_1\,C^2 = 0.002000\,C^2.
  $$
- **Model M2 (Cubic cooperative order $\alpha_2 = 3.0$):** Steep third-order cooperative protein-hydration stripping with prefactor $k_2 = 0.0320 / 4.00^3 = 0.0005000\ \mathrm{M^{-3}\cdot min^{-1}}$:
  $$
  r_2(C) = k_2\,C^3 = 0.0005000\,C^3.
  $$
  Verify M2 at $C_0 = 4.00\ \mathrm{M}$: $0.0005000 \times 64.0 = 0.03200\ \mathrm{min}^{-1}$—exact agreement to every digit!

Sitting in the same synthetic notebook are two companion single-point calibration entries: (a) a single hydraulic conductivity measurement $L_p(277.15\ \mathrm{K}) = 0.120\ \mu\mathrm{m/(min\cdot MPa)}$ recorded at one temperature, and (b) a single volume snapshot $V(t_0) = 0.72\,V_0$ taken at one elapsed timestamp $t_0 = 30\ \mathrm{s}$ after stepping into $1.50\ \mathrm{M}$ DMSO. Can any amount of statistical post-processing extract $(k, \alpha)$, $(L_{p,\mathrm{ref}}, E_a)$, or $(L_p, P_s)$ uniquely from those single-point records?

## Derivation: Jacobian rank deficiency, Fisher singularity & minimal orthogonal probes

Formalize **local structural identifiability** using the $m \times p$ sensitivity Jacobian $\mathbf{J}$ mapping unknown parameter vector $\boldsymbol{\theta} \in \mathbb{R}^p$ to observation vector $\mathbf{y} \in \mathbb{R}^m$. Whenever only one scalar operating point is observed ($m = 1$) while estimating $p = 2$ coupled parameters—CPA toxicity $(k, \alpha)$ from $r(C_0) = k C_0^\alpha$, Arrhenius permeability $(L_{p,\mathrm{ref}}, E_a)$ from $L_p(T_0)$, or coupled transport $(L_p, P_s)$ from $V(t_0)$—the Jacobian collapses to a single $1 \times 2$ row:

$$
\mathbf{J} = \begin{bmatrix} \dfrac{\partial y}{\partial \theta_1} & \dfrac{\partial y}{\partial \theta_2} \end{bmatrix}, \qquad \mathrm{rank}(\mathbf{J}) \le \min(m, p) = 1 < 2.
$$

Evaluating explicitly for power-law toxicity $r(C_0) = k C_0^\alpha$ at single molarity $C_0$:

$$
\mathbf{J}_{\mathrm{tox}}(C_0) = \begin{bmatrix} C_0^\alpha & k\,C_0^\alpha \ln C_0 \end{bmatrix}, \qquad \mathbf{F} = \frac{1}{\sigma_r^2}\mathbf{J}^\top\mathbf{J} = \frac{C_0^{2\alpha}}{\sigma_r^2}\begin{bmatrix} 1 & k\ln C_0 \\ k\ln C_0 & k^2 (\ln C_0)^2 \end{bmatrix}, \qquad \det(\mathbf{F}) = 0.
$$

Because $\det(\mathbf{F}) = 0$, an infinite continuous curve $k(\alpha) = r_{\mathrm{meas}} C_0^{-\alpha}$ reproduces the $4.00\ \mathrm{M}$ observation with zero residual! Notice a vital experimental truth: repeating **$100$ replicate viability assays** at the exact same $C_0 = 4.00\ \mathrm{M}$ trims random error around $0.0320\ \mathrm{min}^{-1}$ tenfold yet appends $100$ linearly dependent rows to $\mathbf{J}$—keeping $\mathrm{rank}(\mathbf{J}) = 1$ and $\det(\mathbf{F}) = 0$ forever!

Restoring full rank ($\mathrm{rank}(\mathbf{J}) = 2$) requires an **orthogonal probe** at a second distinct concentration $C_1 \ne C_0$ (yielding $2 \times 2$ Jacobian determinant $k (C_0 C_1)^\alpha \ln(C_1 / C_0) \ne 0$), scored by its **pairwise discrimination SNR**:

$$
\mathrm{SNR}_{\mathrm{disc}}(C_1) = \frac{\left|r_1(C_1) - r_2(C_1)\right|}{\sigma_r}.
$$

Specify the three **minimal orthogonal probes** that break degeneracy across our cryobiology subsystems:
1. **Breaking CPA toxicity $(k, \alpha)$ degeneracy:** Sweep multiple distinct CPA concentrations bracketing the vitrification target (e.g., $C = 2.0, 4.0, 6.0\ \mathrm{M}$) at constant $T_0$ **paired with staged osmotic controls** so osmotic shock does not masquerade as chemical toxicity!
2. **Breaking Arrhenius permeability $(L_{p,\mathrm{ref}}, E_a)$ degeneracy:** Measure $L_p(T)$ across at least three distinct temperatures spanning $0\text{–}22^\circ\mathrm{C}$ (as in Module 13 Arrhenius gating) so $\ln L_p$ vs. $1/T$ slope isolates $E_a$ independently of $L_{p,\mathrm{ref}}$.
3. **Breaking Kedem–Katchalsky $(L_p, P_s)$ degeneracy:** Record a **time-resolved shrink-swell trajectory** $V(t)$ capturing BOTH the fast initial water-efflux drop/minimum (dominated by $L_p$) AND the slower volume rebound phase (dominated by $P_s$)!

## Fully worked example

Quantify M1-versus-M2 toxicity discrimination across three probe concentrations ($C = 6.00$, $5.50$, and $4.20\ \mathrm{M}$) against $\sigma_r = 0.0010\ \mathrm{min}^{-1}$, and enforce the conservative pre-probe hold-time bound:

1. **High-concentration vitrification probe ($C = 6.00\ \mathrm{M}$):**
   - Model M1 ($\alpha = 2$): $r_1(6.00) = (0.002000)(36.0) = 0.07200\ \mathrm{min}^{-1}$.
   - Model M2 ($\alpha = 3$):
     $$
     r_2(6.00) = (0.0005000)(6.00)^3 = (0.0005000)(216.0) = 0.10800\ \mathrm{min}^{-1}.
     $$
   - Separation and discrimination SNR: $|0.10800 - 0.07200| = 0.03600\ \mathrm{min}^{-1}$, delivering:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(6.00\ \mathrm{M}) = \frac{0.03600}{0.0010} = 36.00\,\sigma,
     $$
     decisively resolving M1 versus M2! (At intermediate probe $C = 5.50\ \mathrm{M}$, $r_1 = 0.06050$ vs. $r_2 = 0.08319\ \mathrm{min}^{-1}$, separating by $0.02269\ \mathrm{min}^{-1}$ or $22.69\,\sigma$.)

2. **Near-crossover probe ($C = 4.20\ \mathrm{M}$):**
   - Model M1: $r_1(4.20) = (0.002000)(17.64) = 0.035280\ \mathrm{min}^{-1}$.
   - Model M2:
     $$
     r_2(4.20) = (0.0005000)(4.20)^3 = (0.0005000)(74.088) = 0.037044\ \mathrm{min}^{-1}.
     $$
   - Separation and SNR: $|0.037044 - 0.035280| = 0.001764\ \mathrm{min}^{-1}$, giving $\mathrm{SNR}_{\mathrm{disc}}(4.20\ \mathrm{M}) = 1.764\,\sigma$—buried inside $2\,\sigma$ noise! (Notice also the sign reversal across $C_0 = 4.00\ \mathrm{M}$: below $4.00\ \mathrm{M}$, cubic M2 predicts *lower* toxicity than quadratic M1, whereas above $4.00\ \mathrm{M}$, M2 surges far *above* M1!)

3. **Conservative hold-time ceiling prior to probe resolution ($C = 6.00\ \mathrm{M}$, target $S_{\mathrm{tox}} \ge 90.0\%$, $J_{\mathrm{tox}} \le -\ln 0.90 = 0.10536$):**
   - Under M1: $t_{\max,\mathrm{M1}} = 0.105361 / 0.07200 = 1.463\ \mathrm{min}$.
   - Under M2: $t_{\max,\mathrm{M2}} = 0.105361 / 0.10800 = 0.9756\ \mathrm{min}$ ($1.500\times$ tighter because $r_2/r_1 = 6.00/4.00 = 1.500$!).
   Until the multi-concentration probe resolves $\alpha$, conservative protocol planning **must enforce M2's stricter $0.976\ \mathrm{min}$ hold ceiling** rather than gambling on M1's $1.463\ \mathrm{min}$ window!

## Epistemic limits and strict non-clinical scope audit

Even a clean $36.0\,\sigma$ win for M2 over M1 at $6.00\ \mathrm{M}$ establishes only **pairwise discrimination inside that two-model chemical-kinetics hypothesis set**—never absolute proof that chemical cytotoxicity alone caused the steep jump! Why? Because abrupt exposure to $6.00\ \mathrm{M}$ CPA also imposes extreme **osmotic shrinkage shock** ($V < V_{\min}$, Modules 2–3), which drives an independent mechanical injury surge that mimics steep $\alpha = 3$ chemical toxicity unless the probe is paired with gentle multi-step osmotic pre-equilibration and matched non-permeating osmotic controls!

Finally, close this entire 14-week curriculum with an unambiguous **non-clinical scope audit**. Every reading, derivation, virtual-lab CSV, capstone configuration, and identifiability case in `cryobiology-biopreservation-low-temperature-biophysics` belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. The package is strictly `synthetic-original`, computational, unreviewed, formative-only, and **non-clinical**. Nothing in this course—nor clearing any quiz, virtual-lab calibration, or capstone screening audit—constitutes clinical biopreservation guidance, human organ transplant perfusion or cold-ischemia protocols, clinical gamete, embryo, stem-cell, or blood-banking SOPs, FDA (21 CFR Part 1271) or AATB tissue-bank certification, cryogenic vessel safety licensure, university academic credit, or HR credentialing.
