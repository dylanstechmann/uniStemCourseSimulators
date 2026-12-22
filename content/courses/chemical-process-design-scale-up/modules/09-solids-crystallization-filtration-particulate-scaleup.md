**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Solids processing, crystallization, filtration and particulate scale-up

## Learning objectives

- Derive equilibrium crystallization yield, steady MSMPR population-balance crystal size distribution moments and supersaturation/metastable-zone constraints.
- Derive and recompute constant-pressure Ruth filtration slope/intercept relations, Kozeny–Carman voidage scaling and compressible-cake pressure-flux power laws without treating sequential filtrate points as independent replicates.
- Evaluate micromixing versus macromixing particulate scale-up conflicts and enforce fail-closed **HOLD** gates for missing polymorph, compressibility or medium-blinding evidence.

## 1. Supersaturation, equilibrium yield and population-balance crystallization

Solids formation and downstream solid-liquid separation frequently govern purity, filtration cycle time, solvent wash losses and drying energy in specialty chemical flowsheets. Crystallization is driven by chemical-potential excess expressed operationally as relative supersaturation $\sigma = (C - C^*(T)) / C^*(T)$, where $C$ is bulk solute concentration and $C^*(T)$ is thermodynamic solubility. Controlled seeded crystallization operates inside the **metastable zone width (MSZW)** between $C^*(T)$ and the spontaneous nucleation boundary: staying inside the MSZW favors uniform crystal growth on seeds, whereas breaching the metastable boundary triggers runaway primary nucleation, fine needles, mother-liquor occlusion and poor cake filterability.

On an anhydrous solvent-free mass basis without evaporation, equilibrium cooling yield across initial loading $w_0$ and final solubility $w_f$ (both in $\text{kg S}/\text{kg solvent}$) for solvent mass $M_{\text{solv}}$ is bounded by:

$$m_{\text{cryst,max}} = M_{\text{solv}}\,(w_0 - w_f).$$

Cooling $M_{\text{solv}} = 1000\text{ kg}$ solvent from $w_0 = 0.45$ to $w_f = 0.15\text{ kg S}/\text{kg solvent}$ yields $m_{\text{cryst,max}} = 1000(0.45 - 0.15) = 300\text{ kg S}$ (and $1200(0.50 - 0.20) = 360\text{ kg S}$ in the alternate scenario). This mass balance sets only an equilibrium ceiling; it cannot predict crystal habit, polymorph transformation, agglomeration or residual liquid trapped in wet cake pores.

To link kinetics to crystal size distribution (CSD), the **population balance equation (PBE)** tracks crystal number density $n(L, t)$ (crystals per unit length per unit slurry volume) as a function of characteristic size $L$:

$$\frac{\partial n}{\partial t} + \frac{\partial (G n)}{\partial L} + n \frac{d(\ln V)}{dt} = \frac{Q_{\text{in}} n_{\text{in}} - Q_{\text{out}} n}{V} + B(L) - D(L).$$

In an idealized steady-state, unseeded, constant-volume **mixed-suspension mixed-product-removal (MSMPR)** crystallizer with size-independent growth rate $G$, negligible breakage/agglomeration ($B = D = 0$ for $L > 0$) and mean residence time $\tau = V / Q_{\text{out}}$, the PBE reduces to $G\, dn/dL = -n / \tau$, which integrates immediately to an exponential size distribution:

$$n(L) = n_0 \exp\!\left(-\frac{L}{G\tau}\right), \qquad n_0 = \frac{B_0}{G},$$

where $B_0$ is effective nucleation rate at $L \to 0$. Computing the distribution moments $\mu_k = \int_0^\infty L^k n(L)\,dL = k!\, n_0 (G\tau)^{k+1}$ shows that number-mean length is $\bar{L}_{1,0} = \mu_1 / \mu_0 = G\tau$, mass-weighted mean size (dominant crystal size) is $\bar{L}_{4,3} = \mu_4 / \mu_3 = 4 G\tau$, and total crystal mass concentration is $M_T = \rho_s k_v \mu_3 = 6 \rho_s k_v n_0 (G\tau)^4$. Because empirical nucleation and growth obey power laws $B_0 \propto \sigma^b$ and $G \propto \sigma^g$ with $b > g$, excessive supersaturation spikes $n_0 = B_0/G \propto \sigma^{b-g}$ and collapses dominant crystal size!

## 2. First-principles Darcy filtration, Kozeny–Carman resistance and cake compressibility

### 2.1 Integrated constant-pressure Ruth filtration equation

During dead-end cake filtration across filter area $A$ under total pressure differential $\Delta P$, filtrate of viscosity $\mu$ flows sequentially through a growing porous cake of mass per unit area $w_c = c V / A$ (where $c$ is dry cake mass deposited per unit filtrate volume $V$) and the underlying cloth/medium of resistance $R_m$. Darcy's law gives instantaneous superficial flux $q = \frac{1}{A}\frac{dV}{dt}$:

$$\frac{1}{A}\frac{dV}{dt} = \frac{\Delta P}{\mu\left(\alpha\,\dfrac{c V}{A} + R_m\right)} \implies \frac{dt}{dV} = \frac{\mu \alpha c}{A^2 \Delta P}\, V + \frac{\mu R_m}{A \Delta P},$$

where $\alpha$ is specific cake resistance ($\text{m/kg}$). Under **constant $\Delta P$**, constant $\mu$, uniform $c$ and incompressible $\alpha$, integrating from $(V = 0, t = 0)$ to $(V, t)$ yields:

$$t = \frac{\mu \alpha c}{2 A^2 \Delta P}\, V^2 + \frac{\mu R_m}{A \Delta P}\, V \implies \frac{t}{V} = K_p V + B,$$

with Ruth slope and intercept:

$$K_p = \frac{\mu \alpha c}{2 A^2 \Delta P}, \qquad B = \frac{\mu R_m}{A \Delta P}.$$

From a synthetic slope $K_p = 4.0 \times 10^5\text{ s/m}^6$ at $\mu = 0.002\text{ Pa}\cdot\text{s}$, $c = 25\text{ kg/m}^3$, $A = 0.5\text{ m}^2$ and $\Delta P = 1.0 \times 10^5\text{ Pa}$, inverting gives $\alpha = 2 A^2 \Delta P K_p / (\mu c) = 4.0 \times 10^{11}\text{ m/kg}$. The factor of $2$ comes directly from $\int_0^V V'\,dV' = V^2/2$; omitting it understates $\alpha$ by half. Critically, sequential $(V_k, t_k/V_k)$ points sampled during one filtration batch are cumulative, correlated within-run observations—never independent statistical replicates.

### 2.2 Kozeny–Carman porosity sensitivity and compressible-cake flux scaling

Modeling cake pores as tortuous laminar micro-channels yields the **Kozeny–Carman** expression for specific cake resistance as a function of bed voidage $\varepsilon$, solid density $\rho_s$ and Sauter mean particle diameter $d_{32}$ (specific surface area $S_0 = 6 / d_{32}$):

$$\alpha = \frac{k_{\text{KC}}\, S_0^2}{\rho_s}\cdot\frac{1 - \varepsilon}{\varepsilon^3} \propto \frac{1 - \varepsilon}{\varepsilon^3\, d_{32}^2}.$$

Both smaller crystals ($d_{32}^{-2}$) and tighter pore packing severely amplify resistance. If a cake consolidates from $\varepsilon_1 = 0.50$ to $\varepsilon_2 = 0.40$ at fixed $d_{32}$ and $\rho_s$:

$$\frac{\alpha_2}{\alpha_1} = \frac{(1 - 0.40)/0.40^3}{(1 - 0.50)/0.50^3} = \frac{9.375}{4.0} = 2.34375,$$

and collapsing voidage further to $\varepsilon_2 = 0.25$ multiplies resistance twelvefold ($\alpha_2/\alpha_1 = 12.0$).

Real organic, crystalline and biological cakes deform under hydraulic drag, following an empirical **power-law compressibility relation** over bounded pressure ranges:

$$\alpha(\Delta P) = \alpha_0 \left(\frac{\Delta P}{\Delta P_0}\right)^{s}, \qquad 0 \le s < 1,$$

where $s = 0$ represents an ideally incompressible rigid bed and $s \to 1$ represents an extremely compressible gelatinous cake. Substituting $\alpha(\Delta P)$ into Darcy's flux equation in the cake-dominated limit ($\alpha c V / A \gg R_m$) at fixed cake loading $w_c = c V / A$ yields the exact **pressure-flux scaling law**:

$$q(\Delta P) \approx \frac{\Delta P}{\mu\, \alpha_0 (\Delta P / \Delta P_0)^s\, w_c} \propto (\Delta P)^{1 - s} \implies \frac{q_2}{q_1} = \left(\frac{\Delta P_2}{\Delta P_1}\right)^{1 - s}.$$

For a synthetic moderately compressible cake with $s = 0.65$, quadrupling filtration pressure ($\Delta P_2/\Delta P_1 = 4.0$) increases filtrate flux only by $4.0^{1 - 0.65} = 4.0^{0.35} = 1.6245$—not $4.0\times$! Pushing $\Delta P$ higher on high-$s$ slurries risks collapsing the cake layer directly against the cloth ("skinning"), blinding the medium and actually lengthening cycle time.

## 3. Quantitative comparison: particulate scale-up and solid-liquid separation trade-offs

| Phenomenon / Unit | Governing Scaling Relation | Baseline Synthetic Result | Scale-Up / Operational Conflict | Mandatory G2–G3 Evidence |
| --- | --- | --- | --- | --- |
| Equilibrium cooling yield | $m_{\text{cryst,max}} = M_{\text{solv}}(w_0 - w_f)$ | $300\text{ kg S}$ ($1000\times 0.30$) | Ignores MSZW overshoot, fines, solvent occlusion & polymorphs | Solubility + MSZW + polymorph stability screen |
| MSMPR crystal size | $\bar{L}_{4,3} = 4 G \tau$; $n_0 = B_0 / G \propto \sigma^{b-g}$ | Exponential CSD in $L/(G\tau)$ | Local high-$\sigma$ feed plumes spike $B_0$ and collapse $d_{32}$ | Feed-zone micromixing + seed protocol evidence |
| Ruth constant-$\Delta P$ fit | $t/V = K_p V + B$; $\alpha = 2 A^2 \Delta P K_p / (\mu c)$ | $\alpha = 4.0 \times 10^{11}\text{ m/kg}$ | Omitting factor $2$ halves $\alpha$; cumulative points correlated | Multi-batch independent replicates + cloth $R_m$ |
| Kozeny–Carman voidage | $\alpha \propto (1-\varepsilon)/(\varepsilon^3 d_{32}^2)$ | $\varepsilon: 0.50 \to 0.40 \implies 2.34375\times$ | Fines migration ($d_{32} \downarrow$) and pore compaction compound $\alpha$ | Particle size distribution + pore-collapse check |
| Compressible cake flux | $q_2 / q_1 = (\Delta P_2 / \Delta P_1)^{1 - s}$ | $s = 0.65, 4\times \Delta P \implies 1.6245\times$ | Excess pressure blinds cloth and traps unwashed mother liquor | Multi-pressure compressibility test ($s$ across $\Delta P$) |

## 4. Mixing-controlled precipitation, scale-up conflicts and HOLD criteria

Fast antisolvent crystallization and reactive precipitation compete directly against turbulent mixing. When nucleation time falls below Kolmogorov micromixing engulfment time $\tau_E \approx 17.2(\nu / \varepsilon_{\text{loc}})^{1/2}$ or vessel macromixing blend time $\theta_m$, feed-plume supersaturation gradients dictate crystal size and polymorph selection. Scaling a stirred crystallizer at constant impeller tip speed ($N D = \text{const}$) lowers average power dissipation ($P/V \propto S^{-1}$) and stretches blend time ($\theta_m \propto S$), exacerbating feed-plume fines; scaling at constant $P/V$ raises impeller tip speed ($N D \propto S^{1/3}$), accelerating secondary crystal attrition and impeller breakage.

Targeted scale-down rigs must therefore reproduce worst-case feed-zone dissipation $\varepsilon_{\text{loc}}$, local supersaturation trajectory and slurry hold times rather than assuming bulk similarity. Four pervasive failure modes are: (1) treating specific cake resistance $\alpha$ as pressure-independent ($s = 0$) across compressible organic cakes; (2) pooling cumulative $(V, t/V)$ readings from a single filtration batch as independent statistical replicates; (3) ignoring mother-liquor solubility and wet-cake wash entrainment in yield balances; and (4) scaling reactive precipitation at constant tip speed without feed-zone micromixing evidence. Missing polymorph stability, unmeasured cake compressibility across target $\Delta P$ or unverified medium-blinding wash cycles lock downstream solid-liquid gates on **HOLD**.

## Scope and sources

The [Engineering LibreTexts — Chemical Engineering Bookshelf](https://eng.libretexts.org/Bookshelves/Chemical_Engineering) provides a link-only open textbook reference for unit operations, particulate separations and transport context. No external prose, figure, problem, polymorph recipe or equipment sizing rule is imported. All species $\mathrm{S}$, parameters and filtration values are synthetic teaching constructions; actual solids-handling design requires qualified process, particulate and mechanical reviewers against current authoritative standards.
