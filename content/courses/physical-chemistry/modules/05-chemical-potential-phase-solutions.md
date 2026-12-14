# Chemical Potential, Phase Stability, Clapeyron Slope, and Binary Solutions

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Chemical Potential and Phase Equilibrium

For an open or multicomponent phase, Gibbs energy depends on $(T, P, n_1, n_2, \dots)$, defining the **chemical potential** $\mu_i = (\partial G / \partial n_i)_{T,P,n_{j\neq i}}$. For a pure substance, $\mu = G_m$. Phase equilibrium between $\alpha$ and $\beta$ at uniform $(T, P)$ requires $\mu_i^\alpha = \mu_i^\beta$. Because $(\partial \mu / \partial T)_P = -S_m < 0$, the phase with the highest molar entropy (gas $>$ liquid $>$ solid) has the steepest negative slope on a $\mu$–$T$ plot and becomes thermodynamically stable at high $T$.

Along a two-phase coexistence curve $P(T)$, equating $d\mu^\alpha = d\mu^\beta$ yields the exact **Clapeyron equation**:

$$\frac{dP}{dT} = \frac{\Delta_{\text{trs}} S_m}{\Delta_{\text{trs}} V_m} = \frac{\Delta_{\text{trs}} H_m}{T\,\Delta_{\text{trs}} V_m}.$$

For solid–vapor or liquid–vapor coexistence well below the critical point, approximating $\Delta_{\text{vap}} V_m \approx V_{m,g} = RT/P$ and treating $\Delta_{\text{vap}} H_m$ as constant yields the **Clausius–Clapeyron equation**:

$$\ln\left(\frac{P_2}{P_1}\right) = -\frac{\Delta_{\text{vap}} H_m}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right).$$

## 2. Raoult's Law, Henry's Law, and Excess Gibbs Energy

In an ideal liquid mixture, every component obeys **Raoult's law** $P_i = x_i P_i^*$ across all compositions ($0 \le x_i \le 1$), giving $\Delta_{\text{mix}} G^{\text{id}} = n_{\text{tot}} R T \sum x_i \ln x_i < 0$ and $\Delta_{\text{mix}} H^{\text{id}} = 0$. Real solutions depart from ideality through **activity** $a_i = \gamma_i x_i$ (Raoult standard state $\gamma_i \to 1$ as $x_i \to 1$), where $\mu_i = \mu_i^* + RT\ln(\gamma_i x_i)$. Dilute solutes alternatively obey **Henry's law** $P_2 = x_2 K_{H,2}$ as $x_2 \to 0$.

Nonideality is compactly parameterized via excess molar Gibbs energy $G_m^E = R T \sum x_i \ln \gamma_i$. The symmetric one-parameter **Margules model** $G_m^E = A x_1 x_2$ yields activity coefficients $\ln \gamma_1 = \frac{A}{R T} x_2^2$ and $\ln \gamma_2 = \frac{A}{R T} x_1^2$: positive $A > 0$ reflects unfavorable unlike interactions ($\gamma_i > 1$, positive vapor-pressure deviations and potential lower-boiling azeotropes or liquid–liquid demixing when $A/(RT) > 2$).

## 3. Colligative Properties from Solvent Chemical Potential

Dissolving a nonvolatile solute lowers the solvent's mole fraction to $x_1 = 1 - x_2$, reducing $\mu_1$ by $RT\ln(1 - x_2) \approx -RT x_2$. Restoring equilibrium against pure solid solvent lowers freezing point by $\Delta T_f = K_f m$ (where $K_f = R T_f^{*2} M_1 / \Delta_{\text{fus}} H_1$) and drives **osmotic pressure** $\Pi = c R T$ across a semipermeable membrane.

## 4. Worked Example: Clausius–Clapeyron and Symmetric Margules Mixture

Suppose a synthetic liquid has vapor pressure $P_1 = 40.0\text{ kPa}$ at $T_1 = 330.0\text{ K}$ with $\Delta_{\text{vap}} H_m = 36.0\text{ kJ/mol}$:

1. **Vapor pressure at $T_2 = 360.0\text{ K}$:**
   $$\ln\left(\frac{P_2}{40.0}\right) = -\frac{36{,}000}{8.31446}\left(\frac{1}{360.0} - \frac{1}{330.0}\right) = +1.09338 \implies P_2 = 40.0\,e^{1.09338} = 119.37\text{ kPa}.$$

Now consider an equimolar ($x_1 = 0.500$, $x_2 = 0.500$) synthetic binary mixture at $300.0\text{ K}$ with Margules parameter $A = +3.20\text{ kJ/mol}$, $P_1^* = 80.0\text{ kPa}$, and $P_2^* = 50.0\text{ kPa}$:
2. **Activity coefficients and total vapor pressure:**
   $$\ln\gamma_1 = \frac{3200}{8.31446 \times 300.0}(0.500)^2 = 0.32073 \implies \gamma_1 = \gamma_2 = 1.3781,$$
   $$P_{\text{tot}} = 0.500(1.3781)(80.0) + 0.500(1.3781)(50.0) = 55.13 + 34.45 = 89.58\text{ kPa},$$
   substantially higher than the Raoult ideal sum $65.00\text{ kPa}$.

## 5. Model Assumptions and Scope Boundaries

Clausius–Clapeyron neglects liquid molar volume, gas-phase virial nonideality, and $\Delta_{\text{vap}} C_P$. One-parameter Margules curves assume symmetric excess mixing without specific hydrogen-bond association; asymmetric mixtures require two-parameter Margules or Wilson/NRTL models. No distillation column licensing, solvent extraction manufacturing, or clinical formulation claims are made.
