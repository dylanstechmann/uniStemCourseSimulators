# Ideal Transformers, Impedance Reflection, and Multi-Winding / Autotransformer Matching

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Ideal-Transformer Port Constraints and Energy Conservation

An **ideal transformer** is a lossless, zero-energy-storage, magnetically coupled two-port defined by a single real positive **turns ratio** $n \triangleq N_2 / N_1$ (the secondary-to-primary turns ratio). When both reference voltages $(v_1, v_2)$ have their $+$ marks at dotted terminals and both reference currents $(i_1, i_2)$ enter dotted terminals, its terminal laws hold instantaneously for arbitrary time-varying waveforms (not merely sinusoids):

$$\frac{v_2(t)}{v_1(t)} = \pm\frac{N_2}{N_1} = \pm n, \qquad \frac{i_2(t)}{i_1(t)} = \mp\frac{N_1}{N_2} = \mp\frac{1}{n},$$

where the voltage ratio takes $+n$ when both $+$ voltage marks sit on dotted terminals (else $-n$), and the current ratio takes $-1/n$ when both $i_1$ and $i_2$ enter dotted terminals (else $+1/n$ when one current enters a dot and the other leaves a dot). Multiplying voltage and current shows exact instantaneous power balance:

$$p_1(t) + p_2(t) = v_1(t) i_1(t) + v_2(t) i_2(t) = v_1(t) i_1(t) + \bigl(\pm n v_1(t)\bigr)\!\left(\mp \frac{i_1(t)}{n}\right) = 0.$$

Thus an ideal transformer neither dissipates nor stores energy—it transfers $100\%$ of instantaneous active and reactive power from port 1 to port 2 while providing galvanic isolation. Notice also that any physical magnetic transformer **blocks steady DC**: constant flux produces zero Faraday EMF ($d\Phi/dt = 0$), so a DC primary voltage drives current limited solely by winding resistance rather than inducing secondary DC voltage.

## 2. First-Principles Derivation: Ideal Limit, Steinmetz Practical Model, and Autotransformer VA Boost

### 2.1 Rigorous Ideal-Transformer Limit ($L_1, L_2 \to \infty$, $k \to 1$) and Impedance Reflection

Begin with exact lossless coupled-coil phasor equations at frequency $\omega > 0$ (primary current $\mathbf{I}_1$ entering the dot, secondary load current $\mathbf{I}_2' = -\mathbf{I}_2$ leaving the dot into load $\mathbf{Z}_L$ so $\mathbf{V}_2 = \mathbf{Z}_L \mathbf{I}_2'$):

$$\mathbf{V}_1 = j\omega L_1 \mathbf{I}_1 - j\omega M \mathbf{I}_2', \qquad \mathbf{V}_2 = j\omega M \mathbf{I}_1 - j\omega L_2 \mathbf{I}_2' = \mathbf{Z}_L \mathbf{I}_2'.$$

Write $M = k\sqrt{L_1 L_2}$ and enforce constant core geometry so $L_1 = N_1^2 / \mathcal{R}_c$, $L_2 = N_2^2 / \mathcal{R}_c$, and $\sqrt{L_2/L_1} = N_2/N_1 = n$ remain fixed as core reluctance $\mathcal{R}_c \to 0$ (infinite permeability $\mu \to \infty$). Solving the second equation for $\mathbf{I}_2'$ gives $\mathbf{I}_2' = \frac{j\omega M}{\mathbf{Z}_L + j\omega L_2}\mathbf{I}_1$, which yields exact voltage gain and driving-point input impedance:

$$\frac{\mathbf{V}_2}{\mathbf{V}_1} = \frac{j\omega M\,\mathbf{Z}_L}{j\omega L_1(\mathbf{Z}_L + j\omega L_2) + \omega^2 M^2} = \frac{k n\,\mathbf{Z}_L}{\mathbf{Z}_L + j\omega L_2\bigl(1 - k^2\bigr)},$$

$$\mathbf{Z}_{\mathrm{in}}(\omega) = \frac{\mathbf{V}_1}{\mathbf{I}_1} = j\omega L_1 + \frac{\omega^2 M^2}{\mathbf{Z}_L + j\omega L_2} = j\omega L_1\,\frac{\mathbf{Z}_L + j\omega L_2\bigl(1 - k^2\bigr)}{\mathbf{Z}_L + j\omega L_2}.$$

Now take the two idealizing limits in order:
1. **Zero leakage ($k \to 1$):** The leakage term $j\omega L_2(1 - k^2)$ vanishes identically, giving $\mathbf{V}_2/\mathbf{V}_1 = n$ exactly for all loads and reducing $\mathbf{Z}_{\mathrm{in}}(\omega) = j\omega L_1 \parallel (\mathbf{Z}_L/n^2)$—a finite primary magnetizing inductance $L_1$ directly in parallel with the reflected load $\mathbf{Z}_L/n^2$!
2. **Infinite magnetizing reactance ($\omega L_1, \omega L_2 \to \infty$ at fixed $L_2/L_1 = n^2$):** Because $|\mathbf{Z}_L/n^2| \ll \omega L_1$, the shunt magnetizing branch opens ($\mathbf{I}_m = \mathbf{V}_1/(j\omega L_1) \to 0$), yielding exact **MMF balance** $\mathbf{I}_1 = n\mathbf{I}_2'$ and exact **reflected load impedance**:
   $$\mathbf{Z}_{\mathrm{in}} = \frac{\mathbf{Z}_L}{n^2} = \left(\frac{N_1}{N_2}\right)^2 \mathbf{Z}_L.$$

Dually, reflecting a primary Thévenin source $(\mathbf{V}_s, \mathbf{Z}_s)$ across to the secondary multiplies voltage by $n$ and impedance by $n^2$: $(\mathbf{V}_s', \mathbf{Z}_s') = (n\mathbf{V}_s, n^2\mathbf{Z}_s)$. Because $n^2$ is real and positive, an ideal transformer scales impedance magnitude without shifting its phase angle, enabling **resistive impedance matching**: to match a pure load $R_L$ to source resistance $R_s$, choose $n = \sqrt{R_L / R_s}$ so $R_{\mathrm{ref}} = R_L/n^2 = R_s$. For a multi-winding ideal transformer ($N_1 : N_2 : N_3$), flux continuity enforces $v_1/N_1 = v_2/N_2 = v_3/N_3$ while Ampère's law gives zero net MMF $N_1 i_1 + N_2 i_2 + N_3 i_3 = 0$, so secondary loads $R_2, R_3$ reflect in parallel to the primary as $R_{\mathrm{ref}} = \left(\frac{n_2^2}{R_2} + \frac{n_3^2}{R_3}\right)^{-1}$ (where $n_k = N_k/N_1$).

### 2.2 Steinmetz Practical Core-Loss and Leakage-Reactance Equivalent Circuit

Real iron-core and ferrite transformers depart from the ideal limit in four measurable ways: primary/secondary winding copper resistances $(R_1, R_2)$, finite leakage inductances $(L_{\ell 1}, L_{\ell 2})$, finite magnetizing inductance $L_m$, and magnetic core losses (hysteresis plus eddy currents). Referring all secondary elements to the primary side via $1/n^2$ yields the classical **Steinmetz T-equivalent circuit**:

$$L_{\ell 1} = L_1 - \frac{M}{n}, \qquad L_{\ell 2}' = \frac{L_2}{n^2} - \frac{M}{n}, \qquad L_m = \frac{M}{n}, \qquad R_2' = \frac{R_2}{n^2},$$

augmented by a parallel **core-loss resistance** $R_c$ across $L_m$ that absorbs rated no-load iron loss $P_{\mathrm{core}} = V_1^2 / R_c$ (modeling both hysteresis loss $P_h \propto f B_m^{1.6\text{–}2}$ and eddy-current loss $P_e \propto f^2 B_m^2$). Under loaded operation with magnetizing current small compared to load current, combining series impedances into $R_{\mathrm{eq}} = R_1 + R_2'$ and $X_{\mathrm{eq}} = \omega(L_{\ell 1} + L_{\ell 2}')$ yields exact practical efficiency:

$$\eta(I_1) = \frac{P_{\mathrm{out}}}{P_{\mathrm{out}} + P_{\mathrm{core}} + P_{\mathrm{cu}}} = \frac{V_1 I_1 \cos\theta_L}{V_1 I_1 \cos\theta_L + V_1^2/R_c + I_1^2 R_{\mathrm{eq}}}.$$

Differentiating $\eta(I_1)$ with respect to load current $I_1$ at fixed voltage $V_1$ and load power factor $\cos\theta_L$ gives

$$\frac{d}{dI_1}\!\left(\frac{V_1^2/R_c}{I_1} + I_1 R_{\mathrm{eq}}\right) = -\frac{V_1^2}{R_c I_1^2} + R_{\mathrm{eq}} = 0 \implies I_1^2 R_{\mathrm{eq}} = \frac{V_1^2}{R_c} \iff P_{\mathrm{cu}} = P_{\mathrm{core}}.$$

Maximum transformer efficiency therefore occurs precisely at the load fraction where variable copper loss equals fixed core loss! Meanwhile, open-circuit ($I_2' = 0$) and short-circuit ($V_2 = 0$) bench tests separate the shunt excitation branch ($R_c \parallel j\omega L_m$) cleanly from the series leakage/copper branch ($R_{\mathrm{eq}} + jX_{\mathrm{eq}}$).

### 2.3 Autotransformer VA Rating Boost and Conducted vs. Transformed Power Split

Take a standard lossless two-winding transformer with winding voltages $(V_1, V_2)$ and rated winding apparent power $S_{\mathrm{wind}} = V_1 I_{1,\mathrm{rated}} = V_2 I_{2,\mathrm{rated}}$, and reconnect its windings electrically in series (additive polarity) so the common winding sits across the low-voltage port $V_L = V_1$ and the series winding bridges to the high-voltage port $V_H = V_1 + V_2$. Let the autotransformer step-down voltage ratio be $a \triangleq V_H / V_L = (V_1 + V_2)/V_1 > 1$.

Operating both windings simultaneously at their exact rated voltages and currents places $I_{H,\max} = I_{2,\mathrm{rated}} = S_{\mathrm{wind}} / V_2 = S_{\mathrm{wind}} / (V_H - V_L)$ in the high-voltage terminal and $I_{L,\max} = I_{1,\mathrm{rated}} + I_{2,\mathrm{rated}} = a I_{H,\max}$ in the low-voltage terminal. The maximum apparent power throughput $S_{\mathrm{auto}} = V_H I_{H,\max} = V_L I_{L,\max}$ therefore exceeds the original two-winding VA rating by the **autotransformer boost factor**:

$$S_{\mathrm{auto}} = V_H\,\frac{S_{\mathrm{wind}}}{V_H - V_L} = S_{\mathrm{wind}}\,\frac{V_H}{V_H - V_L} = S_{\mathrm{wind}}\,\frac{a}{a - 1}.$$

Decomposing $S_{\mathrm{auto}}$ separates **magnetically transformed power** $S_{\mathrm{mag}} = V_2 I_{2,\mathrm{rated}} = S_{\mathrm{wind}}$ (passing through the magnetic core) from **electrically conducted power** $S_{\mathrm{cond}} = V_1 I_{2,\mathrm{rated}} = V_L I_{H,\max}$ (flowing directly through the series metallic path without magnetic conversion):

$$\frac{S_{\mathrm{cond}}}{S_{\mathrm{auto}}} = \frac{V_L}{V_H} = \frac{1}{a}, \qquad \frac{S_{\mathrm{mag}}}{S_{\mathrm{auto}}} = \frac{V_H - V_L}{V_H} = \frac{a - 1}{a}.$$

When the voltage ratio $a$ is close to $1$ (e.g., $a = 1.25$ for a $300\text{ V}/240\text{ V}$ link), $80\%$ of the power conducts directly and only $20\%$ transforms magnetically, giving a $5\times$ VA throughput boost ($a/(a-1) = 5.0$) for the same iron core and copper mass! The severe trade-off is the **complete loss of galvanic isolation**: primary and secondary share a direct metallic connection.

## 3. Quantitative Scaling & Regime Comparison Table

| Transformer Architecture / Operating Regime | Turns / Voltage Ratio | Impedance / Power Scaling Law | Efficiency or VA Advantage | Key Engineering Trade-Off |
| --- | --- | --- | --- | --- |
| Ideal impedance matcher ($R_{\mathrm{ref}} = R_s$) | $n = \sqrt{R_L / R_s}$ | $R_{\mathrm{ref}} = R_L / n^2 = R_s$ | Max power $P_{L,\max} = V_s^2/(4 R_s)$ | Only $50\%$ source efficiency; valid only for $\omega L_m \gg R_{\mathrm{ref}}$ |
| High-efficiency power link ($R_{\mathrm{ref}} \gg R_s$) | $n \ll \sqrt{R_L / R_s}$ | $\eta_{\mathrm{tx}} = R_{\mathrm{ref}}/(R_s + R_{\mathrm{ref}})$ | $\eta_{\mathrm{tx}} \to 90\%\text{–}99\%$ | Transfers less than theoretical $P_{L,\max}$ to limit source heating |
| Steinmetz practical core (peak efficiency) | Rated $V_1, f$ | $P_{\mathrm{cu}} = I_1^2 R_{\mathrm{eq}} = P_{\mathrm{core}}$ | Peak $\eta$ typically at $50\%\text{–}75\%$ load | Low-$\omega$ droop from $L_m$; high-$\omega$ roll-off from $L_{\ell 1} + L_{\ell 2}'$ |
| Autotransformer ($a = V_H/V_L = 1.25$) | $V_H/V_L = 1.25$ | $S_{\mathrm{auto}} = 5.0\,S_{\mathrm{wind}}$ ($80\%$ conducted) | $5\times$ VA capacity & lower per-unit loss | Zero galvanic isolation; primary fault voltage reaches secondary |
| Autotransformer ($a = V_H/V_L = 5.0$) | $V_H/V_L = 5.0$ | $S_{\mathrm{auto}} = 1.25\,S_{\mathrm{wind}}$ ($20\%$ conducted) | Modest $25\%$ VA boost only | High step ratio yields little advantage while sacrificing isolation |

## 4. Worked Example: Turns-Ratio Matching for Maximum Power Transfer

A synthetic sinusoidal source $\mathbf{V}_s = 120\text{ V}_{\mathrm{rms}}\angle 0^\circ$ with internal resistance $R_s = 80.0\ \Omega$ drives an ideal step-down transformer ($n = N_2/N_1 = 0.250$, matching dots at top terminals) connected to a resistive load $R_L = 5.00\ \Omega$.

1. **Reflected load impedance:**
   $$R_{\mathrm{ref}} = \frac{R_L}{n^2} = \frac{5.00}{(0.250)^2} = \frac{5.00}{0.0625} = 80.0\ \Omega.$$
2. **Primary current, power delivered, and secondary quantities:** Since $R_{\mathrm{ref}} = R_s = 80.0\ \Omega$, the source sees $R_{\mathrm{tot}} = 160.0\ \Omega$, drawing primary current $I_1 = 120 / 160 = 0.750\text{ A}_{\mathrm{rms}}$. Primary terminal voltage is $V_1 = 0.750 \times 80.0 = 60.0\text{ V}_{\mathrm{rms}}$, delivering maximum available power
   $$P_L = P_1 = V_1 I_1 = 60.0 \times 0.750 = 45.0\text{ W} = \frac{120^2}{4 \times 80.0}.$$
   At the secondary, $V_2 = n V_1 = 15.0\text{ V}_{\mathrm{rms}}$ and $I_2 = I_1 / n = 3.00\text{ A}_{\mathrm{rms}}$, verifying $V_2 I_2 = 45.0\text{ W}$ and exact power conservation.
3. **Finite-magnetizing-inductance validity check:** If this transformer instead has finite primary magnetizing inductance $L_m = 2.00\text{ H}$ at $60.0\text{ Hz}$ ($\omega L_m = 754\ \Omega$), the low-frequency high-pass corner with parallel source-load impedance $R_s \parallel R_{\mathrm{ref}} = 40.0\ \Omega$ lies at $f_L = 40.0/(2\pi \times 2.00) = 3.18\text{ Hz} \ll 60\text{ Hz}$, keeping the ideal-transformer error under $0.2\%$ in magnitude.

## 5. Model Breakdown & Bench Confounders

1. **Low-Frequency Droop and Core Saturation ($V/f$ Limit):** By Faraday's law, peak core flux density scales as $B_{\max} = V_{1,\mathrm{rms}} / (4.44\,f N_1 A_c)$. Driving a transformer below its design frequency or with a nonzero DC bias pushes the core into saturation, collapsing $L_m$ and drawing sharp nonlinear magnetizing current spikes that can overheat primary windings.
2. **High-Frequency Leakage Reactance and Inter-Winding Resonance:** Leakage inductance $L_{\ell,\mathrm{eq}} = L_{\ell 1} + L_{\ell 2}'$ forms a low-pass pole at $\omega_H = (R_s + R_{\mathrm{ref}})/L_{\ell,\mathrm{eq}}$ that rolls off wideband audio or pulse signals, while distributed winding capacitance interacts with $L_{\ell,\mathrm{eq}}$ to create resonant ringing peaks.
3. **Copper vs. Iron Loss Asymmetry at Light Load:** Even at zero secondary current ($I_2 = 0$), an energized core continuously dissipates no-load iron loss $V_1^2/R_c$, so efficiency drops rapidly toward zero at light loads rather than remaining constant at $100\%$.
4. **Absence of Galvanic Isolation in Autotransformers:** Because primary and secondary share a continuous conductor, an open common-winding fault exposes the low-voltage output directly to full high-voltage input potential; autotransformers must never be substituted where galvanic safety isolation is required.

All transformer parameters and matching examples in this module are original synthetic teaching models carrying no utility-grid commissioning, NEC/IEEE licensing, dielectric isolation testing, or medical-device (IEC 60601 / FDA) certification claims.
