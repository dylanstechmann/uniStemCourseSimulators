# Phase and Chemical-Reaction Equilibrium: Chemical Potential, Fugacity, and K_p(T) van 't Hoff

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor startup, catalyst-loading, or industrial process-control claims.

## 1. Criterion for Equilibrium, Chemical Potential, and Fugacity

In an isolated system, equilibrium maximizes total entropy ($S$); equivalently, in a closed system held at uniform temperature $T$ and pressure $P$, spontaneous processes decrease **total Gibbs free energy** $G = H - TS$ until $(\text{d}G)_{T,P} = 0$ at minimum $G$. For a multicomponent open phase of mole numbers $\{N_i\}$, the partial molar Gibbs energy defines **chemical potential** $\mu_i$:

$$\mu_i \equiv \left(\frac{\partial G}{\partial N_i}\right)_{T, P, N_{j \neq i}}, \qquad \text{d}G = -S\,\text{d}T + V\,\text{d}P + \sum_{i=1}^K \mu_i\,\text{d}N_i.$$

At constant $T$ and $P$, two consequences govern equilibrium:
1. **Phase equilibrium:** Across coexisting phases $\alpha$ and $\beta$, transfer of $\text{d}N_i$ gives $(\mu_i^\alpha - \mu_i^\beta)\,\text{d}N_i \le 0$, requiring uniform chemical potential for every component present in both phases: $\mu_i^\alpha = \mu_i^\beta$.
2. **Fugacity and ideal-solution limit:** Because $\mu_i$ diverges to $-\infty$ as $P_i \to 0$, Lewis defined **fugacity** $f_i$ (having units of pressure) via $\text{d}\mu_i = R_u T\,\text{d}(\ln f_i)$ at constant $T$, normalized so $f_i / (y_i P) \to 1$ as $P \to 0$. Thus $\mu_i^\alpha = \mu_i^\beta \iff \hat{f}_i^\alpha = \hat{f}_i^\beta$. For an ideal gas, $f_i = y_i P$; for an ideal liquid solution (Raoult's law), $\hat{f}_i^L = x_i P_{i,\text{sat}}(T)$, giving $y_i P = x_i P_{i,\text{sat}}(T)$ at low pressure.

## 2. Reaction Equilibrium Constant K_p(T) and Extent of Reaction

Consider a reversible gas-phase reaction $\nu_A A + \nu_B B \rightleftharpoons \nu_C C + \nu_D D$ parameterized by **extent of reaction** $\xi$ ($\text{d}N_i = \tilde{\nu}_i\,\text{d}\xi$, negative for reactants, positive for products). Setting $(\text{d}G)_{T,P} = \sum_i \tilde{\nu}_i \mu_i\,\text{d}\xi = 0$ yields the thermodynamic **reaction equilibrium criterion** $\sum_i \tilde{\nu}_i \mu_i = 0$. Substituting ideal-gas chemical potentials $\mu_i(T, P_i) = \bar{g}_i^\circ(T) + R_u T \ln(P_i / P_{\text{ref}})$ (with $P_{\text{ref}} = 1\text{ atm}$ or $1\text{ bar}$) defines the **standard Gibbs energy of reaction** $\Delta G^\circ(T) = \sum_i \tilde{\nu}_i \bar{g}_i^\circ(T)$ and the **equilibrium constant** $K_p(T)$:

$$K_p(T) \equiv \exp\!\left(-\frac{\Delta G^\circ(T)}{R_u T}\right) = \prod_i \left(\frac{P_i}{P_{\text{ref}}}\right)^{\tilde{\nu}_i} = \left(\frac{P_C^{\nu_C} P_D^{\nu_D}}{P_A^{\nu_A} P_B^{\nu_B}}\right) \left(\frac{P}{P_{\text{ref}}}\right)^{\Delta \nu},$$

more cleanly written using mole fractions $y_i = N_i / N_{\text{total}}$ and total pressure $P$ ($P_{\text{ref}} = 1\text{ atm}$):

$$K_p(T) = \frac{y_C^{\nu_C} y_D^{\nu_D}}{y_A^{\nu_A} y_B^{\nu_B}} \left(\frac{P}{P_{\text{ref}}}\right)^{\Delta \nu}, \qquad \Delta \nu \equiv \nu_C + \nu_D - \nu_A - \nu_B.$$

Look carefully at the pressure factor $(P/P_{\text{ref}})^{\Delta \nu}$: $K_p(T)$ itself depends **only on temperature** $T$, never on pressure or inert diluents! However, if $\Delta \nu \neq 0$, raising total pressure $P$ shifts equilibrium mole fractions toward the side with fewer gas moles (Le Chatelier's principle). Adding an inert gas at constant $(T, P)$ lowers partial pressures while keeping $P$ constant, shifting composition toward more gas moles when $\Delta \nu \neq 0$; adding an inert at constant $(T, V)$ leaves every partial pressure unchanged!

## 3. Temperature Dependence: The van 't Hoff Equation

Differentiating $\ln K_p = -\Delta G^\circ / (R_u T)$ using the Gibbs–Helmholtz identity gives the **van 't Hoff equation**:

$$\frac{\text{d}(\ln K_p)}{\text{d}T} = \frac{\Delta H^\circ(T)}{R_u T^2} \implies \ln\!\left(\frac{K_p(T_2)}{K_p(T_1)}\right) \approx -\frac{\Delta H^\circ}{R_u}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) \quad \text{(constant } \Delta H^\circ\text{)}.$$

For an **endothermic** reaction ($\Delta H^\circ > 0$), $K_p$ increases with temperature; for an **exothermic** reaction ($\Delta H^\circ < 0$), $K_p$ decreases as $T$ rises.

## 4. Worked Example: Synthetic Gas-Phase Dissociation Equilibrium (`SynthEq-14`)

Consider the endothermic gas dissociation $A_2(g) \rightleftharpoons 2\,A(g)$ ($\nu_{A_2} = 1, \nu_A = 2$, so $\Delta \nu = +1$) with constant standard enthalpy of reaction $\Delta H^\circ = +120000\text{ kJ/kmol}$ and $K_p(1000.0\text{ K}) = 0.250$ ($P_{\text{ref}} = 1.00\text{ atm}$).

1. **Equilibrium constant at $T_2 = 1200.0\text{ K}$ via van 't Hoff:**
   $$\ln\!\left(\frac{K_p(1200)}{0.250}\right) = -\frac{120000}{8.31446}\left(\frac{1}{1200.0} - \frac{1}{1000.0}\right) = -14432.68(-1.66667 \times 10^{-4}) = +2.40545,$$
   $$K_p(1200.0\text{ K}) = 0.250 \exp(2.40545) = 2.771.$$
2. **Equilibrium extent $\alpha$ from $1.00\text{ mol}$ pure $A_2$ at $T = 1200.0\text{ K}$ and $P = 2.00\text{ atm}$:**
   At extent $\alpha \in (0, 1)$, $N_{A_2} = 1 - \alpha$, $N_A = 2\alpha$, and $N_{\text{total}} = 1 + \alpha$. Mole fractions are $y_{A_2} = \frac{1 - \alpha}{1 + \alpha}$ and $y_A = \frac{2\alpha}{1 + \alpha}$. Substituting into $K_p = \frac{y_A^2}{y_{A_2}} (P/1\text{ atm})^1$:
   $$2.771 = \frac{4\alpha^2}{(1 - \alpha)(1 + \alpha)}(2.00) = \frac{8\alpha^2}{1 - \alpha^2} \implies 8\alpha^2 = 2.771(1 - \alpha^2) \implies 10.771\alpha^2 = 2.771.$$
   Solving gives $\alpha = \sqrt{2.771 / 10.771} = 0.5072$ ($50.72\%$ dissociation), with $y_A = \frac{2(0.5072)}{1.5072} = 0.6730$.
   Notice: if pressure doubles from $2.00\text{ atm}$ to $4.00\text{ atm}$ at $1200\text{ K}$, $K_p$ stays $2.771$, while $\alpha$ drops to $\sqrt{2.771 / 18.771} = 0.3842$!

## 5. Model Boundaries and Non-Operational Scope

Ideal-gas $K_p(T)$ calculations assume unit fugacity coefficients ($\phi_i = 1$) and constant $\Delta H^\circ$ over narrow temperature spans; high-pressure reactors require Peng–Robinson/Redlich–Kwong fugacity coefficients $\hat{\phi}_i$ and full $\Delta C_p^\circ(T)$ integration. Equilibrium predictions define thermodynamic limits only—never reaction rates or catalyst selectivity. All parameters above are synthetic teaching inputs with no reactor-design or plant-control claims.
