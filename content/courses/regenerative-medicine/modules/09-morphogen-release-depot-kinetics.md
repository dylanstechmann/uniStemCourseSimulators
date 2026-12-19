# Morphogen-Releasing Depot Kinetics: Fickian vs. Zero-Order Delivery & Receptor Occupancy

**Course:** Regenerative Medicine (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Why Morphogen Kinetics Govern Construct Fate

Diffusible morphogens and growth factors (e.g., BMP-2, VEGF, FGF-2, Wnt3a modeled abstractly) direct cell fate across narrow concentration windows and finite spatial ranges. Delivering a single bolus saturates receptors briefly before rapid washout or off-target signaling, whereas sluggish release below the receptor dissociation constant $K_d$ fails to trigger transcriptional thresholds. Quantitative depot modeling bridges **matrix release physics** (Fickian diffusion vs. zero-order surface erosion) with **interstitial Damköhler depletion** and **Langmuir receptor occupancy**.

## 2. Empirical Korsmeyer–Peppas Classification and Zero-Order Erosion

In a planar non-eroding matrix of thickness $H$ initially loaded at $C_{\text{load}} \gg C_s$, Higuchi diffusion produces square-root-of-time fractional release $M_t / M_\infty = k_H t^{1/2}$ (for $M_t / M_\infty \lesssim 0.60$), whose release rate decays continuously as $\frac{d(M_t/M_\infty)}{dt} = \frac{k_H}{2 t^{1/2}}$—causing an early burst followed by a depleted tail. More broadly, the **Korsmeyer–Peppas** power law $M_t / M_\infty = k t^{n_{\text{KP}}}$ ($M_t / M_\infty \le 0.60$) classifies slab transport regimes:
- **Fickian diffusion:** $n_{\text{KP}} = 0.50$ (spherical particle: $n_{\text{KP}} \approx 0.43$).
- **Anomalous transport (diffusion + polymer relaxation):** $0.50 < n_{\text{KP}} < 1.00$.
- **Case-II / zero-order surface erosion:** $n_{\text{KP}} = 1.00$, delivering constant mass release rate $R_0 = M_\infty k_0$ until depot exhaustion at $t = 1 / k_0$.

## First-Principles Derivation

### A. Moving-Boundary Higuchi Flux vs. Zero-Order Depot Mass Balance

To see from first principles why planar matrix depots exhibit $t^{1/2}$ decay, consider a semi-infinite slab loaded with dispersed morphogen concentration $C_{\text{load}}$ greatly exceeding polymer solubility $C_s$ ($C_{\text{load}} \gg C_s$), facing a perfect-sink tissue boundary $C(0, t) = 0$. At time $t$, dissolved morphogen has been depleted down to a moving front $x = h(t)$ where $C(h(t), t) = C_s$. Under the pseudo-steady-state approximation across $0 \le x \le h(t)$, the concentration gradient is linear, giving boundary release flux:

$$J_{\text{dep}}(t) = \left.D_{\text{dep}} \frac{\partial C}{\partial x}\right|_{x=0} = \frac{D_{\text{dep}} C_s}{h(t)}.$$

Advancing the depletion front by $dh$ over $dt$ liberates mass $(C_{\text{load}} - C_s / 2)\, dh$ per unit area (subtracting the average dissolved inventory $C_s / 2$ still inside the depleted layer). Equating liberated mass to boundary flux yields:

$$\left(C_{\text{load}} - \frac{C_s}{2}\right) \frac{dh}{dt} = \frac{D_{\text{dep}} C_s}{h} \implies h\, dh = \frac{D_{\text{dep}} C_s}{C_{\text{load}} - C_s / 2}\, dt.$$

Integrating from $h(0) = 0$ gives $h(t) = \sqrt{\frac{2 D_{\text{dep}} C_s t}{C_{\text{load}} - C_s / 2}}$ and cumulative released mass per unit area:

$$\frac{M_t}{A} = \int_0^t J_{\text{dep}}(t')\, dt' = \sqrt{D_{\text{dep}} C_s \left(2 C_{\text{load}} - C_s\right) t} \propto t^{1/2},$$

confirming rigorously that growing internal diffusion path length $h(t) \propto t^{1/2}$ forces Fickian flux $J_{\text{dep}}(t) \propto t^{-1/2}$ to decline monotonically unless surface erosion removes the depleted outer shell at constant velocity $v_{\text{er}}$ (giving zero-order flux $J_{\text{dep}} = v_{\text{er}} C_{\text{load}} = \text{const}$).

### B. Depot Release Coupled to Compartment Clearance and Langmuir Receptor Occupancy

Couple a zero-order depot releasing mass rate $R_0 = J_{\text{dep}} A_{\text{dep}}$ into a well-mixed interstitial tissue compartment of volume $V_{\text{int}}$ subject to combined lymphatic drainage and cellular internalization clearance $k_{\text{clr}}$ ($\text{h}^{-1}$):

$$V_{\text{int}} \frac{dC}{dt} = R_0 - k_{\text{clr}} V_{\text{int}} C, \qquad C(0) = 0.$$

Solving via integrating factor $e^{k_{\text{clr}} t}$ gives $C(t) = C_{\text{ss}} \left(1 - e^{-k_{\text{clr}} t}\right)$ with steady-state morphogen concentration $C_{\text{ss}} = \frac{R_0}{k_{\text{clr}} V_{\text{int}}}$ and equilibration time constant $\tau_{\text{ss}} = 1 / k_{\text{clr}}$.

At target cell surfaces expressing total receptor density $R_{\text{tot}} = R_{\text{free}} + LR$, reversible ligand–receptor association $L + R_{\text{free}} \underset{k_{\text{off}}}{\overset{k_{\text{on}}}{\rightleftharpoons}} LR$ reaches binding equilibrium when $k_{\text{on}} C (R_{\text{tot}} - LR) = k_{\text{off}} LR$. Defining dissociation constant $K_d = k_{\text{off}} / k_{\text{on}}$ yields **Langmuir fractional receptor occupancy** $\theta = LR / R_{\text{tot}}$:

$$\theta(C) = \frac{C}{C + K_d} = \frac{R_0}{R_0 + k_{\text{clr}} V_{\text{int}} K_d}.$$

Differentiating $\theta$ with respect to logarithmic concentration reveals signaling sensitivity:

$$\frac{d\theta}{d\ln C} = C \frac{d\theta}{dC} = \frac{C K_d}{(C + K_d)^2} = \theta (1 - \theta).$$

Sensitivity peaks sharply at $\theta = 0.50$ ($C = K_d$, where $d\theta / d\ln C = 0.25$) and collapses above saturation: pushing occupancy from $50\%$ ($C = K_d$) to $90\%$ ($C = 9 K_d$) demands a $9$-fold jump in release rate $R_0$, and going from $90\%$ to $99\%$ requires another $11$-fold surge—amplifying off-target toxicity for minimal signaling gain.

### C. Spatial Damköhler Depletion Ratio: Source-Limited vs. Uptake-Limited Signaling

Now relax the well-mixed assumption by embedding the depot boundary flux $J_{\text{dep}}$ at $x = 0$ beside a 1D parenchymal construct slab of thickness $L$ with interstitial diffusivity $D_{\text{eff}}$, first-order cellular uptake/clearance $k_{\text{clr}}$, and impermeable distal face at $x = L$:

$$D_{\text{eff}} \frac{d^2 C}{dx^2} - k_{\text{clr}} C = 0, \qquad -\left.D_{\text{eff}} \frac{dC}{dx}\right|_{x=0} = J_{\text{dep}}, \qquad \left.\frac{dC}{dx}\right|_{x=L} = 0.$$

Nondimensionalizing position via $\xi = x / L$ produces:

$$\frac{d^2 C}{d\xi^2} - \text{Da}\, C = 0, \qquad \text{Da} \equiv \frac{k_{\text{clr}} L^2}{D_{\text{eff}}} = \frac{\tau_{\text{diff}}}{\tau_{\text{clr}}},$$

where $\text{Da}$ is the **spatial Damköhler depletion ratio**. Enforcing zero distal flux $\left.dC/d\xi\right|_{\xi=1} = 0$ selects the shifted hyperbolic cosine $C(\xi) = A \cosh\!\left(\sqrt{\text{Da}}\,(1 - \xi)\right)$. Applying the source flux condition at $\xi = 0$ fixes $A = \frac{J_{\text{dep}} L}{D_{\text{eff}} \sqrt{\text{Da}}\,\sinh(\sqrt{\text{Da}})}$, yielding the exact spatial concentration field:

$$C(\xi) = \frac{J_{\text{dep}} L}{D_{\text{eff}} \sqrt{\text{Da}}} \frac{\cosh\!\left(\sqrt{\text{Da}}\,(1 - \xi)\right)}{\sinh\!\left(\sqrt{\text{Da}}\right)}.$$

Evaluating the **distal-to-proximal concentration ratio** cleanly separates the two transport regimes:

$$\frac{C(L)}{C(0)} = \frac{1}{\cosh\!\left(\sqrt{\text{Da}}\right)}.$$

1. **Source-limited / well-mixed regime ($\text{Da} \ll 1$):** $\cosh(\sqrt{\text{Da}}) \approx 1 + \text{Da}/2 \approx 1$ and $\sinh(\sqrt{\text{Da}}) \approx \sqrt{\text{Da}}$, collapsing $C(\xi) \to \frac{J_{\text{dep}}}{k_{\text{clr}} L} = \frac{R_0}{k_{\text{clr}} V_{\text{int}}}$ uniformly everywhere—so depot release rate controls spatially homogeneous receptor occupancy $\theta$.
2. **Uptake-limited / steep-depletion regime ($\text{Da} \gg 1$):** $C(L) / C(0) \approx 2 e^{-\sqrt{\text{Da}}} \ll 1$; proximal cells near $x = 0$ rapidly internalize and deplete morphogen before it diffuses across $L$, creating hyper-saturated proximal receptors ($\theta(0) \to 1$) alongside starved distal cells ($\theta(L) \to 0$).

## Quantitative Scaling & Regime Comparison

| Depot / Signaling Regime | Dimensionless Group or Law | Exact Analytical Relation | Concentration & Occupancy Pattern | Engineering Design Remedy |
| --- | --- | --- | --- | --- |
| Fickian matrix depot | $n_{\text{KP}} = 0.50$ (Higuchi) | $M_t / M_\infty = k_H t^{1/2}$, rate $\propto t^{-1/2}$ | Early supra-physiological burst then sub-$K_d$ tail | Add rate-limiting coating or shift to surface erosion |
| Zero-order erosion depot | $n_{\text{KP}} = 1.00$ (Case-II) | $C_{\text{ss}} = R_0 / (k_{\text{clr}} V_{\text{int}})$ | Flat concentration plateau over $0 < t < 1/k_0$ | Tune polymer erosion rate to match differentiation window |
| Sensitive receptor band | $C / K_d \in [0.25, 4.0]$ | $\theta = C / (C + K_d)$, $\frac{d\theta}{d\ln C} = \theta(1 - \theta)$ | Occupancy $\theta \in [0.20, 0.80]$; high control gain | Target $C_{\text{ss}} \approx 1\text{–}3 K_d$ to avoid wasteful spillover |
| Source-limited tissue slab | $\text{Da} = k_{\text{clr}} L^2 / D_{\text{eff}} \ll 1$ | $C(L)/C(0) = 1 / \cosh(\sqrt{\text{Da}}) \approx 1$ | Spatially uniform signaling across full construct | Well-mixed compartment ODE accurately predicts $\theta$ |
| Uptake-limited tissue slab | $\text{Da} = k_{\text{clr}} L^2 / D_{\text{eff}} \gg 1$ | $C(L)/C(0) \approx 2 e^{-\sqrt{\text{Da}}} \ll 1$ | Steep depletion boundary layer $\delta \sim \sqrt{D_{\text{eff}}/k_{\text{clr}}}$ | Distribute microsphere depots uniformly throughout bulk |

## 4. Worked Example: Higuchi vs. Zero-Order Depot and Receptor Occupancy

Compare two synthetic depots loaded with $M_\infty = 120.0\text{ pmol}$ of a model morphogen entering a synthetic construct compartment of volume $V_{\text{int}} = 2.00\text{ mL}$ with clearance $k_{\text{clr}} = 0.250\text{ h}^{-1}$ and receptor $K_d = 8.00\text{ nM}$ ($8.00\text{ pmol/mL}$).

1. **Higuchi diffusive depot:** Suppose $k_H = 0.100\text{ h}^{-1/2}$. At $t = 4.00\text{ h}$, fractional release is $0.100 \sqrt{4.00} = 0.200$ ($20.0\%$, or $24.0\text{ pmol}$), and instantaneous release rate is $0.100 / (2 \times 2.00) = 0.0250\text{ h}^{-1}$ ($3.00\text{ pmol/h}$). By $t = 25.0\text{ h}$, fractional release reaches $0.500$, and the rate has fallen $2.5\times$ to $0.0100\text{ h}^{-1}$ ($1.20\text{ pmol/h}$).
2. **Zero-order erosion depot:** At steady release rate $R_0 = 6.00\text{ pmol/h}$ ($k_0 = 0.050\text{ h}^{-1}$, duration $20.0\text{ h}$):
   $$C_{\text{ss}} = \frac{6.00\text{ pmol/h}}{0.250\text{ h}^{-1} \times 2.00\text{ mL}} = 12.0\text{ pmol/mL} = 12.0\text{ nM}, \qquad \theta = \frac{12.0}{12.0 + 8.00} = 0.600\text{ (60.0\% occupancy)}.$$

## Model Breakdown & Experimental Confounders

1. **Non-sink boundary feedback and depot swelling:** Higuchi $t^{1/2}$ release assumes a perfect external sink ($C_{\text{ext}} = 0$) and constant $D_{\text{dep}}$. In low-volume tissue pockets, external morphogen buildup slows release below $k_H t^{1/2}$, while hydrogel water uptake swells pores and raises $D_{\text{dep}}(t)$ over time.
2. **Target-mediated disposition (nonlinear clearance):** When cell density is high, receptor internalization itself dominates clearance ($k_{\text{clr}} = k_{\text{endo}} R_{\text{tot}} / (K_d + C)$), making clearance saturate at high $C$ and rendering the PDE nonlinear rather than constant-$\text{Da}$.
3. **Receptor desensitization and down-regulation:** Sustained occupancy $\theta \to 1$ triggers receptor ubiquitination and negative-feedback inhibitors (such as Smad7 or Sprouty), so continuous zero-order exposure can paradoxically suppress downstream transcription compared to pulsatile delivery.
4. **ELISA total-protein vs. bioactive-fraction confounders:** Denatured or proteolytically nicked growth factors released from acidic degrading polymers often remain ELISA-immunoreactive yet lose receptor-binding affinity, causing bulk release curves to overestimate active signaling occupancy $\theta$.
5. **Non-clinical scope boundary:** All release rates, Damköhler ratios, and affinities are synthetic educational models; no human therapeutic dosing, pharmacokinetic validation, or drug-device formulation guidance is claimed.
