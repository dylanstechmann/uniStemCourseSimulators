# Prokaryotic Gene Regulation, Operon Thermodynamics, and Two-Component Signaling

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Transcriptional Operon Logic and Two-Component Phosphorelays

Bacteria adapt metabolism and stress physiology across rapidly fluctuating environments using compact polycistronic operons driven from shared promoters, alternative RNA polymerase sigma ($\sigma$) subunits, global alarmones ($\text{cAMP}$, $\text{ppGpp}$), and membrane-spanning two-component signaling relays. Canonical transcriptional architectures implement distinct logical responses:

- **Negative inducible control (e.g., *lac* operon):** An active repressor protein binds an operator site overlapping or adjacent to the promoter, sterically blocking RNA polymerase open-complex formation until a small-molecule inducer (allolactose) binds the repressor allosterically, lowering operator affinity and derepressing transcription. Simultaneously, glucose exhaustion raises intracellular $\text{cAMP}$, enabling $\text{CRP-cAMP}$ cooperative recruitment of RNA polymerase (dual AND-like logic: lactose present AND glucose absent).
- **Negative repressible control (e.g., *trp* operon):** An inactive aporepressor cannot bind the operator until abundant end-product corepressor (tryptophan) binds and locks it into its DNA-binding conformation. Fine tuning is layered atop transcriptional initiation by **attenuation**: coupled bacterial transcription and translation allow ribosome transit speed across tandem $\text{Trp}$ codons in the nascent *trpL* leader mRNA to dictate whether RNA folds into an antiterminator (2:3) or a rho-independent terminator (3:4) hairpin, extending total regulatory dynamic range from $\sim 70$-fold to $\sim 700$-fold.
- **Two-component phosphorelays:** A transmembrane sensor histidine kinase autophosphorylates at a conserved histidine residue in response to an external chemical or physical cue (osmolarity, phosphate starvation, envelope stress) and transfers that high-energy phosphoryl group to an aspartate residue on a cognate cytoplasmic response regulator, switching its DNA-binding affinity. Because many sensor kinases act as bifunctional kinase/phosphatases, steady-state phosphorylated regulator levels become remarkably robust to variations in total kinase expression.

## 2. First-Principles Derivation: Promoter Partition Function, Hill Sensitivity, and Protein Step-Response Dynamics

### 2.1 Equilibrium Statistical Mechanics of Repressor Fold-Change

In the thermodynamic (Shea–Ackers / Phillips) model of transcription, promoter activity is proportional to the equilibrium probability $p_{\text{bound}}^{\text{RNAP}}$ that RNA polymerase occupies the promoter. Consider $P$ RNA polymerase molecules and $R$ active repressor molecules distributed across a bacterial chromosome containing $N_{\text{NS}} \approx 4.6 \times 10^6$ nonspecific base-pair binding sites, competing for a single promoter/operator locus. Setting nonspecific DNA binding as the zero-energy reference, let $\Delta \varepsilon_p < 0$ and $\Delta \varepsilon_r < 0$ be the specific binding energies (relative to nonspecific DNA) of polymerase and repressor, with $\beta = 1 / (k_B T)$.

Assuming polymerase and repressor bind mutually exclusively to three microstates (empty promoter, RNAP-bound, repressor-bound), the relative statistical weights sum to the grand-canonical partition function:

$$Z = 1 + \frac{P}{N_{\text{NS}}}e^{-\beta \Delta \varepsilon_p} + \frac{R}{N_{\text{NS}}}e^{-\beta \Delta \varepsilon_r}.$$

The promoter occupancy probability with repressor present is $p_{\text{bound}}(R) = \frac{(P/N_{\text{NS}})e^{-\beta \Delta \varepsilon_p}}{Z}$, whereas in the unrepressed state ($R = 0$) it is $p_{\text{bound}}(0) = \frac{(P/N_{\text{NS}})e^{-\beta \Delta \varepsilon_p}}{1 + (P/N_{\text{NS}})e^{-\beta \Delta \varepsilon_p}}$. Taking their ratio defines the measurable **transcriptional fold-change** $f(R) \equiv p_{\text{bound}}(R) / p_{\text{bound}}(0)$. In the biologically common **weak-promoter limit** where $(P/N_{\text{NS}})e^{-\beta \Delta \varepsilon_p} \ll 1$:

$$f(R) = \frac{1}{1 + \frac{R}{N_{\text{NS}}}e^{-\beta \Delta \varepsilon_r}} = \frac{1}{1 + [R]/K_d}, \qquad K_d \equiv \frac{N_{\text{NS}}}{V_{\text{cell}} N_A}\,e^{+\beta \Delta \varepsilon_r}.$$

Notice how statistical mechanics directly connects macroscopic dissociation constant $K_d$ to microscopic binding free energy $\Delta \varepsilon_r$ and genomic nonspecific competition $N_{\text{NS}}$: strengthening operator binding energy by just $-2.303\,k_B T \approx -5.7\text{ kJ/mol}$ tightens $K_d$ tenfold!

### 2.2 Cooperative Hill Repression, $S_{90}/S_{10}$, and Logarithmic Sensitivity

When $n$ regulator subunits bind cooperatively (or a tetrameric repressor loops two operators simultaneously), the single-site Langmuir curve generalizes to the **Hill repression function**:

$$f([R]) = \frac{1}{1 + ([R]/K_d)^n}.$$

To quantify switch sharpness without units, calculate the stimulus ratio $S_{90}/S_{10}$ spanning $90\%$ down to $10\%$ maximal activity. Setting $f([R]_{90}) = 0.90$ gives $1 + ([R]_{90}/K_d)^n = 10/9 \implies ([R]_{90}/K_d)^n = 1/9$. Setting $f([R]_{10}) = 0.10$ gives $1 + ([R]_{10}/K_d)^n = 10 \implies ([R]_{10}/K_d)^n = 9$. Dividing the two equations eliminates $K_d$ identically:

$$\left(\frac{[R]_{10}}{[R]_{90}}\right)^n = \frac{9}{1/9} = 81 \quad \Longrightarrow \quad \frac{S_{90}}{S_{10}} = 81^{1/n}.$$

Equivalently, computing the logarithmic sensitivity (local log-log slope) around the half-repression midpoint $[R] = K_d$ gives:

$$\left.\frac{d\ln f}{d\ln [R]}\right|_{[R] = K_d} = \left.\frac{-n\,([R]/K_d)^n}{1 + ([R]/K_d)^n}\right|_{[R] = K_d} = -\frac{n}{2}.$$

Thus a non-cooperative monomer ($n = 1$) requires an $81$-fold concentration swing to transition from $90\%$ to $10\%$ expression, whereas $n = 2$ narrows that span to $9.00$-fold and $n = 3$ compresses it to $81^{1/3} = 4.33$-fold—creating a sharp digital-like switch.

### 2.3 Protein Accumulation Dynamics, Dilution Floor, and Negative Autoregulation Speedup

Transcribing an operon is only half of cellular adaptation: intracellular protein concentration $P(t)$ changes at a rate set by synthesis $\alpha$ ($\text{nM/h}$) minus total first-order clearance $\gamma = \mu + \gamma_{\text{deg}}$ ($\text{h}^{-1}$), where $\mu$ is dilution by exponential volume growth and $\gamma_{\text{deg}}$ is active enzymatic proteolysis:

$$\frac{dP}{dt} = \alpha - \gamma\,P, \qquad \gamma = \mu + \gamma_{\text{deg}}.$$

Integrating via integrating factor $e^{\gamma t}$ from initial concentration $P(0) = 0$ yields the step-up response curve and steady state $P^* = \alpha / \gamma$:

$$P(t) = \frac{\alpha}{\gamma}\left(1 - e^{-\gamma t}\right) = P^*\left(1 - e^{-\gamma t}\right).$$

Solving $P(t) / P^* = \theta$ for any target fraction $\theta \in (0, 1)$ gives the exact rise time:

$$t_\theta = \frac{-\ln(1 - \theta)}{\gamma} = \frac{\ln\!\left(\frac{1}{1 - \theta}\right)}{\mu + \gamma_{\text{deg}}}.$$

Specifically, the response half-time is $t_{50} = \frac{\ln 2}{\gamma}$ and the $90\%$ equilibration time is $t_{90} = \frac{\ln 10}{\gamma} \approx \frac{2.3026}{\gamma}$. Because most bacterial metabolic enzymes are chemically stable ($\gamma_{\text{deg}} \ll \mu$), clearance is governed by cell division alone ($t_{50} = t_d$, $t_{90} \approx 3.32\,t_d$). Achieving faster switching requires either attaching protease degradation tags (such as $\text{ssrA}$ targeting $\text{ClpXP}$, lifting $\gamma_{\text{deg}} \gg \mu$ at continuous ATP turnover cost) or wiring **negative autoregulation (NAR)** where a transcription factor represses its own promoter:

$$\frac{dP}{dt} = \alpha_0\,f(P) - \gamma\,P, \qquad f'(P^*) < 0.$$

Linearizing small perturbations $\delta P = P - P^*$ gives $\frac{d(\delta P)}{dt} = -\bigl(\gamma + \alpha_0 |f'(P^*)|\bigr)\delta P$, revealing an effective relaxation rate $\gamma_{\text{NAR}} = \gamma + \alpha_0 |f'(P^*)| > \gamma$. Starting from $P = 0$, the promoter fires at full unrepressed rate $\alpha_0 \gg \alpha_{\text{simple}}$ until $P$ approaches $P^*$ and self-brakes, accelerating rise time severalfold without wasting ATP on proteolysis!

## 3. Quantitative Scaling and Regime Comparison

The table compares six prokaryotic regulatory architectures across cooperativity, switch steepness, response speed, and physiological trade-offs:

| Regulatory Architecture | Effective Hill $n$ | $S_{90}/S_{10}$ Span | Response Half-Time $t_{50}$ | Key Dynamic / Energetic Feature |
| --- | ---: | ---: | --- | --- |
| Simple constitutive / unregulated | $0$ | N/A | $\ln(2)/\mu$ ($1.0\,t_d$) | Zero sensing overhead; tracks growth rate passively |
| Non-cooperative repression ($n = 1$) | $1$ | $81.0$-fold | $\ln(2)/(\mu + \gamma_{\text{deg}})$ | Graded analog response across two decades of signal |
| Cooperative operon (*lac* looping, $n = 2$) | $2$ | $9.00$-fold | $\ln(2)/\mu$ (stable protein) | Sharp threshold; integrates $\text{CRP-cAMP}$ carbon logic |
| High-cooperativity switch ($n = 3\text{–}4$) | $3\text{–}4$ | $4.33\text{–}3.00$-fold | $\ln(2)/\gamma$ | Near-digital switching; sensitive to small fluctuations near $K_d$ |
| Negative autoregulation (NAR) | $n \ge 1$ | Compressed | $\ll \ln(2)/\mu$ (up to $5\times$ faster) | Accelerates rise time and dampens copy-number noise |
| Two-component bifunctional relay | $1\text{–}2$ | Steep near threshold | Seconds to minutes (phosphotransfer) | Decouples fast signaling from slow transcriptional synthesis |

## 4. Worked Example: Cooperative Repression, Protein Steady State, and $t_{90}$ Response

Suppose a synthetic bacterial promoter exhibits maximal unrepressed expression of $1.00$ relative units, repressed by a tetrameric regulator with Hill coefficient $n = 2$ and $K_d = 15.0\text{ nM}$:

1. **Fractional transcription at $[R] = 45.0\text{ nM}$:**
   $$f([R]) = \frac{1}{1 + (45.0 / 15.0)^2} = \frac{1}{1 + 9} = 0.100.$$
2. **Switch dynamic range:** For $n = 2$, $S_{90}/S_{10} = 81^{1/2} = 9.00$. Specifically, $f = 0.90$ occurs at $[R]_{90} = 15.0 / 3 = 5.00\text{ nM}$ and $f = 0.10$ at $[R]_{10} = 15.0 \times 3 = 45.0\text{ nM}$ ($45.0 / 5.00 = 9.00$).
3. **Steady-state protein level and equilibration time:** If activated transcription drives synthesis $\alpha = 24.0\text{ nM/h}$ while cell growth $\mu = 0.650\text{ h}^{-1}$ and active degradation $\gamma_{\text{deg}} = 0.150\text{ h}^{-1}$ sum to $\gamma = 0.800\text{ h}^{-1}$:
   $$P^* = \frac{24.0}{0.800} = 30.0\text{ nM}, \qquad t_{50} = \frac{\ln 2}{0.800} = 0.866\text{ h}, \qquad t_{90} = \frac{\ln 10}{0.800} = 2.878\text{ h}.$$

## 5. Model Breakdown and Experimental Confounders

Deterministic equilibrium Hill models and first-order protein ODEs fail under five widespread molecular and experimental confounders:

- **Stochastic transcriptional bursting at low copy number:** When cells contain only $1\text{–}20$ repressor molecules or single-copy chromosomal promoters, discrete binding/unbinding events generate episodic mRNA bursts whose single-cell protein variance exceeds the Poisson mean (Fano factor $\sigma^2/\mu_P \gg 1$), causing population averages to blur sharp single-cell thresholds.
- **Repressor titration (the sponge effect):** The grand-canonical formula assumes free repressor concentration $[R]$ is unaffected by binding to the target operator. When multiple plasmid copies or chromosomal decoy sites bind a substantial fraction of total $R$, titration sharpens the apparent threshold and invalidates $f = 1/(1 + [R]_{\text{tot}}/K_d)$ unless free $[R]$ is solved self-consistently.
- **DNA looping mechanics and supercoiling:** In the *lac* operon, simultaneous tetramer binding across operators $\text{O1}$ and $\text{O3}$ bends intervening DNA; binding free energy oscillates with the $10.5\text{ bp}$ helical pitch of DNA and responds strongly to topoisomerase-regulated supercoiling.
- **Global cellular resource coupling:** Expressing a synthetic operon at high copy number sequesters free RNA polymerase and ribosomes, slowing cellular growth rate $\mu$, which in turn lowers dilution $\gamma$ and feeds back nonlinearly onto $P^* = \alpha / (\mu + \gamma_{\text{deg}})$ for every other gene in the cell.
- **Reporter maturation lag and photobleaching:** Measuring transcriptional kinetics with fluorescent proteins introduces an unmodeled fluorophore folding/oxidation delay ($5\text{–}45\text{ min}$) that lags true mRNA/protein synthesis and distorts fitted $\gamma$ and $t_{50}$ estimates if not deconvolved.

## 6. Scope Boundaries

All promoter energies, Hill coefficients, and protein turnover rates above are synthetic conceptual models. Wet-lab plasmid cloning, genetic circuit assembly, recombinant organism release, and clinical gene-therapy regulation are strictly excluded from this course.
