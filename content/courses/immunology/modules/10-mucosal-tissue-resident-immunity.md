# Mucosal and Tissue-Resident Immunity: sIgA Transcytosis and Stromal Compartmentalization

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Mucosal Architecture and Polymeric IgA (sIgA) Transcytosis

Mucosal surfaces (gastrointestinal, respiratory, and urogenital epithelia) represent the largest surface area interfacing with external antigens and commensal microbiota. To maintain immune exclusion without provoking destructive chronic inflammation, lamina propria plasma cells secrete **dimeric IgA** linked by a J chain. Dimeric IgA binds the **polymeric immunoglobulin receptor (pIgR)** on the basolateral epithelial surface, undergoes vesicular transcytosis across the epithelial cell, and is proteolytically cleaved at the apical lumen, releasing **secretory IgA (sIgA)** bound to the secretory component (which shields sIgA from luminal proteases).

Modeling basolateral pIgR binding as saturable Michaelis-Menten transport over epithelial area $A_{\text{ep}}$ with maximum specific transcytosis velocity $J_{\max}$ and half-saturation concentration $K_{M,\text{pIgR}}$ gives the luminal delivery flux $J_{\text{sIgA}}$:

$$J_{\text{sIgA}} = J_{\max} A_{\text{ep}} \frac{[\text{dIgA}]}{[\text{dIgA}] + K_{M,\text{pIgR}}}.$$

Inside a mucosal lumen of effective mucus volume $V_{\text{lum}}$ subject to mucociliary or peristaltic washout rate $k_{\text{wash}}$ and proteolytic decay $k_{\text{deg}}$, steady-state luminal sIgA concentration satisfies mass balance:

$$\frac{d[\text{sIgA}]_{\text{lum}}}{dt} = \frac{J_{\text{sIgA}}}{V_{\text{lum}}} - (k_{\text{wash}} + k_{\text{deg}}) [\text{sIgA}]_{\text{lum}} = 0 \implies [\text{sIgA}]_{\text{lum}}^* = \frac{J_{\text{sIgA}}}{V_{\text{lum}} (k_{\text{wash}} + k_{\text{deg}})}.$$

This single equation demonstrates why epithelial pIgR density, mucosal washout turnover, and lamina propria plasma-cell secretion jointly set luminal neutralization capacity.

## 2. Stromal Niches, Chemokine Gradients, and Péclet Transport

Secondary lymphoid organs and barrier tissues segregate B cells, T cells, and dendritic cells into discrete stromal compartments using immobilized and soluble **chemokine gradients** (CCL19/CCL21 on fibroblastic reticular cells in T-cell zones via CCR7; CXCL13 on FDCs in B-cell follicles via CXCR5). For a soluble chemokine of diffusivity $D$ cleared at first-order rate $k_{\text{clear}}$ across a tissue of scale $L$ with interstitial flow velocity $v$, two dimensionless ratios govern spatial patterning:
- **Reaction-diffusion decay length:** $\lambda_{\text{chem}} = \sqrt{D / k_{\text{clear}}}$, setting how far a gradient extends from its stromal source before binding/degradation extinguishes it.
- **Péclet number:** $\text{Pe} = \frac{v L}{D}$, comparing advective interstitial/lymphatic washout against diffusive spreading. When $\text{Pe} \ll 1$ (paracortical niche), stable symmetric diffusive gradients guide chemotaxis; when $\text{Pe} \gg 1$ (lymphatic sinus flow), convective shear sweeps soluble signals downstream unless chemokines are immobilized on stromal heparan-sulfate proteoglycans.

## 3. Tissue-Resident Memory ($T_{\text{RM}}$) Two-Compartment Retention

Following barrier antigen resolution, a subset of effector T cells downregulates egress receptor S1PR1 (via CD69 expression) and downregulates lymphoid homing receptors (CCR7, CD62L), establishing non-recirculating **tissue-resident memory ($T_{\text{RM}}$)** pools. In a two-compartment exchange model between circulating blood/lymph pool $C$ and tissue niche $R$ with recruitment rate $k_{\text{in}}$, tissue egress rate $k_{\text{egress}}$, and local attrition rate $d_R$:

$$\frac{dR}{dt} = k_{\text{in}} C - (k_{\text{egress}} + d_R) R \implies R^* = \frac{k_{\text{in}} C}{k_{\text{egress}} + d_R}.$$

Suppressing egress ($k_{\text{egress}} \to 0$) raises steady-state local memory density by $(k_{\text{egress,ctrl}} + d_R) / d_R$, explaining why CD69-mediated S1PR1 blockade dramatically concentrates barrier surveillance without expanding systemic blood counts.

## 4. Worked Example: Synthetic Mucosal Barrier `SynthMuc-10`

Consider a synthetic mucosal surface `SynthMuc-10` with epithelial area $A_{\text{ep}} = 100\text{ cm}^2$, $J_{\max} = 0.060\text{ nmol/(cm}^2\cdot\text{h)}$, $K_{M,\text{pIgR}} = 40.0\text{ nM}$, basolateral $[\text{dIgA}] = 120.0\text{ nM}$, mucus volume $V_{\text{lum}} = 0.050\text{ L}$, washout $k_{\text{wash}} = 0.45\text{ h}^{-1}$, and degradation $k_{\text{deg}} = 0.05\text{ h}^{-1}$.

1. **Transcytosis flux:**
   $$J_{\text{sIgA}} = (0.060)(100) \frac{120.0}{120.0 + 40.0} = 6.00 \times 0.750 = 4.50\text{ nmol/h}.$$
2. **Steady-state luminal concentration:**
   $$[\text{sIgA}]_{\text{lum}}^* = \frac{4.50\text{ nmol/h}}{0.050\text{ L} \times (0.45 + 0.05)\text{ h}^{-1}} = \frac{4.50}{0.0250} = 180.0\text{ nM}.$$
3. **Stromal chemokine scaling:** For a synthetic chemokine with $D = 50.0\ \mu\text{m}^2/\text{s}$, $k_{\text{clear}} = 0.020\text{ s}^{-1}$, $L = 100\ \mu\text{m}$, and $v = 0.25\ \mu\text{m/s}$,
   $$\lambda_{\text{chem}} = \sqrt{\frac{50.0}{0.020}} = 50.0\ \mu\text{m}, \qquad \text{Pe} = \frac{0.25 \times 100}{50.0} = 0.500.$$

## 5. Model Assumptions and Non-Operational Boundaries

Single-compartment luminal well-mixing neglects mucus layer stratification, peristaltic heterogeneity, and commensal-specific sIgA affinity differences; two-compartment $T_{\text{RM}}$ equations ignore local homeostatic proliferation. All values (`SynthMuc-10`) are synthetic teaching examples; no mucosal vaccine formulation, clinical microbiome intervention, or human dosing protocols are included.
