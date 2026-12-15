# Sinusoidal Steady State, Phasors, Complex Impedance, and AC Network Analysis

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Phasor Transform and Frequency-Domain Mapping

When a stable linear time-invariant (LTI) network is driven solely by sinusoids of fixed angular frequency $\omega = 2\pi f$, the forced steady-state response of every node voltage and branch current is a pure sinusoid at the *same* frequency $\omega$:

$$x(t) = X_m \cos(\omega t + \phi) = \operatorname{Re}\left\{\mathbf{X}\,e^{j\omega t}\right\}, \qquad \mathbf{X} = X_m \angle \phi = X_m e^{j\phi}.$$

Because differentiation in time corresponds to multiplication by $j\omega$ in the phasor domain ($\frac{d}{dt} \leftrightarrow j\omega$), linear integro-differential circuit equations collapse into purely algebraic complex linear equations.

## 2. Complex Impedance $Z(j\omega)$ and Admittance $Y(j\omega)$

Defining impedance $Z(j\omega) = \mathbf{V} / \mathbf{I} = R + jX$ (in $\Omega$) and admittance $Y(j\omega) = 1 / Z(j\omega) = G + jB$ (in $\text{S}$):
- **Resistor:** $Z_R = R$ (zero phase shift; current and voltage in phase).
- **Inductor:** $Z_L = j\omega L = \omega L\angle +90^\circ$ (reactance $X_L = \omega L > 0$; voltage leads current by $90^\circ$).
- **Capacitor:** $Z_C = \frac{1}{j\omega C} = -\frac{j}{\omega C} = \frac{1}{\omega C}\angle -90^\circ$ (reactance $X_C = -\frac{1}{\omega C} < 0$; current leads voltage by $90^\circ$).

All DC algebraic theorems—series/parallel combinations, voltage/current division, nodal analysis, mesh analysis, superposition (at identical $\omega$, or summed in time if frequencies differ!), and Thévenin/Norton equivalents—carry over verbatim to complex phasors and impedances. Note: phasors at *different* frequencies $\omega_1 \neq \omega_2$ must **never** be added directly in the complex plane; solve each frequency separately and sum the resulting time-domain waveforms.

## 3. Worked Example: AC Nodal / Thevenin Phasor Analysis

A sinusoidal voltage source $v_s(t) = 20.0\cos(1000 t)\text{ V}$ (phasor $\mathbf{V}_s = 20.0\angle 0^\circ\text{ V}$, $\omega = 1000\text{ rad/s}$) drives node $A$ through resistor $R_1 = 30.0\ \Omega$. Between node $A$ and ground sit two parallel branches: an inductor $L = 40.0\text{ mH}$ ($Z_L = j(1000)(0.0400) = j40.0\ \Omega$) and a resistor $R_2 = 40.0\ \Omega$ in series with a capacitor $C = 25.0\ \\mu\text{F}$ ($Z_C = -j / (1000 \times 25.0\times 10^{-6}) = -j40.0\ \Omega$).

1. **Compute parallel load admittance $Y_p$ at node $A$:**
   $$Y_L = \frac{1}{j40.0} = -j0.0250\text{ S}, \qquad Y_{RC} = \frac{1}{40.0 - j40.0} = \frac{40.0 + j40.0}{3200} = 0.0125 + j0.0125\text{ S}.$$
   Summing admittances gives $Y_p = 0.0125 - j0.0125\text{ S}$, so $Z_p = \frac{1}{0.0125(1 - j)} = 40.0 + j40.0\ \Omega$.
2. **Solve node voltage phasor $\mathbf{V}_A$ via complex divider:**
   $$Z_{\text{tot}} = 30.0 + (40.0 + j40.0) = 70.0 + j40.0\ \Omega,$$
   $$\mathbf{V}_A = 20.0\,\frac{40.0 + j40.0}{70.0 + j40.0} = 20.0\,\frac{56.5685\angle 45^\circ}{80.6226\angle 29.745^\circ} = 14.033\angle 15.255^\circ\text{ V}.$$
3. **Time-domain steady-state waveform:** $v_A(t) = 14.03\cos(1000 t + 0.2663\text{ rad})\text{ V}$.

## 4. Model Assumptions and Scope Boundaries

Phasor steady-state analysis ignores initial turn-on transients (assuming all natural modes have decayed) and requires strictly single-frequency sinusoidal excitation for direct phasor superposition.
