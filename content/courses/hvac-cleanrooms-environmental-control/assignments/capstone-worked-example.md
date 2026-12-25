# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only `synthetic-original` data from `assignments/capstone-rehearsal.csv` and summarizes the expected screening table for `assignments/capstone-candidates.csv`. It shows every intermediate SI value so learners can audit their spreadsheets or scripts independently. All outputs are strictly educational and formative-only; they do not confer Professional Engineer (PE) mechanical design stamps, ISO 14644 cleanroom certification, ASHRAE energy-code compliance, or Biosafety Level (BSL) commissioning approval.

## Synthetic screening thresholds summary

1. **Envelope transmission:** $U_{\mathrm{eff}} = U_{\mathrm{wall}} + \Psi L_{\mathrm{bridge}}/A_{\mathrm{env}} \le 0.35\ \mathrm{W/(m^2\cdot K)}$ and $\dot{Q}_{\mathrm{env}} = U_{\mathrm{eff}} A_{\mathrm{env}} \Delta T_{\mathrm{design}} \le 2500\ \mathrm{W}$.
2. **Cleanroom particulate control:** $C_{\mathrm{ss}} = G / (Q_{\mathrm{sup}}\eta_{\mathrm{eff}}) \le 3520\ \mathrm{particles/m^3}$ and $t_{1/2} = (60 \ln 2)/(\mathrm{ACH}\,\eta_{\mathrm{eff}}) \le 2.50\ \mathrm{min}$, with $\eta_{\mathrm{eff}} = (1 - f_{\mathrm{bypass}})\eta_{\mathrm{HEPA}}$.
3. **Positive differential pressure cascade:** $12.0\ \mathrm{Pa} \le \Delta P_{\mathrm{room}} = \frac{1}{2}\rho\left(\frac{\Delta Q_{\mathrm{offset}}}{C_d A_{\mathrm{crack}}}\right)^2 \le 30.0\ \mathrm{Pa}$ ($\rho = 1.20\ \mathrm{kg/m^3}$, $C_d = 0.61$).
4. **Make-up air conditioning power:** $\dot{Q}_{\mathrm{MUA}} = \rho Q_{\mathrm{OA}}(1 - \varepsilon_h)\Delta h_{\mathrm{OA}} \le 8.00\ \mathrm{kW}$.
5. **Fan electrical power intensity:** $\mathrm{FPI} = \frac{Q_{\mathrm{sup}}\Delta P_{\mathrm{sys}}}{\eta_{\mathrm{fan}} A_{\mathrm{floor}}} \le 35.0\ \mathrm{W/m^2}$.

## Rehearsal candidate R_LAB_1 (all five screens pass)

Inputs: $U_{\mathrm{wall}} = 0.22$, $\Psi = 0.08$, $L_{\mathrm{bridge}} = 40.0$, $A_{\mathrm{env}} = 160.0$, $\Delta T = 25.0$, $V = 150.0$, $A_{\mathrm{floor}} = 50.0$, $\mathrm{ACH} = 24.0$, $\eta_{\mathrm{HEPA}} = 0.99995$, $f_{\mathrm{bypass}} = 0.0002$, $G = 2000$, $\Delta Q_{\mathrm{offset}} = 0.080$, $A_{\mathrm{crack}} = 0.025$, $Q_{\mathrm{OA}} = 0.25$, $\varepsilon_h = 0.70$, $\Delta h_{\mathrm{OA}} = 45.0$, $\Delta P_{\mathrm{sys}} = 750.0$, $\eta_{\mathrm{fan}} = 0.60$.

- **Envelope:** $U_{\mathrm{eff}} = 0.22 + 0.08(40.0)/160.0 = 0.2400\ \mathrm{W/(m^2\cdot K)}$ ($\le 0.35$); $\dot{Q}_{\mathrm{env}} = 0.2400(160.0)(25.0) = 960.0\ \mathrm{W}$ ($\le 2500$) — **PASS**.
- **Cleanliness:** $Q_{\mathrm{sup}} = 24.0(150.0)/3600 = 1.0000\ \mathrm{m^3/s}$; $\eta_{\mathrm{eff}} = (1 - 0.0002)(0.99995) = 0.999750$; $C_{\mathrm{ss}} = 2000 / 0.999750 = 2000.5\ \mathrm{m^{-3}}$ ($\le 3520$); $t_{1/2} = 60\ln 2 / (24.0 \times 0.999750) = 1.733\ \mathrm{min}$ ($\le 2.50$) — **PASS**.
- **Pressure:** $\Delta P_{\mathrm{room}} = 0.60 \times (0.080 / [0.61 \times 0.025])^2 = 16.51\ \mathrm{Pa}$ ($\in [12.0, 30.0]$) — **PASS**.
- **Make-up air:** $\dot{Q}_{\mathrm{MUA}} = 1.20(0.25)(0.30)(45.0) = 4.050\ \mathrm{kW}$ ($\le 8.00$) — **PASS**.
- **Fan power intensity:** $P_{\mathrm{fan}} = 1.0000(750.0)/0.60 = 1250.0\ \mathrm{W}$; $\mathrm{FPI} = 1250.0 / 50.0 = 25.00\ \mathrm{W/m^2}$ ($\le 35.0$) — **PASS**.

## Rehearsal candidate R_LAB_2 (fails cleanliness, MUA, and FPI)

Inputs: $U_{\mathrm{wall}} = 0.25$, $\Psi = 0.10$, $L_{\mathrm{bridge}} = 40.0$, $A_{\mathrm{env}} = 160.0$, $\Delta T = 25.0$, $V = 150.0$, $A_{\mathrm{floor}} = 50.0$, $\mathrm{ACH} = 15.0$, $\eta_{\mathrm{HEPA}} = 0.9995$, $f_{\mathrm{bypass}} = 0.0050$, $G = 2800$, $\Delta Q_{\mathrm{offset}} = 0.085$, $A_{\mathrm{crack}} = 0.025$, $Q_{\mathrm{OA}} = 0.35$, $\varepsilon_h = 0.00$, $\Delta h_{\mathrm{OA}} = 45.0$, $\Delta P_{\mathrm{sys}} = 1500.0$, $\eta_{\mathrm{fan}} = 0.50$.

- **Envelope:** $U_{\mathrm{eff}} = 0.25 + 0.10(40.0)/160.0 = 0.2750\ \mathrm{W/(m^2\cdot K)}$, $\dot{Q}_{\mathrm{env}} = 1100.0\ \mathrm{W}$ — **PASS**.
- **Cleanliness:** $Q_{\mathrm{sup}} = 15.0(150.0)/3600 = 0.6250\ \mathrm{m^3/s}$; $\eta_{\mathrm{eff}} = 0.9950(0.9995) = 0.994503$; $C_{\mathrm{ss}} = 2800 / (0.6250 \times 0.994503) = 4504.8\ \mathrm{m^{-3}}$ ($> 3520$); $t_{1/2} = 60\ln 2 / (15.0 \times 0.994503) = 2.788\ \mathrm{min}$ ($> 2.50$) — **FAIL**.
- **Pressure:** $\Delta P_{\mathrm{room}} = 0.60 \times (0.085 / 0.01525)^2 = 18.64\ \mathrm{Pa}$ — **PASS**.
- **Make-up air:** $\dot{Q}_{\mathrm{MUA}} = 1.20(0.35)(1.00)(45.0) = 18.900\ \mathrm{kW}$ ($> 8.00$) — **FAIL**.
- **Fan power intensity:** $P_{\mathrm{fan}} = 0.6250(1500.0)/0.50 = 1875.0\ \mathrm{W}$; $\mathrm{FPI} = 1875.0 / 50.0 = 37.50\ \mathrm{W/m^2}$ ($> 35.0$) — **FAIL**.

## Candidate dataset summary (`assignments/capstone-candidates.csv`)

| Candidate | $U_{\mathrm{eff}}$ ($\mathrm{W/(m^2\cdot K)}$) | $\dot{Q}_{\mathrm{env}}$ (W) | $C_{\mathrm{ss}}$ ($\mathrm{m^{-3}}$) | $t_{1/2}$ (min) | $\Delta P_{\mathrm{room}}$ (Pa) | $\dot{Q}_{\mathrm{MUA}}$ (kW) | $\mathrm{FPI}$ ($\mathrm{W/m^2}$) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| P_LAB_1 | 0.5075 | 2030.0 | 2200.3 | 1.733 | 16.51 | 12.960 | 26.00 | envelope, mua |
| P_LAB_2 | 0.2150 | 860.0 | 2215.7 | 1.600 | 17.35 | 3.780 | 25.16 | none |
| P_LAB_3 | 0.2400 | 960.0 | 4198.5 | 3.031 | 7.80 | 4.158 | 13.61 | cleanliness, pressure |
| P_LAB_4 | 0.2600 | 1040.0 | 1371.6 | 0.990 | 37.15 | 4.050 | 75.43 | fpi, pressure |

## Interpretation and engineering reminder

Candidate `P_LAB_2` is the unique evaluation design passing all five screens with healthy margins. Candidate `P_LAB_1` shows how poorly insulated bridged walls and minimal heat recovery fail energy screens even when cleanroom airflow and pressure work well; `P_LAB_3` shows how low ACH, a $2.0\%$ HEPA gasket bypass leak, and weak airflow offset fail both cleanliness and positive pressure; and `P_LAB_4` shows how brute-force over-ventilation ($\mathrm{ACH} = 42\ \mathrm{h^{-1}}$) and high static pressure blow past both over-pressurization ($37.15\ \mathrm{Pa}$) and fan-power intensity ($75.43\ \mathrm{W/m^2}$). Remember that passing these synthetic teaching screens never authorizes PE mechanical stamping, ISO 14644 cleanroom certification, or BSL commissioning.
