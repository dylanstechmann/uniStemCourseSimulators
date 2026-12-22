# State properties, energy balances and binary phase equilibrium

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$ and $B$ with declared synthetic $K$ values and no real mixture, equipment rating, or operating claims.

## 1. Thermodynamic State, Path Quantities, and Control-Volume Laws

Thermodynamic modeling starts with an explicit boundary separating **state functions**—specific internal energy $\hat{U}$, enthalpy $\hat{H} = \hat{U} + P\hat{V}$, and entropy $\hat{S}$, which depend solely on equilibrium state $(T, P, \{x_i\}, \text{phase})$ and integrate to zero around closed cycles—from **path quantities** (heat transfer $\dot{Q}$ and shaft work $\dot{W}_s$). The **First Law** enforces energy conservation across the boundary, while the **Second Law** enforces nonnegative entropy generation ($\dot{S}_{\text{gen}} \ge 0$) and quantifies irreversible lost work $\dot{W}_{\text{lost}} = T_0\,\dot{S}_{\text{gen}}$.

Every reduced energy equation carries strict domain limits. A steady single-phase synthetic stream ($\dot{m} = 5\text{ kg/s}$, constant $c_p = 2\text{ kJ/(kg}\cdot\text{K)}$) warmed from $8\ ^\circ\text{C}$ to $20\ ^\circ\text{C}$ ($\Delta T = 12\text{ K}$) requires $\dot{Q} = 5 \times 2 \times 12 = 120\text{ kW}$ only when phase change, reaction enthalpy, shaft work, accumulation, and kinetic/potential changes are genuinely absent.

## 2. First-Principles Derivation

### A. Open-System Steady-Flow Energy Equation and Sensible–Latent–Reactive Paths

For an open control volume crossed by bulk streams $j$, applying the First Law while separating boundary flow work $P_j \hat{V}_j$ from shaft work $\dot{W}_s$ yields the unsteady energy balance:

$$\frac{\mathrm{d}E_{\text{CV}}}{\mathrm{d}t} = \sum_{j \in \text{in}} \dot{m}_j \left(\hat{H}_j + \frac{v_j^2}{2} + g z_j\right) - \sum_{j \in \text{out}} \dot{m}_j \left(\hat{H}_j + \frac{v_j^2}{2} + g z_j\right) + \dot{Q} + \dot{W}_s,$$

where $\dot{Q} > 0$ denotes heat added to the system and $\dot{W}_s > 0$ denotes shaft work done on the fluid. At steady state ($\mathrm{d}E_{\text{CV}}/\mathrm{d}t = 0$) with negligible kinetic, potential, and shaft-work terms, the Steady-Flow Energy Equation (SFEE) reduces to total enthalpy accounting:

$$\dot{Q} = \sum_{j \in \text{out}} \dot{m}_j \hat{H}_j - \sum_{j \in \text{in}} \dot{m}_j \hat{H}_j.$$

Because enthalpy is a state function, any change from subcooled liquid at $T_{\text{in}}$ to a two-phase vapor–liquid mixture of vapor mass fraction $\psi \in [0, 1]$ at saturation temperature $T_{\text{sat}}$ decomposes along a hypothetical reversible path into sensible heating plus partial latent vaporization:

$$\Delta\hat{H} = \int_{T_{\text{in}}}^{T_{\text{sat}}} c_{p,L}(T)\,\mathrm{d}T + \psi\,\Delta\hat{H}_{\text{vap}}(T_{\text{sat}}).$$

Under constant liquid heat capacity $c_{p,L}$, the required vaporizer duty is

$$\dot{Q} = \dot{m}\left[c_{p,L}(T_{\text{sat}} - T_{\text{in}}) + \psi\,\Delta\hat{H}_{\text{vap}}\right].$$

When chemical reaction of extent $\dot{\xi}$ also occurs, Hess's law constructs a three-step reference path at $T_{\text{ref}}$:

$$\dot{Q} = \dot{\xi}\,\Delta H_{\text{rxn}}^\circ(T_{\text{ref}}) + \sum_{i} \dot{n}_{i,\text{out}}\int_{T_{\text{ref}}}^{T_{\text{out}}} C_{p,i}(T)\,\mathrm{d}T - \sum_{i} \dot{n}_{i,\text{in}}\int_{T_{\text{ref}}}^{T_{\text{in}}} C_{p,i}(T)\,\mathrm{d}T.$$

Similarly, the steady open-system Second-Law entropy balance is

$$\dot{S}_{\text{gen}} = \sum_{j \in \text{out}} \dot{m}_j \hat{S}_j - \sum_{j \in \text{in}} \dot{m}_j \hat{S}_j - \sum_k \frac{\dot{Q}_k}{T_{b,k}} \ge 0,$$

where for an incompressible constant-$c_p$ liquid stream $\Delta\hat{S} = c_p \ln(T_{\text{out}}/T_{\text{in}})$ requires absolute Kelvin temperatures $T_{\text{in}}, T_{\text{out}} > 0$—never Celsius ratios.

### B. Rachford–Rice Flash Derivation, Monotonicity Proof, and Domain Bracket

Consider an isothermal flash separator splitting one mole of multicomponent feed (overall mole fractions $z_i$, $\sum_i z_i = 1$) into vapor fraction $\psi = V/F$ (compositions $y_i$) and liquid fraction $1 - \psi = L/F$ (compositions $x_i$) governed by declared synthetic equilibrium ratios $y_i = K_i x_i$. Combining component balance $z_i = (1 - \psi)x_i + \psi y_i$ with $y_i = K_i x_i$ solves explicitly for each phase composition:

$$x_i(\psi) = \frac{z_i}{1 + \psi(K_i - 1)}, \qquad y_i(\psi) = \frac{K_i z_i}{1 + \psi(K_i - 1)}.$$

Enforcing closure $\sum_{i=1}^{C} y_i - \sum_{i=1}^{C} x_i = 0$ (rather than $\sum x_i = 1$ or $\sum y_i = 1$ alone) produces the **Rachford–Rice equation**:

$$f(\psi) = \sum_{i=1}^{C} (y_i - x_i) = \sum_{i=1}^{C} \frac{z_i(K_i - 1)}{1 + \psi(K_i - 1)} = 0.$$

Why is this difference formulation numerically superior to solving $\sum x_i(\psi) = 1$? Differentiating $f(\psi)$ with respect to $\psi$ proves strict monotonicity everywhere away from its poles $\psi_i^{\text{pole}} = -1/(K_i - 1)$:

$$f'(\psi) = -\sum_{i=1}^{C} \frac{z_i (K_i - 1)^2}{\left[1 + \psi(K_i - 1)\right]^2} < 0.$$

Because $f(\psi)$ is strictly decreasing and continuous across the entire physical interval $\psi \in [0, 1]$ (since every denominator $1 + \psi(K_i - 1) = (1 - \psi) + \psi K_i > 0$ for all $K_i > 0$ and $\psi \in [0, 1]$), a **unique interior two-phase root** $\psi \in (0, 1)$ exists if and only if the endpoint signs bracket zero:

$$f(0) = \sum_{i=1}^{C} z_i K_i - 1 > 0 \quad \text{(above bubble point)}, \qquad f(1) = 1 - \sum_{i=1}^{C} \frac{z_i}{K_i} < 0 \quad \text{(below dew point)}.$$

In a binary mixture ($z_A + z_B = 1$) with $K_A > 1 > K_B$, the Rachford–Rice equation is linear in $\psi$ and solves in closed form:

$$x_A = \frac{1 - K_B}{K_A - K_B}, \qquad y_A = K_A x_A, \qquad \psi = \frac{z_A - x_A}{y_A - x_A}.$$

Notice the profound physical consequence of the binary Gibbs phase rule ($F = C - \Pi + 2 = 2$): fixing synthetic constants $(K_A, K_B)$ locks the equilibrium compositions $(x_A, y_A)$ independently of feed composition $z_A$, while $z_A$ solely sets the lever-rule vapor split $\psi \in (0, 1)$ whenever $x_A < z_A < y_A$.

## 3. Quantitative Scaling and Regime Comparison

| Thermodynamic / Flash Regime | Dimensionless / Bracket Condition | Governing Behavior | Physical Interpretation | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Sensible single-phase heating | $\psi = 0$, $\dot{\xi} = 0$, $c_p \approx \text{const}$ | $\dot{Q} = \dot{m} c_p (T_{\text{out}} - T_{\text{in}})$ | Stored thermal enthalpy changes without phase shift | Extending liquid $c_p$ across $T_{\text{sat}}$ without latent enthalpy |
| Partial vaporization ($\text{Ste}_{\text{vap}}$ ratio) | $\mathrm{Ja} = \frac{c_{p,L}\Delta T}{\Delta\hat{H}_{\text{vap}}}$ | $\dot{Q} = \dot{m}[c_{p,L}\Delta T + \psi\Delta\hat{H}_{\text{vap}}]$ | When $\mathrm{Ja} \ll 1$, latent duty dominates sensible duty | Omitting $\psi$ (charging 100% latent heat for partial flash) |
| Subcooled liquid flash check | $f(0) = \sum z_i K_i - 1 \le 0$ | No interior root; $\psi = 0$, $x_i = z_i$ | All $K_i < 1$ or feed below bubble boundary | Forcing $\psi = 0.5$ or reporting negative $\psi$ |
| Valid two-phase flash | $f(0) > 0$ and $f(1) < 0$ | Unique root $\psi \in (0, 1)$, $f'(\psi) < 0$ | Both phases coexist; $0 < x_i, y_i < 1$ close to 1 | Confusing liquid fraction $x_A$ with vapor fraction $y_A$ |
| Superheated vapor flash check | $f(1) = 1 - \sum z_i/K_i \ge 0$ | No interior root; $\psi = 1$, $y_i = z_i$ | All $K_i > 1$ or feed above dew boundary | Reporting $\psi > 1$ as valid vapor production |

## 4. Worked Examples

### Example A: Binary Synthetic $K$-Value Flash and Domain Check

With declared synthetic constants $K_A = 2.5$, $K_B = 0.4$, and feed $z_A = 0.6$, $z_B = 0.4$, first check the Rachford–Rice endpoint signs:
- $f(0) = 0.6(2.5) + 0.4(0.4) - 1 = 1.50 + 0.16 - 1 = +0.66 > 0$.
- $f(1) = 1 - (0.6/2.5 + 0.4/0.4) = 1 - (0.24 + 1.00) = -0.24 < 0$.

Because $f(0) > 0 > f(1)$, a unique two-phase root exists. Writing $f(\psi) = 0$:

$$\frac{0.6(1.5)}{1 + 1.5\psi} + \frac{0.4(-0.6)}{1 - 0.6\psi} = 0 \implies 0.90(1 - 0.6\psi) = 0.24(1 + 1.5\psi) \implies 0.66 = 0.90\psi,$$

giving $\psi = V/F = 11/15 \approx 0.7333333$. Back-substitution yields $x_A = 0.6 / [1 + (11/15)(1.5)] = 2/7 \approx 0.285714$, $y_A = 2.5(2/7) = 5/7 \approx 0.7142857$, $x_B = 5/7$, and $y_B = 2/7$. Both phase sums equal unity and $(4/15)(2/7) + (11/15)(5/7) = 63/105 = 0.60 = z_A$. By contrast, if both synthetic $K$ values were below unity (e.g., $K_A = 0.7$, $K_B = 0.5$), $f(\psi) < 0$ across all $\psi \in [0, 1]$ and the two-phase branch must be rejected.

### Example B: Combined Sensible and Partial-Vaporization Enthalpy Duty

A synthetic liquid stream ($\dot{m} = 4.0\text{ kg/s}$, $c_{p,L} = 2.5\text{ kJ/(kg}\cdot\text{K)}$) enters a steady vaporizer at $T_{\text{in}} = 300\text{ K}$, heats to $T_{\text{sat}} = 360\text{ K}$, and partially vaporizes to vapor mass fraction $\psi = 0.65$ with declared latent enthalpy $\Delta\hat{H}_{\text{vap}} = 400\text{ kJ/kg}$. Evaluating the two-step enthalpy path:

$$\dot{Q} = 4.0\left[2.5(360 - 300) + 0.65(400)\right] = 4.0\,(150 + 260) = 4.0 \times 410 = 1640\text{ kW}.$$

Here the Jakob ratio $\mathrm{Ja} = 150/400 = 0.375$ shows latent enthalpy contributes $63.4\%$ of total duty even at $65\%$ vaporization; forgetting $\psi$ inflates the estimate to $2200\text{ kW}$.

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Energy and constant-$K$ flash models fail under five physical confounders:
1. **Composition- and temperature-dependent $K_i(T, P, \mathbf{x}, \mathbf{y})$:** Real vapor–liquid partitions vary nonlinearly with temperature, pressure, and liquid activity coefficients; constant $K_i$ cannot represent nonideal mixtures or azeotropes.
2. **Neglected heat of mixing or reaction:** In strongly nonideal or reactive flashes, excess enthalpy $h^E$ and $\dot{\xi}\,\Delta H_{\text{rxn}}^\circ$ shift temperature significantly away from adiabatic ideal-solution estimates.
3. **Celsius-scale errors in entropy and ideal-gas relations:** Inserting $T\ [^\circ\text{C}]$ into $\ln(T_2/T_1)$ or $\dot{Q}/T_b$ produces undefined logarithms or sign-inverted entropy generation.
4. **Silent omission of phase-stability verification:** Solving Rachford–Rice without verifying $f(0) > 0 > f(1)$ generates nonphysical roots ($\psi < 0$ or $\psi > 1$) or misses liquid–liquid phase splitting.
5. **Unaccounted reference-state offsets:** Combining enthalpy tables from inconsistent zero-enthalpy bases creates spurious energy duties even when mass balances close.

This original reading is part of an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, property and observation is synthetic and fictional; generic labels A, B and S do not identify real chemicals. Worked precision supports reproducible arithmetic, not measurement accuracy. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied. Qualified scientific, engineering, safety and instructional review remains unresolved.
