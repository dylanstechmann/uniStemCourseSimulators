# Transmission Lines and Distribution Feeder Models

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Distributed Parameters and Two-Port Transmission Framing

Every overhead transmission line or underground cable carries continuously distributed series resistance $r'$ ($\Omega/\text{km}$), series inductance $L'$ ($\text{H/km}$, reactance $x' = \omega L'$), shunt conductance $g'$ ($\text{S/km}$, representing insulator leakage and corona, typically $g' \approx 0$), and shunt capacitance $C'$ ($\text{F/km}$, susceptance $b' = \omega C'$) per unit length. Over total line length $\ell$, lumped total series impedance and shunt admittance are $Z = z'\ell = (r' + j\omega L')\ell$ and $Y = y'\ell = (g' + j\omega C')\ell$.

Because electromagnetic waves propagate at finite speed $v_p \lesssim c$ (wavelength $\lambda = v_p / f \approx 5000\text{ km}$ at $60\text{ Hz}$ on overhead lines), the appropriate circuit abstraction depends strictly on electrical length $\beta\ell = 2\pi\ell / \lambda$: short distribution feeders ($\ell < 50\text{ km}$) ignore shunt charging, medium lines ($50\text{–}250\text{ km}$) lump half of $Y$ at each end into a nominal-$\Pi$ section, and long transmission corridors ($\ell > 250\text{ km}$) require exact hyperbolic distributed-parameter equations.

## 2. First-Principles Derivation

### 2.1 Telegrapher's Equations and Exact Hyperbolic Long-Line $ABCD$ Matrix

Measure coordinate $x$ from the receiving end ($x = 0$ at the load, $x = \ell$ at the sending bus). Across an infinitesimal line slice of length $dx$, applying KVL along the series impedance $z'\,dx$ and KCL at the shunt admittance $y'\,dx$ in sinusoidal steady state gives the coupled **Telegrapher's equations**:

$$\frac{d\tilde{V}(x)}{dx} = z' \tilde{I}(x), \qquad \frac{d\tilde{I}(x)}{dx} = y' \tilde{V}(x).$$

Differentiating the voltage equation with respect to $x$ and substituting the current equation decouples the system into the second-order Helmholtz ODE:

$$\frac{d^2 \tilde{V}(x)}{dx^2} = z' y' \tilde{V}(x) = \gamma^2 \tilde{V}(x),$$

where the complex **propagation constant** $\gamma$ and **characteristic (surge) impedance** $Z_c$ are:

$$\gamma = \sqrt{z' y'} = \alpha + j\beta \quad [\text{km}^{-1}], \qquad Z_c = \sqrt{\frac{z'}{y'}} \quad [\Omega].$$

Here $\alpha \ge 0$ is the attenuation constant ($\text{Np/km}$) and $\beta$ is the phase constant ($\text{rad/km}$). The general solution superimposes forward- and backward-traveling waves:

$$\tilde{V}(x) = A_1 e^{\gamma x} + A_2 e^{-\gamma x}, \qquad \tilde{I}(x) = \frac{1}{z'}\frac{d\tilde{V}}{dx} = \frac{1}{Z_c}\left(A_1 e^{\gamma x} - A_2 e^{-\gamma x}\right).$$

Enforcing receiving-end boundary conditions at $x = 0$, $\tilde{V}(0) = \tilde{V}_R = A_1 + A_2$ and $\tilde{I}(0) = \tilde{I}_R = (A_1 - A_2)/Z_c$, solves uniquely for $A_1 = \frac{1}{2}(\tilde{V}_R + Z_c \tilde{I}_R)$ and $A_2 = \frac{1}{2}(\tilde{V}_R - Z_c \tilde{I}_R)$. Regrouping exponentials via $\cosh(\gamma x) = \frac{1}{2}(e^{\gamma x} + e^{-\gamma x})$ and $\sinh(\gamma x) = \frac{1}{2}(e^{\gamma x} - e^{-\gamma x})$ and evaluating at $x = \ell$ gives the exact long-line **two-port $ABCD$ matrix**:

$$\begin{bmatrix} \tilde{V}_S \\ \tilde{I}_S \end{bmatrix} = \begin{bmatrix} \cosh(\gamma\ell) & Z_c\sinh(\gamma\ell) \\ \frac{1}{Z_c}\sinh(\gamma\ell) & \cosh(\gamma\ell) \end{bmatrix} \begin{bmatrix} \tilde{V}_R \\ \tilde{I}_R \end{bmatrix}.$$

Passive bilateral reciprocity holds identically because $\det = AD - BC = \cosh^2(\gamma\ell) - \sinh^2(\gamma\ell) = 1$.

### 2.2 Reduction to Nominal-$\Pi$ Parameters

Noting that $\gamma\ell = \sqrt{z'y'}\,\ell = \sqrt{ZY}$, $Z_c \gamma\ell = Z$, and $\gamma\ell / Z_c = Y$, expand the exact hyperbolic entries in Maclaurin series for small electrical length $|\gamma\ell| \ll 1$:

$$A = D = \cosh(\gamma\ell) = 1 + \frac{ZY}{2} + \frac{(ZY)^2}{24} + \cdots, \qquad B = Z\,\frac{\sinh(\gamma\ell)}{\gamma\ell} = Z\left(1 + \frac{ZY}{6} + \cdots\right).$$

Truncating $A$ at $O(ZY)$ and $B$ at $O(1)$—while choosing $C$ to preserve $AD - BC = 1$ identically—recovers the symmetric **nominal-$\Pi$** model:

$$A_\Pi = D_\Pi = 1 + \frac{ZY}{2}, \qquad B_\Pi = Z, \qquad C_\Pi = Y\left(1 + \frac{ZY}{4}\right),$$

since $(1 + ZY/2)^2 - ZY(1 + ZY/4) = 1 + ZY + (ZY)^2/4 - ZY - (ZY)^2/4 = 1$. When exact long-line precision is needed inside nodal admittance solvers, the **equivalent-$\Pi$** retains the exact hyperbolic values via $Z_{\text{eq}} = Z\frac{\sinh(\gamma\ell)}{\gamma\ell}$ and $\frac{Y_{\text{eq}}}{2} = \frac{Y}{2}\frac{\tanh(\gamma\ell/2)}{\gamma\ell/2}$.

### 2.3 Lossless Limit: Surge Impedance Loading (SIL) and Exact Ferranti Rise

Setting $r' = g' = 0$ makes $\gamma = j\beta = j\omega\sqrt{L'C'}$ purely imaginary (phase velocity $v_p = \omega/\beta = 1/\sqrt{L'C'}$) and $Z_c = \sqrt{L'/C'}$ purely real. Hyperbolic functions convert to circular functions:

$$A = D = \cos(\beta\ell), \qquad B = j Z_c \sin(\beta\ell), \qquad C = j\frac{1}{Z_c}\sin(\beta\ell).$$

If the line terminates in a resistive load matched to its surge impedance ($\tilde{V}_R / \tilde{I}_R = Z_c$), then $A_2 = 0$ and the voltage profile is a pure traveling wave $\tilde{V}(x) = \tilde{V}_R e^{j\beta x}$ with strictly flat magnitude $|\tilde{V}(x)| = |\tilde{V}_R|$ everywhere. Locally, per-kilometer series magnetic reactive absorption equals shunt capacitive reactive generation:

$$\omega L' |\tilde{I}(x)|^2 = \omega L' \frac{|\tilde{V}(x)|^2}{Z_c^2} = \omega L' |\tilde{V}(x)|^2 \left(\frac{C'}{L'}\right) = \omega C' |\tilde{V}(x)|^2.$$

The resulting three-phase active power delivered at nominal voltage $V_{\text{LL}}$ is the **surge impedance loading (SIL)**:

$$\text{SIL} = 3\frac{V_\phi^2}{Z_c} = \frac{V_{\text{LL}}^2}{Z_c}.$$

Conversely, under open-circuit no-load conditions ($\tilde{I}_R = 0$), the exact lossless $ABCD$ equation $\tilde{V}_S = \cos(\beta\ell)\,\tilde{V}_R$ proves the **Ferranti effect**:

$$|\tilde{V}_R| = \frac{|\tilde{V}_S|}{\cos(\beta\ell)} \approx \frac{|\tilde{V}_S|}{1 - \frac{1}{2}\omega^2 L' C' \ell^2} > |\tilde{V}_S| \qquad \left(0 < \beta\ell < \frac{\pi}{2}\right).$$

Capacitive charging current flowing through series line inductance creates a leading voltage rise along the span that grows rapidly with $\ell^2$, forcing shunt inductive reactors on long lightly loaded EHV lines.

### 2.4 Short-Feeder Linearized $\Delta V\%$ and Ohmic Loss Derivation

On short radial feeders ($\beta\ell \ll 1$, $Y \approx 0$), setting $\tilde{V}_{R,\phi} = V_{R,\phi}\angle 0^\circ$ gives receiving current $\tilde{I}_R = (P - jQ)/(3 V_{R,\phi})$. Expanding $\tilde{V}_{S,\phi} = \tilde{V}_{R,\phi} + \tilde{I}_R(R + jX)$ yields:

$$\tilde{V}_{S,\phi} = \left(V_{R,\phi} + \frac{PR + QX}{3 V_{R,\phi}}\right) + j\left(\frac{PX - QR}{3 V_{R,\phi}}\right) = (V_{R,\phi} + \Delta V_\parallel) + j\Delta V_\perp.$$

When angular drop across the feeder is small ($|\Delta V_\perp| \ll V_{R,\phi}$), $|\tilde{V}_{S,\phi}| - V_{R,\phi} \approx \Delta V_\parallel$. Substituting $V_{R,\phi} = V_{\text{LL}}/\sqrt{3}$ gives the compact three-phase linearized fractional drop and exact three-phase ohmic loss:

$$\frac{\Delta V}{V_{\text{LL}}} \approx \frac{P R + Q X}{V_{\text{LL}}^2}, \qquad P_{\text{loss}} = 3 |I_R|^2 R = \frac{P^2 + Q^2}{V_{\text{LL}}^2} R.$$

With $P$ in $\text{MW}$, $Q$ in $\text{Mvar}$, $V_{\text{LL}}$ in $\text{kV}$, and $R, X$ in $\Omega$, the ratio $(PR + QX)/V_{\text{LL}}^2$ is directly dimensionless ($\text{MW}\cdot\Omega/\text{kV}^2 = 1$), so multiplying by $100$ yields $\Delta V_{\text{pct}}$. Doubling nominal feeder voltage $V_{\text{LL}}$ at fixed $(P, Q)$ and $R$ cuts both $\Delta V_{\text{pct}}$ and $P_{\text{loss}}$ by $4\times$.

## 3. Quantitative Scaling & Regime Comparison

| Line / Cable Regime | Electrical Length $\beta\ell$ (at $60\text{ Hz}$) | Typical $Z_c$ ($\Omega$) | Reactive Net Behavior | Required Two-Port Model | Primary Operating Constraint |
| --- | --- | --- | --- | --- | --- |
| Short LV/MV feeder ($< 50\text{ km}$) | $< 0.06\text{ rad}$ ($< 3.5^\circ$) | $300\text{–}400$ (OH) | Negligible $Y$; $P, Q$ drop | Series $Z = R + jX$ ($A = 1, C = 0$) | Thermal ampacity & $\Delta V\%$ sag |
| Medium HV overhead ($50\text{–}250\text{ km}$) | $0.06\text{–}0.32\text{ rad}$ | $280\text{–}380$ | $P < \text{SIL}$: capacitive; $P > \text{SIL}$: inductive | Nominal-$\Pi$ ($A = 1 + ZY/2$) | Voltage profile & thermal limit |
| Long EHV overhead ($> 250\text{ km}$) | $> 0.32\text{ rad}$ ($> 18^\circ$) | $240\text{–}320$ (bundled) | Strong Ferranti rise at light load | Exact hyperbolic $\cosh/\sinh(\gamma\ell)$ | Stability limit ($P \propto V^2/(Z_c\sin\beta\ell)$) & Ferranti |
| Underground XLPE cable ($10\text{–}60\text{ km}$) | High $C'$ ($10\text{–}20\times$ OH) | $25\text{–}60$ | Massive charging vars ($\text{SIL} \gg S_{\text{therm}}$) | Equivalent-$\Pi$ even at $30\text{ km}$ | Charging current saturates ampacity (critical length) |
| Matched loading ($P = \text{SIL}$) | Any $\beta\ell < \pi/2$ | $Z_c = \sqrt{L'/C'}$ | Zero net var consumption | Flat voltage ($|V_S| = |V_R|$) | Natural benchmark for shunt compensation |

## 4. Worked Example: Feeder Drop and Loss on `SynthFeeder-3`

Consider a synthetic $12.47\text{ kV}$, $60\text{ Hz}$ three-phase distribution feeder `SynthFeeder-3` with $R = 1.40\ \Omega$ and $X = 2.80\ \Omega$ per phase serving $P = 3.50\text{ MW}$ and $Q = 1.60\text{ Mvar}$ at the receiving bus.

1. **Percent voltage drop:**
   $$\Delta V_{\text{pct}} \approx \frac{3.50 \times 1.40 + 1.60 \times 2.80}{12.47^2} \times 100\% = \frac{4.90 + 4.48}{155.50} \times 100\% = 6.032\%.$$
2. **Three-phase ohmic loss:**
   $$P_{\text{loss}} = \frac{3.50^2 + 1.60^2}{12.47^2} \times 1.40 = \frac{14.81}{155.50} \times 1.40 = 0.1333\text{ MW} = 133.3\text{ kW}.$$
3. **Effect of local capacitor bank supplying $Q_C = 1.60\text{ Mvar}$ ($Q \to 0$):** Voltage drop falls to $4.90/155.50 \times 100\% = 3.151\%$, and ohmic loss drops to $(3.50^2/155.50)\times 1.40 = 110.2\text{ kW}$.
4. **Long-line Ferranti contrast:** On a lossless $230\text{ kV}$ line ($\beta = 1.28\times 10^{-3}\text{ rad/km}$, $\ell = 300\text{ km}$, $\beta\ell = 0.384\text{ rad}$), open-circuit receiving voltage jumps to $V_R = 230/\cos(0.384) = 248.1\text{ kV}$ ($+7.9\%$), illustrating why shunt capacitance cannot be dropped at EHV transmission lengths.

## 5. Model Breakdown & Engineering Confounders

- **Transverse drop $\Delta V_\perp$ under heavy active flow:** Dropping $\Delta V_\perp = (PX - QR)/(3V_{R,\phi})$ underestimates voltage magnitude difference whenever line phase angle exceeds $\sim 10^\circ$ ($PX / V_{\text{LL}}^2 \gtrsim 0.15$), particularly on high-$X/R$ ties where exact phasor power flow is required.
- **Skin effect, temperature rise, and conductor sag:** AC resistance rises above DC resistance via skin and proximity effects and increases with conductor temperature under high ambient heat or low wind speed, coupling thermal ampacity directly to mechanical sag clearances.
- **Untransposed geometry and earth return:** Real three-phase overhead corridors have asymmetric phase spacings; without periodic transposition, unequal mutual inductances couple positive, negative, and zero sequences, and ground-return currents follow frequency-dependent Carson earth-return impedances.
- **Electromagnetic switching and lightning transients:** Steady-state phasor $ABCD$ matrices capture $50/60\text{ Hz}$ sinusoidal behavior only; breaker energization and lightning strikes excite microsecond traveling waves governed by time-domain Bergeron reflections at impedance discontinuities.

All feeder and transmission parameters are synthetic teaching data and provide no utility planning approval, electrical licensing qualification, or field clearance guidance.
