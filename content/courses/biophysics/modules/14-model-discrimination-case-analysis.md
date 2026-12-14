# Case Analysis: Model Discrimination & Experimental Identifiability in Synthetic Biophysical Assemblies

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Why Fitting One Curve Leaves Competing Mechanisms Unresolved

A recurring pitfall in quantitative biophysics is treating a high coefficient of determination ($R^2$) on a single curve as proof of a unique physical mechanism. Across thermal, mechanical, electrical, and optical domains, structurally distinct models can produce virtually indistinguishable fits over a restricted window:

1. **Polymer elasticity vs. enthalpic rod stretching:** At fixed temperature and moderate extension, a Hookean spring ($F = k_{\text{eff}} x$) can mimic a small segment of a WLC curve. Measuring force–extension across *both* high extension ($x/L \to 0.9$, testing the $1/(1-x/L)^2$ asymptote) and *multiple temperatures* (testing whether stiffness increases proportionally to $T$, as required for entropic elasticity) separates entropic WLC behavior from enthalpic bond bending.
2. **Membrane tether force degeneracy:** In Helfrich mechanics, tether pulling force $F_t = 2\pi\sqrt{2\kappa_b \sigma}$ depends solely on the product $\kappa_b \sigma$. Two membranes with $(\kappa_b = 40\text{ pN}\cdot\text{nm}, \sigma = 0.080\text{ pN/nm})$ and $(\kappa_b = 160\text{ pN}\cdot\text{nm}, \sigma = 0.020\text{ pN/nm})$ yield the exact same $F_t = 15.90\text{ pN}$. Only an independent radius measurement ($R_t = \sqrt{\kappa_b/(2\sigma)}$, differing by a factor of $4$ here) or independent tension step breaks the parameter degeneracy.
3. **Subdiffusion vs. two-component normal diffusion:** In single-particle tracking or FCS, a mixture of two non-interacting normally diffusing species ($D_1$ fast, $D_2$ slow) can look curved on a log–log MSD plot over a single decade of lag time $\tau$, mimicking anomalous subdiffusion ($\alpha < 1$). Extending $\tau$ over multiple decades, analyzing displacement probability distributions (Gaussian vs. non-Gaussian heavy tails), or varying observation length scale distinguishes heterogeneity from true viscoelastic fractional Brownian motion.
4. **Slip vs. catch-slip unbinding:** Measuring bond rupture at only high forces ($F > F_b$) fits an exponential Bell slip curve equally well whether the underlying complex is a pure slip bond or a catch-slip bond whose catch regime lies at lower force. Testing low-force lifetimes ($F < F_b$) is necessary to detect turnover ($dk_{\text{off}}/dF < 0$).

## 2. Diagnostic Signatures of Artifact vs. Real Biophysical Signal

Before attributing a shift in a synthetic dataset to a macromolecular property change, check orthogonal control channels:
- **Optical trap calibration cross-check:** Compare $k_{\text{equip}} = k_B T / \langle \Delta x^2 \rangle$ against $k_{\text{PSD}} = 2\pi \gamma f_c$. If $k_{\text{equip}} < k_{\text{PSD}}$, excess low-frequency variance (drift or stage vibration) is inflating $\langle \Delta x^2 \rangle$; if $k_{\text{equip}} > k_{\text{PSD}}$, high-frequency attenuation (camera exposure blur or improper anti-aliasing) is suppressing apparent variance.
- **FRET proximity vs. photophysics:** A drop in apparent FRET efficiency $E = I_A / (I_A + I_D)$ can reflect either increased inter-dye distance $r$ *or* acceptor blinking/photobleaching or donor spectral bleed-through. Alternating-laser excitation (ALEX) stoichiometry separates true distance shifts from missing acceptor states.
- **Channel gating vs. series resistance:** Multi-exponential closed dwell times indicate multiple closed states ($C_1 \rightleftharpoons C_2 \rightleftharpoons O$), whereas voltage-dependent amplitude attenuation with constant unitary conductance points to filtering or driving-force shift rather than conformational sub-states.

## 3. Worked Example: Discriminating Two Competing Synthetic Models

Suppose a synthetic single-molecule dataset yields an equilibrium tether force $F_t = 12.566\text{ pN}$ ($4\pi\text{ pN}$) at $T = 298.0\text{ K}$, and two competing membrane models are proposed:
- **Model M1:** $\kappa_b = 50.0\text{ pN}\cdot\text{nm}$, $\sigma = 0.040\text{ pN/nm}$.
- **Model M2:** $\kappa_b = 100.0\text{ pN}\cdot\text{nm}$, $\sigma = 0.020\text{ pN/nm}$.

1. **Force degeneracy check:** Both give $\kappa_b \sigma = 2.00\text{ pN}^2$, so both predict $F_t = 2\pi \sqrt{2(2.00)} = 4\pi = 12.566\text{ pN}$. Force measurements alone cannot distinguish M1 from M2!
2. **Independent radius discrimination:**
   $$R_t^{(1)} = \sqrt{\frac{50.0}{2(0.040)}} = \sqrt{625} = 25.00\text{ nm}, \qquad R_t^{(2)} = \sqrt{\frac{100.0}{2(0.020)}} = \sqrt{2500} = 50.00\text{ nm}.$$
   An independent measurement of tether radius (e.g., via calibrated fluorescence intensity or cryo-geometry in a model) resolves M1 vs. M2 by a factor of $2.0$.
3. **Thermal fluctuation check:** If the tether undergoes active versus passive fluctuations at frequency $\omega = 10\,\text{rad/s}$ with positional spectral density $S_x(\omega) = 8.228 \times 10^{-22}\,\text{m}^2\cdot\text{s}$ and dissipative susceptibility $\chi''(\omega) = 0.50\,\text{m/N}$, then $T_{\text{eff}} = \frac{\omega S_x(\omega)}{2 k_B \chi''(\omega)} = \frac{10 \times 8.228 \times 10^{-22}}{2 \times 1.38065 \times 10^{-23} \times 0.50} = 596\,\text{K}$. An effective temperature ratio $T_{\text{eff}} / T = 2.0 > 1$ rejects passive equilibrium regardless of whether M1 or M2 describes static bending stiffness.

## 4. Scope Exclusions and Honest Limits

This case analysis teaches mathematical model discrimination and parameter identifiability using synthetic data. It omits clinical trial interpretation, regulatory pathways, diagnostic threshold setting, wet-lab troubleshooting protocols, and real biomolecular dataset claims. All numbers are constructed for educational reasoning only.
