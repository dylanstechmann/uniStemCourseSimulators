# First Law of Thermodynamics, Exact Differentials, and Kirchhoff Thermochemistry

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Exact vs. Inexact Differentials and State Functions

Internal energy $U$ and enthalpy $H = U + P V$ are thermodynamic **state functions**: their changes depend exclusively on initial and final equilibrium states, never on the path connecting them. Mathematically, $dU$ and $dH$ are **exact differentials**, so every cyclic line integral vanishes ($\oint dU = 0$, $\oint dH = 0$) and mixed second partial derivatives commute by Schwarz's (Euler's) reciprocity theorem. Treating $U$ as a function of $(T, V)$ gives:

$$dU = \left(\frac{\partial U}{\partial T}\right)_V dT + \left(\frac{\partial U}{\partial V}\right)_T dV = C_V\,dT + \pi_T\,dV,$$

where $C_V = (\partial U / \partial T)_V$ is the constant-volume heat capacity and $\pi_T = (\partial U / \partial V)_T$ is the **internal pressure**. By contrast, heat $\delta q$ and work $\delta w$ are path-dependent **inexact differentials** whose integrals change when a process shifts between reversible, constant-pressure, isothermal, or adiabatic trajectories. Under the IUPAC sign convention adopted throughout physical chemistry, the First Law is $dU = \delta q + \delta w$ with mechanical expansion work $\delta w = -P_{\text{ext}}\,dV$, so compression into the system represents positive work ($\delta w > 0$) and expansion against an external pressure represents negative work ($\delta w < 0$).

## 2. Internal Pressure and the General $C_P - C_V$ Relation

For an ideal gas, intermolecular forces vanish, so $U$ depends solely on temperature ($U = U(T)$) and $\pi_T = 0$. In real fluids, expanding volume alters average intermolecular separations and therefore changes potential energy at fixed temperature. Simultaneously, heating a substance at constant pressure requires not only raising its internal kinetic and vibrational energy ($C_V$), but also performing expansion work against external pressure $P$ and overcoming cohesive internal pressure $\pi_T$. Quantitatively, differentiating $H = U + PV$ at constant $P$ relates $C_P = (\partial H/\partial T)_P$ and $C_V$ through the isobaric thermal expansion coefficient $\alpha = \frac{1}{V}(\partial V/\partial T)_P$ and isothermal compressibility $\kappa_T = -\frac{1}{V}(\partial V/\partial P)_T$:

$$C_P - C_V = \left[P + \left(\frac{\partial U}{\partial V}\right)_T\right]\left(\frac{\partial V}{\partial T}\right)_P = \frac{T V \alpha^2}{\kappa_T}.$$

For one mole of an ideal gas, $\alpha = 1/T$ and $\kappa_T = 1/P$, collapsing the general identity to Mayer's relation $C_{P,m} - C_{V,m} = R$. Because thermodynamic mechanical stability requires $\kappa_T > 0$ and $\alpha^2 \ge 0$, every stable substance obeys $C_P \ge C_V$ (with equality at a density extremum such as liquid water near $277.15\text{ K}$ where $\alpha = 0$).

## 3. First-Principles Derivation: Euler Reciprocity, Internal Pressure, Kirchhoff Integration, and Adiabatic Work

### 3.1 Exactness Test, Integrating Factor, and Thermodynamic Equation of State

Consider a general Pfaffian differential form $\delta F = M(T, V)\,dT + N(T, V)\,dV$. By Euler's reciprocity theorem, $\delta F$ is exact on a simply connected domain if and only if:

$$\left(\frac{\partial M}{\partial V}\right)_T = \left(\frac{\partial N}{\partial T}\right)_V.$$

Applying this criterion to $dU = C_V\,dT + \pi_T\,dV$ imposes the exactness constraint:

$$\left(\frac{\partial C_V}{\partial V}\right)_T = \left(\frac{\partial \pi_T}{\partial T}\right)_V.$$

Now test reversible heat transfer $\delta q_{\text{rev}} = dU + P\,dV = C_V\,dT + (\pi_T + P)\,dV$:

$$\left(\frac{\partial C_V}{\partial V}\right)_T \stackrel{?}{=} \left(\frac{\partial (\pi_T + P)}{\partial T}\right)_V = \left(\frac{\partial \pi_T}{\partial T}\right)_V + \left(\frac{\partial P}{\partial T}\right)_V.$$

Because $(\partial C_V/\partial V)_T = (\partial \pi_T/\partial T)_V$, the two sides differ by $(\partial P/\partial T)_V \neq 0$ (equal to $n R / V$ for an ideal gas), proving rigorously that $\delta q_{\text{rev}}$ is inexact. Multiplying $\delta q_{\text{rev}}$ by the integrating factor $1/T$ converts it into the exact entropy differential $dS = \frac{C_V}{T}\,dT + \frac{\pi_T + P}{T}\,dV$. Enforcing Euler's reciprocity theorem on $dS$ gives:

$$\frac{1}{T}\left(\frac{\partial C_V}{\partial V}\right)_T = \frac{\partial}{\partial T}\!\left(\frac{\pi_T + P}{T}\right)_V = \frac{1}{T}\left(\frac{\partial \pi_T}{\partial T}\right)_V + \frac{1}{T}\left(\frac{\partial P}{\partial T}\right)_V - \frac{\pi_T + P}{T^2}.$$

Canceling the equal $\frac{1}{T}(\partial C_V/\partial V)_T$ and $\frac{1}{T}(\partial \pi_T/\partial T)_V$ terms immediately proves the **thermodynamic equation of state for internal pressure**:

$$\pi_T = \left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial P}{\partial T}\right)_V - P.$$

Applying this exact identity to two cubic equations of state reveals a sharp physical distinction:
- **van der Waals gas** ($P = \frac{RT}{V_m - b} - \frac{a}{V_m^2}$): $T(\partial P/\partial T)_V = \frac{RT}{V_m - b}$, so $\pi_T = \frac{a}{V_m^2} > 0$, independent of $T$, which further implies $(\partial C_{V,m}/\partial V_m)_T = (\partial \pi_T/\partial T)_V = 0$.
- **Redlich–Kwong gas** ($P = \frac{RT}{V_m - b} - \frac{a}{\sqrt{T}\,V_m(V_m+b)}$): differentiating $T^{-1/2}$ adds an extra $-\frac{1}{2}$ contribution, yielding $\pi_T = \frac{3a}{2\sqrt{T}\,V_m(V_m+b)}$ and a nonzero volume dependence of $C_{V,m}$.

Substituting $\pi_T + P = T(\partial P/\partial T)_V$ into $C_P - C_V = (P + \pi_T)(\partial V/\partial T)_P$ and invoking the cyclic triple-product rule $(\partial P/\partial T)_V = -(\partial V/\partial T)_P / (\partial V/\partial P)_T = \alpha / \kappa_T$ completes the derivation of $C_P - C_V = T V \alpha^2 / \kappa_T$.

### 3.2 Polynomial Kirchhoff Integration of $\Delta_r H^\circ(T)$

For a chemical reaction $0 = \sum_i \nu_i A_i$ with stoichiometric coefficients $\nu_i$ (positive for products, negative for reactants), the standard reaction enthalpy is $\Delta_r H^\circ(T) = \sum_i \nu_i H_{m,i}^\circ(T)$. Differentiating with respect to temperature at standard pressure $P^\circ = 1\text{ bar}$ yields **Kirchhoff's differential equation**:

$$\left(\frac{\partial \Delta_r H^\circ}{\partial T}\right)_P = \sum_i \nu_i \left(\frac{\partial H_{m,i}^\circ}{\partial T}\right)_P = \sum_i \nu_i C_{P,m,i}^\circ(T) = \Delta_r C_P^\circ(T).$$

When molar heat capacities are parameterized by Shomate-like empirical polynomials $C_{P,m,i}^\circ(T) = a_i + b_i T + c_i T^{-2}$ over an interval $[T_1, T_2]$ containing no phase transitions, forming $\Delta a = \sum_i \nu_i a_i$, $\Delta b = \sum_i \nu_i b_i$, and $\Delta c = \sum_i \nu_i c_i$ and integrating term by term gives:

$$\Delta_r H^\circ(T_2) = \Delta_r H^\circ(T_1) + \Delta a\,(T_2 - T_1) + \frac{\Delta b}{2}\left(T_2^2 - T_1^2\right) - \Delta c\left(\frac{1}{T_2} - \frac{1}{T_1}\right).$$

If any species $k$ undergoes a first-order phase transition at $T_{\text{trs}} \in (T_1, T_2)$, the integral splits at $T_{\text{trs}}$ and adds the signed latent enthalpy jump $\nu_k \Delta_{\text{trs}} H_{m,k}^\circ$.

### 3.3 Reversible vs. Irreversible Adiabatic Expansion Work

Along any adiabatic path ($\delta q = 0$), the First Law gives $dU = \delta w$. For $n$ moles of an ideal gas with constant $C_{V,m}$ undergoing a **reversible** adiabatic expansion ($P_{\text{ext}} = P = n R T / V$), we equate $dU = n C_{V,m}\,dT$ to $\delta w_{\text{rev}} = -(n R T / V)\,dV$:

$$C_{V,m}\frac{dT}{T} = -R\frac{dV}{V} \implies \ln\!\left(\frac{T_2}{T_1}\right) = -\frac{R}{C_{V,m}}\ln\!\left(\frac{V_2}{V_1}\right).$$

Defining the heat-capacity ratio $\gamma = C_{P,m}/C_{V,m} = 1 + R/C_{V,m}$ (so $\gamma - 1 = R/C_{V,m}$) yields the adiabatic state relations $T_2 / T_1 = (V_1 / V_2)^{\gamma - 1}$ and $P V^\gamma = \text{const}$. Integrating $dU$ directly provides the exact reversible adiabatic work:

$$w_{\text{rev,ad}} = \Delta U = n C_{V,m}\,(T_2 - T_1) = n C_{V,m}\,T_1\left[\left(\frac{V_1}{V_2}\right)^{\gamma - 1} - 1\right] < 0 \quad (V_2 > V_1).$$

By contrast, an **irreversible** adiabatic expansion against constant external pressure $P_{\text{ext}} = P_2$ satisfies $n C_{V,m}(T_{2,\text{irr}} - T_1) = -P_2(V_{2,\text{irr}} - V_1)$. Substituting $V_i = n R T_i / P_i$ solves explicitly for the final temperature:

$$T_{2,\text{irr}} = T_1\,\frac{C_{V,m} + R(P_2/P_1)}{C_{V,m} + R} > T_{2,\text{rev}} = T_1\left(\frac{P_2}{P_1}\right)^{(\gamma - 1)/\gamma}.$$

Because an irreversible expansion extracts less mechanical work ($|w_{\text{irr}}| < |w_{\text{rev}}|$), more internal thermal energy remains trapped in the gas, leaving $T_{2,\text{irr}}$ strictly hotter than $T_{2,\text{rev}}$.

## 4. Quantitative Scaling and Regime Comparison

| Thermodynamic path (ideal gas, const. $C_{V,m}$) | Constraint | Temperature change | Work $w$ (IUPAC) | Heat $q$ and $\Delta U$ |
| --- | --- | --- | --- | --- |
| Isochoric heating | $dV = 0$ | $T_1 \to T_2$ | $0$ | $q_V = \Delta U = n C_{V,m}\Delta T$ |
| Isobaric expansion | $dP = 0$ | $T_1 \to T_2$ | $-n R \Delta T$ | $q_P = \Delta H = n C_{P,m}\Delta T$ |
| Reversible isothermal | $dT = 0$, $P_{\text{ext}} = P$ | $0$ | $-n R T \ln(V_2/V_1)$ | $q = -w$; $\Delta U = \Delta H = 0$ |
| Irreversible isothermal | $dT = 0$, $P_{\text{ext}} = P_2$ | $0$ | $-P_2(V_2 - V_1)$ | $|w_{\text{irr}}| < |w_{\text{rev}}|$; $\Delta U = 0$ |
| Reversible adiabatic | $\delta q = 0$, $P_{\text{ext}} = P$ | $T_2 = T_1(V_1/V_2)^{\gamma - 1}$ | $n C_{V,m}(T_2 - T_1)$ | $q = 0$; steepest $P$–$V$ drop ($P V^\gamma = \text{const}$) |
| Irreversible adiabatic | $\delta q = 0$, $P_{\text{ext}} = P_2$ | $T_2 = T_1\frac{C_{V,m} + R(P_2/P_1)}{C_{P,m}}$ | $n C_{V,m}(T_2 - T_1)$ | $q = 0$; hotter $T_2$, less work extracted |

## 5. Worked Example: Synthetic van der Waals Expansion and Kirchhoff Shift

Consider $1.00\text{ mol}$ of a synthetic gas with $C_{V,m} = 21.0\text{ J/(mol}\cdot\text{K)}$ and van der Waals attraction $a = 0.360\text{ Pa}\cdot\text{m}^6/\text{mol}^2$ expanding isothermally at $300.0\text{ K}$ from $V_1 = 2.00 \times 10^{-3}\text{ m}^3$ to $V_2 = 1.00 \times 10^{-2}\text{ m}^3$:

1. **Internal energy change from internal pressure:**
   $$\Delta U = \int_{V_1}^{V_2} \frac{a}{V_m^2}\,dV_m = a\left(\frac{1}{V_1} - \frac{1}{V_2}\right) = 0.360\,(500 - 100) = +144.0\text{ J}.$$

Separately, suppose a synthetic gas-phase reaction has $\Delta_r H^\circ(298.15\text{ K}) = -46.20\text{ kJ/mol}$ and constant $\Delta_r C_P^\circ = -18.0\text{ J/(mol}\cdot\text{K)}$. At $T_2 = 698.15\text{ K}$ ($\Delta T = 400.0\text{ K}$):
2. **Kirchhoff enthalpy shift:**
   $$\Delta_r H^\circ(698.15\text{ K}) = -46.20 + \frac{-18.0 \times 400.0}{1000} = -46.20 - 7.20 = -53.40\text{ kJ/mol}.$$

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Temperature-dependent $C_V(T)$ in wide adiabatic swings:** Treating $\gamma$ as constant fails across wide temperature intervals where molecular vibrational modes activate or freeze out (typically $300\text{–}1500\text{ K}$ for polyatomics), requiring numerical integration of $\int (C_{V,m}(T)/T)\,dT = -R\ln(V_2/V_1)$.
2. **Omitted phase transitions in Kirchhoff sums:** Extrapolating $\Delta_r H^\circ(T)$ smoothly across a melting, boiling, or solid-state polymorph transition without inserting $\nu_k \Delta_{\text{trs}} H_k^\circ$ introduces step errors of $5\text{–}50\text{ kJ/mol}$.
3. **Calorimetric baseline drift and non-ideal gas corrections:** In constant-volume bomb calorimetry, converting measured $\Delta_r U$ to $\Delta_r H^\circ = \Delta_r U + R T \Delta \nu_{\text{gas}}$ requires Washburn corrections for high-pressure gas nonideality, dissolved acidic combustion products, and finite heat-leakage baselines.
4. **Non-$P$–$V$ work terms:** Elastic stretching, surface tension ($\gamma_{\text{surf}}\,dA$), polarization, and electrochemical charge transfer add extra conjugate work terms to $dU$, invalidating $q_P = \Delta H$ unless non-expansion work is held strictly zero.

### 6.2 Scope Boundaries

All numerical cases and gas constants above are synthetic educational models with no industrial reactor design, energetic-material testing, or laboratory calorimetry operating protocols implied.
