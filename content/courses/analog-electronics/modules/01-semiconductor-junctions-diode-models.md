# PN Junction Electrostatics, Shockley Diode Law, and Small-Signal Conductance

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, patient-contact, or commercial IC tape-out claims.

## 1. Depletion Electrostatics and Built-In Potential

At thermal equilibrium across an abrupt silicon $p$-$n$ junction with acceptor doping $N_A$ ($p$-side) and donor doping $N_D$ ($n$-side), majority carriers diffuse across $x = 0$, leaving uncovered negative acceptors ($-q N_A$) on $-x_p < x < 0$ and positive donors ($+q N_D$) on $0 < x < x_n$. The resulting space-charge field cancels diffusion, establishing the built-in barrier potential:

$$V_{bi} = V_T \ln\!\left(\frac{N_A N_D}{n_i^2}\right), \qquad V_T = \frac{k_B T}{q} \approx 25.85\text{ mV at }300\text{ K},$$

where $n_i \approx 1.0 \times 10^{10}\text{ cm}^{-3}$ and $\varepsilon_s \approx 1.036 \times 10^{-12}\text{ F/cm}$ in silicon. Under reverse bias $V_R \ge 0$ ($V_D = -V_R$), the barrier increases to $V_{bi} + V_R$, widening the depletion width $W$ and reducing junction capacitance $C_j$:

$$W(V_R) = \sqrt{\frac{2\varepsilon_s}{q}\left(\frac{1}{N_A} + \frac{1}{N_D}\right)\left(V_{bi} + V_R\right)}, \qquad C_j(V_R) = \frac{C_{j0}}{\left(1 + V_R / V_{bi}\right)^m},$$

with $m = 1/2$ for an abrupt junction and $m = 1/3$ for a linearly graded junction.

## 2. Shockley Diode Law and Piecewise-Linear Models

Forward bias ($V_D > 0$) lowers the junction barrier and injects minority carriers exponentially into quasi-neutral regions, yielding the Shockley equation:

$$I_D = I_S\left(e^{V_D / (n V_T)} - 1\right),$$

where $I_S \propto n_i^2(T)$ roughly doubles every $7\text{–}10\text{ K}$ in silicon and $n \in [1, 2]$ separates bulk diffusion ($n \approx 1$) from space-charge recombination ($n \approx 2$). At fixed forward current $I_D$, $V_D$ drifts by roughly $-2.0\text{ mV/K}$. For initial DC operating-point estimates, designers use a constant-drop model ($V_D \approx V_\gamma = 0.7\text{ V}$) or piecewise-linear model ($V_D = V_\gamma + I_D R_{\text{on}}$), then refine via Newton–Raphson on the coupled Kirchhoff–Shockley loop.

## First-Principles Derivation

### A. Drift–Diffusion Equilibrium and Built-In Potential $V_{bi}$

For a 1D non-degenerate junction at uniform temperature $T$ with zero net hole current ($J_p = 0$), balancing drift in electric field $E(x) = -d\phi/dx$ against diffusion gives:

$$J_p(x) = q \mu_p p(x) E(x) - q D_p \frac{dp}{dx} = 0 \implies -q \mu_p p(x)\frac{d\phi}{dx} = q D_p \frac{dp}{dx}.$$

Applying the Einstein relation $D_p / \mu_p = k_B T / q = V_T$ yields $d\phi = -V_T\,dp/p$. Integrating from the quasi-neutral $p$-side ($p_{p0} \approx N_A$, potential $\phi_p$) to the quasi-neutral $n$-side ($p_{n0} = n_i^2 / N_D$ from $p_{n0} n_{n0} = n_i^2$, potential $\phi_n$) proves:

$$V_{bi} = \phi_n - \phi_p = -V_T \int_{p_{p0}}^{p_{n0}} \frac{dp}{p} = V_T \ln\!\left(\frac{p_{p0}}{p_{n0}}\right) = V_T \ln\!\left(\frac{N_A N_D}{n_i^2}\right).$$

Each decade change in $N_A N_D$ shifts $V_{bi}$ by only $V_T \ln(10) \approx 59.5\text{ mV}$ at $300\text{ K}$.

### B. Poisson Integration and Depletion-Junction Capacitance $C_j(V_R)$

Under full depletion, $\rho(x) = -q N_A$ on $[-x_p, 0]$ and $+q N_D$ on $[0, x_n]$. Integrating Poisson's equation $dE/dx = \rho(x)/\varepsilon_s$ from $E(-x_p) = E(x_n) = 0$ produces a triangular field peaking at $x = 0$:

$$E(x) = \begin{cases} -\dfrac{q N_A}{\varepsilon_s}(x + x_p), & -x_p \le x \le 0, \\[6pt] -\dfrac{q N_D}{\varepsilon_s}(x_n - x), & 0 \le x \le x_n. \end{cases}$$

Continuity at $x = 0$ enforces charge neutrality $N_A x_p = N_D x_n$, showing depletion extends farther into the lighter-doped side ($x_n / x_p = N_A / N_D$). Integrating $E(x)$ across $W = x_p + x_n$ equates total barrier height to the field-triangle area:

$$V_{bi} + V_R = \frac{1}{2}|E_{\max}| W = \frac{q}{2\varepsilon_s}\left(\frac{N_A N_D}{N_A + N_D}\right) W^2 \implies W(V_R) = \sqrt{\frac{2\varepsilon_s}{q}\left(\frac{1}{N_A} + \frac{1}{N_D}\right)\left(V_{bi} + V_R\right)}.$$

Differentiating stored immobile charge $Q_J(V_R) = q A N_D x_n = q A \frac{N_A N_D}{N_A + N_D} W(V_R)$ with respect to $V_R$ gives incremental depletion capacitance:

$$C_j(V_R) = \frac{dQ_J}{dV_R} = A \sqrt{\frac{q \varepsilon_s}{2\left(V_{bi} + V_R\right)}\,\frac{N_A N_D}{N_A + N_D}} = \frac{\varepsilon_s A}{W(V_R)} = \frac{C_{j0}}{\left(1 + V_R / V_{bi}\right)^{1/2}},$$

where $C_{j0} = \varepsilon_s A / W(0)$ and the exponent generalizes to $m = 1/3$ for linearly graded junctions.

### C. Shockley Linearization, Dynamic Resistance $r_d$, and Diffusion Capacitance

Writing $V_D(t) = V_{DQ} + v_d(t)$ and $I_D(t) = I_{DQ} + i_d(t)$ for $I_{DQ} \gg I_S$ and expanding the Shockley exponential in a second-order Taylor series yields:

$$I_D(t) = I_{DQ}\,e^{v_d / (n V_T)} = I_{DQ}\left[1 + \frac{v_d}{n V_T} + \frac{1}{2}\left(\frac{v_d}{n V_T}\right)^2 + \mathcal{O}\!\left(\left(\frac{v_d}{n V_T}\right)^3\right)\right].$$

The linear term defines incremental conductance $g_d$ and dynamic resistance $r_d$:

$$g_d = \left.\frac{dI_D}{dV_D}\right|_Q = \frac{I_{DQ} + I_S}{n V_T} \approx \frac{I_{DQ}}{n V_T}, \qquad r_d = \frac{1}{g_d} = \frac{n V_T}{I_{DQ}}.$$

The quadratic-to-linear current ratio is $|i_d^{(2)} / i_d^{(1)}| = |v_d| / (2 n V_T)$; holding second-harmonic distortion below $10\%$ restricts small-signal excursions to $|v_d| \le 0.2\,n V_T \approx 5\text{–}10\text{ mV}$. In forward conduction, excess stored minority charge $Q_F = \tau_T I_D$ (transit time $\tau_T$) adds diffusion capacitance in parallel with $C_j$:

$$C_d = \frac{dQ_F}{dV_D} = \tau_T \frac{dI_D}{dV_D} = \frac{\tau_T I_{DQ}}{n V_T} = \frac{\tau_T}{r_d}.$$

Finally, differentiating $V_D = V_T \ln(I_D / I_S)$ with $I_S \propto T^3 e^{-E_{g0}/(k_B T)}$ ($n = 1$, $E_{g0} \approx 1.21\text{ eV}$) proves the negative forward-voltage temperature coefficient $\left.\frac{\partial V_D}{\partial T}\right|_{I_D} = \frac{V_D - E_{g0}/q - 3 V_T}{T} \approx -1.96\text{ mV/K}$ at $300\text{ K}$.

## Quantitative Scaling & Regime Comparison

| Operating Regime | Bias Condition | Governing Current / Impedance Law | Ideality / Exponent | Dominant Capacitance |
| --- | --- | --- | --- | --- |
| Reverse depletion | $V_D = -V_R < 0$, $|V_R| < V_{BR}$ | $I_D \approx -I_S - I_{\text{gen}}(W)$ | $m = 1/2$ (abrupt), $1/3$ (graded) | Depletion $C_j = C_{j0}/(1 + V_R/V_{bi})^m$ |
| Low-current forward | $0.1\text{ V} \lesssim V_D \lesssim 0.45\text{ V}$ | Space-charge recombination $I_D \propto e^{V_D/(2 V_T)}$ | $n \approx 2$ | Depletion $C_j$ exceeds $C_d$ |
| Ideal mid-current forward | $0.5\text{ V} \lesssim V_D \lesssim 0.8\text{ V}$ | Bulk diffusion $I_D = I_S e^{V_D/(n V_T)}$ | $n \approx 1.0\text{–}1.2$ | Diffusion $C_d = \tau_T / r_d$ dominates |
| High-level injection | Minority density $\sim$ doping | Ambipolar diffusion $I_D \propto e^{V_D/(2 V_T)}$ | $n \to 2$ | Large stored charge $Q_F$ slows switching |
| Series-resistance limited | $I_D R_S \gtrsim n V_T$ | $V_D = n V_T \ln(I_D/I_S) + I_D R_S$ | Apparent $n$ diverges | Ohmic $R_S$ caps $r_{d,\text{meas}}$ |
| Reverse breakdown | $V_R \ge V_{BR}$ | Zener tunneling ($<5\text{ V}$) or avalanche ($>6\text{ V}$) | Low $r_z \ll R_{\text{ext}}$ | High-field breakdown; external current limit |

## 3. Worked Example: Synthetic Silicon Junction Bias and Incremental Impedance

Consider a synthetic silicon $p$-$n$ diode at $T = 300\text{ K}$ ($V_T = 25.85\text{ mV}$) with $N_A = 4.0 \times 10^{17}\text{ cm}^{-3}$, $N_D = 1.0 \times 10^{16}\text{ cm}^{-3}$, $n_i = 1.0 \times 10^{10}\text{ cm}^{-3}$, $n = 1.20$, $I_S = 2.50 \times 10^{-14}\text{ A}$, and $C_{j0} = 18.0\text{ pF}$ ($m = 0.5$):

1. **Built-in potential:** $V_{bi} = 0.02585 \ln\!\left(\frac{4.0 \times 10^{33}}{1.0 \times 10^{20}}\right) = 0.02585 \times 31.320 = 0.8096\text{ V}$.
2. **Reverse-bias capacitance at $V_R = 4.00\text{ V}$:** $C_j(4.00) = \frac{18.0}{\sqrt{1 + 4.00 / 0.8096}} = \frac{18.0}{\sqrt{5.9407}} = 7.386\text{ pF}$.
3. **Forward bias at $I_{DQ} = 2.00\text{ mA}$:** $V_{DQ} = 1.20(0.02585)\ln(2.00\times 10^{-3} / 2.50\times 10^{-14}) = 0.03102 \times 25.106 = 0.7788\text{ V}$.
4. **Incremental resistance and diffusion capacitance:** $r_d = \frac{1.20 \times 25.85\text{ mV}}{2.00\text{ mA}} = 15.51\text{ }\Omega$. With $\tau_T = 0.300\text{ ns}$, $C_d = \tau_T / r_d = 19.34\text{ pF}$.

## Model Breakdown & Hardware Confounders

- **Ohmic bulk and contact resistance ($R_S$):** Real neutral regions and bond wires add $R_S \sim 0.5\text{–}20\text{ }\Omega$, bending the $\ln I_D$–$V_D$ curve downward at high currents and causing measured incremental resistance $r_{d,\text{meas}} = n V_T / I_{DQ} + R_S$ to plateau at $R_S$.
- **Recombination and high-level injection:** Both very low currents (depletion-region recombination) and very high currents (ambipolar injection) shift the local slope toward $n \approx 2$, invalidating single-$n$ fits across wide current spans.
- **Reverse-recovery charge storage:** Rapidly reversing a conducting diode produces a transient reverse current spike until stored minority charge $Q_F = \tau_T I_D$ clears.
- **Forward $C_j$ singularity and thermal drift:** The depletion equation unphysically diverges as $V_D \to V_{bi}$ when mobile carriers flood the edges, while die self-heating ($P_D = I_D V_D$) lowers $V_D$ by $-2\text{ mV/K}$ unless current-limited.

All diode parameters above are synthetic teaching values rather than foundry SPICE decks; breakdown regulation appears in Week 2, and commercial fabrication or clinical device claims are excluded.
