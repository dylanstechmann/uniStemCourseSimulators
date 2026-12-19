# Immunoglobulin Structure, Monovalent Affinity vs. Multivalent Avidity, and Fc Effector Kinetics

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Immunoglobulin Architecture and Monovalent Binding Kinetics

An immunoglobulin G (IgG) molecule is a symmetric heterotetramer of two heavy and two light chains organized into two identical **Fab** (fragment antigen-binding) arms joined via a flexible hinge to one **Fc** (fragment crystallizable) stem. Variable domains ($V_H, V_L$) form the complementarity-determining regions (CDRs) governing antigen recognition, while constant domains ($C_H 1\text{–}C_H 3$) determine isotype (IgM, IgD, IgG1–4, IgA, IgE), oligomerization state (pentameric/hexameric IgM, dimeric secretory IgA), and Fc-receptor / complement engagement.

For a single Fab arm binding a monomeric soluble epitope at concentration $[L]$ with association rate $k_{\text{on}}$ and dissociation rate $k_{\text{off}}$, the intrinsic **monovalent affinity** is quantified by $K_{d,1}$ (and association constant $K_{a,1} = 1/K_{d,1}$), while pseudo-first-order association traces relax at observed rate $k_{\text{obs}}$:

$$K_{d,1} = \frac{k_{\text{off}}}{k_{\text{on}}}, \qquad k_{\text{obs}} = k_{\text{on}}[L] + k_{\text{off}}.$$

Measuring $k_{\text{obs}}$ across several ligand concentrations yields a straight line whose slope is $k_{\text{on}}$ and whose intercept is $k_{\text{off}}$—a standard kinetic extraction in synthetic surface plasmon resonance (SPR) models.

## 2. Multivalent Avidity Enhancement ($K_{\text{eff}}$)

When an intact bivalent IgG binds a surface displaying densely spaced epitopes (such as a viral capsid or coated plate), binding of the first Fab arm tethers the second Fab arm within a small hinge-swept volume, creating a high **effective local epitope concentration** $C_{\text{eff}}$ (often in the hundreds of nanomolar to micromolar range). In a simplified two-step thermodynamic model (ignoring statistical factor 2/0.5 when folded into $C_{\text{eff}}$), the overall apparent association constant $K_{a,\text{eff}}$ and apparent dissociation constant $K_{d,\text{eff}}$ satisfy:

$$K_{a,\text{eff}} = K_{a,1} \left(1 + K_{a,1} C_{\text{eff}}\right) \implies K_{d,\text{eff}} = \frac{K_{d,1}}{1 + C_{\text{eff}} / K_{d,1}}.$$

The **avidity enhancement factor** $\alpha_{\text{avidity}} = K_{d,1} / K_{d,\text{eff}} = 1 + C_{\text{eff}} / K_{d,1}$ shows two distinct regimes:
- **Sparsely spaced epitopes ($C_{\text{eff}} \ll K_{d,1}$):** Bivalent bridging is geometrically unattainable, so $K_{d,\text{eff}} \approx K_{d,1}$ (pure monovalent affinity).
- **Densely arrayed epitopes ($C_{\text{eff}} \gg K_{d,1}$):** $K_{d,\text{eff}} \approx K_{d,1}^2 / C_{\text{eff}}$. Even a modest monovalent IgM Fab ($K_{d,1} \sim 1\ \mu\text{M}$) gains orders of magnitude in apparent avidity when five or ten Fab arms engage repetitive surface epitopes simultaneously, dramatically slowing macroscopic dissociation because both/all bound arms must unbind before the antibody diffuses away.

## 3. Fc Receptor Balance and FcRn Half-Life Extension

Fc domains engage activating Fc$\gamma$ receptors (Fc$\gamma$RI, Fc$\gamma$RIIa, Fc$\gamma$RIIIa, bearing ITAM motifs) and the inhibitory Fc$\gamma$RIIb receptor (bearing an ITIM motif). Effector triggering reflects the dimensionless **activating-to-inhibitory ($A/I$) binding ratio** weighted by receptor affinities and expression levels. In addition, the neonatal Fc receptor (**FcRn**) binds IgG Fc at acidic endosomal pH ($\approx 6.0$) and releases it at extracellular pH ($\approx 7.4$), rescuing internalized IgG from lysosomal degradation. If basal pinocytic clearance proceeds at rate $k_{\text{clear}}$ and FcRn salvages a fraction $f_{\text{FcRn}}$ of internalized IgG, the effective clearance rate drops to $k_{\text{eff}} = k_{\text{clear}}(1 - f_{\text{FcRn}})$, extending circulatory half-life to:

$$t_{1/2,\text{FcRn}} = \frac{\ln(2)}{k_{\text{clear}}(1 - f_{\text{FcRn}})}.$$

## 4. Worked Example: Synthetic Antibody `SynthAb-6`

Consider a synthetic IgG1 construct `SynthAb-6` with monovalent Fab kinetics $k_{\text{on}} = 4.0 \times 10^5\text{ M}^{-1}\text{s}^{-1}$ and $k_{\text{off}} = 8.0 \times 10^{-3}\text{ s}^{-1}$, tested on a dense antigen array providing effective local concentration $C_{\text{eff}} = 600\text{ nM}$. Separately, its FcRn recycling model has basal clearance $k_{\text{clear}} = 0.231\text{ day}^{-1}$ and recycling fraction $f_{\text{FcRn}} = 0.85$.

1. **Monovalent $K_{d,1}$:**
   $$K_{d,1} = \frac{8.0 \times 10^{-3}}{4.0 \times 10^5} = 2.0 \times 10^{-8}\text{ M} = 20.0\text{ nM}.$$
2. **Pseudo-first-order relaxation rate at $[L] = 50.0\text{ nM}$:**
   $$k_{\text{obs}} = (4.0 \times 10^5)(5.0 \times 10^{-8}) + 8.0 \times 10^{-3} = 0.0200 + 0.0080 = 0.0280\text{ s}^{-1}.$$
3. **Bivalent effective $K_{d,\text{eff}}$ and enhancement:**
   $$K_{d,\text{eff}} = \frac{20.0}{1 + 600 / 20.0} = \frac{20.0}{31.0} = 0.6452\text{ nM}, \qquad \alpha_{\text{avidity}} = 31.0.$$
4. **FcRn-extended half-life:** Without FcRn ($f_{\text{FcRn}} = 0$), $t_{1/2} = \ln(2)/0.231 = 3.00\text{ days}$. With $f_{\text{FcRn}} = 0.85$, effective clearance is $0.231 \times 0.15 = 0.03465\text{ day}^{-1}$, extending half-life to $t_{1/2,\text{FcRn}} = \ln(2)/0.03465 = 20.00\text{ days}$.

## 5. Model Assumptions and Non-Operational Boundaries

The scalar $C_{\text{eff}}$ model assumes flexible hinge reach without steric clash, receptor-cluster depletion, or mass-transport limitations in SPR channels. All antibody parameters (`SynthAb-6`) are synthetic educational constructs; this reading excludes human monoclonal antibody dosing, clinical pharmacokinetics, regulatory biologics dossiers, and wet-lab SPR protocols.
