# Case Analysis: Fault-Margin, Power-Quality, and Energy-Adequacy Identifiability

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Parameter Degeneracy in Steady-State Power Observations

A single scalar measurement on a power bus often admits multiple physically distinct explanations—a mathematical property called **non-identifiability** or **parameter degeneracy**. Treating an underdetermined algebraic fit as unique proof of physical root cause leads to ineffective or counterproductive engineering remedies.

Consider two canonical degeneracies in facility power systems:
1. **Voltage-drop ($R\text{--}X$ vs. $P\text{--}Q$) degeneracy:** Under the linearized voltage-drop law $\Delta V / V_{\text{LL}} \approx (PR + QX)/V_{\text{LL}}^2$, measuring only terminal voltage sag $\Delta V$ at a single operating point $(P, Q)$ leaves resistance $R$ and reactance $X$ confounded along a straight line $P R + Q X = \text{const}$. Two feeders with identical voltage drop—one high-$R$/low-$X$ (undersized cable) and one low-$R$/high-$X$ (long inductive tie)—exhibit markedly different $I^2 R$ ohmic losses ($P_{\text{loss}} \propto R$) and respond differently to shunt capacitor compensation ($Q \to 0$).
2. **True power-factor ($\text{DPF}$ vs. $\text{THD}_I$) degeneracy:** Because $\text{PF}_{\text{true}} = \text{DPF} / \sqrt{1 + \text{THD}_I^2}$, a single meter reading $\text{PF}_{\text{true}} = 0.850$ cannot distinguish a linear inductive motor load ($\text{DPF} = 0.850, \text{THD}_I = 0$) from a near-unity rectifier load ($\text{DPF} = 0.980, \text{THD}_I = 57.4\%$). Adding shunt capacitors helps the first case and worsens harmonic resonance in the second.

## 2. Orthogonal Perturbations That Break Model Degeneracy

To resolve confounded parameters cleanly in synthetic or non-operational analysis:
- **Vary reactive injection $\Delta Q$ while holding $P$ fixed:** Measuring the slope $\partial(\Delta V)/\partial Q \approx X / V_{\text{LL}}$ isolates series reactance $X$ directly, breaking the $R\text{--}X$ voltage-drop degeneracy and predicting whether var compensation will cure sag.
- **Measure harmonic spectrum alongside phase shift:** Separating fundamental displacement $\theta_1$ from harmonic RMS $\sum_{h\ge 2} I_h^2$ immediately decouples $\text{DPF}$ from distortion $\text{PF}_{\text{dist}}$.
- **Separate inverter fault ceiling from synchronous Thévenin impedance:** Using short-circuit voltage-behind-reactance models for GFL/GFM inverter buses overstates fault current by $3\times\text{–}6\times$, masking failure of inverse-time overcurrent relays to reach high multiples $M = I_f / I_{\text{pickup}}$.

## 3. Worked Case: Breaking Degeneracy on `SynthCase-15`

Two synthetic $12.47\text{ kV}$ feeders serve $P = 1.60\text{ MW}$ and $Q = 0.80\text{ Mvar}$:
- **Feeder A:** $R_A = 0.50\ \Omega$, $X_A = 1.00\ \Omega \implies P R_A + Q X_A = 1.60(0.50) + 0.80(1.00) = 1.60\text{ MW}\cdot\Omega$.
- **Feeder B:** $R_B = 0.75\ \Omega$, $X_B = 0.50\ \Omega \implies P R_B + Q X_B = 1.60(0.75) + 0.80(0.50) = 1.60\text{ MW}\cdot\Omega$.

Both feeders exhibit the exact same linearized voltage drop $\Delta V_{\text{pct}} = 1.60 / 12.47^2 \times 100\% = 1.029\%$. Yet Feeder B dissipates $R_B / R_A = 0.75 / 0.50 = 1.50\times$ higher ohmic $I^2 R$ loss ($15.43\text{ kW}$ vs. $10.29\text{ kW}$), and switching off $Q = 0.80\text{ Mvar}$ cuts Feeder A's sag by $50.0\%$ (down to $0.514\%$) versus only $25.0\%$ on Feeder B (down to $0.772\%$). Meanwhile, on the load side, matching $\text{PF}_{\text{true}} = 0.850$ with $\text{DPF} = 0.980$ implies $\text{THD}_I = \sqrt{(0.980/0.850)^2 - 1} = 0.5738$ ($57.38\%$).

## 4. Strict Non-Operational and Regulatory Exclusions

Separating mathematical model identifiability from field authority is essential. All equations, traces, and case bounds in this course are synthetic educational abstractions; they establish zero PE licensing, NEC/IEEE/UL standard compliance, utility interconnection approval, energized switching/lockout-tagout procedure, or commercial tariff/market-trading advice.
