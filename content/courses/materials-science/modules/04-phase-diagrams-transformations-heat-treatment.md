# Binary phases, transformations and process–microstructure links

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All compositions, phase boundaries, transformation histories and numerical values are synthetic fictional constructions. No heat-treatment recipe, thermal cycle, cooling medium or fabrication setting is provided.

## 1. Phase fields, Gibbs phase rule, and equilibrium boundaries

A binary phase diagram maps thermodynamically stable phase fields for two chemical components ($C = 2$) as a function of composition and temperature at fixed pressure (typically $P = 1\text{ atm}$). Composition axes must declare their basis—weight percent ($\text{wt.}\%$), atomic percent ($\text{at.}\%$), or mole fraction—because mass and molar coordinates are not interchangeable without molar-mass conversion.

A **phase** is a chemically and structurally homogeneous region bounded by distinct interfaces (for example, liquid $L$, substitutional solid solution $\alpha$, or an intermetallic compound), not merely a color-coded zone in a micrograph. Under fixed pressure, the condensed **Gibbs phase rule** constrains the intensive degrees of freedom $F$:

$$F = C - P + 1 = 3 - P \qquad (\text{binary system, } C = 2,\ \text{fixed } P_{\text{ext}})$$

Three equilibrium regimes follow directly:
- **Single-phase field ($P = 1$, $F = 2$):** both temperature $T$ and phase composition can be varied independently without creating a new phase.
- **Two-phase field ($P = 2$, $F = 1$):** fixing $T$ locks both coexisting phase compositions ($C_\alpha$ and $C_L$, or $C_\alpha$ and $C_\beta$) at the endpoints of a horizontal **tie line**. Changing overall bulk composition $C_0$ across the tie line alters only the relative amounts of the two phases, never their equilibrium compositions.
- **Invariant three-phase reaction ($P = 3$, $F = 0$):** three phases coexist only at a single fixed temperature and fixed phase compositions (such as **eutectic** $L \rightleftharpoons \alpha + \beta$, **eutectoid** $\gamma \rightleftharpoons \alpha + \beta$, or **peritectic** $L + \alpha \rightleftharpoons \beta$).

Equilibrium phase diagrams contain no time axis. They predict which phases minimize Gibbs free energy if infinite time is allowed for atomic redistribution, not how rapidly a transformation proceeds, what morphology forms, or whether a metastable phase persists along a finite thermal path.

## 2. First-principles derivations: lever rule, nucleation barrier, and KJMA kinetics

### A. Mass-balance derivation of the lever rule

Consider unit total mass (or total moles, matching the composition convention) of overall composition $C_0$ lying inside a two-phase $\alpha + L$ field with tie-line endpoint compositions $C_\alpha < C_0 < C_L$. Conservation of total material and conservation of solute component $B$ require:

$$f_\alpha + f_L = 1, \qquad f_\alpha C_\alpha + f_L C_L = C_0$$

Substituting $f_\alpha = 1 - f_L$ into the solute balance gives $(1 - f_L) C_\alpha + f_L C_L = C_0$, and solving for both phase fractions yields the **lever rule**:

$$f_L = \frac{C_0 - C_\alpha}{C_L - C_\alpha}, \qquad f_\alpha = \frac{C_L - C_0}{C_L - C_\alpha}$$

Each fraction equals the **opposite** tie-line arm divided by the total tie-line span, and $f_\alpha + f_L = 1$ automatically. Check two fictional tie-line states sharing $C_\alpha = 20$ and $C_L = 60$ (consistent synthetic units):
- At $C_0 = 40$: $f_L = (40 - 20)/(60 - 20) = 0.50$ (**50% liquid**) and $f_\alpha = 50\%$.
- At $C_0 = 30$: $f_\alpha = (60 - 30)/(60 - 20) = 0.75$ (**75% $\alpha$**) and $f_L = 25\%$. Solute check: $0.75(20) + 0.25(60) = 15 + 15 = 30 = C_0$.

Using the nearer tie-line arm instead of the opposite arm inverts the phase fractions. Furthermore, evaluating the lever rule for $C_0 < C_\alpha$ or $C_0 > C_L$ produces unphysical negative fractions, signaling that the system is actually in a single-phase field.

In a eutectic alloy ($C_{\alpha,\max} < C_0 < C_E$), **microconstituents** differ conceptually from **phases**. Just above the eutectic temperature $T_E$, the tie line partitions the alloy into primary (proeutectic) $\alpha$ of fraction $f_{\alpha,\text{pro}} = (C_E - C_0)/(C_E - C_{\alpha,\max})$ and eutectic liquid of fraction $f_{L,E} = (C_0 - C_{\alpha,\max})/(C_E - C_{\alpha,\max})$. Upon passing just below $T_E$, that liquid transforms into lamellar eutectic colonies ($\alpha + \beta$), so the total $\alpha$ phase fraction equals proeutectic $\alpha$ plus eutectic $\alpha$, whereas the eutectic microconstituent fraction equals $f_{L,E}$.

### B. Classical nucleation theory: critical radius $r^*$ and barrier $\Delta G^*$

Phase transformations begin by forming tiny embryonic nuclei against an interfacial energy penalty. For a spherical homogeneous nucleus of radius $r$ forming with negative volumetric free-energy change $\Delta G_v < 0$ (in $\text{J/m}^3$, scaling roughly as $\Delta G_v \approx -\Delta H_f \Delta T / T_m$ for small undercooling $\Delta T$) and positive isotropic interfacial energy $\gamma > 0$ (in $\text{J/m}^2$), total free-energy change is:

$$\Delta G_{\text{hom}}(r) = \frac{4}{3}\pi r^3 \Delta G_v + 4\pi r^2 \gamma$$

At small $r$, the $+r^2$ surface term dominates; at large $r$, the $-r^3$ volume term dominates. Setting $\mathrm{d}\Delta G_{\text{hom}} / \mathrm{d}r = 0$ locates the unstable critical nucleus radius $r^*$ and activation barrier $\Delta G_{\text{hom}}^*$:

$$\frac{\mathrm{d}\Delta G_{\text{hom}}}{\mathrm{d}r} = 4\pi r^2 \Delta G_v + 8\pi r \gamma = 0 \implies r^* = -\frac{2\gamma}{\Delta G_v}, \qquad \Delta G_{\text{hom}}^* = \frac{16\pi\gamma^3}{3(\Delta G_v)^2}$$

For a fictional solidifying phase with $\gamma = 0.180\text{ J/m}^2$ and $\Delta G_v = -3.0 \times 10^8\text{ J/m}^3$, the critical radius is:

$$r^* = -\frac{2(0.180)}{-3.0 \times 10^8} = 1.20 \times 10^{-9}\text{ m} = \mathbf{1.20\text{ nm}}$$

Because $\Delta G_{\text{hom}}^* \propto (\Delta T)^{-2}$, slight undercooling creates an enormous barrier while deeper undercooling shrinks both $r^*$ and $\Delta G_{\text{hom}}^*$. Nucleating heterogeneously on a substrate or grain boundary with wetting contact angle $\theta_w$ leaves $r^*$ unchanged while multiplying the barrier by a geometric cap factor $S(\theta_w) \le 1$:

$$\Delta G_{\text{het}}^* = \Delta G_{\text{hom}}^* \cdot S(\theta_w), \qquad S(\theta_w) = \frac{(2 + \cos\theta_w)(1 - \cos\theta_w)^2}{4}$$

Because total nucleation rate scales as $\dot{N} \propto \exp(-\Delta G^* / k_B T)\exp(-Q_d / k_B T)$, competing driving force (at low $T$) and atomic diffusion mobility (at high $T$) produce the characteristic C-shaped nose on conceptual isothermal transformation curves.

### C. KJMA (Avrami) isothermal transformation kinetics

To model the transformed volume fraction $X(t)$ when growing nuclei eventually impinge on one another, define the **extended volume fraction** $X_{\text{ext}}(t)$ that would form if nuclei could overlap freely without blocking each other. Assuming spatially random nucleation, a fraction $(1 - X)$ of any increment $\mathrm{d}X_{\text{ext}}$ falls in previously untransformed material:

$$\mathrm{d}X = (1 - X)\,\mathrm{d}X_{\text{ext}} \implies \int_0^X \frac{\mathrm{d}X'}{1 - X'} = X_{\text{ext}}(t) \implies X(t) = 1 - \exp\!\left(-X_{\text{ext}}(t)\right)$$

For power-law extended growth $X_{\text{ext}}(t) = k t^n$, this proves the **Kolmogorov–Johnson–Mehl–Avrami (KJMA)** equation:

$$X(t) = 1 - \exp(-k t^n)$$

where $k$ combines temperature-dependent nucleation and growth rates and $n$ reflects dimensionality and nucleation schedule (for example, $n = 4$ for constant-rate 3D interface-controlled growth; $n = 3$ for site-saturated 3D interface-controlled growth). Using the fictional isothermal inputs $k = 0.020$, $t = 10$, and $n = 2$ (consistent synthetic units), $k t^n = 0.020 \times 100 = 2.0$, giving:

$$X = 1 - e^{-2} = 0.864665\dots \implies \mathbf{86.4665\dots\%\text{ transformed}}$$

leaving $13.5335\dots\%$ untransformed. Linearizing $\ln[-\ln(1 - X)] = \ln k + n\ln t$ extracts $n$ and $k$ from synthetic series, yet a fitted $n$ never uniquely proves one microscopic mechanism.

## 3. Quantitative phase-diagram and transformation regime comparison

| Regime / transformation model | Governing relation | Thermodynamic vs. kinetic role | Controlling length or time scale | Primary diagnostic pitfall |
| --- | --- | --- | --- | --- |
| Single-phase binary field ($P=1$) | $F = 2$ (fixed $P_{\text{ext}}$) | Equilibrium stability | Bulk uniformity ($C_0$) | Applying lever rule outside tie line |
| Two-phase binary field ($P=2$) | $f_L = (C_0 - C_\alpha)/(C_L - C_\alpha)$ | Equilibrium phase mass split | Tie-line span $(C_L - C_\alpha)$ | Near-arm inversion; confusing phase vs. colony |
| Invariant eutectic ($P=3$) | $F = 0$, $L \rightleftharpoons \alpha + \beta$ | Equilibrium three-phase reaction | Lamellar spacing $\lambda_E$ (kinetic) | Treating proeutectic $\alpha$ as total $\alpha$ |
| Classical nucleation | $r^* = -2\gamma/\Delta G_v$, $\Delta G_{\text{het}}^* = S(\theta_w)\Delta G_{\text{hom}}^*$ | Activation barrier to start growth | Critical radius $r^*$ (nm scale) | Neglecting elastic strain or heterogeneous sites |
| Isothermal KJMA kinetics | $X(t) = 1 - \exp(-k t^n)$ | Time-dependent transformed fraction | Half-time $t_{0.5} = (\ln 2 / k)^{1/n}$ | Substituting $X(t)$ for lever-rule $f_\alpha$ |

## 4. Process–microstructure limits, failure modes, and non-recipe scope

1. **Equilibrium vs. kinetic conflation:** Lever-rule fractions answer "what phase split minimizes free energy at infinite time?", whereas KJMA $X(t)$ answers "how much of a stipulated isothermal transformation has completed by time $t$?" Neither replaces the other, and neither determines precipitate spacing, dislocation density, or residual stress.
2. **Non-equilibrium solidification (Scheil microsegregation):** Finite cooling restricts solid-state diffusion, causing liquid enrichment beyond equilibrium predictions and forming non-equilibrium eutectic pockets even at compositions below $C_{\alpha,\max}$.
3. **Non-uniqueness of Avrami exponent $n$:** Overlapping diffusion-controlled growth, soft impingement of solute fields, and non-random grain-boundary nucleation can yield identical apparent $n$ values from completely different mechanisms.
4. **Strict non-operational heat-treatment boundary:** Terms such as annealing, quenching, normalizing, and aging name broad thermal-history families, not executable procedures. This package provides **no heat-treatment recipe**, thermal cycle, furnace atmosphere, cooling medium, or fabrication setting. Any process–microstructure–property memo must stay conditional on direct microstructural and property measurements; missing evidence remains unknown, and real thermal processing requires qualified personnel, facilities, and independent engineering review.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) serve as link-only comparators; multi-component CALPHAD equilibria and steel heat-treatment recipes remain deliberately excluded.
