# Innate and Adaptive Vector Immunity Concepts: TLR Sensing, Neutralizing Antibodies, and Clearance Coupling

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Innate CpG–TLR9 Sensing and Transcriptional Attenuation Models

Host cells detect exogenous viral genomes and unmethylated CpG dinucleotides via endosomal Toll-like receptors (such as TLR9 for ssDNA/dsDNA and TLR3/TLR7/8 for dsRNA/ssRNA) as well as cytosolic cGAS–STING sensors. In a conceptual synthetic signaling model, let $C_{\text{CpG}}$ denote effective unmethylated CpG motif load per transduced cell. Modeling downstream type-I interferon / NF-$\kappa$B pathway activation $A_{\text{inn}} \in [0, 1]$ with a cooperative Hill switch of threshold $K_{\text{CpG}}$ and Hill exponent $n$:

$$A_{\text{inn}} = \frac{C_{\text{CpG}}^n}{C_{\text{CpG}}^n + K_{\text{CpG}}^n}.$$

If interferon-stimulated effector proteins repress promoter output by maximal factor $(1 - \rho_{\max})$ (for $\rho_{\max} \in [0, 1)$), relative transgene transcription drops by the attenuation multiplier $1 - \rho_{\max}\,A_{\text{inn}}$. Codon-optimizing and CpG-depleting the cassette lowers $C_{\text{CpG}}$ well below $K_{\text{CpG}}$, keeping $A_{\text{inn}} \ll 1$ without altering the encoded amino-acid sequence.

## 2. Neutralizing Antibody Depletion and Serum-Dilution Titration Curves

Pre-existing or induced humoral neutralizing antibodies (NAbs) bind viral capsid epitopes with equilibrium dissociation constant $K_D$. In an *in vitro* synthetic neutralization assay mixing fixed vector particles with serial serum dilution factor $D$ (where $D = 1$ is undiluted and $D = 100$ is $1:100$, so $[\text{Ab}] = [\text{Ab}]_0 / D$), fractional unbound infectious vector $f_{\text{free}}$ follows a competitive Langmuir-type depletion curve:

$$f_{\text{free}}(D) = \frac{1}{1 + [\text{Ab}]_0 / (D\,K_D)} = \frac{D}{D + D_{50}},$$

where $D_{50} = [\text{Ab}]_0 / K_D$ defines the $50\%$ neutralization titer ($\text{IC}_{50}$ dilution). Because effective MOI scales linearly with unbound vector ($f_{\text{free}}\cdot\text{MOI}_0$), a sample with $D_{50} = 40$ tested at $D = 10$ leaves only $f_{\text{free}} = 10/(10 + 40) = 0.20$ of input particles unneutralized. Importantly, empty capsids compete for the same antibodies when total capsid concentration is high, illustrating why empty-capsid impurity shifts effective antibody partitioning while simultaneously increasing total capsid antigen mass presented on MHC class I.

## 3. Adaptive T-Cell Clearance Coupling on Transduced Cell Populations

In a minimal synthetic two-state differential equation for transduced cell fraction $T(t)$ experiencing cytotoxic effector clearance rate $\delta_{\text{immune}}$ above a basal antigen-presentation threshold, $dT/dt = -\delta_{\text{immune}}\,T(t)$, expression persistence collapses with half-life $\ln(2)/\delta_{\text{immune}}$ independently of episomal stability. Distinguishing innate promoter silencing (reversible transcription drop with intact DNA copy number by ddPCR) from adaptive cytolytic clearance (simultaneous drop in both transgene mRNA and vector DNA copy number) is a core mechanistic diagnostic in synthetic vector modeling.

## 4. Worked Example: CpG Hill Switching and Neutralization Titer Coupling

Consider a synthetic cassette with $C_{\text{CpG}} = 30$ motifs/genome compared to a CpG-depleted variant with $C_{\text{CpG}} = 6.0$ motifs/genome in a model with $K_{\text{CpG}} = 15.0$, $n = 2$, and $\rho_{\max} = 0.80$. Separately, an *in vitro* synthetic neutralization curve has $[\text{Ab}]_0 / K_D = D_{50} = 80.0$ tested at dilution $D = 20.0$.

1. **Innate activation and transcriptional output:**
   - Unmodified cassette: $A_{\text{inn}} = \frac{30^2}{30^2 + 15^2} = \frac{900}{1125} = 0.800$, giving relative transcription $1 - 0.80 \times 0.800 = 0.360$ ($36.0\%$).
   - CpG-depleted cassette: $A_{\text{inn}} = \frac{6^2}{6^2 + 15^2} = \frac{36}{261} = 0.1379$, raising relative transcription to $1 - 0.80 \times 0.1379 = 0.8897$ ($89.0\%$, a $2.47$-fold rescue).
2. **Antibody neutralization and resulting Poisson transduction:**
   At $D = 20.0$, $f_{\text{free}} = \frac{20.0}{20.0 + 80.0} = 0.200$. If nominal $\lambda_0 = 2.00$ without antibody, residual effective $\lambda = 0.200 \times 2.00 = 0.400$, reducing transduced fraction from $1 - e^{-2.00} = 86.47\%$ to $1 - e^{-0.400} = 32.97\%$.

## 5. Model Assumptions and Scope Boundaries

Single-site Langmuir binding neglects multivalent avidity (where two Fab arms cross-link adjacent capsid vertices) and Fc-mediated phagocytic uptake, while the Hill TLR9 model treats innate signaling as memoryless without feedback desensitization. All quantities are abstract synthetic models; human immunosuppression regimens, patient screening cutoffs, clinical adverse-event management, and human vector dosing are strictly excluded.
