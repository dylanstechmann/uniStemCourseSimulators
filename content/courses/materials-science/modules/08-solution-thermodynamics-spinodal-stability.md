# Thermodynamics of solutions, free energy and spinodal stability

**Status:** Original reading in partial Materials Science 0.2.0; unreviewed and formative-only. All interaction parameters, chemical potentials and phase boundaries are synthetic fictional models. They are not measured thermodynamic databases, processing recipes or material approvals.

## Ideal and regular binary solutions

Tie lines and the lever rule in Lesson 4 describe how to read a binary phase diagram, but they do not explain why single-phase solid solutions separate into two phases or why a miscibility gap closes above a critical temperature. Answering those questions requires tracking the molar Gibbs free energy of mixing, $\Delta G_{\text{mix}} = \Delta H_{\text{mix}} - T\Delta S_{\text{mix}}$, as a function of mole fraction $X_B$ (with $X_A = 1 - X_B$) and absolute temperature $T$.

In an ideal substitutional binary solution, $A$ and $B$ atoms interact with identical pair energies ($\Delta H_{\text{mix}} = 0$), and random mixing on $N_A$ lattice sites yields the configurational entropy of mixing $\Delta S_{\text{mix}} = -R(X_A \ln X_A + X_B \ln X_B) > 0$. The molar free energy of mixing is therefore strictly negative for all $0 < X_B < 1$ and $T > 0$:

$$\Delta G_{\text{mix}}^{\text{ideal}} = RT(X_A \ln X_A + X_B \ln X_B)$$

For a fictional equimolar ideal solution ($X_A = X_B = 0.50$) at $T = 1000\text{ K}$ with $R = 8.314\text{ J/(mol}\cdot\text{K)}$, $\Delta G_{\text{mix}}^{\text{ideal}} = 8.314 \times 1000 \times (0.50\ln 0.50 + 0.50\ln 0.50) = -8314 \ln 2 = \mathbf{-5762.826\text{ J/mol}}$ ($-5762.825659\dots\text{ J/mol}$). Ideal mixing always favors a single homogeneous phase because entropy increases upon mixing while enthalpy is unchanged.

Real solutions exhibit non-zero enthalpy of mixing. The symmetric regular-solution model retains the ideal configurational entropy while adding a parabolic nearest-neighbor interaction term parameterized by a constant molar interaction energy $\Omega$:

$$\Delta G_{\text{mix}}^{\text{reg}} = \Omega X_A X_B + RT(X_A \ln X_A + X_B \ln X_B)$$

When $\Omega < 0$, unlike $A$–$B$ bonds are energetically favored over like $A$–$A$ and $B$–$B$ bonds, reinforcing single-phase mixing or ordering. When $\Omega > 0$, like bonds are favored: at high temperature the $-T\Delta S_{\text{mix}}$ term dominates and maintains a single solution, whereas at low temperature the positive $\Omega X_A X_B$ penalty creates an upward hump in $\Delta G_{\text{mix}}(X_B)$ and drives phase separation.

## Chemical potential, binodal coexistence and the spinodal boundary

Equilibrium between two coexisting phases $\alpha_1$ and $\alpha_2$ of the same crystal structure requires equal chemical potential for each component: $\mu_A^{\alpha_1} = \mu_A^{\alpha_2}$ and $\mu_B^{\alpha_1} = \mu_B^{\alpha_2}$. Geometrically, the chemical potentials on a molar $G(X_B)$ curve are the intercepts at $X_B = 0$ and $X_B = 1$ of the line tangent to $G(X_B)$ at composition $X_B$:

$$\mu_A = G - X_B \frac{\partial G}{\partial X_B}, \qquad \mu_B = G + (1 - X_B)\frac{\partial G}{\partial X_B}$$

Therefore, equal chemical potentials correspond to a **common tangent** touching $G(X_B)$ at two distinct equilibrium compositions. Those two equilibrium coexistence compositions trace out the **binodal** (miscibility-gap) curve. For the symmetric regular solution ($\Omega > 0$), symmetry requires that the common tangent be horizontal ($\partial \Delta G_{\text{mix}} / \partial X_B = 0$), which closes at the upper critical solution temperature $T_c$ where the curvature vanishes at $X_B = 0.50$:

$$T_c = \frac{\Omega}{2R}$$

Inside the binodal, a homogeneous phase can still be locally stable against infinitesimal composition fluctuations as long as its free-energy curve is concave upward ($\partial^2 \Delta G_{\text{mix}} / \partial X_B^2 > 0$). In that metastable region between the binodal and the inflection points, small fluctuations raise total free energy, so phase separation requires overcoming a nucleation barrier. Between the two inflection points where $\partial^2 \Delta G_{\text{mix}} / \partial X_B^2 < 0$, any infinitesimal fluctuation lowers free energy spontaneously without a nucleation barrier—this is the **chemical spinodal** regime. Differentiating $\Delta G_{\text{mix}}^{\text{reg}}$ twice gives:

$$\frac{\partial^2 \Delta G_{\text{mix}}^{\text{reg}}}{\partial X_B^2} = -2\Omega + \frac{RT}{X_B(1 - X_B)} = 0 \implies T_s(X_B) = \frac{2\Omega X_B(1 - X_B)}{R}$$

## Worked synthetic stability audit

Suppose a fictional binary solid solution follows the symmetric regular-solution model with $\Omega = 16{,}628\text{ J/mol}$ and $R = 8.314\text{ J/(mol}\cdot\text{K)}$. Its upper critical solution temperature is:

$$T_c = \frac{16{,}628}{2 \times 8.314} = \mathbf{1000\text{ K}}$$

Now evaluate local stability at composition $X_B = 0.25$. The spinodal boundary temperature at $X_B = 0.25$ is:

$$T_s(0.25) = \frac{2 \times 16{,}628 \times 0.25 \times 0.75}{8.314} = 4000 \times 0.1875 = \mathbf{750\text{ K}}$$

At $T = 700\text{ K} < T_s(0.25)$, $\partial^2 \Delta G_{\text{mix}} / \partial X_B^2 < 0$, so the homogeneous composition is thermodynamically unstable to infinitesimal fluctuations and lies inside the chemical spinodal. At $T = 850\text{ K}$, $T_s(0.25) < T < T_c$, so the alloy is locally stable against infinitesimal fluctuations ($\partial^2 G / \partial X_B^2 > 0$) yet still inside the two-phase binodal (where $\Delta G_{\text{mix}}(0.25) = 16628(0.1875) + 8.314(850)(0.25\ln 0.25 + 0.75\ln 0.75)$ exceeds the equimolar-shifted common-tangent minimum), making it metastable and dependent on nucleation and growth.

## Competing physical effects and model limitations

The chemical spinodal above neglects elastic coherency strain energy arising from atomic size mismatch between $A$-rich and $B$-rich domains. When coherent precipitates deform the lattice, an additional positive elastic penalty shifts the coherent spinodal below the purely chemical $T_s$, suppressing decomposition until further undercooling. Similarly, regular-solution assumptions—composition-independent $\Omega$, zero excess vibrational entropy, and identical reference crystal structures for pure $A$ and $B$—frequently fail in real intermetallic or ceramic systems. Thermodynamics predicts equilibrium driving forces and local stability boundaries; it never supplies transformation rates, diffusion times, or a heat-treatment recipe.

The official [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) develops solution thermodynamics, chemical potential, and binodal/spinodal coexistence across a full semester, while [MIT 3.091SC Fall 2010](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) provides link-only introductory thermodynamic context. No source content or problem is imported, and no material qualification or operational thermal process is provided.
