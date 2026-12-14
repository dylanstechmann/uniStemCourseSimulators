# Second and Third Laws, Calorimetric Entropy, and Residual Entropy

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. The Second Law, Clausius Inequality, and Statistical Entropy

Clausius defined the state function entropy via reversible heat transfer: $dS = \delta q_{\text{rev}} / T$. For any process between equilibrium states, the **Clausius inequality** requires $dS \ge \delta q / T$, where equality holds exclusively for reversible trajectories and strict inequality ($\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} > 0$) marks spontaneous irreversible change.

For $n$ moles of an ideal gas undergoing a change from $(T_1, V_1)$ to $(T_2, V_2)$ with constant $C_{V,m}$:

$$\Delta S = n C_{V,m}\ln\left(\frac{T_2}{T_1}\right) + n R\ln\left(\frac{V_2}{V_1}\right) = n C_{P,m}\ln\left(\frac{T_2}{T_1}\right) - n R\ln\left(\frac{P_2}{P_1}\right).$$

When $n_A$ and $n_B$ moles of distinct ideal gases mix at constant $T$ and $P$, each gas expands into the total volume ($x_i = n_i / n_{\text{tot}}$), yielding the positive ideal **entropy of mixing**:

$$\Delta_{\text{mix}} S = -n_{\text{tot}} R\sum_i x_i \ln x_i > 0.$$

## 2. The Third Law of Thermodynamics and Calorimetric Integration

The Nernst–Simon **Third Law** states that the entropy change of any isothermal process among condensed phases in internal equilibrium approaches zero as $T \to 0\text{ K}$, and by convention $S(0\text{ K}) = 0$ for every perfectly ordered pure crystalline substance. Absolute **calorimetric molar entropy** at temperature $T$ is obtained by integrating $C_{P,m}/T$ from $0\text{ K}$ while summing latent entropies $\Delta_{\text{trs}} H / T_{\text{trs}}$ at each first-order phase transition:

$$S_m^\circ(T) = \int_0^{T_m} \frac{C_{P,m}(s)}{T}\,dT + \frac{\Delta_{\text{fus}} H}{T_m} + \int_{T_m}^{T_b} \frac{C_{P,m}(l)}{T}\,dT + \frac{\Delta_{\text{vap}} H}{T_b} + \int_{T_b}^T \frac{C_{P,m}(g)}{T}\,dT.$$

Near $0\text{ K}$, insulating crystalline solids follow the **Debye $T^3$ law**, $C_{P,m}(T) \approx a T^3$, making $\int_0^{T_1} (a T^3 / T)\,dT = \frac{1}{3}a T_1^3 = \frac{1}{3}C_{P,m}(T_1)$ finite and analytically integrable below the lowest cryogenic measurement point $T_1$.

## 3. Residual Entropy and Frozen-In Disorder

When calorimetric entropy $S_{\text{cal}}^\circ(298\text{ K})$ falls measurably below the spectroscopic statistical entropy $S_{\text{spec}}^\circ(298\text{ K})$, the crystal retains orientational or configurational disorder as it cools into a metastable glass. According to Boltzmann's formula $S_0 = R\ln W$ for $W$ nearly isoenergetic orientations per molecule (for instance $W = 2$ in head-to-tail CO or $W = 3/2$ in Pauling's ice model), this frozen-in **residual entropy** explains the discrepancy without violating the Third Law, because the disordered crystal is kinetically arrested rather than at true equilibrium.

## 4. Worked Example: Cryogenic Calorimetric Entropy and Residual Disorder

Consider $1.00\text{ mol}$ of a synthetic crystalline compound measured down to $T_1 = 12.0\text{ K}$ where $C_{P,m}(12.0\text{ K}) = 2.40\text{ J/(mol}\cdot\text{K)}$ in the Debye $T^3$ regime, followed by solid heating from $12.0\text{ K}$ to melting at $T_m = 200.0\text{ K}$ with an average $C_{P,m}(s) = 42.0\text{ J/(mol}\cdot\text{K)}$ (illustrative constant approximation above $12\text{ K}$) and $\Delta_{\text{fus}} H = 8.40\text{ kJ/mol}$:

1. **Debye $0 \to 12.0\text{ K}$ contribution:**
   $$S_m(12.0\text{ K}) = \frac{1}{3} C_{P,m}(12.0\text{ K}) = \frac{2.40}{3} = 0.800\text{ J/(mol}\cdot\text{K)}.$$
2. **Solid heating $12.0 \to 200.0\text{ K}$:**
   $$\Delta S_{\text{heat}} = 42.0 \ln\left(\frac{200.0}{12.0}\right) = 42.0 \times 2.8134 = 118.16\text{ J/(mol}\cdot\text{K)}.$$
3. **Fusion at $200.0\text{ K}$:**
   $$\Delta_{\text{fus}} S = \frac{8400}{200.0} = 42.00\text{ J/(mol}\cdot\text{K)}, \qquad S_{\text{liq}}(200.0\text{ K}) = 0.80 + 118.16 + 42.00 = 160.96\text{ J/(mol}\cdot\text{K)}.$$
4. **Residual entropy for $W = 3$ frozen orientations:** $S_0 = R\ln 3 = 8.31446 \times 1.09861 = 9.134\text{ J/(mol}\cdot\text{K)}$.

## 5. Model Assumptions and Scope Boundaries

The Debye $T^3$ extrapolation requires $T_1 \ll \Theta_D$ (typically $T_1 \le 15\text{ K}$) and excludes electronic or nuclear-spin degeneracy contributions below $1\text{ K}$. Calorimetric entropy of real gases also requires a small Berthelot or virial gas-imperfection correction before comparing against ideal-gas spectroscopic values. All quantities here are synthetic educational models with no laboratory cryogenics procedures.
