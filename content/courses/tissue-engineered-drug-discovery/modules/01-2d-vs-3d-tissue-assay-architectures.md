# 2D Monolayer vs. 3D Tissue-Engineered Assay Architectures and Microphysiological Relevance

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Geometric Scaling: Surface-to-Volume Ratios and Media Dilution

Conventional multi-well tissue culture grows cells as flat two-dimensional (2D) monolayers submerged beneath a millimeter-scale liquid column, whereas parenchymal tissues in vivo organize cells in dense three-dimensional (3D) architectures perfused by closely spaced microvessels. To compare how geometric dilution alters soluble signaling and compound exposure, define the cell-volume fraction $\phi_c = V_{\text{cells}} / V_{\text{total}}$ and the media-to-cell volume ratio:

$$r_{m/c} = \frac{V_{\text{media}}}{V_{\text{cells}}} = \frac{h_{\text{media}}}{\theta_c\,h_{\text{cell}}},$$

where $h_{\text{media}}$ is the supernatant fluid depth in a 2D well, $h_{\text{cell}}$ is effective monolayer thickness, and $\theta_c$ is surface confluency. In a standard 96-well monolayer ($h_{\text{media}} \approx 3.0\text{ mm}$, $h_{\text{cell}} \approx 10\ \mu\text{m}$, $\theta_c = 0.90$), $r_{m/c} \approx 333$, meaning the extracellular fluid pool is more than two orders of magnitude larger than the cellular volume. By contrast, native hepatic or myocardial parenchyma maintains interstitial fluid fractions near $0.15\text{–}0.25$ ($r_{m/c} \approx 0.25\text{–}0.60$).

This dilution shift strongly governs endogenous paracrine conditioning. If $N_c$ cells secrete a soluble factor at constant per-cell rate $q_{\text{sec}}$ ($\text{mol}\cdot\text{cell}^{-1}\cdot\text{s}^{-1}$) with negligible degradation over short interval $\Delta t$, the bulk concentration rise is:

$$\Delta C = \frac{N_c\,q_{\text{sec}}\,\Delta t}{V_{\text{media}}} = \frac{q_{\text{sec}}\,\Delta t}{v_c\,r_{m/c}},$$

where $v_c = V_{\text{cells}}/N_c$ is single-cell volume. Reducing $r_{m/c}$ by $100\times$ in a 3D microphysiological chamber amplifies autocrine/paracrine factor accumulation by $100\times$ over the same incubation window.

## 2. Cell-to-Media Depletion and Apparent Receptor Occupancy

In compound-screening assays, high-affinity ligands or avidly metabolized substrates can be depleted by cellular uptake or non-specific binding when total ligand moles $M_{\text{tot}} = C_0 V_{\text{media}}$ do not vastly exceed total cellular binding sites $B_{\text{tot}} = N_c R_{\text{cell}} / N_A$. Let $C_{\text{free}}$ denote unbound extracellular concentration after partitioning at equilibrium receptor dissociation constant $K_d$. Mass conservation across free and receptor-bound pools yields:

$$C_{\text{tot}} = C_{\text{free}} + \frac{B_{\text{conc}}\,C_{\text{free}}}{K_d + C_{\text{free}}}, \qquad B_{\text{conc}} = \frac{N_c\,R_{\text{cell}}}{N_A\,V_{\text{media}}}.$$

When $B_{\text{conc}} \ll K_d$, ligand depletion is negligible ($C_{\text{free}} \approx C_{\text{tot}}$) and fractional receptor occupancy follows the classical Langmuir–Hill expression $\theta = C_{\text{tot}} / (K_d + C_{\text{tot}})$. When compact 3D tissue chambers shrink $V_{\text{media}}$ so that $B_{\text{conc}}$ approaches or exceeds $K_d$, nominal dosing concentrations overestimate true $C_{\text{free}}$, shifting apparent $EC_{50}$ upward unless free concentration is solved explicitly via the quadratic depletion balance:

$$C_{\text{free}} = \frac{1}{2}\left[(C_{\text{tot}} - K_d - B_{\text{conc}}) + \sqrt{(C_{\text{tot}} - K_d - B_{\text{conc}})^2 + 4\,K_d\,C_{\text{tot}}}\right].$$

## 3. Diffusive Access vs. Phenotypic Polarity

Moving from 2D monolayers to 3D extracellular-matrix (ECM) constructs restores apicobasal polarity, cell–cell junctional complexes, and integrin-mediated mechanotransduction, but introduces a diffusive path length $L$ that is absent in well-mixed 2D monolayers. Thus, tissue-engineered assay design balances three competing geometric objectives: minimizing $r_{m/c}$ to preserve physiological paracrine signaling, keeping $V_{\text{media}}$ large enough (or perfused rapidly enough) to avoid severe ligand depletion, and keeping tissue thickness $L$ within oxygen diffusion limits.

## 4. First-Principles Derivation: Spheroid Surface-to-Volume Scaling, Necrotic-Core Radius, and Dilution Distortion

### 4.1 2D Monolayer vs. 3D Spheroid Surface-to-Volume ($3/R$) Scaling

Compare the nutrient-exchange surface area $A_{\text{ex}}$ available per unit cellular volume $V_{\text{cells}}$ across a flat 2D monolayer and a compact 3D multicellular spheroid of radius $R$ and cell-packing fraction $\phi_c$. In a confluent 2D monolayer of footprint area $A_w$ and cell height $h_{\text{cell}}$, only the apical surface faces the bulk supernatant:

$$\left(\frac{A_{\text{ex}}}{V_{\text{cells}}}\right)_{\text{2D}} = \frac{\theta_c\,A_w}{\theta_c\,A_w\,h_{\text{cell}}} = \frac{1}{h_{\text{cell}}}.$$

For a typical epithelial monolayer ($h_{\text{cell}} = 10\ \mu\text{m}$), $(A_{\text{ex}}/V_{\text{cells}})_{\text{2D}} = 1.0 \times 10^5\text{ m}^{-1}$ regardless of well size. By contrast, a 3D spheroid of radius $R$ exposes exterior area $A_{\text{sph}} = 4\pi R^2$ around total spheroid volume $V_{\text{sph}} = \frac{4}{3}\pi R^3$ containing cellular volume $V_{\text{cells}} = \phi_c V_{\text{sph}}$. Its geometric surface-to-volume ratio decays inversely with radius:

$$\left(\frac{A_{\text{ex}}}{V_{\text{sph}}}\right)_{\text{3D}} = \frac{4\pi R^2}{\frac{4}{3}\pi R^3} = \frac{3}{R}, \qquad \left(\frac{A_{\text{ex}}}{V_{\text{cells}}}\right)_{\text{3D}} = \frac{3}{\phi_c\,R}.$$

At $R = 300\ \mu\text{m}$ and $\phi_c = 0.75$, $(A_{\text{ex}}/V_{\text{cells}})_{\text{3D}} = 1.33 \times 10^4\text{ m}^{-1}$—a $7.5$-fold contraction in specific exchange area relative to a 2D monolayer! Because total metabolic demand scales with spheroid volume ($\propto R^3$) while diffusive boundary supply scales with surface area ($\propto R^2$) divided by radial path length ($\propto R$), the dimensionless ratio of metabolic demand to diffusive supply scales quadratically with radius ($\propto R^2$).

### 4.2 Spherical Reaction–Diffusion PDE and Necrotic-Core Critical Radius $R_{\text{crit}}$

To determine the maximum viable radius before central anoxia initiates a necrotic core, write the steady-state oxygen conservation balance across a concentric spherical shell between $r$ and $r + dr$ inside a uniform spheroid of effective oxygen diffusivity $D$ and zero-order volumetric consumption $V_{\max} = \phi_c \rho_0 q_{\text{O}_2}$ ($\text{mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$). Equating net radial Fickian flux divergence to local consumption yields:

$$\frac{1}{r^2}\frac{d}{dr}\!\left(r^2 D \frac{dC}{dr}\right) = V_{\max}, \qquad C(R) = C_0, \qquad \left.\frac{dC}{dr}\right|_{r=0} = 0.$$

Multiplying by $r^2/D$ and integrating once gives $r^2 \frac{dC}{dr} = \frac{V_{\max}}{3D} r^3 + A_1$. Applying central symmetry ($dC/dr|_{r=0} = 0$) enforces $A_1 = 0$, leaving $\frac{dC}{dr} = \frac{V_{\max}}{3D} r$. Integrating a second time from arbitrary radius $r$ to the outer boundary $R$ where $C(R) = C_0$ yields the exact parabolic radial profile:

$$C(r) = C_0 - \frac{V_{\max}}{6D}\left(R^2 - r^2\right).$$

The minimum concentration sits at the spheroid center ($r = 0$): $C(0) = C_0 - V_{\max} R^2 / (6D)$. Setting $C(0) = 0$ defines the **necrotic-core critical radius**:

$$R_{\text{crit}} = \sqrt{\frac{6\,D\,C_0}{V_{\max}}}.$$

More generally, if viability requires a nonzero hypoxic floor $C_{\text{hyp}} > 0$, the normoxic limit tightens to $R_{\text{norm}} = \sqrt{6 D (C_0 - C_{\text{hyp}})/V_{\max}}$. When a spheroid grows past $R_{\text{crit}}$ ($R > R_{\text{crit}}$), an anoxic necrotic core of radius $r_n \in (0, R)$ forms where $C(r_n) = 0$ and $\left.\frac{dC}{dr}\right|_{r=r_n} = 0$. Integrating $\frac{d}{dr}\!\left(r^2 \frac{dC}{dr}\right) = \frac{V_{\max}}{D} r^2$ across the viable rim $r \in [r_n, R]$ with zero flux at $r_n$ gives $r^2 \frac{dC}{dr} = \frac{V_{\max}}{3D}(r^3 - r_n^3)$. Dividing by $r^2$ and integrating from $r_n$ to $R$ produces the implicit viable-rim relation:

$$C_0 = \frac{V_{\max}}{6D}\left(R^2 - 3\,r_n^2 + 2\,\frac{r_n^3}{R}\right) \implies \left(\frac{R_{\text{crit}}}{R}\right)^2 = 1 - 3\left(\frac{r_n}{R}\right)^2 + 2\left(\frac{r_n}{R}\right)^3.$$

The viable fraction of spheroid volume is therefore $f_{\text{viable}} = 1 - (r_n/R)^3$, showing why oversized spheroids ($R \gg R_{\text{crit}}$) contain mostly necrotic debris that distorts ATP or LDH viability normalization.

### 4.3 Cell-to-Media Volume Ratio ($V_c/V_m$) Dilution Distortion and Apparent Potency Shift

Rewrite the media-to-cell ratio in terms of the cellular volume fraction of the fluid chamber, $\psi = V_c / V_m = 1 / r_{m/c}$. Consider first an endogenous autocrine/paracrine ligand secreted at per-cell rate $q_{\text{sec}}$ while undergoing first-order bulk clearance or receptor-mediated internalization at effective rate constant $k_{\text{deg}}$ ($\text{s}^{-1}$). The well-mixed extracellular mass balance is:

$$V_m \frac{dC}{dt} = N_c\,q_{\text{sec}} - k_{\text{deg}}\,V_m\,C \implies \frac{dC}{dt} + k_{\text{deg}}\,C = \frac{q_{\text{sec}}}{v_c}\,\psi.$$

Solving from $C(0) = 0$ gives $C(t) = \frac{q_{\text{sec}}\,\psi}{v_c\,k_{\text{deg}}}\left(1 - e^{-k_{\text{deg}} t}\right)$. Both the initial accumulation rate ($\psi q_{\text{sec}}/v_c$) and the steady-state autocrine ceiling ($C_{\text{ss}} = \psi q_{\text{sec}}/(v_c k_{\text{deg}})$) scale linearly with $\psi = V_c / V_m$: expanding a microchamber to a 2D well ($\psi$ reduced by $500\times$) dilutes endogenous conditioning signals $500$-fold below physiological receptor thresholds.

Now invert the problem for an exogenous drug tested in a compact 3D microchamber where $\psi = V_c / V_m$ is high. Since total cellular binding site density per unit cell volume is $b_c = R_{\text{cell}} / (N_A v_c)$, the effective media receptor concentration scales linearly with $\psi$: $B_{\text{conc}} = b_c\,\psi$. At exact half-maximal receptor occupancy ($\theta = 1/2$), equilibrium requires $C_{\text{free}} = K_d$ and bound concentration $B_{\text{conc}}\,\theta = B_{\text{conc}}/2$. Substituting into total mass conservation $C_{\text{tot}} = C_{\text{free}} + B_{\text{conc}}\,\theta$ proves the exact nominal half-occupancy shift:

$$EC_{50,\text{nom}} = K_d + \frac{1}{2}\,B_{\text{conc}} = K_d + \frac{1}{2}\,b_c\left(\frac{V_c}{V_m}\right).$$

Thus, plotting response against nominal $C_{\text{tot}}$ in a high-$V_c/V_m$ chamber imposes an additive floor of $B_{\text{conc}}/2$ on observable potency—known as the **tight-binding wall**—making every compound with true $K_d \ll B_{\text{conc}}/2$ collapse onto the same apparent $EC_{50,\text{nom}} \approx B_{\text{conc}}/2$ regardless of intrinsic affinity.

## 5. Worked Example: Synthetic 2D Well vs. 3D Microchamber Comparison

Consider a synthetic assay seeding $N_c = 1.00 \times 10^5$ cells (single-cell volume $v_c = 2.00 \times 10^{-12}\text{ L}$, total $V_{\text{cells}} = 0.200\ \mu\text{L}$) into either a 2D well ($V_{\text{media}} = 200\ \mu\text{L}$) or a 3D microchamber ($V_{\text{media}} = 2.00\ \mu\text{L}$), secreting a cytokine at $q_{\text{sec}} = 4.00 \times 10^{-21}\text{ mol}\cdot\text{cell}^{-1}\cdot\text{s}^{-1}$ over $t = 3600\text{ s}$:

1. **Media-to-cell volume ratio:** In 2D, $r_{m/c,\text{2D}} = 200 / 0.200 = 1000$ ($\psi_{\text{2D}} = 0.00100$); in 3D, $r_{m/c,\text{3D}} = 2.00 / 0.200 = 10.0$ ($\psi_{\text{3D}} = 0.100$).
2. **Paracrine accumulation:** Total secreted moles are $N_c q_{\text{sec}} t = 1.00 \times 10^5 \times 4.00 \times 10^{-21} \times 3600 = 1.44 \times 10^{-12}\text{ mol}$. In 2D, $\Delta C_{\text{2D}} = 1.44 \times 10^{-12} / (200 \times 10^{-6}) = 7.20\text{ nM}$, whereas in 3D, $\Delta C_{\text{3D}} = 1.44 \times 10^{-12} / (2.00 \times 10^{-6}) = 720\text{ nM}$.
3. **Receptor-depletion check:** If receptor site concentration in the 3D microchamber is $B_{\text{conc}} = 12.0\text{ nM}$ with $K_d = 4.00\text{ nM}$ and $C_{\text{tot}} = 20.0\text{ nM}$, solving the quadratic conservation law gives $C_{\text{free}} = \frac{1}{2}[(20 - 4 - 12) + \sqrt{4^2 + 4(4)(20)}] = \frac{1}{2}(4 + 18.330) = 11.17\text{ nM}$, reducing occupancy from $20/(4+20) = 0.833$ to $11.17/(4+11.17) = 0.736$, while shifting apparent half-maximal nominal concentration from $4.00\text{ nM}$ to $EC_{50,\text{nom}} = 4.00 + 12.0/2 = 10.0\text{ nM}$.
4. **Spheroid necrotic-core check:** If the same cells assemble into a compact spheroid with $D = 1.80 \times 10^{-9}\text{ m}^2/\text{s}$, $C_0 = 0.200\text{ mol/m}^3$, and $V_{\max} = 0.0240\text{ mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$, the critical radius is $R_{\text{crit}} = \sqrt{6 \times 1.80 \times 10^{-9} \times 0.200 / 0.0240} = \sqrt{9.00 \times 10^{-8}} = 300\ \mu\text{m}$ (diameter $600\ \mu\text{m}$).

## 6. Quantitative Scaling & Regime Comparison Table

| Culture Architecture / Regime | Controlling Dimensionless Group | Scaling Law | Assay & Biological Behavior |
| --- | --- | --- | --- |
| Conventional 2D multi-well monolayer | $r_{m/c} \sim 300\text{–}1000$, $A_{\text{ex}}/V_c = 1/h_{\text{cell}}$ | $\Delta C \propto (r_{m/c})^{-1}$ | Negligible diffusion resistance and ligand depletion, but $100\times\text{–}1000\times$ paracrine washout and flattened polarity |
| Compact normoxic 3D spheroid | $R < R_{\text{crit}}$, $A_{\text{ex}}/V_{\text{sph}} = 3/R$ | $C(0) = C_0\left[1 - (R/R_{\text{crit}})^2\right]$ | Restored 3D cell–cell junctions and polarity with full core oxygenation |
| Oversized hypoxic/necrotic spheroid | $R > R_{\text{crit}} = \sqrt{6 D C_0 / V_{\max}}$ | $(R_{\text{crit}}/R)^2 = 1 - 3\rho_n^2 + 2\rho_n^3$ | Anoxic central core ($\rho_n = r_n/R > 0$) and radial drug/nutrient stratification |
| Well-buffered ligand regime | $B_{\text{conc}} / K_d \ll 1$ | $C_{\text{free}} \approx C_{\text{tot}}$, $EC_{50,\text{nom}} \approx K_d$ | Nominal concentration tracks true receptor affinity cleanly |
| Tight-binding depletion regime | $B_{\text{conc}} / K_d \gtrsim 1$ (high $V_c/V_m$) | $EC_{50,\text{nom}} = K_d + \frac{1}{2}b_c(V_c/V_m)$ | Receptor sequestration compresses potency rankings against the $B_{\text{conc}}/2$ wall |
| Native vascularized parenchyma | $r_{m/c} \approx 0.25\text{–}0.60$, $L_{\text{cap}} \lesssim 50\ \mu\text{m}$ | Perfused capillary sink | High paracrine conditioning without anoxia due to dense microvascular spacing |

## 7. Model Breakdown & Experimental Confounders

Idealized dilution, quadratic-depletion, and uniform-spheroid equations fail under five recurring experimental confounders:

1. **Nonlinear Michaelis–Menten respiration and hypoxic adaptation:** Real cells reduce oxygen uptake smoothly via $V(C) = V_{\max} C / (K_m + C)$ and activate HIF-1$\alpha$ glycolytic reprogramming below $\sim 10\text{–}20\ \mu\text{M}$ $\text{O}_2$, softening the sharp necrotic boundary predicted by constant $V_{\max}$ while elevating local lactate acidification.
2. **Proliferative-vs-quiescent shell heterogeneity:** Outer rim cells in 3D spheroids divide rapidly and respire faster than quiescent interior layers, making local $V_{\max}(r)$ radially nonuniform and complicating direct $R_{\text{crit}}$ estimates from bulk oxygen consumption assays.
3. **Evaporation and non-specific container adsorption at microliter $V_m$:** Shrinking $V_{\text{media}}$ to $1\text{–}5\ \mu\text{L}$ increases air–liquid and wall-area-to-volume ratios, so minor evaporation concentrates solutes while hydrophobic sorption to polystyrene or PDMS mimics cellular receptor depletion.
4. **Receptor internalization and rapid compound metabolism:** Static mass conservation ($C_{\text{tot}} = C_{\text{free}} + C_{\text{bound}}$) omits ongoing endocytosis, receptor downregulation, and enzymatic parent loss over multi-hour incubations, which progressively lower $C_{\text{free}}(t)$ beyond equilibrium predictions.
5. **Non-operational scope boundaries:** All geometries, secretion rates, and oxygen thresholds in this lesson are synthetic educational engineering models; clinical trial endpoints, human or patient dosing schedules, FDA/EMA regulatory qualification, and commercial assay claims are strictly excluded.
