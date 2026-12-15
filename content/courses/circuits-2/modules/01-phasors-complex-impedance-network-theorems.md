# Sinusoidal Phasors, Complex Impedance, Admittance, and AC Network Theorems

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. The Phasor Transform and Frequency-Domain Element Laws

When a linear time-invariant (LTI) network is driven solely by sinusoidal sources of a single angular frequency $\omega = 2\pi f$ ($\text{rad/s}$), the complete response decomposes into a decaying natural transient plus a sinusoidal steady-state component at the identical frequency $\omega$. Rather than solving coupled integro-differential equations repeatedly, we map any real sinusoid

$$x(t) = X_m \cos(\omega t + \phi) = \operatorname{Re}\!\left\{ X_m e^{j\phi} e^{j\omega t} \right\}$$

onto its complex amplitude, or **phasor**, $\mathbf{X} = X_m \angle \phi = X_m e^{j\phi}$, where $j = \sqrt{-1}$. Because differentiation in time satisfies $\frac{d}{dt}\operatorname{Re}\{\mathbf{X}e^{j\omega t}\} = \operatorname{Re}\{j\omega \mathbf{X}e^{j\omega t}\}$ and steady-state integration divides by $j\omega$, linear differential equations collapse into complex algebraic equations.

In the phasor domain, the terminal ratio $\mathbf{Z}(\omega) = \mathbf{V}/\mathbf{I}$ defines **complex impedance** (in $\Omega$), while its reciprocal $\mathbf{Y}(\omega) = 1/\mathbf{Z}(\omega) = G + jB$ defines **complex admittance** (in $\text{S} = \Omega^{-1}$):

- **Resistor ($R$):** $\mathbf{Z}_R = R$, $\mathbf{Y}_R = 1/R$ (voltage and current in phase).
- **Inductor ($L$):** $\mathbf{Z}_L = j\omega L$, $\mathbf{Y}_L = \frac{1}{j\omega L} = -j\frac{1}{\omega L}$ (voltage leads current by $90^\circ$).
- **Capacitor ($C$):** $\mathbf{Z}_C = \frac{1}{j\omega C} = -j\frac{1}{\omega C}$, $\mathbf{Y}_C = j\omega C$ (current leads voltage by $90^\circ$).

Writing $\mathbf{Z} = R + jX$ separates resistive real part $R = \operatorname{Re}\{\mathbf{Z}\}$ from **reactance** $X = \operatorname{Im}\{\mathbf{Z}\}$. Inductive reactance $X_L = \omega L > 0$ grows linearly with frequency, whereas capacitive reactance $X_C = -1/(\omega C) < 0$ shrinks in magnitude as frequency rises. In parallel topologies, summing admittances $\mathbf{Y}_{\text{eq}} = \sum_k \mathbf{Y}_k = G_{\text{eq}} + jB_{\text{eq}}$ is far cleaner than inverting parallel impedances, where conductance $G$ and susceptance $B$ satisfy $G = R/(R^2+X^2)$ and $B = -X/(R^2+X^2)$ (note the minus sign: an inductive branch has $X>0$ and $B<0$).

## 2. Nodal, Mesh, Thevenin/Norton, and Multi-Frequency Superposition

Kirchhoff's laws hold identically for complex phasors ($\sum \mathbf{I}_k = 0$ and $\sum \mathbf{V}_k = 0$), so every DC network method generalizes verbatim to steady-state AC circuits:

1. **Phasor Nodal Analysis:** Express passive branches via admittances $\mathbf{Y}_{ij}$, form the complex symmetric (for reciprocal networks) node-admittance matrix $\mathbf{Y}\mathbf{V}_n = \mathbf{I}_s$, and include dependent sources through off-diagonal entries.
2. **AC Thevenin and Norton Equivalents:** At a designated terminal pair $(a,b)$ operating at single frequency $\omega$, $\mathbf{V}_{\text{Th}} = \mathbf{V}_{ab,\text{oc}}$ is the open-circuit phasor voltage and $\mathbf{Z}_{\text{Th}} = \mathbf{V}_{\text{Th}}/\mathbf{I}_{\text{sc}}$ is the driving-point impedance obtained with all independent sources deactivated (voltage sources shorted, current sources opened; dependent sources remain active and require a test source $\mathbf{V}_t$ or $\mathbf{I}_t$).
3. **Superposition Across Distinct Frequencies:** Phasor addition $\mathbf{X}_1 + \mathbf{X}_2$ is strictly valid **only** when both terms share the exact same angular frequency $\omega$. When a linear circuit is driven by sources at $\omega_1$ and $\omega_2 \neq \omega_1$, you must solve two separate phasor networks—evaluating $\mathbf{Z}(\omega_1)$ and $\mathbf{Z}(\omega_2)$ separately—convert each partial response back to the time domain, and only then add the real waveforms $v(t) = v_1(t) + v_2(t)$.

## 3. Worked Example: AC Thevenin Reduction at $\omega = 1000\text{ rad/s}$

Consider a synthetic source $\mathbf{V}_s = 24.0\angle 0^\circ\text{ V}$ at $\omega = 1000\text{ rad/s}$ driving a series branch $\mathbf{Z}_s = 3.0 + j4.0\ \Omega$ connected to a shunt branch $\mathbf{Z}_p = 10.0 - j10.0\ \Omega$ across open output terminals $(a,b)$:

1. **Open-circuit Thevenin voltage $\mathbf{V}_{\text{Th}}$:** By complex voltage division,
   $$\mathbf{V}_{\text{Th}} = \mathbf{V}_s \frac{\mathbf{Z}_p}{\mathbf{Z}_s + \mathbf{Z}_p} = 24.0\,\frac{10.0 - j10.0}{13.0 - j6.0} = 24.0\,\frac{14.1421\angle -45^\circ}{14.3178\angle -24.775^\circ} = 23.71\angle -20.22^\circ\text{ V}.$$
2. **Thevenin impedance $\mathbf{Z}_{\text{Th}}$:** Deactivating $\mathbf{V}_s$ places $\mathbf{Z}_s$ in parallel with $\mathbf{Z}_p$:
   $$\mathbf{Z}_{\text{Th}} = \frac{(3.0 + j4.0)(10.0 - j10.0)}{13.0 - j6.0} = \frac{70.0 + j10.0}{13.0 - j6.0} = \frac{(70 + j10)(13 + j6)}{169 + 36} = \frac{850 + j550}{205} = 4.146 + j2.683\ \Omega,$$
   with magnitude $|\mathbf{Z}_{\text{Th}}| = 4.939\ \Omega$ and inductive phase $+32.91^\circ$.

## 4. Model Assumptions and Scope Boundaries

Phasor equations apply strictly to linear, time-invariant lumped elements ($L, C, R$) in sinusoidal steady state after all switching transients have decayed ($\omega \ell \ll c$ electrically small geometry). Nonlinear switching rectifiers, ferromagnetic saturation, and time-varying parameters invalidate single-frequency superposition. This module is strictly analytical and provides no utility-grid protection, industrial wiring certification, or biomedical device safety claims.
