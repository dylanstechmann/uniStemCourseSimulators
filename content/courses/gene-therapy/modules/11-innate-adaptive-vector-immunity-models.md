# Innate and Adaptive Vector Immunity Concepts: TLR Sensing, Neutralizing Antibodies, and Clearance Coupling

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Innate CpG–TLR9 Sensing and Transcriptional Attenuation Models

Host cells detect exogenous vector nucleic acids through compartmentalized pattern-recognition receptors: endosomal Toll-like receptor 9 (TLR9) recognizes unmethylated CpG dinucleotides in ssDNA/dsDNA, TLR3/TLR7/TLR8 sense dsRNA/ssRNA, and cytosolic cGAS–STING detects double-stranded DNA escaped from damaged capsids or endosomes. In a synthetic signaling model where $C_{\text{CpG}}$ denotes effective unmethylated CpG motif load per transduced cell, downstream type-I interferon and NF-$\kappa$B pathway activation $A_{\text{inn}} \in [0, 1]$ obeys a cooperative Hill switch with activation threshold $K_{\text{CpG}}$ and cooperativity $n$:

$$A_{\text{inn}}(C_{\text{CpG}}) = \frac{C_{\text{CpG}}^n}{C_{\text{CpG}}^n + K_{\text{CpG}}^n}.$$

When interferon-stimulated effectors repress promoter output by maximal fractional attenuation $\rho_{\max} \in [0, 1)$, relative transgene transcription drops by the multiplier $T_{\text{rel}} = 1 - \rho_{\max}\,A_{\text{inn}}$. Synonymous codon engineering that depletes unmethylated CpG motifs pushes $C_{\text{CpG}} \ll K_{\text{CpG}}$, suppressing $A_{\text{inn}}$ toward zero without altering the encoded polypeptide sequence.

## 2. Neutralizing Antibody Depletion and Serum-Dilution Titration Curves

Pre-existing or vector-induced neutralizing antibodies (NAbs) bind viral capsid epitopes with effective dissociation constant $K_D$ and block receptor attachment or uncoating. In a synthetic *in vitro* neutralization assay mixing fixed trace vector particles with serial serum dilution factor $D$ (where $D = 1$ is undiluted and $D = 100$ represents $1:100$, so $[\text{Ab}] = [\text{Ab}]_0 / D$), fractional unbound infectious vector $f_{\text{free}}$ obeys a Langmuir-type competitive depletion curve:

$$f_{\text{free}}(D) = \frac{1}{1 + [\text{Ab}]_0 / (D\,K_D)} = \frac{D}{D + D_{50}}, \qquad D_{50} = \frac{[\text{Ab}]_0}{K_D},$$

where $D_{50}$ defines the $50\%$ neutralization titer ($\text{IC}_{50}$ dilution). Because effective transduction multiplicity scales proportionally with unbound infectious particles ($\lambda = f_{\text{free}}\,\lambda_0$), even moderate antibody titers sharply depress $F_{\text{trans}} = 1 - e^{-\lambda}$. Importantly, empty capsids share surface epitopes and bind NAbs stoichiometrically—creating a coupled trade-off between antibody decoy buffering and total capsid antigen load presented on MHC class I.

## 3. Adaptive T-Cell Clearance Coupling on Transduced Cell Populations

In a minimal synthetic clearance model where transduced cells $T(t)$ present capsid- or transgene-derived peptides above an activation threshold and experience cytotoxic T-lymphocyte (CTL) killing rate $\delta_{\text{immune}}$, $dT/dt = -\delta_{\text{immune}}\,T(t)$ drives exponential population collapse with half-life $t_{1/2} = \ln(2)/\delta_{\text{immune}}$ regardless of episomal or integrated genome stability. Distinguishing **innate promoter silencing** (declining transgene mRNA with constant vector DNA copy number by ddPCR) from **adaptive cytolytic clearance** (parallel decay of both transgene mRNA and vector DNA copy number) is a foundational mechanistic diagnostic in synthetic vector-immunity modeling.

## 4. First-Principles Derivation: NAb Hill/Decoy $\text{IC}_{50}$ Shift, Innate Threshold Sensitivity, and Coupled CTL Clearance ODEs

### 4.1 Neutralizing-Antibody Reversible Binding, Cooperative Hill Shift, and Empty-Capsid Tight-Binding Titration

First generalize single-site neutralization to cooperative neutralization requiring $h$ antibody engagements per capsid ($V + h\,\text{Ab} \rightleftharpoons V\text{Ab}_h$, macroscopic constant $K_D^h$). Substituting $[\text{Ab}] = [\text{Ab}]_0 / D$ gives:

$$f_{\text{free}}(D) = \frac{[V]}{[V] + [V\text{Ab}_h]} = \frac{1}{1 + ([\text{Ab}]_0 / (D\,K_D))^h} = \frac{D^h}{D^h + D_{50}^h}.$$

Inverting for the dilution factors producing $90\%$ and $10\%$ free vector ($f_{\text{free}} = 0.9$ vs. $0.1$) directly proves the steepness span:

$$\frac{D_{90}}{D_{10}} = \left(\frac{0.9/0.1}{0.1/0.9}\right)^{1/h} = 81^{1/h},$$

dropping from an $81$-fold dilution window at monomeric $h = 1$ to a sharp $9$-fold window at bivalent/cooperative $h = 2$.

Now relax the trace-vector assumption ($[\text{Ab}]_{\text{free}} \approx [\text{Ab}]_{\text{tot}}$) to analyze **empty-capsid decoy competition**. Let total capsid particle concentration be $C_{\text{tot}} = C_{\text{full}} / f_{\text{full}}$, with each capsid carrying $\nu$ equivalent neutralizing epitope sites (total epitope concentration $\nu C_{\text{tot}}$). Under $1:1$ reversible binding at each site ($\theta = [\text{Ab}]_{\text{free}} / ([\text{Ab}]_{\text{free}} + K_D)$), antibody mass conservation reads:

$$[\text{Ab}]_{\text{tot}} = [\text{Ab}]_{\text{free}} + \nu\,C_{\text{tot}}\,\frac{[\text{Ab}]_{\text{free}}}{[\text{Ab}]_{\text{free}} + K_D}.$$

At the apparent $50\%$ neutralization point where half of capsid sites are occupied ($\theta = 1/2$, forcing $[\text{Ab}]_{\text{free}} = K_D$), substituting into mass conservation proves the exact **tight-binding $\text{IC}_{50}$ shift**:

$$[\text{Ab}]_{50,\text{app}} = K_D + \frac{1}{2}\,\nu\,C_{\text{tot}} = K_D + \frac{\nu\,C_{\text{full}}}{2\,f_{\text{full}}}.$$

Equivalently, apparent neutralization titer $D_{50,\text{app}} = [\text{Ab}]_0 / [\text{Ab}]_{50,\text{app}}$ drops whenever empty capsids inflate $C_{\text{tot}} = C_{\text{full}}/f_{\text{full}}$ past $2 K_D / \nu$—yet total capsid protein antigen delivered per vector genome rises simultaneously by $1 / f_{\text{full}}$, illustrating why empty-capsid buffering carries a steep adaptive-immunity cost!

### 4.2 Innate TLR9 / cGAS–STING Threshold Activation Sensitivity

Differentiating the cooperative innate switch $A_{\text{inn}}(C) = C^n / (C^n + K_{\text{CpG}}^n)$ with respect to motif load $C = C_{\text{CpG}}$ yields local logarithmic sensitivity:

$$\mathcal{S}_C^{A_{\text{inn}}} = \frac{d\ln A_{\text{inn}}}{d\ln C} = n\left[1 - A_{\text{inn}}(C)\right] = \frac{n\,K_{\text{CpG}}^n}{C^n + K_{\text{CpG}}^n}.$$

Below threshold ($C \ll K_{\text{CpG}}$), activation scales steeply as $(C/K_{\text{CpG}})^n$, so halving CpG count cuts innate signaling by $2^n$-fold ($4\times$ for $n = 2$, $8\times$ for $n = 3$). Above threshold ($C \gg K_{\text{CpG}}$), $\mathcal{S}_C^{A_{\text{inn}}} \to 0$: partial CpG reduction produces almost no transcriptional rescue until $C$ crosses below $K_{\text{CpG}}$. Similarly, cytosolic cGAS dimerizes on dsDNA fragments above a minimal length threshold ($L_{\text{dsDNA}} \gtrsim 45\text{ bp}$), generating cooperative $2'3'$-cGAMP synthesis whose STING activation also follows a steep sigmoidal threshold.

### 4.3 Coupled Cytotoxic T-Lymphocyte (CTL) Clearance ODE and Pulsed-Effector Asymptote

Model transduced cells $T(t)$ and capsid-specific effector CTLs $E(t)$ via the coupled synthetic predator–prey clearance ODEs:

$$\frac{dT}{dt} = -k_{\text{CTL}}\,E(t)\,T(t), \qquad \frac{dE}{dt} = \sigma_E\,\frac{T(t)}{T(t) + K_T} - \delta_E\,E(t),$$

where $k_{\text{CTL}}$ is per-effector cytolytic killing constant, $\sigma_E$ is antigen-driven CTL recruitment rate, and $\delta_E$ is effector contraction rate. Because non-replicating viral capsid peptides are presented transiently after entry and degrade before new synthesis occurs, capsid-specific CTL waves frequently peak and contract exponentially as $E(t) = E_{\text{peak}}\,e^{-\delta_E t}$ once cross-presented capsid epitopes wane. Separating variables in $\frac{dT}{dt} = -k_{\text{CTL}} E_{\text{peak}} e^{-\delta_E t} T(t)$ from $T(0) = T_0$ integrates in closed form:

$$\ln\!\left(\frac{T(t)}{T_0}\right) = -k_{\text{CTL}} E_{\text{peak}} \int_0^t e^{-\delta_E u}\,du = -\frac{k_{\text{CTL}} E_{\text{peak}}}{\delta_E}\left(1 - e^{-\delta_E t}\right).$$

Exponentiating yields the exact clearance trajectory and finite **asymptotic surviving cell fraction** $T_\infty / T_0$ as $t \to \infty$:

$$\frac{T(t)}{T_0} = \exp\!\left[-\frac{k_{\text{CTL}} E_{\text{peak}}}{\delta_E}\left(1 - e^{-\delta_E t}\right)\right] \xrightarrow{t \to \infty} \frac{T_\infty}{T_0} = \exp\!\left(-\frac{k_{\text{CTL}} E_{\text{peak}}}{\delta_E}\right).$$

Notice the dimensionless **clearance impulse number** $\mathcal{J}_{\text{CTL}} = \frac{k_{\text{CTL}} E_{\text{peak}}}{\delta_E}$: if $\mathcal{J}_{\text{CTL}} \ll 1$, a transient CTL pulse clears only a minor fraction of transduced cells; if $\mathcal{J}_{\text{CTL}} \gg 1$, transduced DNA and mRNA both collapse permanently. In contrast, if the antigen is a continuously expressed transgene rather than transient capsid protein, $E(t)$ sustains near $E^* \approx \sigma_E / \delta_E$ until $T(t) \to 0$ completely.

## 5. Worked Example: CpG Switching, NAb Attenuation, and Pulsed CTL Survival

Consider a synthetic cassette with $C_{\text{CpG}} = 30$ vs. a CpG-depleted variant ($C_{\text{CpG}} = 6.0$) at $K_{\text{CpG}} = 15.0$, $n = 2$, $\rho_{\max} = 0.80$; a synthetic NAb titration with $D_{50} = 80.0$ tested at $D = 20.0$ ($\lambda_0 = 2.00$); and a pulsed CTL clearance wave with $k_{\text{CTL}} E_{\text{peak}} = 0.090\text{ d}^{-1}$ and $\delta_E = 0.075\text{ d}^{-1}$.

1. **Innate CpG–TLR9 activation and transcriptional rescue:**
   - Unmodified cassette: $A_{\text{inn}} = \frac{30^2}{30^2 + 15^2} = \frac{900}{1125} = 0.800 \implies T_{\text{rel}} = 1 - 0.80(0.800) = 0.360$ ($36.0\%$).
   - CpG-depleted cassette: $A_{\text{inn}} = \frac{6^2}{6^2 + 15^2} = \frac{36}{261} = 0.1379 \implies T_{\text{rel}} = 1 - 0.80(0.1379) = 0.8897$ ($89.0\%$, a $2.47$-fold rescue).
2. **Antibody neutralization and Poisson transduction drop:**
   $$f_{\text{free}}(20.0) = \frac{20.0}{20.0 + 80.0} = 0.200 \implies \lambda = 0.200 \times 2.00 = 0.400.$$
   Transduced fraction falls from $1 - e^{-2.00} = 86.47\%$ to $1 - e^{-0.400} = 32.97\%$.
3. **Pulsed CTL clearance impulse and surviving fraction:**
   $$\mathcal{J}_{\text{CTL}} = \frac{k_{\text{CTL}} E_{\text{peak}}}{\delta_E} = \frac{0.090}{0.075} = 1.200 \implies \frac{T_\infty}{T_0} = e^{-1.200} = 0.3012\quad (30.12\%\text{ surviving}).$$
   Unlike reversible promoter silencing, this $69.88\%$ loss lowers both bulk vector DNA (ddPCR) and transgene mRNA in lockstep.

## 6. Quantitative Scaling & Regime Comparison Table

| Vector Immunity Regime | Controlling Parameter / Criterion | Scaling Law | Mechanistic Signature |
| --- | --- | --- | --- |
| Sub-threshold CpG depletion | $C_{\text{CpG}} \ll K_{\text{CpG}}$, Hill $n$ | $A_{\text{inn}} \approx (C_{\text{CpG}}/K_{\text{CpG}})^n$ | Steep innate silencing avoidance; high transcriptional output |
| Saturated innate sensing | $C_{\text{CpG}} \gg K_{\text{CpG}}$ | $T_{\text{rel}} \to 1 - \rho_{\max}$ | Transcriptional repression with intact vector DNA copies |
| Trace-vector NAb titration | $\nu C_{\text{tot}} \ll K_D$, Hill $h$ | $f_{\text{free}} = D^h/(D^h + D_{50}^h)$, $D_{90}/D_{10} = 81^{1/h}$ | Unbiased intrinsic titer $D_{50} = [\text{Ab}]_0/K_D$ |
| Empty-capsid decoy titration | $\nu C_{\text{tot}} \gtrsim 2 K_D$ | $[\text{Ab}]_{50,\text{app}} = K_D + \frac{\nu C_{\text{full}}}{2 f_{\text{full}}}$ | Shifts neutralization curve but raises MHC-I capsid antigen load $1/f_{\text{full}}$ |
| Transient capsid CTL pulse | $\mathcal{J}_{\text{CTL}} = k_{\text{CTL}} E_{\text{peak}} / \delta_E$ | $T_\infty / T_0 = \exp(-\mathcal{J}_{\text{CTL}})$ | Finite permanent drop in paired DNA + mRNA followed by plateau |
| Sustained transgene CTL attack | Constant $E^* \approx \sigma_E / \delta_E$ | $T(t) = T_0 \exp(-k_{\text{CTL}} E^* t)$ | Complete exponential extinction of transduced cells and vector DNA |

## 7. Model Breakdown & Experimental Confounders

Simple Langmuir neutralization, Hill innate switching, and well-mixed CTL ODEs break down under four experimental confounders:

1. **Multivalent avidity and non-neutralizing binding antibodies:** IgG and pentameric IgM engage repeating icosahedral capsid vertices bivalently or multivalently, boosting apparent avidity orders of magnitude above monomeric Fab $K_D$, while non-neutralizing binding antibodies can still accelerate Fc-receptor-mediated clearance or complement activation without scoring in *in vitro* entry-blocking assays.
2. **Complement cascade amplification:** High total capsid loads ($C_{\text{tot}}$) can trigger classical or alternative complement activation nonlinearly above surface density thresholds, coupling humoral binding to rapid innate inflammation outside single-site Langmuir curves.
3. **Innate–adaptive feedback priming and exhaustion:** Type-I interferon signaling from TLR9/cGAS–STING simultaneously upregulates MHC class I expression and costimulatory signals (increasing $k_{\text{CTL}}$ and $\sigma_E$), whereas chronic antigen exposure induces T-cell exhaustion—linking innate and adaptive equations rather than keeping parameters independent.
4. **Strict non-operational scope boundaries:** All CpG counts, neutralization dilutions, and CTL impulse numbers are abstract synthetic teaching models; human clinical immunosuppression regimens, patient seropositivity screening cutoffs, adverse-event management, FDA/EMA safety criteria, and human vector dosing are strictly excluded.
