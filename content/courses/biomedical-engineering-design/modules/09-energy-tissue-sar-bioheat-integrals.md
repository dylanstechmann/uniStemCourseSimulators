# Energy-Tissue Coupling: SAR, Pennes Bioheat Steady-State, and Thermal Damage Integrals

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Electromagnetic Energy Deposition (SAR) and Skin Depth

Inductive wireless telemetry coils, radio-frequency dielectric sensors, and optical-thermal benchtop phantoms couple electromagnetic energy into electrically conductive tissue-simulating media. In a lossy medium of electrical conductivity $\sigma$ ($\text{S/m}$), permittivity $\varepsilon$, magnetic permeability $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, and mass density $\rho$ ($\text{kg/m}^3$), a time-harmonic electric field $\mathbf{E}(t) = \operatorname{Re}\!\left\{\mathbf{E}_0\,e^{j\omega t}\right\}$ drives Ohmic conduction current $\mathbf{J}_c = \sigma\mathbf{E}$. Time-averaging the instantaneous power density $\mathbf{J}_c \cdot \mathbf{E} = \sigma |E_0|^2 \cos^2(\omega t)$ over one cycle gives volumetric heating $q_{\text{EM}} = \frac{1}{2}\sigma |E_0|^2$ ($\text{W/m}^3$). Dividing by density $\rho$ defines the **Specific Absorption Rate (SAR)** in $\text{W/kg}$:

$$\text{SAR} = \frac{\sigma\,|E_0|^2}{2\,\rho} = \frac{\sigma\,E_{\text{rms}}^2}{\rho}.$$

From Maxwell's curl equations in a homogeneous lossy medium, the plane-wave complex propagation constant $\gamma = \alpha + j\beta$ obeys:

$$\gamma^2 = j\omega\mu_0(\sigma + j\omega\varepsilon) = -\omega^2\mu_0\varepsilon + j\omega\mu_0\sigma.$$

In the quasi-conductive regime where conduction current greatly exceeds displacement current ($\sigma \gg \omega\varepsilon$), $\gamma \approx \sqrt{j\omega\mu_0\sigma} = \frac{1 + j}{\sqrt{2}}\sqrt{\omega\mu_0\sigma}$. Because field amplitude decays with depth $x$ as $|E(x)| = |E_0|\,e^{-\alpha x}$, the characteristic **electromagnetic skin depth** $\delta = 1/\alpha$ (depth at which field drops by $1/e$ and SAR drops by $1/e^2 \approx 13.5\%$) is:

$$\delta = \frac{1}{\sqrt{\pi\,f\,\mu_0\,\sigma}}.$$

Higher carrier frequency $f$ or higher ionic conductivity $\sigma$ shrinks $\delta$ as $f^{-1/2}$, concentrating electromagnetic heating close to the outer surface boundary.

## 2. First-Principles Derivation: Pennes Bioheat PDE, Perfusion Decay Length, and Arrhenius $\Omega$

### 2.1 Continuum Control-Volume Balance and the Pennes Bioheat Equation

Consider a differential tissue-phantom control volume $dV$ of density $\rho$, specific heat $c_t$, and isotropic thermal conductivity $k_t$. Conservation of thermal energy equates the rate of internal thermal storage to net Fourier conduction flux ($\nabla \cdot (k_t \nabla T)$), volumetric electromagnetic power deposition ($\rho\,\text{SAR}$), baseline metabolic generation $q_m$ (typically omitted in excess-temperature perturbation models), and convective microvascular blood-perfusion heat exchange:

$$\rho\,c_t\frac{\partial T}{\partial t} = k_t\,\nabla^2 T - \omega_b\,\rho_b\,c_b\,(T - T_a) + \rho\,\text{SAR}.$$

In Pennes' isotropic continuum approximation, arterial blood enters the capillary bed at uniform reference temperature $T_a$ at volumetric perfusion rate $\omega_b$ ($\text{m}^3_{\text{blood}}/(\text{m}^3_{\text{tissue}}\cdot\text{s})$, or $\text{s}^{-1}$), equilibrates completely to local tissue temperature $T$, and exits via venous drainage. Grouping the microvascular cooling capacity into the effective volumetric perfusion product $W_b = \omega_b\,\rho_b\,c_b$ (with SI units $\text{W}/(\text{m}^3\cdot\text{K})$; some texts write $\omega_b c_b$ with mass-based perfusion rate $\omega_b$ in $\text{kg}/(\text{m}^3\cdot\text{s})$, yielding the same units) and defining temperature elevation $\theta = T - T_a$ gives the linear parabolic **Pennes bioheat PDE**:

$$\rho\,c_t\frac{\partial \theta}{\partial t} = k_t\,\nabla^2 \theta - W_b\,\theta + \rho\,\text{SAR}.$$

### 2.2 Steady Perfusion Decay Length ($\lambda_p$), Transient Time Constant ($\tau_p$), and Ceiling $\Delta T_{\text{ss}}$

Three analytical solutions expose the exact competition between thermal conduction, thermal inertia, and microvascular perfusion cooling:

1. **Steady spatially localized boundary decay ($\text{SAR} = 0$, $\partial\theta/\partial t = 0$):** In a semi-infinite 1D tissue phantom ($x \ge 0$) held at boundary elevation $\theta(0) = \theta_0$ with $\theta(\infty) = 0$, the steady Pennes ODE reduces to the modified Helmholtz equation:
   $$k_t\frac{d^2\theta}{dx^2} - W_b\,\theta = 0 \implies \frac{d^2\theta}{dx^2} - \frac{1}{\lambda_p^2}\,\theta = 0, \qquad \lambda_p = \lambda_b = \sqrt{\frac{k_t}{W_b}}.$$
   Solving with the boundedness condition at $x \to \infty$ gives pure exponential attenuation:
   $$\theta(x) = \theta_0\,\exp\!\left(-\frac{x}{\lambda_p}\right).$$
   The **perfusion decay length** $\lambda_p = \sqrt{k_t / W_b}$ (typically $8\text{–}15\text{ mm}$ in synthetic tissue phantoms) sets the spatial reach of any localized heater or probe tip: for heated regions much larger than $\lambda_p$ ($L_{\text{heat}} \gg \lambda_p$), radial conduction is negligible and local perfusion dominates; for needle tips much smaller than $\lambda_p$ ($r_0 \ll \lambda_p$), Fourier conduction carries heat away before perfusion acts.
2. **Uniform-heating transient step response ($\nabla^2\theta = 0$, constant $\text{SAR}$ turned on at $t = 0$):** With $\theta(0) = 0$, the Pennes PDE collapses to a first-order linear ODE:
   $$\tau_p\frac{d\theta}{dt} + \theta = \Delta T_{\text{ss}}, \qquad \tau_p = \frac{\rho\,c_t}{W_b}, \qquad \Delta T_{\text{ss}} = \frac{\rho\,\text{SAR}}{W_b}.$$
   Multiplying by integrating factor $e^{t/\tau_p}$ and integrating from $0$ to $t$ gives the transient heating trajectory:
   $$\Delta T(t) = \Delta T_{\text{ss}}\left(1 - e^{-t/\tau_p}\right).$$
   For short exposures ($t \ll \tau_p$), Taylor expansion $1 - e^{-t/\tau_p} \approx t/\tau_p$ recovers the **adiabatic (zero-perfusion) heating rate** $\Delta T(t) \approx \frac{\text{SAR}}{c_t}\,t$, whereas for long exposures ($t \gg \tau_p$), perfusion asymptotically caps elevation at $\Delta T_{\text{ss}} = \frac{\rho\,\text{SAR}}{W_b}$.

### 2.3 Henriques–Moritz Arrhenius Thermal-Damage Integral $\Omega(t)$

Conceptual thermal-exposure safety margins are modeled via first-order irreversible unimolecular protein denaturation kinetics. Let $C_{\text{nat}}(t)$ represent the concentration of intact native structural macromolecules, which unfold at a temperature-dependent Arrhenius rate constant $k(T) = A\exp\!\left(-\frac{E_a}{R T}\right)$:

$$\frac{d C_{\text{nat}}}{dt} = -k\!\left(T(t)\right)\,C_{\text{nat}} = -A\,\exp\!\left(-\frac{E_a}{R\,T(t)}\right)\,C_{\text{nat}}.$$

Separating variables and integrating from $t = 0$ to $t$ defines the dimensionless **Henriques–Moritz Arrhenius thermal-damage integral** $\Omega(t)$:

$$\Omega(t) = \ln\!\left(\frac{C_{\text{nat}}(0)}{C_{\text{nat}}(t)}\right) = \int_0^t A\,\exp\!\left(-\frac{E_a}{R\,T(\tau)}\right)\,d\tau,$$

where $A$ is the frequency factor ($\text{s}^{-1}$), $E_a$ is the denaturation activation energy ($\text{J/mol}$), $R = 8.31446\text{ J}/(\text{mol}\cdot\text{K})$, and $T(\tau)$ is strictly absolute temperature in **Kelvin**. Inverting the logarithm reveals the surviving native fraction $f_{\text{nat}}(t) = e^{-\Omega(t)}$ and denatured fraction $1 - e^{-\Omega(t)}$ (so $\Omega = 1.0$ corresponds to $1 - e^{-1} = 63.2\%$ conversion). Differentiating $\ln\Omega$ for an isothermal pulse ($\Omega = A\,e^{-E_a/(RT)}\,\Delta t$) demonstrates extraordinary thermal steepness:

$$\frac{d(\ln\Omega)}{dT} = \frac{E_a}{R\,T^2}.$$

With representative macromolecular barriers $E_a \approx 2.80 \times 10^5\text{ J/mol}$ near $T = 318\text{ K}$, $\frac{E_a}{RT^2} \approx 0.333\text{ K}^{-1}$, meaning every $+1.0\text{ K}$ increase accelerates damage accumulation by $e^{0.333} \approx 1.40\times$, and a $+3.0\text{ K}$ miscalibration nearly triples $\Omega$!

## 3. Quantitative Scaling & Regime Comparison Table

| Thermal / EM Coupling Regime | Dimensionless / Scaling Group | Governing Law | Validity Criterion | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| Good-conductor EM skin depth | Loss tangent $\frac{\sigma}{\omega\varepsilon} \gg 1$ | $\delta = (\pi f \mu_0 \sigma)^{-1/2}$ | $\sigma \gg 2\pi f \varepsilon_0 \varepsilon_r$ | High-frequency permittivity alters $\delta$ and surface reflection |
| Conduction-dominated small probe | Heating size $r_0 / \lambda_p \ll 1$ | $k_t \nabla^2\theta \approx -\rho\,\text{SAR}$ | $r_0 \ll \sqrt{k_t / W_b}$ | Perfusion ceiling $\rho\,\text{SAR}/W_b$ overpredicts steady peak $\Delta T$ |
| Perfusion-dominated broad heating | Heating size $L / \lambda_p \gg 1$ | $\Delta T_{\text{ss}} = \frac{\rho\,\text{SAR}}{W_b}$ | $t \gg \tau_p = \frac{\rho c_t}{W_b}$; $L \gg \lambda_p$ | Low-perfusion phantom zones overheat far above mean estimates |
| Adiabatic short-pulse heating | Fourier/perfusion time $t / \tau_p \ll 1$ | $\Delta T(t) \approx \frac{\text{SAR}}{c_t}\,t$ | $t \ll \tau_p$ and $t \ll L^2/\alpha_{\text{th}}$ | Steady-state limits underestimate peak temperature of high-duty pulses |
| Arrhenius thermal denaturation | Sensitivity $\frac{E_a}{RT^2}\Delta T$ | $\Omega = \int A\,e^{-E_a/(R T)}\,dt$ | First-order kinetics; $T$ in Kelvin | Small thermocouple calibration bias ($\pm 2\text{ K}$) causes $2\times$ $\Omega$ error |

## 4. Worked Example: Synthetic Phantom SAR, Pennes Dynamics, and Arrhenius Sensitivity

Evaluate a conceptual tissue-simulating phantom ($\sigma = 0.80\text{ S/m}$, $\rho = 1050\text{ kg/m}^3$, $c_t = 3600\text{ J}/(\text{kg}\cdot\text{K})$, $k_t = 0.50\text{ W}/(\text{m}\cdot\text{K})$, $W_b = 3600\text{ W}/(\text{m}^3\cdot\text{K})$) exposed to peak electric field $E_0 = 100\text{ V/m}$ at carrier frequency $f = 100\text{ MHz}$:

1. **SAR and skin depth:**
   $$\text{SAR} = \frac{0.80 \times 100^2}{2 \times 1050} = 3.810\text{ W/kg}, \qquad \delta = \frac{1}{\sqrt{\pi(1.00 \times 10^8)(4\pi \times 10^{-7})(0.80)}} = 0.05627\text{ m} = 56.27\text{ mm}.$$
2. **Perfusion decay length, time constant, steady-state ceiling, and $500\text{ s}$ transient:**
   $$\lambda_p = \sqrt{\frac{0.50}{3600}} = 11.79\text{ mm}, \qquad \tau_p = \frac{1050 \times 3600}{3600} = 1050\text{ s}, \qquad \Delta T_{\text{ss}} = \frac{1050 \times 3.810}{3600} = 1.111\text{ K}.$$
   Under a uniform step exposure of $t = 500\text{ s}$, temperature reaches $\Delta T(500\text{ s}) = 1.111\left(1 - e^{-500/1050}\right) = 0.421\text{ K}$ ($37.9\%$ of steady state).
3. **Arrhenius sensitivity check:** With synthetic kinetic constants $A = 1.00 \times 10^{40}\text{ s}^{-1}$ and $E_a = 2.80 \times 10^5\text{ J/mol}$ held for $\Delta t = 120\text{ s}$, holding $T = 318.15\text{ K}$ ($45.0^\circ\text{C}$) yields $\Omega = 1.285 \times 10^{-4}$, whereas raising temperature by just $+3.0\text{ K}$ to $321.15\text{ K}$ ($48.0^\circ\text{C}$) jumps $\Omega$ by $2.69\times$ to $3.455 \times 10^{-4}$.

## 5. Model Breakdown & Engineering Confounders

1. **Discrete vessel thermal equilibration (Weinbaum–Jiji limit):** Pennes' isotropic volumetric sink breaks down adjacent to large thermally significant vessels ($> 0.5\text{ mm}$ diameter), which create asymmetric convective cold streaks that pull heat locally rather than uniformly.
2. **Temperature-dependent perfusion and dielectric drift:** Real tissue phantoms and perfused constructs alter electrical conductivity $\sigma(T)$ ($\sim +2\%/\text{K}$) and perfusion $W_b(T)$ with temperature, introducing nonlinear positive or negative thermal feedback.
3. **Displacement-current permittivity regimes:** At gigahertz telemetry frequencies where $\omega\varepsilon \sim \sigma$, the good-conductor skin-depth formula $\delta = (\pi f \mu_0 \sigma)^{-1/2}$ underpredicts penetration; the full complex propagation constant $\alpha = \operatorname{Re}\!\left\{\sqrt{j\omega\mu_0(\sigma + j\omega\varepsilon)}\right\}$ must be used.
4. **Surface boundary convection and probe-tip self-heating:** Finite convective cooling at the air-phantom boundary creates steep surface gradients over thickness $\lambda_p$, while metallic temperature sensors immersed in RF fields can suffer direct induced-current self-heating artifacts.

All equations and numerical benchmarks here are strictly conceptual phantom energy-balance bounds and exclude clinical ablation, hyperthermia therapy protocols, human exposure dosing, or regulatory SAR compliance certification.
