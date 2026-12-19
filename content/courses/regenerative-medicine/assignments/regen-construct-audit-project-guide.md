# Multi-Scale Engineered Construct Viability, Vascularity & Mechanics Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Regenerative Medicine 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`regenerative-medicine:project-m1-transport` through `regenerative-medicine:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [regen-construct-rehearsal.csv](/api/v1/courses/regenerative-medicine/resources/assignments/regen-construct-rehearsal.csv) (`RC_ALPHA`, `RC_BETA`)
- Project candidate table: [regen-construct-candidates.csv](/api/v1/courses/regenerative-medicine/resources/assessment-specs/regen-construct-candidates.csv) (`PC_A`, `PC_B`, `PC_C`, `PC_D`)

## 1. Purpose and Governing Equations

Evaluating a synthetic engineered-tissue construct requires verifying five coupled physical constraints simultaneously: (1) diffusive oxygen penetration depth, (2) day-28 scaffold-plus-neotissue composite modulus, (3) angiogenic VEGF signaling length, (4) bioreactor lumen wall shear stress, and (5) morphogen-depot receptor occupancy. All candidates (`RC_ALPHA`, `RC_BETA`, `PC_A..PC_D`) are strictly fictional mathematical models evaluated at $310\text{ K}$:

1. **Planar oxygen penetration ceiling:**
   $$L_{\text{max}} = \sqrt{\frac{2 D_{O_2} (C_0 - C_{\text{crit}})}{Q}} \quad [\mu\text{m}].$$
2. **Day-28 net composite modulus ($t = 28.0\text{ d}$):**
   $$E_{\text{net}}(28) = E_{\text{scaf},0} e^{-k_{\text{deg}} t} + E_{\text{neo,max}} \left(1 - e^{-k_{\text{neo}} t}\right) \quad [\text{kPa}].$$
3. **VEGF reaction–diffusion decay length:**
   $$\lambda_{\text{VEGF}} = \sqrt{\frac{D_{\text{VEGF}}}{k_{\text{VEGF}}}} \quad [\mu\text{m}].$$
4. **Laminar cylindrical bioreactor wall shear stress** ($\mu$ in $\text{mPa}\cdot\text{s} = 10^{-3}\text{ Pa}\cdot\text{s}$, $Q_{\text{flow}}$ in $\text{mm}^3/\text{s}$, $R_{\text{ch}}$ in $\text{mm}$):
   $$\tau_w = \frac{4 \mu Q_{\text{flow}}}{\pi R_{\text{ch}}^3} \times 10^{-3} \quad [\text{Pa}].$$
5. **Steady morphogen receptor occupancy:**
   $$\theta = \frac{C_{\text{eff}}}{C_{\text{eff}} + K_d}.$$

## 2. Project Screening Thresholds and Tasks (`PC_A..PC_D`)

For the four fictional project candidates `PC_A`, `PC_B`, `PC_C`, and `PC_D` in `regen-construct-candidates.csv`, evaluate whether each satisfies all five synthetic screening thresholds:
- Oxygen ceiling: $L_{\text{max}} \ge 200.0\ \mu\text{m}$
- Day-28 net modulus: $E_{\text{net}}(28) \ge 40.0\text{ kPa}$
- VEGF decay length: $\lambda_{\text{VEGF}} \ge 150.0\ \mu\text{m}$
- Bioreactor wall shear window: $0.10\text{ Pa} \le \tau_w \le 1.20\text{ Pa}$
- Morphogen receptor occupancy: $\theta \ge 0.50$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $L_{\text{max}}$ for `PC_A..PC_D` and verify why `PC_B` fails oxygenation ($L_{\text{max}} = 161.81\ \mu\text{m} < 200.0\ \mu\text{m}$).
2. Compute $E_{\text{scaf}}(28)$, $E_{\text{neo}}(28)$, and $E_{\text{net}}(28)$ for all four candidates; identify why `PC_C` drops below $40.0\text{ kPa}$.
3. Compute $\lambda_{\text{VEGF}}$ and $\tau_w$ for all four candidates, checking laminar shear bounds.
4. Compute receptor occupancy $\theta$, apply all five thresholds jointly to `PC_A..PC_D`, name the passing candidates (`PC_A` and `PC_D`), and list every binding rejection reason for `PC_B` (fails only $L_{\text{max}}$) and `PC_C` (fails $E_{\text{net}}(28)$, $\tau_w$, and $\theta$).
5. Propose one physically grounded parameter change (e.g., reducing $Q$, slowing $k_{\text{deg}}$, enlarging $R_{\text{ch}}$) that could bring `PC_B` or `PC_C` back inside the synthetic window without claiming experimental validation.
6. Name at least two idealizing assumptions across the five equations (e.g., zero-order $O_2$ consumption, Voigt iso-strain load sharing, Newtonian steady Poiseuille flow, single-compartment equilibrium $K_d$) and state an orthogonal quantitative check for each.
7. Separate mathematical construct screening from biological engraftment, patient outcomes, human dosing, or regulatory claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `RC_ALPHA` and `RC_BETA` | **Practice gradebook**: Multi-scale construct audit project rehearsal |
| M1 | 13 | Oxygen penetration ceiling & hypoxia bounds (Task 1) | Case studio: `regenerative-medicine:project-m1-transport` |
| M2 | 13 | Degradation–neotissue modulus matching (Task 2) | Case studio: `regenerative-medicine:project-m2-mechanics` |
| M3 | 13 | VEGF decay length & bioreactor wall shear (Task 3) | Case studio: `regenerative-medicine:project-m3-vascular-shear` |
| M4 | 14 | Receptor occupancy & multi-criteria screening (Tasks 4–5) | Case studio: `regenerative-medicine:project-m4-screening` |
| M5 | 14 | Model assumptions, identifiability & R4 scope limits (Tasks 6–7) | Case studio: `regenerative-medicine:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`RC_ALPHA` and `RC_BETA`)

Before analyzing `PC_A..PC_D`, test your calculations on [regen-construct-rehearsal.csv](/api/v1/courses/regenerative-medicine/resources/assignments/regen-construct-rehearsal.csv) using stricter rehearsal thresholds: $L_{\text{max}} \ge 220.0\ \mu\text{m}$, $E_{\text{net}}(28) \ge 45.0\text{ kPa}$, $\lambda_{\text{VEGF}} \ge 160.0\ \mu\text{m}$, $0.10 \le \tau_w \le 1.20\text{ Pa}$, and $\theta \ge 0.55$. In this rehearsal pair, `RC_ALPHA` passes all five criteria ($L_{\text{max}} = 244.95\ \mu\text{m}$, $E_{\text{net}}(28) = 66.78\text{ kPa}$, $\lambda_{\text{VEGF}} = 200.00\ \mu\text{m}$, $\tau_w = 0.4156\text{ Pa}$, $\theta = 0.6000$), whereas `RC_BETA` fails every threshold. Check your exact rehearsal values using the scheduled **Multi-scale construct audit project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X`

Consider a distinct fictional construct `X` with $D_{O_2} = 1920\ \mu\text{m}^2/\text{s}$, $C_0 = 0.200\text{ mol/m}^3$, $C_{\text{crit}} = 0.020\text{ mol/m}^3$, $Q = 0.016\text{ mol}/(\text{m}^3\cdot\text{s})$, $E_{\text{scaf},0} = 70.0\text{ kPa}$, $k_{\text{deg}} = 0.050\text{ d}^{-1}$, $t = 28.0\text{ d}$, $E_{\text{neo,max}} = 50.0\text{ kPa}$, $k_{\text{neo}} = 0.050\text{ d}^{-1}$, $D_{\text{VEGF}} = 50.0\ \mu\text{m}^2/\text{s}$, $k_{\text{VEGF}} = 0.0020\text{ s}^{-1}$, $\mu = 0.85\text{ mPa}\cdot\text{s}$, $Q_{\text{flow}} = 5.00\text{ mm}^3/\text{s}$, $R_{\text{ch}} = 0.250\text{ mm}$, $C_{\text{eff}} = 12.0\text{ nM}$, and $K_d = 8.00\text{ nM}$:

1. **Oxygen ceiling:** $L_{\text{max}} = \sqrt{2 \times 1920 \times 0.180 / 0.016} = \sqrt{43200} = 207.85\ \mu\text{m}$.
2. **Day-28 modulus:** $E_{\text{scaf}}(28) = 70.0 e^{-1.40} = 17.262\text{ kPa}$ and $E_{\text{neo}}(28) = 50.0 (1 - e^{-1.40}) = 37.670\text{ kPa}$, giving $E_{\text{net}}(28) = 54.93\text{ kPa}$.
3. **VEGF decay length:** $\lambda_{\text{VEGF}} = \sqrt{50.0 / 0.0020} = 158.11\ \mu\text{m}$.
4. **Wall shear and occupancy:** $\tau_w = \frac{4 \times 0.85 \times 5.00 \times 10^{-3}}{\pi (0.250)^3} = 0.3463\text{ Pa}$, and $\theta = 12.0 / (12.0 + 8.00) = 0.6000$.

## 6. Limitations and Provenance

All construct parameters, thresholds, and equations are synthetic educational models. Satisfying five algebraic inequalities does not establish biological viability, implant safety, patient efficacy, or regulatory readiness, and this guide excludes human dosing, clinical translation, GMP manufacturing, and commercialization. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
