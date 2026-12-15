# Case Analysis: Network Model Discrimination and Parameter Identifiability

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Structural Non-Uniqueness in Single-Condition Circuit Measurements

Inferring internal network parameters from terminal voltage-current observations frequently fails **structural identifiability** when fewer independent equations are measured than unknown parameters exist—even with noiseless data! Four canonical degeneracies recur across AC network analysis:

1. **Resonance Frequency vs. $L/C$ Ratio Degeneracy:** Measuring only the resonant frequency $\omega_0 = 1/\sqrt{LC}$ and resonant resistance $R$ constrains the product $LC$ and resistance $R$, leaving $L$ and $C$ individually unidentifiable along any hyperbola $L C = 1/\omega_0^2$ (infinitely many $(L, C)$ pairs resonate at the identical $\omega_0$ with identical resonant impedance $R + j0$).
2. **Bode Magnitude vs. Non-Minimum-Phase Zero Degeneracy:** A transfer function with an LHP zero $(1 + s/\omega_z)$ and an alternative with an RHP zero $(1 - s/\omega_z)$ yield **identical** Bode magnitude plots $|H(j\omega)|$ across all frequencies $\omega \in (0, \infty)$; magnitude-only sweeps cannot distinguish them.
3. **Linear Transformer Dot-Polarity Degeneracy:** Primary input impedance $\mathbf{Z}_{\text{in}} = \mathbf{Z}_1 + \frac{(\omega M)^2}{\mathbf{Z}_2 + \mathbf{Z}_L}$ depends solely on $M^2$, making primary-port impedance measurements blind to secondary winding dot polarity!
4. **Two-Port Black-Box T-vs.-$\Pi$ Equivalence at a Single Frequency:** At one frequency $\omega$, any reciprocal two-port has only 3 independent complex numbers ($z_{11}, z_{12}, z_{22}$), so an internal multi-node mesh can match a simple 3-element T or $\Pi$ model identically at $\omega$ while diverging at other frequencies.

## 2. Orthogonal Experimental Probes That Break Parameter Degeneracies

To discriminate competing circuit models cleanly without ambiguity, match each degeneracy to an orthogonal perturbation:
- **Off-Resonance Reactance / Bandwidth Sweep:** Measuring $|Z(j\omega)|$ or phase at an off-resonance frequency $\omega \neq \omega_0$ (or measuring the $-3\text{ dB}$ bandwidth $BW = R/L$ for series $RLC$) determines $Q = \frac{1}{R}\sqrt{L/C}$, separating $L$ and $C$ uniquely from $\omega_0 = 1/\sqrt{LC}$.
- **Phase or Step-Response Sign Probe:** Measuring Bode phase $\angle H(j\omega)$ (or inspecting initial step-response undershoot) immediately separates an RHP zero ($-90^\circ$ lag) from an LHP zero ($+90^\circ$ lead).
- **Transfer Voltage Ratio $\mathbf{V}_2 / \mathbf{V}_1$:** Measuring secondary open-circuit voltage phase relative to primary voltage reveals the sign of $\pm j\omega M$, resolving transformer dot polarity directly.

## 3. Worked Example: Breaking Series $RLC$ Resonance Degeneracy

Consider two competing synthetic series $RLC$ models:
- **Model $M_1$:** $R = 10.0\ \Omega$, $L_1 = 10.0\text{ mH}$, $C_1 = 1.00\ \mu\text{F}$.
- **Model $M_2$:** $R = 10.0\ \Omega$, $L_2 = 40.0\text{ mH}$, $C_2 = 0.250\ \mu\text{F}$.

At resonance $\omega_0 = 10{,}000\text{ rad/s}$, **both** models yield identical $\omega_0 = 10{,}000\text{ rad/s}$ and identical terminal impedance $\mathbf{Z}(j10{,}000) = 10.0 + j0\ \Omega$, making single-frequency resonant testing non-identifiable! However, probing off resonance at $\omega = 12{,}500\text{ rad/s}$ separates them cleanly:
- **Model $M_1$ ($Q_1 = 10.0$):** $X_1 = 125.0 - 80.0 = +45.0\ \Omega \implies |\mathbf{Z}_1(j12{,}500)| = \sqrt{10^2 + 45^2} = 46.10\ \Omega$.
- **Model $M_2$ ($Q_2 = 40.0$):** $X_2 = 500.0 - 320.0 = +180.0\ \Omega \implies |\mathbf{Z}_2(j12{,}500)| = \sqrt{10^2 + 180^2} = 180.28\ \Omega$.

A single off-resonance impedance measurement separates $M_1$ and $M_2$ by nearly $4\times$, determining $L$ and $C$ uniquely.

## 4. Model Assumptions and Scope Boundaries

Identifiability analysis here addresses deterministic algebraic uniqueness of lumped LTI circuit models rather than statistical noise estimation, Bayesian parameter uncertainty, physical oscilloscope calibration, or regulatory safety qualification.
