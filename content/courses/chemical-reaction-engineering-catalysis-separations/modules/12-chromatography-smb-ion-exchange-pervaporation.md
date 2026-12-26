# Preparative & Simulated Moving-Bed (SMB) Chromatography, Ion-Exchange & Pervaporation Solvent Recovery

## Learning aims

When mixtures consist of closely boiling benign isomers, thermally fragile bio-derived molecules, trace ionic salts, or azeotropic aqueous–organic solvents (such as ethanol–water at $95.6\ \mathrm{wt\%}$ ethanol), conventional tray distillation either fails thermodynamically at the azeotropic pinch or demands excessive reflux energy and thermal degradation. Advanced rate- and affinity-governed separations overcome those limits by exploiting differential solid–fluid partitioning, continuous countercurrent chromatographic switching, stoichiometric ion exchange, or selective dense-membrane sorption–diffusion. This module derives linear chromatographic retention, **van Deemter** plate-height optimization ($\mathrm{HETP}_{\min}$), and **resolution ($R_s$)**; establishes **Simulated Moving-Bed (SMB) Triangle Theory** complete-separation bounds ($m_1$–$m_4$); summarizes binary ion-exchange selectivity; and quantifies **pervaporation membrane** benign ethanol–water dehydration separation factor ($\beta_{\mathrm{PV}}$) and Pervaporation Separation Index ($\mathrm{PSI}$).

## Affinity separations: chromatography, SMB, ion exchange, and pervaporation

Four complementary advanced separation platforms serve high-selectivity chemical and solvent-recovery workflows:

1. **Preparative elution chromatography:** A pulse of binary mixture ($A, B$) is swept by mobile phase through a packed stationary-phase column (voidage $\varepsilon$, length $L$, interstitial velocity $u$). Species $i$ with linear Henry partition constant $H_i = q_i / C_i$ spends a fraction of time bound to stationary sites, increasing its retention factor $k_i'$ and elution time $t_{R,i}$ relative to unretained hold-up time $t_0 = L / u$:
   $$
   k_i' = \frac{1 - \varepsilon}{\varepsilon}\,H_i, \qquad t_{R,i} = t_0\,(1 + k_i'), \qquad \alpha = \frac{k_2'}{k_1'} = \frac{H_2}{H_1} > 1.
   $$
2. **Simulated Moving-Bed (SMB) chromatography:** Batch elution chromatography wastes mobile phase and leaves most of the column idle between pulses. SMB connects $4$–$12$ identical columns in a closed ring and periodically shifts inlet (feed, desorbent) and outlet (extract, raffinate) rotary valves in the direction of fluid flow every switching interval $t_{\mathrm{sw}}$, simulating true continuous countercurrent solid motion ($Q_s = V_{\mathrm{col}}(1-\varepsilon)/t_{\mathrm{sw}}$) without mechanically grinding adsorbent particles!
3. **Binary ion-exchange separation:** Charged polymeric resins exchange counterions stoichiometrically ($A^+ + \overline{B^+} \rightleftharpoons \overline{A^+} + B^+$) governed by selectivity coefficient $K_{A/B} = \frac{y_A (1 - x_A)}{x_A (1 - y_A)}$ (linking solid equivalent fraction $y_A$ and solution fraction $x_A$), enabling selective trace capture and acid/salt regeneration without solvent vaporization.
4. **Pervaporation membrane dehydration:** A hot liquid solvent–water feed contacts a dense hydrophilic polymeric or zeolite membrane while vacuum (or inert sweep gas) is maintained on the permeate side. Because separation relies on **selective sorption and solid-state diffusion** rather than vapor–liquid equilibrium, pervaporation cleanly breaks the ethanol–water azeotrope without toxic benzene or cyclohexane entrainers!

## Derivation: van Deemter optimum, chromatographic resolution, SMB Triangle Theory, and pervaporation metrics

### 1. van Deemter plate height and optimal interstitial velocity

Band broadening inside a chromatographic column arises from three independent physical dispersion contributions summarized by the **van Deemter equation** for Height Equivalent to a Theoretical Plate ($\mathrm{HETP} = L / N_p$):

$$
\mathrm{HETP}(u) = A + \frac{B}{u} + C\,u,
$$

where $A$ captures velocity-independent eddy dispersion (multi-path channeling around particles), $B/u$ captures longitudinal molecular diffusion (worse at slow flow), and $C u$ captures finite solid–fluid mass-transfer resistance (worse at fast flow). Setting $d(\mathrm{HETP})/du = -B/u^2 + C = 0$ locates the **exact optimal interstitial velocity $u_{\mathrm{opt}}$** and **minimum plate height $\mathrm{HETP}_{\min}$**:

$$
u_{\mathrm{opt}} = \sqrt{\frac{B}{C}}, \qquad \mathrm{HETP}_{\min} = A + 2\sqrt{B\,C}.
$$

Operating at $u_{\mathrm{opt}}$ maximizes theoretical plate count $N_p = L / \mathrm{HETP}_{\min}$. Defining Gaussian chromatographic **resolution** $R_s = 2(t_{R,2} - t_{R,1})/(w_1 + w_2)$ for closely eluting peaks of selectivity $\alpha = k_2'/k_1'$ and mean plate count $N_p$ produces the fundamental **Purnell resolution equation**:

$$
R_s = \frac{\sqrt{N_p}}{4}\,\left(\frac{\alpha - 1}{\alpha}\right)\,\left(\frac{k_2'}{1 + k_2'}\right).
$$

Baseline peak separation requires $R_s \ge 1.50$. Notice the brutal quadratic scaling in column length: because $R_s \propto \sqrt{N_p} \propto \sqrt{L}$, doubling resolution by lengthening the column requires $4\times$ the column length and $4\times$ the pressure drop—whereas improving stationary-phase selectivity $\alpha$ from $1.10$ to $1.25$ raises $(\alpha - 1)/\alpha$ by $2.2\times$ instantly!

### 2. Simulated Moving-Bed (SMB) Triangle Theory bounds

Divide the continuous SMB ring into four zones separated by the four external ports: **Zone 1** (between desorbent inlet and extract outlet, desorbing strongly retained $B$), **Zone 2** (between extract and feed, desorbing weakly retained $A$), **Zone 3** (between feed and raffinate, adsorbing strongly retained $B$), and **Zone 4** (between raffinate and desorbent, adsorbing $A$ to recycle clean desorbent). Define each zone's dimensionless liquid-to-solid net flow-rate ratio:

$$
m_j = \frac{Q_j^{\mathrm{net}}}{Q_s} = \frac{Q_j\,t_{\mathrm{sw}} - V_{\mathrm{col}}\,\varepsilon}{V_{\mathrm{col}}\,(1 - \varepsilon)} \qquad (j = 1, 2, 3, 4).
$$

For complete binary separation of linear non-interacting species with Henry constants $H_A < H_B$, net convective transport must carry $B$ backward with the solid in Zone 3 ($m_3 < H_B$) yet forward with the liquid in Zone 1 ($m_1 > H_B$), while carrying $A$ forward in Zone 2 ($m_2 > H_A$) yet backward in Zone 4 ($m_4 < H_A$). Together these four inequalities define the **SMB Triangle Theory complete-separation window**:

$$
m_1 > H_B, \qquad H_A < m_2 < m_3 < H_B, \qquad m_4 < H_A.
$$

In the $(m_2, m_3)$ plane, the feasible region forms a right triangle bounded by $m_2 = H_A$, $m_3 = H_B$, and the diagonal $m_3 = m_2$. Net feed throughput is strictly proportional to distance above the diagonal:

$$
Q_{\mathrm{feed}} = Q_3 - Q_2 = Q_s\,(m_3 - m_2), \qquad Q_{\mathrm{feed},\max} = Q_s\,(H_B - H_A)\ (\text{vertex }m_2 \to H_A,\ m_3 \to H_B).
$$

Operating right at the triangle vertex maximizes productivity yet leaves zero safety margin against slight pump drift or isotherm nonlinearity—so engineers inset $(m_2, m_3)$ cleanly inside the triangle!

### 3. Pervaporation separation factor and PSI

In dense-membrane pervaporation dehydration of a benign ethanol–water mixture (feed water mass fraction $x_w$, permeate water mass fraction $y_w$, total transmembrane mass flux $J_{\mathrm{tot}}$ in $\mathrm{kg/(m^2\cdot h)}$), the **pervaporation separation factor** $\beta_{\mathrm{PV}}$ compares permeate water-to-solvent ratio against feed water-to-solvent ratio, and the **Pervaporation Separation Index ($\mathrm{PSI}$)** multiplies flux and enrichment together to compare rival membranes:

$$
\beta_{\mathrm{PV}} = \frac{y_w / (1 - y_w)}{x_w / (1 - x_w)}, \qquad \mathrm{PSI} = J_{\mathrm{tot}}\,(\beta_{\mathrm{PV}} - 1).
$$

Because permeate flux $J_i = P_i'(p_{i,f} - p_{i,p})$ draws its phase-change latent heat directly from the circulating liquid feed, adiabatic pervaporation cools the liquid stream along the module, requiring interstage reheating to maintain vapor-pressure driving force!

## Fully worked example

Evaluate synthetic chromatographic, SMB, and pervaporation solvent-recovery modules for benign chemical purification.

1. **van Deemter optimal velocity and minimum plate height:**
   A preparative packed column has van Deemter parameters $A = 0.200\ \mathrm{mm}$, $B = 0.0900\ \mathrm{mm^2/s}$, and $C = 0.0400\ \mathrm{s}$.
   - Optimal interstitial velocity and minimum plate height:
     $$
     u_{\mathrm{opt}} = \sqrt{\frac{0.0900}{0.0400}} = \sqrt{2.250} = 1.500\ \mathrm{mm/s},
     $$
     $$
     \mathrm{HETP}_{\min} = 0.200 + 2\sqrt{0.0900 \times 0.0400} = 0.200 + 2(0.0600) = 0.320\ \mathrm{mm}.
     $$
   - On a second high-efficiency stationary phase ($A = 0.150\ \mathrm{mm}$, $B = 0.160\ \mathrm{mm^2/s}$, $C = 0.0400\ \mathrm{s}$), $u_{\mathrm{opt}} = 2.00\ \mathrm{mm/s}$ and $\mathrm{HETP}_{\min} = 0.150 + 2(0.0800) = 0.310\ \mathrm{mm}$.

2. **Purnell chromatographic resolution ($R_s$):**
   For $N_p = 1600$ theoretical plates ($\sqrt{N_p} = 40.0$), binary selectivity $\alpha = 1.25$, and second-peak retention factor $k_2' = 3.00$:
   $$
   R_s = \frac{40.0}{4}\left(\frac{1.25 - 1}{1.25}\right)\left(\frac{3.00}{1 + 3.00}\right) = 10.0 \times 0.200 \times 0.750 = 1.500,
   $$
   achieving exact baseline resolution ($R_s = 1.50$).

3. **SMB Triangle Theory feed throughput:**
   A benign binary separation has linear Henry constants $H_A = 1.20$ and $H_B = 2.80$ with simulated solid flow rate $Q_s = 0.500\ \mathrm{L/min}$. Operating safely inside the Triangle Theory complete-separation window at $m_1 = 3.20 > 2.80$, $m_2 = 1.50 > 1.20$, $m_3 = 2.40 < 2.80$, and $m_4 = 0.90 < 1.20$ delivers net continuous feed throughput:
   $$
   Q_{\mathrm{feed}} = Q_s\,(m_3 - m_2) = 0.500 \times (2.40 - 1.50) = 0.450\ \mathrm{L/min}
   $$
   (which is $56.3\%$ of the zero-margin theoretical vertex maximum $Q_s(H_B - H_A) = 0.800\ \mathrm{L/min}$).

4. **Pervaporation ethanol–water dehydration separation factor and $\mathrm{PSI}$:**
   A hydrophilic dehydration membrane treats an aqueous ethanol feed containing $x_w = 0.100$ water ($90.0\ \mathrm{wt\%}$ ethanol) and produces permeate containing $y_w = 0.960$ water at total flux $J_{\mathrm{tot}} = 1.50\ \mathrm{kg/(m^2\cdot h)}$:
   $$
   \beta_{\mathrm{PV}} = \frac{0.960 / 0.040}{0.100 / 0.900} = \frac{24.00}{0.11111} = 216.0,
   $$
   $$
   \mathrm{PSI} = 1.50 \times (216.0 - 1) = 1.50 \times 215.0 = 322.5\ \mathrm{kg/(m^2\cdot h)}.
   $$

## Regimes, assumptions, and non-operational scope boundaries

Linear van Deemter and Triangle Theory equations assume dilute non-interfering isotherms ($q_i = H_i C_i$). In overloaded preparative SMB production, competitive Langmuir nonlinearity bends the straight Triangle Theory boundaries into a curved, narrower separation region shifted toward lower $(m_2, m_3)$ values—requiring nonlinear shock-wave modeling (Mazzotti–Storti–Morbidelli theory) to prevent extract/raffinate cross-contamination. Similarly, pervaporation flux and selectivity depend exponentially on feed temperature and decline rapidly if downstream vacuum condensation pressure rises toward the feed partial vapor pressure ($p_{i,p} \to p_{i,f}$), making vacuum-condenser utility cost an integral part of solvent-recovery lifecycle economics (Module 14). All separation parameters in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational constructions (`unreviewed`, `formative-only`) conferring **no pharmaceutical purification GMP validation, hazardous solvent processing procedure, pressure-vessel approval, PE stamp, academic credit, or HR credentialing**.
