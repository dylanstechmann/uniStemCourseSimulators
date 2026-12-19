# Ideal Transformers, Impedance Reflection, and Multi-Winding / Autotransformer Matching

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Derivation of the Ideal Transformer as the $k \to 1$, $L \to \infty$ Limit

Start with the linear coupled-coil phasor equations $\mathbf{V}_1 = j\omega L_1 \mathbf{I}_1 + j\omega M \mathbf{I}_2$ and $\mathbf{V}_2 = j\omega M \mathbf{I}_1 + j\omega L_2 \mathbf{I}_2$ (both currents entering dotted terminals). In the **ideal transformer** limit:
1. Unity coupling ($k = 1$, zero leakage flux): $M = \sqrt{L_1 L_2}$, and $\sqrt{L_2/L_1} = N_2 / N_1 = n$ (turns ratio).
2. Infinite magnetizing inductance ($L_1, L_2 \to \infty$ at fixed ratio $n$), driving magnetizing current $\mathbf{I}_m = \mathbf{I}_1 + n\mathbf{I}_2 \to 0$.

Taking the ratio and enforcing zero magnetizing MMF yields the instantaneous (and phasor) ideal-transformer terminal laws:

$$\frac{v_2(t)}{v_1(t)} = \pm\frac{N_2}{N_1} = \pm n, \qquad \frac{i_2(t)}{i_1(t)} = \mp\frac{N_1}{N_2} = \mp\frac{1}{n},$$

where the voltage ratio takes $+n$ if both $v_1$ and $v_2$ have their $+$ reference marks at dotted terminals (else $-n$), and the current ratio takes $-1/n$ if both $i_1$ and $i_2$ enter dotted terminals (else $+1/n$ when one enters and one leaves). Consequently, instantaneous power into port 1 equals instantaneous power out of port 2: $v_1 i_1 + v_2 i_2 = 0$ (zero stored energy, zero dissipation). Notice also that an ideal transformer **blocks DC**: a constant flux produces zero $d\Phi/dt$ and zero steady-state secondary voltage.

## 2. Reflected Impedance, Maximum Power Matching, and Autotransformers

Terminating port 2 of an ideal transformer ($N_1 : N_2 = 1 : n$) with arbitrary impedance $\mathbf{Z}_L$ forces $\mathbf{V}_1 = \mathbf{V}_2/n$ and $\mathbf{I}_1 = n\mathbf{I}_2$ (with $\mathbf{I}_2 = \mathbf{V}_2/\mathbf{Z}_L$ leaving the secondary dot), giving the exact **primary-referred impedance**:

$$\mathbf{Z}_{\text{in}} = \frac{\mathbf{V}_1}{\mathbf{I}_1} = \frac{\mathbf{Z}_L}{n^2} = \left(\frac{N_1}{N_2}\right)^2 \mathbf{Z}_L.$$

Similarly, a source $(\mathbf{V}_s, \mathbf{Z}_s)$ on the primary reflects to the secondary as $(n\mathbf{V}_s, n^2\mathbf{Z}_s)$. Because $n^2$ is real and positive, an ideal transformer scales impedance magnitude without shifting its phase angle, enabling **resistive impedance matching**: to match a pure load $R_L$ to a source resistance $R_s$, choose turns ratio $n = \sqrt{R_L / R_s}$ so that $R_{\text{ref}} = R_L/n^2 = R_s$.

For a multi-winding ideal transformer ($N_1 : N_2 : N_3$), flux continuity yields $v_1/N_1 = v_2/N_2 = v_3/N_3$ and MMF balance $N_1 i_1 + N_2 i_2 + N_3 i_3 = 0$, so primary-referred parallel loads combine via $R_{\text{ref}} = \left(\frac{n_2^2}{R_2} + \frac{n_3^2}{R_3}\right)^{-1}$ (or parallel admittance sum). In an **autotransformer**, primary and secondary windings are electrically connected in series (losing galvanic isolation) to share load power as the sum of **conducted power** plus **magnetically transformed power**, achieving a higher apparent kVA throughput than the same core wired as an isolated two-winding transformer.

## 3. Worked Example: Turns-Ratio Matching for Maximum Power Transfer

A synthetic sinusoidal source $\mathbf{V}_s = 120\text{ V}_{\text{rms}}\angle 0^\circ$ with internal resistance $R_s = 80.0\ \Omega$ drives an ideal step-down transformer ($n = N_2/N_1 = 0.250$, matching dots at top terminals) connected to a resistive load $R_L = 5.00\ \Omega$.

1. **Reflected load impedance:**
   $$R_{\text{ref}} = \frac{R_L}{n^2} = \frac{5.00}{(0.250)^2} = \frac{5.00}{0.0625} = 80.0\ \Omega.$$
2. **Primary current, power delivered, and secondary quantities:** Since $R_{\text{ref}} = R_s = 80.0\ \Omega$, the source sees $R_{\text{tot}} = 160.0\ \Omega$, drawing primary current $I_1 = 120 / 160 = 0.750\text{ A}_{\text{rms}}$. Primary terminal voltage is $V_1 = 0.750 \times 80.0 = 60.0\text{ V}_{\text{rms}}$, delivering maximum available power
   $$P_L = P_1 = V_1 I_1 = 60.0 \times 0.750 = 45.0\text{ W} = \frac{120^2}{4 \times 80.0}.$$
   At the secondary, $V_2 = n V_1 = 15.0\text{ V}_{\text{rms}}$ and $I_2 = I_1 / n = 3.00\text{ A}_{\text{rms}}$, verifying $V_2 I_2 = 45.0\text{ W}$.

## 4. Model Assumptions and Scope Boundaries

Ideal transformer equations ignore magnetizing current, winding copper resistance, leakage inductance, core hysteresis/eddy losses, and dielectric breakdown across windings. Autotransformer equations assume lossless windings and neglect the absence of galvanic isolation for fault or medical-isolation safety—topics strictly outside this analytical package.
