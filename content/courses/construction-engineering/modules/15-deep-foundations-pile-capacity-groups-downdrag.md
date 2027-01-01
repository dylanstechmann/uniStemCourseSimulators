# Deep Foundations: Pile Shaft–Base Capacity, Group Efficiency, Negative Skin Friction, and Group Settlement Interaction

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.5.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no site-specific foundation design, pile-driving plan, geotechnical certification, or construction approval.

## 1. Single-Pile Axial Capacity: Shaft Resistance Plus Base Resistance

A deep pile transfers axial load to the ground along its shaft and at its base. In the total-stress **alpha method** for saturated clay, the shaft resistance of layer $i$ of thickness $L_i$ around a pile of diameter $D$ and perimeter $p = \pi D$ is the product of an adhesion factor $\alpha_i$, undrained shear strength $c_{u,i}$, and shaft surface area:

$$Q_s = \sum_i \alpha_i c_{u,i} (\pi D) L_i.$$

The base resistance acts over the gross pile tip area $A_b = \pi D^2/4$ and is written with a bearing factor $N_c$ (commonly near $9$ for deep clay penetration) as

$$Q_b = N_c c_{u,b} \frac{\pi D^2}{4}.$$

The ultimate single-pile axial capacity is therefore

$$Q_{ult} = Q_s + Q_b.$$

The same calculation is often written with a beta method, $Q_s = \sum_i \beta_i \sigma'_{v,i} p L_i$, when effective stress rather than undrained shear strength is the governing variable. Both formulations are synthetic arithmetic models here: they estimate static capacity from idealized layer properties and do not replace load tests, site borings, or a licensed foundation design. A factor of safety converts $Q_{ult}$ to an allowable or factored resistance by dividing by a chosen safety factor or applying resistance factors; the value chosen for a real project is a code and site decision outside this course.

## 2. Pile Group Efficiency, Block Capacity, and Negative Skin Friction

Piles are rarely isolated. In a group of $m$ rows and $n$ columns at center-to-center spacing $s$, overlapping shear zones and stress bulbs reduce the average capacity per pile. The empirical **Converse–Labarre** group efficiency is

$$\eta_g = 1 - \frac{\theta\left[(n-1)m + (m-1)n\right]}{90\,m\,n}, \qquad \theta = \arctan\!\left(\frac{D}{s}\right)\ \text{in degrees}.$$

The group ultimate capacity from individual-pile action is $\eta_g N Q_{ult}$ for $N = mn$ piles, but it must be checked against a block-failure upper bound in which the group acts as a single pier of width $B_g = (m-1)s + D$:

$$Q_{block} = 4 B_g L\,\bar{\alpha}\bar{c}_u + N_c c_{u,b} B_g^2.$$

The usable group capacity is the smaller of the summed-pile value and the block value. Closely spaced piles in soft clay can be limited by block failure even when single-pile arithmetic looks adequate.

When new fill or a consolidating soft layer settles around an existing pile, the soil drags the upper shaft downward. This **negative skin friction** (downdrag) adds load above the **neutral plane**, the depth where pile and soil settlement become equal. A synthetic estimate over settling thickness $L_n$ is

$$Q_{nf} = \sum_i \beta_i \sigma'_{v,i} (\pi D) L_{n,i}, \qquad Q_{net} = Q_{ult} - Q_{nf}.$$

Treating downdrag as an additional downward load reduces the net capacity available for the superstructure. Below the neutral plane, positive shaft resistance still acts; above it, downdrag opposes uplift and can govern pile reinforcement. Negative skin friction is a load, not a bonus resistance, and ignoring it can overstate available capacity.

## 3. First-Principles Derivation: Perimeter Integration, Group Overlap, and 2:1 Stress Spread

### 3.1 Interface Shear Integration for Shaft Capacity

Consider a pile element of perimeter $p$ and length $dz$. If the limiting interface shear stress is $\tau_f(z) = \alpha(z)c_u(z)$, equilibrium of the element gives $dQ_s = \tau_f(z)p\,dz$. Integrating from the pile top to the tip along each homogeneous layer of thickness $L_i$ yields $Q_s = \sum_i \alpha_i c_{u,i} p L_i$. Because $p = \pi D$, shaft capacity scales linearly with diameter and length, whereas base capacity scales with $D^2$; long slender piles are usually shaft-controlled in clay, and short large-diameter piles are base-controlled.

### 3.2 Group Efficiency and Stress-Bulb Overlap

The Converse–Labarre expression is an empirical fit, not an exact elasticity solution. Its structure follows from geometry: as spacing $s$ approaches $D$, $\theta = \arctan(D/s)$ approaches $45^\circ$ and $\eta_g$ drops; as $s/D$ grows, $\theta$ shrinks and $\eta_g \to 1$. The term $[(n-1)m + (m-1)n]$ counts interior and edge adjacency pairs in an $m \times n$ grid, so larger groups have more overlapping neighbors per pile. A block check is required because the group perimeter and base can bypass individual-pile efficiency when piles are tightly clustered.

### 3.3 Equivalent Raft, 2:1 Stress Spread, and Group Settlement

Below the pile tips, a group load $Q_g$ spreads through the bearing stratum over a much wider area than a single pile. In the common **2:1 spread** approximation, the load spreads two units vertically for every one unit horizontally, so a square equivalent raft of width $B_g$ has width $B_g + z$ at depth $z$ below the tips:

$$\Delta\sigma_g(z) = \frac{Q_g}{(B_g + z)^2}.$$

For a compressible clay layer of thickness $H$ below the tips with mid-depth $z_m$, initial effective stress $\sigma'_{v0}$, compression index $C_c$, and void ratio $e_0$, the group settlement follows the 1D consolidation magnitude:

$$S_g = \frac{C_c H}{1 + e_0}\log_{10}\!\left(\frac{\sigma'_{v0} + \Delta\sigma_g(z_m)}{\sigma'_{v0}}\right).$$

Because the group stress increment acts over a wider and deeper influence zone than a single pile, group settlement is normally larger than single-pile settlement at the same load per pile. Interaction is therefore both a capacity question (group efficiency) and a serviceability question (settlement).

## 4. Worked Example: Synthetic Clay Pile and 3x3 Group

Evaluate a strictly synthetic 16.0 m bored pile of diameter $D = 0.60\text{ m}$ (perimeter $p = \pi(0.60) = 1.885\text{ m}$, base area $A_b = \pi(0.60^2)/4 = 0.28274\text{ m}^2$). The upper layer is $L_1 = 10.0\text{ m}$ with $c_{u,1} = 45.0\text{ kPa}$ and $\alpha_1 = 0.55$; the lower layer is $L_2 = 6.0\text{ m}$ with $c_{u,2} = 90.0\text{ kPa}$ and $\alpha_2 = 0.45$. Base resistance uses $N_c = 9.0$ and $c_{u,b} = 90.0\text{ kPa}$.

1. **Shaft capacity:** $Q_{s,1} = 0.55(45.0)(1.885)(10.0) = 466.53\text{ kN}$ and $Q_{s,2} = 0.45(90.0)(1.885)(6.0) = 458.04\text{ kN}$, giving $Q_s = 466.53 + 458.04 = 924.57\text{ kN}$.
2. **Base capacity:** $Q_b = 9.0(90.0)(0.28274) = 229.02\text{ kN}$.
3. **Ultimate capacity:** $Q_{ult} = 924.57 + 229.02 = 1153.59\text{ kN}$.
4. **Group efficiency:** A 3x3 group ($m = n = 3$, $N = 9$) at spacing $s = 1.80\text{ m} = 3D$ has $\theta = \arctan(0.60/1.80) = 18.435^\circ$, so $\eta_g = 1 - 18.435(12)/(810) = 0.7269$. The summed-pile group capacity is $0.7269(9)(1153.59) = 7546.8\text{ kN}$ before the block check.
5. **Downdrag:** If $4.0\text{ m}$ of settling fill with $\beta = 0.25$ and average $\sigma'_v = 40.0\text{ kPa}$ surrounds the upper shaft, $Q_{nf} = 0.25(40.0)(1.885)(4.0) = 75.40\text{ kN}$ and $Q_{net} = 1153.59 - 75.40 = 1078.19\text{ kN}$.
6. **Group settlement interaction:** Take an equivalent raft width $B_g = 4.2\text{ m}$, group load $Q_g = 1800.0\text{ kN}$, and a 12.0 m clay layer below the tips ($z_m = 6.0\text{ m}$, $C_c = 0.30$, $e_0 = 0.80$, $\sigma'_{v0} = 160.0\text{ kPa}$). Then $\Delta\sigma_g = 1800.0/(4.2 + 6.0)^2 = 17.30\text{ kPa}$ and $S_g = (0.30 \times 12.0 / 1.80)\log_{10}(177.30/160.0) \times 1000 = 89.18\text{ mm}$. The wider equivalent raft produces a stress increment that acts through the compressible layer even though single-pile arithmetic ignores it.

All parameters and results above are synthetic teaching values. They do not represent a real site, a pile load test, or a construction approval.

## 5. Quantitative Scaling & Regime Comparison Table

| Deep-foundation regime | Governing expression | Scaling consequence | Limitation to watch |
| --- | --- | --- | --- |
| Shaft-controlled pile | $Q_s \propto \alpha c_u D L$ | Linear in diameter and embedment length | Layer continuity and setup/relaxation |
| Base-controlled pile | $Q_b \propto N_c c_{u,b} D^2$ | Quadratic in diameter | Disturbance and tip bearing assumptions |
| Tighter group spacing | $\theta = \arctan(D/s)$ rises | $\eta_g$ falls as $s/D$ decreases | Block failure may govern before $\eta_g$ |
| Wider group or larger $N$ | Adjacency term grows as $(m+n)$ | More overlapping neighbors per pile | Empirical fit limited to regular grids |
| Settling fill around shaft | $Q_{nf} \propto \beta\sigma'_v D L_n$ | Downdrag grows with perimeter and fill thickness | Neutral plane and time-dependent consolidation |
| Group settlement | $\Delta\sigma_g = Q_g/(B_g+z)^2$ | Wider raft spreads load but affects larger volume | 2:1 spread is approximate; layering matters |

## 6. Model Breakdown & Field Confounders

The formulas above are idealized screening tools with explicit failure modes:

1. **Spatial variability and layering:** Real alluvial sites contain lenses, weak seams, and variable $c_u$ or $\sigma'_v$; a single average layer value can overstate shaft or base resistance and hide a weak band.
2. **Installation effects and time dependence:** Driven piles displace and remold clay, while bored piles may relax or develop filter cake. Setup, relaxation, and pore-pressure dissipation change capacity after installation, so static arithmetic cannot replace restrike or static load testing.
3. **Empirical group efficiency and block checks:** Converse–Labarre is a fitted rule for regular pile grids. Irregular layouts, battered piles, cap flexibility, and pile-to-pile interaction require numerical or field verification; a single efficiency factor does not capture cap load distribution.
4. **Downdrag timing and neutral plane:** Negative skin friction develops as fill consolidates, and the neutral plane moves with time. Downdrag estimates depend on $\beta$, consolidation rate, and pile head restraint; treating it as a fixed static load can misjudge both capacity and settlement.
5. **Settlement spread approximations:** The 2:1 stress spread ignores stiffness contrasts and three-dimensional stress distribution. Group settlement in layered or overconsolidated ground needs proper elastic or consolidation analysis, and settlement limits are serviceability criteria, not algebraic side checks.
6. **Non-operational boundaries:** Every example, parameter, and result in this reading is an original synthetic teaching model. No site-specific foundation design, pile-driving specification, load-test program, geotechnical certification, PE stamp, or construction approval is provided or implied.
