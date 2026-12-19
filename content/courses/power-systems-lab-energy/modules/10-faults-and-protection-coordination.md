# Symmetrical Faults, Sequence Networks, and Overcurrent Coordination

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Short-Circuit Hazards and Sequence Decomposition

Short-circuit faults expose conductors, transformers, and switchgear to intense electromagnetic bracing forces ($\propto I_{\text{peak}}^2$) and adiabatic thermal energy ($I^2 t$). While bolted balanced three-phase faults can be analyzed directly on a single-phase positive-sequence equivalent circuit, over $70\text{–}85\%$ of real network faults are unbalanced—most commonly single-line-to-ground (SLG) faults. Fortescue's **symmetrical components** theorem transforms coupled unbalanced three-phase networks into three decoupled sequence networks ($0, 1, 2$) whose interconnections enforce exact fault boundary conditions.

## 2. First-Principles Derivation

### 2.1 Fortescue Transformation Matrix ($\mathbf{A}$) and Impedance Diagonalization

Define the $120^\circ$ complex rotation operator $a = e^{j120^\circ} = -\frac{1}{2} + j\frac{\sqrt{3}}{2}$, satisfying $a^2 = e^{j240^\circ} = a^*$, $a^3 = 1$, and $1 + a + a^2 = 0$. Fortescue expresses any unbalanced three-phase phasor triplet $\mathbf{I}_{abc} = [I_a, I_b, I_c]^T$ as a linear combination of zero-sequence ($I_{a0}$, co-phasal across $a, b, c$), positive-sequence ($I_{a1}$, $abc$ order), and negative-sequence ($I_{a2}$, $acb$ reversed order) components $\mathbf{I}_{012} = [I_{a0}, I_{a1}, I_{a2}]^T$:

$$\mathbf{I}_{abc} = \mathbf{A}\,\mathbf{I}_{012}, \qquad \mathbf{A} = \begin{bmatrix} 1 & 1 & 1 \\ 1 & a^2 & a \\ 1 & a & a^2 \end{bmatrix}, \qquad \mathbf{A}^{-1} = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & a & a^2 \\ 1 & a^2 & a \end{bmatrix}.$$

Direct multiplication verifies $\mathbf{A}^{-1}\mathbf{A} = \mathbf{I}_3$ because diagonal entries evaluate to $\frac{1}{3}(1 + 1 + 1) = 1$ while off-diagonal entries vanish via $\frac{1}{3}(1 + a + a^2) = 0$. Notice from row 1 of $\mathbf{A}^{-1}$ that $I_{a0} = \frac{1}{3}(I_a + I_b + I_c) = \frac{1}{3} I_N$: zero-sequence current flows if and only if a neutral or ground return path exists (blocked by ungrounded wye or delta winding connections).

To prove why symmetrical components decouple balanced networks, consider a transposed three-phase line with equal self-impedances $Z_s$ and equal mutual impedances $Z_m$ ($\mathbf{Z}_{abc}$ has $Z_s$ on the diagonal and $Z_m$ off-diagonal). Applying the similarity transformation $\mathbf{Z}_{012} = \mathbf{A}^{-1}\mathbf{Z}_{abc}\mathbf{A}$ yields a strictly diagonal matrix:

$$\mathbf{Z}_{012} = \begin{bmatrix} Z_s + 2 Z_m & 0 & 0 \\ 0 & Z_s - Z_m & 0 \\ 0 & 0 & Z_s - Z_m \end{bmatrix} = \operatorname{diag}(Z_0,\, Z_1,\, Z_2).$$

Because mutual coupling vanishes in the $012$ basis, the positive-, negative-, and zero-sequence networks operate completely independently everywhere except at the fault point!

### 2.2 Sequence Network Solutions for Three-Phase, SLG, and Line-to-Line Faults

Represent the linear pre-fault grid seen from the faulted bus by three decoupled sequence Thévenin equivalents: positive-sequence source $V_f$ behind $Z_1$ (synchronous/GFM internal EMF), and passive impedances $Z_2$ and $Z_0$ (since balanced generators induce only positive-sequence EMF):

$$V_{a1} = V_f - Z_1 I_{a1}, \qquad V_{a2} = -Z_2 I_{a2}, \qquad V_{a0} = -Z_0 I_{a0}.$$

1. **Bolted three-phase symmetrical fault ($V_a = V_b = V_c = 0$):** Transforming gives $V_{a0} = V_{a1} = V_{a2} = 0$, so $I_{a0} = I_{a2} = 0$ and only the positive-sequence circuit conducts:

$$I_{\text{sc},3\phi,\text{pu}} = I_{a1} = \frac{V_f}{Z_1}, \qquad S_{\text{sc},3\phi} = \frac{|V_f|^2 S_{\text{base}}}{|Z_1|}, \qquad I_{\text{sc},3\phi} = |I_{\text{sc},3\phi,\text{pu}}|\cdot\frac{S_{\text{base}}}{\sqrt{3}\,V_{\text{base}}}.$$

2. **Single-line-to-ground (SLG) fault on phase $a$ through fault impedance $Z_f$:** Physical boundary conditions are $I_b = 0$, $I_c = 0$, and $V_a = Z_f I_a$. Applying $\mathbf{A}^{-1}$ to $[I_a, 0, 0]^T$ proves all three sequence currents are identical:

$$I_{a0} = I_{a1} = I_{a2} = \frac{1}{3} I_a.$$

   Substituting $V_a = V_{a0} + V_{a1} + V_{a2} = Z_f (3 I_{a1})$ into the sequence Thévenin equations connects the three networks strictly in series:

$$V_f - (Z_1 + Z_2 + Z_0) I_{a1} = 3 Z_f I_{a1} \implies I_{a1} = \frac{V_f}{Z_1 + Z_2 + Z_0 + 3 Z_f}, \qquad I_{a,\text{SLG}} = \frac{3 V_f}{Z_1 + Z_2 + Z_0 + 3 Z_f}.$$

   Notice two crucial consequences: first, fault impedance enters multiplied by $3$ ($3 Z_f$), and when $Z_f$ is resistive while $Z_{1,2,0}$ are inductive, the denominator magnitude must be computed as a complex modulus $|(3 R_f) + j(X_1 + X_2 + X_0)|$; second, when $Z_2 = Z_1$, comparing $|I_{a,\text{SLG}}|$ to $|I_{\text{sc},3\phi}|$ proves an SLG fault *exceeds* a bolted three-phase fault whenever $|2 Z_1 + Z_0 + 3 Z_f| < 3 |Z_1|$ (for purely reactive bolted faults, whenever $X_0 < X_1$, common near solidly grounded $\Delta\text{--}Y_g$ transformers).
3. **Bolted line-to-line (LL) fault ($I_a = 0, I_b = -I_c, V_b = V_c$):** Gives $I_{a0} = 0$, $I_{a1} = -I_{a2} = V_f/(Z_1 + Z_2)$, so $|I_{b,\text{LL}}| = \sqrt{3}\,|I_{a1}| = \frac{\sqrt{3}}{2}|I_{\text{sc},3\phi}| \approx 0.866\,|I_{\text{sc},3\phi}|$ when $Z_1 = Z_2$.

### 2.3 Inverse-Time Overcurrent Relay Coordination Time Interval (CTI)

Protective breakers must satisfy both interrupting duty ($I_{\text{brk}} \ge I_{\text{sc,max}}$) and conductor adiabatic thermal withstand ($I_{\text{sc}}^2 t_{\text{clear}} \le K_{\text{cond}}^2 A_{\text{cond}}^2$). Selective radial protection uses standardized inverse-time overcurrent relays whose trip time shrinks smoothly with pickup multiple $M = I_f / I_{\text{pickup}} > 1$:

$$t_{\text{trip}}(M) = \text{TDS}\left(\frac{A}{M^p - 1} + B\right) \quad [\text{s}],$$

where $\text{TDS}$ is the Time Dial Setting and $(A, p, B)$ define curve family (IEC Standard Inverse: $A = 0.14, p = 0.02, B = 0$; IEEE Very Inverse: $A = 19.61, p = 2.0, B = 0.491$). Because inverse curves flatten at high current, the tightest coordination margin between downstream primary relay `R1` and upstream backup relay `R2` typically occurs at the maximum fault current $I_{f,\max}$ seen by both relays. Enforcing $\text{CTI} = t_2(I_{f,\max}) - t_1(I_{f,\max}) \ge \text{CTI}_{\min}$ (typically $0.20\text{–}0.35\text{ s}$ for breaker opening, CT error, and overtravel) yields the exact minimum upstream time dial:

$$\text{TDS}_{2,\min} = \frac{t_1(I_{f,\max}) + \text{CTI}_{\min}}{\dfrac{A}{M_2(I_{f,\max})^p - 1} + B}.$$

## 3. Quantitative Scaling & Regime Comparison

| Fault Type / Protection Regime | Sequence Network Connection | Current Scaling (for $Z_1 = Z_2$, $Z_f = 0$) | Zero-Sequence Involved? | Primary Protection Implication |
| --- | --- | --- | --- | --- |
| Bolted 3-phase ($3\phi$) | Positive ($1$) only | $I_{3\phi} = V_f / Z_1$ | No | Standard benchmark for switchgear MVA rating |
| Bolted SLG ($Z_0 < Z_1$) | $1 + 2 + 0$ in series | $I_{\text{SLG}} > I_{3\phi}$ (up to $1.5\,I_{3\phi}$) | Yes (ground return) | Can govern peak ground-bus bracing near $\Delta\text{--}Y_g$ |
| Resistive SLG ($Z_f > 0$) | $1 + 2 + 0 + 3 Z_f$ in series | Complex modulus suppresses $I_{\text{SLG}}$ | Yes ($3 Z_f$ damping) | May fall below phase pickup; needs ground relay ($51\text{N}$) |
| Bolted line-to-line (LL) | $1$ and $2$ in parallel | $I_{\text{LL}} = \frac{\sqrt{3}}{2} I_{3\phi} \approx 0.866\,I_{3\phi}$ | No | Sets minimum phase-fault sensitivity check |
| Inverter-dominated island | Current-limited ($\sim 1.2\text{ pu}$) | $5\times\text{–}8\times$ lower than sync grid | Depends on grounding xfmr | Inverse-time $M$ drops too low; requires voltage-restrained or differential relays |

## 4. Worked Example: Fault Current and Relay CTI (`SynthFault-10`)

Consider synthetic $13.8\text{ kV}$ bus `SynthFault-10` on $S_{\text{base}} = 50.0\text{ MVA}$ ($I_{\text{base}} = 50{,}000 / (\sqrt{3}\times 13.8) = 2091.8\text{ A}$) with purely reactive $X_{1,\text{th}} = X_{2,\text{th}} = 0.200\text{ pu}$ and $X_{0,\text{th}} = 0.125\text{ pu}$.

1. **Bolted 3-phase and SLG fault magnitudes:**
   $$S_{\text{sc},3\phi} = \frac{50.0}{0.200} = 250.0\text{ MVA}, \qquad I_{\text{sc},3\phi} = \frac{1.00}{0.200} \times 2091.8 = 10{,}459\text{ A}.$$
   For bolted SLG ($Z_f = 0$), $X_\Sigma = 0.200 + 0.200 + 0.125 = 0.525\text{ pu}$, so $I_{\text{SLG}} = (3.00 / 0.525) \times 2091.8 = 11{,}953\text{ A}$ ($14.3\%$ higher than $I_{\text{sc},3\phi}$ because $X_0 < X_1$).
2. **Relay coordination at $I_f = 3000\text{ A}$ using IEC Standard Inverse $t = \text{TDS}\frac{0.14}{M^{0.02}-1}$:**
   Downstream relay `R1` ($I_{\text{pickup}} = 300\text{ A}, M_1 = 10.0, \text{TDS}_1 = 0.15$) trips in $t_1 = 0.15 \times \frac{0.14}{10^{0.02} - 1} = 0.4455\text{ s}$. Upstream relay `R2` ($I_{\text{pickup}} = 500\text{ A}, M_2 = 6.0, \text{TDS}_2 = 0.30$) trips in $t_2 = 0.30 \times \frac{0.14}{6^{0.02} - 1} = 1.1510\text{ s}$, maintaining $\text{CTI} = 1.1510 - 0.4455 = 0.7055\text{ s}$ (well above a $0.30\text{ s}$ target).

## 5. Model Breakdown & Engineering Confounders

- **Inverter fault-current saturation:** Power-electronic inverters clamp short-circuit current to $1.1\text{–}1.5\text{ pu}$ within milliseconds rather than behaving as constant voltage behind $X_d''$; an islanded microgrid fed solely by inverters can fail to push standard overcurrent relays above $M = 2$, causing sluggish or missed tripping.
- **Asymmetrical DC offset and subtransient decay:** Fault initiation near a voltage zero injects a decaying exponential DC offset $I_{\text{dc}} e^{-t/\tau}$ ($\tau = L/R$), lifting first-cycle peak current up to $\sim 1.8\sqrt{2}\,I_{\text{sym}}$ while generator reactance transitions dynamically from $X_d'' \to X_d' \to X_d$.
- **Current transformer (CT) core saturation:** High $X/R$ DC offsets can saturate relay CT magnetic cores, distorting secondary waveforms and delaying or blinding overcurrent relays precisely during severe close-in faults.
- **Bidirectional DER fault infeed ("sympathetic tripping" and blinding):** Distributed PV/storage connected mid-feeder injects fault current in parallel with the substation, reducing upstream relay current (blinding) or triggering reverse-flow trips on healthy adjacent feeders unless directional ($67$) elements are applied.

All fault values are synthetic teaching inputs with no relay-setting authorization, electrical licensing, arc-flash PPE specification, or breaker commissioning instruction.
