# Nuclear Binding Energy, Mass Defect, Reaction $Q$-Values, Thresholds, and Bateman Decay Chains

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Mass Defect, Binding Energy, and the Semi-Empirical Mass Formula

Atomic nuclei are bound quantum systems whose rest mass is strictly smaller than the sum of their constituent free protons and neutrons. For a neutral atom of atomic number $Z$, neutron number $N$, and mass number $A = Z + N$, the mass defect $\Delta m$ expressed in unified atomic mass units ($\text{u}$, where $1\text{ u} \approx 931.494\text{ MeV}/c^2$) is:

$$\Delta m(Z, A) = Z\,m_{\text{H}} + N\,m_n - M_{\text{atom}}(Z, A),$$

where $m_{\text{H}} = 1.007825\text{ u}$ is the mass of a neutral ${}^1\text{H}$ atom (canceling electron rest masses for neutral-atom mass tables up to tiny electron binding energies) and $m_n = 1.008665\text{ u}$ is the free neutron mass. Multiplying $\Delta m$ by $c^2 = 931.494\text{ MeV}/\text{u}$ gives the total nuclear binding energy $B(Z, A) = \Delta m\,c^2$, and dividing by $A$ gives the binding energy per nucleon $B/A$.

Across the chart of nuclides, $B/A$ rises rapidly for light nuclei, peaks near $8.79\text{ MeV}$ per nucleon around mass number $A \approx 56\text{–}62$, and gradually decreases to roughly $7.59\text{ MeV}$ per nucleon for actinides near $A \approx 235$. This single curve explains why both fusion of very light nuclides and fission of heavy actinides release net energy: moving toward the iron–nickel peak increases total binding energy and reduces total rest mass.

Macroscopically, the Bethe–Weizsäcker liquid-drop semi-empirical mass formula (SEMF) models $B(Z, A)$ as five competing physical terms:

$$B(Z, A) = a_V A - a_S A^{2/3} - a_C \frac{Z(Z - 1)}{A^{1/3}} - a_A \frac{(A - 2Z)^2}{A} + \delta(A, Z),$$

representing short-range volume attraction ($a_V A$, reflecting nuclear force saturation), unsaturated surface tension ($-a_S A^{2/3}$), long-range proton Coulomb repulsion ($-a_C Z(Z - 1)A^{-1/3}$), Pauli exclusion neutron–proton asymmetry ($-a_A(A - 2Z)^2 A^{-1}$), and spin-pairing $\delta(A, Z)$ (positive for even–even nuclei, zero for odd-$A$, negative for odd–odd). Representative textbook fits place $a_V \approx 15.6\text{ MeV}$, $a_S \approx 17.2\text{ MeV}$, $a_C \approx 0.71\text{ MeV}$, and $a_A \approx 23.2\text{ MeV}$.

## 2. First-Principles Derivations

### 2.1 Bethe–Weizsäcker Valley of Beta Stability

At fixed mass number $A$ (along an isobaric chain connected by $\beta^\pm$ decay or electron capture), nuclear stability minimizes the neutral atomic rest energy $M_{\text{atom}}(Z, A)c^2 = Z\,m_{\text{H}} c^2 + (A - Z)\,m_n c^2 - B(Z, A)$. Using the smooth continuum Coulomb term $a_C Z^2 A^{-1/3}$ (valid for $Z \gg 1$) and omitting the discrete pairing step $\delta(A, Z)$, differentiating with respect to $Z$ at constant $A$ yields:

$$\left.\frac{\partial (M_{\text{atom}} c^2)}{\partial Z}\right|_A = -(m_n - m_{\text{H}})c^2 + \frac{2 a_C Z}{A^{1/3}} - \frac{4 a_A (A - 2Z)}{A} = 0.$$

Solving linearly for the minimum-mass atomic number $Z_{\text{min}}(A)$ gives the isobaric valley of beta stability:

$$Z_{\text{min}}(A) = \frac{\dfrac{A}{2} + \dfrac{(m_n - m_{\text{H}})c^2}{8 a_A}\,A}{1 + \dfrac{a_C}{4 a_A}\,A^{2/3}}.$$

Because $(m_n - m_{\text{H}})c^2 = 0.7823\text{ MeV} \ll 4 a_A \approx 93\text{ MeV}$, maximizing $B(Z, A)$ directly ($\partial B/\partial Z|_A = 0$) recovers the clean leading-order stability law:

$$Z^*(A) = \frac{A}{2 + \dfrac{a_C}{2 a_A}\,A^{2/3}}.$$

For light nuclei ($A \lesssim 40$), $(a_C / 2 a_A) A^{2/3} \ll 2$, forcing $Z^* \approx A/2$ ($N \approx Z$). For heavy nuclei ($A \approx 200$), the Coulomb denominator grows to $\sim 2.5$, bending the stability line to $N/Z \approx 1.5$.

### 2.2 Relativistic Reaction $Q$-Value and Endothermic Threshold Kinematics

Consider a two-body reaction $a + X \to Y + b$ where projectile $a$ with kinetic energy $K_a$ and relativistic four-momentum $P_a^\mu = (E_a / c, \mathbf{p}_a)$ strikes a stationary target $X$ with $P_X^\mu = (m_X c, \mathbf{0})$. Total relativistic energy conservation $E_a + m_X c^2 = E_Y + E_b$ yields the reaction $Q$-value:

$$Q = \left(m_a + m_X - m_Y - m_b\right)c^2 = K_Y + K_b - K_a = B_Y + B_b - B_a - B_X.$$

When $Q < 0$ (endothermic), the minimum incident energy occurs when products $Y$ and $b$ are created **at rest in the center-of-mass (CM) frame**, so total CM energy equals $(m_Y + m_b)c^2$. Equating the Lorentz invariant Mandelstam squared mass $s = \left(\sum E_i\right)^2 - \left(\sum \mathbf{p}_i c\right)^2$ in the laboratory frame and CM frame at threshold gives:

$$(E_a + m_X c^2)^2 - p_a^2 c^2 = (m_Y + m_b)^2 c^4.$$

Expanding the left-hand side and substituting the relativistic dispersion identity $E_a^2 - p_a^2 c^2 = m_a^2 c^4$ alongside $E_a = K_{\text{th}} + m_a c^2$ produces:

$$m_a^2 c^4 + 2 m_X c^2 (K_{\text{th}} + m_a c^2) + m_X^2 c^4 = (m_Y + m_b)^2 c^4.$$

Grouping $(m_a + m_X)^2 c^4$ and factoring the difference of squares $(m_Y + m_b)^2 - (m_a + m_X)^2 = \left(m_Y + m_b - m_a - m_X\right)\,\left(m_Y + m_b + m_a + m_X\right) = (-Q / c^2)\,\left(m_a + m_X + m_Y + m_b\right)$ yields the **exact relativistic threshold kinetic energy**:

$$K_{\text{th}}^{\text{rel}} = -Q\,\frac{m_a + m_X + m_Y + m_b}{2 m_X}.$$

In the non-relativistic limit where $|Q| \ll (m_a + m_X)c^2$, setting $m_Y + m_b \approx m_a + m_X$ reduces the exact expression immediately to the familiar laboratory threshold:

$$K_{\text{th}} = -Q\,\frac{m_Y + m_b}{m_Y + m_b - m_a} \approx -Q\left(1 + \frac{m_a}{m_X}\right).$$

Because total laboratory momentum cannot vanish for $m_a > 0$, $K_{\text{th}}$ strictly exceeds $|Q|$ by the unrecoverable CM translational kinetic energy $\frac{m_a}{m_a + m_X} K_{\text{th}}$.

### 2.3 Exact Bateman Two-Step ODE Integration and Equilibrium Limits

For a two-step radioactive chain $1 \xrightarrow{\lambda_1} 2 \xrightarrow{\lambda_2} 3$ with distinct decay constants ($\lambda_1 \neq \lambda_2$) and initial conditions $N_1(0) = N_{1,0}$, $N_2(0) = 0$, solving $dN_1/dt = -\lambda_1 N_1$ gives $N_1(t) = N_{1,0} e^{-\lambda_1 t}$ and activity $A_1(t) = \lambda_1 N_1(t)$. The daughter balance is a first-order linear non-homogeneous ODE:

$$\frac{dN_2}{dt} + \lambda_2 N_2(t) = \lambda_1 N_{1,0}\,e^{-\lambda_1 t}.$$

Multiplying through by the integrating factor $e^{\lambda_2 t}$ turns the left-hand side into an exact derivative:

$$\frac{d}{dt}\!\left(N_2(t)\,e^{\lambda_2 t}\right) = \lambda_1 N_{1,0}\,e^{(\lambda_2 - \lambda_1)t}.$$

Integrating from $0$ to $t$ with $N_2(0) = 0$ and multiplying by $e^{-\lambda_2 t}$ yields the exact two-step Bateman population and activity $A_2(t) = \lambda_2 N_2(t)$:

$$N_2(t) = N_{1,0}\,\frac{\lambda_1}{\lambda_2 - \lambda_1}\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right), \qquad A_2(t) = A_1(0)\,\frac{\lambda_2}{\lambda_2 - \lambda_1}\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right).$$

Setting $dN_2/dt = 0$ requires $\lambda_1 e^{-\lambda_1 t_{\text{max}}} = \lambda_2 e^{-\lambda_2 t_{\text{max}}}$, which simultaneously implies $A_2(t_{\text{max}}) = A_1(t_{\text{max}})$ and isolates the unique peak time:

$$t_{\text{max}} = \frac{\ln(\lambda_2 / \lambda_1)}{\lambda_2 - \lambda_1}.$$

Dividing $A_2(t)$ by $A_1(t) = A_1(0) e^{-\lambda_1 t}$ reveals the three asymptotic chain regimes directly from the ratio $\kappa = \lambda_2 / \lambda_1$:

$$\frac{A_2(t)}{A_1(t)} = \frac{\lambda_2}{\lambda_2 - \lambda_1}\left(1 - e^{-(\lambda_2 - \lambda_1)t}\right).$$

When $\lambda_2 \gg \lambda_1$ ($\kappa \gg 1$), $e^{-(\lambda_2 - \lambda_1)t} \to 0$ rapidly and $A_2 / A_1 \to 1$ (**secular equilibrium**). When $\lambda_2 > \lambda_1$ with moderate $\kappa$, $A_2 / A_1 \to \lambda_2 / (\lambda_2 - \lambda_1) > 1$ (**transient equilibrium**), so daughter activity exceeds parent activity while decaying at the parent rate $\lambda_1$. When $\lambda_2 < \lambda_1$ ($\kappa < 1$), $e^{-(\lambda_2 - \lambda_1)t}$ grows unboundedly: no equilibrium forms, and the daughter outlives the parent. For competing partial decay channels $\lambda_a$ and $\lambda_b$, total decay constant adds as $\lambda_{\text{tot}} = \lambda_a + \lambda_b$ with branching ratio $f_a = \lambda_a / \lambda_{\text{tot}}$.

## 3. Quantitative Scaling & Regime Comparison

| Physical Regime | Dimensionless Control Group | Governing Closed-Form Law | Validity Limit & Asymptotic Behavior |
| --- | --- | --- | --- |
| Light-nucleus stability | $\dfrac{a_C}{2 a_A} A^{2/3} \ll 2$ | $Z^*(A) \approx A/2$ | Symmetry dominates for $A \lesssim 40$; fails near magic shells |
| Heavy-nucleus stability | $\dfrac{a_C}{2 a_A} A^{2/3} \sim 0.4\text{–}0.7$ | $Z^*(A) = \dfrac{A}{2 + (a_C / 2 a_A) A^{2/3}}$ | $N/Z$ rises to $\sim 1.5$; fission barrier vanishes as $Z^2/A \to 47$ |
| Non-relativistic threshold | $\dfrac{|Q|}{(m_a + m_X)c^2} \ll 1$ | $K_{\text{th}} \approx -Q\left(1 + \dfrac{m_a}{m_X}\right)$ | Accurate to $< 0.1\%$ for MeV-scale nuclear reactions on $A \ge 4$ |
| Relativistic threshold | $\dfrac{|Q|}{(m_a + m_X)c^2} \gtrsim 0.05$ | $K_{\text{th}}^{\text{rel}} = -Q\,\dfrac{m_a + m_X + m_Y + m_b}{2 m_X}$ | Exact from $s$-invariance; essential for GeV particle production |
| Secular decay equilibrium | $\kappa = \lambda_2/\lambda_1 \gg 1$, $\lambda_2 t \gg 1$ | $A_2(t) \approx A_1(t)$ | Daughter activity tracks parent; error $\sim 1/\kappa$ |
| Transient decay equilibrium | $\kappa = \lambda_2/\lambda_1 > 1$, $(\lambda_2 - \lambda_1)t \gg 1$ | $\dfrac{A_2(t)}{A_1(t)} \to \dfrac{\kappa}{\kappa - 1} > 1$ | Both decay as $e^{-\lambda_1 t}$; peak occurs at $t_{\text{max}}$ |
| No decay equilibrium | $\kappa = \lambda_2/\lambda_1 < 1$ | $A_2(t) \sim A_1(0)\dfrac{\kappa}{1 - \kappa}\,e^{-\lambda_2 t}$ | Parent exhausts early; daughter decays at own slower rate $\lambda_2$ |

## 4. Worked Example: Synthetic $Q$-Value, Threshold, and Bateman Peak

Consider a fictional endothermic reaction on a stationary target of mass $m_X = 14.003\text{ u}$ struck by a projectile of mass $m_a = 4.0026\text{ u}$, producing products with total rest mass exceeding reactants by $\Delta M = +0.00128\text{ u}$:

1. **Reaction $Q$-value:** $Q = -\Delta M\,c^2 = -0.00128 \times 931.494 = -1.192\text{ MeV}$.
2. **Non-relativistic lab threshold:**
   $$K_{\text{th}} = -Q\left(1 + \frac{m_a}{m_X}\right) = 1.192\left(1 + \frac{4.0026}{14.003}\right) = 1.192 \times 1.2858 = 1.533\text{ MeV}.$$
   An incident kinetic energy of $1.30\text{ MeV}$ exceeds $|Q|$ but still fails to initiate the reaction because $0.341\text{ MeV}$ is locked into center-of-mass translation. Comparing against the exact relativistic formula gives a fractional correction of only $|Q| / [2(m_a + m_X)c^2] \approx 3.6 \times 10^{-5}$.

Now consider a synthetic two-step decay chain starting with pure parent activity $A_1(0) = 1000\text{ Bq}$ having $\lambda_1 = 0.050\text{ h}^{-1}$ feeding a daughter with $\lambda_2 = 0.250\text{ h}^{-1}$ ($N_2(0) = 0$):
1. **Peak daughter time:** $t_{\text{max}} = \frac{\ln(0.250 / 0.050)}{0.250 - 0.050} = \frac{\ln(5)}{0.200} = 8.047\text{ h}$.
2. **Peak daughter activity:** At $t_{\text{max}}$, $A_2(t_{\text{max}}) = A_1(t_{\text{max}}) = 1000\,e^{-0.050 \times 8.047} = 668.7\text{ Bq}$.
3. **Late-time transient ratio:** For $t \gg 5\text{ h}$, $A_2(t) / A_1(t) \to \frac{0.250}{0.250 - 0.050} = 1.250$.

## 5. Model Breakdown & Engineering Confounders

- **Quantum shell closures and nuclear deformation:** The liquid-drop SEMF captures smooth macroscopic trends to $\sim 1\%$ accuracy for $A > 20$, but misses $5\text{–}12\text{ MeV}$ binding spikes at proton or neutron magic numbers ($2, 8, 20, 28, 50, 82, 126$) and mid-shell quadrupole deformation energies.
- **Coulomb barrier suppression in charged entrance channels:** Even above the energetic threshold $K_{\text{th}}$, charged projectiles ($p, d, \alpha$) face a repulsive barrier $V_C \sim Z_a Z_X e^2 / (4\pi \varepsilon_0 R)$ that exponentially suppresses reaction probability via the Gamow tunneling factor unless $K_{\text{CM}}$ approaches $V_C$.
- **Degenerate decay constants and neutron transmutation:** When $\lambda_2 \to \lambda_1$, L'Hôpital's rule replaces the Bateman difference with $N_2(t) = \lambda_1 N_{1,0}\,t\,e^{-\lambda_1 t}$ (peaking at $t_{\text{max}} = 1/\lambda_1$). Inside an operating neutron flux, effective removal constants $\lambda_{i,\text{eff}} = \lambda_i + \sigma_{a,i}\phi$ couple Bateman decay to neutron transmutation and burnup.
- **Electron binding and chemical recoil shifts:** Neutral-atom mass tables cancel electron rest masses for $\beta^-$ and $\alpha$ decays, but $\beta^+$ decay requires subtracting an extra $2 m_e c^2 = 1.022\text{ MeV}$ threshold from the neutral-atom mass difference.

All numerical examples above are synthetic pedagogical models; nuclear proliferation, enrichment separations, operational licensing, and clinical radioisotope dosing remain strictly excluded from this course.
