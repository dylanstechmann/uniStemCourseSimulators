# PN Junction Electrostatics, Shockley Diode Law, and Small-Signal Conductance

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, patient-contact, or commercial IC tape-out claims.

## 1. Depletion Electrostatics and Built-In Potential

At thermal equilibrium across an abrupt silicon $p$-$n$ junction with acceptor doping $N_A$ on the $p$-side and donor doping $N_D$ on the $n$-side, majority carriers diffuse down their concentration gradients until the uncovered ionized dopant space charge establishes a built-in electric field. Setting the drift and diffusion currents to zero yields the built-in barrier potential:

$$V_{bi} = V_T \ln\!\left(\frac{N_A N_D}{n_i^2}\right), \qquad V_T = \frac{k_B T}{q} \approx 25.85\text{ mV at }300\text{ K},$$

where $n_i \approx 1.0 \times 10^{10}\text{ cm}^{-3}$ in intrinsic silicon at room temperature. Under an applied reverse voltage $V_R \ge 0$ (so $V_D = -V_R$), the total barrier height increases to $V_{bi} + V_R$, widening the depletion width $W$ and reducing the junction depletion capacitance per unit area $C_j$:

$$W(V_R) = \sqrt{\frac{2\varepsilon_s}{q}\left(\frac{1}{N_A} + \frac{1}{N_D}\right)(V_{bi} + V_R)}, \qquad C_j(V_R) = \frac{C_{j0}}{\left(1 + V_R / V_{bi}\right)^m},$$

where $m = 1/2$ for an abrupt step junction and $m = 1/3$ for a linearly graded junction. Voltage-dependent depletion capacitance forms the basis of varactor tuning and contributes parasitic node capacitance in high-speed switching circuits.

## 2. Shockley Ideal Diode Equation and Piecewise-Linear Models

Forward bias ($V_D > 0$) lowers the potential barrier and injects minority carriers exponentially into quasi-neutral regions, producing the Shockley current–voltage relation:

$$I_D = I_S\left(e^{V_D / (n V_T)} - 1\right),$$

where $I_S$ is the reverse saturation current (strongly temperature-sensitive, roughly doubling every $7\text{–}10\text{ K}$ in silicon) and $n \in [1, 2]$ is the emission (ideality) factor accounting for bulk diffusion ($n \approx 1$) versus space-charge recombination ($n \approx 2$). At fixed forward current $I_D$, the forward voltage drops by approximately $-2.0\text{ mV/K}$ as temperature rises because $n_i^2(T)$ grows exponentially faster than $V_T(T)$.

For large-signal DC operating-point (Q-point) estimation, designers frequently replace the exponential curve with a constant-voltage-drop model ($V_D \approx V_{\gamma} = 0.7\text{ V}$) or a piecewise-linear battery-plus-series-resistance model ($V_D = V_{\gamma} + I_D R_{\text{on}}$), then refine the solution via Newton–Raphson iteration on the exact Shockley equation combined with the external Kirchhoff loop constraint.

## 3. Small-Signal Incremental Resistance and Diffusion Capacitance

When a small time-varying perturbation $v_d(t)$ rides atop a DC quiescent forward bias $(I_{DQ}, V_{DQ})$ with $I_{DQ} \gg I_S$, linearizing $I_D(V_D)$ gives the incremental conductance $g_d$ and dynamic resistance $r_d$:

$$g_d = \left.\frac{dI_D}{dV_D}\right|_{Q} = \frac{I_{DQ} + I_S}{n V_T} \approx \frac{I_{DQ}}{n V_T}, \qquad r_d = \frac{1}{g_d} = \frac{n V_T}{I_{DQ}}.$$

Notice that $r_d$ scales inversely with bias current rather than junction area. Under forward bias, stored minority-carrier excess charge $Q_F = \tau_T I_D$ (with mean transit time $\tau_T$) creates an additional diffusion capacitance $C_d = dQ_F/dV_D = \tau_T / r_d = \tau_T I_{DQ} / (n V_T)$ in parallel with $C_j$.

## 4. Worked Example: Synthetic Silicon Junction Bias and Incremental Impedance

Consider a synthetic silicon $p$-$n$ diode at $T = 300\text{ K}$ ($V_T = 25.85\text{ mV}$) with $N_A = 4.0 \times 10^{17}\text{ cm}^{-3}$, $N_D = 1.0 \times 10^{16}\text{ cm}^{-3}$, $n_i = 1.0 \times 10^{10}\text{ cm}^{-3}$, ideality $n = 1.20$, saturation current $I_S = 2.50 \times 10^{-14}\text{ A}$, and zero-bias depletion capacitance $C_{j0} = 18.0\text{ pF}$ ($m = 0.5$):

1. **Built-in potential:** $V_{bi} = 0.02585 \ln\!\left(\frac{4.0 \times 10^{33}}{1.0 \times 10^{20}}\right) = 0.02585 \times 31.320 = 0.8096\text{ V}$.
2. **Reverse-bias capacitance at $V_R = 4.00\text{ V}$:** $C_j(4.00) = \frac{18.0}{\sqrt{1 + 4.00 / 0.8096}} = \frac{18.0}{\sqrt{5.9407}} = 7.386\text{ pF}$.
3. **Forward bias at $I_{DQ} = 2.00\text{ mA}$:** $V_{DQ} = n V_T \ln(I_{DQ}/I_S) = 1.20(0.02585)\ln(2.00\times 10^{-3} / 2.50\times 10^{-14}) = 0.03102 \times 25.106 = 0.7788\text{ V}$.
4. **Incremental resistance:** $r_d = \frac{1.20 \times 25.85\text{ mV}}{2.00\text{ mA}} = 15.51\text{ }\Omega$.

## 5. Model Assumptions and Scope Boundaries

The Shockley equation assumes low-level injection (injected minority density well below majority doping) and negligible ohmic series resistance $R_S$ in the neutral bulk and contacts; at high currents, $I_D R_S$ drops bend the $\ln I_D$–$V_D$ curve downward. Reverse breakdown (Zener tunneling or avalanche multiplication) is excluded from the ideal Shockley law and modeled separately in Week 2. These diode parameters are synthetic teaching values rather than foundry SPICE decks.
