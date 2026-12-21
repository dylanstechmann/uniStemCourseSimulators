# Helmholtz and Gibbs Energies, Maxwell Relations, and Thermodynamic Identities

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Fundamental Thermodynamic Equations and Free-Energy Spontaneity

Combining the First Law ($dU = \delta q + \delta w$) and Second Law ($dS \ge \delta q / T$) for a closed system of fixed composition with only $P$–$V$ work produces the fundamental inequality $dU \le T\,dS - P\,dV$, with equality for reversible changes:

$$dU = T\,dS - P\,dV.$$

Because entropy $S$ is difficult to hold constant in laboratory experiments, we transform independent variables from $(S, V)$ to directly controllable $(T, V)$ or $(T, P)$ by defining the **Helmholtz energy** $A = U - T S$ and **Gibbs energy** $G = H - T S = U + P V - T S$:

$$dA = -S\,dT - P\,dV, \qquad dG = -S\,dT + V\,dP.$$

Under isothermal, isochoric constraints ($dT = 0, dV = 0$), the Clausius inequality reduces to $dA \le 0$ and $-\Delta A$ bounds the maximum total reversible work $-w_{\text{tot,max}}$ extractable from the system. Under isothermal, isobaric constraints ($dT = 0, dP = 0$), spontaneity requires $dG \le 0$, and $-\Delta G$ equals the maximum **non-expansion work** $-w_{\text{non-exp,max}}$ (such as reversible electrical work in a galvanic cell).

## 2. The Four Maxwell Relations and Measurable $P$–$V$–$T$ Slopes

Because $U(S, V)$, $H(S, P)$, $A(T, V)$, and $G(T, P)$ are exact thermodynamic state functions, equating their mixed second partial derivatives yields the four **Maxwell relations**:

1. $\left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial P}{\partial S}\right)_V$ (from $dU = T\,dS - P\,dV$)
2. $\left(\frac{\partial T}{\partial P}\right)_S = \left(\frac{\partial V}{\partial S}\right)_P$ (from $dH = T\,dS + V\,dP$)
3. $\left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial P}{\partial T}\right)_V$ (from $dA = -S\,dT - P\,dV$)
4. $\left(\frac{\partial S}{\partial P}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_P$ (from $dG = -S\,dT + V\,dP$)

Relations (3) and (4) are operational workhorses: they convert unmeasurable isothermal entropy derivatives directly into experimentally measurable thermal expansion $\alpha = \frac{1}{V}(\partial V/\partial T)_P$ and compressibility $\kappa_T = -\frac{1}{V}(\partial V/\partial P)_T$.

## 3. First-Principles Derivation: Legendre Transforms, Maxwell Identities, Gibbs–Helmholtz, and Stability Convexity

### 3.1 Mathematical Structure of Legendre Transforms ($U \to H, A, G$)

Replacing an independent variable $x$ of a smooth convex function $f(x)$ with its slope $p = df/dx$ cannot be done merely by inverting $x(p)$ into $f(x(p))$, because specifying $f$ as a function of $p$ discards an arbitrary integration constant (multiple shifted curves share the same slope map). The **Legendre transform** preserves full information by recording the intercept of each tangent line:

$$f^*(p) = f(x) - p x \implies df^* = df - p\,dx - x\,dp = -x\,dp.$$

Applying this exact geometric construction to $U(S, V)$ with conjugate slopes $T = (\partial U/\partial S)_V$ and $-P = (\partial U/\partial V)_S$ generates the entire thermodynamic potential quartet:

- **Enthalpy** (transforming $V \to -P$): $H(S, P) = U - (-P)V = U + P V$, giving $dH = T\,dS + V\,dP$.
- **Helmholtz energy** (transforming $S \to T$): $A(T, V) = U - T S$, giving $dA = -S\,dT - P\,dV$.
- **Gibbs energy** (transforming both $S \to T$ and $V \to -P$): $G(T, P) = U - T S + P V$, giving $dG = -S\,dT + V\,dP$.

Each potential is uniquely minimized at equilibrium when its own natural variables are held fixed.

### 3.2 Maxwell Relations, Thermodynamic Equations of State, and Heat-Capacity Pressure Dependence

Dividing $dU = T\,dS - P\,dV$ by $dV$ at constant $T$ and substituting Maxwell relation (3) yields the first thermodynamic equation of state; dividing $dH = T\,dS + V\,dP$ by $dP$ at constant $T$ and substituting Maxwell relation (4) yields the second:

$$\left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial S}{\partial V}\right)_T - P = T\left(\frac{\partial P}{\partial T}\right)_V - P, \qquad \left(\frac{\partial H}{\partial P}\right)_T = T\left(\frac{\partial S}{\partial P}\right)_T + V = V - T\left(\frac{\partial V}{\partial T}\right)_P = V(1 - \alpha T).$$

Differentiating both equations once more with respect to $T$ (and invoking $C_V = (\partial U/\partial T)_V$, $C_P = (\partial H/\partial T)_P$) reveals how heat capacities respond to volume and pressure purely from $P$–$V$–$T$ curvature:

$$\left(\frac{\partial C_V}{\partial V}\right)_T = T\left(\frac{\partial^2 P}{\partial T^2}\right)_V, \qquad \left(\frac{\partial C_P}{\partial P}\right)_T = -T\left(\frac{\partial^2 V}{\partial T^2}\right)_P.$$

For isenthalpic Joule–Thomson throttling ($dH = 0$), applying Euler's cyclic triple-product rule to $H(T, P)$ connects $\mu_{\text{JT}} = (\partial T/\partial P)_H$ directly to the second thermodynamic equation of state:

$$\mu_{\text{JT}} = \left(\frac{\partial T}{\partial P}\right)_H = -\frac{(\partial H/\partial P)_T}{(\partial H/\partial T)_P} = -\frac{1}{C_P}\left(\frac{\partial H}{\partial P}\right)_T = \frac{V(\alpha T - 1)}{C_P}.$$

Ideal gases obey $\alpha T = 1$, giving $\mu_{\text{JT}}^{\text{id}} = 0$. Real gases cool on throttling ($\mu_{\text{JT}} > 0$) when $\alpha T > 1$ (attractions dominate) and warm ($\mu_{\text{JT}} < 0$) when $\alpha T < 1$ (excluded-volume repulsion dominates).

### 3.3 Gibbs–Helmholtz Equation and Exact Nonzero-$\Delta_r C_P^\circ$ Integration

Differentiating $G/T$ with respect to $T$ at constant $P$ by the quotient rule and inserting $(\partial G/\partial T)_P = -S$ together with $G + T S = H$ yields the **Gibbs–Helmholtz equation**:

$$\left(\frac{\partial (G/T)}{\partial T}\right)_P = \frac{T(\partial G/\partial T)_P - G}{T^2} = \frac{-T S - G}{T^2} = -\frac{H}{T^2}.$$

Changing variable to $1/T$ ($d(1/T) = -dT / T^2$) produces the equivalent linear-slope form $\left(\frac{\partial(\Delta_r G^\circ/T)}{\partial(1/T)}\right)_P = \Delta_r H^\circ(T)$. When $\Delta_r C_P^\circ$ is constant (not necessarily zero), Kirchhoff's law gives $\Delta_r H^\circ(T) = \Delta_r H^\circ(T_1) + \Delta_r C_P^\circ(T - T_1)$. Integrating $-\Delta_r H^\circ(T)/T^2$ from $T_1$ to $T_2$:

$$\frac{\Delta_r G^\circ(T_2)}{T_2} - \frac{\Delta_r G^\circ(T_1)}{T_1} = \left[\Delta_r H^\circ(T_1) - T_1 \Delta_r C_P^\circ\right]\left(\frac{1}{T_2} - \frac{1}{T_1}\right) - \Delta_r C_P^\circ\ln\!\left(\frac{T_2}{T_1}\right).$$

Multiplying through by $T_2$ yields the exact temperature-extrapolated reaction free energy:

$$\Delta_r G^\circ(T_2) = \frac{T_2}{T_1}\Delta_r G^\circ(T_1) + \Delta_r H^\circ(T_1)\left(1 - \frac{T_2}{T_1}\right) + \Delta_r C_P^\circ\left[(T_2 - T_1) - T_2\ln\!\left(\frac{T_2}{T_1}\right)\right].$$

Setting $\Delta_r C_P^\circ = 0$ immediately recovers the standard constant-enthalpy Gibbs–Helmholtz formula.

### 3.4 Natural-Variable Convexity and Thermodynamic Stability Inequalities

At equilibrium, isolated entropy is maximized ($\delta^2 S \le 0$), which equivalently requires internal energy $U(S, V)$ to be **jointly convex** ($\delta^2 U \ge 0$) against any thermal or mechanical fluctuation. Evaluating the Hessian entries of $U(S, V)$ gives thermal and adiabatic mechanical stability:

$$\left(\frac{\partial^2 U}{\partial S^2}\right)_V = \left(\frac{\partial T}{\partial S}\right)_V = \frac{T}{C_V} > 0 \implies C_V > 0, \qquad \left(\frac{\partial^2 U}{\partial V^2}\right)_S = -\left(\frac{\partial P}{\partial V}\right)_S = \frac{1}{V\kappa_S} > 0 \implies \kappa_S > 0.$$

Each Legendre transform flips curvature sign along the transformed coordinate:
- **$A(T, V)$** is concave in $T$ and convex in $V$: $(\partial^2 A/\partial T^2)_V = -C_V/T < 0$ and $(\partial^2 A/\partial V^2)_T = 1/(V\kappa_T) > 0$.
- **$G(T, P)$** is **jointly concave** in $(T, P)$, with negative diagonal second derivatives and strictly positive Hessian determinant:

$$\left(\frac{\partial^2 G}{\partial T^2}\right)_P = -\frac{C_P}{T} < 0, \qquad \left(\frac{\partial^2 G}{\partial P^2}\right)_T = -V\kappa_T < 0, \qquad \frac{\partial^2 G}{\partial T\,\partial P} = V\alpha,$$

$$\det\mathbf{H}_G = \left(-\frac{C_P}{T}\right)(-V\kappa_T) - (V\alpha)^2 = \frac{V\kappa_T}{T}\left(C_P - \frac{T V \alpha^2}{\kappa_T}\right) = \frac{V\kappa_T C_V}{T} > 0.$$

Because $\det\mathbf{H}_G > 0$ requires $C_P > T V \alpha^2/\kappa_T$ and $\kappa_T > T V \alpha^2/C_P = \kappa_T - \kappa_S$, stability convexity simultaneously guarantees the Le Châtelier hierarchy $C_P \ge C_V > 0$ and $\kappa_T \ge \kappa_S > 0$.

## 4. Quantitative Scaling and Regime Comparison

| Potential | Natural variables | Legendre definition | Exact differential | Curvature (stability) | Equilibrium criterion |
| --- | --- | --- | --- | --- | --- |
| Internal energy $U$ | $(S, V, \{n_i\})$ | Primitive energy | $T\,dS - P\,dV + \sum \mu_i dn_i$ | Convex in $S$, convex in $V$ | Minimum at fixed $(S, V, \{n_i\})$ |
| Enthalpy $H$ | $(S, P, \{n_i\})$ | $U + P V$ | $T\,dS + V\,dP + \sum \mu_i dn_i$ | Convex in $S$, concave in $P$ | Minimum at fixed $(S, P, \{n_i\})$ |
| Helmholtz $A$ | $(T, V, \{n_i\})$ | $U - T S$ | $-S\,dT - P\,dV + \sum \mu_i dn_i$ | Concave in $T$, convex in $V$ | Minimum at fixed $(T, V, \{n_i\})$ |
| Gibbs $G$ | $(T, P, \{n_i\})$ | $U - T S + P V$ | $-S\,dT + V\,dP + \sum \mu_i dn_i$ | Concave in $T$, concave in $P$ | Minimum at fixed $(T, P, \{n_i\})$ |
| Grand potential $\Omega_G$ | $(T, V, \{\mu_i\})$ | $A - \sum \mu_i n_i$ | $-S\,dT - P\,dV - \sum n_i d\mu_i$ | Concave in $T$, concave in $\mu_i$ | Minimum for open system at fixed $(T, V, \{\mu_i\})$ |

## 5. Worked Example: Gibbs–Helmholtz Extrapolation and Joule–Thomson Cooling

Suppose a synthetic solid-state isomerization has $\Delta_r G^\circ(298.15\text{ K}) = +4.50\text{ kJ/mol}$ and temperature-independent $\Delta_r H^\circ = +18.00\text{ kJ/mol}$:

1. **Gibbs–Helmholtz evaluation at $T_2 = 398.15\text{ K}$:**
   $$\frac{\Delta_r G^\circ(T_2)}{T_2} = \frac{\Delta_r G^\circ(T_1)}{T_1} + \Delta_r H^\circ\left(\frac{1}{T_2} - \frac{1}{T_1}\right) = \frac{4.50}{298.15} + 18.00\left(\frac{1}{398.15} - \frac{1}{298.15}\right) = -0.0000756\text{ kJ/(mol}\cdot\text{K)},$$
   so $\Delta_r G^\circ(398.15\text{ K}) = -0.0301\text{ kJ/mol}$ (crossing from nonspontaneous to spontaneous).

Separately, for a synthetic fluid with $V_m = 2.40 \times 10^{-2}\text{ m}^3/\text{mol}$, $\alpha = 4.10 \times 10^{-3}\text{ K}^{-1}$, $T = 300.0\text{ K}$, and $C_{P,m} = 36.0\text{ J/(mol}\cdot\text{K)}$:
2. **Joule–Thomson coefficient:**
   $$\mu_{\text{JT}} = \frac{0.0240\,(4.10 \times 10^{-3} \times 300.0 - 1)}{36.0} = \frac{0.0240 \times 0.230}{36.0} = 1.533 \times 10^{-4}\text{ K/Pa} = 15.33\text{ K/bar}.$$

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Neglecting $\Delta_r C_P^\circ$ across wide $T$ windows:** In aqueous biochemical or ionic-solvation reactions (where structured hydration shells melt with $T$), $|\Delta_r C_P^\circ|$ often reaches $100\text{–}400\text{ J/(mol}\cdot\text{K)}$, causing constant-$\Delta_r H^\circ$ Gibbs–Helmholtz extrapolations over $100\text{ K}$ to err by several $\text{kJ/mol}$ and even predict the wrong stability sign.
2. **Phase-boundary discontinuities in second derivatives:** At first-order phase transitions, first derivatives $S$ and $V$ jump discontinuously so $C_P$ and $\kappa_T$ diverge as delta functions; Maxwell relations apply strictly within single homogeneous phases.
3. **Kinetic-energy and heat-leak confounders in throttling valves:** Experimental $\mu_{\text{JT}}$ measurements assume steady adiabatic flow with negligible upstream/downstream velocity difference ($\Delta(\frac{1}{2}v^2) \approx 0$); choked supersonic nozzle flow or radial heat conduction across porous plugs contaminates apparent $(\partial T/\partial P)_H$.
4. **Metastable superheated/supercooled branches:** Inside the binodal but outside the spinodal ($\kappa_T > 0$ locally), fluids remain locally stable to small fluctuations while globally unstable relative to phase separation; local concavity of $G(T, P)$ cannot by itself exclude a lower-free-energy separated phase.

### 6.2 Scope Boundaries

All examples and parameters above are synthetic analytical exercises. No cryogenic liquefaction plant engineering, industrial pressure-vessel operations, or clinical/regulatory claims are implied.
