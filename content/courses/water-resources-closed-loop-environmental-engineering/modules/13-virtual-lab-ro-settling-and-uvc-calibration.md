# Virtual Lab: Synthetic RO Flux-Rejection, Settling-Column & UV-C Fluence Calibration

## Learning aims

Closed-form analytical transport equations—solution-diffusion reverse osmosis (Module 5), Stokes discrete settling (Module 3), and Chick-Watson UV-C log inactivation (Module 8)—hold strictly inside well-defined physical regimes. Real bench-top calibration records inevitably combine instrument noise, occasional sensor dropouts (missing observations), and abrupt physical regime breakdowns: stalled membrane crossflow triggering concentration polarization and mineral scaling, coarse sand grains exceeding the creeping Stokes Reynolds limit ($Re_p > 1$), or unfiltered turbidity shielding microbes from germicidal UV-C photons. This virtual laboratory trains disciplined quantitative data reconciliation across three synthetic-original CSV tables (`labs/ro-flux-rejection-synthetic.csv`, `labs/settling-column-synthetic.csv`, and `labs/uvc-fluence-inactivation-synthetic.csv`): deriving linear and log-log parameter estimators, applying physical regime gates before regression, enforcing strict missing-data hygiene without zero-filling or silent imputation, and isolating anomalous runs quantitatively.

## Provenance and structure of the three synthetic virtual-lab datasets

All three datasets reside in `labs/` and tag every record `synthetic-original` to separate educational data-analysis training cleanly from real laboratory commissioning logs or compliance monitoring certificates:

1. **Table 1 (`labs/ro-flux-rejection-synthetic.csv`, rows `RO1`–`RO6`):** Brackish thin-film composite RO bench calibration treating $C_f = 3000\ \mathrm{mg/L\ NaCl}$ at bulk osmotic difference $\Delta\Pi_0 = 0.250\ \mathrm{MPa}$ across transmembrane pressures $\Delta P = 0.65, 1.05, 1.45, 1.65\ \mathrm{MPa}$ (`RO1`, `RO2`, `RO3`, `RO6`). Clean runs obey $A_w = 25.0\ \mathrm{L/(m^2\cdot h\cdot MPa)}$ and $B_s = 0.150\ \mathrm{L/(m^2\cdot h)}$. Row `RO4` ($\Delta P = 1.25\ \mathrm{MPa}$) holds empty `measured_flux_LMH` and `measured_cp_mg_L` cells due to a logged flowmeter cable disconnect; row `RO5` ($\Delta P = 1.85\ \mathrm{MPa}$) experiences stalled crossflow with severe concentration polarization and gypsum-calcite scaling (`measured_flux_LMH = 26.50`, `measured_cp_mg_L = 42.10`), breaking the unfouled linear model dramatically.

2. **Table 2 (`labs/settling-column-synthetic.csv`, rows `SC1`–`SC6`):** Optical particle-tracking settling column measuring spherical quartz beads ($\rho_p = 2650\ \mathrm{kg/m^3}$) falling through quiescent $20\ ^\circ\mathrm{C}$ water ($\rho_w = 998\ \mathrm{kg/m^3}$, $\mu = 0.00100\ \mathrm{Pa\cdot s}$) across diameters $d_p = 20, 40, 60, 80\ \mu\mathrm{m}$ (`SC1`, `SC2`, `SC3`, `SC6`), all remaining inside the creeping Stokes window ($Re_p < 0.50$). Row `SC4` ($d_p = 50\ \mu\mathrm{m}$) has an empty `measured_vs_mm_s` cell from a missed high-speed camera trigger; row `SC5` ($d_p = 300\ \mu\mathrm{m}$) enters the transitional Reynolds drag regime ($Re_p = 12.1 \gg 1$), settling at `40.52 mm/s`—exactly $50.0\%$ slower than naive Stokes extrapolation (`81.03 mm/s`).

3. **Table 3 (`labs/uvc-fluence-inactivation-synthetic.csv`, rows `UV1`–`UV6`):** Collimated-beam $254\ \mathrm{nm}$ UV-C bioassay challenging a synthetic microbial surrogate ($N_0 = 1.00 \times 10^6\ \mathrm{CFU/mL}$, $k_{\mathrm{UV}} = 0.0100\ \mathrm{m^2/J}$) across fluences $F = 100, 200, 300, 400\ \mathrm{J/m^2}$ (`UV1`, `UV2`, `UV3`, `UV6`) in pre-filtered high-clarity water ($\mathrm{UVT}_{1\mathrm{cm}} = 0.95$). Row `UV4` ($F = 250\ \mathrm{J/m^2}$) has a blank `measured_lrv` cell due to a contaminated dilution blank; row `UV5` ($F = 500\ \mathrm{J/m^2}$, unfiltered turbid sample at $\mathrm{UVT}_{1\mathrm{cm}} = 0.82$) hits a suspended-solids particle-shielding plateau at `measured_lrv = 3.15` versus ideal log-linear prediction `5.00` ($-37.0\%$ deficit).

## Derivation: parameter extraction, regime-gating diagnostics, and missing-data governance

### 1. Extracting RO transport parameters $(A_w, B_s)$ and diagnosing polarization/fouling anomalies

From Module 5, unfouled solution-diffusion water flux varies linearly with transmembrane pressure above $\Delta\Pi_0$:

$$
J_w(\Delta P) = A_w\,(\Delta P - \Delta\Pi_0) \implies A_w = \frac{J_{w,b} - J_{w,a}}{\Delta P_b - \Delta P_a}, \qquad \Delta\Pi_0 = \Delta P_a - \frac{J_{w,a}}{A_w}.
$$

Once $J_w$ and permeate salinity $C_p$ are measured on clean low-polarization points, inverting $C_p = C_f B_s / (J_w + B_s)$ solves explicitly for salt permeability $B_s$:

$$
B_s = J_w\,\frac{C_p}{C_f - C_p}.
$$

Checking consistency of $B_s$ across multiple pressures separates clean solution-diffusion operation from polarization or scaling breakdowns: when crossflow stalls in row `RO5`, apparent $B_{s,\mathrm{app}} = J_w C_p / (C_f - C_p)$ jumps sharply above clean $0.150\ \mathrm{LMH}$ while measured flux falls far below $A_w(\Delta P - \Delta\Pi_0)$! Computing normalized flux deficit $\delta_J = (J_{\mathrm{meas}} - J_{\mathrm{pred}}) / J_{\mathrm{pred}}$ and apparent salt-passage ratio $\mathrm{SP}_{\mathrm{meas}} / \mathrm{SP}_{\mathrm{pred}}$ flags `RO5` cleanly for exclusion prior to fitting intrinsic $(A_w, B_s)$.

### 2. Verifying Stokes quadratic scaling and Reynolds-number regime gating

Taking logarithms of Stokes' law $v_s = K_{\mathrm{St}}\,d_p^2$, where $K_{\mathrm{St}} = \frac{g(\rho_p - \rho_w)}{18\mu}$, yields a log-log slope of exactly $2.00$:

$$
\ln v_s = \ln K_{\mathrm{St}} + 2\ln d_p \implies m = \frac{\ln(v_{s,b}/v_{s,a})}{\ln(d_{p,b}/d_{p,a})} = 2.00.
$$

Every measured settling row MUST be paired with an explicit particle Reynolds number check using the **measured** velocity:

$$
Re_{p,\mathrm{meas}} = \frac{\rho_w\,v_{s,\mathrm{meas}}\,d_p}{\mu}.
$$

Whenever $Re_{p,\mathrm{meas}} > 1.0$ (as in `SC5`, where $Re_p = 12.1$), inertial wake separation raises drag coefficient $C_D$ far above $24/Re_p$, breaking the $d_p^2$ exponent. Naively regressing `SC1`–`SC6` together including `SC5` biases the fitted diameter exponent downward from $2.00$ to $1.76$ and corrupts clarifier overflow sizing!

### 3. Regressing Chick-Watson inactivation slope $k_{\mathrm{UV}}$ and isolating particle shielding

Under ideal single-population UV-C disinfection without particle clumping, $\mathrm{LRV}(F) = k_{\mathrm{UV}} F$ passes linearly through the origin with constant point-wise ratio $k_{\mathrm{UV},i} = \mathrm{LRV}_i / F_i$. When microbes reside inside opaque suspended flocs or aggregates (`UV5`), free-swimming cells die rapidly at low fluence while shielded cells survive even at $500\ \mathrm{J/m^2}$, bending the curve downward into a horizontal **tailing plateau** and depressing apparent $k_{\mathrm{UV},5} = 3.15 / 500 = 0.00630\ \mathrm{m^2/J}$ ($37\%$ below baseline $0.0100\ \mathrm{m^2/J}$).

### 4. Non-negotiable missing-data governance

Across the three CSVs, rows `RO4`, `SC4`, and `UV4` carry intentionally blank numeric measurement cells. Rigorous laboratory data stewardship mandates three strict rules: (i) **never zero-fill** blank measurements (substituting $0$ invents fake zero flux, zero velocity, or zero inactivation and wrecks regressions); (ii) **never silently impute** blank rows with fitted model predictions labeled as "observed data"; and (iii) whenever a model estimate is computed at a missing operating point (for example predicting `RO4` at $1.25\ \mathrm{MPa}$), label it explicitly as an **unverified model interpolation** separate from empirical observations.

## Fully worked example

Reconcile all three synthetic virtual-lab tables, extract model parameters exclusively from valid in-regime rows, and quantify each breakdown anomaly.

1. **Table 1 — RO flux and salt rejection (`RO1`–`RO6`):**
   - From `RO1` ($0.65\ \mathrm{MPa}, 10.00\ \mathrm{LMH}$) and `RO3` ($1.45\ \mathrm{MPa}, 30.00\ \mathrm{LMH}$):
     $$
     A_w = \frac{30.00 - 10.00}{1.45 - 0.65} = \frac{20.00}{0.80} = 25.00\ \mathrm{L/(m^2\cdot h\cdot MPa)}, \qquad \Delta\Pi_0 = 0.65 - \frac{10.00}{25.00} = 0.250\ \mathrm{MPa}.
     $$
   - Checking `RO2` ($1.05\ \mathrm{MPa}$) gives $J_{w,\mathrm{pred}} = 25.0(1.05 - 0.25) = 20.00\ \mathrm{LMH}$ and `RO6` ($1.65\ \mathrm{MPa}$) gives $35.00\ \mathrm{LMH}$—exact agreement!
   - Extracting $B_s$ from `RO3` ($J_w = 30.00\ \mathrm{LMH}$, $C_p = 14.93\ \mathrm{mg/L}$, $C_f = 3000\ \mathrm{mg/L}$):
     $$
     B_s = 30.00 \times \frac{14.93}{3000 - 14.93} = 0.1500\ \mathrm{LMH}, \qquad R_3 = 100\left(1 - \frac{14.93}{3000}\right) = 99.502\%.
     $$
   - Row `RO4` ($1.25\ \mathrm{MPa}$) remains blank (separate unverified model estimate: $J_w = 25.00\ \mathrm{LMH}$, $C_p = 17.89\ \mathrm{mg/L}$).
   - Anomaly `RO5` ($1.85\ \mathrm{MPa}$): unfouled linear model predicts $J_w = 25.0(1.85 - 0.25) = 40.00\ \mathrm{LMH}$ and $C_p = 3000(0.15/40.15) = 11.21\ \mathrm{mg/L}$ ($R = 99.63\%$). Measured `26.50 LMH` exhibits a **$-33.75\%$ flux collapse**, and measured `42.10 mg/L` ($R = 98.60\%$) represents **$3.76\times$ excess salt passage** (apparent $B_{s,\mathrm{app}} = 0.377\ \mathrm{LMH}$), confirming severe polarization and scaling!

2. **Table 2 — Settling column (`SC1`–`SC6`):**
   - Theoretical Stokes coefficient at $\rho_p = 2650$, $\rho_w = 998\ \mathrm{kg/m^3}$, $\mu = 0.00100\ \mathrm{Pa\cdot s}$:
     $$
     K_{\mathrm{St}} = \frac{9.81\,(2650 - 998)}{18 \times 0.00100} = 9.0034 \times 10^5\ \mathrm{m^{-1}\cdot s^{-1}}.
     $$
   - Checking `SC2` ($40.0\ \mu\mathrm{m}$): $v_s = 9.0034 \times 10^5 \times (4.00 \times 10^{-5})^2 = 1.4405\ \mathrm{mm/s}$ (matches `1.4405`, $Re_p = 0.0575$). Comparing `SC1` ($20\ \mu\mathrm{m}, 0.3601$) to `SC6` ($80\ \mu\mathrm{m}, 5.7622$): ratio is $5.7622 / 0.3601 = 16.00 = (80/20)^2$, confirming exact quadratic Stokes scaling ($Re_{p,6} = 0.460 < 1$).
   - Row `SC4` ($50.0\ \mu\mathrm{m}$) stays blank (separate model interpolation: $2.2509\ \mathrm{mm/s}$).
   - Anomaly `SC5` ($300.0\ \mu\mathrm{m}$): naive Stokes predicts $9.0034 \times 10^5 \times (3.00 \times 10^{-4})^2 = 81.03\ \mathrm{mm/s}$, whereas measured `40.52 mm/s` has $Re_{p,\mathrm{meas}} = 998(0.04052)(3.00 \times 10^{-4})/0.00100 = 12.13 > 1$, confirming $-50.0\%$ transitional-drag slowdown and mandatory exclusion from Stokes calibration.

3. **Table 3 — UV-C fluence inactivation (`UV1`–`UV6`):**
   - Clean rows `UV1`, `UV2`, `UV3`, `UV6` yield exact ratio $\mathrm{LRV}/F = 0.0100\ \mathrm{m^2/J}$ ($1.00, 2.00, 3.00, 4.00\text{-log}$ at $100, 200, 300, 400\ \mathrm{J/m^2}$).
   - Row `UV4` ($250\ \mathrm{J/m^2}$) remains blank (separate model interpolation: $2.50\text{-log}$).
   - Anomaly `UV5` ($500\ \mathrm{J/m^2}$, turbid unfiltered $\mathrm{UVT} = 0.82$): measured `3.15-log` falls $1.85\text{-log}$ ($-37.0\%$) short of ideal `5.00-log`, demonstrating particle shielding and why granular or membrane pre-filtration (Module 4) is indispensable before UV-C disinfection.

## Regimes, identifiability limits, and non-operational scope boundaries

Data reconciliation confirms internal consistency inside valid operating windows, yet single-channel residuals can remain ambiguous without orthogonal tests: for instance, in row `RO5`, flux drop alone cannot separate irreversible cake fouling from reversible concentration polarization without varying crossflow velocity or running a pure-water DI permeability check (developed formally in Module 17). All three CSV tables in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational constructs conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
