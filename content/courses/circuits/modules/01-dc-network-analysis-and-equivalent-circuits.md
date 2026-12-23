# DC network analysis and equivalent circuits

DC circuit analysis relates voltages, currents and component behavior at a steady operating point. Choose a reference node, label unknown node voltages and define current directions before writing equations. Kirchhoff's current law (KCL) states that signed currents sum to zero at a node; Kirchhoff's voltage law (KVL) states that signed voltage changes sum to zero around a closed loop:

$$
\begin{aligned}
\text{KCL at any node } n: &\qquad \sum_{k \in \mathcal{B}(n)} I_k = 0, \\
\text{KVL around any closed loop } \ell: &\qquad \sum_{j \in \ell} \Delta V_j = 0.
\end{aligned}
$$

A negative result usually means the actual direction is opposite the chosen reference, not that the algebra failed.

## Reduce a resistive network

For a linear resistor under the passive sign convention (reference current entering the positive-voltage terminal), Ohm's law and the instantaneous power dissipation satisfy

$$
\begin{aligned}
V &= I R, \qquad G = \frac{1}{R}, \qquad I = G V, \\
P &= V I = I^2 R = \frac{V^2}{R} \ge 0.
\end{aligned}
$$

Series elements carry the same current and their resistances add; parallel elements share the same node-pair voltage and their conductances add:

$$
R_{\mathrm{eq,ser}} = \sum_{k=1}^{N} R_k, \qquad
G_{\mathrm{eq,par}} = \frac{1}{R_{\mathrm{eq,par}}} = \sum_{k=1}^{N} \frac{1}{R_k} = \sum_{k=1}^{N} G_k.
$$

Keep units consistent: volts divided by kilohms gives milliamps ($\mathrm{V}/\mathrm{k\Omega} = \mathrm{mA}$), and volts times milliamps gives milliwatts ($\mathrm{V}\cdot\mathrm{mA} = \mathrm{mW}$). Once a solution is found, substitute it into the original node or loop equations and check power conservation when useful. For a passive resistor, $P = VI = I^2 R = V^2/R$ must be nonnegative under the passive sign convention.

For example, a $12\,\mathrm{V}$ ideal source in series with $R_1 = 2\,\mathrm{k\Omega}$ and $R_2 = 4\,\mathrm{k\Omega}$ has total series resistance $R_{\mathrm{tot}} = 6\,\mathrm{k\Omega}$:

$$
\begin{aligned}
R_{\mathrm{tot}} &= R_1 + R_2 = 2\,\mathrm{k\Omega} + 4\,\mathrm{k\Omega} = 6\,\mathrm{k\Omega}, \\
I &= \frac{V_s}{R_{\mathrm{tot}}} = \frac{12\,\mathrm{V}}{6\,\mathrm{k\Omega}} = 2\,\mathrm{mA}, \\
V_1 &= I R_1 = (2\,\mathrm{mA})(2\,\mathrm{k\Omega}) = 4\,\mathrm{V}, \qquad
V_2 = I R_2 = (2\,\mathrm{mA})(4\,\mathrm{k\Omega}) = 8\,\mathrm{V}, \\
V_1 + V_2 &= 4\,\mathrm{V} + 8\,\mathrm{V} = 12\,\mathrm{V} = V_s.
\end{aligned}
$$

The power ledger closes independently: the source supplies $P_s = (12\,\mathrm{V})(2\,\mathrm{mA}) = 24\,\mathrm{mW}$, while the two resistors dissipate $P_1 = 8\,\mathrm{mW}$ and $P_2 = 16\,\mathrm{mW}$ ($8\,\mathrm{mW} + 16\,\mathrm{mW} = 24\,\mathrm{mW}$). This check catches a common error: adding parallel resistance when the elements share the same series current.

## Replace a linear port with a Thevenin model

Any linear two-terminal network can be represented at its port by an ideal voltage source $V_{\mathrm{th}}$ in series with resistance $R_{\mathrm{th}}$ (or, dually, a Norton current source $I_N = V_{\mathrm{th}}/R_{\mathrm{th}}$ in parallel with $R_{\mathrm{th}}$), for the port behavior of interest:

$$
\begin{aligned}
V_{\mathrm{port}} &= V_{\mathrm{th}} - R_{\mathrm{th}} I_{\mathrm{port}}, \\
V_{\mathrm{th}} &= V_{\mathrm{oc}} = \left.V_{\mathrm{port}}\right|_{I_{\mathrm{port}} = 0}, \qquad
R_{\mathrm{th}} = \frac{V_{\mathrm{oc}}}{I_{\mathrm{sc}}} = \left.\frac{V_{\mathrm{test}}}{I_{\mathrm{test}}}\right|_{\text{indep. sources off}}.
\end{aligned}
$$

Find $V_{\mathrm{th}}$ as the open-circuit terminal voltage. For a network with only independent sources, deactivate them to find $R_{\mathrm{th}}$: short ideal voltage sources ($V_s \to 0$) and open ideal current sources ($I_s \to 0$), then calculate the resistance seen into the terminals. Keep dependent sources active; if they are present, apply a test source $V_{\mathrm{test}}$ (or $I_{\mathrm{test}}$) at the port and use the resulting voltage/current ratio $R_{\mathrm{th}} = V_{\mathrm{test}}/I_{\mathrm{test}}$.

Consider a $V_s = 12\,\mathrm{V}$ source with an $R_1 = 4\,\Omega$ series resistor and an $R_2 = 12\,\Omega$ resistor from the output node to the return. The open-circuit port voltage is the unloaded voltage divider, and with the independent source shorted the two resistors appear in parallel from the port to return:

$$
\begin{aligned}
V_{\mathrm{th}} &= V_s\,\frac{R_2}{R_1 + R_2} = 12\,\mathrm{V}\cdot\frac{12\,\Omega}{4\,\Omega + 12\,\Omega} = 9\,\mathrm{V}, \\
R_{\mathrm{th}} &= R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2} = \frac{(4\,\Omega)(12\,\Omega)}{4\,\Omega + 12\,\Omega} = 3\,\Omega.
\end{aligned}
$$

If an $R_L = 6\,\Omega$ load is connected, the Thévenin equivalent predicts the terminal voltage and load current immediately, and a direct reduction of the original network confirms the exact same port voltage:

$$
\begin{aligned}
\text{Thévenin model:} &\qquad V_L = V_{\mathrm{th}}\,\frac{R_L}{R_{\mathrm{th}} + R_L} = 9\,\mathrm{V}\cdot\frac{6\,\Omega}{3\,\Omega + 6\,\Omega} = 6\,\mathrm{V}, \qquad I_L = \frac{V_L}{R_L} = 1\,\mathrm{A}, \\
\text{Original network:} &\qquad R_{2L} = R_2 \parallel R_L = 12\,\Omega \parallel 6\,\Omega = 4\,\Omega, \qquad
V_L = 12\,\mathrm{V}\cdot\frac{4\,\Omega}{4\,\Omega + 4\,\Omega} = 6\,\mathrm{V}.
\end{aligned}
$$

The two models agree at the port, though their internal branch currents differ (in the original circuit, the $12\,\mathrm{V}$ source delivers $I_s = (12 - 6)/4 = 1.5\,\mathrm{A}$, with $0.5\,\mathrm{A}$ flowing through the $12\,\Omega$ shunt and $1.0\,\mathrm{A}$ into the load, whereas the Thévenin source delivers $1.0\,\mathrm{A}$).

## Measurement loading is part of the circuit

A real instrument has finite input resistance $R_{\mathrm{in}}$, which forms a second voltage divider with the source's Thévenin resistance $R_{\mathrm{th}}$. The measured voltage $V_m$, measured fraction, and relative loading error are

$$
\begin{aligned}
V_m &= V_{\mathrm{th}}\,\frac{R_{\mathrm{in}}}{R_{\mathrm{th}} + R_{\mathrm{in}}}, \qquad
\frac{V_m}{V_{\mathrm{th}}} = \frac{1}{1 + R_{\mathrm{th}}/R_{\mathrm{in}}}, \\
\varepsilon_{\mathrm{load}} &= \frac{V_m - V_{\mathrm{th}}}{V_{\mathrm{th}}} = -\frac{R_{\mathrm{th}}}{R_{\mathrm{th}} + R_{\mathrm{in}}}.
\end{aligned}
$$

If a $R_{\mathrm{th}} = 10\,\mathrm{k\Omega}$ source drives an $R_{\mathrm{in}} = 1\,\mathrm{M\Omega}$ voltmeter, the measured fraction and relative loading error are

$$
\begin{aligned}
\frac{V_m}{V_{\mathrm{th}}} &= \frac{1\,\mathrm{M\Omega}}{10\,\mathrm{k\Omega} + 1\,\mathrm{M\Omega}} = \frac{1000\,\mathrm{k\Omega}}{1010\,\mathrm{k\Omega}} = \frac{100}{101} \approx 0.9901, \\
\varepsilon_{\mathrm{load}} &= -\frac{10\,\mathrm{k\Omega}}{1010\,\mathrm{k\Omega}} = -\frac{1}{101} \approx -0.99\%.
\end{aligned}
$$

The meter reads about $0.99\%$ below the unloaded voltage in this simple model. A high input resistance reduces loading but does not remove it, and real instruments also have input capacitance, bias current and range limits.

Thevenin equivalence preserves voltage-current behavior at the chosen terminals under the stated linear model; it does not preserve every internal quantity, transient response or nonlinear operating condition. A static equivalent is not a complete sensor specification. These constructed values are for instruction and describe no actual hardware.
