# Reactivity Feedback and Xenon-135 / Samarium-149 Fission-Product Poisoning

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Temperature and Density Reactivity Feedback Coefficients

Because neutron cross sections, material densities, and thermal spectra depend on temperature, changes in core power alter reactivity passively via **reactivity feedback**. Defining a state variable $x$ (such as fuel temperature $T_f$, moderator temperature $T_m$, or coolant void fraction $v$), the differential feedback coefficient is $\alpha_x = \partial \rho / \partial x$. For small coupled excursions from a reference state, total reactivity adds linearly with external control input $\rho_{\text{ext}}$:

$$\rho_{\text{net}} = \rho_{\text{ext}} + \alpha_D\,(T_f - T_{f,0}) + \alpha_m\,(T_m - T_{m,0}) + \alpha_v\,(v - v_0).$$

Two physical mechanisms dominate thermal-reactor passive stability:
1. **Fuel Doppler coefficient ($\alpha_D = \partial\rho/\partial T_f < 0$):** As fuel temperature rises, thermal vibration of heavy resonant absorber nuclei (e.g., ${}^{238}\text{U}$) broadens capture resonances in energy. Because peak resonance cross sections are heavily self-shielded inside fuel pins, lowering the peak and widening the resonance wings increases net resonance capture, lowering $p$ and inserting negative reactivity *promptly* with fuel heating.
2. **Moderator temperature / density coefficient ($\alpha_m = \partial\rho/\partial T_m$):** Thermal expansion lowers moderator number density $N_m$, reducing moderation ($p$ drops, leakage increases—negative feedback) while reducing parasitic moderator capture ($f$ rises—positive feedback). In under-moderated lattices (where $H/U$ or moderator-to-fuel ratio sits below the infinite-lattice optimum), density loss dominates, ensuring $\alpha_m < 0$; over-moderated lattices can exhibit positive $\alpha_m > 0$!

Balancing power defect against temperature coefficients introduces the **power coefficient of reactivity** $\alpha_P = \partial\rho/\partial P = \alpha_D (dT_f/dP) + \alpha_m (dT_m/dP)$ ($\text{pcm/MW}$). Bringing a core from zero-power hot standby to $100\%$ power requires overcoming the negative power defect $\Delta\rho_{\text{power}} = \int_0^{P_{\text{rated}}} \alpha_P\,dP$.

## 2. Xenon-135 Fission-Product Poisoning Dynamics

Among fission fragments, ${}^{135}\text{Xe}$ ($t_{1/2} = 9.14\text{ h}$, $\lambda_X = 2.106 \times 10^{-5}\text{ s}^{-1}$) dominates thermal-reactor reactivity transients because of its enormous thermal absorption cross section ($\sigma_{a,X} \approx 2.6 \times 10^6\text{ b}$). Only a small fraction comes directly from fission (yield $\gamma_X \approx 0.002\text{–}0.003$); over $95\%$ is produced indirectly via beta decay of its precursor ${}^{135}\text{I}$ ($t_{1/2} = 6.57\text{ h}$, $\lambda_I = 2.930 \times 10^{-5}\text{ s}^{-1}$, cumulative fission yield $\gamma_I \approx 0.064$).

In a uniform thermal flux $\phi(t)$ with macroscopic fission cross section $\Sigma_f$, the coupled iodine–xenon ODEs are:

$$\frac{dI}{dt} = \gamma_I\,\Sigma_f\,\phi(t) - \lambda_I\,I(t),$$
$$\frac{dX}{dt} = \gamma_X\,\Sigma_f\,\phi(t) + \lambda_I\,I(t) - \lambda_X\,X(t) - \sigma_{a,X}\,\phi(t)\,X(t).$$

At steady-state constant flux $\phi_0$, setting derivatives to zero gives equilibrium concentrations:

$$I_\infty = \frac{\gamma_I\,\Sigma_f\,\phi_0}{\lambda_I}, \qquad X_\infty = \frac{(\gamma_I + \gamma_X)\,\Sigma_f\,\phi_0}{\lambda_X + \sigma_{a,X}\,\phi_0}.$$

Two distinct flux regimes emerge:
- **Low-flux limit ($\sigma_{a,X}\phi_0 \ll \lambda_X$):** $X_\infty$ grows linearly with $\phi_0$.
- **High-flux saturation limit ($\sigma_{a,X}\phi_0 \gg \lambda_X$):** Burnout dominates natural decay, so $X_\infty$ saturates at $X_{\text{sat}} = (\gamma_I + \gamma_X)\Sigma_f / \sigma_{a,X}$, independent of $\phi_0$.

The negative reactivity worth of xenon at concentration $X$ in a thermal core with reproduction $\eta$ and thermal utilization $f$ (or simplified one-group $\rho_X \approx -\frac{\sigma_{a,X} X}{\nu \Sigma_f / p \varepsilon} \approx -\frac{\sigma_{a,X} X}{\Sigma_a / f} = -\frac{\Sigma_{a,X}}{\nu \Sigma_f}$ depending on normalization; specifically, $\Delta(1/f) = \Sigma_{a,X}/\Sigma_{a,\text{fuel}}$ yields $\rho_X \approx -\frac{\sigma_{a,X} X}{\nu \Sigma_f}$ in standard thermal balance):

$$\rho_X \approx -\frac{\sigma_{a,X}\,X}{\nu\,\Sigma_f}\quad \text{or equivalently} \quad -\frac{f\,\sigma_{a,X}\,X}{\Sigma_{a,\text{fuel}}}.$$

Upon rapid shutdown ($\phi \to 0$ from high steady flux $\phi_0$), neutron burnout $\sigma_{a,X}\phi X$ ceases instantaneously while ${}^{135}\text{I}$ continues decaying into ${}^{135}\text{Xe}$ at rate $\lambda_I I_\infty$. Because $\lambda_I > \lambda_X$ initially when $\lambda_I I_\infty > \lambda_X X_\infty$, xenon concentration surges to a **post-shutdown xenon peak** ($8\text{–}11\text{ h}$ after shutdown) before eventually decaying with $9.14\text{ h}$ half-life. Integrating the zero-flux linear ODE gives:

$$X(t) = X_\infty e^{-\lambda_X t} + \frac{\lambda_I I_\infty}{\lambda_I - \lambda_X}\left(e^{-\lambda_X t} - e^{-\lambda_I t}\right),$$

whose peak occurs at $t_{\text{peak}} = \frac{1}{\lambda_I - \lambda_X}\ln\!\left(\frac{\lambda_I}{\lambda_X}\left[1 - \frac{(\lambda_I - \lambda_X)X_\infty}{\lambda_I I_\infty}\right]\right)$.

## 3. Samarium-149 Poisoning

Unlike ${}^{135}\text{Xe}$, ${}^{149}\text{Sm}$ ($\sigma_{a,Sm} \approx 4.1 \times 10^4\text{ b}$) is **stable** ($\lambda_{Sm} = 0$) and forms via decay of ${}^{149}\text{Pm}$ ($t_{1/2} = 53.1\text{ h}$, $\lambda_P = 3.626 \times 10^{-6}\text{ s}^{-1}$, yield $\gamma_P \approx 0.0108$). At steady flux $\phi_0$, samarium equilibrium is *completely independent of flux* (provided $\phi_0 > 0$):

$$P_\infty = \frac{\gamma_P\,\Sigma_f\,\phi_0}{\lambda_P}, \qquad S_\infty = \frac{\gamma_P\,\Sigma_f}{\sigma_{a,Sm}} \implies \rho_{Sm,\infty} \approx -\frac{\gamma_P}{\nu} \approx -440\text{ pcm}.$$

Upon shutdown ($\phi \to 0$), ${}^{149}\text{Pm}$ decays without burnout into stable ${}^{149}\text{Sm}$, rising asymptotically to $S(\infty) = S_\infty + P_\infty = \frac{\gamma_P \Sigma_f}{\sigma_{a,Sm}} + \frac{\gamma_P \Sigma_f \phi_0}{\lambda_P}$, which persists indefinitely until neutrons return!

## 4. Worked Example: Synthetic Feedback Defect and Equilibrium Xenon Worth

Consider a synthetic thermal core with $\alpha_D = -2.40\text{ pcm/K}$, $\alpha_m = -18.0\text{ pcm/K}$, $\nu = 2.43$, $\Sigma_f = 0.0800\text{ cm}^{-1}$, $\gamma_I = 0.0640$, $\gamma_X = 0.00250$, $\lambda_I = 2.93 \times 10^{-5}\text{ s}^{-1}$, $\lambda_X = 2.11 \times 10^{-5}\text{ s}^{-1}$, and $\sigma_{a,X} = 2.60 \times 10^{-18}\text{ cm}^2$ ($2.60 \times 10^6\text{ b}$):

1. **Temperature feedback from hot zero power ($T_{f,0} = T_{m,0} = 560\text{ K}$) to full power ($T_f = 960\text{ K}$, $T_m = 580\text{ K}$):**
   $$\Delta\rho_{\text{temp}} = (-2.40)(960 - 560) + (-18.0)(580 - 560) = -960 - 360 = -1320\text{ pcm}.$$
2. **Equilibrium ${}^{135}\text{Xe}$ at steady thermal flux $\phi_0 = 3.00 \times 10^{13}\text{ cm}^{-2}\cdot\text{s}^{-1}$:**
   - Burnout rate: $\sigma_{a,X}\phi_0 = (2.60 \times 10^{-18})(3.00 \times 10^{13}) = 7.80 \times 10^{-5}\text{ s}^{-1}$.
   - Equilibrium concentration:
     $$X_\infty = \frac{(0.0640 + 0.00250)(0.0800)(3.00 \times 10^{13})}{2.11 \times 10^{-5} + 7.80 \times 10^{-5}} = \frac{1.596 \times 10^{11}}{9.91 \times 10^{-5}} = 1.610 \times 10^{15}\text{ cm}^{-3}.$$
   - Steady xenon reactivity worth:
     $$\rho_{X,\infty} \approx -\frac{\sigma_{a,X} X_\infty}{\nu\,\Sigma_f} = -\frac{(2.60 \times 10^{-18})(1.610 \times 10^{15})}{2.43 \times 0.0800} = -0.02154 = -2154\text{ pcm}.$$
3. **Equilibrium ${}^{135}\text{I}$ concentration:**
   $$I_\infty = \frac{0.0640 \times 0.0800 \times 3.00 \times 10^{13}}{2.93 \times 10^{-5}} = 5.242 \times 10^{15}\text{ cm}^{-3}.$$
   Because $\lambda_I I_\infty = 1.536 \times 10^{11}\text{ cm}^{-3}\cdot\text{s}^{-1} > \lambda_X X_\infty = 3.398 \times 10^{10}\text{ cm}^{-3}\cdot\text{s}^{-1}$, shutting down $\phi \to 0$ drives a strong post-shutdown xenon peak.

## 5. Model Assumptions and Scope Boundaries

Point xenon/samarium models treat flux as spatially uniform and constant-spectrum, ignoring spatial xenon oscillations in large cores and epithermal resonance absorption. Linear feedback coefficients hold over bounded temperature perturbations. All cross sections and yields are synthetic teaching values; operational xenon-override procedures, control-rod schedules, and safety-limit licensing remain out of scope.
