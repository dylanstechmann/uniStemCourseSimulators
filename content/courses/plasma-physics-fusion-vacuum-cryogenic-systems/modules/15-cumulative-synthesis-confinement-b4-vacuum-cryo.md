# Cumulative Synthesis: Confinement Q, Magnet Field B⁴ Scaling, Vacuum Throughput & Cryogenic Power Balance

## Learning aims

Analyzing MHD equilibrium, fusion reactivity, UHV outgassing, superconducting quench margins, and plant economics as isolated homework exercises obscures the ruthless nonlinear couplings that dominate real magnetic-confinement engineering! Raising toroidal magnetic field $B_0$ does not merely strengthen one magnet—it triggers a fourth-power $B_0^4$ explosion in compact fusion power density while simultaneously boosting $q_{95}$ and lowering $\beta_N$! Conversely, allowing minor wall outgassing or divertor sputtering to elevate $Z_{\mathrm{eff}}$ from $1.50$ to $2.20$ triggers a triple chain reaction: quadratic $(f_{\mathrm{DT}})^2$ fuel dilution slashes alpha heating, linear $Z_{\mathrm{eff}}$ escalation inflates bremsstrahlung radiation, and surging auxiliary heating power $P_{\mathrm{aux}}$ blows up recirculating power fraction $f_{\mathrm{recirc}}$ from $28.8\%$ to $73.5\%$—collapsing net plant electricity by over $70\%$! And dropping superconducting magnet operating temperature from $20\ \mathrm{K}$ $\mathrm{REBCO}$ to $4.2\ \mathrm{K}$ liquid-helium LTS with degraded cryostat MLI multiplies Carnot wall-plug load more than $7\times$, pushing an otherwise healthy fusion core over the recirculating-power cliff! This cumulative synthesis module derives the **$B_0^4$ high-field scaling law**, quantifies exact coupled multi-link screen flips around Week 13 rehearsal design `R_TOK_1`, calculates the exact confinement restoration floor $\tau_{E,\min}$ under impurity contamination, and marks clearly what steady 0D algebraic synthesis verifies versus what demands 3D nonlinear simulation and licensed engineering review.

## Coupled multi-subsystem feedback architecture

Trace how three system-level design levers cascade nonlinearly across all five links (`mhd_stability`, `fusion_divertor`, `vacuum`, `magnet_cryo`, `plant_econ`) of the compact tokamak–UHV–cryo chain:

1. **High-field $B_0^4$ compact-fusion leverage:**
   Substitute kinetic pressure $p = \beta_t B_0^2 / (2\mu_0)$ (from Module 5) into volumetric D–T fusion power density $p_{\mathrm{fus}} = \frac{1}{4}(f_{\mathrm{DT}} n_e)^2 \langle\sigma v\rangle E_{\mathrm{DT}}$ using $n_e = p / (2 k_B T)$:

$$
p_{\mathrm{fus}} = \frac{f_{\mathrm{DT}}^2\,E_{\mathrm{DT}}}{64\,\mu_0^2\,k_B^2}\left(\frac{\langle\sigma v\rangle}{T^2}\right)\,\beta_t^2\,B_0^4 \quad \implies \quad \frac{P_{\mathrm{fus}}}{V_p} \propto \beta_t^2\,B_0^4.
$$

   At fixed normalized beta $\beta_t$ and optimal burn temperature ($T \approx 14\ \mathrm{keV}$), raising on-axis toroidal field $B_0$ by just **$+20\%$** (say $7.50 \to 9.00\ \mathrm{T}$) multiplies fusion power density by $(1.20)^4 = 2.074\times$—**more than doubling** power output inside the exact same vacuum vessel volume! That $B_0^4$ leverage explains why $20\ \mathrm{K}$ $\mathrm{REBCO}$ HTS coils enabling $9$–$12\ \mathrm{T}$ compact devices (`P_TOK_2`) outperform low-field $6.4\ \mathrm{T}$ attempts (`P_TOK_1`, `R_TOK_2`) that must violate $q_{95}$ and $\beta_N$ stability just to chase equal fusion power!

2. **Vacuum–divertor–core impurity chain reaction ($P_{\mathrm{base}} \uparrow \implies Z_{\mathrm{eff}} \uparrow \implies Q_{\mathrm{fus}} \downarrow\downarrow \implies f_{\mathrm{recirc}} \uparrow\uparrow$):**
   Notice how Link 3 (`vacuum`) feeds directly into Link 2 (`fusion_divertor`) and Link 5 (`plant_econ`)! As exposed by candidate `P_TOK_3` (unbaked high-outgassing walls and narrow $4.0\ \mathrm{m^3/s}$ ducts driving $P_{\mathrm{base}} = 44.7\ \mu\mathrm{Pa}$), dirty vacuum conditioning and sputtering dump low-$Z$ impurities into the core, elevating $Z_{\mathrm{eff}}$. Because required auxiliary heating is a delicate *difference* $P_{\mathrm{aux}} = P_{\mathrm{trans}} + P_{\mathrm{Br}} - P_\alpha$, shrinking $P_\alpha \propto (6 - Z_{\mathrm{eff}})^2$ while boosting $P_{\mathrm{Br}} \propto Z_{\mathrm{eff}}$ attacks $P_{\mathrm{aux}}$ from *both sides simultaneously*, slashing $Q_{\mathrm{fus}} = P_{\mathrm{fus}} / P_{\mathrm{aux}}$ far faster than $P_{\mathrm{fus}}$ alone! And because auxiliary heating enters plant recirculating load divided by wall-plug efficiency $\eta_{\mathrm{aux}} = 0.50$ ($P_{\mathrm{aux}} / 0.50 = 2 P_{\mathrm{aux}}$!), every megawatt of lost alpha heating costs **$2\ \mathrm{MW}$ of net grid electricity**!

3. **Cryostat MLI degradation and $4.2\ \mathrm{K}$ Carnot power cliff ($T_{\mathrm{op}} \downarrow, q_{\mathrm{MLI}} \uparrow \implies P_{\mathrm{cryo}} \uparrow\uparrow \implies f_{\mathrm{recirc}} \uparrow$):**
   Even when the plasma core burns cleanly at $Q_{\mathrm{fus}} = 18.84$ (`R_TOK_1` and `P_TOK_4`), degrading cryostat vacuum (raising $q_{\mathrm{MLI}}$ from $2.0$ to $20.0\ \mathrm{W/m^2}$) on a $4.2\ \mathrm{K}$ LTS magnet ($\eta_{\mathrm{cryo}} = 0.20$) inflates Carnot cryoplant load from $3.14\ \mathrm{MW}$ to $22.89\ \mathrm{MW}$—flipping BOTH `magnet_cryo` ($> 12.0\ \mathrm{MW}$) AND `plant_econ` ($f_{\mathrm{recirc}} = 35.45\% > 30.0\%$) from PASS to FAIL!

## Derivation: exact upset screen-flip equations and confinement restoration floor

Starting from nominal rehearsal design `R_TOK_1` ($V_p = 141.87\ \mathrm{m^3}$, $W_{\mathrm{th}} = 171.84\ \mathrm{MJ}$, $\tau_E = 1.18\ \mathrm{s}$, $Z_{\mathrm{eff}} = 1.50$, $P_{\mathrm{fus}} = 629.95\ \mathrm{MW}$, $P_\alpha = 125.99\ \mathrm{MW}$, $P_{\mathrm{Br}} = 13.80\ \mathrm{MW}$, $P_{\mathrm{trans}} = 145.63\ \mathrm{MW}$, $P_{\mathrm{aux}} = 33.44\ \mathrm{MW}$, $Q_{\mathrm{fus}} = 18.84$, $P_{\mathrm{cryo}} = 3.136\ \mathrm{MW}$, $f_{\mathrm{recirc}} = 28.76\%$, $P_{\mathrm{net}} = 210.57\ \mathrm{MW}$, $\mathrm{SLEC} = 74.54\ \mathrm{CU/(MW\cdot h)}$):

### 1. Minimum energy confinement time $\tau_{E,\min}$ to restore $Q_{\mathrm{fus}} \ge Q_{\mathrm{target}}$ under impurity upset

Suppose an impurity influx raises $Z_{\mathrm{eff}}$ to $Z_{\mathrm{eff}}'$, updating $f_{\mathrm{DT}}' = (6 - Z_{\mathrm{eff}}')/5$, $P_{\mathrm{fus}}' = P_{\mathrm{fus},0}(f_{\mathrm{DT}}' / f_{\mathrm{DT},0})^2$, $P_\alpha' = 0.20 P_{\mathrm{fus}}'$, and $P_{\mathrm{Br}}' = P_{\mathrm{Br},0}(Z_{\mathrm{eff}}' / Z_{\mathrm{eff},0})$. Holding $Q_{\mathrm{fus}}' \ge Q_{\mathrm{target}}$ caps allowable auxiliary power at $P_{\mathrm{aux,max}} = P_{\mathrm{fus}}' / Q_{\mathrm{target}}$, which in turn caps allowable transport loss at $P_{\mathrm{trans,max}} = P_{\mathrm{aux,max}} + P_\alpha' - P_{\mathrm{Br}}'$. Solving $W_{\mathrm{th}} / \tau_{E,\min} = P_{\mathrm{trans,max}}$ yields the exact **confinement restoration floor**:

$$
\tau_{E,\min} = \frac{W_{\mathrm{th}}}{P_{\mathrm{fus}}'\left(\frac{1}{Q_{\mathrm{target}}} + 0.20\right) - P_{\mathrm{Br}}'}.
$$

Notice how $Q_{\mathrm{target}}$ interacts directly with the alpha fraction $0.20$: as $P_{\mathrm{fus}}'$ shrinks and $P_{\mathrm{Br}}'$ grows, the denominator contracts sharply, demanding disproportionately large (and often physically unachievable!) improvements in $\tau_E$ to compensate for poor vacuum wall cleanliness!

### 2. Recirculating power fraction sensitivity to fusion gain $Q_{\mathrm{fus}}$

Expressing gross electric output approximately as $P_{\mathrm{gross}} \approx \eta_{\mathrm{th}}(0.80 M_{\mathrm{blk}} + 0.20 + Q_{\mathrm{fus}}^{-1}) P_{\mathrm{fus}} \approx \eta_{\mathrm{th}} M_{\mathrm{eff}} P_{\mathrm{fus}}$ (with $M_{\mathrm{eff}} \approx 1.12$) highlights the steep hyperbolic **low-$Q$ recirculating power cliff**:

$$
f_{\mathrm{recirc}} = \frac{P_{\mathrm{aux}}/\eta_{\mathrm{aux}} + P_{\mathrm{cryo}} + P_{\mathrm{BOP}}}{P_{\mathrm{gross}}} \approx \frac{1}{\eta_{\mathrm{th}}\,\eta_{\mathrm{aux}}\,M_{\mathrm{eff}}\,Q_{\mathrm{fus}}} + \frac{P_{\mathrm{cryo}} + P_{\mathrm{BOP}}}{P_{\mathrm{gross}}}.
$$

With $\eta_{\mathrm{th}} = 0.40$, $\eta_{\mathrm{aux}} = 0.50$, and $M_{\mathrm{eff}} = 1.12$, the auxiliary heating term alone equals $4.46 / Q_{\mathrm{fus}}$—consuming **$44.6\%$ of gross power at $Q = 10$** unless $Q$ climbs toward $18$–$30$, and swallowing over **$80\%$ of gross electricity if $Q$ slips near $5$**!

## Fully worked example

Quantify $B_0^4$ scaling and both coupled multi-link upsets directly on rehearsal unit **R_TOK_1**.

1. **Magnetic field $B_0^4$ fusion power density leverage ($7.50\ \mathrm{T} \to 9.00\ \mathrm{T}$ at fixed $\beta_t$ and $T = 14\ \mathrm{keV}$):**

$$
\frac{p_{\mathrm{fus}}(9.00\ \mathrm{T})}{p_{\mathrm{fus}}(7.50\ \mathrm{T})} = \left(\frac{9.00}{7.50}\right)^4 = (1.200)^4 = 2.0736 \approx 2.074.
$$

   A modest $+20\%$ toroidal field upgrade more than doubles compact fusion power density!

2. **Impurity influx upset on `R_TOK_1` ($Z_{\mathrm{eff}}: 1.50 \to 2.20$, all other inputs unchanged):**
   - Fuel fraction drops from $0.900$ to $f_{\mathrm{DT}}' = (6.0 - 2.20)/5.0 = 0.760$, giving $(0.760/0.900)^2 = 0.7131$:

$$
P_{\mathrm{fus}}' = 629.95 \times 0.71309 = 449.21\ \mathrm{MW}, \qquad P_\alpha' = 89.84\ \mathrm{MW}, \qquad P_{\mathrm{Br}}' = 13.802 \times \frac{2.20}{1.50} = 20.24\ \mathrm{MW}.
$$

   - Required auxiliary heating surges $+127\%$ from $33.44\ \mathrm{MW}$ to $P_{\mathrm{aux}}' = 145.63 + 20.24 - 89.84 = 76.03\ \mathrm{MW}$, collapsing plasma gain:

$$
Q_{\mathrm{fus}}' = \frac{449.21}{76.03} = 5.908 < 10.0\ (\textbf{fusion\_divertor FAIL!}).
$$

   *(An intermediate impurity rise to $Z_{\mathrm{eff}} = 2.00$ gives $f_{\mathrm{DT}} = 0.800$, $P_{\mathrm{fus}} = 497.74\ \mathrm{MW}$, $P_{\mathrm{Br}} = 18.40\ \mathrm{MW}$, $P_{\mathrm{aux}} = 64.49\ \mathrm{MW}$, and $Q_{\mathrm{fus}} = 7.719 < 10.0$.)*
   - Plant power balance cascades violently: $P_{\mathrm{th}}' = 1.15(0.80 \times 449.21) + 89.84 + 76.03 = 579.14\ \mathrm{MW}$, $P_{\mathrm{gross}}' = 231.66\ \mathrm{MW}$, while recirculating load explodes to $P_{\mathrm{recirc}}' = 76.03/0.50 + 3.136 + 15.0 = 170.20\ \mathrm{MW}$:

$$
f_{\mathrm{recirc}}' = 100\,\frac{170.20}{231.66} = 73.47\% > 30.0\%, \qquad P_{\mathrm{net}}' = 61.46\ \mathrm{MW} < 150.0, \qquad \mathrm{SLEC}' = 255.4\ \mathrm{CU/(MW\cdot h)} > 90.0\ (\textbf{plant\_econ FAIL!}).
$$

   - Minimum confinement time required to restore $Q_{\mathrm{fus}} = 10.0$ while stuck at $Z_{\mathrm{eff}} = 2.20$:

$$
\tau_{E,\min} = \frac{171.84}{449.21(0.10 + 0.20) - 20.24} = \frac{171.84}{134.76 - 20.24} = \frac{171.84}{114.52} = 1.501\ \mathrm{s}\ (+27.2\%\text{ above }1.18\ \mathrm{s}!).
$$

   Keeping the UHV vessel clean and divertor detached is far easier than demanding a $+27\%$ leap in core turbulence suppression!

3. **Cryogenic $4.2\ \mathrm{K}$ + MLI degradation upset on `R_TOK_1` ($T_{\mathrm{op}} = 4.2\ \mathrm{K}$, $\eta_{\mathrm{cryo}} = 0.20$, $q_{\mathrm{MLI}}: 2.0 \to 20.0\ \mathrm{W/m^2}$):**
   - Cold load jumps from $56{,}000\ \mathrm{W}$ to $\dot{Q}_{\mathrm{cold}}' = (20.0)(500) + 55{,}000 = 65{,}000\ \mathrm{W}$.
   - Cryoplant wall-plug power spikes $7.3\times$ to $P_{\mathrm{cryo}}' = \frac{65{,}000}{0.20}\frac{295.8}{4.2} \times 10^{-6} = 22.89\ \mathrm{MW} > 12.0\ \mathrm{MW}$ (`magnet_cryo` FAIL!).
   - Plant recirculating power climbs from $85.02$ to $104.77\ \mathrm{MW}$, pushing $f_{\mathrm{recirc}}' = 100(104.77 / 295.59) = 35.45\% > 30.0\%$ (`plant_econ` FAIL!) and lowering $P_{\mathrm{net}}$ to $190.8\ \mathrm{MW}$ ($\mathrm{SLEC} = 82.26\ \mathrm{CU/(MW\cdot h)}$).

## Regimes, assumptions, and non-operational scope boundaries

This steady-state 0D algebraic synthesis confirms global conservation closure, $B_0^4$ design leverage, and static screen-flip sensitivities across all five subsystems—nothing more. It does **not** resolve 3D gyrokinetic turbulence transport scaling ($\tau_E$ dependence on $I_p, B_0, P_{\mathrm{loss}}$), transient thermal burn instabilities, disruption halo-current electromechanical forces, 3D neutronics tritium breeding and shielding, or dynamic quench propagation. Every coupled synthesis scenario in this personal hobby and learning open-source STEM module is strictly unclassified `synthetic-original` AI-assisted educational analysis (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no nuclear or NRC reactor licensing, tritium-handling clearance, ASME pressure/vacuum-vessel stamping, high-voltage/cryogen-ODH operational safety approval, PE stamp, university academic credit, or HR credentialing**.
