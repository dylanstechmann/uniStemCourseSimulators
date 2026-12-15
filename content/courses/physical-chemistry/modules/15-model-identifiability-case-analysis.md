# Case Analysis: Model Discrimination and Parameter Identifiability in Physical Chemistry

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Structural Degeneracies in Single-Point Measurements

Matching a scalar thermodynamic, spectroscopic, or kinetic observable at one state point almost never identifies microscopic model parameters uniquely. Four classical degeneracies appear throughout physical chemistry:

1. **Eyring enthalpy–entropy compensation ($\Delta H^\ddagger$ vs. $\Delta S^\ddagger$):** At a single temperature $T_0$, $k_{\text{TST}}(T_0)$ depends only on the activation free energy $\Delta G^\ddagger(T_0) = \Delta H^\ddagger - T_0 \Delta S^\ddagger$. Increasing $\Delta H^\ddagger$ by $\delta$ while simultaneously increasing $T_0 \Delta S^\ddagger$ by $\delta$ leaves $k_{\text{TST}}(T_0)$ strictly unchanged! Separating $\Delta H^\ddagger$ from $\Delta S^\ddagger$ requires measuring $k(T)$ across multiple temperatures and plotting $\ln(k/T)$ versus $1/T$.
2. **Harmonic vs. Morse vibrational degeneracy ($\tilde{\nu}_e$ vs. $\tilde{\nu}_e x_e$):** Observing only the fundamental IR band $\tilde{\nu}_{0\to 1} = \tilde{\nu}_e - 2\tilde{\nu}_e x_e$ determines a single linear combination of harmonic frequency and anharmonicity. Observing the first overtone $\tilde{\nu}_{0\to 2} = 2\tilde{\nu}_e - 6\tilde{\nu}_e x_e$ (or hot bands) breaks the degeneracy and permits Birge–Sponer estimation of $D_e$.
3. **Virial vs. van der Waals $(a, b)$ compressibility degeneracy:** Measuring $Z$ at a single $(T_0, P_0)$ determines only the net second virial coefficient $B(T_0) = b - a/(RT_0)$, confounding repulsive excluded volume $b$ with attractive strength $a$. Measuring $B(T)$ across temperature separates intercept $b$ from slope $-a/R$.
4. **Lindemann unimolecular high-pressure vs. falloff degeneracy:** Measuring $k_{\text{uni}}$ at one bath-gas pressure cannot distinguish whether the reaction lies in its pressure-independent high-pressure regime ($k_\infty$) or in the falloff transition. Sweeping $[M]$ and plotting $1/k_{\text{uni}}$ versus $1/[M]$ isolates both $k_1$ and $k_\infty$.

## 2. Diagnostic Rules for Synthetic Trace Auditing

When auditing multi-channel records such as `labs/pchem-thermo-spectro-traces.csv`:
- **Eyring mismatch diagnostics:** When Clausius–Clapeyron vapor pressure and vibrational spectra match while $k_{\text{meas}}(T)$ differs by a constant factor from $k_{\text{TST}}(T)$, check for a non-unit transmission coefficient $\kappa < 1$ or an unmodeled pre-equilibrium step before modifying thermodynamic parameters.
- **Unrecorded vs. zero values:** Never substitute $0$ for an empty spectroscopic or calorimetric cell (`PC05`); blank entries denote missing channels rather than vanishing energy spacings.
- **Correlated sweeps:** Sequential temperature points within one sweep (`thermo-sweep` or `spectro-sweep`) share fixed substance constants and are correlated model realizations, not independent replicate observations.

## 3. Worked Example: Breaking Eyring Compensation and Vibrational Degeneracy

Suppose two kinetic models share the exact same activation free energy $\Delta G^\ddagger(400.0\text{ K}) = 96.0\text{ kJ/mol}$:
- **Model K1:** $\Delta H^\ddagger = 80.0\text{ kJ/mol}$, $\Delta S^\ddagger = -40.0\text{ J/(mol}\cdot\text{K)}$.
- **Model K2:** $\Delta H^\ddagger = 88.0\text{ kJ/mol}$, $\Delta S^\ddagger = -20.0\text{ J/(mol}\cdot\text{K)}$.

1. **Single-temperature degeneracy at $T_0 = 400.0\text{ K}$:** Both yield $\Delta G^\ddagger = 80.0 - 400(-0.040) = 88.0 - 400(-0.020) = 96.0\text{ kJ/mol}$, giving identical $k_{\text{TST}}(400.0\text{ K}) = 2.4256\text{ s}^{-1}$.
2. **Breaking degeneracy at $T_1 = 500.0\text{ K}$:**
   - Model K1 gives $k_{\text{TST},1}(500.0\text{ K}) = 372.455\text{ s}^{-1}$ ($\Delta G^\ddagger = 100.0\text{ kJ/mol}$).
   - Model K2 gives $k_{\text{TST},2}(500.0\text{ K}) = 602.570\text{ s}^{-1}$ ($\Delta G^\ddagger = 98.0\text{ kJ/mol}$).
   Increasing temperature to $500.0\text{ K}$ separates K2 above K1 by a factor of $\exp(2000 / (R \times 500)) = 1.618$.

Similarly, if two vibrational models match $\tilde{\nu}_{0\to 1} = 2000.0\text{ cm}^{-1}$—Harmonic H1 ($\tilde{\nu}_e = 2000.0, \tilde{\nu}_e x_e = 0$) vs. Morse M2 ($\tilde{\nu}_e = 2030.0, \tilde{\nu}_e x_e = 15.0\text{ cm}^{-1}$)—their first overtones split by $30.0\text{ cm}^{-1}$ ($4000.0$ vs. $3970.0\text{ cm}^{-1}$).

## 4. Scope Exclusions and Honest Limits

This case analysis examines mathematical parameter identifiability across idealized analytical equations. It excludes experimental Bayesian noise modeling, industrial reactor qualification, regulatory drug approval (FDA/EMA), commercialization, and human dosing calculations.
