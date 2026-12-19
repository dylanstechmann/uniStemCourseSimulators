# Per-Unit Normalization and Power Transformers

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. The Per-Unit System and Multi-Zone Base Selection

Multi-voltage power networks link generators, step-up transformers, medium-voltage feeders, and low-voltage utilization buses. Carrying explicit transformer turns ratios $a = N_1/N_2$ across every bus quickly clutters network equations. Per-unit ($\text{pu}$) normalization divides each electrical variable by a chosen local base value so ideal transformers disappear from single-line equivalent circuits and phase-versus-line factors ($\sqrt{3}$) vanish from three-phase algebra.

In a three-phase system, two independent base quantities are stipulated across the network: a global three-phase apparent power base $S_{b,3\phi}$ (commonly $10\text{ MVA}$ or $100\text{ MVA}$) and a nominal line-to-line voltage base $V_{b,\text{LL}}$ in one reference zone, propagated across every ideal transformer strictly by its nominal turns ratio ($V_{b,1}/V_{b,2} = N_1/N_2$). Derived base current and base impedance follow automatically:

$$I_b = \frac{S_{b,3\phi}}{\sqrt{3}\, V_{b,\text{LL}}}, \qquad Z_b = \frac{V_{b,\text{LL}}^2}{S_{b,3\phi}} = \frac{V_{b,\phi}^2}{S_{b,1\phi}}.$$

Notice that $Z_b$ is identical whether formed from line-to-line voltage with three-phase power or line-to-neutral voltage with per-phase power, because $(\sqrt{3}\,V_{b,\phi})^2 / (3 S_{b,1\phi}) = V_{b,\phi}^2 / S_{b,1\phi}$.

## 2. First-Principles Derivation

### 2.1 Turns-Ratio Elimination and the Exact Per-Unit Base-Change Law

Consider an ideal two-winding transformer with primary-to-secondary turns ratio $a = N_1 / N_2$, relating terminal voltages and currents by $V_1 = a V_2$ and $I_1 = I_2 / a$. Suppose voltage bases on the two sides respect the turns ratio, $V_{b,1} = a V_{b,2}$, under a single global power base $S_b$. Then the current and impedance bases scale as:

$$I_{b,1} = \frac{S_b}{\sqrt{3}\,V_{b,1}} = \frac{S_b}{\sqrt{3}\,a V_{b,2}} = \frac{I_{b,2}}{a}, \qquad Z_{b,1} = \frac{V_{b,1}^2}{S_b} = a^2 \frac{V_{b,2}^2}{S_b} = a^2 Z_{b,2}.$$

Dividing the transformer terminal equations by their respective local bases proves $V_{1,\text{pu}} = V_1 / V_{b,1} = (a V_2)/(a V_{b,2}) = V_{2,\text{pu}}$ and $I_{1,\text{pu}} = I_{2,\text{pu}}$. Moreover, referring any secondary physical impedance $Z_2$ to the primary yields $Z_2' = a^2 Z_2$; normalizing on the primary base yields:

$$Z_{2,\text{pu}}' = \frac{Z_2'}{Z_{b,1}} = \frac{a^2 Z_2}{a^2 Z_{b,2}} = \frac{Z_2}{Z_{b,2}} = Z_{2,\text{pu}}.$$

Thus the per-unit impedance of a transformer is identical whether referred to its high-voltage or low-voltage winding, and the ideal turns-ratio element drops out of the single-line network diagram whenever base voltages track nominal winding ratios.

When equipment nameplates report per-unit impedance $Z_{\text{pu,old}}$ on the device's own base $(S_{b,\text{old}}, V_{b,\text{old}})$, physical ohmic impedance $Z_\Omega$ is invariant under base relabeling:

$$Z_\Omega = Z_{\text{pu,old}} Z_{b,\text{old}} = Z_{\text{pu,new}} Z_{b,\text{new}} \implies Z_{\text{pu,new}} = Z_{\text{pu,old}} \frac{Z_{b,\text{old}}}{Z_{b,\text{new}}}.$$

Substituting $Z_{b,\text{old}} = V_{b,\text{old}}^2 / S_{b,\text{old}}$ and $Z_{b,\text{new}} = V_{b,\text{new}}^2 / S_{b,\text{new}}$ yields the exact base-change law:

$$Z_{\text{pu,new}} = Z_{\text{pu,old}} \left(\frac{S_{b,\text{new}}}{S_{b,\text{old}}}\right) \left(\frac{V_{b,\text{old}}}{V_{b,\text{new}}}\right)^2.$$

Omitting the squared voltage ratio when nameplate voltage differs slightly from the chosen system base (for example, a $13.8\text{ kV}$ transformer on a $13.2\text{ kV}$ bus base introduces a $(13.8/13.2)^2 = 1.093$ factor, a $9.3\%$ error) systematically biases downstream fault-current and voltage-regulation calculations.

### 2.2 Steinmetz Equivalent Circuit and Voltage Regulation Expansion

In the physical Steinmetz T-equivalent circuit of a two-winding transformer referred to the primary, primary leakage impedance $R_1 + jX_{\ell 1}$ and referred secondary leakage impedance $a^2(R_2 + jX_{\ell 2})$ flank a shunt magnetizing branch $G_c - jB_m$ modeling core hysteresis/eddy losses ($P_{\text{core}} \approx V^2 G_c$) and finite core permeability. Because no-load exciting current in power transformers is only $0.5\text{–}2\%$ of rated current, moving the shunt branch to the input terminals yields the cantilever series equivalent $Z_{\text{eq}} = R_{\text{eq}} + jX_{\text{eq}}$ with less than $0.1\%$ voltage error at rated load.

Choosing rated secondary terminal voltage as phase reference ($\tilde{V}_{2,\text{pu}} = 1\angle 0^\circ$) and load current $\tilde{I}_{\text{pu}} = I_{\text{pu}}(\cos\theta - j\sin\theta)$ ($\theta > 0$ for lagging inductive loads), KVL across $Z_{\text{pu}} = R_{\text{pu}} + jX_{\text{pu}}$ gives the per-unit no-load voltage phasor:

$$\tilde{V}_{2,\text{nl,pu}} = 1 + I_{\text{pu}}(\cos\theta - j\sin\theta)(R_{\text{pu}} + jX_{\text{pu}}) = (1 + \Delta_\parallel) + j\Delta_\perp,$$

where the in-phase (longitudinal) and quadrature (transverse) voltage drop components are:

$$\Delta_\parallel = I_{\text{pu}}(R_{\text{pu}}\cos\theta + X_{\text{pu}}\sin\theta), \qquad \Delta_\perp = I_{\text{pu}}(X_{\text{pu}}\cos\theta - R_{\text{pu}}\sin\theta).$$

Taking the exact magnitude and expanding via the binomial series $\sqrt{1 + u} = 1 + \frac{u}{2} - \frac{u^2}{8} + \cdots$ for $|\Delta_\perp| \ll 1 + \Delta_\parallel$:

$$|\tilde{V}_{2,\text{nl,pu}}| = \sqrt{(1 + \Delta_\parallel)^2 + \Delta_\perp^2} = (1 + \Delta_\parallel)\sqrt{1 + \frac{\Delta_\perp^2}{(1 + \Delta_\parallel)^2}} \approx 1 + \Delta_\parallel + \frac{\Delta_\perp^2}{2(1 + \Delta_\parallel)}.$$

Subtracting $1$ defines voltage regulation $\text{VR} = (V_{2,\text{nl}} - V_2)/V_2$ to first and second order:

$$\text{VR} \approx I_{\text{pu}}(R_{\text{pu}}\cos\theta + X_{\text{pu}}\sin\theta) + \frac{1}{2} I_{\text{pu}}^2 (X_{\text{pu}}\cos\theta - R_{\text{pu}}\sin\theta)^2.$$

For $|Z_{\text{pu}}| \lesssim 0.08$, the first-order term $\text{VR}_1 = I_{\text{pu}}(R_{\text{pu}}\cos\theta + X_{\text{pu}}\sin\theta)$ dominates. Setting $\text{VR}_1 = 0$ reveals the leading power-factor angle yielding zero voltage regulation: $\tan\theta_{\text{zero}} = -R_{\text{pu}}/X_{\text{pu}}$. More strongly leading currents produce negative regulation ($V_2 > V_{2,\text{nl}}$), while the second-order quadrature term $\Delta_\perp^2/2 \ge 0$ always pushes exact regulation slightly more positive than the first-order approximation.

### 2.3 Calculus Proof of Maximum Transformer Efficiency

Partition total transformer power loss at per-unit apparent loading fraction $x = S_{\text{load}}/S_{\text{rated}} \in (0, \infty)$ into constant voltage-driven core loss $P_{\text{core}}$ and quadratic winding copper loss $x^2 P_{\text{Cu,fl}}$, where $P_{\text{Cu,fl}} = I_{\text{rated}}^2 R_{\text{eq}}$ is full-load copper loss. At fixed power factor $\cos\theta > 0$, output power is $P_{\text{out}}(x) = x S_{\text{rated}}\cos\theta$, and efficiency is:

$$\eta(x) = \frac{x S_{\text{rated}}\cos\theta}{x S_{\text{rated}}\cos\theta + P_{\text{core}} + x^2 P_{\text{Cu,fl}}}.$$

Maximizing $\eta(x)$ is algebraically equivalent to minimizing its reciprocal $g(x) = 1/\eta(x)$:

$$g(x) = 1 + \frac{P_{\text{core}}}{x S_{\text{rated}}\cos\theta} + \frac{x P_{\text{Cu,fl}}}{S_{\text{rated}}\cos\theta}.$$

Differentiating $g(x)$ twice with respect to $x$ at constant $\cos\theta$:

$$\frac{dg}{dx} = \frac{1}{S_{\text{rated}}\cos\theta}\left(-\frac{P_{\text{core}}}{x^2} + P_{\text{Cu,fl}}\right) = 0 \implies P_{\text{core}} = x_{\text{opt}}^2 P_{\text{Cu,fl}} \implies x_{\text{opt}} = \sqrt{\frac{P_{\text{core}}}{P_{\text{Cu,fl}}}},$$

$$\frac{d^2 g}{dx^2} = \frac{2 P_{\text{core}}}{x^3 S_{\text{rated}}\cos\theta} > 0 \qquad \forall\, x > 0.$$

Because $g''(x) > 0$ everywhere on $(0, \infty)$, $x_{\text{opt}}$ is the unique strict global maximum of $\eta(x)$: peak efficiency occurs precisely where variable copper loss equals fixed core loss ($P_{\text{Cu}}(x_{\text{opt}}) = P_{\text{core}}$), independent of load power factor $\cos\theta$. Substituting $x_{\text{opt}}$ back into $\eta(x)$ (where total loss is $2 P_{\text{core}}$) yields the closed-form maximum efficiency:

$$\eta_{\max} = \frac{x_{\text{opt}} S_{\text{rated}}\cos\theta}{x_{\text{opt}} S_{\text{rated}}\cos\theta + 2 P_{\text{core}}} = \frac{S_{\text{rated}}\cos\theta}{S_{\text{rated}}\cos\theta + 2\sqrt{P_{\text{core}} P_{\text{Cu,fl}}}}.$$

This closed-form identity shows directly that raising $\cos\theta$ improves $\eta_{\max}$ even though $x_{\text{opt}}$ itself stays invariant.

## 3. Quantitative Scaling & Regime Comparison

| Transformer Class / Loading Regime | Typical $X/R$ Ratio | Typical $P_{\text{core}}/P_{\text{Cu,fl}}$ | Optimal Loading $x_{\text{opt}}$ | Dominant Loss Mechanism | Voltage Regulation Behavior |
| --- | --- | --- | --- | --- | --- |
| Light-load distribution ($x < 0.25$) | $2\text{–}5$ | $0.15\text{–}0.30$ | $0.39\text{–}0.55$ | Core hysteresis & eddy ($P_{\text{core}}$) | Small $\Delta_\parallel$; shunt magnetizing $Q_m$ noticeable |
| Rated distribution ($x \approx 0.5\text{–}1.0$) | $3\text{–}8$ | $0.15\text{–}0.30$ | $0.39\text{–}0.55$ | Balanced near $x_{\text{opt}}$; $P_{\text{Cu}}$ rises | $2\text{–}5\%$ droop at $0.85$ lagging PF |
| Large substation / GSU ($> 50\text{ MVA}$) | $15\text{–}40$ | $0.20\text{–}0.40$ | $0.45\text{–}0.63$ | Copper + stray eddy loss at peak | Reactance-dominated ($X_{\text{pu}}\sin\theta$); high $\Delta_\perp$ |
| Overload / contingency ($x = 1.25$) | $3\text{–}20$ | — | Above $x_{\text{opt}}$ | Copper loss surges $1.56\times$ | Elevated droop + hot-spot insulation aging |
| Leading capacitive load ($\theta < 0$) | $3\text{–}20$ | — | Unchanged | Same $|I_{\text{pu}}|^2 R_{\text{eq}}$ | Negative VR possible ($V_2 > V_{2,\text{nl}}$) |
| Off-nominal tap ($t \ne 1.00$) | — | — | Slight flux shift | Core loss scales $\sim V^2$ | Requires $\Pi$-equivalent with $1:t$ ideal stage |

## 4. Worked Example: Base Conversion and Efficiency on `SynthXfmr-2`

Consider a synthetic three-phase transformer `SynthXfmr-2` rated $2.50\text{ MVA}$, $13.8\text{ kV} / 480\text{ V}$, with nameplate leakage reactance $X_{\text{old}} = 0.060\text{ pu}$, $R_{\text{old}} = 0.012\text{ pu}$, $P_{\text{core}} = 4.50\text{ kW}$, and $P_{\text{Cu,fl}} = 22.50\text{ kW}$.

1. **System base conversion to $S_{b,\text{new}} = 10.0\text{ MVA}$, $V_{b,\text{new}} = 13.2\text{ kV}$:**
   $$X_{\text{pu,new}} = 0.060 \left(\frac{10.0}{2.50}\right)\left(\frac{13.8}{13.2}\right)^2 = 0.060 \times 4.00 \times 1.0930 = 0.2623\text{ pu}.$$
2. **Voltage regulation at rated load ($I_{\text{pu}} = 1.00$), $\text{pf} = 0.850$ lagging ($\sin\theta = 0.5268$):**
   $$\text{VR}_1 = 1.00(0.012 \times 0.850 + 0.060 \times 0.5268) = 0.0102 + 0.0316 = 0.0418 \quad (4.18\%).$$
   Checking the second-order quadrature term gives $\Delta_\perp = 0.060(0.850) - 0.012(0.5268) = 0.04468$, adding $\frac{1}{2}(0.04468)^2 / 1.0418 = 0.00096$ ($0.10\%$), so exact phasor regulation is $4.28\%$.
3. **Optimal loading and peak efficiency at $\text{pf} = 0.900$:**
   $$x_{\text{opt}} = \sqrt{\frac{4.50}{22.50}} = 0.4472 \quad (P_{\text{out}} = 0.4472 \times 2500 \times 0.900 = 1006.2\text{ kW}),$$
   confirming $\eta_{\max} = \frac{1006.2}{1006.2 + 4.50 + 4.50} = \frac{2250}{2250 + 2\sqrt{4.50 \times 22.50}} = 99.11\%$.

## 5. Model Breakdown & Engineering Confounders

- **Magnetic core saturation and energization inrush:** Linear shunt susceptance $B_m$ breaks down when flux exceeds the silicon-steel knee ($B \gtrsim 1.7\text{ T}$), such as during geomagnetically induced DC bias or zero-crossing energization, where magnetizing inrush can reach $6\text{–}10\times$ rated current with rich second-harmonic content.
- **Harmonic stray eddy-current heating (K-factor):** While $I^2 R$ winding DC resistance is frequency-independent, winding eddy-current losses scale approximately as $h^2 I_h^2$, forcing thermal derating of transformers serving rectifier loads even when total RMS current stays below nameplate rating.
- **Temperature-dependent winding resistance:** Copper resistivity rises roughly $+0.39\%/\text{K}$ above $20^\circ\text{C}$; nameplates reference $P_{\text{Cu,fl}}$ to $75^\circ\text{C}$ or $85^\circ\text{C}$, so cold-start losses are lower and overloaded hot-spot losses higher than constant-$R_{\text{eq}}$ predictions.
- **Off-nominal tap ratios and $\Delta$–Y phase shifts:** A load tap changer operating at $t \ne 1.00$ breaks exact turns-ratio cancellation and introduces a $\pm 30^\circ$ positive-sequence phase shift across $\Delta\text{–}Y$ banks that must be tracked in looped networks to prevent circulating currents.

All nameplate quantities are synthetic teaching inputs with no equipment specification, dielectric test, electrical licensing, or utility commissioning authority.
