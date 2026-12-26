# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes verified outputs for `assignments/capstone-candidates.csv`. Every arithmetic step and unit conversion is written explicitly so learners can audit their own spreadsheets or Python scripts independently. This material belongs to an AI-assisted personal hobby and learning open-source STEM project; it is strictly computational, synthetic, unreviewed, formative-only, and non-clinical. Passing all five algebraic screens confers zero clinical preservation utility, zero human organ transplant or clinical tissue-banking approval, zero FDA or AATB regulatory certification, zero academic credit, and zero HR credentialing.

## Screening thresholds summary

Every candidate models a synthetic five-link multi-scale cryobiology and vitrification protocol with the following five independent dual-sided teaching screens:

1. **Link 1 — Osmotic tolerance & CPA equilibration (`osmotic`):** $V_{\mathrm{eq}}/V_0 = V_b + (1 - V_b)(C_0 / C_{e,\mathrm{step}}) \ge V_{\min}$ **and** $\tau_s = (1 - V_b) r / (3 P_s) \le t_{\max,\mathrm{load}}$.
2. **Link 2 — Arrhenius CPA toxicity survival (`toxicity`):** $k_{\mathrm{tox}}(T_{\mathrm{load}}) = k_{\mathrm{ref}}\exp\bigl(-(E_a/R)(1/T_{\mathrm{load}} - 1/T_{\mathrm{ref}})\bigr)$, $J_{\mathrm{tox}} = k_{\mathrm{tox}}(T_{\mathrm{load}}) C^2 t_{\mathrm{exp}}$, and $S_{\mathrm{tox},\%} = 100\exp(-J_{\mathrm{tox}}) \ge 90.0\%$.
3. **Link 3 — Vitrification glass transition & cooling margin (`vitrification`):** $T_g = (w_1 T_{g1} + k_g(1 - w_1)T_{g2})/(w_1 + k_g(1 - w_1)) \ge 145.0\ \mathrm{K}$ **and** $M_{\mathrm{cool}} = B_{\mathrm{cool}}/\mathrm{CCR} \ge 1.25$.
4. **Link 4 — Volumetric nanowarming & thermal fracture stress (`warming_fracture`):** $B_w = 60(c_{\mathrm{NP}}\,\mathrm{SAR})/(\rho c_p) \ge \mathrm{CWR}$ **and** $\sigma_{\mathrm{th}} = E\alpha_T \Delta T / (1 - \nu) \le \sigma_{\mathrm{lim}}$ (where $\alpha_T = \text{fr\_alphaT\_ppm\_K\_inv} \times 10^{-6}\ \mathrm{K}^{-1}$).
5. **Link 5 — Open-hardware cryostorage BOM & batch cost (`economics`):** $C_{\mathrm{cap}} \le 18{,}000\ \mathrm{CU}$ **and** $C_{\mathrm{batch}} = C_{\mathrm{cap}}/N_{\mathrm{batches}} + c_{\mathrm{var}} \le C_{\mathrm{bench}}$.

## Rehearsal configuration R_CRYO_1

Inputs: $V_b = 0.25$, $C_0 = 0.30\ \mathrm{M}$, $C_{e,\mathrm{step}} = 0.75\ \mathrm{M}$, $V_{\min} = 0.50$, $P_s = 1.50\ \mu\mathrm{m/min}$, $r = 12.0\ \mu\mathrm{m}$, $t_{\max,\mathrm{load}} = 3.0\ \mathrm{min}$; $k_{\mathrm{ref}} = 0.00150\ \mathrm{M}^{-2}\mathrm{min}^{-1}$, $E_a = 72.0\ \mathrm{kJ/mol}$, $T_{\mathrm{ref}} = T_{\mathrm{load}} = 277.15\ \mathrm{K}$, $C = 4.0\ \mathrm{M}$, $t_{\mathrm{exp}} = 2.50\ \mathrm{min}$; $w_1 = 0.55$, $T_{g1} = 168.0\ \mathrm{K}$, $T_{g2} = 136.0\ \mathrm{K}$, $k_g = 2.0$, $\mathrm{CCR} = 20.0\ \mathrm{K/min}$, $B_{\mathrm{cool}} = 32.0\ \mathrm{K/min}$; $c_{\mathrm{NP}} = 12.0\ \mathrm{kg/m}^3$, $\mathrm{SAR} = 400{,}000\ \mathrm{W/kg}$, $\rho = 1080\ \mathrm{kg/m}^3$, $c_p = 2500\ \mathrm{J/(kg\cdot K)}$, $\mathrm{CWR} = 85.0\ \mathrm{K/min}$, $E = 3000\ \mathrm{MPa}$, $\alpha_T = 1.00 \times 10^{-4}\ \mathrm{K}^{-1}$, $\nu = 0.25$, $\Delta T = 6.0\ \mathrm{K}$, $\sigma_{\mathrm{lim}} = 3.20\ \mathrm{MPa}$; $C_{\mathrm{cap}} = 12{,}000\ \mathrm{CU}$, $c_{\mathrm{var}} = 15.0\ \mathrm{CU/batch}$, $N_{\mathrm{batches}} = 250$, $C_{\mathrm{bench}} = 75.0\ \mathrm{CU/batch}$.

- **Link 1 (Osmotic):**
  $$
  \frac{V_{\mathrm{eq}}}{V_0} = 0.25 + 0.75\left(\frac{0.30}{0.75}\right) = 0.5500\ (\ge 0.50), \qquad \tau_s = \frac{0.75(12.0)}{3(1.50)} = 2.00\ \mathrm{min}\ (\le 3.0)\quad (\text{pass}).
  $$
- **Link 2 (Toxicity):** Since $T_{\mathrm{load}} = T_{\mathrm{ref}} = 277.15\ \mathrm{K}$, $k_{\mathrm{tox}} = 0.00150\ \mathrm{M}^{-2}\mathrm{min}^{-1}$, $J_{\mathrm{tox}} = (0.00150)(16.0)(2.50) = 0.06000$, and:
  $$
  S_{\mathrm{tox},\%} = 100\exp(-0.06000) = 94.18\%\ (\ge 90.0\%)\quad (\text{pass}).
  $$
- **Link 3 (Vitrification):**
  $$
  T_g = \frac{0.55(168.0) + 2.0(0.45)(136.0)}{0.55 + 2.0(0.45)} = \frac{92.40 + 122.40}{1.45} = 148.14\ \mathrm{K}\ (\ge 145.0\ \mathrm{K}), \qquad M_{\mathrm{cool}} = \frac{32.0}{20.0} = 1.60\ (\ge 1.25)\quad (\text{pass}).
  $$
- **Link 4 (Nanowarming & Fracture):**
  $$
  B_w = 60\,\frac{(12.0)(400{,}000)}{(1080)(2500)} = 106.67\ \mathrm{K/min}\ (\ge 85.0\ \mathrm{K/min}), \qquad \sigma_{\mathrm{th}} = \frac{(3000)(1.00 \times 10^{-4})(6.0)}{0.75} = 2.40\ \mathrm{MPa}\ (\le 3.20\ \mathrm{MPa})\quad (\text{pass}).
  $$
- **Link 5 (Economics):** $C_{\mathrm{cap}} = 12{,}000\ \mathrm{CU}$ ($\le 18{,}000$) and $C_{\mathrm{batch}} = 12{,}000 / 250 + 15.0 = 63.00\ \mathrm{CU/batch}$ ($\le 75.0$) (**pass**).

`R_CRYO_1` clears all five synthetic multi-scale screens with clean engineering margins.

## Rehearsal configuration R_CRYO_2

Inputs differing from `R_CRYO_1`: $T_{\mathrm{load}} = 291.15\ \mathrm{K}$; $c_{\mathrm{NP}} = 7.0\ \mathrm{kg/m}^3$, $\Delta T = 10.0\ \mathrm{K}$; $C_{\mathrm{cap}} = 22{,}000\ \mathrm{CU}$, $c_{\mathrm{var}} = 20.0\ \mathrm{CU/batch}$.

- **Link 1 (Osmotic):** $V_{\mathrm{eq}}/V_0 = 0.5500$, $\tau_s = 2.00\ \mathrm{min}$ (**pass**).
- **Link 2 (Toxicity):** Warming $+14.0\ \mathrm{K}$ multiplies $k_{\mathrm{tox}}$ by $\exp(8659.61(1/277.15 - 1/291.15)) = 4.4926$, pushing $J_{\mathrm{tox}} = 0.26956$ and collapsing $S_{\mathrm{tox},\%} = 76.37\% < 90.0\%$ (**fails**!).
- **Link 3 (Vitrification):** $T_g = 148.14\ \mathrm{K}$, $M_{\mathrm{cool}} = 1.60$ (**pass**).
- **Link 4 (Nanowarming & Fracture):** $B_w = 62.22\ \mathrm{K/min} < 85.0\ \mathrm{K/min}$ (devitrification!) AND $\sigma_{\mathrm{th}} = 4.00\ \mathrm{MPa} > 3.20\ \mathrm{MPa}$ (glass cracking!) (**fails**!).
- **Link 5 (Economics):** $C_{\mathrm{cap}} = 22{,}000 > 18{,}000\ \mathrm{CU}$ and $C_{\mathrm{batch}} = 22{,}000 / 250 + 20.0 = 108.00 > 75.0\ \mathrm{CU/batch}$ (**fails**!).

`R_CRYO_2` passes osmotic and vitrification links yet fails toxicity, warming/fracture, and BOM economics, demonstrating why independent per-link pass/fail flags are mandatory.

## Candidate dataset summary

| Candidate | $V_{\mathrm{eq}}/V_0$ | $\tau_s$ (min) | $S_{\mathrm{tox}}$ (%) | $T_g$ (K) | $M_{\mathrm{cool}}$ | $B_w$ (K/min) | $\sigma_{\mathrm{th}}$ (MPa) | $C_{\mathrm{batch}}$ (CU) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_CRYO_1 | 0.4375 | 3.33 | 94.18 | 148.14 | 1.60 | 106.67 | 2.40 | 102.00 | economics, osmotic |
| P_CRYO_2 | 0.5714 | 2.00 | 96.25 | 149.71 | 1.80 | 124.44 | 2.20 | 59.00 | none |
| P_CRYO_3 | 0.5500 | 2.00 | 94.18 | 142.79 | 1.10 | 106.67 | 4.40 | 63.00 | vitrification, warming_fracture |
| P_CRYO_4 | 0.5500 | 2.00 | 83.68 | 148.14 | 1.60 | 71.11 | 2.40 | 100.00 | economics, toxicity, warming_fracture |

## Scope and limitations reminder

Only `R_CRYO_1` (rehearsal) and `P_CRYO_2` (evaluation) satisfy all five synthetic screens simultaneously. Observe that `P_CRYO_4` clears the $18{,}000\ \mathrm{CU}$ capital cap ($15{,}000\ \mathrm{CU}$) yet fails Link 5 because $200$ annual batches plus $25.0\ \mathrm{CU/batch}$ yield $C_{\mathrm{batch}} = 100.00 > 75.0\ \mathrm{CU/batch}$. Passing these computational screens never establishes clinical biopreservation suitability, human organ transplant safety, or FDA/AATB tissue-bank certification.
