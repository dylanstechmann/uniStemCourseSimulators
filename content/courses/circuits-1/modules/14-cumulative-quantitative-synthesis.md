# Cumulative Quantitative Synthesis: End-to-End Energy, Time-Constant, and Efficiency Accounting

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Connecting DC Equivalents, Transient Energetics, and AC Steady State

A complete first-principles circuit audit verifies that conservation laws hold consistently across time scales:
1. **DC Port & Efficiency:** Reducing a resistive + dependent-source stage to $(V_{\text{th}}, R_{\text{th}})$ yields $V_L$, $P_L$, and external Thévenin efficiency $\eta_{\text{th}} = R_L / (R_{\text{th}} + R_L)$, while Tellegen's theorem requires tracking internal power inside the *original* network separately.
2. **Transient Energy Ledger:** Charging an initially uncharged capacitor $C$ from a DC voltage source $V_s$ through resistor $R$ transfers $Q = C V_s$ of charge, so the source delivers $W_s = C V_s^2$ while the capacitor stores $W_C = \frac{1}{2} C V_s^2$. Exactly $\frac{1}{2} C V_s^2$ is dissipated as heat in $R$ regardless of $R > 0$!
3. **Asymptotic Limiting Checks:**
   - **DC limit ($\omega \to 0$):** $|Z_C| \to \infty$ (open), $|Z_L| \to 0$ (short).
   - **High-frequency limit ($\omega \to \infty$):** $|Z_C| \to 0$ (short), $|Z_L| \to \infty$ (open).
   - **Matched vs. resonant limit:** At series resonance ($\omega = \omega_0 = 1/\sqrt{LC}$), $X_L + X_C = 0$, impedance minimizes to $R$, and $\text{pf} = 1$.

## 2. Worked Example: End-to-End Multi-Domain Audit

A synthetic circuit stage has a DC Thévenin port ($V_{\text{th}} = 24.0\text{ V}$, $R_{\text{th}} = 30.0\ \Omega$) feeding $R_L = 90.0\ \Omega$; a separate $RC$ charging branch ($V_s = 20.0\text{ V}$, $R = 40.0\ \Omega$, $C = 50.0\ \\mu\text{F}$); and an AC load ($R_{\text{ac}} = 24.0\ \Omega$, $L = 32.0\text{ mH}$, $C_{\text{ac}} = 40.0\ \\mu\text{F}$) at $V_{\text{rms}} = 120.0\text{ V}$, $\omega = 1000\text{ rad/s}$.

1. **DC port efficiency & load power:**
   $$V_L = 24.0\,\frac{90.0}{120.0} = 18.00\text{ V}, \qquad P_L = \frac{18.00^2}{90.0} = 3.600\text{ W}, \qquad \eta_{\text{th}} = \frac{90.0}{120.0} = 75.0\%.$$
2. **$RC$ charging energy ledger:** Final stored energy is $W_C = \frac{1}{2}(50.0\times 10^{-6})(20.0)^2 = 0.01000\text{ J} = 10.00\text{ mJ}$, and total energy dissipated in $R$ as $t \to \infty$ is identically $10.00\text{ mJ}$ ($50\%$ of the $20.00\text{ mJ}$ supplied).
3. **AC complex power:** $X = 1000(0.0320) - 1/(1000 \times 40.0\times 10^{-6}) = 32.0 - 25.0 = +7.00\ \Omega$, so $|Z| = \sqrt{24.0^2 + 7.00^2} = 25.00\ \Omega$, $\text{pf} = 24.0 / 25.00 = 0.9600$, $P = \frac{120.0^2 \times 24.0}{25.00^2} = 552.96\text{ W}$, and $Q = 552.96 \times \frac{7.00}{24.0} = 161.28\text{ var}$.

## 3. Model Assumptions and Scope Boundaries

The $50\%$ $RC$ charging energy-loss identity holds strictly for a constant-voltage step input into a linear, initially uncharged $RC$ pair; ramped or resonant charging alters dissipation. All calculations remain synthetic educational models.
