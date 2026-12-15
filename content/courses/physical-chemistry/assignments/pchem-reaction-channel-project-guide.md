# Coupled Spectro–Thermo–Kinetic Reaction Channel Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Physical Chemistry 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`physical-chemistry:project-m1-fugacity` through `physical-chemistry:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [pchem-reaction-rehearsal.csv](/api/v1/courses/physical-chemistry/resources/assignments/pchem-reaction-rehearsal.csv) (`R_CHEM_1`, `R_CHEM_2`)
- Project candidate table: [pchem-reaction-candidates.csv](/api/v1/courses/physical-chemistry/resources/assessment-specs/pchem-reaction-candidates.csv) (`P_C1`, `P_C2`, `P_C3`, `P_C4`)

## 1. Purpose and Governing Model Equations

Designing or auditing a gas-phase reaction channel requires coupling real-gas nonideality, reaction free-energy favorability, quantum zero-point energies, statistical vibrational population, and Eyring transition-state kinetics simultaneously. All configurations (`R_CHEM_1`, `R_CHEM_2`, `P_C1..P_C4`) are strictly synthetic mathematical models evaluated via five coupled equations using exact SI constants ($R = 8.31446\text{ J/(mol}\cdot\text{K)}$, $h = 6.62607 \times 10^{-34}\text{ J}\cdot\text{s}$, $k_B = 1.38065 \times 10^{-23}\text{ J/K}$, $c = 2.99792 \times 10^{10}\text{ cm/s}$, $N_A = 6.02214 \times 10^{23}\text{ mol}^{-1}$):

1. **Pressure-virial fugacity coefficient ($B$ converted from $\text{cm}^3/\text{mol}$ to $\text{m}^3/\text{mol}$ by $10^{-6}$, $P$ from bar to Pa by $10^5$):**
   $$\phi = \exp\left(\frac{B P}{R T}\right).$$
2. **Standard reaction Gibbs energy:**
   $$\Delta_r G^\circ(T) = \Delta_r H^\circ - T\,\frac{\Delta_r S^\circ}{1000} \quad [\text{kJ/mol}].$$
3. **Anharmonic Morse molar zero-point vibrational energy:**
   $$E_{\text{ZPE}} = \frac{N_A h c}{1000}\left(\frac{1}{2}\tilde{\nu}_e - \frac{1}{4}\tilde{\nu}_e x_e\right) \quad [\text{kJ/mol}].$$
4. **Harmonic vibrational partition function ($\Theta_v = h c \tilde{\nu}_e / k_B$):**
   $$q_{\text{vib}}(T) = \frac{1}{1 - e^{-\Theta_v / T}}.$$
5. **Eyring transition-state rate constant ($\kappa = 1$):**
   $$k_{\text{TST}}(T) = \frac{k_B T}{h}\exp\left(\frac{\Delta S^\ddagger}{R} - \frac{\Delta H^\ddagger \times 1000}{R T}\right) \quad [\text{s}^{-1}].$$

## 2. Project Screening Thresholds and Tasks (`P_C1..P_C4`)

For the four fictional project candidates `P_C1`, `P_C2`, `P_C3`, and `P_C4` in `pchem-reaction-candidates.csv`, test whether each satisfies all five synthetic screening thresholds:
- Ideal-gas proximity bound: $|\phi - 1| \le 0.120$
- Thermodynamic driving force bound: $\Delta_r G^\circ \le -5.0\text{ kJ/mol}$
- Vibrational zero-point stiffness bound: $E_{\text{ZPE}} \le 25.0\text{ kJ/mol}$
- Excited-state vibrational population bound: $q_{\text{vib}} \ge 1.050$
- Eyring kinetic turnover floor: $k_{\text{TST}} \ge 1.00\text{ s}^{-1}$

Complete the seven tasks across Milestones M1–M5:
1. Compute $\phi$ and $|\phi - 1|$ for every candidate (`P_C1..P_C4`) and check $|\phi - 1| \le 0.120$.
2. Compute $\Delta_r G^\circ(T)$ for each candidate and verify $\Delta_r G^\circ \le -5.0\text{ kJ/mol}$.
3. Compute $E_{\text{ZPE}}$ and $q_{\text{vib}}(T)$ from $\tilde{\nu}_e$ and $\tilde{\nu}_e x_e$, checking both spectroscopic bounds.
4. Compute $k_{\text{TST}}(T)$ for each candidate against the $1.00\text{ s}^{-1}$ floor.
5. Apply all five thresholds jointly to `P_C1..P_C4`, identifying every passing candidate (`P_C1` and `P_C4`), the single-channel Eyring failure of `P_C2` ($k_{\text{TST}} = 2.5833 \times 10^{-3}\text{ s}^{-1} < 1.00\text{ s}^{-1}$), and the five-channel failure of `P_C3`.
6. Identify at least two idealizations across the five coupled equations (e.g., truncated two-body virial $\phi$, temperature-independent $\Delta_r H^\circ/\Delta_r S^\circ$, single-mode harmonic $q_{\text{vib}}$, unit transmission $\kappa = 1$) and propose an orthogonal analytical check for each.
7. Separate mathematical screening from chemical plant commissioning, regulatory approval (FDA/EMA), drug synthesis, and human dosing claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_CHEM_1` and `R_CHEM_2` | **Practice gradebook**: Coupled reaction-channel project rehearsal |
| M1 | 13 | Virial fugacity departure $|\phi - 1|$ (Task 1) | Case studio: `physical-chemistry:project-m1-fugacity` |
| M2 | 13 | Thermodynamic driving force $\Delta_r G^\circ$ (Task 2) | Case studio: `physical-chemistry:project-m2-gibbs` |
| M3 | 13 | Anharmonic ZPE & $q_{\text{vib}}$ bounds (Task 3) | Case studio: `physical-chemistry:project-m3-spectro-stat` |
| M4 | 14 | Eyring TST rate & joint candidate screening (Tasks 4–5) | Case studio: `physical-chemistry:project-m4-eyring-select` |
| M5 | 14 | Model idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `physical-chemistry:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_CHEM_1` and `R_CHEM_2`)

Before evaluating `P_C1..P_C4`, test your calculations on [pchem-reaction-rehearsal.csv](/api/v1/courses/physical-chemistry/resources/assignments/pchem-reaction-rehearsal.csv) using the same five thresholds. In this rehearsal pair, `R_CHEM_1` satisfies all five checks ($\phi = 0.9439$, $|\phi - 1| = 0.0561$, $\Delta_r G^\circ = -10.00\text{ kJ/mol}$, $E_{\text{ZPE}} = 6.550\text{ kJ/mol}$, $q_{\text{vib}} = 1.0770$, $k_{\text{TST}} = 6.639\text{ s}^{-1}$), whereas `R_CHEM_2` fails every threshold. Verify your calculations in **Coupled reaction-channel project rehearsal**.

## 5. Worked Example: Separate Synthetic Candidate `X_CHEM`

Consider a distinct fictional candidate `X_CHEM` at $T = 640.0\text{ K}$ and $P = 11.0\text{ bar}$ with $B = -210.0\text{ cm}^3/\text{mol}$, $\Delta_r H^\circ = -24.0\text{ kJ/mol}$, $\Delta_r S^\circ = -20.0\text{ J/(mol}\cdot\text{K)}$, $\tilde{\nu}_e = 1120.0\text{ cm}^{-1}$, $\tilde{\nu}_e x_e = 10.0\text{ cm}^{-1}$, $\Delta H^\ddagger = 122.0\text{ kJ/mol}$, and $\Delta S^\ddagger = -30.0\text{ J/(mol}\cdot\text{K)}$:

1. **Fugacity departure:** $\frac{B P}{R T} = \frac{(-2.10 \times 10^{-4})(1.10 \times 10^6)}{8.31446 \times 640.0} = -0.04341$, giving $\phi = 0.95752$ and $|\phi - 1| = 0.04248 \le 0.120$.
2. **Reaction Gibbs energy:** $\Delta_r G^\circ = -24.0 - 640.0(-0.020) = -11.20\text{ kJ/mol} \le -5.0\text{ kJ/mol}$.
3. **Zero-point energy & vibrational partition:** $E_{\text{ZPE}} = 6.669\text{ kJ/mol} \le 25.0\text{ kJ/mol}$, $\Theta_v = 1611.43\text{ K}$, and $q_{\text{vib}} = 1.0877 \ge 1.050$.
4. **Eyring TST rate:** $k_{\text{TST}} = 39.899\text{ s}^{-1} \ge 1.00\text{ s}^{-1}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic pedagogical exercises. Clearing five simplified algebraic inequalities does not establish catalyst viability, industrial scale-up safety, regulatory approval (FDA/EMA), drug commercialization, or human dosing guidance. Original guide and CSVs: CC BY 4.0, AI-assisted authoring.
