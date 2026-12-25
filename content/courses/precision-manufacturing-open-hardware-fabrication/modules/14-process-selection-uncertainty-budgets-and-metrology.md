# Process-Selection Uncertainty Budgets, Metrology Hierarchy & Combined Error Aggregation

## Learning aims

Choosing between a desktop 3-axis CNC mill, a commercial 5-axis job shop, an SLA resin printer, or laser-cut sheet metal cannot be decided by nominal datasheet specs alone—because every fabrication and inspection step injects uncertainty into the final functional alignment of an assembly. A precision optical mount that appears to pass its $\pm 25\ \mu\mathrm{m}$ positioning spec under nominal dimensions may actually sit inside a $\pm 30\ \mu\mathrm{m}$ uncertainty envelope dominated by just one unchecked thermal loop or Abbe offset, while spending thousands of currency units to upgrade a CMM probe from $2.0\ \mu\mathrm{m}$ to $0.5\ \mu\mathrm{m}$ barely shifts total error by two percent! This lesson unifies multi-constraint process selection, the SI dimensional metrology traceability hierarchy, independent quadrature and correlated uncertainty propagation, and variance-share Pareto prioritization for open-hardware fabrication.

## Multi-constraint fabrication route selection matrix

When engineering a research-lab instrument or precision open-hardware mechanism, five coupled engineering constraints govern route selection simultaneously:

1. **Achievable dimensional tolerance and geometric form:** Desktop FDM ($\pm 150\text{ to }\pm 300\ \mu\mathrm{m}$) and LCD/SLA resin printing ($\pm 50\text{ to }\pm 150\ \mu\mathrm{m}$) suffice for light-tight optical shrouds and cable guides, whereas press-fit bearing bores, kinematic V-grooves, and monolithic flexure blades demand CNC milling ($\pm 15\text{ to }\pm 50\ \mu\mathrm{m}$), wire EDM ($\pm 3\text{ to }\pm 10\ \mu\mathrm{m}$), or surface grinding ($\pm 2\text{ to }\pm 5\ \mu\mathrm{m}$).
2. **Surface roughness and tribology ($R_a$):** Sliding seals, mirror seats, and dowel bores require $R_a \le 0.8\text{ to }1.6\ \mu\mathrm{m}$ (achievable by fine CNC turning/boring, reaming, or grinding), whereas as-printed FDM surfaces ($R_a \sim 10\text{ to }25\ \mu\mathrm{m}$) and sand castings ($R_a \sim 6\text{ to }25\ \mu\mathrm{m}$) require secondary machining on functional datums.
3. **Thermal and mechanical stability:** Structural loops demanding micrometer stability over multi-hour lab experiments reject high-CTE, low-modulus, moisture-absorbing polymers (FDM ABS/nylon, creep-prone SLA resins) in favor of 6061-T6 aluminum, stress-relieved tool steel, or matched-CTE metal sub-assemblies.
4. **Feature accessibility and internal complexity:** Deep blind overhangs, curved internal vacuum manifolds, and thin honeycomb baffles favor additive fabrication or multi-piece bolted CNC plates rather than monolithic 5-axis milling.
5. **Batch quantity and NRE amortization:** For $N = 1\text{ to }25$ research units, CNC machining with COTS hardware plus additive enclosures minimizes total amortized cost; formative die casting and injection molding enter contention only once $N$ passes the break-even threshold $N^*$ (Module 1).

## SI-traceable dimensional metrology hierarchy

Every dimensional claim in precision manufacturing rests on an unbroken chain of calibration back to the SI meter (defined via the speed of light in vacuum and realized practically through frequency-stabilized laser interferometry). Ordering laboratory instruments by increasing measurement uncertainty establishes a practical **metrology hierarchy**:

1. **Primary / Reference Standard Tier ($U \approx 0.05\text{ to }0.3\ \mu\mathrm{m}$):** Frequency-stabilized laser interferometers and Grade 0 / Grade K NIST-traceable gage blocks operated in temperature-controlled metrology labs ($20.0 \pm 0.2^\circ\mathrm{C}$).
2. **Precision Inspection Tier ($U \approx 1.5\text{ to }4.0\ \mu\mathrm{m}$):** Bridge Coordinate Measuring Machines (CMMs), optical profilometers, and air gages—suited for verifying $\pm 15\text{ to }\pm 50\ \mu\mathrm{m}$ GD&T datums and bores while maintaining $\mathrm{TUR} \ge 4$.
3. **Shop-Floor Verification Tier ($U \approx 4.0\text{ to }12.0\ \mu\mathrm{m}$):** Calibrated outside micrometers (Abbe-compliant!), bore micrometers, pin gages, and lever dial test indicators mounted on granite surface plates.
4. **Quick Screening Tier ($U \approx 25\text{ to }50\ \mu\mathrm{m}$):** Digital and vernier calipers (violating the Abbe principle with jaw-play tilt error)—appropriate for stock verification and $\pm 0.20\ \mathrm{mm}$ FDM/sheet-metal checks, *never* for $\pm 25\ \mu\mathrm{m}$ precision bores!

Always verify the **Test Uncertainty Ratio** $\mathrm{TUR} = (\mathrm{USL} - \mathrm{LSL}) / (2 U)$ before assigning an instrument: inspecting a $\pm 20\ \mu\mathrm{m}$ bore ($\mathrm{USL} - \mathrm{LSL} = 40\ \mu\mathrm{m}$) with digital calipers ($U = 30\ \mu\mathrm{m}$) gives $\mathrm{TUR} = 0.67 \ll 4$, guaranteeing chaotic false rejects and missed defects!

## Derivation: quadrature error aggregation, variance shares, and correlated thermal drift

### 1. Independent combined uncertainty and variance-share Pareto ranking

Suppose a precision stage's functional positioning error $\delta_{\mathrm{pos}}$ is governed by $m$ mutually independent, zero-mean random error sources $e_1, e_2, \dots, e_m$ with standard uncertainties $u_1, u_2, \dots, u_m$ (for example, Abbe pitch error $u_{\mathrm{Abbe}}$, differential thermal loop drift $u_{\mathrm{th}}$, machining tool deflection $u_{\mathrm{tool}}$, and CMM inspection uncertainty $u_{\mathrm{CMM}}$). Applying the GUM law of propagation of uncertainty for linear sum $\delta_{\mathrm{pos}} = \sum c_i e_i$ with sensitivity coefficients $c_i = \partial \delta_{\mathrm{pos}} / \partial e_i = \pm 1$ yields the **combined standard uncertainty** $u_c$ and **expanded uncertainty** $U$ ($k = 2$):

$$
u_c = \sqrt{\sum_{i=1}^{m} u_i^2} = \sqrt{u_{\mathrm{Abbe}}^2 + u_{\mathrm{th}}^2 + u_{\mathrm{tool}}^2 + u_{\mathrm{CMM}}^2}, \qquad U = k\, u_c = 2\, u_c.
$$

Because variances—not standard deviations—add linearly, the fractional contribution of source $i$ to total squared error is its **variance share** $S_i$:

$$
S_i = \frac{u_i^2}{u_c^2}, \qquad \sum_{i=1}^{m} S_i = 1.
$$

Look closely at the engineering leverage of squaring: if one error source is $4\times$ larger than another ($u_1 = 8\ \mu\mathrm{m}$ versus $u_4 = 2\ \mu\mathrm{m}$), its variance share is $4^2 = 16\times$ larger! Eliminating $u_4$ completely shrinks $u_c$ barely at all, whereas cutting $u_1$ in half slashes total uncertainty sharply. Variance-share ranking prevents teams from wasting finite lab budgets optimizing minor error terms while leaving the dominant driver untouched.

### 2. Correlated uncertainty propagation for shared thermal environments

Real error sources are **not always independent**. Consider two opposing structural members $L_1$ (aluminum, $\alpha_1$) and $L_2$ (steel, $\alpha_2$) exposed to the *exact same* ambient laboratory temperature fluctuation $\Delta T$ with uncertainty $u_T$: their individual expansions $e_1 = \alpha_1 L_1 \Delta T$ and $e_2 = \alpha_2 L_2 \Delta T$ carry correlation coefficient $\rho_{12} = +1$! Applying the complete correlated GUM variance formula to a signed linear combination $y = c_1 e_1 + c_2 e_2$:

$$
u_c^2(y) = c_1^2 u_1^2 + c_2^2 u_2^2 + 2\, c_1 c_2\, \rho_{12}\, u_1 u_2.
$$

Inspect the two opposite physical consequences when $\rho_{12} = +1$:
- **Opposing loop legs ($c_1 = +1$, $c_2 = -1$, e.g., column vs. leadscrew):** $u_c(y) = |u_1 - u_2|$. Common-mode thermal expansion partially **cancels**! Treating $e_1$ and $e_2$ as independent ($\sqrt{u_1^2 + u_2^2}$) grossly *overestimates* loop drift and hides the benefit of athermal matching.
- **Additive loop legs ($c_1 = +1$, $c_2 = +1$, e.g., two stacked aluminum risers):** $u_c(y) = u_1 + u_2$. Common-mode thermal errors add **linearly (worst-case)**! Treating them as independent quadrature ($\sqrt{u_1^2 + u_2^2}$) dangerously *underestimates* actual positioning drift by up to $\sqrt{2}$ ($41\%$)!

## Fully worked example

Audit the positioning uncertainty budget and metrology adequacy of a synthetic open-hardware CNC-machined precision stage:

1. **Independent combined quadrature uncertainty and variance shares:**
   Four independent standard error components are estimated for the baseline assembly: Abbe pitch error $u_{\mathrm{Abbe}} = 6.00\ \mu\mathrm{m}$, thermal loop drift $u_{\mathrm{th}} = 8.00\ \mu\mathrm{m}$, machining deflection $u_{\mathrm{tool}} = 3.00\ \mu\mathrm{m}$, and CMM inspection uncertainty $u_{\mathrm{CMM}} = 2.00\ \mu\mathrm{m}$.
   $$
   u_c = \sqrt{6.00^2 + 8.00^2 + 3.00^2 + 2.00^2} = \sqrt{36.0 + 64.0 + 9.0 + 4.0} = \sqrt{113.0} = 10.63\ \mu\mathrm{m},
   $$
   $$
   U = 2\, u_c = 21.26\ \mu\mathrm{m}.
   $$
   Evaluating each variance share $S_i = u_i^2 / 113.0$:
   - Thermal loop drift: $64.0 / 113.0 = 56.6\%$ (dominant variance driver!),
   - Abbe offset error: $36.0 / 113.0 = 31.9\%$,
   - Machining deflection: $9.0 / 113.0 = 8.0\%$,
   - CMM measurement uncertainty: $4.0 / 113.0 = 3.5\%$.

   Now test two proposed upgrades:
   - *Upgrade A (expensive CMM upgrade cutting $u_{\mathrm{CMM}}$ from $2.00$ to $0.50\ \mu\mathrm{m}$):* $u_c' = \sqrt{36 + 64 + 9 + 0.25} = 10.45\ \mu\mathrm{m}$—only a $-1.7\%$ improvement!
   - *Upgrade B (athermal loop redesign cutting $u_{\mathrm{th}}$ from $8.00$ to $4.00\ \mu\mathrm{m}$):* $u_c'' = \sqrt{36 + 16 + 9 + 4} = \sqrt{65.0} = 8.06\ \mu\mathrm{m}$—a $-24.2\%$ reduction in combined uncertainty!

2. **Correlated room-temperature drift check:**
   An aluminum riser ($L_1 = 200\ \mathrm{mm}$, $\alpha_1 = 23.6\ \mu\mathrm{m/(m\cdot K)}$) opposes a steel leadscrew ($L_2 = 200\ \mathrm{mm}$, $\alpha_2 = 11.6\ \mu\mathrm{m/(m\cdot K)}$) in the same lab room ($\Delta T$ uncertainty $u_T = 2.00\ \mathrm{K}$), giving individual uncertainties $u_1 = 9.44\ \mu\mathrm{m}$ and $u_2 = 4.64\ \mu\mathrm{m}$ with $\rho_{12} = +1$:
   - Opposing sign ($c_1 = +1, c_2 = -1$): $u_c = |9.44 - 4.64| = 4.80\ \mu\mathrm{m}$ (vs. mistaken independent quadrature $\sqrt{9.44^2 + 4.64^2} = 10.52\ \mu\mathrm{m}$).
   - Additive sign ($c_1 = +1, c_2 = +1$): $u_c = 9.44 + 4.64 = 14.08\ \mu\mathrm{m}$ (vs. mistaken quadrature $10.52\ \mu\mathrm{m}$, which understates drift by $25.3\%$).

3. **CMM Test Uncertainty Ratio check:**
   Inspecting a $\pm 60.0\ \mu\mathrm{m}$ assembly feature ($\mathrm{USL} - \mathrm{LSL} = 120.0\ \mu\mathrm{m}$) with CMM expanded uncertainty $U_{\mathrm{CMM}} = 2(2.00) = 4.00\ \mu\mathrm{m}$ gives
   $$
   \mathrm{TUR} = \frac{120.0}{2(4.00)} = 15.0 \ge 4.0,
   $$
   confirming ample metrology margin without changing CMM hardware.

## Regimes and model breakdown

Gaussian quadrature with coverage factor $k = 2$ presupposes roughly symmetric, finite-variance distributions and well-characterized systematic bias corrections. One-sided deterministic errors—such as cosine misalignment bias, constant tool-radius wear offset, or unidirectional backlash—do *not* cancel randomly and must be added algebraically (or compensated directly in CNC firmware) rather than buried inside RSS quadrature. Furthermore, rectangular (uniform) resolution bounds on digital scales carry standard uncertainty $u = \text{half-width}/\sqrt{3}$ rather than $\text{half-width}/3$, and real multi-axis CMM uncertainties depend on stylus probe length, star-stylus orientation, and part surface roughness. All error budgets in this module are synthetic educational models and provide no ISO/IEC 17025 accreditation, machine-safety sign-off, or production release approval.
