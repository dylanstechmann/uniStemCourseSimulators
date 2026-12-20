# Target–Ligand Binding Thermodynamics: $K_d$, Free Energy, and Enthalpy–Entropy Compensation

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Equilibrium Dissociation Constant and Standard Binding Free Energy

Medicinal chemistry begins with reversible bimolecular recognition between a macromolecular target $P$ and a small-molecule ligand $L$ in aqueous buffer:

$$P + L \rightleftharpoons P\cdot L, \qquad K_d = \frac{[P][L]}{[P\cdot L]} = \frac{1}{K_a}.$$

Referenced to the standard concentration $c^\circ = 1\text{ M}$, the standard Gibbs free energy of binding $\Delta G^\circ_{\text{bind}}$ is:

$$\Delta G^\circ_{\text{bind}} = R T \ln\!\left(\frac{K_d}{c^\circ}\right) = -2.302585\,R T\,\text{p}K_d,$$

where $R = 8.31446 \times 10^{-3}\text{ kJ}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$ ($1.9872 \times 10^{-3}\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$) and $\text{p}K_d = -\log_{10}(K_d/c^\circ)$. At $T = 298.15\text{ K}$, every tenfold affinity gain ($\Delta\text{p}K_d = +1$) lowers $\Delta G^\circ_{\text{bind}}$ by $5.708\text{ kJ/mol}$ ($1.364\text{ kcal/mol}$); at $310.15\text{ K}$, the factor is $5.938\text{ kJ/mol}$ ($1.419\text{ kcal/mol}$).

Under mass conservation $[P]_T = [P] + [P\cdot L]$ with negligible ligand depletion ($[L]_T \gg [P]_T$), fractional occupancy follows the Langmuir isotherm $\theta = [L] / ([L] + K_d)$, reaching $\theta = 0.50$ at $[L] = K_d$ and $\theta = 0.90$ at $[L] = 9 K_d$. Isothermal titration calorimetry (ITC) partitions $\Delta G^\circ_{\text{bind}} = \Delta H^\circ_{\text{bind}} - T\Delta S^\circ_{\text{bind}}$, balancing directional polar contacts ($\Delta H^\circ < 0$) against hydrophobic desolvation ($T\Delta S^\circ > 0$) and conformational ordering penalties.

## 2. First-Principles Derivations

### 2.1 Chemical Potential Equilibrium and Gibbs–Helmholtz Free-Energy Relation

For dilute ideal solutions ($\gamma_i \approx 1$), each species has chemical potential $\mu_i = \mu_i^\circ + R T \ln(c_i / c^\circ)$. At constant $T$ and $p$, equilibrium requires $\Delta G_{\text{bind}} = \mu_{P\cdot L} - \mu_P - \mu_L = 0$:

$$0 = \left(\mu_{P\cdot L}^\circ - \mu_P^\circ - \mu_L^\circ\right) + R T \ln\!\left(\frac{[P\cdot L]\,c^\circ}{[P][L]}\right) = \Delta G^\circ_{\text{bind}} + R T \ln\!\left(\frac{c^\circ}{K_d}\right).$$

Rearranging gives $\Delta G^\circ_{\text{bind}} = R T \ln(K_d / c^\circ)$. Absolute $\Delta G^\circ_{\text{bind}}$ depends on $c^\circ$ through cratic translational entropy, whereas relative affinity shifts $\Delta\Delta G^\circ = R T \ln(K_{d,2} / K_{d,1})$ across a ligand series cancel $c^\circ$ identically.

Combining $\left(\partial \Delta G^\circ / \partial T\right)_p = -\Delta S^\circ$ with $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$ yields the **Gibbs–Helmholtz equation**:

$$\left[\frac{\partial (\Delta G^\circ / T)}{\partial T}\right]_p = \frac{1}{T}\left(\frac{\partial \Delta G^\circ}{\partial T}\right)_p - \frac{\Delta G^\circ}{T^2} = \frac{-T\Delta S^\circ - (\Delta H^\circ - T\Delta S^\circ)}{T^2} = -\frac{\Delta H^\circ}{T^2}.$$

Substituting $\Delta G^\circ / T = R \ln(K_d / c^\circ)$ and $d(1/T) = -T^{-2}\,dT$ produces the differential **van 't Hoff equation**:

$$\left[\frac{\partial \ln(K_d / c^\circ)}{\partial (1/T)}\right]_p = \frac{\Delta H^\circ(T)}{R}.$$

When $[P]_T$ approaches $K_d$, ligand depletion breaks $[L] \approx [L]_T$. Imposing exact conservation $[P] = [P]_T - [P\cdot L]$ and $[L] = [L]_T - [P\cdot L]$ inside $K_d [P\cdot L] = [P][L]$ gives $[P\cdot L]^2 - ([P]_T + [L]_T + K_d)[P\cdot L] + [P]_T [L]_T = 0$, whose physical root yields exact occupancy:

$$\theta = \frac{([P]_T + [L]_T + K_d) - \sqrt{([P]_T + [L]_T + K_d)^2 - 4[P]_T [L]_T}}{2[P]_T}.$$

### 2.2 van 't Hoff Heat-Capacity Curvature ($\Delta C_p^\circ$)

Burying nonpolar surface area releases structured hydration-shell water into bulk solvent, producing a negative heat-capacity change $\Delta C_p^\circ = (\partial \Delta H^\circ / \partial T)_p < 0$ (typically $-0.5$ to $-2.5\text{ kJ}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$). For constant $\Delta C_p^\circ$ around reference temperature $T_0$, Kirchhoff's laws integrate directly:

$$\Delta H^\circ(T) = \Delta H^\circ(T_0) + \Delta C_p^\circ (T - T_0), \qquad \Delta S^\circ(T) = \Delta S^\circ(T_0) + \Delta C_p^\circ \ln\!\left(\frac{T}{T_0}\right).$$

Combining both into $\Delta G^\circ(T) = \Delta H^\circ(T) - T\Delta S^\circ(T)$ yields the exact curved free-energy profile and **curved van 't Hoff equation**:

$$\Delta G^\circ(T) = \Delta H^\circ(T_0) - T\Delta S^\circ(T_0) + \Delta C_p^\circ\!\left[(T - T_0) - T \ln\!\left(\frac{T}{T_0}\right)\right],$$

$$\ln\!\left(\frac{K_d(T)}{K_d(T_0)}\right) = \frac{\Delta H^\circ(T_0) - T_0 \Delta C_p^\circ}{R}\left(\frac{1}{T} - \frac{1}{T_0}\right) + \frac{\Delta C_p^\circ}{R}\ln\!\left(\frac{T_0}{T}\right).$$

Because $(T - T_0) - T\ln(T/T_0) \approx -\frac{(T - T_0)^2}{2 T_0}$, linear shifts in $\Delta H^\circ(T)$ and $T\Delta S^\circ(T)$ cancel to first order in $\Delta G^\circ(T)$. For $\Delta C_p^\circ < 0$, $\partial^2 \Delta G^\circ / \partial T^2 = -\Delta C_p^\circ / T > 0$, giving a free-energy minimum (tightest affinity) at $T_S = T_0 \exp(-\Delta S^\circ(T_0)/\Delta C_p^\circ)$ where $\Delta S^\circ = 0$, while $\Delta H^\circ$ crosses zero at $T_H = T_0 - \Delta H^\circ(T_0)/\Delta C_p^\circ$.

### 2.3 Enthalpy–Entropy Compensation (EEC) Correlation Artifact Diagnostics

Plots of ITC-measured $\Delta H^\circ$ versus $T\Delta S^\circ$ across analog series frequently show tight linearity ($\Delta H^\circ = T_c \Delta S^\circ + \Delta G_0^\circ$, $r^2 > 0.90$) with slope $T_c \approx T$. Before concluding physical compensation, medicinal chemists apply the **Krug–Exner statistical artifact diagnostic**.

In ITC, $T\Delta S^\circ$ is not measured independently; it is computed from $\Delta H^\circ - \Delta G^\circ$. If $\Delta H^\circ$ and $\Delta G^\circ$ are statistically independent with variances $\sigma_H^2 = \text{Var}(\Delta H^\circ)$ and $\sigma_G^2 = \text{Var}(\Delta G^\circ)$, their shared $\Delta H^\circ$ term creates strictly positive covariance:

$$\text{Cov}(\Delta H^\circ, T\Delta S^\circ) = \text{Cov}(\Delta H^\circ, \Delta H^\circ - \Delta G^\circ) = \sigma_H^2, \qquad \text{Var}(T\Delta S^\circ) = \sigma_H^2 + \sigma_G^2.$$

The resulting spurious Pearson correlation and least-squares compensation slope are:

$$r(\Delta H^\circ, T\Delta S^\circ) = \frac{\sigma_H}{\sqrt{\sigma_H^2 + \sigma_G^2}}, \qquad T_c^{\text{OLS}} = T\,\frac{\sigma_H^2}{\sigma_H^2 + \sigma_G^2}.$$

Whenever assay limits compress $\Delta G^\circ$ into a narrow window ($\sigma_G \approx 3\text{ kJ/mol}$) while $\Delta H^\circ$ spans wide ranges ($\sigma_H \approx 12\text{ kJ/mol}$), uncorrelated data generate $r = 0.970$ and $T_c \approx 0.94\,T$ purely from algebraic self-correlation. Proving genuine physical compensation requires regressing $\Delta H^\circ$ directly against independent $\Delta G^\circ$ or confirming that $T_c$ lies well outside the confidence interval of the harmonic mean temperature $T_{\text{hm}} = \langle T^{-1}\rangle^{-1}$.

## 3. Quantitative Scaling & Regime Comparison

| Thermodynamic Regime | Diagnostic Criterion | Governing Closed-Form Relation | Practical Limit & Interpretation |
| --- | --- | --- | --- |
| Dilute Langmuir occupancy | $[P]_T / K_d \ll 0.1$ | $\theta = \dfrac{[L]_T}{[L]_T + K_d}$ | Negligible depletion; $\theta = 0.90$ at $[L]_T = 9 K_d$ |
| Tight-binding depletion | $[P]_T / K_d \gtrsim 0.5$ | $\theta = \dfrac{b - \sqrt{b^2 - 4[P]_T [L]_T}}{2[P]_T}$ | Midpoint shifts to $K_d + [P]_T/2$ ($b = [P]_T + [L]_T + K_d$) |
| Linear van 't Hoff | $|\Delta C_p^\circ (T - T_0)| \ll |\Delta H^\circ(T_0)|$ | $\ln\dfrac{K_d(T)}{K_d(T_0)} = \dfrac{\Delta H^\circ}{R}\left(\dfrac{1}{T} - \dfrac{1}{T_0}\right)$ | Valid over narrow $\Delta T \lesssim 10\text{ K}$ when $\Delta C_p^\circ$ is small |
| Curved $\Delta C_p^\circ$ regime | $|\Delta C_p^\circ (T - T_0)| \sim |\Delta H^\circ(T_0)|$ | $\Delta G^\circ(T) = \Delta H_0^\circ - T\Delta S_0^\circ + \Delta C_p^\circ[(T - T_0) - T\ln(T/T_0)]$ | Linear $\Delta H^\circ$ and $T\Delta S^\circ$ cancel; $\Delta G^\circ$ varies at $\mathcal{O}((T - T_0)^2/T_0)$ |
| Enthalpy-driven binding | $\Delta H^\circ < \Delta G^\circ < 0$, $T\Delta S^\circ < 0$ | $|\Delta H^\circ| > |T\Delta S^\circ|$ | Strong directional polar contacts; favors selectivity |
| Entropy-driven binding | $T\Delta S^\circ > 0$, $|\Delta H^\circ| < |\Delta G^\circ|$ | $-T\Delta S^\circ$ dominates $\Delta G^\circ$ | Hydrophobic desolvation; higher lipophilic promiscuity risk |
| Apparent EEC artifact | $\sigma_H / \sigma_G \gg 1$, $T_c \approx T_{\text{hm}}$ | $r(\Delta H^\circ, T\Delta S^\circ) \approx \dfrac{\sigma_H}{\sqrt{\sigma_H^2 + \sigma_G^2}}$ | Narrow potency window creates $r > 0.95$ without physical coupling |

## 4. Worked Example: Thermodynamic Decomposition, $\Delta C_p^\circ$ Curvature, and Occupancy

Suppose a synthetic kinase ligand binds with $K_d = 10.0\text{ nM}$ ($1.00 \times 10^{-8}\text{ M}$), $\Delta H^\circ(T_0) = -48.50\text{ kJ/mol}$ at $T_0 = 298.15\text{ K}$, and $\Delta C_p^\circ = -1.50\text{ kJ}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$:

1. **Standard binding free energy at $298.15\text{ K}$:**
   $$\Delta G^\circ_{\text{bind}} = (8.31446 \times 10^{-3})(298.15)\ln(1.00 \times 10^{-8}) = 2.47896 \times (-18.4207) = -45.66\text{ kJ/mol}.$$
2. **Entropic contribution:**
   $$T_0\Delta S^\circ(T_0) = -48.50 - (-45.66) = -2.84\text{ kJ/mol} \implies \Delta S^\circ(T_0) = -9.52\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}.$$
3. **Target occupancy at $[L] = 40.0\text{ nM}$:** $\theta = 40.0 / (40.0 + 10.0) = 0.800$ ($80.0\%$).
4. **Extrapolation to $T = 310.15\text{ K}$ ($\Delta T = +12.00\text{ K}$):**
   $$\Delta H^\circ(310.15) = -48.50 + (-1.50)(12.00) = -66.50\text{ kJ/mol},$$
   $$\Delta G^\circ(310.15) = -48.50 - 310.15(-0.00952) + (-1.50)\!\left[12.00 - 310.15\ln\!\left(\frac{310.15}{298.15}\right)\right] = -45.19\text{ kJ/mol}.$$
   Although $\Delta H^\circ$ shifted by $-18.0\text{ kJ/mol}$, heat-capacity cancellation kept $\Delta G^\circ$ within $0.47\text{ kJ/mol}$.

## 5. Model Breakdown & Experimental Confounders

- **Linked buffer protonation equilibria:** Complexation-induced $\text{p}K_a$ shifts exchange $n_H$ protons with buffer, yielding $\Delta H^\circ_{\text{obs}} = \Delta H^\circ_{\text{int}} + n_H \Delta H^\circ_{\text{ion,buffer}}$. Measuring ITC across buffers of distinct ionization enthalpy (phosphate $\approx +5\text{ kJ/mol}$ vs. Tris $\approx +47\text{ kJ/mol}$) isolates intrinsic $\Delta H^\circ_{\text{int}}$.
- **Wiseman $c$-value window limits:** Simultaneous ITC fitting of $K_d$ and $\Delta H^\circ$ requires $10 \lesssim c = [P]_T / K_d \lesssim 500$. Below $c \approx 5$, $K_d$ and stoichiometry $n$ correlate; above $c \approx 1000$, the curve becomes a step function requiring competitive displacement ITC.
- **Cosolvent, ionic strength, and cooperativity:** Excess DMSO ($> 1\text{–}2\%$) perturbs solvation free energy, salt screens electrostatic bridges, and allosteric targets break independent 1:1 Langmuir binding.
- **Censored-range EEC overfitting:** Excluding weak binders ($K_d > 10\ \mu\text{M}$) artificially shrinks $\sigma_G$ and inflates apparent $\Delta H^\circ\text{–}T\Delta S^\circ$ correlation slopes toward $T$.

All parameters here are synthetic nonclinical teaching examples; therapeutic dosing, clinical efficacy, regulatory submissions, and preparative synthesis are excluded.
