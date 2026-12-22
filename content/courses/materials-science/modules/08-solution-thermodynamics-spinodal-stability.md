# Thermodynamics of solutions, free energy and spinodal stability

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All interaction parameters, chemical potentials, activity coefficients and phase boundaries are synthetic fictional models. They are not measured thermodynamic databases, heat-treatment recipes or material approvals.

## 1. Microscopic origin of ideal and regular binary solutions

Tie lines and the lever rule (Lesson 4) read equilibrium compositions off a binary phase diagram, but they do not explain why a homogeneous solid solution lowers its free energy by demixing into two coexisting phases or why a miscibility gap closes above an upper critical solution temperature $T_c$. Those boundaries arise directly from the competition between bond-interaction enthalpy $\Delta H_{\text{mix}}$ and configurational entropy $\Delta S_{\text{mix}}$ in the molar Gibbs free energy of mixing:

$$\Delta G_{\text{mix}}(X_B, T) = \Delta H_{\text{mix}} - T\,\Delta S_{\text{mix}}, \qquad X_A = 1 - X_B$$

Consider $N_A$ total lattice sites (one mole) occupied randomly by $N_1 = X_A N_A$ atoms of species $A$ and $N_2 = X_B N_A$ atoms of species $B$ with nearest-neighbor coordination number $z$. The number of distinct microscopic arrangements is $\mathcal{W} = \frac{N_A!}{N_1!\,N_2!}$. Taking Boltzmann's entropy $S_{\text{conf}} = k_B \ln \mathcal{W}$ and applying Stirling's formula ($\ln M! \approx M\ln M - M$) with $R = N_A k_B$ derives the **ideal molar entropy of mixing**:

$$\Delta S_{\text{mix}}^{\text{ideal}} = k_B\left(N_A \ln N_A - N_1 \ln N_1 - N_2 \ln N_2\right) = -R\left(X_A \ln X_A + X_B \ln X_B\right) > 0$$

When $A$–$A$, $B$–$B$, and $A$–$B$ pair bond energies satisfy $\varepsilon_{AB} = \frac{1}{2}(\varepsilon_{AA} + \varepsilon_{BB})$, $\Delta H_{\text{mix}} = 0$ and the solution is **ideal**:

$$\Delta G_{\text{mix}}^{\text{ideal}} = R T\left(X_A \ln X_A + X_B \ln X_B\right)$$

For a fictional equimolar ideal solution ($X_A = X_B = 0.50$) at $T = 1000\text{ K}$ with $R = 8.314\text{ J/(mol}\cdot\text{K)}$, $\Delta G_{\text{mix}}^{\text{ideal}} = 8.314 \times 1000 \times (\ln 0.50) = -8314 \ln 2 = \mathbf{-5762.826\text{ J/mol}}$ ($-5762.8257\dots\text{ J/mol}$). Because $\Delta G_{\text{mix}}^{\text{ideal}} < 0$ and strictly convex everywhere, an ideal solution never phase-separates.

In the **symmetric regular-solution model**, atomic mixing remains random ($\Delta S_{\text{mix}} = \Delta S_{\text{mix}}^{\text{ideal}}$), while nearest-neighbor bond counts on $\frac{1}{2} z N_A$ total bonds ($P_{AA} = X_A^2$, $P_{BB} = X_B^2$, $P_{AB} = 2 X_A X_B$) yield a non-zero mixing enthalpy:

$$\Delta H_{\text{mix}} = z N_A X_A X_B \left[\varepsilon_{AB} - \frac{1}{2}\left(\varepsilon_{AA} + \varepsilon_{BB}\right)\right] \equiv \Omega\,X_A X_B$$

$$\Delta G_{\text{mix}}^{\text{reg}} = \Omega\,X_A X_B + R T\left(X_A \ln X_A + X_B \ln X_B\right)$$

When $\Omega < 0$, unlike $A$–$B$ pairs are energetically favored (promoting single-phase mixing or chemical ordering). When $\Omega > 0$, like $A$–$A$ and $B$–$B$ pairs are favored: at high $T$ the entropic $-T\Delta S_{\text{mix}}$ term dominates and keeps a single homogeneous solution, whereas at low $T$ the positive $+\Omega X_A X_B$ penalty creates an upward central hump that drives phase separation.

## 2. First-principles derivations: chemical potentials, activity, binodal, and spinodal

### A. Partial molar chemical potentials and regular activity coefficient

In a binary mixture with total molar free energy $G(X_B) = X_A G_A^\circ + X_B G_B^\circ + \Delta G_{\text{mix}}(X_B)$, the partial molar Gibbs free energies (chemical potentials $\mu_A, \mu_B$) are the intercepts at $X_B = 0$ and $X_B = 1$ of the line tangent to $G(X_B)$ at composition $X_B$:

$$\mu_A = G - X_B\frac{\partial G}{\partial X_B}, \qquad \mu_B = G + (1 - X_B)\frac{\partial G}{\partial X_B}$$

Substituting $\Delta G_{\text{mix}}^{\text{reg}}$ and using $\frac{\partial \Delta G_{\text{mix}}^{\text{reg}}}{\partial X_B} = \Omega(1 - 2 X_B) + RT\ln\frac{X_B}{1 - X_B}$ yields the exact regular-solution chemical potentials and **activity coefficients** ($\mu_i - \mu_i^\circ \equiv RT\ln(\gamma_i X_i)$):

$$\mu_B - \mu_B^\circ = R T \ln X_B + \Omega\,(1 - X_B)^2 \implies \ln \gamma_B = \frac{\Omega\,(1 - X_B)^2}{R T}, \qquad \gamma_B = \exp\!\left[\frac{\Omega\,(1 - X_B)^2}{R T}\right]$$

By symmetry, $\ln \gamma_A = \Omega X_B^2 / (R T)$. Note how the $(1 - X_B)^2$ factor satisfies the Gibbs–Duhem identity automatically: as $X_B \to 1$ (pure $B$), $\gamma_B \to 1$ (Raoult's law), whereas as $X_B \to 0$ (dilute $B$), $\gamma_B \to \exp(\Omega / RT)$ (constant Henry's-law coefficient).

### B. Common-tangent binodal versus second-derivative chemical spinodal

Phase equilibrium between two coexisting solutions $\alpha_1$ and $\alpha_2$ of identical crystal structure requires equal chemical potential for every component: $\mu_A^{\alpha_1} = \mu_A^{\alpha_2}$ and $\mu_B^{\alpha_1} = \mu_B^{\alpha_2}$, defining a **common tangent** touching $G(X_B)$ at the two equilibrium **binodal** (miscibility-gap) compositions $X_B^{\text{eq}}$ and $1 - X_B^{\text{eq}}$. For the symmetric regular solution, the common tangent is horizontal ($\partial \Delta G_{\text{mix}}^{\text{reg}} / \partial X_B = 0$), yielding the implicit binodal curve:

$$\frac{\Omega}{R T}\left(1 - 2 X_B^{\text{eq}}\right) + \ln\!\left(\frac{X_B^{\text{eq}}}{1 - X_B^{\text{eq}}}\right) = 0 \implies T_{\text{bin}}(X_B) = \frac{\Omega\,(1 - 2 X_B)}{R\,\ln\!\left(\frac{1 - X_B}{X_B}\right)}$$

Local stability against infinitesimal composition fluctuations $\delta X$ depends instead on the sign of the **second derivative** (curvature) of free energy. Expanding $\Delta G_{\text{mix}}(X_B \pm \delta X)$ to second order gives $\Delta G_{\text{fluct}} \approx \frac{1}{2}\left(\frac{\partial^2 \Delta G_{\text{mix}}}{\partial X_B^2}\right)(\delta X)^2$:
- Where $\partial^2 \Delta G_{\text{mix}} / \partial X_B^2 > 0$ (between the binodal and inflection points), tiny fluctuations raise free energy, so the solution is **metastable** and requires a finite nucleation barrier to demix.
- Where $\partial^2 \Delta G_{\text{mix}} / \partial X_B^2 < 0$ (inside the inflection points), infinitesimal fluctuations lower free energy spontaneously with zero nucleation barrier—**spinodal decomposition**.

Differentiating $\Delta G_{\text{mix}}^{\text{reg}}$ twice sets the exact **chemical spinodal** locus $T_s(X_B)$ and upper critical solution temperature $T_c = T_s(0.50)$:

$$\frac{\partial^2 \Delta G_{\text{mix}}^{\text{reg}}}{\partial X_B^2} = -2\Omega + \frac{R T}{X_B(1 - X_B)} = 0 \implies T_s(X_B) = \frac{2\Omega\,X_B(1 - X_B)}{R}, \qquad T_c = \frac{\Omega}{2 R}$$

### C. Cahn–Hilliard gradient energy, uphill diffusion, and coherent spinodal depression

Inside the spinodal, atomic transport runs *against* concentration gradients (**uphill diffusion**) because interdiffusion is driven by chemical-potential gradients rather than concentration gradients, so effective diffusivity scales as $\tilde{D}_{\text{eff}} \propto M_c\,\frac{\partial^2 G}{\partial X_B^2} < 0$. Short-wavelength fluctuations are suppressed by interfacial gradient energy $\kappa(\nabla X_B)^2$ and coherent lattice-mismatch elastic strain energy $\eta^2 Y V_m (X_B - X_0)^2$ (where $\eta = \frac{1}{a}\frac{\mathrm{d}a}{\mathrm{d}X_B}$ is lattice misfit and $Y = E/(1-\nu)$ is biaxial modulus) in the Cahn–Hilliard functional:

$$\Delta G_{\text{CH}} = \int_V \left[g(X_B) + \kappa|\nabla X_B|^2 + \eta^2 Y V_m (X_B - X_0)^2\right]\mathrm{d}V$$

Coherency strain adds a positive constant $+2\eta^2 Y V_m$ to the effective second derivative, depressing the **coherent spinodal** below the chemical spinodal:

$$T_s^{\text{coh}}(X_B) = T_s(X_B) - \frac{2\eta^2 Y V_m\,X_B(1 - X_B)}{R}$$

Consequently, an alloy cooled just below chemical $T_s$ may still remain metastable against coherent spinodal wave growth until undercooled below $T_s^{\text{coh}}$.

### D. Worked synthetic thermodynamic audit

Take a fictional symmetric regular solid solution with $\Omega = 16{,}628\text{ J/mol}$ and $R = 8.314\text{ J/(mol}\cdot\text{K)}$:
1. **Upper critical temperature:** $T_c = 16{,}628 / (2 \times 8.314) = \mathbf{1000\text{ K}}$.
2. **Chemical spinodal at $X_B = 0.25$:** $T_s(0.25) = 2(16{,}628)(0.25)(0.75)/8.314 = 4000 \times 0.1875 = \mathbf{750\text{ K}}$, while the symmetric binodal at $X_B = 0.25$ sits higher at $T_{\text{bin}}(0.25) = 16{,}628(0.50)/(8.314 \ln 3) \approx 910.2\text{ K}$.
   - At $T = 700\text{ K} < 750\text{ K}$: inside the chemical spinodal ($\partial^2 G / \partial X_B^2 < 0$, spontaneous instability).
   - At $T = 850\text{ K}$ ($750 < T < 910.2\text{ K}$): metastable between binodal and spinodal ($\partial^2 G / \partial X_B^2 > 0$, requires nucleation).
   - At $T = 1000\text{ K}$: homogeneous single phase with activity coefficient at $X_B = 0.25$:
     $$\gamma_B = \exp\!\left[\frac{16{,}628 \times (0.75)^2}{8.314 \times 1000}\right] = \exp(2.0 \times 0.5625) = e^{1.125} \approx \mathbf{3.0802}$$

## 3. Quantitative solution-thermodynamics stability regime comparison

| Stability regime | Curvature & tangent criterion | Temperature range ($\Omega > 0$) | Demixing mechanism | Effective transport sign |
| --- | --- | --- | --- | --- |
| Single-phase stable solution | $\partial^2 G / \partial X^2 > 0$, outside binodal | $T > T_{\text{bin}}(X_B)$ | None (fluctuations decay) | Downhill ($\tilde{D}_{\text{eff}} > 0$) |
| Metastable two-phase (nucleation) | $\partial^2 G / \partial X^2 > 0$, inside binodal | $T_s^{\text{coh}}(X_B) < T < T_{\text{bin}}(X_B)$ | Nucleation and growth ($\Delta G^* > 0$) | Downhill in matrix ($\tilde{D}_{\text{eff}} > 0$) |
| Coherent spinodal unstable | $\partial^2 G / \partial X^2 + 2\eta^2 Y V_m < 0$ | $T < T_s^{\text{coh}}(X_B)$ | Barrierless continuous wave amplification | Uphill ($\tilde{D}_{\text{eff}} < 0$) |
| Chemical ordering ($\Omega < 0$) | Strong negative $\Delta H_{\text{mix}}$, convex $G$ | Below order–disorder $T_{\text{od}}$ | Sublattice superlattice ordering | Short-range / long-range ordering |

## 4. Failure modes, confounders, and model-boundary limits

1. **Regular-solution idealizations:** Assuming composition- and temperature-independent $\Omega$, zero excess vibrational entropy ($\Delta S_{\text{xs}} = 0$), and random mixing ignores short-range clustering near $T_c$ and asymmetric subregular behavior ($\Omega(X_B)$), where real miscibility gaps are rarely symmetric about $X_B = 0.50$.
2. **Different end-member crystal structures:** The single-curve regular model applies only when pure $A$ and pure $B$ share a common crystal lattice; when $\alpha$ (FCC) and $\beta$ (BCC) have different structures, two separate free-energy curves $G^\alpha(X_B)$ and $G^\beta(X_B)$ must be bridged by a common tangent.
3. **Thermodynamics is not kinetics:** Knowing that $T < T_s$ proves thermodynamic instability, not that spinodal modulation will develop within a finite time; at low temperatures atomic mobility $M_c \propto D(T)$ freezes out exponentially. No heat-treatment recipe, CALPHAD database, or material qualification is supplied here; missing evidence remains unknown.

The official [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) and [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) remain link-only scope comparators; statistical cluster-variation methods and operational thermal schedules are deliberately excluded.
