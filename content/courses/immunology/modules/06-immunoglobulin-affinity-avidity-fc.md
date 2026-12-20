# Immunoglobulin Structure, Monovalent Affinity vs. Multivalent Avidity, and Fc Effector Kinetics

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Immunoglobulin Architecture and Monovalent Binding Kinetics

An immunoglobulin G (IgG) molecule is a symmetric heterotetramer of two heavy and two light chains organized into two identical **Fab** (fragment antigen-binding) arms joined via a flexible hinge to one **Fc** (fragment crystallizable) stem. Variable domains ($V_H, V_L$) form the complementarity-determining regions (CDRs) governing antigen recognition, while constant domains ($C_H 1\text{–}C_H 3$) determine isotype (IgM, IgD, IgG1–4, IgA, IgE), oligomerization state (pentameric/hexameric IgM, dimeric secretory IgA), and Fc-receptor / complement engagement.

For a single Fab arm binding a monomeric soluble epitope at concentration $[L]$ with association rate $k_{\text{on}}$ and dissociation rate $k_{\text{off}}$, intrinsic **monovalent affinity** is quantified by $K_{d,1}$ (association constant $K_{a,1} = 1/K_{d,1}$), and pseudo-first-order association traces relax at observed rate $k_{\text{obs}}$:

$$K_{d,1} = \frac{k_{\text{off}}}{k_{\text{on}}}, \qquad k_{\text{obs}} = k_{\text{on}}[L] + k_{\text{off}}.$$

Measuring $k_{\text{obs}}$ across ligand concentrations yields a straight line with slope $k_{\text{on}}$ and intercept $k_{\text{off}}$, the foundational kinetic extraction in synthetic surface plasmon resonance (SPR) models.

## 2. Multivalent Avidity Enhancement ($K_{d,\text{eff}}$)

When an intact bivalent IgG binds a surface displaying densely spaced epitopes, binding of the first Fab arm tethers the second Fab arm within a small hinge-swept volume, creating a high **effective local epitope concentration** $C_{\text{eff}}$ (hundreds of nanomolar to micromolar). Folding statistical multiplicity into $C_{\text{eff}}$, overall apparent association constant $K_{a,\text{eff}}$ and apparent dissociation constant $K_{d,\text{eff}}$ satisfy:

$$K_{a,\text{eff}} = K_{a,1}\left(1 + K_{a,1} C_{\text{eff}}\right) \implies K_{d,\text{eff}} = \frac{K_{d,1}}{1 + C_{\text{eff}}/K_{d,1}}.$$

The **avidity enhancement factor** $\alpha_{\text{avidity}} = K_{d,1}/K_{d,\text{eff}} = 1 + C_{\text{eff}}/K_{d,1}$ separates two limits: on sparse epitopes ($C_{\text{eff}} \ll K_{d,1}$), $K_{d,\text{eff}} \approx K_{d,1}$ (pure monovalent affinity); on dense arrays ($C_{\text{eff}} \gg K_{d,1}$), $K_{d,\text{eff}} \approx K_{d,1}^2/C_{\text{eff}}$, boosting apparent binding strength by orders of magnitude.

## 3. Fc Receptor Balance and FcRn Half-Life Extension

Fc domains engage activating Fc$\gamma$ receptors (Fc$\gamma$RI, Fc$\gamma$RIIa, Fc$\gamma$RIIIa bearing ITAM motifs) and inhibitory Fc$\gamma$RIIb (bearing an ITIM motif), governed by an **activating-to-inhibitory ($A/I$) signaling ratio**. Meanwhile, the neonatal Fc receptor (**FcRn**) binds IgG Fc at acidic endosomal pH ($\approx 6.0$) and releases it at extracellular pH ($\approx 7.4$), rescuing internalized IgG from lysosomal degradation. If basal pinocytic clearance proceeds at rate $k_{\text{clear}}$ and FcRn salvages fraction $f_{\text{FcRn}}$, circulatory half-life extends to:

$$t_{1/2,\text{FcRn}} = \frac{\ln(2)}{k_{\text{clear}}(1 - f_{\text{FcRn}})}.$$

## 4. First-Principles Derivation: Statistical Avidity Enhancement (IgG vs. IgM) and Fc$\gamma$R $A/I$ Signaling Ratio

### 4.1 Microstate Partition Function for Bivalent IgG and Decavalent IgM Avidity

Consider a bivalent antibody $A$ in solution (concentration $[A]$) engaging immobilized epitopes $E$ on a rigid surface with intrinsic single-site dissociation constant $K_{d,1} = k_{\text{off}}/k_{\text{on}}$ and microscopic intramolecular ring-closure effective molarity $c_{\text{eff}}$. Two bound surface microstates exist:
1. **Singly bound state ($AE_1$):** Either of the two identical Fab arms can initiate capture (degeneracy 2), whereas only the single engaged arm can dissociate (degeneracy 1). Thus $[AE_1] = 2\frac{[A][E]}{K_{d,1}}$.
2. **Doubly bound bridged state ($AE_2$):** From $AE_1$, the lone free Fab arm explores a hinge-swept hemisphere of volume $V_{\text{hinge}}$ containing a second accessible epitope at local concentration $c_{\text{eff}}$, closing the bridge at rate $k_{\text{on}} c_{\text{eff}}$. Conversely, *either* of the two bound arms can dissociate first (rate $2 k_{\text{off}}$). Detailed balance therefore requires:

$$k_{\text{on}} c_{\text{eff}} [AE_1] = 2 k_{\text{off}} [AE_2] \implies [AE_2] = \frac{c_{\text{eff}}}{2 K_{d,1}} [AE_1] = \frac{c_{\text{eff}}}{K_{d,1}^2} [A][E].$$

Summing both bound microstates yields total surface-bound antibody $[A_{\text{bound}}] = [AE_1] + [AE_2]$:

$$\frac{[A_{\text{bound}}]}{[A][E]} = \frac{2}{K_{d,1}} \left(1 + \frac{c_{\text{eff}}}{2 K_{d,1}}\right) \implies K_{d,\text{av}} = \frac{K_{d,1}}{2 \left(1 + \frac{c_{\text{eff}}}{2 K_{d,1}}\right)}.$$

Absorbing the factor of $1/2$ into the phenomenological scalar $C_{\text{eff}}$ recovers the compact form $K_{d,\text{eff}} = K_{d,1}/(1 + C_{\text{eff}}/K_{d,1})$, and in the high-density bridging regime ($c_{\text{eff}} \gg 2 K_{d,1}$) both forms converge to the quadratic avidity scaling $K_{d,\text{av}} \approx K_{d,1}^2 / c_{\text{eff}}$.

For a pentameric (decavalent, $v = 10$ Fab arms) IgM molecule engaging $m \le v$ spatially accessible surface epitopes sequentially, each additional intramolecular ring closure multiplies the association constant by $c_{\text{eff},j}/K_{d,1}$ (modulo combinatorial arm-selection factors $\binom{v}{m}$):

$$K_{a,\text{av}}^{(m)} = \frac{1}{K_{d,1}} \prod_{j=1}^{m-1} \frac{c_{\text{eff},j}}{K_{d,1}} \implies K_{d,\text{av}}^{(m)} \propto \frac{K_{d,1}^m}{c_{\text{eff}}^{m-1}}.$$

Crucially, multivalent avidity alters *dissociation* far more strongly than association: initial capture still proceeds at diffusion-limited $k_{\text{on}}$, whereas complete detachment requires every engaged arm to unbind before any tethered arm rebinds, suppressing macroscopic off-rate roughly as $k_{\text{off,eff}} \approx k_{\text{off}}/(1 + C_{\text{eff}}/K_{d,1})$. Thus even a germline pentameric IgM with weak monovalent $K_{d,1} = 1\ \mu\text{M}$ engaging $m = 4$ epitopes at $c_{\text{eff}} = 10\ \mu\text{M}$ achieves $K_{d,\text{av}}^{(4)} \sim 10^{-9}\text{ M}$ (nanomolar avidity).

### 4.2 Fc$\gamma$R Activating/Inhibitory ($A/I$) Signaling Ratio and FcRn Salvage ODE

On an innate effector cell (macrophage or NK cell) co-expressing activating Fc$\gamma$R density $R_{\text{act}}$ (dissociation constant $K_{d,\text{act}}$) and inhibitory Fc$\gamma$RIIb density $R_{\text{inh}}$ ($K_{d,\text{inh}}$), multivalent immune complexes at effective Fc concentration $[C]$ occupy each receptor class according to $\theta_j = [C]/([C] + K_{d,j})$. Net intracellular phosphorylation balances Syk/ITAM recruitment against SHIP-1/ITIM phosphatase recruitment via the **receptor-weighted $A/I$ signaling ratio**:

$$\mathcal{R}_{A/I}([C]) = \frac{R_{\text{act}} \theta_{\text{act}}}{R_{\text{inh}} \theta_{\text{inh}}} = \frac{R_{\text{act}}}{R_{\text{inh}}} \left(\frac{[C] + K_{d,\text{inh}}}{[C] + K_{d,\text{act}}}\right).$$

Inspect two limiting regimes of this exact expression:
- **Sub-saturating immune complexes ($[C] \ll K_{d,\text{act}}, K_{d,\text{inh}}$):** $\mathcal{R}_{A/I} \to \frac{R_{\text{act}}}{R_{\text{inh}}} \frac{K_{d,\text{inh}}}{K_{d,\text{act}}}$, reducing directly to the Nimmerjahn-Ravetch intrinsic isotype affinity ratio $A/I = K_{a,\text{act}}/K_{a,\text{inh}}$ weighted by surface receptor expression.
- **High-concentration saturation ($[C] \gg K_{d,\text{inh}}$):** Both receptors saturate ($\theta_{\text{act}}, \theta_{\text{inh}} \to 1$), compressing $\mathcal{R}_{A/I} \to R_{\text{act}}/R_{\text{inh}}$ so intrinsic Fc affinity differences vanish and surface expression alone governs activation.

Finally, for circulatory IgG persistence, write coupled mass balance for plasma IgG ($P$) and endosomal IgG ($E$) undergoing pinocytosis $k_{\text{clear}}$, FcRn recycling $k_{\text{rec}}$, and lysosomal catabolism $k_{\text{cat}}$:

$$\frac{dP}{dt} = -k_{\text{clear}} P + k_{\text{rec}} E, \qquad \frac{dE}{dt} = k_{\text{clear}} P - (k_{\text{rec}} + k_{\text{cat}}) E.$$

Under fast endosomal transit ($dE/dt \approx 0$), $E = \frac{k_{\text{clear}}}{k_{\text{rec}} + k_{\text{cat}}} P$. Defining salvage fraction $f_{\text{FcRn}} = \frac{k_{\text{rec}}}{k_{\text{rec}} + k_{\text{cat}}}$ gives $\frac{dP}{dt} = -k_{\text{clear}}(1 - f_{\text{FcRn}}) P$, proving $t_{1/2,\text{FcRn}} = \frac{\ln 2}{k_{\text{clear}}(1 - f_{\text{FcRn}})}$.

## 5. Worked Example: Synthetic Antibody `SynthAb-6`

Consider synthetic IgG1 `SynthAb-6` with monovalent Fab kinetics $k_{\text{on}} = 4.0 \times 10^5\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 8.0 \times 10^{-3}\text{ s}^{-1}$, dense-array $C_{\text{eff}} = 600\text{ nM}$, $k_{\text{clear}} = 0.231\text{ day}^{-1}$, and $f_{\text{FcRn}} = 0.85$.

1. **Monovalent $K_{d,1}$:** $K_{d,1} = (8.0 \times 10^{-3}) / (4.0 \times 10^5) = 20.0\text{ nM}$.
2. **Pseudo-first-order $k_{\text{obs}}$ at $[L] = 50.0\text{ nM}$:** $k_{\text{obs}} = (4.0 \times 10^5)(5.0 \times 10^{-8}) + 8.0 \times 10^{-3} = 0.0280\text{ s}^{-1}$.
3. **Bivalent avidity:** $K_{d,\text{eff}} = 20.0 / (1 + 600/20.0) = 0.6452\text{ nM}$ ($\alpha_{\text{avidity}} = 31.0$).
4. **FcRn half-life:** $t_{1/2,\text{FcRn}} = \ln(2)/(0.231 \times 0.15) = 20.00\text{ days}$ (versus $3.00\text{ days}$ at $f_{\text{FcRn}} = 0$).
5. **Fc$\gamma$R $A/I$ saturation check:** With $K_{d,\text{act}} = 100\text{ nM}$, $K_{d,\text{inh}} = 500\text{ nM}$, and $R_{\text{act}} = R_{\text{inh}}$, low-complex $\mathcal{R}_{A/I} \to 5.00$, but at $[C] = 300\text{ nM}$ partial saturation compresses $\mathcal{R}_{A/I}$ to $(300 + 500)/(300 + 100) = 2.00$.

## 6. Quantitative Scaling & Regime Comparison Table

| Antibody / Fc Regime | Dimensionless Criterion | Scaling Relation | Functional Outcome |
| --- | --- | --- | --- |
| Sparse epitopes / Fab fragment | $C_{\text{eff}} \ll K_{d,1}$ | $K_{d,\text{eff}} \approx K_{d,1}$ | Pure monovalent affinity; rapid washout if $k_{\text{off}}$ is high |
| Dense bivalent IgG bridging | $C_{\text{eff}} \gg K_{d,1}$ | $K_{d,\text{eff}} \approx K_{d,1}^2 / C_{\text{eff}}$ | Quadratic affinity gain and slowed macroscopic $k_{\text{off,eff}}$ |
| Multivalent pentameric IgM | $m$ engaged arms, $c_{\text{eff}} > K_{d,1}$ | $K_{d,\text{av}}^{(m)} \propto K_{d,1}^m / c_{\text{eff}}^{m-1}$ | Converts micromolar primary Fabs into nanomolar surface binders |
| Low-complex Fc$\gamma$R trigger | $[C] \ll K_{d,\text{act}}$ | $\mathcal{R}_{A/I} \approx (R_{\text{act}}/R_{\text{inh}})(K_{d,\text{inh}}/K_{d,\text{act}})$ | Intrinsic isotype Fc affinity governs effector threshold |
| Saturating Fc$\gamma$R occupancy | $[C] \gg K_{d,\text{inh}}$ | $\mathcal{R}_{A/I} \to R_{\text{act}}/R_{\text{inh}}$ | Receptor expression ratio overrides intrinsic Fc $A/I$ selectivity |
| FcRn endosomal salvage | $f_{\text{FcRn}} \to 1$ | $t_{1/2,\text{FcRn}} = \frac{\ln 2}{k_{\text{clear}}(1 - f_{\text{FcRn}})}$ | Divergent half-life extension until FcRn binding saturates |

## 7. Model Breakdown & Experimental Confounders

Scalar $C_{\text{eff}}$ and linear Fc-receptor models break down under four experimental confounders:
1. **Mass-transport limitation (MTL) and rebinding in SPR:** High immobilized ligand density on an SPR chip creates a diffusion boundary layer where dissociated analyte rebinds before washing away, producing artificially slow apparent $k_{\text{off}}$ and non-linear $k_{\text{obs}}([L])$ plots unless tested across multiple flow rates and low immobilization levels.
2. **Steric hinge mismatch and epitope geometry:** Real IgG hinges span roughly $10\text{–}15\text{ nm}$; if viral spikes are spaced $> 15\text{ nm}$ apart (or angled incompatibly), physical geometry prevents bivalent bridging ($C_{\text{eff}} \to 0$) even at high average surface density.
3. **FcRn saturation and Fc glycan heterogeneity:** Endosomal FcRn binding capacity saturates at very high total IgG concentrations (causing nonlinear concentration-dependent clearance), while N297 core fucosylation shifts Fc$\gamma$RIIIa affinity by $> 20$-fold without changing Fab sequence.
4. **Non-operational scope boundaries:** All antibody parameters (`SynthAb-6`) are synthetic educational constructs; this reading excludes human monoclonal antibody dosing, clinical pharmacokinetics, regulatory biologics dossiers, and wet-lab SPR protocols.
