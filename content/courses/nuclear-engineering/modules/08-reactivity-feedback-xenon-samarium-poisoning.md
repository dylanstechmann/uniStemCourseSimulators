# Reactivity Feedback and Xenon-135 / Samarium-149 Fission-Product Poisoning

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Temperature and Density Reactivity Feedback Coefficients

Because neutron cross sections, coolant density, and thermal spectra vary with temperature, changes in core power passively alter $k_{\text{eff}}$ via **reactivity feedback**. Defining a thermal-hydraulic state variable $x$ (fuel temperature $T_f$, moderator temperature $T_m$, or coolant void fraction $v$), the differential reactivity coefficient is $\alpha_x = \partial\rho / \partial x$. For small coupled perturbations around a reference operating point, net reactivity adds linearly with external reactivity $\rho_{\text{ext}}$:

$$\rho_{\text{net}} = \rho_{\text{ext}} + \alpha_D\,(T_f - T_{f,0}) + \alpha_m\,(T_m - T_{m,0}) + \alpha_v\,(v - v_0).$$

Combining thermal state slopes yields the **power coefficient of reactivity** $\alpha_P = \partial\rho/\partial P = \alpha_D (dT_f/dP) + \alpha_m (dT_m/dP)$ ($\text{pcm/MW}$), whose integral from zero power to rated power gives the negative **power defect** $\Delta\rho_{\text{power}} = \int_0^{P_{\text{rated}}} \alpha_P\,dP$.

## 2. First-Principles Derivations

### 2.1 Six-Factor Decomposition of Doppler and Moderator Temperature Coefficients

Since $\rho = 1 - 1/k_{\text{eff}}$, differentiating with respect to temperature $T$ gives $\alpha_T = \frac{\partial\rho}{\partial T} = \frac{1}{k_{\text{eff}}^2}\frac{\partial k_{\text{eff}}}{\partial T} \approx \frac{1}{k_{\text{eff}}}\frac{\partial k_{\text{eff}}}{\partial T} = \frac{\partial (\ln k_{\text{eff}})}{\partial T}$ near criticality ($k_{\text{eff}} \approx 1$). Applying logarithmic differentiation to the six-factor formula $k_{\text{eff}} = \eta\,f\,p\,\varepsilon\,P_{\text{NL}}$ cleanly isolates each physical feedback channel:

$$\alpha_T = \frac{1}{\eta}\frac{\partial \eta}{\partial T} + \frac{1}{f}\frac{\partial f}{\partial T} + \frac{1}{p}\frac{\partial p}{\partial T} + \frac{1}{\varepsilon}\frac{\partial \varepsilon}{\partial T} + \frac{1}{P_{\text{NL}}}\frac{\partial P_{\text{NL}}}{\partial T}.$$

1. **Prompt Fuel Doppler Coefficient ($\alpha_D = \partial\rho/\partial T_f < 0$):** Raising fuel temperature $T_f$ broadens heavy-nuclide capture resonances ($\Delta \propto \sqrt{T_f}$ from Module 2), increasing the effective self-shielded resonance integral $I_{\text{eff}}(T_f) = I_0\left(1 + \beta_D\left(\sqrt{T_f} - \sqrt{T_0}\right)\right)$. Because $p = \exp\!\left(-\frac{N_{\text{fuel}} I_{\text{eff}}}{\bar{\xi}\Sigma_s}\right)$, taking $\frac{\partial \ln p}{\partial T_f}$ yields:
   $$\alpha_D \approx \frac{1}{p}\frac{\partial p}{\partial T_f} = \frac{\ln(p)\,\beta_D}{2\sqrt{T_f}} < 0 \qquad (\text{since } p < 1 \implies \ln p < 0).$$
   Because $\alpha_D$ acts directly inside the fuel pellet without waiting for heat conduction into the coolant, it provides the primary **prompt negative stabilizing mechanism** ($|\alpha_D| \propto T_f^{-1/2}$).
2. **Moderator Temperature / Density Coefficient ($\alpha_m = \partial\rho/\partial T_m$):** Thermal expansion lowers moderator number density $N_m$ ($\frac{1}{N_m}\frac{\partial N_m}{\partial T_m} = -\beta_{\text{exp}} < 0$). Reducing $N_m$ creates two opposing effects:
   - Fewer moderator nuclei reduce slowing-down power $\bar{\xi}\Sigma_s$ (lowering $p$) and lengthen migration area $M^2 \propto N_m^{-2}$ (lowering $P_{\text{NL}}$)—both **negative** reactivity contributions.
   - Fewer moderator nuclei reduce parasitic moderator absorption (raising $f = \Sigma_{a,\text{fuel}} / (\Sigma_{a,\text{fuel}} + \Sigma_{a,\text{mod}})$)—a **positive** reactivity contribution!
   In an **under-moderated** lattice (moderator-to-fuel ratio below the $k_\infty$ maximum), loss of $p$ and $P_{\text{NL}}$ outweighs the rise in $f$, guaranteeing $\alpha_m < 0$. In an **over-moderated** lattice (or high dissolved boron concentrations where reducing coolant density removes boron absorber), the rise in $f$ can flip $\alpha_m > 0$.

### 2.2 Coupled ${}^{135}\text{I}$–${}^{135}\text{Xe}$ ODEs, Saturation Worth, and Post-Shutdown Peak $t_{\text{peak}}$

Among fission products, ${}^{135}\text{Xe}$ ($t_{1/2} = 9.14\text{ h}$, $\lambda_X = 2.11 \times 10^{-5}\text{ s}^{-1}$) has an extraordinary thermal capture cross section ($\sigma_{a,X} \approx 2.60 \times 10^6\text{ b} = 2.60 \times 10^{-18}\text{ cm}^2$). Only a small fraction forms directly from fission ($\gamma_X \approx 0.0025$); over $95\%$ arrives via $\beta^-$ decay of ${}^{135}\text{I}$ ($t_{1/2} = 6.57\text{ h}$, $\lambda_I = 2.93 \times 10^{-5}\text{ s}^{-1}$, yield $\gamma_I \approx 0.0640$). In a uniform thermal flux $\phi(t)$ with macroscopic fission cross section $\Sigma_f$, the coupled point ODEs are:

$$\frac{dI}{dt} = \gamma_I\,\Sigma_f\,\phi(t) - \lambda_I\,I(t),$$
$$\frac{dX}{dt} = \gamma_X\,\Sigma_f\,\phi(t) + \lambda_I\,I(t) - \lambda_X\,X(t) - \sigma_{a,X}\,\phi(t)\,X(t).$$

Setting time derivatives to zero at constant steady flux $\phi_0$ gives equilibrium concentrations:

$$I_\infty = \frac{\gamma_I\,\Sigma_f\,\phi_0}{\lambda_I}, \qquad X_\infty = \frac{(\gamma_I + \gamma_X)\,\Sigma_f\,\phi_0}{\lambda_X + \sigma_{a,X}\,\phi_0}.$$

Adding xenon macroscopic absorption $\Sigma_{a,X} = \sigma_{a,X} X$ alters thermal utilization $f$ via $\frac{\Delta f}{f} \approx -\frac{\Sigma_{a,X}}{\Sigma_{a,\text{tot}}} = -\frac{f\,\Sigma_{a,X}}{\Sigma_{a,\text{fuel}}}$; substituting $\eta = \nu\Sigma_f / \Sigma_{a,\text{fuel}}$ and $k_\infty = \eta f p \varepsilon \approx 1$ gives the standard xenon reactivity worth:

$$\rho_X \approx -\frac{\sigma_{a,X}\,X}{\nu\,\Sigma_f}, \qquad \rho_{X,\infty}(\phi_0) = -\frac{(\gamma_I + \gamma_X)\,\sigma_{a,X}\,\phi_0}{\nu\left(\lambda_X + \sigma_{a,X}\,\phi_0\right)}.$$

Notice the two flux asymptotes controlled by the dimensionless burnout ratio $\mathcal{B}_X = \sigma_{a,X}\phi_0 / \lambda_X$ (with characteristic crossover flux $\phi^* = \lambda_X / \sigma_{a,X} \approx 8.1 \times 10^{12}\text{ cm}^{-2}\cdot\text{s}^{-1}$):
- **Low flux ($\mathcal{B}_X \ll 1$):** $X_\infty$ and $|\rho_{X,\infty}|$ scale linearly with $\phi_0$.
- **High flux ($\mathcal{B}_X \gg 1$):** Burnout dominates decay, saturating $X_\infty \to (\gamma_I + \gamma_X)\Sigma_f / \sigma_{a,X}$ and $|\rho_{X,\infty}| \to (\gamma_I + \gamma_X)/\nu \approx 2737\text{ pcm}$, independent of $\phi_0$!

Now consider rapid shutdown ($\phi \to 0$ at $t = 0$) from equilibrium $(I_\infty, X_\infty)$. Neutron burnout vanishes immediately while iodine continues decaying into xenon ($I(t) = I_\infty e^{-\lambda_I t}$):

$$\frac{dX}{dt} + \lambda_X X = \lambda_I I_\infty\,e^{-\lambda_I t}.$$

Multiplying by integrating factor $e^{\lambda_X t}$ and integrating from $0$ to $t$ yields the exact zero-flux transient:

$$X(t) = X_\infty\,e^{-\lambda_X t} + \frac{\lambda_I I_\infty}{\lambda_I - \lambda_X}\left(e^{-\lambda_X t} - e^{-\lambda_I t}\right) = \left(X_\infty + \frac{\lambda_I I_\infty}{\lambda_I - \lambda_X}\right)e^{-\lambda_X t} - \frac{\lambda_I I_\infty}{\lambda_I - \lambda_X}\,e^{-\lambda_I t}.$$

Notice $X'(0) = \lambda_I I_\infty - \lambda_X X_\infty$; thus xenon rises after shutdown if and only if $\lambda_I I_\infty > \lambda_X X_\infty$, which defines a critical pre-shutdown flux threshold $\phi_{\text{crit}} = \frac{\gamma_X}{\gamma_I}\frac{\lambda_X}{\sigma_{a,X}} \approx 3.2 \times 10^{11}\text{ cm}^{-2}\cdot\text{s}^{-1}$. Setting $dX/dt = 0$ gives:

$$\lambda_X\left(X_\infty + \frac{\lambda_I I_\infty}{\lambda_I - \lambda_X}\right)e^{-\lambda_X t_{\text{peak}}} = \frac{\lambda_I^2 I_\infty}{\lambda_I - \lambda_X}\,e^{-\lambda_I t_{\text{peak}}}.$$

Solving for $e^{(\lambda_I - \lambda_X)t_{\text{peak}}}$ and taking logarithms proves the exact **post-shutdown xenon peak time**:

$$t_{\text{peak}} = \frac{1}{\lambda_I - \lambda_X}\ln\!\left(\frac{\lambda_I / \lambda_X}{1 + \dfrac{(\lambda_I - \lambda_X)X_\infty}{\lambda_I I_\infty}}\right).$$

Check both limiting bounds: (1) as $\phi_0 \to \infty$, $X_\infty / (\lambda_I I_\infty) \to 0$ and $t_{\text{peak}} \to \frac{\ln(\lambda_I / \lambda_X)}{\lambda_I - \lambda_X} \approx 11.12\text{ h}$; (2) at $\phi_0 = \phi_{\text{crit}}$ where $\lambda_I I_\infty = \lambda_X X_\infty$, the denominator equals $1 + (\lambda_I/\lambda_X - 1) = \lambda_I/\lambda_X$, giving $\ln(1) = 0$ and $t_{\text{peak}} = 0$ exactly!

### 2.3 Samarium-149 Permanent Shutdown Worth

Unlike ${}^{135}\text{Xe}$, ${}^{149}\text{Sm}$ ($\sigma_{a,Sm} \approx 4.1 \times 10^4\text{ b}$) is **stable** ($\lambda_{Sm} = 0$) and forms via $\beta^-$ decay of ${}^{149}\text{Pm}$ ($t_{1/2} = 53.1\text{ h}$, $\lambda_P = 3.63 \times 10^{-6}\text{ s}^{-1}$, yield $\gamma_P \approx 0.0108$). Its coupled balance reads:

$$\frac{dP}{dt} = \gamma_P\,\Sigma_f\,\phi - \lambda_P P, \qquad \frac{dS}{dt} = \lambda_P P - \sigma_{a,Sm}\,\phi\,S.$$

At steady non-zero flux $\phi_0 > 0$, $\phi_0$ cancels identically from $S_\infty$:

$$P_\infty = \frac{\gamma_P\,\Sigma_f\,\phi_0}{\lambda_P}, \qquad S_\infty = \frac{\gamma_P\,\Sigma_f}{\sigma_{a,Sm}} \quad \Longrightarrow \quad \rho_{Sm,\infty} \approx -\frac{\sigma_{a,Sm} S_\infty}{\nu\Sigma_f} = -\frac{\gamma_P}{\nu} \approx -444\text{ pcm}.$$

After shutdown ($\phi \to 0$), $S(t) = S_\infty + P_\infty\left(1 - e^{-\lambda_P t}\right)$ climbs monotonically toward a **permanent** asymptotic samarium worth that persists indefinitely until flux resumes:

$$\rho_{Sm}(\infty) = -\frac{\gamma_P}{\nu}\left(1 + \frac{\sigma_{a,Sm}\,\phi_0}{\lambda_P}\right).$$

## 3. Quantitative Scaling & Regime Comparison

| Feedback / Poison Regime | Governing Dimensionless Group | Magnitude & Timescale | Behavior After Shutdown / Perturbation |
| --- | --- | --- | --- |
| Prompt Doppler ($\alpha_D$) | $\Delta / \Gamma \propto \sqrt{T_f}$ | $-1.5$ to $-4\text{ pcm/K}$; $\tau \sim \text{ms}$ | Always negative in resonance-bearing fuel; scales as $T_f^{-1/2}$ |
| Under-moderated $\alpha_m$ | $V_m/V_f < (V_m/V_f)_{\text{opt}}$ | $-5$ to $-40\text{ pcm/K}$; $\tau \sim 1\text{–}10\text{ s}$ | Negative stabilizing feedback; density drop cuts $p$ and $P_{\text{NL}}$ |
| Over-moderated $\alpha_m$ | $V_m/V_f > (V_m/V_f)_{\text{opt}}$ | Positive $\alpha_m > 0$ | Destabilizing thermal/void sign; avoided by lattice design |
| Low-flux ${}^{135}\text{Xe}$ | $\mathcal{B}_X = \sigma_{a,X}\phi_0 / \lambda_X \ll 1$ | $|\rho_{X,\infty}| \propto \phi_0$; small | Minimal or zero post-shutdown surge ($\phi_0 \lesssim 3.2 \times 10^{11}$) |
| High-flux ${}^{135}\text{Xe}$ | $\mathcal{B}_X \gg 1$ ($\phi_0 \gtrsim 3 \times 10^{13}$) | Saturates $\to 2737\text{ pcm}$; $t_{\text{peak}} \approx 8\text{–}11\text{ h}$ | Large temporary post-shutdown peak proportional to $\phi_0$, then decays |
| ${}^{149}\text{Sm}$ poisoning | $\sigma_{a,Sm}\phi_0 / \lambda_P$ | Steady $-444\text{ pcm}$ (flux-independent) | Rises over $\sim 10$ days post-shutdown and remains permanently |

## 4. Worked Example: Synthetic Feedback Defect and Equilibrium Xenon Worth

Consider a synthetic thermal core with $\alpha_D = -2.40\text{ pcm/K}$, $\alpha_m = -18.0\text{ pcm/K}$, $\nu = 2.43$, $\Sigma_f = 0.0800\text{ cm}^{-1}$, $\gamma_I = 0.0640$, $\gamma_X = 0.00250$, $\lambda_I = 2.93 \times 10^{-5}\text{ s}^{-1}$, $\lambda_X = 2.11 \times 10^{-5}\text{ s}^{-1}$, and $\sigma_{a,X} = 2.60 \times 10^{-18}\text{ cm}^2$ ($2.60 \times 10^6\text{ b}$):

1. **Temperature feedback from hot zero power ($T_{f,0} = T_{m,0} = 560\text{ K}$) to full power ($T_f = 960\text{ K}$, $T_m = 580\text{ K}$):**
   $$\Delta\rho_{\text{temp}} = (-2.40)(960 - 560) + (-18.0)(580 - 560) = -960 - 360 = -1320\text{ pcm}.$$
2. **Equilibrium ${}^{135}\text{Xe}$ at steady thermal flux $\phi_0 = 3.00 \times 10^{13}\text{ cm}^{-2}\cdot\text{s}^{-1}$:**
   - Burnout rate: $\sigma_{a,X}\phi_0 = (2.60 \times 10^{-18})(3.00 \times 10^{13}) = 7.80 \times 10^{-5}\text{ s}^{-1}$ ($\mathcal{B}_X = 3.70$).
   - Equilibrium concentration:
     $$X_\infty = \frac{(0.0640 + 0.00250)(0.0800)(3.00 \times 10^{13})}{2.11 \times 10^{-5} + 7.80 \times 10^{-5}} = \frac{1.596 \times 10^{11}}{9.91 \times 10^{-5}} = 1.610 \times 10^{15}\text{ cm}^{-3}.$$
   - Steady xenon reactivity worth:
     $$\rho_{X,\infty} \approx -\frac{\sigma_{a,X} X_\infty}{\nu\,\Sigma_f} = -\frac{(2.60 \times 10^{-18})(1.610 \times 10^{15})}{2.43 \times 0.0800} = -0.02154 = -2154\text{ pcm}.$$
3. **Equilibrium ${}^{135}\text{I}$ and exact post-shutdown peak time:**
   $$I_\infty = \frac{0.0640 \times 0.0800 \times 3.00 \times 10^{13}}{2.93 \times 10^{-5}} = 5.242 \times 10^{15}\text{ cm}^{-3}.$$
   Since $\lambda_I I_\infty = 1.536 \times 10^{11} > \lambda_X X_\infty = 3.398 \times 10^{10}\text{ cm}^{-3}\cdot\text{s}^{-1}$, the exact peak occurs at $t_{\text{peak}} = \frac{1}{0.82 \times 10^{-5}}\ln\!\left(\frac{1.3886}{1 + 0.08596}\right) = 29{,}980\text{ s} = 8.33\text{ h}$, reaching $X_{\text{peak}} = 3.024 \times 10^{15}\text{ cm}^{-3}$ ($1.88\times$ steady xenon).

## 5. Model Breakdown & Engineering Confounders

- **Spatial xenon oscillations in large cores:** In cores whose dimensions exceed $\sim 20$ migration lengths, the out-of-phase delay between local flux increases (instant xenon burnout) and delayed iodine decay can excite self-sustaining axial or azimuthal flux waves with $24\text{–}30\text{ h}$ periods invisible to point ODEs.
- **Spectral dependence of $\sigma_{a,X}$:** Because ${}^{135}\text{Xe}$ has a giant resonance right at $0.084\text{ eV}$, its Westcott non-$1/v$ factor $g_X(T)$ shifts strongly with neutron temperature $T_n$, coupling spectrum hardening directly into xenon worth.
- **Soluble chemical shim confounding $\alpha_m$:** Adding dissolved thermal absorber to a liquid moderator reduces coolant density loss penalty on $f$; at excessive concentrations near beginning of cycle, coolant expansion expels absorber and can push $\alpha_m$ toward zero or positive.
- **Nonlinear feedback over wide excursions:** Constant linear coefficients $\alpha_D, \alpha_m$ hold over modest temperature changes; large transients require $T_f^{-1/2}$ Doppler integration and nonlinear water equation-of-state density curves.

All cross sections and yields above are synthetic teaching values; operational xenon-override procedures, control schedules, and safety-limit licensing remain strictly out of scope.
