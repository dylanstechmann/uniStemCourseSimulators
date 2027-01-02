# Unbalanced Three-Phase Systems and Sequence-Network Load Flow with Neutral Shift

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.4.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Why Balanced Per-Phase Analysis Breaks Down

Balanced three-phase calculations treat every phase as an identical single-phase circuit shifted by $\pm 120^\circ$. Real distribution feeders and facility microgrids depart from that symmetry through single-phase taps, unequal phase loading, open conductors, delta-wye transformer coupling, and triplen harmonic currents. When phase currents no longer sum to zero, current returns through the neutral conductor (or earth), and the neutral point of a wye-connected load shifts away from the source neutral. That **neutral displacement** redistributes phase-to-neutral voltages: one phase rises above nominal while another sags, even when line-to-line source voltages remain nearly balanced. Fortescue's **symmetrical components** decompose the unbalanced network into three decoupled sequence networks, after which the phase and neutral quantities can be reconstructed algebraically. This reading develops the sequence-impedance relations, neutral-shift arithmetic, and bounded conductor/voltage screening used in synthetic unbalanced load-flow studies.

## 2. First-Principles Derivation

### 2.1 Fortescue Symmetrical Components and Zero-Sequence Current

Define the $120^\circ$ rotation operator $a = e^{j120^\circ} = -\frac{1}{2} + j\frac{\sqrt{3}}{2}$, which satisfies $a^3 = 1$ and $1 + a + a^2 = 0$. Any unbalanced phase-current triplet $\mathbf{I}_{abc} = [I_a, I_b, I_c]^T$ decomposes into zero-sequence ($I_{a0}$, co-phasal in all phases), positive-sequence ($I_{a1}$, $abc$ rotation), and negative-sequence ($I_{a2}$, $acb$ rotation) components:

$$\mathbf{I}_{abc} = \mathbf{A}\,\mathbf{I}_{012}, \qquad \mathbf{A} = \begin{bmatrix} 1 & 1 & 1 \\ 1 & a^2 & a \\ 1 & a & a^2 \end{bmatrix}, \qquad \mathbf{I}_{012} = \mathbf{A}^{-1}\mathbf{I}_{abc} = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & a & a^2 \\ 1 & a^2 & a \end{bmatrix}\begin{bmatrix} I_a \\ I_b \\ I_c \end{bmatrix}.$$

Reading the first row of $\mathbf{A}^{-1}$ gives the exact **zero-sequence current** and its relation to neutral return current:

$$I_{a0} = \frac{1}{3}(I_a + I_b + I_c), \qquad I_N = -(I_a + I_b + I_c) = -3 I_{a0}, \qquad |I_N| = 3|I_{a0}|.$$

Thus zero-sequence current exists only when a neutral or earth return path carries the co-phasal phase sum. An ungrounded wye load, a three-wire delta winding, or a neutral conductor opened by a blown fuse blocks $I_{a0}$ and forces the neutral potential to float. The positive- and negative-sequence currents are recovered from the second and third rows of $\mathbf{A}^{-1}$ by applying the $a$ and $a^2$ phase rotations before summing and dividing by three.

### 2.2 Phase Impedance Matrix and Sequence Impedances

For a transposed three-phase line or cable with equal self-impedance $Z_s$ per phase and equal mutual impedance $Z_m$ between phases, the phase-domain voltage-drop relation is $\Delta\mathbf{V}_{abc} = \mathbf{Z}_{abc}\mathbf{I}_{abc}$ with diagonal entries $Z_s$ and off-diagonal entries $Z_m$. Applying the similarity transform $\mathbf{Z}_{012} = \mathbf{A}^{-1}\mathbf{Z}_{abc}\mathbf{A}$ diagonalizes the matrix because the row sums of $\mathbf{A}$ project onto the co-phasal zero-sequence direction while the remaining orthogonal directions see only the difference between self and mutual terms:

$$\mathbf{Z}_{012} = \operatorname{diag}(Z_0, Z_1, Z_2), \qquad Z_0 = Z_s + 2 Z_m, \qquad Z_1 = Z_2 = Z_s - Z_m.$$

Mutual coupling therefore disappears in the sequence domain. Zero-sequence impedance $Z_0$ includes the ground-return path and is normally larger than $Z_1$; the ratio $Z_0/Z_1$ strongly shapes single-line-to-ground fault current and neutral voltage rise. In a fully transposed balanced network the three sequence networks are independent everywhere except at the unbalanced point, where boundary conditions reconnect them.

### 2.3 Neutral Displacement Arithmetic in a Four-Wire Wye Feeder

Consider a four-wire wye source with phase-to-neutral EMFs $E_a, E_b, E_c$ feeding unbalanced wye load admittances $Y_a = 1/Z_a$, $Y_b = 1/Z_b$, $Y_c = 1/Z_c$ and a neutral return impedance $Z_n$ ($Y_n = 1/Z_n$). KCL at the load neutral node $n$ requires the sum of currents entering the neutral to vanish:

$$Y_a(E_a - V_n) + Y_b(E_b - V_n) + Y_c(E_c - V_n) + Y_n(0 - V_n) = 0 \implies V_n = \frac{Y_a E_a + Y_b E_b + Y_c E_c}{Y_a + Y_b + Y_c + Y_n}.$$

For a current-driven synthetic load model where the unbalanced phase currents are specified directly, the neutral current is $I_N = -(I_a + I_b + I_c)$ and the neutral displacement magnitude is $|V_n| = |I_N|\,|Z_n|$. Each load phase-to-neutral voltage is then $V_{a,n} = E_a - V_n$, and phase-voltage rise or sag follows from the complex vector difference. Screening is bounded by two simple inequalities: the neutral conductor must satisfy $|I_N| \le I_{N,\text{amp}}$ and the neutral displacement must satisfy $|V_n| \le \Delta V_{\max}$, which yields the maximum allowable neutral impedance

$$Z_{n,\max} = \frac{\Delta V_{\max}}{|I_N|} \qquad \text{for purely resistive neutral return or magnitude screening.}$$

## 3. Quantitative Scaling & Regime Comparison

| Unbalanced Regime | Dominant Sequence Content | Neutral Current $I_N / I_1$ | Typical Screening Concern |
| --- | --- | --- | --- |
| Balanced positive-sequence load | $I_1$ only | $\approx 0$ | Balanced voltage drop and thermal loading |
| Moderate single-phase imbalance | $I_1$ plus $I_2$, small $I_0$ | $0.1\text{–}0.4$ | Phase-voltage spread and negative-sequence motor heating |
| Open phase or blown neutral fuse | Strong $I_2$ and floating neutral | Path-dependent | Lost neutral causes large phase-voltage shift across loads |
| Four-wire nonlinear/triplen load | Triplen zero-sequence $I_3, I_9$ | Up to $\sim 1.5$ (triplen sum) | Neutral ampacity and neutral displacement |
| Grounded SLG fault | $I_1 = I_2 = I_0$ at fault | Determined by $Z_0$ | Ground-return impedance and touch voltage |

## 4. Worked Example: Neutral Shift and Sequence Impedance (`SynthUnbal-16`)

Consider a synthetic $480.0\text{ V}$ line-to-line ($V_{\text{LN}} = 277.13\text{ V}$), $60\text{ Hz}$ four-wire feeder `SynthUnbal-16` carrying unbalanced phase currents $I_a = 60.0\angle 0^\circ\text{ A}$, $I_b = 40.0\angle-120^\circ\text{ A}$, and $I_c = 20.0\angle 120^\circ\text{ A}$ through neutral impedance $Z_n = 0.75\ \Omega$. The line has self-impedance $Z_s = 0.30 + j0.80\ \Omega$ and mutual impedance $Z_m = 0.05 + j0.30\ \Omega$.

1. **Neutral current and zero-sequence current:** Summing the phasors gives
   $$I_a + I_b + I_c = 30.00 - j17.32\text{ A}, \qquad |I_N| = |I_a + I_b + I_c| = 34.64\text{ A}, \qquad |I_{a0}| = \frac{34.64}{3} = 11.55\text{ A}.$$
2. **Neutral displacement and phase-a load voltage:** With $Z_n = 0.75\ \Omega$, the neutral shift magnitude is
   $$|V_n| = |I_N|\,Z_n = 34.64 \times 0.75 = 25.98\text{ V}.$$
   The complex shift is $V_n = (22.50 - j12.99)\text{ V}$, so the phase-a load voltage magnitude becomes
   $$|V_{a,n}| = |277.13 - (22.50 - j12.99)| = |254.63 + j12.99| = 254.96\text{ V}.$$
3. **Sequence impedances:** From the self and mutual terms,
   $$Z_0 = Z_s + 2Z_m = (0.30 + 2\times 0.05) + j(0.80 + 2\times 0.30) = 0.40 + j1.40\ \Omega, \quad |Z_0| = 1.456\ \Omega,$$
   $$Z_1 = Z_2 = Z_s - Z_m = (0.30 - 0.05) + j(0.80 - 0.30) = 0.25 + j0.50\ \Omega, \quad |Z_1| = 0.559\ \Omega.$$
4. **Bounded neutral voltage screening:** If the allowable neutral displacement is $\Delta V_{\max} = 20.0\text{ V}$, the neutral impedance ceiling is
   $$Z_{n,\max} = \frac{20.0}{34.64} = 0.577\ \Omega.$$
   The assumed $0.75\ \Omega$ neutral therefore exceeds the synthetic voltage bound and would require a larger neutral conductor or reduced phase imbalance.

## 5. Model Breakdown & Engineering Confounders

- **Shared neutral and triplen harmonics:** In a four-wire feeder serving single-phase rectifiers, triplen harmonics add constructively in the neutral, so the neutral current can exceed the fundamental phase current even when fundamental currents look balanced. Neutral ampacity screening must use the full RMS waveform rather than the fundamental phasor sum alone.
- **Transposition and geometry:** Real overhead lines and cables are not perfectly transposed, so $Z_{abc}$ is not symmetric-circulant; sequence networks become mutually coupled and phase-domain load-flow matrices are required for precise studies.
- **Load admittance nonlinearity:** Constant-power and converter loads do not behave as linear admittances, so the neutral displacement equation is only an initial linearized screening estimate; iterative phase-domain Newton-Raphson solves are needed when impedance magnitudes are small.
- **Grounding and fault coupling:** Neutral impedance and earth-return impedance share grounding electrodes and soil paths, and a single unbalanced fault reconnects the sequence networks at the fault point. Treating neutral shift and fault current as independent calculations can mask overvoltage or relay-sensitivity interactions.
- **Measurement limits:** Current and voltage transformers have finite phase-angle error under unbalanced and harmonic conditions, so instrument readings may distort the inferred $I_0$ and $I_2$ components.

All network parameters, phasors, and bounds are synthetic teaching values with no electrical licensing, utility interconnection approval, protective-device setting authorization, or energized field-testing procedure.
