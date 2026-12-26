# Case Analysis: Transport-Disguised Kinetics Identifiability, Breakthrough Scaling & Non-Operational Safety Audit

## Learning aims

In catalytic reaction engineering and separation scale-up, one of the costliest analytical blunders occurs when an engineer extracts parameters from a single operating geometry—one catalyst pellet radius $R_{p,0}$, or one fixed-bed adsorber height $L_0$—and extrapolates confidently to larger low-pressure-drop pellets or taller columns. A single-point observation almost never identifies competing kinetic and transport mechanisms uniquely! Worse still, strong intraparticle pore diffusion can disguise *both* observed reaction rate AND apparent Arrhenius activation energy simultaneously, fooling even multi-temperature sweeps at fixed pellet size. This capstone case module formalizes **structural versus practical parameter identifiability**, proves sensitivity Jacobian rank deficiency for single-pellet-size catalytic kinetics and single-bed-length breakthrough logs, computes exact **discrimination Signal-to-Noise Ratios ($\mathrm{SNR}_{\mathrm{disc}}$)** for competing kinetic hypotheses (**Model M1: intrinsic kinetics-limited** vs. **Model M2: strong intraparticle pore-diffusion-disguised**), designs minimal **orthogonal diagnostic probes** (pellet crushing and Koros–Nowak active-site dilution), reports conservative scale-up bounds under unresolved ambiguity, and executes a strict non-operational safety and scope audit.

## Double structural degeneracy in catalysis and adsorption scale-up

Two classic identifiability traps recur across bench-to-pilot chemical engineering audits:

1. **Transport-disguised catalytic kinetics (Model M1 vs. Model M2):** Suppose a benchtop differential reactor packed with spherical porous pellets of radius $R_{p,0} = 2.00\ \mathrm{mm}$ running benign first-order reaction $A \to B$ at $T_0 = 500.0\ \mathrm{K}$ ($C_{As} = 10.0\ \mathrm{mol/m^3}$) records steady observed volumetric rate $r_{\mathrm{obs}}(R_{p,0}, T_0) = 6.00\ \mathrm{mol/(m^3\cdot s)}$ and apparent Arrhenius activation energy $E_{\mathrm{app}} = 60.0\ \mathrm{kJ/mol}$. Consider two physically opposite hypotheses calibrated identically to *both* the rate AND the temperature slope at $R_{p,0} = 2.00\ \mathrm{mm}$:
   - **Model M1 (Intrinsic kinetics-limited, open macroporous support $\eta_1 = 1.00$):** True volumetric rate constant $k_{v,1}(T_0) = 0.600\ \mathrm{s^{-1}}$ with true activation barrier $E_{a,1} = 60.0\ \mathrm{kJ/mol}$ and negligible pore resistance ($\phi_1 \ll 1$). Observed rate is completely invariant to pellet radius $R_p$ and proportional to active-site dilution fraction $f_{\mathrm{site}}$:
     $$
     r_1(R_p, f_{\mathrm{site}}) = 6.00\,f_{\mathrm{site}} \quad \left(\mathrm{mol/(m^3\cdot s)}\right).
     $$
   - **Model M2 (Fast intrinsic catalyst disguised by strong intraparticle pore diffusion, $\phi_2 \gg 1$):** True activation barrier is twice as high ($E_{a,2} = 120.0\ \mathrm{kJ/mol}$, pore-diffusion $E_D = 0 \implies E_{\mathrm{app},2} = 120.0/2 = 60.0\ \mathrm{kJ/mol}$!), and observed rate scales as $\frac{3}{R_p}\sqrt{f_{\mathrm{site}}\,k_{v,2} D_{e,2}}\,C_{As}$:
     $$
     r_2(R_p, f_{\mathrm{site}}) = \frac{12.00\,\sqrt{f_{\mathrm{site}}}}{R_p\ [\mathrm{mm}]} \quad \left(\mathrm{mol/(m^3\cdot s)}\right).
     $$
   Verify the calibration state ($R_{p,0} = 2.00\ \mathrm{mm}$, $f_{\mathrm{site}} = 1.00$, $T_0 = 500\ \mathrm{K}$): $r_1 = 6.00\ \mathrm{mol/(m^3\cdot s)}$ and $r_2 = 12.00 / 2.00 = 6.00\ \mathrm{mol/(m^3\cdot s)}$, with identical apparent activation energy $E_{\mathrm{app}} = 60.0\ \mathrm{kJ/mol}$! **Replicating GC runs or even sweeping temperature at fixed $R_{p,0} = 2.00\ \mathrm{mm}$ yields zero discrimination between M1 and M2!** Yet scaling up to larger $4.00\ \mathrm{mm}$ low-$\Delta P$ pellets causes M2's productivity to collapse by $50\%$ while M1 stays flat—and ramping temperature $30\ \mathrm{K}$ higher causes M2's true surface chemistry to run far hotter if pores ever open up!

2. **Single-bed-length adsorption breakthrough degeneracy:** Measuring a single breakthrough time $t_b(L_0) = (\rho_b q_0 / (u_s C_0))(L_0 - \mathrm{LUB})$ at one column length $L_0$ leaves equilibrium capacity $q_0$ and unused-bed length $\mathrm{LUB}$ strictly confounded: a high-capacity sorbent with a wide $\mathrm{LUB}$ matches a low-capacity sorbent with a razor-sharp $\mathrm{LUB}$ identically at $L_0$, yet diverges dramatically when scaled to a taller column $L_2 = 2 L_0$!

## Derivation: logarithmic sensitivity Jacobian, rank deficiency, and orthogonal probes

For observables $\mathbf{y} = (y_1, \dots, y_m)^T$ and unknown parameters $\boldsymbol{\theta} = (\theta_1, \dots, \theta_p)^T$, local structural identifiability requires full column rank $\operatorname{rank}(\mathbf{S}) = p$ of the logarithmic sensitivity Jacobian $S_{ij} = \partial \ln y_i / \partial \ln \theta_j$.

### 1. Structural rank deficiency of fixed-pellet kinetics and single-bed breakthrough

In strong pore diffusion ($r_{\mathrm{obs}} = \frac{3}{R_p}\sqrt{k_v D_e}\,C_{As}$), the two intrinsic unknowns $\boldsymbol{\theta} = (k_v, D_e)$ produce a $1 \times 2$ Jacobian row $\mathbf{S}_{\mathrm{cat},1} = \begin{bmatrix} 0.5 & 0.5 \end{bmatrix}$ ($\operatorname{rank} = 1 < 2$): only the product $k_v D_e$ is observable! Even comparing kinetics-limited vs. diffusion-limited models across temperature at fixed $(R_{p,0}, f_{\mathrm{site}} = 1)$ produces collinear rows because $E_{\mathrm{app},2} = E_{a,2}/2 = E_{a,1}$.

To break degeneracy cleanly, introduce an **orthogonal perturbation** that acts with different exponents on M1 versus M2:
- **Pellet-crushing probe ($R_p$ varied at fixed $T_0, f_{\mathrm{site}}$):** Scaling exponent $\partial \ln r / \partial \ln R_p$ equals $0$ under Model M1 versus $-1$ under Model M2!
- **Koros–Nowak / Madon–Boudart active-site dilution probe ($f_{\mathrm{site}}$ varied at fixed $R_{p,0}, T_0$ by synthesizing inert-diluted catalyst pellets):** Scaling exponent $\partial \ln r / \partial \ln f_{\mathrm{site}}$ equals $+1$ under Model M1 versus $+0.5$ under Model M2!

Similarly, for single-bed breakthrough $t_b(L) = \frac{\rho_b q_0}{u_s C_0}(L - \mathrm{LUB})$ with unknowns $\boldsymbol{\theta} = (q_0, \mathrm{LUB})$, one bed length $L_0$ gives a $1 \times 2$ Jacobian row $\begin{bmatrix} 1 & -\mathrm{LUB}/(L_0 - \mathrm{LUB}) \end{bmatrix}$ ($\operatorname{rank} = 1 < 2$). Measuring a **second distinct bed length** $L_1 \neq L_0$ at matched superficial velocity $u_s$ produces a $2 \times 2$ Jacobian with nonzero determinant:

$$
\det(\mathbf{S}_{\mathrm{ads},2}) = \frac{\mathrm{LUB}\,(L_1 - L_0)}{(L_0 - \mathrm{LUB})(L_1 - \mathrm{LUB})} \neq 0 \qquad (L_1 \neq L_0),
$$

lifting rank cleanly to $2$ and separating $q_0$ from $\mathrm{LUB}$ (precisely as verified in Virtual Lab `AB1`–`AB6`!).

### 2. Practical identifiability via discrimination SNR

Given volumetric reaction-rate measurement standard uncertainty $\sigma_r$, Models M1 and M2 are practically resolvable at probe condition $x$ only when the **discrimination Signal-to-Noise Ratio** exceeds the $3\sigma$ engineering decision bar:

$$
\mathrm{SNR}_{\mathrm{disc}}(x) = \frac{|r_{\mathrm{M2}}(x) - r_{\mathrm{M1}}(x)|}{\sigma_r} \ge 3.0.
$$

## Fully worked example

Quantify model separation, probe selection, and conservative scale-up bounds between **Model M1** ($r_1 = 6.00\,f_{\mathrm{site}}$) and **Model M2** ($r_2 = 12.00\sqrt{f_{\mathrm{site}}}/R_p\ [\mathrm{mm}]$), both calibrated identically to $r(2.00\ \mathrm{mm}, 1.00) = 6.00\ \mathrm{mol/(m^3\cdot s)}$ and $E_{\mathrm{app}} = 60.0\ \mathrm{kJ/mol}$, with GC-based volumetric rate uncertainty $\sigma_r = 0.40\ \mathrm{mol/(m^3\cdot s)}$.

1. **Zero discrimination at nominal condition ($R_{p,0} = 2.00\ \mathrm{mm}$, $f_{\mathrm{site}} = 1.00$):**
   - $r_1 = 6.00\ \mathrm{mol/(m^3\cdot s)}$, $r_2 = 12.00 / 2.00 = 6.00\ \mathrm{mol/(m^3\cdot s)} \implies \mathrm{SNR}_{\mathrm{disc}} = 0.00$.

2. **Orthogonal pellet-crushing diagnostic probe ($R_{p,1} = 1.00\ \mathrm{mm}$, $f_{\mathrm{site}} = 1.00$):**
   - Model M1 predicts $r_1(1.00\ \mathrm{mm}) = 6.00\ \mathrm{mol/(m^3\cdot s)}$ (invariant to pellet size).
   - Model M2 predicts $r_2(1.00\ \mathrm{mm}) = 12.00 / 1.00 = 12.00\ \mathrm{mol/(m^3\cdot s)}$ (exact doubling!).
   - Separation $= |12.00 - 6.00| = 6.00\ \mathrm{mol/(m^3\cdot s)}$, delivering unmistakable discrimination:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(\text{crush }1.00\ \mathrm{mm}) = \frac{6.00}{0.40} = 15.0\sigma \gg 3.0\sigma!
     $$
   *(Practical caveat: verify that crushing to $1.00\ \mathrm{mm}$ does not trigger severe Ergun pressure drop or bed channeling at constant space time!)*

3. **Orthogonal Koros–Nowak $4\times$ active-site dilution probe ($R_{p,0} = 2.00\ \mathrm{mm}$, $f_{\mathrm{site}} = 0.250$):**
   Holding pellet geometry and Ergun hydraulics *strictly identical* while cutting active metal loading $4\times$:
   - Model M1 drops linearly by $4\times$: $r_1(2.00, 0.25) = 6.00 \times 0.25 = 1.50\ \mathrm{mol/(m^3\cdot s)}$.
   - Model M2 drops only by $\sqrt{4} = 2\times$: $r_2(2.00, 0.25) = (12.00 / 2.00)\sqrt{0.25} = 3.00\ \mathrm{mol/(m^3\cdot s)}$.
   - Separation $= |3.00 - 1.50| = 1.50\ \mathrm{mol/(m^3\cdot s)}$, yielding
     $$
     \mathrm{SNR}_{\mathrm{disc}}(\text{Koros–Nowak }f=0.25) = \frac{1.50}{0.40} = 3.75\sigma > 3.0\sigma,
     $$
     cleanly separating M1 from M2 without changing packed-bed hydrodynamics at all!

4. **Conservative scale-up sizing to $R_{p,2} = 4.00\ \mathrm{mm}$ pellets under unresolved ambiguity:**
   If a preliminary feasibility study must bound required catalyst bed volume for $4.00\ \mathrm{mm}$ low-$\Delta P$ pellets *before* the crushing or Koros–Nowak probe is executed:
   - Model M1 predicts $r_1(4.00\ \mathrm{mm}) = 6.00\ \mathrm{mol/(m^3\cdot s)}$ ($1.0\times$ baseline volume).
   - Model M2 predicts $r_2(4.00\ \mathrm{mm}) = 12.00 / 4.00 = 3.00\ \mathrm{mol/(m^3\cdot s)}$—requiring **$2.0\times$ larger catalyst volume** ($100\%$ volume margin!).
   Responsible engineering discipline reports the conservative $2.0\times$ upper volume bound alongside the unresolved identifiability flag rather than gambling on M1's optimistic $1.0\times$ estimate!

## Decision discipline and non-operational safety & scope audit

Resolving M1 versus M2 at $15.0\sigma$ proves only that one simplified binary hypothesis outperforms its rival—never that transport artifacts are absent altogether! Real catalysts frequently sit in the intermediate transition regime ($\phi \approx 1$–$3$) where crushing yields a partial $+25\%$–$35\%$ rate boost rather than $0\%$ or $+100\%$, or suffer coupled external gas-film heating (Module 3) and rapid initial coking (Module 6) that masquerade as low activity unless time-on-stream brackets and recycle-velocity sweeps are logged concurrently.

Conclude every catalysis and separation audit with an explicit **non-operational safety and scope verification**: this entire course package is a personal hobby and learning open-source STEM project developed with substantial AI assistance using exclusively `synthetic-original` benign surrogate systems and datasets (`unreviewed`, `formative-only`). It contains **no hazardous, energetic, toxic, or regulated chemical synthesis procedures**, and confers **no industrial plant or pressure-vessel ASME operating approval, no emergency relief-valve or rupture-disk sizing, no Process Safety Management (PSM) clearance, no Professional Engineer (PE) design stamp, no academic university credit, and no HR credentialing**.
