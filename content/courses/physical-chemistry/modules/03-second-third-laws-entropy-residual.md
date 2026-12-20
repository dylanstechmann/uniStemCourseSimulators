# Second and Third Laws, Calorimetric Entropy, and Residual Entropy

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. The Second Law, Clausius Inequality, and Ideal Entropy Changes

While the First Law conserves total energy, it places no directional constraint on spontaneous processes. Clausius established the Second Law by defining the state function **entropy** $S$ via reversible heat transfer, $dS = \delta q_{\text{rev}} / T$. For any infinitesimal process between equilibrium states, the **Clausius inequality** requires:

$$dS \ge \frac{\delta q}{T},$$

where equality holds exclusively along reversible trajectories and strict inequality characterizes irreversible spontaneous evolution ($\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} > 0$). Because $S$ is a state function, $\Delta S$ between two equilibrium states $(T_1, V_1)$ and $(T_2, V_2)$ can always be evaluated along a convenient reversible path even when the actual physical process is irreversible. For $n$ moles of an ideal gas with constant heat capacities:

$$\Delta S = n C_{V,m}\ln\!\left(\frac{T_2}{T_1}\right) + n R\ln\!\left(\frac{V_2}{V_1}\right) = n C_{P,m}\ln\!\left(\frac{T_2}{T_1}\right) - n R\ln\!\left(\frac{P_2}{P_1}\right).$$

When distinct ideal gases with mole fractions $x_i = n_i / n_{\text{tot}}$ mix isothermally at constant total pressure $P$, each component expands reversibly from initial partial pressure $P$ to final partial pressure $x_i P$, yielding the strictly positive ideal **entropy of mixing**:

$$\Delta_{\text{mix}} S = -n_{\text{tot}} R\sum_i x_i \ln x_i > 0.$$

## 2. The Third Law and Absolute Calorimetric Entropy

The Nernst–Simon **Third Law** states that the entropy change of every isothermal process among condensed phases in internal equilibrium approaches zero as $T \to 0\text{ K}$; Planck's convention fixes $S(0\text{ K}) = 0$ for every perfectly ordered pure crystalline solid. Absolute **calorimetric molar entropy** at temperature $T$ is assembled by integrating $C_{P,m}/T$ from $0\text{ K}$ and summing first-order latent entropies $\Delta_{\text{trs}} H_m / T_{\text{trs}}$ at each phase transition:

$$S_m^\circ(T) = \int_0^{T_m} \frac{C_{P,m}(s)}{T}\,dT + \frac{\Delta_{\text{fus}} H_m}{T_m} + \int_{T_m}^{T_b} \frac{C_{P,m}(l)}{T}\,dT + \frac{\Delta_{\text{vap}} H_m}{T_b} + \int_{T_b}^T \frac{C_{P,m}(g)}{T}\,dT.$$

Because direct calorimetry stops at a lowest attainable cryogenic temperature $T_1$ (typically $5\text{–}15\text{ K}$), the remaining $0 \to T_1$ integral is closed analytically using the Debye $T^3$ lattice-vibration law, $C_{P,m}(T) \approx a T^3$, which guarantees convergence as $T \to 0$.

## 3. First-Principles Derivation: Carnot Proof of Entropy, Debye $T^3$ Integration, and Residual Disorder

### 3.1 Carnot Cycle Proof of Clausius State-Function Entropy

Consider $n$ moles of an ideal gas executing a four-step reversible **Carnot cycle** between hot reservoir $T_h$ and cold reservoir $T_c < T_h$:
1. **Isothermal expansion ($1 \to 2$ at $T_h$):** $\Delta U_{12} = 0$, so $q_h = -w_{12} = n R T_h \ln(V_2 / V_1) > 0$.
2. **Reversible adiabatic expansion ($2 \to 3$, $T_h \to T_c$):** $q_{23} = 0$ and $T_h V_2^{\gamma - 1} = T_c V_3^{\gamma - 1}$.
3. **Isothermal compression ($3 \to 4$ at $T_c$):** $\Delta U_{34} = 0$, so $q_c = -w_{34} = n R T_c \ln(V_4 / V_3) < 0$.
4. **Reversible adiabatic compression ($4 \to 1$, $T_c \to T_h$):** $q_{41} = 0$ and $T_c V_4^{\gamma - 1} = T_h V_1^{\gamma - 1}$.

Dividing step 2's adiabatic identity by step 4's eliminates $T_h/T_c$:

$$\left(\frac{V_2}{V_1}\right)^{\gamma - 1} = \left(\frac{V_3}{V_4}\right)^{\gamma - 1} \implies \frac{V_2}{V_1} = \frac{V_3}{V_4} \implies \ln\!\left(\frac{V_4}{V_3}\right) = -\ln\!\left(\frac{V_2}{V_1}\right).$$

Forming the sum of reduced heats immediately cancels both volume ratios:

$$\frac{q_h}{T_h} + \frac{q_c}{T_c} = n R \ln\!\left(\frac{V_2}{V_1}\right) + n R \ln\!\left(\frac{V_4}{V_3}\right) = 0, \qquad \eta_{\text{Carnot}} = \frac{|w_{\text{net}}|}{q_h} = 1 + \frac{q_c}{q_h} = 1 - \frac{T_c}{T_h}.$$

By Carnot's theorem (a direct corollary of the Kelvin–Planck statement that no engine converts heat from a single reservoir completely into work), every reversible engine operating between $T_h$ and $T_c$ achieves the exact same $\eta_{\text{Carnot}}$ regardless of working fluid, while any irreversible cycle satisfies $\eta_{\text{irr}} < \eta_{\text{Carnot}}$, i.e., $q_h/T_h + q_c/T_c < 0$. Partitioning an arbitrary smooth closed cycle on a $P$–$V$ plane into a dense mesh of infinitesimal Carnot cycles whose interior adiabats cancel pairwise proves **Clausius's theorem**:

$$\oint \frac{\delta q_{\text{rev}}}{T} = 0, \qquad \oint \frac{\delta q}{T} \le 0.$$

Vanishing of the cyclic integral proves that $dS = \delta q_{\text{rev}}/T$ is an exact differential defining the state function $S$. Closing any irreversible path $A \to B$ with a reversible return leg $B \to A$ yields $\int_A^B \frac{\delta q}{T} + (S_A - S_B) \le 0$, establishing $\Delta S = S_B - S_A \ge \int_A^B \frac{\delta q}{T}$.

### 3.2 Third-Law Debye $T^3$ Phonon Law and Cryogenic Integration

In a 3D insulating crystal of volume $V$ containing $N_A$ atoms, long-wavelength acoustic lattice vibrations (one longitudinal and two transverse branches with effective sound speed $c_s$) occupy a spherical Debye density of states $g(\omega) = \frac{3 V}{2\pi^2 c_s^3}\,\omega^2$ up to cutoff frequency $\omega_D$ normalized to $3 N_A$ total modes: $\int_0^{\omega_D} g(\omega)\,d\omega = 3 N_A \implies g(\omega) = 9 N_A \omega^2 / \omega_D^3$. Defining the **Debye temperature** $\Theta_D = \hbar\omega_D / k_B$ and dimensionless variable $x = \hbar\omega/(k_B T)$, the molar vibrational internal energy and heat capacity are:

$$U_{\text{lat},m}(T) = \int_0^{\omega_D} \frac{\hbar\omega\,g(\omega)}{e^{\hbar\omega/(k_B T)} - 1}\,d\omega = 9 R T\left(\frac{T}{\Theta_D}\right)^3 \int_0^{\Theta_D/T} \frac{x^3}{e^x - 1}\,dx,$$

$$C_{V,m}(T) = \left(\frac{\partial U_{\text{lat},m}}{\partial T}\right)_V = 9 R\left(\frac{T}{\Theta_D}\right)^3 \int_0^{\Theta_D/T} \frac{x^4 e^x}{(e^x - 1)^2}\,dx.$$

In the cryogenic limit $T \ll \Theta_D$, the upper integration limit $\Theta_D / T \to \infty$ converges rapidly to the exact Riemann-zeta integral $\int_0^\infty \frac{x^4 e^x}{(e^x - 1)^2}\,dx = \frac{4\pi^4}{15}$, yielding the **Debye $T^3$ law**:

$$C_{V,m}(T) = \frac{12\pi^4}{5}\,R\left(\frac{T}{\Theta_D}\right)^3 \equiv a T^3 \qquad (T \ll \Theta_D).$$

Because $C_{P,m} - C_{V,m} = T V_m \alpha^2/\kappa_T \propto T^7$ vanishes far faster than $T^3$ near $0\text{ K}$, $C_{P,m}(T) \approx C_{V,m}(T) = a T^3$ below $T_1$. Integrating $C_{P,m}/T$ from $0$ to $T_1$ yields the exact cryogenic entropy anchor:

$$S_m(T_1) = \int_0^{T_1} \frac{a T^3}{T}\,dT = \frac{1}{3}\,a T_1^3 = \frac{1}{3}\,C_{P,m}(T_1).$$

Furthermore, the Third Law forces $(\partial S/\partial P)_T = -(\partial V/\partial T)_P \to 0$ as $T \to 0$, proving that the thermal expansion coefficient $\alpha$ of every equilibrium condensed phase must vanish at absolute zero.

### 3.3 Boltzmann Residual Entropy and Pauling's Hexagonal Ice Proof

Boltzmann linked thermodynamic entropy to microstate multiplicity $\Omega$ by requiring $S(\Omega_1 \Omega_2) = S(\Omega_1) + S(\Omega_2)$ for independent subsystems, uniquely selecting $S = k_B \ln\Omega$. When a crystal cools faster than reorientation kinetics allow it to reach its unique ground-state ordering, each of $N_A$ molecules remains kinetically frozen into $W$ nearly isoenergetic orientations ($\Omega = W^{N_A}$), leaving a nonzero **residual entropy** at $T \to 0$:

$$S_0 = k_B \ln\!\left(W^{N_A}\right) = R\ln W.$$

A classic benchmark is **Pauling's residual entropy of hexagonal ice ($\text{I}_h$)**:
1. A crystal of $N$ water molecules forms $2N$ hydrogen-bonded $\text{O}\text{–}\text{H}\cdots\text{O}$ linkages; placing each proton on either of two asymmetric off-center sites gives $2^{2N}$ raw configurations.
2. Around each oxygen atom, $4$ adjacent bonds yield $2^4 = 16$ local proton arrangements, of which only $\binom{4}{2} = 6$ obey the Bernal–Fowler ice rules (two covalent short bonds, two hydrogen long bonds).
3. Treating oxygen constraints as statistically independent scales the multiplicity to $\Omega_{\text{ice}} \approx 2^{2N}(6/16)^N = (3/2)^N$, predicting:

$$S_{0,\text{ice}} = R\ln\!\left(\frac{3}{2}\right) = 8.31446 \times 0.40547 = 3.371\text{ J/(mol}\cdot\text{K)},$$

in striking agreement with the measured difference $S_{\text{spec}}^\circ - S_{\text{cal}}^\circ \approx 3.4\text{ J/(mol}\cdot\text{K)}$ (exact series refinements give $W \approx 1.50685$).

## 4. Quantitative Scaling and Regime Comparison

| Entropy contribution / regime | Temperature or state scale | Governing mathematical form | Typical magnitude [$\text{J/(mol}\cdot\text{K)}$] | Dominant physical mechanism |
| --- | --- | --- | --- | --- |
| Insulator Debye phonon $T^3$ | $T \lesssim 0.1\,\Theta_D$ | $S_m(T) = \frac{4\pi^4}{5} R (T/\Theta_D)^3$ | $0.05\text{–}2.0$ | Long-wavelength 3D acoustic phonons |
| Conduction electrons (metals) | $T \ll T_F$ ($< 4\text{ K}$) | $C_{V,\text{el}} = \gamma_{\text{el}} T$, $S_{\text{el}} = \gamma_{\text{el}} T$ | $10^{-3}\text{–}10^{-1}$ | Linear Fermi-edge excitations dominate $T^3$ below $\sim 2\text{ K}$ |
| Orientational residual disorder | Kinetically frozen glass / crystal | $S_0 = R\ln W$ | $3.37$ (ice) to $11.5$ ($W=4$) | Arrested dipole/proton configurations ($\tau_{\text{relax}} \gg \tau_{\text{cool}}$) |
| First-order fusion | At $T_m$ | $\Delta_{\text{fus}} S_m = \Delta_{\text{fus}} H_m / T_m$ | $8\text{–}50$ | Loss of long-range crystalline translational order |
| Trouton normal vaporization | At normal $T_b$ (nonpolar) | $\Delta_{\text{vap}} S_m \approx 85\text{–}90$ | $\sim 88$ | Large free-volume expansion into vapor phase |
| Ideal binary mixing ($x = 0.5$) | Constant $T, P$ | $\Delta_{\text{mix}} S_m = R\ln 2$ | $5.763$ | Combinatorial spatial indistinguishability loss |

## 5. Worked Example: Cryogenic Calorimetric Entropy and Residual Disorder

Consider $1.00\text{ mol}$ of a synthetic crystalline compound measured down to $T_1 = 12.0\text{ K}$ where $C_{P,m}(12.0\text{ K}) = 2.40\text{ J/(mol}\cdot\text{K)}$ in the Debye $T^3$ regime, followed by solid heating from $12.0\text{ K}$ to melting at $T_m = 200.0\text{ K}$ with an average $C_{P,m}(s) = 42.0\text{ J/(mol}\cdot\text{K)}$ (illustrative constant approximation above $12\text{ K}$) and $\Delta_{\text{fus}} H = 8.40\text{ kJ/mol}$:

1. **Debye $0 \to 12.0\text{ K}$ contribution:**
   $$S_m(12.0\text{ K}) = \frac{1}{3} C_{P,m}(12.0\text{ K}) = \frac{2.40}{3} = 0.800\text{ J/(mol}\cdot\text{K)}.$$
2. **Solid heating $12.0 \to 200.0\text{ K}$:**
   $$\Delta S_{\text{heat}} = 42.0 \ln\!\left(\frac{200.0}{12.0}\right) = 42.0 \times 2.8134 = 118.16\text{ J/(mol}\cdot\text{K)}.$$
3. **Fusion at $200.0\text{ K}$:**
   $$\Delta_{\text{fus}} S = \frac{8400}{200.0} = 42.00\text{ J/(mol}\cdot\text{K)}, \qquad S_{\text{liq}}(200.0\text{ K}) = 0.80 + 118.16 + 42.00 = 160.96\text{ J/(mol}\cdot\text{K)}.$$
4. **Residual entropy for $W = 3$ frozen orientations:** $S_0 = R\ln 3 = 8.31446 \times 1.09861 = 9.134\text{ J/(mol}\cdot\text{K)}$.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Breakdown of Debye $T^3$ above $0.1\,\Theta_D$ or in metals/layered solids:** Optical phonon branches, 2D layered graphite-like dispersion ($C_V \propto T^2$), and metallic conduction electrons ($\gamma_{\text{el}} T$) all deviate from pure $a T^3$; extrapolating from $T_1 > 0.1\,\Theta_D$ systematically misestimates $S_m(T_1)$.
2. **Hidden low-temperature Schottky and magnetic transitions:** Paramagnetic salts and nuclear-spin systems can exhibit sharp heat-capacity anomalies below $1\text{ K}$ ($\Delta S = R\ln(2S+1)$). Stopping calorimetry at $10\text{ K}$ omits these ordering peaks, creating an apparent residual entropy even when equilibrium ordering occurs at millikelvin temperatures.
3. **Gas-imperfection correction in Third-Law reconciliation:** Comparing $S_{\text{cal}}^\circ(298\text{ K})$ against ideal-gas spectroscopic entropy $S_{\text{spec}}^\circ$ requires adding a small real-gas correction $\Delta S_{\text{imp}} = \int_0^{P^\circ} \left[\frac{R}{P} - \left(\frac{\partial V_m}{\partial T}\right)_P\right] dP \approx P^\circ \frac{dB}{dT}$ (often $0.1\text{–}1.5\text{ J/(mol}\cdot\text{K)}$) so that real-gas deviations are not misdiagnosed as frozen crystal disorder.
4. **Slow glass relaxation vs. thermodynamic equilibrium:** Annealed crystals near solid-state orientational transitions can release slow exothermic drift during adiabatic calorimetry, biasing apparent $C_P(T)$ unless equilibration hold times exceed the structural relaxation time.

### 6.2 Scope Boundaries

All thermodynamic values and crystal parameters above are synthetic instructional models. No cryogenic apparatus operation, industrial refrigeration design, or clinical/regulatory claims are represented.
