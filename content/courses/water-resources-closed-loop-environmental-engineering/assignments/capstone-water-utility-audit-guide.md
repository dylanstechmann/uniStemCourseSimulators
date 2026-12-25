# Capstone Project Guide: Synthetic Closed-Loop Lab Water Treatment, Desalination, Disinfection & Reuse Utility Audit

## Project purpose and non-operational scope boundaries

This optional, ungraded capstone project integrates every core water-resources and closed-loop environmental engineering discipline across the course—aqueous carbonate scaling ($\mathrm{LSI}$), discrete clarifier surface overflow rate ($v_c = Q/A$), reverse-osmosis solution-diffusion transport with concentration polarization ($\mathrm{CP}$) and salt rejection, Beer-Lambert UV-C germicidal fluence and Chick-Watson log inactivation, closed-loop greywater reuse closure and brine burden, specific electrical energy with energy-recovery devices (ERDs), levelized cost of water ($\mathrm{LCOW}$), quadrature uncertainty budgets, and membrane/probe identifiability—into one quantitative five-link utility audit. You will screen a suite of synthetic closed-loop modular laboratory water utilities supplying $Q_p = 2.00\ \mathrm{m^3/h}$ of reclaimed purified utility water ($6000\ \mathrm{h/yr}$ annual runtime, $V_{\mathrm{yr}} = 12{,}000\ \mathrm{m^3/yr}$) from brackish reclaimed greywater feed. Every candidate facility, hydraulic parameter, cost input in synthetic unitless currency ($\mathrm{CU}$), and pass/fail screening threshold is strictly **synthetic-original** educational material created for this personal hobby and learning open-source STEM project with substantial AI assistance. Passing these algebraic teaching screens NEVER confers potable-water regulatory certification, municipal discharge or reuse permit approval, Professional Engineer (PE) stamping, clinical or pharmaceutical Water for Injection (WFI) release, academic credit, or HR credentialing.

## Synthetic datasets and column definitions

Two `synthetic-original` CSV tables in `assignments/` drive the audit:

- `assignments/capstone-rehearsal.csv` contains two rehearsal candidates (`R_WTR_1` and `R_WTR_2`) paired with complete intermediate calculations in `assignments/capstone-worked-example.md` so you can verify your spreadsheet or Python pipeline before auditing new designs.
- `assignments/capstone-candidates.csv` contains four evaluation candidates (`P_WTR_1` through `P_WTR_4`) crafted to exhibit distinct multi-link failure patterns, with **exactly one** candidate passing all five teaching screens.

Both CSVs share identical columns: `candidate_id`, `data_status` (always `synthetic-original`), `permeate_flow_m3_h` ($Q_p$), `recovery_Y` ($Y$), `clarifier_area_m2` ($A_{\mathrm{clar}}$), `feed_pH` ($\mathrm{pH}_f$), `feed_pHs0` ($\mathrm{pH}_{s,0}$), `membrane_area_m2` ($A_{\mathrm{mem}}$), `mass_transfer_km_LMH` ($k_m$), `feed_osmotic_MPa` ($\Pi_f$), `permeability_Aw_LMH_MPa` ($A_w$), `feed_tmp_MPa` ($\Delta P_f$), `salt_perm_Bs_LMH` ($B_s$), `uvt_1cm` ($\mathrm{UVT}_{1\mathrm{cm}}$), `uv_wall_irrad_W_m2` ($E_0$), `uv_path_cm` ($b$), `uv_volume_m3` ($V_{\mathrm{UV}}$), `greywater_capture_rgw` ($r_{\mathrm{gw}}$), `pump_eff` ($\eta_p$), `erd_eff` ($\eta_{\mathrm{ERD}}$), `aux_sec_kWh_m3` ($\mathrm{SEC}_{\mathrm{aux}}$), `fixed_cost_CU_yr` ($C_{\mathrm{fixed,yr}}$), `cartridge_cost_CU_m3` ($c_{\mathrm{cart}}$), and `notes`. Across all candidates, use standardized synthetic constants: annual operating hours $H_{\mathrm{yr}} = 6000\ \mathrm{h/yr}$ ($V_{\mathrm{yr}} = 6000\,Q_p$), UV-C surrogate rate constant $k_{\mathrm{UV}} = 0.0100\ \mathrm{m^2/J}$, synthetic electricity tariff $p_{\mathrm{elec}} = 0.15\ \mathrm{CU/(kW\cdot h)}$, and synthetic brine management charge $c_{\mathrm{brine}} = 1.20\ \mathrm{CU/m^3\ brine}$.

## Derivation: the five coupled water-utility screening links

Evaluate every candidate explicitly across all five physical links derived in Modules 1 through 14—never collapse distinct pretreatment, membrane, disinfection, water-closure, and energy-cost failures into a single opaque weighted index!

### 1. Pretreatment clarification and concentrate calcite scaling (`pretreatment`)

To deliver permeate flow $Q_p$ at RO recovery fraction $Y$, upstream pretreatment must clarify total feed flow $Q_{\mathrm{feed}} = Q_p / Y$ ($\mathrm{m^3/h}$) across plan clarifier area $A_{\mathrm{clar}}$ ($\mathrm{m^2}$), setting ideal critical settling velocity (surface overflow rate, Module 3):

$$
v_c = \frac{Q_{\mathrm{feed}}}{A_{\mathrm{clar}}} = \frac{Q_p}{Y\,A_{\mathrm{clar}}}.
$$

Inside the RO brine channel, rejected calcium and bicarbonate ions concentrate by $\mathrm{CF} = 1 / (1 - Y)$. Neglecting the secondary Debye-Hückel shielding offset (conservative screening upper bound, Module 1), concentrate saturation pH shifts downward by $2\log_{10}(\mathrm{CF})$, raising the brine Langelier Saturation Index to

$$
\mathrm{LSI}_{\mathrm{brine}} = \left(\mathrm{pH}_f - \mathrm{pH}_{s,0}\right) + 2\log_{10}(\mathrm{CF}), \qquad \mathrm{CF} = \frac{1}{1 - Y}.
$$

*Synthetic teaching screen 1:* $v_c \le 1.20\ \mathrm{m/h}$ **and** $\mathrm{LSI}_{\mathrm{brine}} \le +1.50$ (synthetic antiscalant-conditioned ceiling).

### 2. Reverse osmosis polarized flux margin and observed salt rejection (`membrane`)

Operating permeate flow $Q_p$ ($\mathrm{m^3/h}$) across total active membrane area $A_{\mathrm{mem}}$ ($\mathrm{m^2}$) demands nominal average permeate flux $J_{\mathrm{nom}} = 1000\,Q_p / A_{\mathrm{mem}}$ ($\mathrm{L/(m^2\cdot h)}$, $\mathrm{LMH}$). Film-theory concentration polarization modulus (Module 6) amplifies the channel-average bulk osmotic pressure $\Pi_{\mathrm{avg}} = \Pi_f (1 + \mathrm{CF}) / 2$ up to wall osmotic backpressure $\Pi_m = \mathrm{CP}\,\Pi_{\mathrm{avg}}$:

$$
\mathrm{CP} = \exp\!\left(\frac{J_{\mathrm{nom}}}{k_m}\right), \qquad \Pi_m = \mathrm{CP}\,\Pi_f\,\frac{1 + \mathrm{CF}}{2}, \qquad J_{\mathrm{cap}} = A_w\,(\Delta P_f - \Pi_m).
$$

Simultaneously, wall concentration amplification degrades observed bulk salt rejection (Module 6):

$$
R_{\mathrm{obs}}\ (\%) = 100\,\frac{J_{\mathrm{nom}}}{J_{\mathrm{nom}} + \mathrm{CP}\,B_s}.
$$

*Synthetic teaching screen 2:* hydraulic flux capacity $J_{\mathrm{cap}} \ge J_{\mathrm{nom}}$ **and** observed salt rejection $R_{\mathrm{obs}} \ge 98.50\%$.

### 3. UV-C germicidal fluence and Chick-Watson log inactivation (`disinfection`)

Converting $1\text{-cm}$ UV transmittance $\mathrm{UVT}_{1\mathrm{cm}}$ into Napierian attenuation coefficient $\alpha_e = -\ln(\mathrm{UVT}_{1\mathrm{cm}})$ ($\mathrm{cm^{-1}}$, since $\ln(\mathrm{UVT}) = \ln(10)\log_{10}(\mathrm{UVT})$!), averaging incident sleeve irradiance $E_0$ across annular path $b$ ($\mathrm{cm}$), and multiplying by plug-flow hydraulic residence time $\tau_{\mathrm{UV}} = 3600\,V_{\mathrm{UV}} / Q_p$ ($\mathrm{s}$) gives delivered fluence $F_{\mathrm{UV}}$ ($\mathrm{J/m^2}$) and Chick-Watson log inactivation (Module 8):

$$
E_{\mathrm{avg}} = E_0\,\frac{1 - e^{-\alpha_e b}}{\alpha_e\,b}, \qquad F_{\mathrm{UV}} = E_{\mathrm{avg}}\,\frac{3600\,V_{\mathrm{UV}}}{Q_p}, \qquad \mathrm{LRV} = k_{\mathrm{UV}}\,F_{\mathrm{UV}}.
$$

*Synthetic teaching screen 3:* $F_{\mathrm{UV}} \ge 400.0\ \mathrm{J/m^2}$ **and** $\mathrm{LRV} \ge 4.00$.

### 4. Closed-loop water closure and specific brine discharge (`closure`)

Combining recoverable greywater capture fraction $r_{\mathrm{gw}}$ with RO recovery $Y$ determines overall loop water closure $R_{\mathrm{loop}}$ and specific brine discharge per unit permeate $q_{\mathrm{brine}}$ (Modules 11 and 14):

$$
R_{\mathrm{loop}} = r_{\mathrm{gw}}\,Y, \qquad q_{\mathrm{brine}} = \frac{1 - Y}{Y}.
$$

*Synthetic teaching screen 4:* $R_{\mathrm{loop}} \ge 0.60$ ($60\%$) **and** $q_{\mathrm{brine}} \le 0.45\ \mathrm{m^3/m^3}$.

### 5. Specific electrical energy and synthetic levelized cost (`energy_cost`)

Adding high-pressure RO pumping energy (with pump efficiency $\eta_p$ and ERD efficiency $\eta_{\mathrm{ERD}}$) to auxiliary EDI/UV/feed-pumping energy $\mathrm{SEC}_{\mathrm{aux}}$ gives total specific electrical energy $\mathrm{SEC}_{\mathrm{tot}}$ ($\mathrm{kW\cdot h/m^3}$), which combines with annualized fixed overhead, electricity, cartridge amortization, and brine disposal into $\mathrm{LCOW}$ ($\mathrm{CU/m^3}$, Modules 12 and 14):

$$
\mathrm{SEC}_{\mathrm{RO}} = \frac{\Delta P_f}{3.6\,\eta_p}\left(\frac{1 - \eta_{\mathrm{ERD}}\,(1 - Y)}{Y}\right), \qquad \mathrm{SEC}_{\mathrm{tot}} = \mathrm{SEC}_{\mathrm{RO}} + \mathrm{SEC}_{\mathrm{aux}},
$$

$$
\mathrm{LCOW} = \frac{C_{\mathrm{fixed,yr}}}{6000\,Q_p} + \mathrm{SEC}_{\mathrm{tot}}\,p_{\mathrm{elec}} + c_{\mathrm{cart}} + q_{\mathrm{brine}}\,c_{\mathrm{brine}}.
$$

*Synthetic teaching screen 5:* $\mathrm{SEC}_{\mathrm{tot}} \le 2.50\ \mathrm{kW\cdot h/m^3}$ **and** $\mathrm{LCOW} \le 4.00\ \mathrm{CU/m^3}$.

## Fully worked example

Walk through rehearsal candidate **R_WTR_1** from `assignments/capstone-rehearsal.csv` ($Q_p = 2.00\ \mathrm{m^3/h}$, $Y = 0.75$, $A_{\mathrm{clar}} = 3.00\ \mathrm{m^2}$, $\mathrm{pH}_f = 6.90$, $\mathrm{pH}_{s,0} = 7.30$, $A_{\mathrm{mem}} = 100.0\ \mathrm{m^2}$, $k_m = 80.0\ \mathrm{LMH}$, $\Pi_f = 0.250\ \mathrm{MPa}$, $A_w = 25.0\ \mathrm{LMH/MPa}$, $\Delta P_f = 1.75\ \mathrm{MPa}$, $B_s = 0.150\ \mathrm{LMH}$, $\mathrm{UVT}_{1\mathrm{cm}} = 0.94$, $E_0 = 130.0\ \mathrm{W/m^2}$, $b = 2.50\ \mathrm{cm}$, $V_{\mathrm{UV}} = 0.0020\ \mathrm{m^3}$, $r_{\mathrm{gw}} = 0.90$, $\eta_p = 0.78$, $\eta_{\mathrm{ERD}} = 0.80$, $\mathrm{SEC}_{\mathrm{aux}} = 0.65\ \mathrm{kW\cdot h/m^3}$, $C_{\mathrm{fixed,yr}} = 18{,}000\ \mathrm{CU/yr}$, $c_{\mathrm{cart}} = 1.20\ \mathrm{CU/m^3}$).

1. **Pretreatment link:** $Q_{\mathrm{feed}} = 2.00 / 0.75 = 2.667\ \mathrm{m^3/h}$, giving $v_c = 2.667 / 3.00 = 0.889\ \mathrm{m/h} \le 1.20$. With $\mathrm{CF} = 1 / 0.25 = 4.00$:
   $$
   \mathrm{LSI}_{\mathrm{brine}} = (6.90 - 7.30) + 2\log_{10}(4.00) = -0.400 + 1.204 = +0.804 \le +1.50 \quad (\textbf{PASS}).
   $$
2. **Membrane link:** $J_{\mathrm{nom}} = 2000 / 100.0 = 20.00\ \mathrm{LMH}$, $\mathrm{CP} = \exp(20.0 / 80.0) = \exp(0.25) = 1.2840$. Channel average $\Pi_{\mathrm{avg}} = 0.250(1 + 4.00)/2 = 0.6250\ \mathrm{MPa}$, wall $\Pi_m = 1.2840 \times 0.6250 = 0.8025\ \mathrm{MPa}$. Therefore
   $$
   J_{\mathrm{cap}} = 25.0\,(1.75 - 0.8025) = 23.69\ \mathrm{LMH} \ge 20.00, \qquad R_{\mathrm{obs}} = 100\,\frac{20.00}{20.00 + 1.2840(0.150)} = 99.046\% \ge 98.50\% \quad (\textbf{PASS}).
   $$
3. **Disinfection link:** $\alpha_e = -\ln(0.94) = 0.061875\ \mathrm{cm^{-1}}$, $\alpha_e b = 0.15469$, $E_{\mathrm{avg}} = 130.0(1 - e^{-0.15469})/0.15469 = 120.44\ \mathrm{W/m^2}$. Residence time $\tau_{\mathrm{UV}} = 3600(0.0020)/2.00 = 3.60\ \mathrm{s}$, giving
   $$
   F_{\mathrm{UV}} = 120.44 \times 3.60 = 433.6\ \mathrm{J/m^2} \ge 400.0, \qquad \mathrm{LRV} = 4.336 \ge 4.00 \quad (\textbf{PASS}).
   $$
4. **Closure link:** $R_{\mathrm{loop}} = 0.90 \times 0.75 = 0.675 \ge 0.60$ and $q_{\mathrm{brine}} = 0.25 / 0.75 = 0.333\ \mathrm{m^3/m^3} \le 0.45$ (**PASS**).
5. **Energy and cost link:**
   $$
   \mathrm{SEC}_{\mathrm{RO}} = \frac{1.75}{3.6(0.78)}\,\frac{1 - 0.80(0.25)}{0.75} = 0.6232 \times 1.0667 = 0.6648\ \mathrm{kW\cdot h/m^3}, \qquad \mathrm{SEC}_{\mathrm{tot}} = 0.6648 + 0.650 = 1.315\ \mathrm{kW\cdot h/m^3} \le 2.50,
   $$
   $$
   \mathrm{LCOW} = \frac{18{,}000}{12{,}000} + 1.315(0.15) + 1.20 + 0.3333(1.20) = 1.500 + 0.197 + 1.200 + 0.400 = 3.297\ \mathrm{CU/m^3} \le 4.00 \quad (\textbf{PASS}).
   $$

Contrast rehearsal candidate **R_WTR_2** (detailed in `assignments/capstone-worked-example.md`): it passes pretreatment ($v_c = 0.889$, $\mathrm{LSI}_{\mathrm{brine}} = +0.904$) and closure ($R_{\mathrm{loop}} = 0.638$, $q_{\mathrm{brine}} = 0.333$), yet fails membrane ($J_{\mathrm{cap}} = 27.59 < 33.33\ \mathrm{LMH}$, $R_{\mathrm{obs}} = 97.85\%$), disinfection ($F_{\mathrm{UV}} = 256.7\ \mathrm{J/m^2}$ from turbid $\mathrm{UVT} = 0.72$), and energy-cost ($\mathrm{SEC}_{\mathrm{tot}} = 2.618\ \mathrm{kW\cdot h/m^3}$, $\mathrm{LCOW} = 4.893\ \mathrm{CU/m^3}$ due to zero ERD and heavy cartridge load).

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Audit pipeline):** Implement all five screening links with exact SI unit bookkeeping, verify $\mathrm{CP} = \exp(J_{\mathrm{nom}}/k_m)$ and exact polarized rejection $R_{\mathrm{obs}} = J_{\mathrm{nom}}/(J_{\mathrm{nom}} + \mathrm{CP}\,B_s)$, and document all idealizations and `synthetic-original` provenance.
- **M2 (Rehearsal verification):** Reproduce `R_WTR_1` and `R_WTR_2` against `assignments/capstone-worked-example.md` and report explicit per-link pass/fail causes rather than an opaque composite score.
- **M3 (Evaluation candidates & uncertainty):** Screen `P_WTR_1` through `P_WTR_4`, confirm `P_WTR_2` as the unique all-pass utility design, propagate independent measurement uncertainties into $\mathrm{SEC}_{\mathrm{RO}}$ and settling/headloss links, and diagnose each failing candidate's physical bottleneck.
- **M4 (Coupled sensitivity & identifiability):** Perturb RO recovery ($Y: 0.75 \to 0.85$ and $0.90$) and upstream optical clarity ($\mathrm{UVT}_{1\mathrm{cm}}: 0.94 \to 0.78$) on `R_WTR_1` to locate screen-flip cliffs, and explain why a single steady RO flux reading cannot distinguish permeability fouling ($A_w$) from concentration polarization ($\mathrm{CP}$).
- **M5 (Non-operational scope memo):** State at least two model idealizations (such as simplified constant-temperature ideal van 't Hoff osmotic pressure, plug-flow UV hydraulics without particle shielding, or omitted non-carbonate silica/gypsum scaling), propose a non-operational bounding check for each, and explicitly disclaim potable-water certification, municipal permitting, PE stamping, clinical/pharmaceutical WFI release, academic credit, and HR credentialing.
