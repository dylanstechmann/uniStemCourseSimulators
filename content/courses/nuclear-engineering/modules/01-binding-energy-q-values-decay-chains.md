# Nuclear Binding Energy, Mass Defect, Reaction $Q$-Values, Thresholds, and Bateman Decay Chains

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Mass Defect, Binding Energy, and the Semi-Empirical Mass Formula

Atomic nuclei are bound quantum systems whose rest mass is strictly smaller than the sum of their constituent free protons and neutrons. For a neutral atom of atomic number $Z$, neutron number $N$, and mass number $A = Z + N$, the mass defect $\Delta m$ expressed in unified atomic mass units ($\text{u}$, where $1\text{ u} \approx 931.494\text{ MeV}/c^2$) is:

$$\Delta m(Z, A) = Z\,m_{\text{H}} + N\,m_n - M_{\text{atom}}(Z, A),$$

where $m_{\text{H}} = 1.007825\text{ u}$ is the mass of a neutral ${}^1\text{H}$ atom (canceling electron rest masses for neutral-atom mass tables up to tiny electron binding energies) and $m_n = 1.008665\text{ u}$ is the free neutron mass. Multiplying $\Delta m$ by $c^2 = 931.494\text{ MeV}/\text{u}$ gives the total nuclear binding energy $B(Z, A) = \Delta m\,c^2$, and dividing by $A$ gives the binding energy per nucleon $B/A$.

Across the chart of nuclides, $B/A$ rises rapidly for light nuclei, peaks near $8.79\text{ MeV}$ per nucleon around mass number $A \approx 56\text{–}62$, and gradually decreases to roughly $7.59\text{ MeV}$ per nucleon for actinides near $A \approx 235$. This single curve explains why both fusion of very light nuclides and fission of heavy actinides release net energy: moving toward the iron–nickel peak increases total binding energy and reduces total rest mass.

Macroscopically, the liquid-drop semi-empirical mass formula models $B(Z, A)$ as five competing terms:

$$B(Z, A) = a_V A - a_S A^{2/3} - a_C \frac{Z(Z - 1)}{A^{1/3}} - a_A \frac{(A - 2Z)^2}{A} + \delta(A, Z),$$

representing volume attraction ($a_V A$), unsaturated surface tension ($-a_S A^{2/3}$), long-range Coulomb repulsion among protons ($-a_C Z(Z-1)A^{-1/3}$), Pauli neutron–proton asymmetry ($-a_A(A-2Z)^2 A^{-1}$), and spin-pairing $\delta(A, Z)$ (positive for even–even nuclei, zero for odd-$A$, negative for odd–odd). Because Coulomb repulsion scales roughly as $Z^2 A^{-1/3}$ while volume binding scales as $A$, heavy stable nuclei require an excess of neutrons ($N > Z$) to dilute electrostatic repulsion.

## 2. Reaction $Q$-Values and Kinematic Threshold Energies

Consider a generic two-body nuclear reaction $a + X \to Y + b$ involving incident particle $a$ on stationary target $X$. Conserving total relativistic energy across initial and final rest masses defines the reaction $Q$-value:

$$Q = \left(m_a + m_X - m_Y - m_b\right) c^2 = K_Y + K_b - K_a.$$

Equivalently, using nuclear binding energies $B_i$, $Q = B_Y + B_b - B_a - B_X$. When $Q > 0$, the reaction is exothermic (exoergic): rest mass decreases and kinetic energy increases, so the reaction can proceed even at arbitrarily low incident kinetic energy if no Coulomb barrier blocks entrance. When $Q < 0$, the reaction is endothermic (endoergic): rest mass increases by $|Q|$, so incident particle $a$ must supply not only $|Q|$ in the center-of-mass frame, but also enough lab-frame kinetic energy to conserve linear momentum.

Because total momentum cannot vanish in the lab frame when target $X$ is initially at rest, only a fraction of $K_a$ is available in the center-of-mass frame. Evaluating the relativistic threshold invariant $(E_{\text{tot}}^2 - p_{\text{tot}}^2 c^2)$—or in the non-relativistic regime where $|Q| \ll m c^2$—gives the minimum laboratory kinetic energy $K_{\text{th}}$ required for an endothermic reaction ($Q < 0$):

$$K_{\text{th}} = -Q\,\frac{m_Y + m_b}{m_Y + m_b - m_a} \approx -Q\left(1 + \frac{m_a}{m_X}\right).$$

Notice that $K_{\text{th}} > |Q|$ whenever $m_a > 0$: a light projectile ($m_a \ll m_X$) transfers most of its kinetic energy into internal excitation, whereas a heavy projectile hitting a light target carries a large fraction of its energy as unrecoverable center-of-mass motion.

## 3. Radioactive Decay Laws and the Bateman Equations

Unstable nuclei undergo spontaneous decay with a constant decay probability per unit time $\lambda = \ln(2) / t_{1/2}$, where $t_{1/2}$ is the half-life and $\tau = 1/\lambda$ is the mean lifetime. For a single isolated nuclide, $dN_1/dt = -\lambda_1 N_1$, giving $N_1(t) = N_1(0) e^{-\lambda_1 t}$ and activity $A_1(t) = \lambda_1 N_1(t)$ in becquerels ($\text{Bq} = \text{s}^{-1}$).

In coupled decay chains $1 \xrightarrow{\lambda_1} 2 \xrightarrow{\lambda_2} 3$ (and higher members) with no initial daughter ($N_2(0) = 0$) and distinct decay constants ($\lambda_1 \neq \lambda_2$), integrating the linear ordinary differential equation

$$\frac{dN_2}{dt} = \lambda_1 N_1(t) - \lambda_2 N_2(t)$$

yields the two-species Bateman solution:

$$N_2(t) = N_1(0)\,\frac{\lambda_1}{\lambda_2 - \lambda_1}\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right), \qquad A_2(t) = A_1(0)\,\frac{\lambda_2}{\lambda_2 - \lambda_1}\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right).$$

The daughter population reaches a peak at $t_{\text{max}} = \frac{\ln(\lambda_2 / \lambda_1)}{\lambda_2 - \lambda_1}$, where $dN_2/dt = 0$ and instantaneously $A_2(t_{\text{max}}) = A_1(t_{\text{max}})$. Two limiting equilibria govern chain behavior:
- **Secular equilibrium ($\lambda_2 \gg \lambda_1$, i.e., $t_{1/2,2} \ll t_{1/2,1}$):** For $t \gg 1/\lambda_2$, $e^{-\lambda_2 t} \to 0$ and $A_2(t) \approx A_1(t)$ because $\lambda_2 / (\lambda_2 - \lambda_1) \approx 1$.
- **Transient equilibrium ($\lambda_2 > \lambda_1$ with comparable timescales):** At late times ($t \gg 1/(\lambda_2 - \lambda_1)$), $A_2(t) / A_1(t) \to \lambda_2 / (\lambda_2 - \lambda_1) > 1$, so the daughter activity exceeds the parent activity while both decay at the parent rate $\lambda_1$.
- **No equilibrium ($\lambda_2 < \lambda_1$):** The shorter-lived parent decays away first, leaving the daughter decaying at its own slower rate $\lambda_2$.

When a nuclide decays via competing partial branches with decay constants $\lambda_a$ and $\lambda_b$, total decay constant adds as $\lambda_{\text{tot}} = \lambda_a + \lambda_b$, and the branching ratio to channel $a$ is $f_a = \lambda_a / \lambda_{\text{tot}}$.

## 4. Worked Example: Synthetic $Q$-Value, Threshold, and Bateman Peak

Consider a fictional endothermic reaction on a stationary target of mass $m_X = 14.003\text{ u}$ struck by a projectile of mass $m_a = 4.0026\text{ u}$, producing products with total rest mass exceeding reactants by $\Delta M = +0.00128\text{ u}$:

1. **Reaction $Q$-value:** $Q = -\Delta M\,c^2 = -0.00128 \times 931.494 = -1.192\text{ MeV}$.
2. **Non-relativistic lab threshold:**
   $$K_{\text{th}} = -Q\left(1 + \frac{m_a}{m_X}\right) = 1.192\left(1 + \frac{4.0026}{14.003}\right) = 1.192 \times 1.2858 = 1.533\text{ MeV}.$$
   An incident kinetic energy of $1.30\text{ MeV}$ exceeds $|Q|$ but still fails to initiate the reaction because $0.341\text{ MeV}$ is locked into center-of-mass translation.

Now consider a synthetic two-step decay chain starting with pure parent activity $A_1(0) = 1000\text{ Bq}$ having $\lambda_1 = 0.050\text{ h}^{-1}$ feeding a daughter with $\lambda_2 = 0.250\text{ h}^{-1}$ ($N_2(0) = 0$):
1. **Peak daughter time:** $t_{\text{max}} = \frac{\ln(0.250 / 0.050)}{0.250 - 0.050} = \frac{\ln(5)}{0.200} = 8.047\text{ h}$.
2. **Peak daughter activity:** At $t_{\text{max}}$, $A_2(t_{\text{max}}) = A_1(t_{\text{max}}) = 1000\,e^{-0.050 \times 8.047} = 668.7\text{ Bq}$.
3. **Late-time transient ratio:** For $t \gg 5\text{ h}$, $A_2(t) / A_1(t) \to \frac{0.250}{0.250 - 0.050} = 1.250$.

## 5. Model Assumptions and Scope Boundaries

The non-relativistic threshold formula requires $|Q| \ll m_a c^2$; relativistic kinematics replaces the mass factor with $(m_a + m_X + m_Y + m_b) / (2 m_X)$. Charged entrance channels additionally face Coulomb barrier tunneling suppression well above the energetic threshold. Bateman equations assume constant $\lambda_i$ with negligible re-absorption or neutron transmutation during decay. All numerical examples above are synthetic pedagogical models; nuclear weapons design, enrichment separations, operational licensing, and clinical radioisotope dosing are excluded from this course.
