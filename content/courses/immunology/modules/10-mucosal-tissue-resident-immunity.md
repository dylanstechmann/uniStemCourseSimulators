# Mucosal and Tissue-Resident Immunity: sIgA Transcytosis and Stromal Compartmentalization

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Mucosal Architecture and Polymeric IgA (sIgA) Transcytosis

Mucosal surfaces (gastrointestinal, respiratory, and urogenital epithelia) represent the largest interface with external antigens and commensal microbiota. To enforce immune exclusion without chronic inflammatory damage, lamina propria plasma cells secrete **dimeric IgA** joined by a J chain. Dimeric IgA binds the **polymeric immunoglobulin receptor (pIgR)** on the basolateral membrane, undergoes vesicular transcytosis across the epithelial monolayer, and is cleaved apically to release **secretory IgA (sIgA)** bound to the protease-resistant secretory component.

Modeling basolateral pIgR transport as saturable Michaelis-Menten flux over epithelial area $A_{\text{ep}}$ with maximum specific transcytosis velocity $J_{\max}$ and half-saturation constant $K_{M,\text{pIgR}}$ gives luminal delivery rate:

$$J_{\text{sIgA}} = J_{\max} A_{\text{ep}} \frac{[\text{dIgA}]}{[\text{dIgA}] + K_{M,\text{pIgR}}}.$$

In a mucosal lumen of effective mucus volume $V_{\text{lum}}$ subject to mucociliary/peristaltic washout $k_{\text{wash}}$ and proteolytic decay $k_{\text{deg}}$, steady-state luminal sIgA obeys:

$$\frac{d[\text{sIgA}]_{\text{lum}}}{dt} = \frac{J_{\text{sIgA}}}{V_{\text{lum}}} - (k_{\text{wash}} + k_{\text{deg}})[\text{sIgA}]_{\text{lum}} = 0 \implies [\text{sIgA}]_{\text{lum}}^* = \frac{J_{\text{sIgA}}}{V_{\text{lum}}(k_{\text{wash}} + k_{\text{deg}})}.$$

## 2. Stromal Niches, Chemokine Gradients, and Péclet Transport

Lymphoid organs and mucosal stromata segregate lymphocytes using immobilized and soluble **chemokine gradients** (CCL19/CCL21 via CCR7 in T-cell zones; CXCL13 via CXCR5 in B-cell follicles). For a soluble chemokine of diffusivity $D$ cleared at first-order rate $k_{\text{clear}}$ across length scale $L$ under interstitial flow velocity $v$:
- **Reaction-diffusion decay length:** $\lambda_{\text{chem}} = \sqrt{D / k_{\text{clear}}}$.
- **Péclet number:** $\text{Pe} = v L / D$, comparing convective washout to diffusive spreading. Low $\text{Pe} \ll 1$ preserves symmetric diffusive gradients; high $\text{Pe} \gg 1$ sweeps soluble factors downstream unless anchored on heparan-sulfate proteoglycans.

## 3. Tissue-Resident Memory ($T_{\text{RM}}$) Two-Compartment Retention

Following infection resolution, tissue-localized T cells upregulate CD69—which binds and internalizes the sphingosine-1-phosphate egress receptor **S1PR1**—and downregulate CCR7/CD62L, establishing non-recirculating **tissue-resident memory ($T_{\text{RM}}$)** sentinels. Between circulating blood/lymph pool $C$ and tissue niche $R$ with recruitment $k_{\text{in}}$, egress $k_{\text{egress}}$, and local attrition $d_R$:

$$\frac{dR}{dt} = k_{\text{in}} C - (k_{\text{egress}} + d_R) R \implies R^* = \frac{k_{\text{in}} C}{k_{\text{egress}} + d_R}.$$

Suppressing egress ($k_{\text{egress}} \to 0$) concentrates local barrier immunity by $(k_{\text{egress,ctrl}} + d_R)/d_R$ without expanding circulating pools.

## 4. First-Principles Derivation: pIgR Transcytosis Kinetics, Compartmental $T_{\text{RM}}$ Dynamics, and Barrier Damköhler Clearance

### 4.1 Saturable pIgR Transcytosis and Luminal Equilibration Kinetics

Let $\sigma_T = \sigma_F + \sigma_B$ be total basolateral pIgR surface density (free $\sigma_F$ plus dIgA-bound $\sigma_B$). Dimeric IgA binds basolateral pIgR at rate $k_{\text{on}}[\text{dIgA}]$, dissociates at rate $k_{\text{off}}$, and is irreversibly transcytosed and apically cleaved at vesicular turnover rate $k_{\text{trans}}$ (with resynthesis replenishing free basolateral pIgR at steady state):

$$\frac{d\sigma_B}{dt} = k_{\text{on}}[\text{dIgA}] (\sigma_T - \sigma_B) - (k_{\text{off}} + k_{\text{trans}}) \sigma_B = 0 \implies \sigma_B^* = \sigma_T \frac{[\text{dIgA}]}{[\text{dIgA}] + K_{M,\text{pIgR}}},$$

where $K_{M,\text{pIgR}} = (k_{\text{off}} + k_{\text{trans}})/k_{\text{on}}$ is the Briggs-Haldane transport constant and $J_{\max} = k_{\text{trans}} \sigma_T$ is maximal apical flux per unit epithelial area. Integrating the linear luminal mass-balance ODE from an initially depleted lumen ($[\text{sIgA}]_{\text{lum}}(0) = 0$) yields exact exponential replenishment:

$$[\text{sIgA}]_{\text{lum}}(t) = [\text{sIgA}]_{\text{lum}}^* \left\{1 - \exp\!\left[-(k_{\text{wash}} + k_{\text{deg}}) t\right]\right\}, \qquad \tau_{\text{lum}} = \frac{1}{k_{\text{wash}} + k_{\text{deg}}}.$$

Notice that although rapid mucociliary clearance ($k_{\text{wash}}$) depresses steady-state concentration $[\text{sIgA}]_{\text{lum}}^*$, it simultaneously shortens the recovery time constant $\tau_{\text{lum}}$ after acute antigen-mediated depletion.

### 4.2 Compartmental $T_{\text{RM}}$ Migration-Retention ODE and Enrichment Ratio

Extend the tissue-memory compartment $R(t)$ to include slow homeostatic self-renewal at per-capita rate $r_R$ (driven by epithelial IL-15 and TGF-$\beta$, with $r_R < d_R + k_{\text{egress}}$ so the niche remains bounded without antigen) coupled to circulating memory pool $C(t)$:

$$\frac{dR}{dt} = k_{\text{in}} C(t) - \left(k_{\text{egress}} + d_R - r_R\right) R(t).$$

Under constant systemic supply $C(t) = C^*$, the exact steady-state tissue-to-blood partition ratio and relaxation eigenvalue are:

$$\frac{R^*}{C^*} = \frac{k_{\text{in}}}{k_{\text{egress}} + d_R - r_R}, \qquad \lambda_{\text{RM}} = -\left(k_{\text{egress}} + d_R - r_R\right) < 0.$$

Comparing a CD69-high $T_{\text{RM}}$ population (low egress $k_{\text{egress,RM}}$) against recirculating effector-memory cells ($k_{\text{egress,EM}} \gg d_R$) defines the dimensionless **retention enrichment factor**:

$$\mathcal{E}_{\text{RM}} = \frac{R^*_{\text{RM}}}{R^*_{\text{EM}}} = \frac{k_{\text{egress,EM}} + d_R - r_R}{k_{\text{egress,RM}} + d_R - r_R}.$$

When CD69/S1PR1 blockade drives $k_{\text{egress,RM}} \to 0$ and stromal IL-15 nearly balances local death ($d_R - r_R \ll k_{\text{egress,EM}}$), $\mathcal{E}_{\text{RM}}$ rises by an order of magnitude or more while tissue turnover slows to timescale $\tau_{\text{RM}} = (d_R - r_R)^{-1}$ (months to years), locking sentinel immunity directly at prior infection portals.

### 4.3 Barrier Reaction-Advection-Diffusion Equation and Damköhler Clearance Ratio

Consider a soluble pathogen factor or antigen penetrating inward along coordinate $x \in [0, L]$ across a mucosal mucus/stromal layer of thickness $L$ (from lumen $x = 0$ toward epithelium $x = L$) with diffusivity $D$, inward fluid advection $v \ge 0$, and first-order sIgA entrapment/proteolytic clearance rate $k_{\text{clear}}$. Steady-state 1D conservation obeys:

$$D \frac{d^2 c}{dx^2} - v \frac{dc}{dx} - k_{\text{clear}} c = 0.$$

Rescaling $\xi = x / L \in [0, 1]$ collapses all transport parameters into two fundamental dimensionless numbers—the **Péclet number** $\text{Pe}$ and the **diffusive Damköhler number** $\text{Da}_{\text{II}}$ (with advective Damköhler number $\text{Da}_{\text{I}} = \text{Da}_{\text{II}} / \text{Pe}$):

$$\frac{d^2 c}{d\xi^2} - \text{Pe}\,\frac{dc}{d\xi} - \text{Da}_{\text{II}}\,c = 0, \qquad \text{Pe} = \frac{v L}{D}, \qquad \text{Da}_{\text{II}} = \frac{k_{\text{clear}} L^2}{D} = \left(\frac{L}{\lambda_{\text{chem}}}\right)^2.$$

Substituting $c(\xi) \propto e^{r \xi}$ yields the characteristic equation $r^2 - \text{Pe}\,r - \text{Da}_{\text{II}} = 0$, with strictly negative decaying root $r_- = \frac{\text{Pe} - \sqrt{\text{Pe}^2 + 4\,\text{Da}_{\text{II}}}}{2} < 0$. For a thick barrier with luminal boundary concentration $c(0) = c_0$, the spatial attenuation magnitude $r_{\text{att}} = -r_- > 0$ gives epithelial transmission fraction:

$$\frac{c(L)}{c(0)} = \exp(-r_{\text{att}}) = \exp\!\left(-\frac{\sqrt{\text{Pe}^2 + 4\,\text{Da}_{\text{II}}} - \text{Pe}}{2}\right).$$

Inspect both asymptotic limits:
- **Diffusion-controlled barrier ($\text{Pe} \ll \sqrt{\text{Da}_{\text{II}}}$):** $r_{\text{att}} \approx \sqrt{\text{Da}_{\text{II}}} = L / \lambda_{\text{chem}}$, so clearance demands a mucus thickness $L$ exceeding several reaction-diffusion lengths $\lambda_{\text{chem}}$.
- **Inward-advection-dominated breach ($\text{Pe} \gg \sqrt{\text{Da}_{\text{II}}}$):** Expanding $\sqrt{\text{Pe}^2 + 4\text{Da}_{\text{II}}} \approx \text{Pe} + 2\text{Da}_{\text{II}}/\text{Pe}$ yields $r_{\text{att}} \approx \text{Da}_{\text{II}}/\text{Pe} = k_{\text{clear}} L / v = \text{Da}_{\text{I}}$; strong inward convection reduces barrier exclusion unless $k_{\text{clear}}$ scales up proportionally.

## 5. Worked Example: Synthetic Mucosal Barrier `SynthMuc-10`

Consider synthetic mucosal surface `SynthMuc-10` with $A_{\text{ep}} = 100\text{ cm}^2$, $J_{\max} = 0.060\text{ nmol/(cm}^2\cdot\text{h)}$, $K_{M,\text{pIgR}} = 40.0\text{ nM}$, $[\text{dIgA}] = 120.0\text{ nM}$, $V_{\text{lum}} = 0.050\text{ L}$, $k_{\text{wash}} = 0.45\text{ h}^{-1}$, and $k_{\text{deg}} = 0.05\text{ h}^{-1}$.

1. **Transcytosis flux:** $J_{\text{sIgA}} = (0.060)(100)\frac{120.0}{160.0} = 4.50\text{ nmol/h}$.
2. **Steady-state luminal sIgA and relaxation time:** $[\text{sIgA}]_{\text{lum}}^* = 4.50 / (0.050 \times 0.50) = 180.0\text{ nM}$, with equilibration timescale $\tau_{\text{lum}} = 1/0.50 = 2.00\text{ h}$.
3. **Stromal chemokine and Damköhler scaling:** With $D = 50.0\ \mu\text{m}^2/\text{s}$, $k_{\text{clear}} = 0.020\text{ s}^{-1}$, $L = 100\ \mu\text{m}$, and inward $v = 0.25\ \mu\text{m/s}$, $\lambda_{\text{chem}} = \sqrt{50.0/0.020} = 50.0\ \mu\text{m}$, $\text{Pe} = 0.25(100)/50.0 = 0.500$, and $\text{Da}_{\text{II}} = (100/50.0)^2 = 4.00$. Thus $r_{\text{att}} = (\sqrt{0.25 + 16.0} - 0.500)/2 = 1.766$, attenuating epithelial arrival to $c(L)/c(0) = e^{-1.766} = 0.171$ (82.9% barrier exclusion).

## 6. Quantitative Scaling & Regime Comparison Table

| Mucosal / Stromal Regime | Dimensionless Number | Governing Expression | Physiological Implication |
| --- | --- | --- | --- |
| Sub-saturated pIgR transport | $[\text{dIgA}] \ll K_{M,\text{pIgR}}$ | $J_{\text{sIgA}} \propto [\text{dIgA}]$ | Luminal sIgA tracks lamina propria plasma-cell output linearly |
| Saturated pIgR ceiling | $[\text{dIgA}] \gg K_{M,\text{pIgR}}$ | $J_{\text{sIgA}} \to J_{\max} A_{\text{ep}}$ | Epithelial pIgR expression bottlenecks mucosal antibody export |
| Diffusion-limited barrier | $\text{Pe} \ll \sqrt{\text{Da}_{\text{II}}}$ | $c(L)/c(0) \approx e^{-L/\lambda_{\text{chem}}}$ | Effective immune exclusion whenever $L \gtrsim 2\text{–}3\,\lambda_{\text{chem}}$ |
| Advection-driven breach | $\text{Pe} \gg \sqrt{\text{Da}_{\text{II}}}$ | $c(L)/c(0) \approx e^{-\text{Da}_{\text{I}}}$ | Rapid inward convection defeats weak enzymatic/sIgA clearance |
| CD69+ $T_{\text{RM}}$ niche locking | $k_{\text{egress,RM}} \ll k_{\text{egress,EM}}$ | $\mathcal{E}_{\text{RM}} = \frac{k_{\text{egress,EM}} + d_R - r_R}{k_{\text{egress,RM}} + d_R - r_R}$ | High local sentinel enrichment decoupled from blood T-cell titers |

## 7. Model Breakdown & Experimental Confounders

Well-mixed luminal and homogeneous 1D barrier models break down under four realistic confounders:
1. **Stratified two-layer mucus rheology:** Colonic and airway mucus separates into a dense, virtually sterile inner adherent layer ($D_{\text{inner}} \ll D_{\text{outer}}$) and a loose outer mobile layer; lumping both into a single diffusivity $D$ misestimates epithelial exclusion.
2. **sIgA steric cross-linking ("enchained growth"):** Rather than acting as simple first-order clearance $k_{\text{clear}}$, multivalent sIgA cross-links dividing bacteria into clonal clumps that accelerate peristaltic washout nonlinearly as microbial density increases.
3. **Niche-competition saturation for $T_{\text{RM}}$ survival:** Epithelial survival factors (IL-15, TGF-$\beta$) impose a finite tissue carrying capacity $R_{\max}$, so sequential infections displace older $T_{\text{RM}}$ clones rather than adding indefinitely according to a linear ODE.
4. **Non-operational scope boundaries:** All values (`SynthMuc-10`) are synthetic teaching examples; no mucosal vaccine formulation, clinical microbiome intervention, or human dosing protocols are included.
