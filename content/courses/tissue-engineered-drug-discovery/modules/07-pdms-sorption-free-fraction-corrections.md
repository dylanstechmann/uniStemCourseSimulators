# PDMS Hydrophobic Sorption, Free-Fraction Shifts, and Alternative Chip Polymers

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Bulk Polymer Partitioning vs. Surface Adsorption

Polydimethylsiloxane (PDMS) dominates rapid soft-lithography prototyping of microfluidic tissue chips due to optical clarity and high gas permeability ($D_{\text{O}_2,\text{PDMS}} \approx 3.4 \times 10^{-9}\text{ m}^2/\text{s}$). However, unlike impermeable polystyrene or glass, PDMS behaves as a hydrophobic elastomeric bulk solvent that absorbs lipophilic small molecules throughout its elastomer volume rather than saturating at a surface monolayer.

Let $V_{\text{med}}$ denote the liquid medium volume inside a chip and $V_{\text{PDMS}}$ denote the accessible polymer sink volume. At partitioning equilibrium with dimensionless PDMS-to-medium partition coefficient $K_{\text{PDMS}} = C_{\text{PDMS}} / C_{\text{free}}$ (which correlates positively with $\log P$ and negatively with polar surface area), total added compound $M_{\text{tot}} = C_{\text{nom}} V_{\text{med}}$ distributes across free dissolved compound, protein-bound media fraction (with unbound media fraction $f_{u,\text{med}}$), and PDMS-sorbed compound:

$$M_{\text{tot}} = C_{\text{free}}\,\frac{V_{\text{med}}}{f_{u,\text{med}}} + K_{\text{PDMS}}\,C_{\text{free}}\,V_{\text{PDMS}}.$$

Solving for the **true unbound aqueous concentration** $C_{\text{free}}$ relative to nominal concentration $C_{\text{nom}}$ gives the fundamental sorption correction factor:

$$f_{\text{free,app}} = \frac{C_{\text{free}}}{C_{\text{nom}}} = \frac{1}{\frac{1}{f_{u,\text{med}}} + K_{\text{PDMS}}\,r_V}, \qquad r_V = \frac{V_{\text{PDMS}}}{V_{\text{med}}}.$$

In protein-free buffer ($f_{u,\text{med}} = 1$), this simplifies to $f_{\text{free,app}} = (1 + K_{\text{PDMS}}\,r_V)^{-1}$. Because thick PDMS slabs around microchannels often have $r_V \sim 10\text{–}100$, even moderate hydrophobicity ($K_{\text{PDMS}} = 5$) can sequester over $98\%$ of nominal drug, making an active compound appear falsely inactive!

## 2. Diffusive Penetration Depth and Transient Sorption Kinetics

Full-slab equilibrium is not instantaneous when PDMS thickness $H_{\text{slab}}$ is millimeters thick. Inside the elastomer, solute advances with characteristic sorption diffusivity $D_{\text{PDMS}}$ over assay duration $t$ to a diffusive penetration depth:

$$\delta_{\text{sorp}}(t) \approx \sqrt{2\,D_{\text{PDMS}}\,t}.$$

The **effective accessible PDMS volume** over short incubations is therefore $V_{\text{PDMS,eff}}(t) = A_{\text{wetted}}\,\min\left(\delta_{\text{sorp}}(t),\,H_{\text{slab}}\right)$. Because $\delta_{\text{sorp}}$ grows with $\sqrt{t}$, continuously perfusing fresh drug-containing medium at volumetric flow $Q$ eventually saturates the surface layer and pushes outlet recovery toward $100\%$ once convective supply $Q C_{\text{in}}$ exceeds diffusive uptake into PDMS.

## 3. Alternative Thermoplastic and Coated Chip Materials

Thermoplastics such as cyclic olefin copolymer (COC), cyclic olefin polymer (COP), polycarbonate, and glass eliminate bulk elastomer diffusion ($r_{V,\text{eff}} \to 0$ except for minor elastomer gaskets or tubing), raising $f_{\text{free,app}}$ toward $f_{u,\text{med}}$ at the cost of requiring dedicated oxygen-permeable membranes or faster perfusion to maintain normoxia.

## 4. First-Principles Derivation: Polymer–Liquid Partitioning, Crank 1D Slab Sorption, and Apparent $\text{EC}_{50}$ Right-Shift

### 4.1 Three-Phase Partition Equilibrium and Nominal-vs-Free Concentration Collapse

In a closed microfluidic chamber containing liquid volume $V_m$, dissolved binding protein (e.g., serum albumin at binding ratio $f_b = C_{\text{bound,med}} / C_{\text{free}}$), and accessible PDMS volume $V_{\text{PDMS}}$, chemical potential equality across aqueous and elastomeric phases enforces linear Henry partitioning $K_p = C_{\text{PDMS}} / C_{\text{free}}$ (denoted $K_{\text{PDMS}}$ above). Notice that the aqueous unbound fraction in medium alone satisfies $f_{u,\text{med}} = \frac{C_{\text{free}}}{C_{\text{free}} + C_{\text{bound,med}}} = \frac{1}{1 + f_b}$, so $1/f_{u,\text{med}} = 1 + f_b$. Summing moles across all three reservoirs yields:

$$M_{\text{tot}} = C_{\text{nom}}\,V_m = C_{\text{free}}\,V_m + f_b\,C_{\text{free}}\,V_m + K_p\,C_{\text{free}}\,V_{\text{PDMS}} = C_{\text{free}}\,V_m\left(1 + K_p\,\frac{V_{\text{PDMS}}}{V_m} + f_b\right).$$

Dividing through by $V_m$ proves the exact nominal-vs-free collapse factor:

$$f_{\text{free}} = \frac{C_{\text{free}}}{C_{\text{nom}}} = \frac{1}{1 + K_p\,\frac{V_{\text{PDMS}}}{V_m} + f_b}.$$

Two non-intuitive consequences follow immediately. First, **total dissolved concentration** measured by bulk LC-MS of extracted medium is $C_{\text{med,tot}} = C_{\text{free}}(1 + f_b)$, so adding serum ($f_b > 0$) *increases* bulk aqueous recovery $C_{\text{med,tot}}/C_{\text{nom}} = \frac{1 + f_b}{1 + f_b + K_p r_V}$ by competing against PDMS, yet still *reduces* biologically active $C_{\text{free}}$ because $f_b$ sits in the denominator! Second, in high-surface-area microchannels ($V_{\text{PDMS}}/V_m \propto h^{-1}$), shrinking channel height $h$ amplifies $r_V$ and accelerates free-drug collapse.

### 4.2 Crank 1D Slab Sorption Solution into PDMS Walls

Because typical PDMS device walls ($H_{\text{slab}} \sim 1\text{–}5\text{ mm}$) far exceed sub-hour diffusion distances, model transient uptake into the elastomer ($x \ge 0$) via Fick's second law with constant polymer diffusivity $D_{\text{PDMS}}$:

$$\frac{\partial C_p}{\partial t} = D_{\text{PDMS}}\,\frac{\partial^2 C_p}{\partial x^2}, \qquad C_p(x, 0) = 0, \qquad C_p(0, t) = K_p\,C_{\text{free}}, \qquad \lim_{x\to\infty} C_p(x, t) = 0.$$

Introduce Crank's Boltzmann similarity variable $\eta_s = \frac{x}{2\sqrt{D_{\text{PDMS}} t}}$, transforming the PDE into the ordinary differential equation $\frac{d^2 C_p}{d\eta_s^2} + 2\eta_s \frac{d C_p}{d\eta_s} = 0$. Integrating twice yields the exact semi-infinite penetration profile:

$$C_p(x, t) = K_p\,C_{\text{free}}\,\text{erfc}\!\left(\frac{x}{2\sqrt{D_{\text{PDMS}}\,t}}\right), \qquad \text{erfc}(u) = \frac{2}{\sqrt{\pi}}\int_u^\infty e^{-s^2}\,ds.$$

Evaluating Fick's first law at the wetted interface ($x = 0$) gives the instantaneous sorptive wall flux $J_w(t)$ and cumulative mass absorbed per unit wetted area $M_{\text{sorb}}(t)/A_{\text{wetted}}$:

$$J_w(t) = -D_{\text{PDMS}}\left.\frac{\partial C_p}{\partial x}\right|_{x=0} = K_p\,C_{\text{free}}\sqrt{\frac{D_{\text{PDMS}}}{\pi\,t}}, \qquad \frac{M_{\text{sorb}}(t)}{A_{\text{wetted}}} = \int_0^t J_w(\tau)\,d\tau = K_p\,C_{\text{free}}\left(2\sqrt{\frac{D_{\text{PDMS}}\,t}{\pi}}\right).$$

Thus the exact **Crank equivalent penetration depth** is $\delta_{\text{Crank}}(t) = \frac{2}{\sqrt{\pi}}\sqrt{D_{\text{PDMS}} t} \approx 1.128\sqrt{D_{\text{PDMS}} t}$, closely tracked by the characteristic RMS diffusion scale $\delta_{\text{sorp}}(t) = \sqrt{2 D_{\text{PDMS}} t} \approx 1.414\sqrt{D_{\text{PDMS}} t}$. For a closed static channel where liquid $C_{\text{free}}(t)$ depletes simultaneously ($V_m dC_{\text{free}}/dt = -A_{\text{wetted}} J_w(t)$ in protein-free buffer), solving via Laplace transform yields Crank's exact finite-bath depletion curve:

$$\frac{C_{\text{free}}(t)}{C_{\text{nom}}} = \exp\!\left(\gamma^2 t\right)\,\text{erfc}\!\left(\gamma\sqrt{t}\right), \qquad \gamma = \frac{K_p\,A_{\text{wetted}}}{V_m}\sqrt{D_{\text{PDMS}}}.$$

At long times ($\gamma\sqrt{t} \gg 1$), $\exp(u^2)\,\text{erfc}(u) \sim (\sqrt{\pi}\,u)^{-1}$, proving a slow $t^{-1/2}$ algebraic tail until diffusion reaches the finite slab boundary at $\tau_{\text{slab}} = H_{\text{slab}}^2 / (2 D_{\text{PDMS}})$!

### 4.3 Apparent $\text{EC}_{50}$ Right-Shift Artifact and Perfused Sorption Breakthrough

Because cellular receptors bind only unbound aqueous drug $C_{\text{free}} = f_{\text{free}} C_{\text{nom}}$, substituting $C_{\text{free}}$ into a Hill concentration–response curve $E = E_0 + \frac{(E_{\max} - E_0) C_{\text{free}}^n}{\text{EC}_{50,u}^n + C_{\text{free}}^n}$ leaves $E_0$, $E_{\max}$, and Hill slope $n$ untouched while dividing the denominator by $f_{\text{free}}^n$:

$$\text{EC}_{50,\text{app}} = \frac{\text{EC}_{50,u}}{f_{\text{free}}} = \text{EC}_{50,u}\left(1 + K_p\,\frac{V_{\text{PDMS}}}{V_m} + f_b\right).$$

On a logarithmic potency scale ($p\text{EC}_{50} = -\log_{10}(\text{EC}_{50})$), PDMS sorption produces a pure rightward shift:

$$\Delta p\text{EC}_{50} = p\text{EC}_{50,\text{app}} - p\text{EC}_{50,u} = -\log_{10}\!\left(1 + K_p\,\frac{V_{\text{PDMS}}}{V_m} + f_b\right).$$

When screening a library where lipophilic analogues have higher $K_p$ than polar scaffolds, unequal right-shifts can invert true potency rankings completely. In continuous single-pass perfusion at flow rate $Q$, comparing Crank wall uptake rate $A_{\text{wetted}} J_w(t)$ against convective inlet supply $Q C_{\text{in}}$ defines the transient **sorption Damkohler number**:

$$\text{Da}_{\text{sorp}}(t) = \frac{K_p\,A_{\text{wetted}}}{Q}\sqrt{\frac{D_{\text{PDMS}}}{\pi\,t}} \implies \frac{C_{\text{out}}(t)}{C_{\text{in}}} \approx \frac{1}{1 + \text{Da}_{\text{sorp}}(t)}.$$

Requiring outlet breakthrough $C_{\text{out}}/C_{\text{in}} \ge 0.90$ ($\text{Da}_{\text{sorp}} \le 1/9$) specifies the minimum pre-conditioning duration $t_{\text{pre}} = \frac{81\,K_p^2\,A_{\text{wetted}}^2\,D_{\text{PDMS}}}{\pi\,Q^2}$—showing why pre-equilibration scales quadratically with $K_p$ and $A_{\text{wetted}}/Q$!

## 5. Worked Example: Synthetic PDMS Sorption Free-Fraction, Crank Depth, and $\text{EC}_{50}$ Shift Audit

Consider a protein-free buffer ($f_{u,\text{med}} = 1.0$, $f_b = 0$) dosed at $C_{\text{nom}} = 10.0\ \mu\text{M}$ into a PDMS microchannel with wetted wall area $A_{\text{wetted}} = 0.400\text{ cm}^2$, media volume $V_{\text{med}} = 2.00 \times 10^{-3}\text{ cm}^3$ ($2.00\ \mu\text{L}$), compound partition coefficient $K_{\text{PDMS}} = 4.50$, and $D_{\text{PDMS}} = 2.00 \times 10^{-7}\text{ cm}^2/\text{s}$ over $t = 3600\text{ s}$:

1. **Penetration depth:** The RMS depth is $\delta_{\text{sorp}} = \sqrt{2 \times 2.00 \times 10^{-7} \times 3600} = \sqrt{1.44 \times 10^{-3}} = 0.03795\text{ cm}$ ($379.5\ \mu\text{m}$, smaller than a $2\text{ mm}$ slab), while the exact Crank semi-infinite equivalent depth is $\delta_{\text{Crank}} = 2\sqrt{2.00 \times 10^{-7} \times 3600 / \pi} = 0.03028\text{ cm}$ ($302.8\ \mu\text{m}$).
2. **Effective PDMS-to-media ratio:** Using $\delta_{\text{sorp}}$, $V_{\text{PDMS,eff}} = 0.400 \times 0.03795 = 0.01518\text{ cm}^3$, giving $r_{V,\text{eff}} = 0.01518 / (2.00 \times 10^{-3}) = 7.589$.
3. **True unbound concentration and $\text{EC}_{50}$ right-shift:** $f_{\text{free,app}} = \frac{1}{1 + 4.50 \times 7.589} = 0.02845$, so $C_{\text{free}} = 0.2845\ \mu\text{M}$ ($97.2\%$ lost to PDMS). A compound with true $\text{EC}_{50,u} = 0.200\ \mu\text{M}$ would shift rightward by $35.2\times$ ($\Delta p\text{EC}_{50} = -1.55\text{ log units}$) to an apparent $\text{EC}_{50,\text{app}} = 7.03\ \mu\text{M}$! Switching to a COC device with an elastomer gasket ($r_{V,\text{eff}} = 0.100$) raises $f_{\text{free,app}}$ to $1 / (1 + 4.50 \times 0.100) = 0.6897$ ($C_{\text{free}} = 6.90\ \mu\text{M}$) and contracts the artifact to only $1.45\times$.

## 6. Quantitative Scaling & Regime Comparison Table

| Polymer / Sorption Regime | Controlling Parameter / Criterion | Scaling Law | Bioassay & Potency Impact |
| --- | --- | --- | --- |
| Hydrophilic small molecule in PDMS | $K_p r_V \ll 0.1$ ($\log P \lesssim 1$) | $f_{\text{free}} \approx f_{u,\text{med}}$ | Negligible wall loss; nominal and unbound potencies match |
| Semi-infinite transient PDMS uptake | $\delta_{\text{Crank}}(t) \ll H_{\text{slab}}$ | $M_{\text{sorb}}/A = 2 K_p C_{\text{free}}\sqrt{D_{\text{PDMS}} t / \pi}$ | Ongoing $\sqrt{t}$ depletion; longer incubations drift $\text{EC}_{50,\text{app}}$ rightward |
| Finite-slab equilibrium PDMS | $t \gg H_{\text{slab}}^2 / (2 D_{\text{PDMS}})$ | $f_{\text{free}} = (1 + K_p V_{\text{PDMS}}/V_m + f_b)^{-1}$ | Severe free-fraction collapse ($90\text{–}99\%$ loss) when $K_p r_V \gg 1$ |
| Serum-buffered PDMS competition | $f_b \gg 1$, $K_p r_V \sim f_b$ | $C_{\text{med,tot}}/C_{\text{nom}} = \frac{1+f_b}{1+f_b+K_p r_V}$ | Bulk medium recovery rises, yet active $C_{\text{free}}$ remains depressed |
| Continuous-perfusion breakthrough | $\text{Da}_{\text{sorp}}(t) \le 0.11$ | $t_{\text{pre}} \propto K_p^2 (A_{\text{wetted}}/Q)^2 D_{\text{PDMS}}$ | Pre-conditioning saturates wall boundary layer; restores $C_{\text{out}} \to C_{\text{in}}$ |
| Low-sorption thermoplastic (COC/COP/glass) | $r_{V,\text{eff}} \to 0$ | $f_{\text{free}} \to f_{u,\text{med}}$ | Eliminates bulk sorption; requires separate oxygen-delivery engineering |

## 7. Model Breakdown & Experimental Confounders

Linear Henry partitioning and 1D Crank diffusion models fail under five common microfluidic confounders:

1. **Secondary desorption ("memory effect") during washout:** Because PDMS acts as a deep bulk reservoir, switching inlet medium back to drug-free buffer reverses the concentration gradient at $x = 0$, causing sorbed compound to bleed back out as $t^{-1/2}$ and prolonging apparent cellular toxicity during recovery phases.
2. **Uncured oligomer leaching into media:** Incomplete thermal curing leaves low-molecular-weight cyclic siloxane oligomers inside PDMS that leach into culture medium, partitioning into lipid membranes and confounding LC-MS quantification and cell signaling.
3. **Co-solvent swelling and nonlinear partitioning:** DMSO or ethanol co-solvents above $0.5\text{–}1\%$ swell the PDMS network, elevating $D_{\text{PDMS}}$ and altering $K_p$ nonlinearly across a serial dilution series if co-solvent concentration is not held strictly constant across doses.
4. **Barrier-coating delamination under cyclic strain:** Parylene-C, fluorinated silane, or sol–gel $\text{SiO}_2$ coatings suppress PDMS sorption in rigid channels, but microcracks form under cyclic lung- or gut-chip mechanical stretching, restoring rapid local bulk uptake.
5. **Non-operational scope boundaries:** All sorption, partitioning, and breakthrough models are synthetic bioassay calibration principles and do not justify clinical pharmacokinetic adjustments, human dosing calculations, or FDA/EMA regulatory bioequivalence claims.
