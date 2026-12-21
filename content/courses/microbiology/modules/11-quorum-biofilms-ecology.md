# Quorum Sensing, Biofilm Reaction-Diffusion, and Resource Competition

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Autoinducer Accumulation, Diffusion Sensing, and Quorum Feedback

Microbes coordinate population-level traits—such as bioluminescence, extracellular polymeric substance (EPS) matrix secretion, motility transitions, and natural competence—by producing and sensing diffusible **autoinducer** signals (acyl-homoserine lactones in many Gram-negative bacteria, processed oligopeptides in Gram-positive bacteria, and furanosyl borate diester AI-2 across taxa). In a well-mixed compartment containing cell density $X$ ($\text{cells/L}$) where each cell secretes autoinducer at specific rate $k_p$ ($\text{mol}/(\text{cell}\cdot\text{h})$) while hydraulic flushing, diffusive escape, and abiotic hydrolysis (such as alkaline lactonolysis) clear signal at combined first-order rate $\gamma_A$ ($\text{h}^{-1}$):

$$\frac{d[A]}{dt} = k_p\,X - \gamma_A\,[A] \quad \Longrightarrow \quad [A]^* = \frac{k_p\,X}{\gamma_A}.$$

Defining receptor activation threshold $K_A$ sets a critical switching density $X_{\text{crit}} = \gamma_A K_A / k_p$. Crucially, $[A]^*$ responds identically to increasing cell density $X$ or decreasing external clearance $\gamma_A$: a single isolated bacterium trapped inside a tight dead-end pore ($\gamma_A \to 0$) can trigger the exact same circuit as a dense planktonic swarm! This physical duality unifies **quorum sensing** (density measurement) and **diffusion sensing** (mass-transfer confinement sensing).

Furthermore, canonical circuits such as LuxI/LuxR couple signal sensing to positive autoinduction: $k_p([A]) = k_0 + k_{\max}\frac{[A]^n}{K_A^n + [A]^n}$. When Hill cooperativity $n \ge 2$ and synthesis gain $k_{\max}/k_0$ is sufficiently large, plotting production $X\,k_p([A])$ against linear loss $\gamma_A [A]$ yields three intersections—two stable fixed points (low "OFF" and high "ON") separated by an unstable saddle—creating **hysteresis (bistability)** that locks the population decisively into collective expression once $X$ crosses the upper saddle-node threshold.

## 2. First-Principles Derivation: Biofilm Reaction-Diffusion, Thiele Modulus $\phi$, and Effectiveness Factor $\eta$

Within surface-attached biofilms, cells embedded at biomass density $X_f$ ($\text{kg/m}^3$) inside hydrated EPS consume diffusing solutes (such as dissolved $\text{O}_2$ or glucose) faster than Fickian diffusion can replenish deep interior layers. Model a planar biofilm slab of thickness $L_b$ attached to an impermeable substratum at $z = L_b$ and exposed to constant surface solute concentration $S(0) = S_0$ ($\text{kg/m}^3$) at $z = 0$, with effective biofilm diffusivity $D_e$ ($\text{m}^2/\text{s}$).

### 2.1 Zero-Order Penetration Depth ($L_{\text{crit}}$) and Zero-Order Thiele Modulus ($\phi_0$)

Whenever $S \gg K_s$ across the active oxic zone, volumetric consumption is constant ($R_v = q_{\max}\,X_f$ in $\text{kg}/(\text{m}^3\cdot\text{s})$). Balancing Fickian diffusive flux $J = -D_e \frac{dS}{dz}$ against local reaction ($-\frac{dJ}{dz} = R_v$) yields the 1D steady-state reaction-diffusion ODE:

$$D_e\,\frac{d^2 S}{dz^2} = R_v.$$

**Case 1: Fully penetrated biofilm ($S(L_b) \ge 0$).** Impose the zero-flux substratum condition $\left.\frac{dS}{dz}\right|_{z = L_b} = 0$ and surface condition $S(0) = S_0$. Integrating once gives $\frac{dS}{dz} = \frac{R_v}{D_e}(z - L_b)$, and integrating a second time gives the exact parabolic profile:

$$S(z) = S_0 - \frac{R_v}{D_e}\!\left(L_b\,z - \frac{z^2}{2}\right).$$

Evaluating at the substratum ($z = L_b$) gives $S(L_b) = S_0 - \frac{R_v L_b^2}{2 D_e}$. Setting $S(L_b) = 0$ defines the **critical penetration depth** $L_{\text{crit}}$ beyond which the solute depletes completely before reaching the base:

$$L_{\text{crit}} = \sqrt{\frac{2\,D_e\,S_0}{R_v}} = \sqrt{\frac{2\,D_e\,S_0}{q_{\max}\,X_f}} \quad [\text{m}].$$

**Case 2: Partially penetrated biofilm ($L_b > L_{\text{crit}}$).** Because concentration cannot turn negative, substrate vanishes at the moving free boundary $z = L_{\text{crit}}$ where both $S(L_{\text{crit}}) = 0$ and $\left.\frac{dS}{dz}\right|_{z = L_{\text{crit}}} = 0$, leaving a completely starved/anoxic inactive layer spanning $L_{\text{crit}} < z \le L_b$.

Now normalize depth $\xi = z / L_b$ and concentration $u = S / S_0$ to expose the dimensionless zero-order **Thiele modulus** $\phi_0$:

$$\phi_0 \equiv L_b\,\sqrt{\frac{R_v}{2\,D_e\,S_0}} = \frac{L_b}{L_{\text{crit}}}.$$

Compare actual areal substrate flux entering the biofilm surface $J_{\text{obs}} = -D_e \left.\frac{dS}{dz}\right|_{z = 0}$ against the maximum reaction-limited areal flux $J_{\max} = R_v L_b$ (what the slab would consume if diffusion were infinitely fast). Their ratio defines the **biofilm effectiveness factor** $\eta$:

$$\eta = \frac{J_{\text{obs}}}{R_v\,L_b} = \begin{cases} 1, & \phi_0 \le 1 \quad (L_b \le L_{\text{crit}}), \\ \dfrac{L_{\text{crit}}}{L_b} = \dfrac{1}{\phi_0}, & \phi_0 > 1 \quad (L_b > L_{\text{crit}}). \end{cases}$$

### 2.2 First-Order Reaction-Diffusion Analogue ($\phi_1$)

When bulk concentration is low ($S_0 \ll K_s$), local uptake is first-order: $R_v(S) = k_1 S$ with $k_1 = q_{\max} X_f / K_s$ ($\text{s}^{-1}$). The governing ODE $D_e \frac{d^2 S}{dz^2} = k_1 S$ with $S(0) = S_0$ and $S'(L_b) = 0$ integrates to hyperbolic cosines controlled by the first-order **Thiele modulus** $\phi_1 = L_b\sqrt{k_1 / D_e}$:

$$S(z) = S_0\,\frac{\cosh\!\bigl(\phi_1(1 - z/L_b)\bigr)}{\cosh\phi_1}, \qquad \eta_1 = \frac{-D_e\,S'(0)}{k_1 S_0 L_b} = \frac{\tanh\phi_1}{\phi_1}.$$

Notice the universal physical unity: in the reaction-limited limit ($\phi \ll 1$), both zero-order and first-order effectiveness factors approach $\eta \to 1$; in the strongly diffusion-limited limit ($\phi \gg 1$), both decay identically as $\eta \sim 1/\phi$! Inside thick biofilms ($L_b > L_{\text{crit}}$), starved anoxic cells enter dormant low-metabolism states that transiently survive antimicrobials targeting active division or aerobic respiration (**phenotypic tolerance**), without carrying any heritable resistance mutation.

## 3. Chemostat Resource Competition, Tilman's $R^*$ Crossover, and Lotka–Volterra Coexistence

When two microbial strains compete in a single-substrate well-mixed chemostat at constant dilution rate $D$, each strain $i$ requires a break-even substrate concentration $R^*_i(D)$ to balance washout ($\mu_i(R^*_i) = D$):

$$R^*_i(D) = \frac{K_{s,i}\,D}{\mu_{\max,i} - D} \qquad (0 < D < \mu_{\max,i}).$$

Whichever strain achieves the strictly lower break-even concentration ($R^*_2 < R^*_1$) draws reactor substrate down to $R^*_2$, forcing $\mu_1(R^*_2) < D$ and competitively excluding Strain 1 (**Tilman's $R^*$ rule**).

However, microbial species routinely exhibit a kinetic trade-off between **gleaners** (low $K_s$, high nutrient affinity, modest $\mu_{\max}$) and **opportunists** (high $\mu_{\max}$, weaker affinity / higher $K_s$). Which strain wins depends explicitly on dilution rate $D$! Setting $R^*_1(D) = R^*_2(D)$ for $D > 0$ cancels $D$ directly and yields the exact **crossover dilution rate** $D_{\text{cross}}$:

$$\frac{K_{s,1}}{\mu_{\max,1} - D_{\text{cross}}} = \frac{K_{s,2}}{\mu_{\max,2} - D_{\text{cross}}} \quad \Longrightarrow \quad D_{\text{cross}} = \frac{K_{s,1}\,\mu_{\max,2} - K_{s,2}\,\mu_{\max,1}}{K_{s,1} - K_{s,2}}.$$

Provided $0 < D_{\text{cross}} < \min(\mu_{\max,1}, \mu_{\max,2})$ (which holds whenever $\mu_{\max,1} > \mu_{\max,2}$ and $K_{s,1}/\mu_{\max,1} > K_{s,2}/\mu_{\max,2}$, meaning the gleaner has a steeper initial affinity slope $\mu_{\max}/K_s$), the gleaner dominates at all $D < D_{\text{cross}}$ while the opportunist dominates at all $D > D_{\text{cross}}$.

More generally, in phenomenological two-species Lotka–Volterra competition $\frac{dN_i}{dt} = r_i N_i\!\left(1 - \frac{N_i + \alpha_{ij} N_j}{K_i}\right)$, stable coexistence requires both species to inhibit themselves more strongly than they inhibit their competitor ($\alpha_{12} < K_1/K_2$ and $\alpha_{21} < K_2/K_1$). In mechanistic chemostats, breaking single-resource competitive exclusion therefore demands at least two distinct limiting resources (with each species specialized on a different resource), cross-feeding/syntrophy, spatial attachment niches, or temporal dilution pulsing.

## 4. Quantitative Scaling and Regime Comparison

The table compares biofilm transport regimes and ecological competition outcomes across dimensionless Thiele and dilution scales:

| Transport or Ecological Regime | Governing Dimensionless Metric | Penetration / Effectiveness | Steady-State Outcome |
| --- | --- | --- | --- |
| Thin reaction-limited biofilm | $\phi_0 = L_b/L_{\text{crit}} = 0.50$ | $100\%$ oxic, $\eta = 1.00$ | Uniform metabolic activity across entire depth |
| Critical onset of anoxia | $\phi_0 = 1.00$ ($L_b = L_{\text{crit}}$) | $S(L_b) = 0$, $\eta = 1.00$ | Anoxia begins exactly at substratum interface |
| Deep diffusion-limited biofilm | $\phi_0 = 3.00$ ($L_b = 3 L_{\text{crit}}$) | Inner $67\%$ anoxic, $\eta = 0.333$ | Phenotypic dormancy tolerance in anoxic core |
| First-order thin vs. thick film | $\phi_1 = 0.5$ vs. $\phi_1 = 4.0$ | $\eta_1 = 0.924$ vs. $0.250$ | Smooth exponential decay toward $\eta_1 \sim 1/\phi_1$ |
| Chemostat low-dilution regime | $D < D_{\text{cross}}$ | $R^*_{\text{gleaner}} < R^*_{\text{opportunist}}$ | Gleaner excludes opportunist via high $\mu_{\max}/K_s$ |
| Chemostat high-dilution regime | $D_{\text{cross}} < D < D_{c,\text{opp}}$ | $R^*_{\text{opportunist}} < R^*_{\text{gleaner}}$ | Opportunist excludes gleaner via higher $\mu_{\max}$ |

## 5. Worked Example: Biofilm Penetration, Effectiveness Factor, and $R^*$ Crossover

Consider a synthetic aerobic biofilm with $D_e = 8.00 \times 10^{-10}\text{ m}^2/\text{s}$, surface oxygen concentration $S_0 = 8.00 \times 10^{-3}\text{ kg/m}^3$, and volumetric uptake $q_{\max} X_f = 4.00 \times 10^{-3}\text{ kg}/(\text{m}^3\cdot\text{s})$:

1. **Critical oxygen penetration depth and Thiele modulus:**
   $$L_{\text{crit}} = \sqrt{\frac{2 \times 8.00 \times 10^{-10} \times 8.00 \times 10^{-3}}{4.00 \times 10^{-3}}} = \sqrt{3.20 \times 10^{-9}} = 5.657 \times 10^{-5}\text{ m} = 56.6\ \mu\text{m}.$$
   For a biofilm slab of thickness $L_b = 150\ \mu\text{m}$, the zero-order Thiele modulus is $\phi_0 = 150 / 56.57 = 2.65$, giving effectiveness factor $\eta = 1 / 2.65 = 0.377$ and leaving the deepest $93.4\ \mu\text{m}$ anoxic.
2. **Chemostat $R^*$ competition and crossover dilution:** Compare Opportunist Strain 1 ($\mu_{\max,1} = 0.750\text{ h}^{-1}, K_{s,1} = 0.080\text{ g/L}$) and Gleaner Strain 2 ($\mu_{\max,2} = 0.500\text{ h}^{-1}, K_{s,2} = 0.025\text{ g/L}$) at $D = 0.250\text{ h}^{-1}$:
   $$R^*_1 = \frac{0.080 \times 0.250}{0.750 - 0.250} = 0.0400\text{ g/L}, \qquad R^*_2 = \frac{0.025 \times 0.250}{0.500 - 0.250} = 0.0250\text{ g/L},$$
   so Strain 2 excludes Strain 1 at $D = 0.250\text{ h}^{-1}$ despite its lower $\mu_{\max}$. Their exact crossover dilution rate is:
   $$D_{\text{cross}} = \frac{0.080(0.500) - 0.025(0.750)}{0.080 - 0.025} = \frac{0.0400 - 0.01875}{0.055} = 0.3864\text{ h}^{-1},$$
   above which Strain 1 takes over!

## 6. Model Breakdown and Experimental Confounders

One-dimensional biofilm equations, well-mixed autoinducer ODEs, and $R^*$ exclusion theory encounter five common experimental confounders:

- **External liquid boundary-layer resistance:** Bulk flow velocity sets a hydrodynamic concentration boundary layer of thickness $\delta_{\text{bl}}$ above the biofilm. Mass-transfer resistance ($k_c = D_w / \delta_{\text{bl}}$) depresses true surface concentration $S_{\text{surf}}$ well below bulk $S_{\text{bulk}}$, shrinking true $L_{\text{crit}}$ and confounding estimates of internal $D_e/R_v$ unless flow shear is varied independently.
- **3D mushroom-and-channel biofilm heterogeneity:** Real biofilms are rarely uniform flat slabs; interstitial water channels allow convective micro-advection deep into aggregates, while spatial variation in EPS density and dead biomass makes $D_e$ and $X_f$ depth-dependent.
- **Smooth Monod transition and stratified secondary metabolism:** Real uptake transitions smoothly from zero-order to first-order around $S \sim K_s$; moreover, once oxygen drops to zero at $L_{\text{crit}}$, facultative bacteria switch to fermentation or denitrification, altering local $\text{pH}$ and secreting inhibitory organic acids.
- **Quorum signal quenching and spatial micro-gradients:** Alkaline $\text{pH}$, quorum-quenching lactonases from competing taxa, and sorption into hydrophobic EPS all raise effective signal loss $\gamma_A$ unpredictably relative to hydraulic dilution alone.
- **Non-equilibrium coexistence violating static $R^*$ exclusion:** Periodic dilution fluctuations (storage effect), secreted cross-feeding metabolites (acetate overflow supporting a secondary specialist), phage predation ("kill-the-winner"), and wall attachment routinely allow multiple strains to coexist on one nominal inlet carbon source.

## 7. Scope Boundaries

All autoinducer rates, biofilm Thiele moduli, penetration depths, and competition equilibria above are synthetic quantitative models. Clinical medical-device biofilm treatment, patient infection therapy, antifouling biocide registration, and wet-lab pathogen biofilm culturing are strictly excluded from this course.
