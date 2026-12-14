# First Law of Thermodynamics, Exact Differentials, and Kirchhoff Thermochemistry

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Exact vs. Inexact Differentials and State Functions

Internal energy $U$ and enthalpy $H = U + P V$ are thermodynamic **state functions**: their differentials $dU$ and $dH$ are mathematically exact, meaning cyclic line integrals vanish ($\oint dU = 0$) and mixed second partial derivatives commute by Euler's reciprocity theorem. For $U(T, V)$:

$$dU = \left(\frac{\partial U}{\partial T}\right)_V dT + \left(\frac{\partial U}{\partial V}\right)_T dV = C_V\,dT + \pi_T\,dV,$$

where $C_V = (\partial U / \partial T)_V$ is the constant-volume heat capacity and $\pi_T = (\partial U / \partial V)_T$ is the **internal pressure**. By contrast, heat $\delta q$ and work $\delta w$ are path-dependent inexact differentials whose integrals depend on the trajectory between equilibrium endpoints. In physical chemistry using IUPAC sign convention ($dU = \delta q + \delta w$, where $\delta w = -P_{\text{ext}}\,dV$ for expansion work), compression into the system is positive work ($\delta w > 0$).

## 2. Internal Pressure and the $C_P - C_V$ Difference

For an ideal gas, molecules do not interact, so $U$ depends solely on temperature and $\pi_T = 0$. For a van der Waals gas with $P = R T/(V_m - b) - a/V_m^2$, thermodynamic identity $\pi_T = T(\partial P/\partial T)_V - P$ gives $\pi_T = a / V_m^2 > 0$, reflecting the energy cost of separating mutually attracting molecules during isothermal expansion.

Differentiating $H = U + P V$ with respect to $T$ at constant $P$ relates $C_P = (\partial H / \partial T)_P$ and $C_V$:

$$C_P - C_V = \left[P + \left(\frac{\partial U}{\partial V}\right)_T\right] \left(\frac{\partial V}{\partial T}\right)_P = \frac{T V \alpha^2}{\kappa_T},$$

where $\alpha = \frac{1}{V}(\partial V/\partial T)_P$ is the isobaric thermal expansion coefficient and $\kappa_T = -\frac{1}{V}(\partial V/\partial P)_T$ is the isothermal compressibility. For one mole of an ideal gas, $\alpha = 1/T$ and $\kappa_T = 1/P$, collapsing the identity to Meyer's relation $C_{P,m} - C_{V,m} = R$. Because $\kappa_T > 0$ for mechanical stability and $\alpha^2 \ge 0$, $C_P \ge C_V$ for all stable substances.

## 3. Thermochemistry and Kirchhoff's Law

At constant pressure with only $P$–$V$ work, $\Delta H = q_P$. Standard reaction enthalpy $\Delta_r H^\circ(T_1)$ is computed from tabulated standard enthalpies of formation $\Delta_f H^\circ$ via Hess's law. When the reaction temperature shifts from $T_1$ to $T_2$ with no phase transitions in between, **Kirchhoff's law** integrates the heat-capacity difference $\Delta_r C_P^\circ(T) = \sum_i \nu_i C_{P,m,i}^\circ(T)$:

$$\Delta_r H^\circ(T_2) = \Delta_r H^\circ(T_1) + \int_{T_1}^{T_2} \Delta_r C_P^\circ(T)\,dT.$$

If heat capacities follow polynomials $C_{P,m,i}^\circ(T) = a_i + b_i T + c_i T^{-2}$, integrating term-by-term captures curvature accurately across hundreds of kelvins.

## 4. Worked Example: Synthetic Van der Waals Expansion and Kirchhoff Shift

Consider $1.00\text{ mol}$ of a synthetic gas with $C_{V,m} = 21.0\text{ J/(mol}\cdot\text{K)}$ and van der Waals attraction $a = 0.360\text{ Pa}\cdot\text{m}^6/\text{mol}^2$ expanding isothermally at $300.0\text{ K}$ from $V_1 = 2.00 \times 10^{-3}\text{ m}^3$ to $V_2 = 1.00 \times 10^{-2}\text{ m}^3$:

1. **Internal energy change from internal pressure:**
   $$\Delta U = \int_{V_1}^{V_2} \frac{a}{V_m^2}\,dV_m = a\left(\frac{1}{V_1} - \frac{1}{V_2}\right) = 0.360\,(500 - 100) = +144.0\text{ J}.$$

Separately, suppose a synthetic gas-phase reaction has $\Delta_r H^\circ(298.15\text{ K}) = -46.20\text{ kJ/mol}$ and constant $\Delta_r C_P^\circ = -18.0\text{ J/(mol}\cdot\text{K)}$. At $T_2 = 698.15\text{ K}$ ($\Delta T = 400.0\text{ K}$):
2. **Kirchhoff enthalpy shift:**
   $$\Delta_r H^\circ(698.15\text{ K}) = -46.20 + \frac{-18.0 \times 400.0}{1000} = -46.20 - 7.20 = -53.40\text{ kJ/mol}.$$

## 5. Model Assumptions and Scope Boundaries

Kirchhoff's polynomial integration assumes no unmodeled phase changes (melting, vaporization, or allotropic transitions) occur between $T_1$ and $T_2$; any phase transition requires adding the corresponding latent enthalpy weighted by its stoichiometric sign. Internal pressure $\pi_T = a/V_m^2$ holds strictly for the temperature-independent van der Waals $a$ parameter. All numerical cases are synthetic models and carry no industrial reactor or laboratory synthesis instructions.
