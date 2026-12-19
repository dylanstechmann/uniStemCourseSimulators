# Helmholtz and Gibbs Energies, Maxwell Relations, and Thermodynamic Identities

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Fundamental Thermodynamic Equations and Free Energies

Combining the First and Second Laws for a reversible closed system of fixed composition with only $P$–$V$ work yields the fundamental relation for internal energy: $dU = T\,dS - P\,dV$. Applying Legendre transforms replaces the inconvenient extensive variable $S$ with $T$ (and $V$ with $P$), defining **Helmholtz energy** $A = U - T S$ and **Gibbs energy** $G = H - T S$:

$$dA = -S\,dT - P\,dV, \qquad dG = -S\,dT + V\,dP.$$

At constant $(T, V)$, spontaneity requires $dA \le 0$ and $-\Delta A$ bounds total reversible work; at constant $(T, P)$, spontaneity requires $dG \le 0$ and $-\Delta G$ equals the maximum non-expansion (e.g., electrochemical) work $-w_{\text{non-exp,max}}$.

## 2. The Four Maxwell Relations and Thermodynamic Equations of State

Because $dU, dH, dA, dG$ are exact differentials, equating mixed second partial derivatives generates the four **Maxwell relations**:

1. $\left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial P}{\partial S}\right)_V$ (from $dU$)
2. $\left(\frac{\partial T}{\partial P}\right)_S = \left(\frac{\partial V}{\partial S}\right)_P$ (from $dH$)
3. $\left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial P}{\partial T}\right)_V$ (from $dA$)
4. $\left(\frac{\partial S}{\partial P}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_P$ (from $dG$)

Relations (3) and (4) convert unmeasurable entropy derivatives into measurable $P$–$V$–$T$ slopes ($\alpha$ and $\kappa_T$). Substituting (3) into $dU = T\,dS - P\,dV$ proves the thermodynamic equation of state for internal pressure $\pi_T = T(\partial P/\partial T)_V - P$, and substituting (4) into $dH = T\,dS + V\,dP$ gives the isothermal enthalpy pressure derivative:

$$\left(\frac{\partial H}{\partial P}\right)_T = V - T\left(\frac{\partial V}{\partial T}\right)_P = V(1 - \alpha T).$$

## 3. Gibbs–Helmholtz Equation and Joule–Thomson Coefficient

Differentiating $G/T$ with respect to $T$ at constant $P$ yields the **Gibbs–Helmholtz equation**, which connects temperature variation of equilibrium constants directly to reaction enthalpy:

$$\left(\frac{\partial (G/T)}{\partial T}\right)_P = -\frac{H}{T^2}, \qquad \left(\frac{\partial (\Delta G/T)}{\partial (1/T)}\right)_P = \Delta H.$$

In isenthalpic throttling ($dH = 0$), the **Joule–Thomson coefficient** $\mu_{\text{JT}} = (\partial T/\partial P)_H$ is obtained via cyclic partial derivative identity:

$$\mu_{\text{JT}} = -\frac{1}{C_P}\left(\frac{\partial H}{\partial P}\right)_T = \frac{V(\alpha T - 1)}{C_P}.$$

Ideal gases satisfy $\alpha T = 1$, so $\mu_{\text{JT}}^{\text{id}} = 0$. Real gases cool on expansion ($\mu_{\text{JT}} > 0$) below their **inversion temperature** where attractive intermolecular work dominates, and warm on expansion ($\mu_{\text{JT}} < 0$) above inversion where excluded-volume repulsion dominates.

## 4. Worked Example: Gibbs–Helmholtz Extrapolation and Joule–Thomson Cooling

Suppose a synthetic solid-state isomerization has $\Delta_r G^\circ(298.15\text{ K}) = +4.50\text{ kJ/mol}$ and temperature-independent $\Delta_r H^\circ = +18.00\text{ kJ/mol}$:

1. **Gibbs–Helmholtz evaluation at $T_2 = 398.15\text{ K}$:**
   $$\frac{\Delta_r G^\circ(T_2)}{T_2} = \frac{\Delta_r G^\circ(T_1)}{T_1} + \Delta_r H^\circ\left(\frac{1}{T_2} - \frac{1}{T_1}\right) = \frac{4.50}{298.15} + 18.00\left(\frac{1}{398.15} - \frac{1}{298.15}\right) = -0.0000756\text{ kJ/(mol}\cdot\text{K)},$$
   so $\Delta_r G^\circ(398.15\text{ K}) = -0.0301\text{ kJ/mol}$ (flipping toward spontaneous!).

Separately, for a synthetic fluid with $V_m = 2.40 \times 10^{-2}\text{ m}^3/\text{mol}$, $\alpha = 4.10 \times 10^{-3}\text{ K}^{-1}$, $T = 300.0\text{ K}$, and $C_{P,m} = 36.0\text{ J/(mol}\cdot\text{K)}$:
2. **Joule–Thomson coefficient:**
   $$\mu_{\text{JT}} = \frac{0.0240\,(4.10 \times 10^{-3} \times 300.0 - 1)}{36.0} = \frac{0.0240 \times 0.230}{36.0} = 1.533 \times 10^{-4}\text{ K/Pa} = 15.33\text{ K/bar}.$$

## 5. Model Assumptions and Scope Boundaries

Maxwell identities and Gibbs–Helmholtz integrations require single-phase systems in internal equilibrium with fixed mole numbers and reversible $P$–$V$ coupling. Constant-$\Delta H$ Gibbs–Helmholtz integration breaks down over wide temperature intervals where $\Delta C_P \neq 0$. All examples are synthetic analytical exercises with no cryogenic liquefaction plant operations implied.
