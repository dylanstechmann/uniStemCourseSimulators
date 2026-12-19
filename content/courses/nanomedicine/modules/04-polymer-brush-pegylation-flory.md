# Module 4: Polymer-Brush Stealth & PEGylation — Flory Radius & Mushroom-to-Brush Regimes

**Scope notice:** All polymer molecular weights, graft densities, and steric parameters below are synthetic teaching values. This module does not authorize surface modification recipes, clinical formulations, GMP specifications, or biological safety claims.

## Learning objectives

1. Compute the degree of polymerization $N$, Flory radius $R_F$, and mean anchor spacing $D$ from polymer molar mass and surface grafting density $\sigma$.
2. Distinguish mushroom, intermediate overlap, and extended polymer-brush regimes using the dimensionless spacing ratio $D/R_F$ and disk overlap parameter $\sigma \pi R_F^2$.
3. Derive Alexander–de Gennes brush thickness scaling and evaluate physical trade-offs among steric opsonin exclusion, spherical curvature relaxation, ligand burial, and bilayer destabilization.

## Chain dimensions and surface grafting geometry

Because physiological ionic strength ($150\text{ mM}$) compresses electrostatic double layers below $1\text{ nm}$ (Module 2), nanocarriers rely on **steric stabilization** via densely grafted hydrophilic flexible polymers—most classically poly(ethylene glycol) (PEG). When an approaching plasma protein or neighboring nanoparticle attempts to compress hydrated grafted chains, it reduces chain conformational entropy and raises local monomer osmotic pressure, erecting a repulsive free-energy barrier independent of salt screening.

Each ethylene glycol repeat unit ($\text{–CH}_2\text{CH}_2\text{O–}$) has monomer molar mass $M_0 = 44\text{ g/mol}$ and effective monomer step size $a \approx 0.35\text{ nm}$. A linear PEG chain of molar mass $M_w$ contains $N = M_w / M_0$ repeat units: $\text{PEG2k}$ ($2000\text{ g/mol}$) corresponds to $N = 45.45$, $\text{PEG3.4k}$ to $N = 77.27$, and $\text{PEG5k}$ ($5000\text{ g/mol}$) to $N = 113.6$.

Surface grafting density $\sigma$ (in $\text{chains/nm}^2$) connects to adsorbed polymer mass per unit area $\Gamma$ (in $\text{kg/m}^2$) via:

$$\sigma = \frac{\Gamma N_A}{M_w} \times 10^{-18}\text{ m}^2/\text{nm}^2,$$

with $M_w$ expressed in $\text{kg/mol}$. Assigning each anchored chain an average square footprint of area $1/\sigma$ defines the **mean anchor-to-anchor spacing** $D$:

$$D = \sigma^{-1/2}.$$

For example, $\sigma = 0.25\text{ chains/nm}^2$ yields $D = (0.25)^{-1/2} = 2.00\text{ nm}$. Comparing $D$ against the unperturbed chain coil size $R_F$ governs whether grafted chains behave as isolated coils or laterally compressed brushes.

## First-Principles Derivation

### Flory free-energy balance for a swollen chain ($R_F \sim a N^{3/5}$)

Consider a single flexible polymer chain of $N$ segments of length $a$ in a good aqueous solvent, occupying a characteristic coil size $R$. Two opposing free-energy terms govern equilibrium coil size:
1. **Entropic elasticity (Gaussian restoring penalty):** Stretching or confining an ideal random walk (whose unperturbed mean-square end-to-end size is $R_0^2 = N a^2$) incurs a conformational entropy cost scaling as $\frac{F_{\text{el}}}{k_B T} \sim \frac{R^2}{N a^2}$.
2. **Excluded-volume repulsion (two-body monomer-monomer interactions):** Within coil volume $\sim R^3$, the mean monomer concentration is $c \sim N / R^3$. Pairwise excluded-volume collisions contribute an interaction free energy density $\sim k_B T v c^2$, where $v$ is the excluded-volume parameter ($v \sim a^3$ in an athermal good solvent). Integrating over the coil volume $R^3$ gives $\frac{F_{\text{int}}}{k_B T} \sim v \frac{N^2}{R^3}$.

Summing the two contributions yields the **Flory free energy**:

$$\frac{F(R)}{k_B T} \approx \frac{R^2}{N a^2} + v \frac{N^2}{R^3}.$$

Minimizing $F(R)$ with respect to $R$ balances elastic retraction against osmotic swelling:

$$\frac{\partial (F/k_B T)}{\partial R} = \frac{2 R}{N a^2} - \frac{3 v N^2}{R^4} = 0 \implies R^5 \sim v a^2 N^3.$$

Taking the fifth root with $v \sim a^3$ yields the **good-solvent Flory radius**:

$$R_F \sim a N^{3/5}.$$

(In an ideal $\theta$-solvent where monomer-monomer attraction cancels hard-core repulsion, $v = 0$ and the Gaussian scaling $R_\theta = a N^{1/2}$ is recovered; because $N^{3/5} > N^{1/2}$, hydrated PEG swells substantially above its ideal-chain dimension.) For $\text{PEG2k}$ ($N = 45.45$, $a = 0.35\text{ nm}$), $R_F = 0.35 \times (45.45)^{3/5} = 3.458\text{ nm}$; for $\text{PEG5k}$ ($N = 113.64$), $R_F = 0.35 \times (113.64)^{3/5} = 5.989\text{ nm}$.

### Alexander–de Gennes brush height ($L_b \sim N a (a/D)^{2/3}$) and mushroom-to-brush crossover

Now graft chains onto a planar surface at spacing $D = \sigma^{-1/2}$. When $D > R_F$, neighboring chains do not overlap laterally; each chain adopts a hemispherical **mushroom** coil of height $H \approx R_F$, leaving bare gaps of width $\sim D - R_F$ between anchors where small proteins ($3\text{–}6\text{ nm}$) can diffuse to the core.

Once grafting density exceeds the planar overlap threshold $\sigma^* = R_F^{-2}$ (equivalently $D < R_F$, or disk overlap parameter $\sigma \pi R_F^2 > \pi$), adjacent coils crowd laterally and stretch radially away from the surface to thickness $L_b > R_F$. Apply the same Flory free-energy balance per chain confined inside a cylindrical column of cross-sectional area $D^2$ and height $L_b$ (volume $V_{\text{col}} = D^2 L_b$):
- **Elastic stretching along the surface normal:** $\frac{F_{\text{el}}}{k_B T} \sim \frac{L_b^2}{N a^2}$.
- **Osmotic excluded-volume repulsion inside the column:** Monomer concentration is $c = N / (D^2 L_b)$, giving $\frac{F_{\text{int}}}{k_B T} \sim v c^2 (D^2 L_b) = v \frac{N^2}{D^2 L_b}$.

Minimizing the total free energy per chain $\frac{F_{\text{brush}}(L_b)}{k_B T} \approx \frac{L_b^2}{N a^2} + v \frac{N^2}{D^2 L_b}$ with respect to $L_b$:

$$\frac{\partial (F_{\text{brush}}/k_B T)}{\partial L_b} = \frac{2 L_b}{N a^2} - \frac{v N^2}{D^2 L_b^2} = 0 \implies L_b^3 \sim v a^2 \frac{N^3}{D^2}.$$

Setting $v \sim a^3$ and taking the cube root produces the **Alexander–de Gennes brush thickness**:

$$L_b \approx N a \left(\frac{a}{D}\right)^{2/3} = N a^{5/3} \sigma^{1/3}.$$

Notice two critical scaling checks:
1. **Linear scaling with chain length:** $L_b \propto N^1$, stronger than $R_F \propto N^{3/5}$ because lateral confinement eliminates radial swelling freedom.
2. **Exact continuity at crossover ($D = R_F = a N^{3/5}$):** Substituting $D = a N^{3/5}$ into $L_b$ gives $L_b = N a \left(N^{-3/5}\right)^{2/3} = N a N^{-2/5} = a N^{3/5} = R_F$! Moreover, grafting at $\sigma = 4\sigma^*$ ($D = R_F / 2$) stretches the brush to $L_b = 2^{2/3} R_F \approx 1.587\,R_F$.

Finally, note the geometric relation between the two common overlap metrics: $\sigma \pi R_F^2 = \pi (R_F / D)^2$. Thus disk-edge touching ($D = 2 R_F$) gives $\sigma \pi R_F^2 = \pi / 4 \approx 0.785$, square-lattice crossover ($D = R_F$) gives $\sigma \pi R_F^2 = \pi \approx 3.14$, and dense protein-excluding brushes ($D \le R_F / 2$) correspond to $\sigma \pi R_F^2 \ge 4\pi \approx 12.6$.

## Worked calculation

Compare synthetic $\text{PEG2k}$ ($N = 45.45$, $a = 0.35\text{ nm}$, $R_F = 3.458\text{ nm}$) at sparse grafting $\sigma = 0.040\text{ chains/nm}^2$ versus dense grafting $\sigma = 0.36\text{ chains/nm}^2$:
- **Sparse grafting ($\sigma = 0.040\text{ nm}^{-2}$):** $D = (0.040)^{-1/2} = 5.00\text{ nm}$, giving $D/R_F = 1.45 > 1$ and $\sigma \pi R_F^2 = 1.50$. Chains sit in the **mushroom** regime; inter-anchor gaps allow serum albumin or complement proteins to access the bare core.
- **Dense grafting ($\sigma = 0.36\text{ nm}^{-2}$):** $D = (0.36)^{-1/2} = 1.667\text{ nm}$, giving $D/R_F = 0.482 < 0.5$ (dense **brush**). The Alexander–de Gennes thickness is:

$$L_b = (45.45)(0.35\text{ nm})\left(\frac{0.35}{1.667}\right)^{2/3} = 15.91 \times 0.3534 = 5.62\text{ nm}.$$

Because $D = 1.67\text{ nm}$ is narrower than typical serum proteins ($4\text{–}10\text{ nm}$), penetration requires compressing multiple neighboring chains, generating a multi-$k_B T$ steric barrier.

## Stealth ceilings: curvature, ligand burial, and bilayer disruption

Raising $\sigma$ or $M_w$ monotonically encounters three physical ceilings:
1. **Spherical curvature relaxation (Daoud–Cotton scaling):** On small particles ($R_{\text{core}} \lesssim 15\text{ nm}$), available radial cross-sectional area expands outward as $(1 + r/R_{\text{core}})^2$, allowing outer chain segments to relax and lowering brush height and distal monomer density relative to a planar brush.
2. **Ligand burial and steric shielding of uptake:** A dense $6\text{–}12\text{ nm}$ PEG brush physically buries targeting ligands tethered to shorter linkers and suppresses electrostatic membrane fusion during endosomal escape (the "PEG dilemma").
3. **Bilayer-to-micelle transition:** Because PEG-lipids carry bulky hydrated headgroups ($P < 1/3$, Module 3), exceeding roughly $8\text{–}10\text{ mol}\%$ PEG-lipid destabilizes liposomal bilayers into mixed micelles, destroying aqueous cargo retention.

## Quantitative Scaling & Design Trade-Off Table

Regime transitions for synthetic $\text{PEG2k}$ ($R_F = 3.46\text{ nm}$) and $\text{PEG5k}$ ($R_F = 5.99\text{ nm}$) with $a = 0.35\text{ nm}$ across four grafting densities.

| Polymer ($M_w$) | Graft Density $\sigma$ ($\text{nm}^{-2}$) | Anchor Spacing $D$ (nm) | Ratio $D/R_F$ | Disk Overlap $\sigma \pi R_F^2$ | Layer Height $H$ or $L_b$ (nm) | Steric Regime & Design Implication |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| $\text{PEG2k}$ | 0.02 | 7.07 | 2.05 | 0.75 | 3.46 | Isolated mushroom; wide bare patches permit rapid opsonization |
| $\text{PEG2k}$ | 0.08 | 3.54 | 1.02 | 3.00 | 3.46 | Mushroom-to-brush onset; insufficient for dense serum exclusion |
| $\text{PEG2k}$ | 0.25 | 2.00 | 0.58 | 9.38 | 4.98 | Moderate brush; strong stealth with manageable ligand access |
| $\text{PEG2k}$ | 0.45 | 1.49 | 0.43 | 16.89 | 6.05 | Dense brush; approaches liposomal micellization ceiling |
| $\text{PEG5k}$ | 0.08 | 3.54 | 0.59 | 9.02 | 8.51 | Brush achieved at lower $\sigma$, but thicker layer risks ligand burial |
| $\text{PEG5k}$ | 0.25 | 2.00 | 0.33 | 28.17 | 12.44 | Thick dense brush; high steric drag and strong cellular uptake inhibition |

## Common mistakes

- Using ideal $\theta$-solvent scaling ($N^{1/2}$) instead of good-solvent Flory scaling ($N^{3/5}$) for hydrated PEG chains in aqueous media.
- Confusing linear anchor spacing $D = \sigma^{-1/2}$ with area per chain $1/\sigma$.
- Treating $D < R_F$ as a guarantee of zero protein adsorption without checking dense-brush spacing ($D \lesssim R_F/2$), particle curvature relaxation, and defect patches.

## Comparator link

Compare polymer surface physics and steric stabilization with [MIT OCW 3.052](https://ocw.mit.edu/courses/3-052-nanomechanics-of-materials-and-biomaterials-spring-2007/pages/syllabus/).
