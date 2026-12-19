# Parenchymal Organ-Module Models II: Excitable Cardiac & Neural Tissue Constructs

**Course:** Regenerative Medicine (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Excitable Tissue Function: Syncytial Conduction & Force Generation

For cardiac and neural constructs, cell survival alone is insufficient—electrical propagation and electromechanical coupling determine whether an engineered construct operates as a functional syncytium or an arrhythmogenic collection of isolated islands. Quantitatively, we analyze (i) the **linear core-conductor cable equation** governing electrotonic length $\lambda_e$ and time constant $\tau_m$, (ii) **active conduction velocity scaling** $v \propto \sqrt{d / (R_i C_m)}$ and re-entry wavelengths, (iii) **passive scaffold stiffness clamping** of active cardiac twitch strain, and (iv) **myelinated saltatory diameter scaling** in neural tracts.

## First-Principles Derivation

### A. Linear Core-Conductor Cable Equation ($\lambda_e$ and $\tau_m$)

Model a cylindrical unmyelinated axon or 1D coupled cardiac strand of diameter $d = 2a$ suspended in a large, low-resistance extracellular bath (extracellular resistance per unit length $r_e \ll r_i$, so extracellular potential is grounded at $0$). Define three distributed electrical properties per unit axial length from specific intracellular resistivity $R_i$ ($\Omega\cdot\text{cm}$, combining cytoplasm and gap-junction resistance), specific membrane resistance $R_m$ ($\Omega\cdot\text{cm}^2$), and specific membrane capacitance $C_m$ ($\text{F/cm}^2$):

$$r_i = \frac{R_i}{\pi a^2} = \frac{4 R_i}{\pi d^2} \quad (\Omega/\text{cm}), \qquad r_m = \frac{R_m}{2\pi a} = \frac{R_m}{\pi d} \quad (\Omega\cdot\text{cm}), \qquad c_m = 2\pi a C_m = \pi d C_m \quad (\text{F/cm}).$$

Let $V(x, t) = V_m(x, t) - V_{\text{rest}}$ denote transmembrane voltage deflection from rest. By Ohm's law, axial intracellular current $I_i(x, t)$ driven by longitudinal voltage gradient is:

$$I_i(x, t) = -\frac{1}{r_i} \frac{\partial V}{\partial x}.$$

By Kirchhoff's current law over an infinitesimal fiber element $[x, x + dx]$, any axial decrease in longitudinal current must exit across the membrane as resistive leak current plus capacitive charging current ($i_m$, current per unit length):

$$-\frac{\partial I_i}{\partial x} = i_m = \frac{V}{r_m} + c_m \frac{\partial V}{\partial t}.$$

Substituting $I_i = -(1 / r_i) \partial V / \partial x$ yields the **linear core-conductor cable equation**:

$$\frac{1}{r_i} \frac{\partial^2 V}{\partial x^2} = \frac{V}{r_m} + c_m \frac{\partial V}{\partial t}.$$

Multiplying through by $r_m$ isolates the two fundamental passive cable constants:

$$\lambda_e^2 \frac{\partial^2 V}{\partial x^2} = V + \tau_m \frac{\partial V}{\partial t},$$

where the **electrotonic space constant** $\lambda_e$ (also written $\lambda_m$) and **membrane time constant** $\tau_m$ are:

$$\lambda_e = \sqrt{\frac{r_m}{r_i}} = \sqrt{\frac{a R_m}{2 R_i}} = \sqrt{\frac{d R_m}{4 R_i}}, \qquad \tau_m = r_m c_m = R_m C_m.$$

At steady state ($\partial V / \partial t = 0$) along an infinite cable depolarized to $V(0) = V_0$, solving $\lambda_e^2 d^2 V / dx^2 = V$ yields exponential electrotonic decay $V(x) = V_0 e^{-|x| / \lambda_e}$. Notice a key geometric invariant: $\tau_m = R_m C_m$ is completely independent of fiber diameter $d$, whereas $\lambda_e \propto \sqrt{d}$ expands slowly with diameter.

### B. Traveling Action Potential and Conduction-Velocity Scaling ($v \propto \sqrt{d / (R_i C_m)}$)

To derive active action-potential propagation speed $v$, replace the passive resistive leak $V / r_m$ with nonlinear voltage-gated ionic current per unit length $i_{\text{ion}} = \pi d\, J_{\text{ion}}(V)$ (dominated during depolarization upstroke by fast inward sodium current) and seek a constant-velocity traveling-wave solution $V(x, t) = V(\xi)$ in moving coordinate $\xi = x - v t$. By the chain rule, $\frac{\partial}{\partial x} = \frac{d}{d\xi}$ and $\frac{\partial}{\partial t} = -v \frac{d}{d\xi}$, converting the cable PDE into a second-order ODE:

$$\frac{1}{r_i} \frac{d^2 V}{d\xi^2} + v c_m \frac{dV}{d\xi} = i_{\text{ion}}(V).$$

Dividing through by membrane perimeter $\pi d$ (recalling $r_i \pi d = 4 R_i / d$ and $c_m / (\pi d) = C_m$):

$$\frac{d}{4 R_i} \frac{d^2 V}{d\xi^2} + v C_m \frac{dV}{d\xi} = J_{\text{ion}}(V).$$

Now nondimensionalize the traveling coordinate via $\tilde{\xi} = \xi / (v \tau_{\text{act}})$, where $\tau_{\text{act}} \propto C_m / g_{\text{Na}}$ is the intrinsic membrane depolarization foot time determined solely by channel biophysics:

$$\left(\frac{d}{4 R_i C_m v^2 \tau_{\text{act}}}\right) \frac{d^2 V}{d\tilde{\xi}^2} + \frac{dV}{d\tilde{\xi}} = \frac{\tau_{\text{act}}}{C_m} J_{\text{ion}}(V).$$

Because the right-hand side and asymptotic boundary conditions ($V(\pm \infty) = 0$) depend solely on membrane ion-channel kinetics and not on fiber geometry, a unique traveling wave exists only when the dimensionless front coefficient equals a fixed eigenvalue $K_c$ (setting $K_c = 1$ in the canonical definition of $\tau_{\text{act}}$):

$$\frac{d}{4 R_i C_m v^2 \tau_{\text{act}}} = K_c \implies v = \sqrt{\frac{d}{4 K_c R_i C_m \tau_{\text{act}}}} \propto \sqrt{\frac{d}{R_i C_m}}.$$

This derivation explains two critical bioengineering scaling laws simultaneously:
1. **Syncytial cardiac maturation gap:** Effective axial resistivity combines cytoplasmic and Connexin-43 gap-junction resistance ($R_i = R_{\text{cyto}} + R_{\text{gj}} / \ell_{\text{cell}}$). Immature stem-cell cardiomyocytes have small diameter $d$ and sparse Connexin-43 plaques ($4\text{–}10\times$ higher $R_i$), slashing $v$ and shrinking **re-entry wavelength** $\lambda_{\text{reentry}} = v \cdot ERP$ so spiral-wave arrhythmias fit inside small patches.
2. **Myelinated saltatory shift:** Wrapping an axon with $N_L$ compact myelin lamellae scales internodal resistance as $N_L R_m$ and capacitance as $C_m / N_L$—leaving $\tau_m$ invariant while expanding $\lambda_e \propto \sqrt{N_L}$ and transitioning velocity from sublinear $v_{\text{unmyel}} \propto \sqrt{d}$ to **linear outer-diameter scaling** $v_{\text{myel}} \propto D_{\text{fiber}}$ near optimal $g$-ratio $d_{\text{axon}} / D_{\text{fiber}} \approx 0.60\text{–}0.75$.

## 3. Cardiac Active Twitch Stress and Scaffold Stiffness Clamping

In a myocardial construct co-cultured on a parallel elastic scaffold (area fraction $\phi_s$, modulus $E_{\text{scaf}}$; myocyte fraction $\phi_m = 1 - \phi_s$, passive stiffness $E_{\text{myo}}$), active myocyte stress $\sigma_{\text{act}}$ oriented with alignment order parameter $S_{\text{align}} \in [0, 1]$ generates linear-elastic twitch shortening strain:

$$\varepsilon_{\text{short}} = \frac{\phi_m \sigma_{\text{act}} S_{\text{align}}}{\phi_m E_{\text{myo}} + \phi_s E_{\text{scaf}}}.$$

An unremodeled rigid polymer frame ($E_{\text{scaf}} \gg E_{\text{myo}}$) clamps shortening strain and collapses mechanical stroke work ($W \propto \sigma_{\text{act}} \varepsilon_{\text{short}}$) even when sarcomeres are aligned.

## Quantitative Scaling & Regime Comparison

| Excitable Tissue Regime | Governing Equation / Parameter | Dimensional Scaling | Physiological / Construct Consequence | Primary Failure Mode |
| --- | --- | --- | --- | --- |
| Passive electrotonic cable | $\lambda_e = \sqrt{r_m / r_i}$, $\tau_m = r_m c_m$ | $\lambda_e \propto \sqrt{d}$, $\tau_m \propto d^0$ | Exponential voltage decay $V_0 e^{-x/\lambda_e}$ | Short $\lambda_e$ prevents current from triggering distant nodes |
| Immature cardiac syncytium | $v \propto \sqrt{d / (R_i C_m)}$, $\lambda_{\text{reentry}} = v \cdot ERP$ | $4\times$ higher $R_i \implies 2\times$ slower $v$ | Halved re-entry wavelength; conduction block | Self-sustaining spiral re-entry inside centimeter patches |
| Unmyelinated neural tract | $v_{\text{unmyel}} \propto \sqrt{a / (R_a C_m)}$ | Square-root diameter scaling | Slow propagation unless giant axon diameter | Prohibitive volume cost for long fast nerve conduits |
| Myelinated saltatory tract | $N_L$ wraps ($R_m \to N_L R_m$, $C_m \to C_m/N_L$) | $v_{\text{myel}} \propto D_{\text{fiber}}$ at $g \approx 0.6\text{–}0.75$ | High speed in micrometer-scale fibers | Demyelination or wrong $g$-ratio causes nodal failure |
| Stiff-scaffold cardiac clamping | $\varepsilon_{\text{short}} = \frac{\phi_m \sigma_{\text{act}} S_{\text{align}}}{\phi_m E_{\text{myo}} + \phi_s E_{\text{scaf}}}$ | Inversely sensitive to $\phi_s E_{\text{scaf}}$ | Rigid scaffold locks isometric contraction | Suppressed twitch work and impaired mechano-maturation |

## 5. Worked Example: Syncytial Wavelength, Stiffness Clamping, and Axon Space Constant

1. **Conduction and re-entry wavelength:** A mature synthetic cardiac fiber has $v_{c,0} = 40.0\text{ cm/s}$ and $ERP = 0.200\text{ s}$ ($\lambda_{\text{reentry},0} = 8.00\text{ cm}$). Raising axial resistivity $R_i$ by $4.00\times$ slows conduction to $v_c = 40.0 / \sqrt{4.00} = 20.0\text{ cm/s}$ and halves $\lambda_{\text{reentry}}$ to $4.00\text{ cm}$.
2. **Twitch shortening strain:** With $\phi_m = 0.80$, $E_{\text{myo}} = 15.0\text{ kPa}$, $\sigma_{\text{act}} = 24.0\text{ kPa}$, and $S_{\text{align}} = 0.75$, a soft matrix ($\phi_s = 0.20$, $E_{\text{scaf}} = 20.0\text{ kPa}$) yields $\varepsilon_{\text{short}} = 14.40 / (12.00 + 4.00) = 0.900$ (normalized linear scale), whereas a rigid $500\text{ kPa}$ scaffold raises the denominator to $112.0\text{ kPa}$, clamping shortening $7$-fold to $0.1286$.
3. **Unmyelinated axon space constant:** For $a = 2.00\ \mu\text{m}$ ($2.00 \times 10^{-4}\text{ cm}$), $R_m = 2000\ \Omega\cdot\text{cm}^2$, and $R_a = 100\ \Omega\cdot\text{cm}$:
   $$\lambda_e = \sqrt{\frac{2.00 \times 10^{-4} \times 2000}{2 \times 100}} = \sqrt{0.0020} = 0.04472\text{ cm} = 447.2\ \mu\text{m}.$$

## Model Breakdown & Experimental Confounders

1. **Discrete discontinuous conduction and source–sink mismatch:** Continuous 1D cable theory homogenizes gap junctions into smooth $R_i$. When Connexin-43 conductance drops sharply or a narrow excitable strand expands into a wide 2D tissue sheet, discrete intercellular delays and geometric current dilution cause abrupt conduction failure (safety factor $< 1$) even though continuum $v \propto R_i^{-1/2}$ predicts slow propagation.
2. **Extracellular bidomain resistance ($r_e$ not negligible):** In densely packed constructs or low-conductivity scaffolds, extracellular resistance $r_e$ becomes comparable to $r_i$; replacing $r_i$ by $r_i + r_e$ shrinks both $\lambda_e$ and $v$, while uneven extracellular anisotropy alters wavefront curvature.
3. **Optical mapping motion artifacts and blebbistatin confounding:** Measuring cardiac conduction velocity with voltage-sensitive dyes requires mechanical uncouplers to suppress motion blur, yet uncouplers alter cellular ATP demand and action-potential duration ($ERP$), biasing estimated $\lambda_{\text{reentry}}$.
4. **Nonlinear Hill force–velocity and Frank–Starling preload:** Linear elastic clamping ignores sarcomere length–tension curves and active shortening velocity limits, while spontaneous pacing rates alter calcium handling (force–frequency relation).
5. **Non-clinical scope boundary:** These cable and electromechanical models are synthetic instructional derivations; no clinical cardiac pacing, arrhythmia therapy, or surgical nerve-repair protocol is implied.
