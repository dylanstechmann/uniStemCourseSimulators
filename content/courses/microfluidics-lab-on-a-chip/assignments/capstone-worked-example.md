# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only synthetic data from `assignments/capstone-rehearsal.csv` and summarizes expected screening outputs for `assignments/capstone-candidates.csv`. It demonstrates every arithmetic link so learners can audit their own scripts or spreadsheets. All records are `synthetic-original` and formative only; they do not establish clinical safety, GMP qualification, biocompatibility, or medical-device certification.

## Screening thresholds summary

The five synthetic teaching screens are:
1. Finite-aspect-ratio pressure drop $\Delta P \le 5000\ \mathrm{Pa}$ with $Re < 10$;
2. Wall shear stress $0.50\ \mathrm{Pa} \le \tau_w \le 2.00\ \mathrm{Pa}$;
3. Multi-lamination mixing ratio $\psi_{\mathrm{mix}} = L_{\mathrm{mix}} / L \le 1.00$;
4. Coupled oxygen supply-to-demand ratio $\Phi_{\mathrm{O}_2} \ge 1.50$;
5. Effective reagent-volume reduction factor $F_{\mathrm{vol}} = V_{\mathrm{ref}} / (V_{\mathrm{active}} + V_{\mathrm{dead}}) \ge 50.0\ \text{fold}$.

## Rehearsal candidate R_CHIP_1

Inputs: $w = 200\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$, $L = 25\ \mathrm{mm}$, $\mu = 1.0\ \mathrm{mPa\cdot s}$, $Q = 5.0\ \mu\mathrm{L/min} = 8.3333 \times 10^{-11}\ \mathrm{m^3/s}$, $D = 400\ \mu\mathrm{m^2/s}$, $N = 4$, $P_{\mathrm{PDMS}} = 0.20\ \mu\mathrm{mol/(m\cdot s\cdot MPa)}$, $\delta = 200\ \mu\mathrm{m}$, $\Delta p_{\mathrm{O}_2} = 0.015\ \mathrm{MPa}$, $c_{\mathrm{in}} = 200\ \mu\mathrm{M}$, $q_{\mathrm{cell}} = 10.0\ \mu\mathrm{mol/(m^2\cdot s)}$, $V_{\mathrm{dead}} = 2.5\ \mu\mathrm{L}$, $V_{\mathrm{ref}} = 200\ \mu\mathrm{L}$.

- **Pressure & Reynolds:** $h/w = 0.25$, sidewall factor $1 - 0.630(0.25) = 0.8425$.
  $$
  R_{h,\mathrm{rect}} = \frac{12(1.0 \times 10^{-3})(0.025)}{(2.0 \times 10^{-4})(5.0 \times 10^{-5})^3(0.8425)} = 1.42433 \times 10^{13}\ \mathrm{Pa\cdot s/m^3}.
  $$
  Thus $\Delta P = 1186.94\ \mathrm{Pa}$ (pass, $\le 5000$) and $Re = 2(1000)(8.3333 \times 10^{-11}) / [1.0 \times 10^{-3}(2.5 \times 10^{-4})] = 0.667$ (pass, $< 10$).
- **Wall shear stress:** $\tau_w = 6(1.0 \times 10^{-3})(8.3333 \times 10^{-11}) / [(2.0 \times 10^{-4})(5.0 \times 10^{-5})^2] = 1.0000\ \mathrm{Pa}$ (pass, in $[0.50, 2.00]$).
- **Diffusive mixing:** Mean speed $U = Q / (wh) = 8.3333\ \mathrm{mm/s}$, half-lamella distance $w_{\mathrm{diff}} = 200 / (2 \times 4) = 25.0\ \mu\mathrm{m}$, so
  $$
  L_{\mathrm{mix}} = \frac{(8.3333 \times 10^{-3})(2.50 \times 10^{-5})^2}{2(4.0 \times 10^{-10})} = 6.510\ \mathrm{mm}, \qquad \psi_{\mathrm{mix}} = \frac{6.510}{25.0} = 0.2604 \quad (\text{pass}, \le 1.00).
  $$
- **Oxygen budget:** Floor area $A = 5.0 \times 10^{-6}\ \mathrm{m^2}$. $J_{\mathrm{O}_2} = 0.20(0.015)/(2.0 \times 10^{-4}) = 15.0\ \mu\mathrm{mol/(m^2\cdot s)}$, giving $\dot{n}_{\mathrm{PDMS}} = 0.07500\ \mathrm{nmol/s}$. Convective inflow adds $\dot{n}_{\mathrm{conv}} = 0.01667\ \mathrm{nmol/s}$ against demand $\dot{n}_{\mathrm{demand}} = 0.05000\ \mathrm{nmol/s}$, yielding $\Phi_{\mathrm{O}_2} = (0.07500 + 0.01667)/0.05000 = 1.8333$ (pass, $\ge 1.50$).
- **Reagent miniaturization:** $V_{\mathrm{active}} = 0.250\ \mu\mathrm{L}$, total $2.750\ \mu\mathrm{L}$, giving $F_{\mathrm{vol}} = 200 / 2.750 = 72.73\ \text{fold}$ (pass, $\ge 50$).

`R_CHIP_1` satisfies all five synthetic screens with balanced margins.

## Rehearsal candidate R_CHIP_2

Inputs: $w = 250\ \mu\mathrm{m}$, $h = 40\ \mu\mathrm{m}$, $L = 20\ \mathrm{mm}$, $\mu = 1.0\ \mathrm{mPa\cdot s}$, $Q = 10.0\ \mu\mathrm{L/min} = 1.6667 \times 10^{-10}\ \mathrm{m^3/s}$, $D = 200\ \mu\mathrm{m^2/s}$, $N = 2$, $\delta = 750\ \mu\mathrm{m}$, $V_{\mathrm{dead}} = 3.0\ \mu\mathrm{L}$.

- **Pressure & Reynolds:** $h/w = 0.16$, $1 - 0.630(0.16) = 0.8992$, giving $\Delta P = 2780.25\ \mathrm{Pa}$ (pass) and $Re = 1.149$ (pass).
- **Wall shear stress:** $\tau_w = 2.5000\ \mathrm{Pa}$ (fails, $> 2.00\ \mathrm{Pa}$).
- **Diffusive mixing:** $U = 16.667\ \mathrm{mm/s}$, $w_{\mathrm{diff}} = 62.5\ \mu\mathrm{m}$, so $L_{\mathrm{mix}} = 162.76\ \mathrm{mm}$ and $\psi_{\mathrm{mix}} = 8.1380$ (fails severely, $> 1.00$).
- **Oxygen budget:** Thick $750\ \mu\mathrm{m}$ PDMS cuts $J_{\mathrm{O}_2}$ to $4.0\ \mu\mathrm{mol/(m^2\cdot s)}$ ($\dot{n}_{\mathrm{PDMS}} = 0.02000\ \mathrm{nmol/s}$), plus $\dot{n}_{\mathrm{conv}} = 0.03333\ \mathrm{nmol/s}$ against demand $0.05000\ \mathrm{nmol/s}$, yielding $\Phi_{\mathrm{O}_2} = 1.0667$ (fails, $< 1.50$).
- **Reagent miniaturization:** $V_{\mathrm{active}} = 0.200\ \mu\mathrm{L}$, $V_{\mathrm{tot}} = 3.200\ \mu\mathrm{L}$, giving $F_{\mathrm{vol}} = 62.50\ \text{fold}$ (pass, $\ge 50$).

`R_CHIP_2` passes pressure and volume screens while failing shear, mixing, and oxygen—demonstrating why every link must be audited separately.

## Candidate dataset summary

| Candidate | $\Delta P$ (Pa) | $Re$ | $\tau_w$ (Pa) | $L_{\mathrm{mix}}$ (mm) | $\psi_{\mathrm{mix}}$ | $\Phi_{\mathrm{O}_2}$ | $F_{\mathrm{vol}}$ (fold) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| P_CHIP_1 | 5898.08 | 1.064 | 3.0612 | 13.951 | 0.4650 | 1.6167 | 90.50 | pressure, shear |
| P_CHIP_2 | 1289.21 | 0.690 | 1.0000 | 8.333 | 0.2976 | 1.9643 | 78.86 | none |
| P_CHIP_3 | 690.23 | 1.304 | 1.2500 | 250.000 | 16.6667 | 1.0417 | 23.92 | mixing, oxygen, volume |
| P_CHIP_4 | 356.08 | 0.200 | 0.3000 | 1.953 | 0.0781 | 0.7667 | 114.29 | shear, oxygen |

## Uncertainty and scope reminder

Height tolerance ($\delta h/h$) dominates pressure ($3\times$ amplification) and shear ($2\times$ amplification), while PDMS membrane thickness tolerance directly shifts $\Phi_{\mathrm{O}_2}$. Both `R_CHIP_1` and `P_CHIP_2` pass all five synthetic screens with healthy margins, yet passing algebraic teaching screens never establishes biological safety, low drug sorption, sterility, GMP readiness, or medical-device qualification.
