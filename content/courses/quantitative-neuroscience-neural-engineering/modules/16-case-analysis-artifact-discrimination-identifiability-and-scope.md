# Case Analysis: Artifact Discrimination, Parameter Identifiability & Non-Clinical Scope Boundaries

## Learning aims

A computational neuroscience model that matches a single calibration measurement to six decimal places can still misidentify the underlying biophysical mechanism completely—and fail dramatically the moment parameters shift into an aged supersaturated regime or a noisy recording environment! Across amyloid/tau nucleation kinetics, passive dendritic cable characterization, and extracellular/EEG biosignal spectral analysis, quantitative neuroscientists confront two intertwined epistemological hazards: (1) **structural parameter non-identifiability**, where two distinct physical hypotheses produce *identical* scalar predictions at one operating point so the sensitivity Jacobian drops to rank $1$ and the Fisher information matrix becomes singular ($\det \mathbf{F} = 0$), and (2) **physiological and electrical artifact confounding**, where $60\ \mathrm{Hz}$ mains leakage, cranial electromyographic (EMG) muscle bursts, or electrode motion artifacts masquerade as genuine high-frequency cortical gamma rhythms!

This culminating case analysis proves Jacobian rank-1 structural non-identifiability across proteostasis nucleation $(k, n_c)$ and passive cable $(R_m, R_i)$ calibrations, computes exact pairwise model-discrimination signal-to-noise ratios ($\mathrm{SNR}_{\mathrm{disc}}$) separating quadratic Model **M1** from cubic autocatalytic Model **M2** at a high supersaturation probe ($16.0\ \mathrm{nM}$) versus a near-crossover probe ($10.5\ \mathrm{nM}$), designs minimal orthogonal computational probes alongside multi-channel neural-versus-artifact discrimination tests, enforces conservative worst-case risk-horizon bounds under unresolved kinetic ambiguity, and closes the 14-week curriculum with a strict non-clinical, non-diagnostic, and non-implant scope audit.

## Case narrative: one clean $10.0\ \mathrm{nM}$ nucleation reading, two conflicting kinetic laws & a suspect gamma burst

During a synthetic brain-aging proteostasis calibration at a single soluble monomer concentration $C_0 = 10.0\ \mathrm{nM}$, the computational bench records an instantaneous fibrillization hazard rate of **$r_{\mathrm{meas}}(10.0\ \mathrm{nM}) = 0.0400\ \mathrm{h}^{-1}$** with measurement noise floor $\sigma_r = 0.0020\ \mathrm{h}^{-1}$. Two investigators fit structurally distinct nucleation reaction-order laws that **both match $r(10.0\ \mathrm{nM}) = 0.0400\ \mathrm{h}^{-1}$ identically**:

- **Model M1 (Quadratic primary nucleation, $n_c = 2.0$):** Second-order dimerization-limited nucleation with rate prefactor $k_1 = 0.0400 / 10.0^2 = 0.000400\ \mathrm{nM^{-2}\cdot h^{-1}}$:
  $$
  r_1(C) = k_1\,C^2 = 0.000400\,C^2.
  $$
- **Model M2 (Cubic cooperative secondary nucleation, $n_c = 3.0$):** Steep third-order fibril-catalyzed nucleation with prefactor $k_2 = 0.0400 / 10.0^3 = 0.0000400\ \mathrm{nM^{-3}\cdot h^{-1}}$:
  $$
  r_2(C) = k_2\,C^3 = 0.0000400\,C^3.
  $$
  Check M2 at $C_0 = 10.0\ \mathrm{nM}$: $0.0000400 \times 1000 = 0.04000\ \mathrm{h}^{-1}$—exact equality to every digit!

Sitting in the exact same synthetic study log are two companion single-point records: (a) a single steady-state dendritic attenuation ratio $V(500\ \mu\mathrm{m}) / V_0 = e^{-1}$ measured at one distance on a $1.0\ \mu\mathrm{m}$ radius cylinder (which pins only the ratio $R_m / R_i$, leaving $R_m$ and $R_i$ individually non-identifiable!), and (b) a single-channel $40\text{–}120\ \mathrm{Hz}$ power-spectrum elevation logged during a synthetic 8-channel open-hardware EEG session that could reflect either cortical PING gamma oscillations (Module 8) or unrejected $60\ \mathrm{Hz}$ harmonics, broadband cranial EMG muscle contamination, and electrode-motion drift!

## Derivation: Jacobian rank deficiency, Fisher singularity, orthogonal probes & artifact discrimination

### 1. Proof of rank-1 structural non-identifiability

Represent a parametric model predicting scalar observation vector $\mathbf{y} \in \mathbb{R}^m$ from $p = 2$ unknown biophysical parameters $\boldsymbol{\theta} = (\theta_1, \theta_2)^\top$ via its $m \times 2$ sensitivity Jacobian $\mathbf{J}_{ij} = \partial y_i / \partial \theta_j$. Whenever measurements occur at only **one operating point** ($m = 1$)—such as single-concentration nucleation $r(C_0) = k\,C_0^{n_c}$ or single-distance steady cable decay $\lambda = \sqrt{a R_m / (2 R_i)}$—the Jacobian has only a single row:

$$
\mathbf{J}_{\mathrm{nuc}}(C_0) = \begin{bmatrix} C_0^{n_c} & k\,C_0^{n_c} \ln C_0 \end{bmatrix}, \qquad \mathrm{rank}(\mathbf{J}) = 1 < 2.
$$

Consequently, the $2 \times 2$ Fisher information matrix $\mathbf{F} = \sigma_r^{-2} \mathbf{J}^\top \mathbf{J}$ is strictly singular:

$$
\mathbf{F} = \frac{C_0^{2 n_c}}{\sigma_r^2}\begin{bmatrix} 1 & k\ln C_0 \\ k\ln C_0 & k^2 (\ln C_0)^2 \end{bmatrix}, \qquad \det(\mathbf{F}) = 0!
$$

Crucially, collecting **$100$ independent replicate assays** at the exact same $C_0 = 10.0\ \mathrm{nM}$ reduces random standard error on $r(10.0\ \mathrm{nM})$ tenfold yet stacks $100$ collinear rows into $\mathbf{J}$—keeping $\mathrm{rank}(\mathbf{J}) = 1$ and $\det(\mathbf{F}) = 0$ identically! Identically, measuring $V(x)/V_0$ at ten distances along a passive DC cable extracts $\lambda = \sqrt{a R_m / (2 R_i)}$ with high precision yet *still* cannot separate $R_m$ from $R_i$ individually (doubling both $R_m$ and $R_i$ leaves $\lambda$ invariant!) until an **orthogonal probe**—such as membrane time constant $\tau_m = R_m C_m$ (isolating $R_m$) OR semi-infinite input resistance $R_\infty = \sqrt{R_m R_i / (2\pi^2 a^3)}$ (isolating the product $R_m R_i$)—restores full rank!

### 2. Pairwise model-discrimination SNR and minimal orthogonal probes

Probing a second distinct concentration $C_1 \neq C_0$ creates a non-singular $2 \times 2$ Jacobian ($\det \mathbf{J} = k (C_0 C_1)^{n_c} \ln(C_1 / C_0) \neq 0$) whose experimental resolving power against measurement noise $\sigma_r$ is quantified by **pairwise discrimination SNR**:

$$
\mathrm{SNR}_{\mathrm{disc}}(C_1) = \frac{\left|r_1(C_1) - r_2(C_1)\right|}{\sigma_r}.
$$

Across all three subsystems in our case log, full identifiability and artifact clearance require three minimal orthogonal checks:
1. **Proteostasis $(k, n_c)$ probe:** Measure $r(C)$ across multiple distinct monomer concentrations bracketing supersaturation (e.g., $C = 6.0, 10.0, 16.0\ \mathrm{nM}$) paired with **preformed-seed versus unseeded controls** so accidental trace fibril seeding does not mimic high-order primary nucleation!
2. **Passive cable $(R_m, R_i)$ probe:** Pair steady-state spatial decay $\lambda \propto \sqrt{R_m / R_i}$ with transient step charging $\tau_m = R_m C_m$ (or input resistance $R_\infty \propto \sqrt{R_m R_i}$) to separate $R_m$ and $R_i$ uniquely.
3. **Neural gamma vs. EMG/mains/motion artifact discrimination:** Inspect (a) **narrowband spectral line peaks** at $50/60\ \mathrm{Hz}$ and harmonics ($120, 180\ \mathrm{Hz}$, diagnostic of mains leakage/CMRR loss), (b) **broadband high-frequency EMG slope** ($30\text{–}300\ \mathrm{Hz}$ flat/rising spectral floor localized maximally over peripheral temporal/frontal muscles rather than cortical dipole topographies), (c) **channel-wise impedance drift & zero-lag common-mode spatial coherence** across all 8 channels (diagnostic of reference-electrode motion artifact), and (d) **bipolar/Laplacian spatial re-referencing** to confirm localized cortical dipole gradients!

## Fully worked example

Quantify M1-versus-M2 nucleation discrimination across three concentration probes ($C = 16.0$, $14.0$, and $10.5\ \mathrm{nM}$) against $\sigma_r = 0.0020\ \mathrm{h}^{-1}$, and compute conservative pre-probe safety horizons:

1. **High-supersaturation probe ($C = 16.0\ \mathrm{nM}$):**
   - Model M1 ($n_c = 2$): $r_1(16.0) = (0.000400)(16.0)^2 = (0.000400)(256.0) = 0.10240\ \mathrm{h}^{-1}$.
   - Model M2 ($n_c = 3$):
     $$
     r_2(16.0) = (0.0000400)(16.0)^3 = (0.0000400)(4096.0) = 0.16384\ \mathrm{h}^{-1}.
     $$
   - Separation gap $|0.16384 - 0.10240| = 0.06144\ \mathrm{h}^{-1}$, achieving decisive pairwise discrimination:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(16.0\ \mathrm{nM}) = \frac{0.06144\ \mathrm{h}^{-1}}{0.0020\ \mathrm{h}^{-1}} = 30.72\,\sigma!
     $$
   (At intermediate probe $C = 14.0\ \mathrm{nM}$, $r_1 = 0.07840$ vs. $r_2 = 0.0000400 \times 2744 = 0.10976\ \mathrm{h}^{-1}$, separating by $0.03136\ \mathrm{h}^{-1}$ or $15.68\,\sigma$.)

2. **Near-crossover probe ($C = 10.5\ \mathrm{nM}$):**
   - Model M1: $r_1(10.5) = (0.000400)(110.25) = 0.044100\ \mathrm{h}^{-1}$.
   - Model M2:
     $$
     r_2(10.5) = (0.0000400)(10.5)^3 = (0.0000400)(1157.625) = 0.046305\ \mathrm{h}^{-1}.
     $$
   - Separation gap is merely $0.002205\ \mathrm{h}^{-1}$, giving $\mathrm{SNR}_{\mathrm{disc}}(10.5\ \mathrm{nM}) = 1.103\,\sigma$—indistinguishable from random $2\,\sigma$ noise! (Notice also the sign reversal across $C_0 = 10.0\ \mathrm{nM}$: below $10.0\ \mathrm{nM}$, cubic M2 predicts a *lower* hazard rate than M1, whereas above $10.0\ \mathrm{nM}$, M2 surges far *above* M1!)

3. **Conservative pre-probe exposure horizon at $C = 16.0\ \mathrm{nM}$ (for cumulative nucleation hazard $J = r\,t \le -\ln(0.90) = 0.10536$):**
   - Model M1 permits $t_{\max,\mathrm{M1}} = 0.105361 / 0.10240 = 1.029\ \mathrm{h}$.
   - Model M2 tightens the safe horizon $1.600$-fold to:
     $$
     t_{\max,\mathrm{M2}} = \frac{0.105361}{0.16384\ \mathrm{h}^{-1}} = 0.6431\ \mathrm{h}.
     $$
   Until the orthogonal multi-concentration probe resolves $n_c$ cleanly, conservative computational planning **must enforce M2's stricter $0.643\ \mathrm{h}$ ceiling** rather than gambling on M1's $1.029\ \mathrm{h}$ window!

## Epistemic limits and strict non-clinical scope audit

Even a decisive $30.72\,\sigma$ win for M2 over M1 at $16.0\ \mathrm{nM}$ establishes only **pairwise discrimination inside that two-model nucleation hypothesis set**—never absolute proof that homogeneous third-order primary nucleation explains the observed kinetics! Why? Because accidental trace preformed fibril **seeding** or surface-catalyzed heterogeneous adsorption on container walls can drive an equally steep concentration-dependent burst unless controlled with filtered seed-free aliquots and surface-passivated assays! Similarly, cleaning $60\ \mathrm{Hz}$ line noise with a notch filter never removes broadband $40\text{–}120\ \mathrm{Hz}$ EMG muscle artifacts—only orthogonal multi-channel spatial topography and impedance checks establish signal provenance.

Finally, close this entire 14-week curriculum with an unambiguous **non-clinical, non-diagnostic, and non-implant scope audit**. Every reading, derivation, virtual-lab CSV, open-hardware AFE economics sheet, capstone audit, and identifiability case in `quantitative-neuroscience-neural-engineering` belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. The package is strictly `synthetic-original`, computational, unreviewed, formative-only, and **non-clinical**. Nothing in this course—nor clearing any practice quiz, virtual-lab calibration, or capstone screening audit—constitutes clinical neurology, diagnostic EEG/EMG/MRI interpretation, Alzheimer's or neurodegenerative disease diagnosis or treatment, human neurosurgery, implantable neural-interface or DBS/optogenetic engineering specifications, IEC 60601 electrical-safety certification, FDA/IDE/IRB regulatory clearance, university academic credit, or HR credentialing.
