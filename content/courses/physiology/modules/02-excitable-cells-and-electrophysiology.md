# Excitable cells and electrophysiology

The cell membrane separates electrical charge across a thin lipid bilayer and acts approximately as a parallel capacitor, while ion-selective protein channels provide conductances through which charged species move. Define the transmembrane voltage $V_m$ and total membrane current $I_{\mathrm{tot}}$ using the **outward-positive** ionic convention:

$$
V_m = V_{\mathrm{inside}} - V_{\mathrm{outside}}, \qquad I_{\mathrm{tot}} = C_m \frac{dV_m}{dt} + \sum_i I_i.
$$

A negative $V_m$ means the cytoplasm sits at a lower electrical potential than the extracellular fluid. Under the outward-positive convention, $I_i > 0$ represents net outward flow of positive charge (or inward flow of negative charge), whereas $I_i < 0$ represents net inward movement of positive charge.

## Reversal potential and driving force

For a linear (ohmic) pathway selective to a single ion species $i$, ionic current is the product of conductance $g_i \ge 0$ and the electrical **driving force** $(V_m - E_i)$:

$$
I_i = g_i(V_m - E_i), \qquad 1\;\mathrm{nS}\cdot\mathrm{mV} = \left(10^{-9}\;\mathrm{S}\right)\!\left(10^{-3}\;\mathrm{V}\right) = 10^{-12}\;\mathrm{A} = 1\;\mathrm{pA}.
$$

Here $E_i$ is that ion's reversal (equilibrium) potential. At $V_m = E_i$, electrical and chemical forces balance and net current through the pathway vanishes ($I_i = 0$). When $V_m > E_i$, the outward-positive current is positive; when $V_m < E_i$, the current is negative. Conductance sets how strongly the pathway responds to a given driving force, and the unit identity $1\;\mathrm{nS}\cdot\mathrm{mV} = 1\;\mathrm{pA}$ keeps single-cell arithmetic clean.

**Synthetic driving-force calculations.** Evaluating a potassium pathway ($E_{\mathrm{K}} = -90\;\mathrm{mV}$, $g_{\mathrm{K}} = 2\;\mathrm{nS}$) at $V_m = -60\;\mathrm{mV}$ and a sodium pathway ($E_{\mathrm{Na}} = +50\;\mathrm{mV}$, $g_{\mathrm{Na}} = 4\;\mathrm{nS}$) at $V_m = -50\;\mathrm{mV}$ gives

$$
\begin{aligned}
I_{\mathrm{K}} &= g_{\mathrm{K}}(V_m - E_{\mathrm{K}}) = (2\;\mathrm{nS})\bigl(-60 - (-90)\bigr)\;\mathrm{mV} = (2)(+30) = +60\;\mathrm{pA}, \\
I_{\mathrm{Na}} &= g_{\mathrm{Na}}(V_m - E_{\mathrm{Na}}) = (4\;\mathrm{nS})(-50 - 50)\;\mathrm{mV} = (4)(-100) = -400\;\mathrm{pA}.
\end{aligned}
$$

Thus $I_{\mathrm{K}} = +60\;\mathrm{pA}$ is outward-positive (driving force $+30\;\mathrm{mV}$), while $I_{\mathrm{Na}} = -400\;\mathrm{pA}$ indicates net inward positive charge (driving force $-100\;\mathrm{mV}$). The negative sign records current direction relative to the declared convention; it does not mean a negative conductance.

## Multiple pathways shape the membrane potential

Opening a selective conductance pulls $V_m$ toward that pathway's reversal potential, all else equal. For a membrane with several passive ohmic pathways and zero externally injected current ($I_{\mathrm{tot}} = 0$), steady state ($dV_m/dt = 0$) requires that the ionic currents sum to zero, yielding the **chord-conductance equation**:

$$
\begin{aligned}
\sum_i I_i &= \sum_i g_i(V_m - E_i) = 0, \\
V_m \sum_i g_i &= \sum_i g_i E_i \implies V_m = \frac{\sum_i g_i E_i}{\sum_i g_i}.
\end{aligned}
$$

This conductance-weighted average applies only to the stated fixed-conductance model. For a two-ion synthetic cell with $g_{\mathrm{K}} = 2\;\mathrm{nS}$ at $E_{\mathrm{K}} = -90\;\mathrm{mV}$ and $g_{\mathrm{Na}} = 0.2\;\mathrm{nS}$ at $E_{\mathrm{Na}} = +50\;\mathrm{mV}$, the steady-state voltage and balancing currents are

$$
\begin{aligned}
V_m &= \frac{(2)(-90) + (0.2)(+50)}{2 + 0.2} = \frac{-170}{2.2} \approx -77.3\;\mathrm{mV}, \\
I_{\mathrm{K}} &= (2)(-77.27 - (-90)) \approx +25.5\;\mathrm{pA}, \\
I_{\mathrm{Na}} &= (0.2)(-77.27 - 50) \approx -25.5\;\mathrm{pA}, \\
I_{\mathrm{K}} + I_{\mathrm{Na}} &= 0.
\end{aligned}
$$

The steady voltage sits near $-77.3\;\mathrm{mV}$—closer to $E_{\mathrm{K}}$ because $g_{\mathrm{K}} = 10\,g_{\mathrm{Na}}$, yet equal to neither reversal potential. Equal and opposite steady currents ($+25.5\;\mathrm{pA}$ outward $\mathrm{K}^+$ and $-25.5\;\mathrm{pA}$ inward $\mathrm{Na}^+$) balance continuously, and changing either conductance shifts both the steady voltage and the individual currents.

When ionic currents do not sum to zero, membrane capacitance integrates the net current over time, and voltage- and time-dependent channel gates make conductances vary dynamically during an action potential:

$$
C_m \frac{dV_m}{dt} = -\sum_i g_i(V_m, t)\,(V_m - E_i) + I_{\mathrm{ext}}, \qquad E_i = \frac{RT}{z_i F}\ln\!\left(\frac{[i]_{\mathrm{out}}}{[i]_{\mathrm{in}}}\right).
$$

The companion Hodgkin–Huxley reading this week makes the voltage-gated conductances $g_i(V_m, t)$ quantitative. Refractory behavior follows channel kinetics and recovery, while spatial propagation also depends on passive cable properties and cell geometry. A fixed voltage threshold alone does not explain every excitable-cell response.

The Nernst relation shown above estimates a single-ion equilibrium potential $E_i$ from concentrations and valence $z_i$ under stated temperature and activity assumptions. A membrane with several permeant ions needs a multi-ion model, such as the Goldman–Hodgkin–Katz relation, rather than treating resting voltage as the Nernst potential of one selected ion. The next membrane-potential lesson develops those equilibrium and permeability equations. All numerical examples are constructed teaching values; they describe no person, diagnosis, or treatment.
