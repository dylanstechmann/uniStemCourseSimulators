# Sinusoidal Phasors, Complex Impedance, Admittance, and AC Network Theorems

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. The Phasor Transform and Frequency-Domain Element Laws

When a linear time-invariant (LTI) network is driven solely by sinusoidal sources of a single angular frequency $\omega = 2\pi f$ ($\text{rad/s}$), the complete response decomposes into a decaying natural transient plus a sinusoidal steady-state component oscillating at the identical frequency $\omega$. Rather than solving coupled integro-differential equations repeatedly, we map any real sinusoid

$$x(t) = X_m \cos(\omega t + \phi) = \operatorname{Re}\!\left\{ X_m e^{j\phi} e^{j\omega t} \right\}$$

onto its complex amplitude, or **phasor**, $\mathbf{X} = X_m \angle \phi = X_m e^{j\phi}$, where $j = \sqrt{-1}$. Because linear real-part extraction commutes with time differentiation, $\frac{d}{dt}\operatorname{Re}\!\left\{\mathbf{X}e^{j\omega t}\right\} = \operatorname{Re}\!\left\{j\omega \mathbf{X}e^{j\omega t}\right\}$, and steady-state integration divides by $j\omega$, linear constant-coefficient differential equations collapse into complex linear algebraic equations.

In the phasor domain, the terminal voltage-to-current ratio $\mathbf{Z}(\omega) = \mathbf{V}/\mathbf{I}$ defines **complex impedance** (in $\Omega$), while its reciprocal $\mathbf{Y}(\omega) = 1/\mathbf{Z}(\omega) = G + jB$ defines **complex admittance** (in $\text{S} = \Omega^{-1}$):

- **Resistor ($R$):** $\mathbf{Z}_R = R$, $\mathbf{Y}_R = 1/R$ (voltage and current remain strictly in phase).
- **Inductor ($L$):** $\mathbf{Z}_L = j\omega L$, $\mathbf{Y}_L = \frac{1}{j\omega L} = -j\frac{1}{\omega L}$ (voltage leads current by $90^\circ$).
- **Capacitor ($C$):** $\mathbf{Z}_C = \frac{1}{j\omega C} = -j\frac{1}{\omega C}$, $\mathbf{Y}_C = j\omega C$ (current leads voltage by $90^\circ$).

Writing $\mathbf{Z} = R + jX$ separates the resistive real part $R = \operatorname{Re}\!\left\{\mathbf{Z}\right\}$ from **reactance** $X = \operatorname{Im}\!\left\{\mathbf{Z}\right\}$. Inductive reactance $X_L = \omega L > 0$ grows linearly with frequency, whereas capacitive reactance $X_C = -1/(\omega C) < 0$ shrinks in magnitude as frequency rises. In parallel topologies, summing admittances $\mathbf{Y}_{\text{eq}} = \sum_k \mathbf{Y}_k = G_{\text{eq}} + jB_{\text{eq}}$ is cleaner than inverting parallel impedances. Rationalizing $\mathbf{Y} = 1/(R + jX)$ yields

$$G = \frac{R}{R^2 + X^2}, \qquad B = -\frac{X}{R^2 + X^2}.$$

Observe the mandatory sign inversion in $B$: an inductive branch ($X > 0$) has **negative** susceptance ($B < 0$), and $G \neq 1/R$ whenever $X \neq 0$.

## 2. First-Principles Derivation: Matrix Formulation, AC Thévenin Equivalence, and Multi-Frequency RMS Superposition

### 2.1 Complex Phasor Nodal and Mesh Matrix Equations

Consider a connected lumped network with $N + 1$ nodes (selecting node $0$ as reference) and $b$ passive branches without mutual coupling. Let $\mathbf{A} \in \{-1, 0, +1\}^{N \times b}$ denote the reduced node-incidence matrix whose entry $A_{ik}$ is $+1$ if branch $k$ leaves node $i$, $-1$ if branch $k$ enters node $i$, and $0$ otherwise. Because Kirchhoff's laws are linear homogeneous constraints over the real numbers, they lift unchanged to complex phasors at frequency $\omega$:

$$\mathbf{A}\,\mathbf{I}_b = \mathbf{I}_s \quad (\text{KCL}), \qquad \mathbf{V}_b = \mathbf{A}^T \mathbf{V}_n \quad (\text{KVL}),$$

where $\mathbf{V}_n \in \mathbb{C}^N$ holds the non-reference node-voltage phasors, $\mathbf{I}_s \in \mathbb{C}^N$ collects independent nodal current-source injections, and $\mathbf{V}_b, \mathbf{I}_b \in \mathbb{C}^b$ denote branch voltage and current phasors. Each uncoupled passive branch obeys the complex Ohm's law $\mathbf{I}_b = \mathbf{Y}_b(\omega)\,\mathbf{V}_b$, where $\mathbf{Y}_b(\omega) = \operatorname{diag}\bigl(\mathbf{Y}_1(\omega), \dots, \mathbf{Y}_b(\omega)\bigr)$ is diagonal. Substituting KVL into the branch law and then into KCL eliminates branch variables directly:

$$\mathbf{Y}_n(\omega)\,\mathbf{V}_n = \mathbf{I}_s, \qquad \mathbf{Y}_n(\omega) \triangleq \mathbf{A}\,\mathbf{Y}_b(\omega)\,\mathbf{A}^T.$$

Two structural theorems follow immediately from this factorization:
1. **Complex Symmetry (Not Hermiticity):** Because $\mathbf{Y}_b(\omega)$ is diagonal (and remains symmetric even if reciprocal mutual couplings are included), taking the transpose without conjugation yields $\mathbf{Y}_n^T = \mathbf{A}\,\mathbf{Y}_b^T\,\mathbf{A}^T = \mathbf{Y}_n$. Notice carefully that $\mathbf{Y}_n$ is **complex symmetric** ($\mathbf{Y}_{ij} = \mathbf{Y}_{ji}$), *not* Hermitian ($\mathbf{Y}_n^\dagger \neq \mathbf{Y}_n$), because off-diagonal reactive admittances carry $+j$ or $-j$ signs rather than complex conjugates.
2. **Diagonal Construction and Dependent Sources:** Entry $Y_{n,ii}$ equals the sum of all branch admittances incident on node $i$, while off-diagonal entry $Y_{n,ij}$ ($i \neq j$) equals the negative sum of admittances directly bridging nodes $i$ and $j$. Introducing a voltage-controlled current source $g_m \mathbf{V}_c$ adds an asymmetric off-diagonal stamp to $\mathbf{Y}_n(\omega)$, breaking reciprocity ($\mathbf{Y}_n^T \neq \mathbf{Y}_n$).

Dually, for a planar network with $M$ independent meshes described by the mesh-incidence matrix $\mathbf{B} \in \{-1, 0, +1\}^{M \times b}$ satisfying $\mathbf{B}\,\mathbf{V}_b = \mathbf{V}_s$ and $\mathbf{I}_b = \mathbf{B}^T \mathbf{I}_m$, substituting $\mathbf{V}_b = \mathbf{Z}_b(\omega)\,\mathbf{I}_b$ produces the complex symmetric **mesh-impedance equation**:

$$\mathbf{Z}_m(\omega)\,\mathbf{I}_m = \mathbf{V}_s, \qquad \mathbf{Z}_m(\omega) \triangleq \mathbf{B}\,\mathbf{Z}_b(\omega)\,\mathbf{B}^T.$$

### 2.2 AC Thévenin and Norton Port Theorems with Frequency-Dependent $\mathbf{Z}_{\mathrm{Th}}(\omega)$

Expose a designated terminal pair $(a, b)$ from an arbitrary linear AC network operating at a single frequency $\omega$, and attach an arbitrary external load drawing port current $\mathbf{I}_{ab}$ out of terminal $a$. Replace the external load conceptually by an independent current source $\mathbf{I}_{\mathrm{ext}} = -\mathbf{I}_{ab}$ injected into terminal $a$ (leaving terminal $b$). Because the internal nodal matrix $\mathbf{Y}_n(\omega)$ is linear and nonsingular, applying complex superposition separates the port voltage $\mathbf{V}_{ab}$ into two contributions:

1. **Internal sources active, external port open ($\mathbf{I}_{ab} = 0$):** The resulting open-circuit terminal voltage defines the **Thévenin phasor voltage** $\mathbf{V}_{\mathrm{Th}}(\omega) \triangleq \mathbf{V}_{ab,\mathrm{oc}}(\omega)$.
2. **All internal independent sources deactivated ($\mathbf{I}_s = \mathbf{0}$, $\mathbf{V}_s = \mathbf{0}$), internal dependent sources retained, external current $-\mathbf{I}_{ab}$ injected:** Solving $\mathbf{Y}_n(\omega)\,\mathbf{V}_n^{(2)} = (-\mathbf{I}_{ab})\,\mathbf{e}_{ab}$ gives a port voltage linearly proportional to $-\mathbf{I}_{ab}$:
   $$\mathbf{V}_{ab}^{(2)} = -\mathbf{e}_{ab}^T \mathbf{Y}_n(\omega)^{-1} \mathbf{e}_{ab}\,\mathbf{I}_{ab} \triangleq -\mathbf{Z}_{\mathrm{Th}}(\omega)\,\mathbf{I}_{ab},$$
   where $\mathbf{e}_{ab}$ has $+1$ at node $a$ and $-1$ at node $b$.

Summing both solutions proves the exact **AC Thévenin terminal law** and its dual **AC Norton form** ($\mathbf{I}_N = \mathbf{V}_{\mathrm{Th}}/\mathbf{Z}_{\mathrm{Th}} = \mathbf{I}_{\mathrm{sc}}$):

$$\mathbf{V}_{ab} = \mathbf{V}_{\mathrm{Th}}(\omega) - \mathbf{Z}_{\mathrm{Th}}(\omega)\,\mathbf{I}_{ab}, \qquad \mathbf{I}_{ab} = \mathbf{I}_N(\omega) - \mathbf{Y}_{\mathrm{Th}}(\omega)\,\mathbf{V}_{ab}.$$

Crucially, because $\mathbf{Y}_n(\omega)$ depends explicitly on $j\omega$, **both $\mathbf{V}_{\mathrm{Th}}(\omega)$ and $\mathbf{Z}_{\mathrm{Th}}(\omega)$ are valid strictly at the single evaluation frequency $\omega$**. Even if $\mathbf{Z}_{\mathrm{Th}}(\omega_1) = 4.146 + j2.683\ \Omega$ appears equivalent to a single resistor in series with a $2.683\text{ mH}$ inductor at $\omega_1 = 1000\text{ rad/s}$, evaluating the original network at $\omega_2 = 2000\text{ rad/s}$ changes both its resistive real part $R_{\mathrm{Th}}(\omega)$ and its reactance $X_{\mathrm{Th}}(\omega)$ whenever parallel reactive paths exist. When dependent sources are present, $\mathbf{Z}_{\mathrm{Th}}(\omega)$ cannot be found by series-parallel reduction alone and must be extracted via $\mathbf{Z}_{\mathrm{Th}} = \mathbf{V}_{\mathrm{oc}}/\mathbf{I}_{\mathrm{sc}}$ or a test-source ratio $\mathbf{V}_t/\mathbf{I}_t$; moreover, active feedback can make $\operatorname{Re}\!\left\{\mathbf{Z}_{\mathrm{Th}}(\omega)\right\} < 0$ (negative driving-point resistance).

### 2.3 Multi-Frequency Superposition and Orthogonal RMS Summation

Suppose a linear $RLC$ network is driven simultaneously by a DC source $V_0$ and $K$ sinusoidal sources at distinct angular frequencies $\omega_1, \dots, \omega_K > 0$ ($\omega_j \neq \omega_k$ for $j \neq k$). Because the differential operator $\mathcal{D}$ of an LTI circuit is linear, the exact steady-state branch voltage is the **time-domain sum** of partial responses computed separately at each frequency:

$$v(t) = V_0 + \sum_{k=1}^{K} V_{k,m}\cos(\omega_k t + \phi_k), \qquad \mathbf{V}_k = \mathbf{H}(j\omega_k)\,\mathbf{X}_k.$$

Adding complex phasors $\mathbf{V}_1 + \mathbf{V}_2$ directly is mathematically meaningless because the suppressed rotating carriers $e^{j\omega_1 t}$ and $e^{j\omega_2 t}$ spin at different angular rates. To compute the **effective (RMS) value** $V_{\mathrm{rms}} = \sqrt{\lim_{T\to\infty}\frac{1}{T}\int_0^T v^2(t)\,dt}$, expand the square of $v(t)$:

$$v^2(t) = V_0^2 + \sum_{k=1}^{K} V_{k,m}^2 \cos^2(\omega_k t + \phi_k) + 2 V_0 \sum_{k=1}^{K} V_{k,m}\cos(\omega_k t + \phi_k) + \sum_{j \neq k} V_{j,m} V_{k,m}\cos(\omega_j t + \phi_j)\cos(\omega_k t + \phi_k).$$

Applying the product-to-sum identity $\cos\alpha\cos\beta = \frac{1}{2}\cos(\alpha - \beta) + \frac{1}{2}\cos(\alpha + \beta)$ shows that every cross term oscillates at nonzero beat frequencies $|\omega_j \pm \omega_k| > 0$, whose long-time average vanishes identically:

$$\lim_{T\to\infty}\frac{1}{T}\int_0^T \cos\!\bigl((\omega_j \pm \omega_k)t + \phi_j \pm \phi_k\bigr)\,dt = 0 \qquad (\omega_j \neq \omega_k).$$

Meanwhile, each self-term satisfies $\frac{1}{T}\int_0^T \cos^2(\omega_k t + \phi_k)\,dt = \frac{1}{2}$, so $V_{k,\mathrm{rms}} = V_{k,m}/\sqrt{2}$, proving the **orthogonal multi-frequency RMS theorem**:

$$V_{\mathrm{rms}} = \sqrt{V_0^2 + \sum_{k=1}^{K} V_{k,\mathrm{rms}}^2} = \sqrt{V_0^2 + \frac{1}{2}\sum_{k=1}^{K} V_{k,m}^2}.$$

Consequently, distinct frequencies add in **quadrature** (root-sum-square) for RMS amplitude and resistive average power $P = V_{\mathrm{rms}}^2/R$, independent of their relative phase angles $\phi_k$! By contrast, two sources at the *same* frequency ($\omega_1 = \omega_2$) retain a non-zero cross term $2 V_{1,\mathrm{rms}} V_{2,\mathrm{rms}}\cos(\phi_1 - \phi_2)$ and **must** be added as complex phasors before computing RMS amplitude or power.

## 3. Quantitative Scaling & Regime Comparison Table

| Circuit Operating Regime | Dominant Impedance / Admittance Behavior | Phase Angle $\theta = \angle \mathbf{Z}$ | Frequency Scaling of $|\mathbf{Z}(\omega)|$ | Diagnostic Signature & Modeling Pitfall |
| --- | --- | --- | --- | --- |
| DC / quasi-static ($\omega \to 0$) | $Z_L \to 0$ (short), $Z_C \to \infty$ (open) | $0^\circ$ (purely resistive) | Constant $R_{\mathrm{dc}}$ | Series capacitors block DC; parallel inductors short DC sources |
| Low-frequency inductive ($\omega L \gg R$, no $C$) | $\mathbf{Z} \approx R + j\omega L$; $B < 0$ | $\to +90^\circ$ ($V$ leads $I$) | $\propto \omega^{+1}$ | Series $R$ sets low-$\omega$ floor; $G = R/(R^2+\omega^2 L^2) \propto \omega^{-2}$ |
| High-frequency capacitive ($1/(\omega C) \gg R$) | $\mathbf{Z} \approx R - j/(\omega C)$; $B > 0$ | $\to -90^\circ$ ($I$ leads $V$) | $\propto \omega^{-1}$ | Parallel admittance $\mathbf{Y} = 1/R + j\omega C$ grows linearly with $\omega$ |
| Single-frequency cancellation ($X_L + X_C = 0$) | $\operatorname{Im}\!\left\{\mathbf{Z}(\omega_0)\right\} = 0$ | $0^\circ$ at $\omega = \omega_0$ | Local minimum (series) or maximum (parallel) | $\mathbf{Z}_{\mathrm{Th}}(\omega_0)$ looks resistive only at $\omega_0$, not across broadband tones |
| Multi-tone excitation ($\omega_1 \neq \omega_2$) | Independent $\mathbf{Y}_n(\omega_1)$, $\mathbf{Y}_n(\omega_2)$ | Defined per tone only | Each tone sees distinct $|\mathbf{H}(j\omega_k)|$ | Adding phasors directly fails; RMS sums in quadrature $\sqrt{\sum V_{k,\mathrm{rms}}^2}$ |

## 4. Worked Example: AC Thévenin Reduction at $\omega = 1000\text{ rad/s}$

Consider a synthetic source $\mathbf{V}_s = 24.0\angle 0^\circ\text{ V}$ at $\omega = 1000\text{ rad/s}$ driving a series branch $\mathbf{Z}_s = 3.0 + j4.0\ \Omega$ connected to a shunt branch $\mathbf{Z}_p = 10.0 - j10.0\ \Omega$ across open output terminals $(a, b)$:

1. **Open-circuit Thévenin voltage $\mathbf{V}_{\mathrm{Th}}$:** By complex voltage division,
   $$\mathbf{V}_{\mathrm{Th}} = \mathbf{V}_s \frac{\mathbf{Z}_p}{\mathbf{Z}_s + \mathbf{Z}_p} = 24.0\,\frac{10.0 - j10.0}{13.0 - j6.0} = 24.0\,\frac{14.1421\angle -45^\circ}{14.3178\angle -24.775^\circ} = 23.71\angle -20.22^\circ\text{ V}.$$
2. **Thévenin impedance $\mathbf{Z}_{\mathrm{Th}}$:** Deactivating $\mathbf{V}_s$ places $\mathbf{Z}_s$ in parallel with $\mathbf{Z}_p$:
   $$\mathbf{Z}_{\mathrm{Th}} = \frac{(3.0 + j4.0)(10.0 - j10.0)}{13.0 - j6.0} = \frac{70.0 + j10.0}{13.0 - j6.0} = \frac{(70 + j10)(13 + j6)}{169 + 36} = \frac{850 + j550}{205} = 4.146 + j2.683\ \Omega,$$
   with magnitude $|\mathbf{Z}_{\mathrm{Th}}| = 4.939\ \Omega$ and inductive phase $+32.91^\circ$.
3. **Frequency-dependence check:** Although $\mathbf{Z}_s$ represents $R_s = 3.0\ \Omega$ in series with $L_s = 4.0\text{ mH}$ and $\mathbf{Z}_p$ represents $R_p = 10.0\ \Omega$ in series with $C_p = 100\ \mu\text{F}$ at $\omega = 1000\text{ rad/s}$, doubling frequency to $2000\text{ rad/s}$ changes $\mathbf{Z}_s \to 3 + j8\ \Omega$ and $\mathbf{Z}_p \to 10 - j5\ \Omega$, shifting $\mathbf{Z}_{\mathrm{Th}}$ to $4.843 + j2.559\ \Omega$—confirming that $R_{\mathrm{Th}}(\omega)$ is frequency-dependent rather than constant.

## 5. Model Breakdown & Bench Confounders

1. **Unsettled Switching Transients:** Phasor algebra solves strictly for the particular sinusoidal steady state after $t \gg \tau_{\mathrm{max}}$; probing a high-$Q$ $RLC$ bench network too soon after turning on a signal generator contaminates measured amplitude and phase with decaying natural oscillations.
2. **Non-Linearity and Harmonic Generation:** Diode bridges, saturating ferromagnetic cores, and clipping op-amps generate harmonics ($2\omega, 3\omega, \dots$) from a single sinusoidal input, invalidating $\mathbf{Z}(\omega) = \mathbf{V}/\mathbf{I}$ and breaking linear superposition across sources.
3. **Oscilloscope Probe Loading and Ground Loops:** A standard $10\times$ bench probe adds roughly $10\text{ M}\Omega \parallel 12\text{ pF}$ across the measured node; at megahertz frequencies its capacitive reactance ($X_C \approx -1.3\text{ k}\Omega$ at $10\text{ MHz}$) detunes high-impedance nodes, while connecting two grounded probe clips across ungrounded components shorts part of the network.
4. **Distributed Electrically Large Interconnects:** Lumped KCL/KVL requires physical loop dimensions $\ell \ll \lambda = c / f$; once wire lengths exceed roughly $\lambda/20$, phase retardation and standing waves require transmission-line models rather than lumped phasor nodes.

All circuits and numerical examples in this module are original synthetic teaching models carrying no utility-grid protection, industrial wiring certification, or biomedical device safety claims.
