# Per-Unit Normalization and Power Transformers

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. The Per-Unit System and Base Change Law

Multi-voltage power networks link generators, step-up transformers, medium-voltage feeders, and low-voltage utilization buses. Carrying explicit transformer turns ratios $a = N_1/N_2$ across every bus quickly clutters network equations. Per-unit ($\text{pu}$) normalization divides each electrical variable by a chosen local base value so ideal transformers disappear from single-line equivalent circuits and phase-versus-line factors ($\sqrt{3}$) vanish from three-phase algebra.

In a three-phase system, two independent base quantities are stipulated across the network: a global three-phase apparent power base $S_{b,3\phi}$ (commonly $10\text{ MVA}$ or $100\text{ MVA}$) and a nominal line-to-line voltage base $V_{b,\text{LL}}$ in each voltage zone, linked across ideal transformers by their turns ratio. Derived current and impedance bases follow automatically:

$$I_b = \frac{S_{b,3\phi}}{\sqrt{3}\, V_{b,\text{LL}}}, \qquad Z_b = \frac{V_{b,\text{LL}}^2}{S_{b,3\phi}} = \frac{V_{b,\phi}^2}{S_{b,1\phi}}.$$

Notice that $Z_b$ is identical whether formed from line-to-line voltage with three-phase power or line-to-neutral voltage with per-phase power. Equipment nameplates report per-unit series impedance $Z_{\text{pu,old}}$ on their own rating $(S_{b,\text{old}}, V_{b,\text{old}})$. Converting to a common system base $(S_{b,\text{new}}, V_{b,\text{new}})$ requires multiplying by the ratio of old-to-new base impedances:

$$Z_{\text{pu,new}} = Z_{\text{pu,old}} \left(\frac{S_{b,\text{new}}}{S_{b,\text{old}}}\right) \left(\frac{V_{b,\text{old}}}{V_{b,\text{new}}}\right)^2.$$

Forgetting the squared voltage ratio when nameplate rated voltage differs slightly from the chosen bus voltage base (e.g., $13.8\text{ kV}$ transformer on a $13.2\text{ kV}$ bus) is a classic modeling error that skews fault-current and voltage-drop estimates.

## 2. Transformer Equivalent Circuit and Voltage Regulation

An idealized two-winding power transformer with finite core permeability, core losses, winding resistance, and leakage flux is modeled on one side by a series impedance $Z_{\text{eq}} = R_{\text{eq}} + j X_{\text{eq}}$ plus a shunt magnetizing branch $G_c - j B_m$ representing no-load core hysteresis/eddy losses ($P_{\text{core}}$) and magnetizing current. In steady-state power flow, magnetizing current is typically $0.5\text{–}2\%$ of rated current, so series voltage drop is governed by $R_{\text{eq}}$ and leakage reactance $X_{\text{eq}}$.

Referring secondary quantities to the primary (or working directly in per-unit), the phasor drop across $Z_{\text{eq}}$ under load current $\tilde{I}_L$ at phase angle $\theta$ (positive for lagging) yields the secondary terminal voltage $V_2$ relative to no-load voltage $V_{2,\text{nl}} = V_1 / a$. Voltage regulation quantifies fractional droop from no-load to full-load:

$$\text{VR} = \frac{V_{2,\text{nl}} - V_2}{V_2} \approx I_{\text{pu}} (R_{\text{pu}} \cos\theta + X_{\text{pu}} \sin\theta),$$

where the linearized first-order approximation holds when $|Z_{\text{pu}}| \ll 1$. Notice that inductive lagging loads ($\sin\theta > 0$) cause positive voltage regulation (terminal voltage sags under load), whereas sufficiently leading capacitive loads ($X_{\text{pu}} \sin\theta < -R_{\text{pu}} \cos\theta$) produce negative regulation, raising secondary voltage above no-load.

## 3. Core Losses, Copper Losses, and Maximum-Efficiency Loading

Transformer losses split into two distinct regimes:
1. **No-load core loss ($P_{\text{core}}$):** Hysteresis and eddy-current losses driven by magnetic flux density, which depends on terminal voltage and frequency ($\approx V^2 G_c$) and remains nearly constant regardless of load current.
2. **Load copper loss ($P_{\text{Cu}}$):** Ohmic $I^2 R_{\text{eq}}$ heating in primary and secondary windings, scaling quadratically with per-unit loading fraction $x = S_{\text{load}} / S_{\text{rated}}$: $P_{\text{Cu}}(x) = x^2 P_{\text{Cu,fl}}$, where $P_{\text{Cu,fl}}$ is full-load copper loss.

Efficiency at loading fraction $x$ and power factor $\cos\theta$ is therefore:

$$\eta(x) = \frac{x S_{\text{rated}} \cos\theta}{x S_{\text{rated}} \cos\theta + P_{\text{core}} + x^2 P_{\text{Cu,fl}}}.$$

Differentiating $\eta(x)$ with respect to $x$ at constant $\cos\theta$ and setting $d\eta/dx = 0$ shows that maximum efficiency occurs precisely where fixed core loss equals variable copper loss:

$$P_{\text{core}} = x_{\text{opt}}^2 P_{\text{Cu,fl}} \implies x_{\text{opt}} = \sqrt{\frac{P_{\text{core}}}{P_{\text{Cu,fl}}}}.$$

Distribution transformers operating continuously near $35\text{–}60\%$ average load are typically designed with $P_{\text{core}} / P_{\text{Cu,fl}} \approx 0.15\text{–}0.35$ so peak efficiency aligns with everyday facility loading rather than rated peak demand.

## 4. Worked Example: Base Conversion and Efficiency on `SynthXfmr-2`

Consider a synthetic three-phase transformer `SynthXfmr-2` rated $2.50\text{ MVA}$, $13.8\text{ kV} / 480\text{ V}$, with nameplate leakage reactance $X_{\text{old}} = 0.060\text{ pu}$, $R_{\text{old}} = 0.012\text{ pu}$, $P_{\text{core}} = 4.50\text{ kW}$, and $P_{\text{Cu,fl}} = 22.50\text{ kW}$.

1. **System base conversion to $S_{b,\text{new}} = 10.0\text{ MVA}$, $V_{b,\text{new}} = 13.2\text{ kV}$:**
   $$X_{\text{pu,new}} = 0.060 \left(\frac{10.0}{2.50}\right)\left(\frac{13.8}{13.2}\right)^2 = 0.060 \times 4.00 \times 1.0930 = 0.2623\text{ pu}.$$
2. **Voltage regulation at rated load ($I_{\text{pu}} = 1.00$), $\text{pf} = 0.850$ lagging ($\sin\theta = 0.5268$):**
   $$\text{VR} \approx 1.00(0.012 \times 0.850 + 0.060 \times 0.5268) = 0.0102 + 0.0316 = 0.0418\text{ (}4.18\%\text{)}.$$
3. **Optimal loading and peak efficiency at $\text{pf} = 0.900$:**
   $$x_{\text{opt}} = \sqrt{\frac{4.50}{22.50}} = 0.4472 \quad (P_{\text{out}} = 0.4472 \times 2500 \times 0.900 = 1006.2\text{ kW}),$$
   giving $\eta_{\max} = 1006.2 / (1006.2 + 4.50 + 4.50) = 99.11\%$.

## 5. Modeling Assumptions and Non-Operational Boundaries

Per-unit transformer equivalents assume linear magnetic core behavior (no DC-bias saturation or inrush transients), balanced three-phase excitation, and constant winding temperature ($75^\circ\text{C}$ reference resistance). Real tap-changer ranges, dielectric breakdown limits, and harmonic K-factor derating are omitted here. All nameplate quantities are synthetic teaching inputs with no equipment specification or utility commissioning authority.
