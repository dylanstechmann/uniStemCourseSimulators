# Non-Coding RNA, RISC Kinetic Turnover, and Competitive Endogenous Sequestration

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Small Non-Coding RNA Biogenesis and RISC Architecture

MicroRNAs (miRNAs) and small interfering RNAs (siRNAs) are $\sim 21\text{–}23\text{ nt}$ non-coding guides loaded into **Argonaute (AGO)** proteins within the RNA-induced silencing complex (RISC). Endogenous pri-miRNAs are processed by Drosha–DGCR8 and Dicer, loading a guide strand whose **seed region** (nucleotides $2\text{–}8$) pairs with partially complementary $3'$ UTR sites to recruit GW182/TNRC6 and CCR4–NOT deadenylases. Fully complementary siRNA duplexes instead trigger catalytic AGO2 endonucleolytic slicing between guide positions $10$ and $11$.

## 2. Michaelis–Menten RISC Kinetics and Repression Regimes

For target mRNA $M$ synthesized at $\alpha_m$ with basal decay $\gamma_m$, active RISC (total $E_T$, $K_M = (k_{\text{off}} + k_{\text{cat}})/k_{\text{on}}$) accelerates degradation at maximal velocity $V_{\max} = k_{\text{cat}} E_T$:

$$\frac{d[M]}{dt} = \alpha_m - \gamma_m [M] - \frac{V_{\max}[M]}{K_M + [M]}.$$

In the **unsaturated linear regime** ($[M] \ll K_M$), effective clearance rises to $\gamma_{\text{eff}} = \gamma_m + k_{\text{RISC}}$ with $k_{\text{RISC}} = k_{\text{cat}} E_T / K_M$, giving the linear repression factor:

$$R_{\text{miR}} = \frac{m_{\text{ss}}(E_T)}{m_{\text{ss}}(0)} = \frac{\gamma_m}{\gamma_m + k_{\text{RISC}}} = \frac{1}{1 + k_{\text{RISC}}/\gamma_m}.$$

Long-lived mRNAs (small $\gamma_m$) experience stronger steady-state knockdown for fixed $k_{\text{RISC}}$, whereas abundant targets ($[M] \gtrsim K_M$) saturate RISC toward $V_{\max}$ and blunt per-molecule repression. Moreover, when a transcription factor $X$ co-activates both target ($\alpha_m = a X$) and intronic miRNA ($k_{\text{RISC}} = c X$) in an **incoherent feed-forward loop**, steady-state output $m_{\text{ss}}(X) = \frac{a X}{\gamma_m + c X} \to \frac{a}{c}$ buffers gene-dosage fluctuations.

## 3. First-Principles Derivation: Coupled miRNA–mRNA–ceRNA Titration ODEs and Threshold Ultrasensitivity

### A. Mass-Action Coupled ODE System
Consider a limiting miRNA–RISC pool (free concentration $E$, production rate $\alpha_E$, intrinsic decay $\gamma_E$) shared between a target mRNA $M_1$ ($\alpha_1, \gamma_1$) and a competing endogenous RNA sponge/ceRNA $M_2$ ($\alpha_2, \gamma_2$). Binding forms complexes $C_i = [E M_i]$ ($i \in \{1, 2\}$) with association rate $k_{\text{on},i}$, dissociation $k_{\text{off},i}$, catalytic target cleavage/deadenylation $k_{\text{cat},i}$, and RISC recycling probability $\beta_i \in [0, 1]$ (where $\beta_i = 1$ is purely catalytic recycling and $\beta_i = 0$ is purely stoichiometric co-degradation/sequestration):

$$\frac{dM_i}{dt} = \alpha_i - \gamma_i M_i - k_{\text{on},i} E M_i + k_{\text{off},i} C_i, \qquad \frac{dC_i}{dt} = k_{\text{on},i} E M_i - (k_{\text{off},i} + k_{\text{cat},i}) C_i,$$

$$\frac{dE}{dt} = \alpha_E - \gamma_E E - \sum_{i=1}^{2} k_{\text{on},i} E M_i + \sum_{i=1}^{2} \left(k_{\text{off},i} + \beta_i k_{\text{cat},i}\right) C_i.$$

### B. Exact Steady-State Reduction and Stoichiometric Titration Equation
Setting $\frac{dC_i}{dt} = 0$ yields the exact quasi-steady complex concentration $C_i = \frac{E M_i}{K_{M,i}}$ with Michaelis constant $K_{M,i} = \frac{k_{\text{off},i} + k_{\text{cat},i}}{k_{\text{on},i}}$. Defining effective second-order silencing conductance $g_i = \frac{k_{\text{cat},i}}{K_{M,i}}$ and substituting $k_{\text{on},i} E M_i - k_{\text{off},i} C_i = k_{\text{cat},i} C_i = g_i E M_i$ into the $M_i$ and $E$ steady-state balances collapses the five-variable ODE system cleanly:

$$M_i = \frac{\alpha_i}{\gamma_i + g_i E}, \qquad \alpha_E = \gamma_E E + \sum_{i=1}^{2} (1 - \beta_i)\,g_i E M_i = \gamma_E E + \sum_{i=1}^{2} \frac{(1 - \beta_i)\,g_i E\,\alpha_i}{\gamma_i + g_i E}.$$

Look closely at the factor $(1 - \beta_i)$: **stoichiometric co-degradation or sequestration ($1 - \beta_i > 0$) couples $M_1$ and $M_2$ through $E$**, whereas in the strictly catalytic limit ($\beta_i = 1$, $C_i \ll E_T$), $\alpha_E = \gamma_E E$ decouples $E$ completely and eliminates steady-state ceRNA crosstalk!

### C. Threshold Ultrasensitivity Near Equimolar Balance
To expose threshold ultrasensitivity analytically, take the symmetric stoichiometric limit ($\beta_1 = \beta_2 = 0$, $\gamma_1 = \gamma_2 = \gamma$, $g_1 = g_2 = g$) and define total RNA synthesis flux $\alpha_{\text{tot}} = \alpha_1 + \alpha_2$ and silencing rate $x = g E$. Multiplying the steady-state miRNA balance $\alpha_E = (\gamma_E/g) x + \alpha_{\text{tot}} x / (\gamma + x)$ by $(\gamma + x)$ produces the exact quadratic equation:

$$\frac{\gamma_E}{g} x^2 + \left(\frac{\gamma_E \gamma}{g} + \alpha_{\text{tot}} - \alpha_E\right) x - \alpha_E \gamma = 0.$$

Define the tight-binding parameter $\varepsilon = \frac{\gamma_E \gamma}{g \alpha_E} \ll 1$ (strong RISC–RNA binding relative to intrinsic decay). Evaluating the positive root reveals three sharp regimes separated by the **equimolar flux threshold $\theta = \alpha_E$**:
1. **Repressed regime ($\alpha_{\text{tot}} < \alpha_E$):** Free RISC remains abundant ($x \approx \frac{g}{\gamma_E}(\alpha_E - \alpha_{\text{tot}}) \gg \gamma$), pinning $M_1 \approx \frac{\alpha_1 \gamma_E}{g(\alpha_E - \alpha_{\text{tot}})} \ll \alpha_1/\gamma$.
2. **Threshold regime ($\alpha_{\text{tot}} \approx \alpha_E$):** Free RISC collapses to $x \approx \sqrt{\frac{g \gamma \alpha_E}{\gamma_E}}$; small increments in sponge $\alpha_2$ trigger massive logarithmic sensitivity $S_{12} = \frac{\partial \ln M_1}{\partial \ln \alpha_2} > 1$ (**threshold ultrasensitivity**).
3. **Escaped regime ($\alpha_{\text{tot}} > \alpha_E$):** Target + sponge flux exhausts the miRNA supply ($\gamma_E E \ll \alpha_E$), giving the linear asymptote $M_1 \approx \frac{\alpha_1}{\gamma}\left(1 - \frac{\alpha_E}{\alpha_1 + \alpha_2}\right)$ where target scales nearly linearly above threshold.

## 4. Worked Example: RISC Saturation and Ultrasensitive ceRNA Derepression

Consider synthetic transcript `SynthRNA-8A` ($\alpha_m = 4.00\text{ nM/h}$, $\gamma_m = 0.200\text{ h}^{-1}$, baseline $m_0 = 20.0\text{ nM}$).

1. **Linear vs. saturating RISC repression:** With $E_T = 2.00\text{ nM}$, $K_M = 10.0\text{ nM}$, and $k_{\text{cat}} = 3.00\text{ h}^{-1}$ ($V_{\max} = 6.00\text{ nM/h}$), linear conductance is $k_{\text{RISC}} = 0.600\text{ h}^{-1}$, predicting $\gamma_{\text{eff}} = 0.800\text{ h}^{-1}$ and $m_{\text{ss}} = 5.00\text{ nM}$ ($R_{\text{miR}} = 0.250$). Solving exact Michaelis–Menten balance $0.200 m + \frac{6.00 m}{10.0 + m} = 4.00 \implies 0.200 m^2 + 4.00 m - 40.0 = 0$ yields $m_{\text{ss}} = 7.32\text{ nM}$ because moderate target saturation ($[M]/K_M \approx 0.73$) blunts knockdown.
2. **Copy-number sponge threshold:** If $E_T = 1000\text{ molecules/cell}$ and a sponge carries $n_2 = 5$ equivalent sites, sequestering $80\%$ of RISC demands at least $800/5 = 160\text{ bound sponge copies/cell}$—far above typical low-copy lncRNAs ($\sim 1\text{–}10\text{ copies/cell}$).
3. **Coupled stoichiometric ceRNA jump:** Set $\beta = 0$, $\gamma = 0.200\text{ h}^{-1}$, $\gamma_E = 0.200\text{ h}^{-1}$, $g = 2.00\text{ nM}^{-1}\text{h}^{-1}$ ($\gamma_E/g = 0.100$), $\alpha_E = 12.0\text{ nM/h}$, and $\alpha_1 = 4.00\text{ nM/h}$.
   - **Below threshold ($\alpha_2 = 0$, $\alpha_{\text{tot}} = 4.00 < 12.0$):** $0.100 x^2 - 7.980 x - 2.40 = 0 \implies x = 80.10\text{ h}^{-1}$, pinning $M_1 = 4.00 / 80.30 = 0.0498\text{ nM}$ ($99.75\%$ silenced).
   - **Above threshold ($\alpha_2 = 16.0\text{ nM/h}$, $\alpha_{\text{tot}} = 20.0 > 12.0$):** $0.100 x^2 + 8.020 x - 2.40 = 0 \implies x = 0.2981\text{ h}^{-1}$, releasing $M_1 = 4.00 / 0.4981 = 8.03\text{ nM}$—a $161$-fold ultrasensitive derepression across the equimolar threshold!

## 5. Quantitative Scaling & Regime Comparison Table

| ncRNA / RISC Regime | Controlling Parameter / Criterion | Scaling Law | Post-Transcriptional Outcome |
| --- | --- | --- | --- |
| Unsaturated linear RISC | $[M] \ll K_M$, $E_{\text{free}} \approx E_T$ | $R_{\text{miR}} = (1 + k_{\text{RISC}}/\gamma_m)^{-1}$ | Stronger knockdown on stable mRNAs (small $\gamma_m$) |
| Target-saturated RISC | $[M] \gg K_M$ | Clearance caps at $V_{\max} = k_{\text{cat}} E_T$ | Per-molecule repression weakens; quadratic steady-state root |
| Sub-threshold ceRNA | $\alpha_1 + \alpha_2 < \alpha_E/(1-\beta)$ | $M_1 \approx \frac{\alpha_1 \gamma_E}{g(\alpha_E - \alpha_{\text{tot}})}$ | Deep target repression; small sponge changes have minimal effect |
| Near-threshold ceRNA | $\alpha_1 + \alpha_2 \approx \alpha_E/(1-\beta)$, $\varepsilon \ll 1$ | Sensitivity $S_{12} = \partial\ln M_1/\partial\ln \alpha_2 \gg 1$ | Sharp ultrasensitive switch and strong sponge–target crosstalk |
| Purely catalytic RISC | $\beta = 1$, $C_i \ll E_T$ | $E = \alpha_E/\gamma_E$ independent of $M_2$ | Steady-state ceRNA crosstalk vanishes regardless of $\alpha_2$ |
| Intronic miRNA IFFL | Co-regulated $\alpha_m = aX$, $k_{\text{RISC}} = cX$ | $m_{\text{ss}} = \frac{aX}{\gamma_m + cX} \to \frac{a}{c}$ | Gene-dosage and burst-amplitude buffering at large $X$ |

## 6. Model Breakdown & Experimental Confounders

Well-mixed RISC Michaelis–Menten and binary ceRNA titration ODEs fail under four confounders:

1. **Whole-transcriptome target-pool buffering:** Endogenous mammalian miRNAs bind hundreds of transcripts simultaneously, creating a huge background pool of binding sites; overexpressing a single putative ceRNA rarely shifts total cellular site flux enough to cross the stoichiometric threshold unless expression reaches thousands of sites per cell.
2. **Target-directed miRNA degradation (TDMD) vs. catalytic recycling:** Extensive $3'$ supplementary base-pairing actively recruits ubiquitin ligases that degrade AGO-loaded miRNA ($\beta \to 0$), whereas seed-only pairing recycles AGO catalytically ($\beta \to 1$), shifting the same molecule across qualitatively different crosstalk regimes.
3. **Translational repression and P-body compartmentalization:** miRNAs inhibit eIF4F-dependent translation initiation before mRNA cleavage completes and partition complexes into phase-separated P-bodies, causing protein knockdown to diverge from bulk mRNA decay kinetics.
4. **Strict non-operational scope boundaries:** All copy numbers, $K_M$, recycling fractions, and ceRNA fluxes are original synthetic teaching parameters; therapeutic siRNA/miRNA dosing, delivery formulations, and clinical diagnostic biomarker cutoffs are strictly excluded.
