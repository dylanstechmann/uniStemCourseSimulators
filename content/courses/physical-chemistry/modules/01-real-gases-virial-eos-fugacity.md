# Real Gases, Virial and Cubic Equations of State, and Fugacity

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational plant, clinical, or regulatory claims.

## 1. Deviations from Ideality and the Compressibility Factor

At moderate-to-high pressures or low temperatures, intermolecular repulsions and attractions invalidate the ideal-gas law $P V_m = R T$. We quantify nonideality using the dimensionless compressibility factor:

$$Z = \frac{P V_m}{R T} = \frac{V_m}{V_m^{\text{id}}}.$$

When $Z < 1$, attractive dispersion or dipolar forces pull molecules closer together, lowering the pressure below the ideal prediction. When $Z > 1$, finite excluded molecular volume dominates, resisting compression and raising $P V_m / (RT)$ above unity.

Expanding $Z$ as a power series in molar density $\rho_m = 1/V_m$ or pressure $P$ yields the Kamerlingh Onnes virial equations of state:

$$Z = 1 + \frac{B(T)}{V_m} + \frac{C(T)}{V_m^2} + \cdots = 1 + B'(T)P + C'(T)P^2 + \cdots,$$

where $B(T)$ is the second virial coefficient (arising from pairwise intermolecular potentials) and $B'(T) = B(T)/(RT)$. At the **Boyle temperature** $T_B$, $B(T_B) = 0$, so the initial slope $(\partial Z / \partial P)_T|_{P\to 0}$ vanishes and the real gas mimics ideal behavior over a broad low-pressure interval.

## 2. van der Waals, Redlich-Kwong, and Corresponding States

Two-parameter cubic equations capture both excluded-volume repulsion ($b$) and pairwise attraction ($a$):

$$P = \frac{R T}{V_m - b} - \frac{a}{V_m^2} \quad (\text{van der Waals}), \qquad P = \frac{R T}{V_m - b} - \frac{a}{\sqrt{T}\,V_m(V_m + b)} \quad (\text{Redlich–Kwong}).$$

Expanding the van der Waals pressure in powers of $b/V_m$ gives the exact second virial coefficient $B_{\text{vdW}}(T) = b - a/(R T)$, from which the Boyle temperature is $T_B = a/(R b)$. Requiring the critical isotherm to exhibit a horizontal inflection point $(\partial P/\partial V_m)_{T_c} = 0$ and $(\partial^2 P/\partial V_m^2)_{T_c} = 0$ yields $a = \frac{27 R^2 T_c^2}{64 P_c}$, $b = \frac{R T_c}{8 P_c}$, and a universal critical compressibility factor $Z_c = 3/8 = 0.375$. Introducing reduced coordinates $T_r = T / T_c$ and $P_r = P / P_c$ leads to the **principle of corresponding states**, asserting that nonpolar fluids at equal $(T_r, P_r)$ share approximately equal $Z$.

## 3. Chemical Potential of a Real Gas and Fugacity

To preserve the simple logarithmic structure $\mu(T, P) = \mu^\circ(T) + R T \ln(f / P^\circ)$ for real gases, G. N. Lewis defined **fugacity** $f = \phi P$, where $\phi$ is the dimensionless fugacity coefficient satisfying $\phi \to 1$ as $P \to 0$. Integrating the isothermal departure $d\mu = V_m\,dP$ minus the ideal value $V_m^{\text{id}}\,dP$ from $0$ to $P$ gives:

$$\ln \phi(T, P) = \int_0^P \frac{Z(T, P') - 1}{P'}\,dP'.$$

When pressure is low enough that the truncated pressure-virial form $Z = 1 + B(T)P/(RT)$ holds accurately, the integral collapses to $\ln \phi \approx \frac{B(T)P}{R T}$ (or $\phi \approx \exp[B(T)P/(RT)]$).

## 4. Worked Example: Synthetic Virial Gas Compressibility and Fugacity

Consider a synthetic nonpolar gas at $T = 320.0\text{ K}$ and $P = 18.0\text{ bar} = 1.80 \times 10^6\text{ Pa}$ modeled with van der Waals parameters $a = 0.420\text{ Pa}\cdot\text{m}^6/\text{mol}^2$ and $b = 4.80 \times 10^{-5}\text{ m}^3/\text{mol}$:

1. **Second virial coefficient:**
   $$B(T) = b - \frac{a}{R T} = 4.80 \times 10^{-5} - \frac{0.420}{8.31446 \times 320.0} = 4.80 \times 10^{-5} - 1.5786 \times 10^{-4} = -1.0986 \times 10^{-4}\text{ m}^3/\text{mol}.$$
2. **Compressibility factor (virial truncation):**
   $$Z = 1 + \frac{B P}{R T} = 1 + \frac{(-1.0986 \times 10^{-4})(1.80 \times 10^6)}{8.31446 \times 320.0} = 1 - 0.07432 = 0.9257.$$
3. **Fugacity coefficient and fugacity:**
   $$\phi = \exp(-0.07432) = 0.9284, \qquad f = \phi P = 0.9284 \times 18.0 = 16.71\text{ bar}.$$
4. **Boyle temperature:** $T_B = \frac{a}{R b} = \frac{0.420}{8.31446 \times 4.80 \times 10^{-5}} = 1052.4\text{ K}$.

## 5. Model Assumptions and Scope Boundaries

The truncated virial expression $\ln\phi = BP/(RT)$ omits three-body collisions ($C/V_m^2$) and fails near the critical point or liquid–vapor coexistence dome where multiple cubic roots appear. Real polar or hydrogen-bonding fluids require Pitzer acentric factors $\omega$ or association terms beyond two-parameter corresponding states. All parameters above are synthetic teaching inputs with no chemical-plant process design or clinical gas delivery claims.
