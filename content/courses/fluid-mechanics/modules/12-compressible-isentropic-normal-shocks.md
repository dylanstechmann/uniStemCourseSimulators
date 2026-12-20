# Compressible Flow: Acoustic Speed, Isentropic Area–Mach Relations, and Normal Shocks

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no propulsion-hardware testing or aerospace design-certification claims.

## 1. Acoustic Speed, Mach Number, and Stagnation Properties

When flow speed approaches or exceeds the speed of sound $a = \sqrt{(\partial p / \partial \rho)_s}$, density variations become dynamically coupled to velocity. For a calorically perfect ideal gas ($p = \rho R T$, constant specific heat ratio $k = \gamma = c_p / c_v$), isentropic speed of sound is $a = \sqrt{\gamma R T} = \sqrt{k R T}$ and the local Mach number is $M = V / a$. Compressibility density changes exceed $5\%$ once $M > 0.3$.

Bringing a steady, adiabatic flow to rest defines **stagnation enthalpy** $h_0 = h + V^2/2$ and **stagnation temperature** $T_0$, which stays strictly conserved across any steady adiabatic process—including irreversible normal shocks:
$$\frac{T_0}{T} = 1 + \frac{\gamma - 1}{2} M^2.$$
If deceleration is also reversible (isentropic), stagnation pressure $p_0$ and density $\rho_0$ satisfy:
$$\frac{p_0}{p} = \left(1 + \frac{\gamma - 1}{2} M^2\right)^{\frac{\gamma}{\gamma - 1}}, \qquad \frac{\rho_0}{\rho} = \left(1 + \frac{\gamma - 1}{2} M^2\right)^{\frac{1}{\gamma - 1}}.$$

## 2. Quasi-1D Isentropic Nozzles and Normal Shock Waves

In a steady, isentropic variable-area duct, area changes couple to velocity via $\frac{dA}{A} = (M^2 - 1)\frac{dV}{V}$, locking sonic conditions ($M = 1$) to a throat ($dA = 0$) of area $A^*$:
$$\frac{A}{A^*} = \frac{1}{M}\left\{\frac{2}{\gamma + 1}\left(1 + \frac{\gamma - 1}{2} M^2\right)\right\}^{\frac{\gamma + 1}{2(\gamma - 1)}}.$$
Once a converging nozzle reaches backpressure $p_b / p_0 \le \{2/(\gamma + 1)\}^{\gamma/(\gamma - 1)}$ ($0.5283$ for $\gamma = 1.40$), exit flow chokes at $M = 1$ and mass flow rate plateaus.

Across a stationary **normal shock**, supersonic flow ($M_1 > 1$) compresses irreversibly to subsonic flow ($M_2 < 1$) at constant $T_0$ while generating entropy ($\Delta s > 0$) and losing stagnation pressure ($p_{02} < p_{01}$):
$$M_2^2 = \frac{M_1^2 + \frac{2}{\gamma - 1}}{\frac{2\gamma}{\gamma - 1} M_1^2 - 1}, \qquad \frac{p_2}{p_1} = 1 + \frac{2\gamma}{\gamma + 1}(M_1^2 - 1),$$
$$\frac{p_{02}}{p_{01}} = \left\{\frac{(\gamma + 1) M_1^2}{(\gamma - 1) M_1^2 + 2}\right\}^{\frac{\gamma}{\gamma - 1}} \left\{\frac{\gamma + 1}{2\gamma M_1^2 - (\gamma - 1)}\right\}^{\frac{1}{\gamma - 1}}.$$

## 3. First-Principles Derivation

### A. Acoustic Wave Speed $a = \sqrt{k R T}$ and Isentropic Stagnation Ratios

Consider an infinitesimal, planar pressure disturbance ($dp, d\rho, dV$) propagating leftward at speed $a$ into quiescent gas ($p, \rho$). Transforming into a control volume moving with the wave makes the flow steady: gas enters at velocity $a$ and exits at $a - dV$. Conservation of 1D mass and momentum across the thin wave give:
$$\rho a = (\rho + d\rho)(a - dV) \implies \rho\,dV = a\,d\rho \quad (\text{dropping } d\rho\,dV),$$
$$p - (p + dp) = \rho a\{(a - dV) - a\} \implies dp = \rho a\,dV.$$
Eliminating $\rho\,dV$ proves $a^2 = dp/d\rho$. Because infinitesimal acoustic compression involves negligible gradients and no heat transfer across the rapid wave, it is reversible and adiabatic (isentropic):
$$a = \sqrt{\left(\frac{\partial p}{\partial \rho}\right)_s}.$$
For a calorically perfect ideal gas obeying $p/\rho^\gamma = \text{const}$ ($\gamma = k = c_p/c_v$) and $p = \rho R T$, differentiating gives $(\partial p/\partial \rho)_s = \gamma p / \rho = \gamma R T$, proving $a = \sqrt{\gamma R T} = \sqrt{k R T}$.

In steady adiabatic flow, $c_p T_0 = c_p T + V^2 / 2$. Dividing by $c_p T$ and substituting $c_p = \frac{\gamma R}{\gamma - 1}$ and $a^2 = \gamma R T$ proves:
$$\frac{T_0}{T} = 1 + \frac{V^2}{2 c_p T} = 1 + \frac{\gamma - 1}{2}\frac{V^2}{\gamma R T} = 1 + \frac{\gamma - 1}{2}M^2.$$
For an isentropic process, Gibbs' relation $T\,ds = c_p\,dT - \frac{RT}{p}\,dp = 0$ integrates to $p_0/p = (T_0/T)^{\gamma/(\gamma-1)}$ and $\rho_0/\rho = (T_0/T)^{1/(\gamma-1)}$.

### B. Area–Mach Differential Relation and Choked Mass-Flux Theorem

Differentiate steady quasi-1D continuity $\ln(\rho A V) = \text{const}$:
$$\frac{d\rho}{\rho} + \frac{dA}{A} + \frac{dV}{V} = 0.$$
In frictionless adiabatic (isentropic) flow, Euler's momentum balance reads $dp + \rho V\,dV = 0$, and isentropic thermodynamics supplies $dp = a^2\,d\rho$. Eliminating $dp$ yields $\frac{d\rho}{\rho} = -\frac{V^2}{a^2}\frac{dV}{V} = -M^2\frac{dV}{V}$. Substituting into differential continuity proves the **area–Mach relation**:
$$\frac{dA}{A} = (M^2 - 1)\frac{dV}{V}.$$
When $M < 1$, $(M^2 - 1) < 0$, so acceleration ($dV > 0$) requires convergence ($dA < 0$); when $M > 1$, $(M^2 - 1) > 0$, so acceleration requires divergence ($dA > 0$). Reaching $M = 1$ requires a minimum area throat ($dA = 0$). Evaluating $\dot{m} = \rho^* A^* a^*$ at the sonic throat using $T^*/T_0 = \frac{2}{\gamma+1}$ and $\rho^*/\rho_0 = \left(\frac{2}{\gamma+1}\right)^{1/(\gamma-1)}$ proves the **choked mass-flow limit**:
$$\dot{m}_{\max} = \rho_0 \left(\frac{2}{\gamma + 1}\right)^{\frac{1}{\gamma - 1}} A^* \sqrt{\gamma R T_0 \frac{2}{\gamma + 1}} = \frac{p_0 A^*}{\sqrt{T_0}}\sqrt{\frac{\gamma}{R}}\left(\frac{2}{\gamma + 1}\right)^{\frac{\gamma + 1}{2(\gamma - 1)}}.$$

### C. Rankine–Hugoniot Normal-Shock Relations and Entropy-Generation Proof

Across a stationary 1D normal shock of negligible thickness, mass, momentum, and adiabatic energy balances read:
$$\rho_1 V_1 = \rho_2 V_2 = G, \qquad p_1 + \rho_1 V_1^2 = p_2 + \rho_2 V_2^2, \qquad \frac{\gamma}{\gamma - 1}\frac{p_1}{\rho_1} + \frac{V_1^2}{2} = \frac{\gamma}{\gamma - 1}\frac{p_2}{\rho_2} + \frac{V_2^2}{2} = \frac{\gamma + 1}{2(\gamma - 1)}a^{*2},$$
where $a^* = \sqrt{\frac{2\gamma}{\gamma+1}R T_0}$ is the constant critical sonic speed conserved across the adiabatic shock. Dividing the momentum balance by $G = \rho V$ yields $\frac{p_2}{\rho_2 V_2} - \frac{p_1}{\rho_1 V_1} = V_1 - V_2$. Substituting $p/\rho$ from the energy balance into this momentum equation and canceling $(V_1 - V_2) \neq 0$ proves the **Prandtl shock relation**:
$$V_1 V_2 = a^{*2} \implies M_1^* M_2^* = 1.$$
Converting $M^*$ to $M$ via $M^{*2} = \frac{(\gamma+1)M^2}{(\gamma-1)M^2 + 2}$ directly recovers $M_2^2(M_1)$ and the static pressure jump $p_2/p_1 = 1 + \frac{2\gamma}{\gamma+1}(M_1^2 - 1)$. Eliminating $V_1, V_2$ between mass, momentum, and enthalpy yields the purely thermodynamic **Rankine–Hugoniot adiabat**:
$$\frac{\rho_2}{\rho_1} = \frac{\frac{\gamma + 1}{\gamma - 1}\left(\frac{p_2}{p_1}\right) + 1}{\left(\frac{p_2}{p_1}\right) + \frac{\gamma + 1}{\gamma - 1}},$$
which approaches a finite strong-shock density ceiling $\rho_2 / \rho_1 \to (\gamma + 1)/(\gamma - 1)$ ($= 6.0$ for $\gamma = 1.40$) even as $M_1 \to \infty$ and $p_2/p_1 \to \infty$.

Finally, evaluating the ideal-gas entropy jump between stagnation states ($T_{02} = T_{01}$) proves:
$$\Delta s = s_2 - s_1 = c_p\ln\!\left(\frac{T_{02}}{T_{01}}\right) - R\ln\!\left(\frac{p_{02}}{p_{01}}\right) = -R\ln\!\left(\frac{p_{02}}{p_{01}}\right).$$
Expanding $\Delta s / R$ in powers of weak-shock strength $\epsilon = M_1^2 - 1$ reveals exact cancellation of first- and second-order terms:
$$\frac{\Delta s}{R} = \frac{2\gamma}{3(\gamma + 1)^2}(M_1^2 - 1)^3 + O\bigl((M_1^2 - 1)^4\bigr).$$
This cubic proof establishes both why weak shocks ($M_1 \approx 1.05$) are nearly isentropic and why Second-Law non-negativity ($\Delta s \ge 0$) strictly forbids rarefaction shocks ($M_1 < 1 \implies \Delta s < 0$).

## 4. Quantitative Scaling & Regime Comparison

| Compressible Regime | Mach Criterion | Governing Area / Density Behavior | Entropy & Stagnation Loss |
| --- | --- | --- | --- |
| Incompressible limit | $M < 0.3$ | $\Delta\rho/\rho < 4.5\%$; Bernoulli accurate | Isentropic ($p_0 = p + \frac{1}{2}\rho V^2$) |
| High-subsonic compressible | $0.3 \le M < 0.8$ | Converging accelerates; density drops noticeably | Isentropic outside viscous boundary layers |
| Transonic & choked throat | $0.8 \le M \le 1.2$ | $dA/A \approx 0$ at $M = 1$; $\dot{m}$ locked at $\dot{m}_{\max}$ | Weak normal shocks ($\Delta s \propto (M_1^2-1)^3$) |
| Supersonic isentropic | $1.2 < M < 5$ | Diverging nozzle accelerates; $A/A^* > 1$ | Reversible unless shocks/friction occur |
| Strong normal shock | $M_1 \gg 1$ | $\rho_2/\rho_1 \to \frac{\gamma+1}{\gamma-1}$; $M_2 \to \sqrt{\frac{\gamma-1}{2\gamma}}$ | Severe irreversible $p_{02}/p_{01} \ll 1$ |

## 5. Worked Example: Isentropic Stagnation and Normal Shock Jump

Consider air ($\gamma = 1.40$) at $M_1 = 2.00$, static pressure $p_1 = 50.0\text{ kPa}$, and $T_1 = 250\text{ K}$ entering a normal shock:
1. **Upstream stagnation pressure:**
   $$p_{01} = 50.0\left(1 + 0.2 \times 2.00^2\right)^{3.5} = 50.0(1.80)^{3.5} = 391.2\text{ kPa}.$$
2. **Downstream Mach number:**
   $$M_2^2 = \frac{2.00^2 + 5.0}{7.0 \times 2.00^2 - 1.0} = \frac{9.0}{27.0} = \frac{1}{3} \implies M_2 = 0.5774.$$
3. **Stagnation pressure recovery:**
   $$\frac{p_{02}}{p_{01}} = \left(\frac{2.4 \times 4.0}{0.4 \times 4.0 + 2.0}\right)^{3.5}\left(\frac{2.4}{2.8 \times 4.0 - 0.4}\right)^{2.5} = (2.6667)^{3.5}(0.2222)^{2.5} = 0.7209,$$
   yielding $p_{02} = 0.7209 \times 391.2 = 282.0\text{ kPa}$, static pressure jump $p_2/p_1 = 4.50$, and specific entropy rise $\Delta s = -287\ln(0.7209) = +93.9\text{ J/(kg}\cdot\text{K)}$.

## 6. Model Breakdown & Experimental Confounders

1. **Shock–boundary-layer interaction (SBLI):** The abrupt adverse pressure jump $p_2/p_1$ across a normal shock in a real diverging nozzle separates the turbulent wall boundary layer, bifurcating the planar shock into a curved $\lambda$-shock train with lower pressure recovery than 1D Rankine–Hugoniot predicts.
2. **Thermally imperfect / real-gas vibrational excitation:** Above $T \gtrsim 800\text{ K}$ (high-Mach stagnation or strong hypersonic shocks), diatomic vibrational modes activate so $c_p(T)$ rises and $\gamma$ drops below $1.40$, followed by $\text{O}_2/\text{N}_2$ dissociation above $2500\text{ K}$.
3. **Duct wall friction (Fanno) and heat addition (Rayleigh):** In long constant-area pipes, wall friction alone drives both subsonic and supersonic flows monotonically toward sonic choking ($M \to 1$), shifting effective choking mass flux below the ideal isentropic throat formula.
4. **Condensation shocks in moist air nozzles:** Rapid supersonic expansion drops static temperature below the water-vapor dew point, triggering nonequilibrium condensation heat release that creates pressure disturbances mimicking weak oblique shocks.

All gas-dynamic states here are synthetic instructional models and provide no propulsion-hardware testing, airworthiness certification, or pressure-vessel design approval.
