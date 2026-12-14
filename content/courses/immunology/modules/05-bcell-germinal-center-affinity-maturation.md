# B-Cell Activation, Germinal-Center Somatic Hypermutation, and Clonal Selection

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. B-Cell Activation and Germinal-Center Dark/Light Zone Cycling

Naive B cells bearing low-to-moderate affinity IgM/IgD receptors become activated upon multivalent antigen crosslinking (Signal 1) combined with either T-independent PRR/repetitive co-ligation or cognate CD4+ T-follicular-helper (Tfh) CD40L-cytokine help (Signal 2) at the T-B border. Activated B cells seed **germinal centers (GCs)**, compartmentalized microanatomical structures divided into:
- **Dark zone (DZ):** CXCR4-expressing centroblasts proliferate rapidly and express activation-induced cytidine deaminase (**AID**), which deaminates cytosines to uracils in rearranged immunoglobulin variable ($V$) exons, triggering error-prone base-excision and mismatch repair (**somatic hypermutation, SHM**).
- **Light zone (LZ):** Centrocytes exit the cell cycle and compete to capture intact antigen displayed on follicular dendritic cells (FDCs), internalize and process it onto MHC Class II, and present pMHC-II to limiting Tfh cells. B cells that capture more antigen outcompete neighbors for survival signals and cyclic re-entry into the dark zone, while low-affinity or autoreactive variants undergo apoptosis.

## 2. Poisson Somatic Hypermutation and Mutation Branching

Because AID introduces point substitutions across a $V$-region exon of length $L_V$ base pairs at an average rate $r_{\text{SHM}}$ mutations per base pair per cell division, the number of mutations acquired in one division follows a Poisson distribution with mean $\mu_{\text{mut}} = r_{\text{SHM}} L_V$:

$$P(k\text{ mutations}) = \frac{\mu_{\text{mut}}^k e^{-\mu_{\text{mut}}}}{k!}.$$

Typical physiological SHM rates ($\sim 10^{-3}$ per bp per division across $L_V \approx 350$ to $500\text{ bp}$) yield $\mu_{\text{mut}} \approx 0.35$ to $0.50$ mutations per daughter V-region per division. Note the evolutionary trade-off:
- With probability $P(0) = e^{-\mu_{\text{mut}}}$, a daughter clone retains an unmutated V exon and preserves current affinity.
- Among mutated sequences, a fraction $p_{\text{lethal}}$ destroys framework folding or introduces premature stop codons, a silent/neutral fraction leaves affinity unchanged, and only a small fraction $p_{\text{aff+}}$ improves antigen binding. If $\mu_{\text{mut}}$ rises too high (error catastrophe), lethal hits overwhelm rare affinity-improving variants; if $\mu_{\text{mut}}$ is too low, affinity cannot climb over realistic GC lifetimes.

## 3. Competitive Antigen Capture and Multi-Cycle Clonal Expansion

In the light zone, suppose clone $i$ expresses BCR affinity $K_{d,i}$ and encounters effective FDC antigen density $[\text{Ag}]$. Its fractional BCR antigen capture scales as:

$$\theta_i = \frac{[\text{Ag}]}{[\text{Ag}] + K_{d,i}}.$$

When two clones—wild-type germline (`wt`) and affinity-matured mutant (`mut`)—compete for limiting Tfh survival factor with cycle survival/proliferation multiplier $s_i$ (e.g., proportional to captured antigen $\theta_i$ or net birth-death balance $e^{(b_i - d_i)\Delta t}$), their relative population ratio grows geometrically across $G$ GC selection cycles:

$$\frac{N_{\text{mut}}(G)}{N_{\text{wt}}(G)} = \frac{N_{\text{mut}}(0)}{N_{\text{wt}}(0)} \left(\frac{s_{\text{mut}}}{s_{\text{wt}}}\right)^G.$$

Equivalently, in continuous birth-death time $t$, if the mutant gains net growth advantage $\Delta r = (b_{\text{mut}} - d_{\text{mut}}) - (b_{\text{wt}} - d_{\text{wt}}) > 0$, the ratio grows as $\exp(\Delta r \, t)$. Notice that as antigen becomes scarcer (lower $[\text{Ag}]$) or is masked by soluble feedback antibody, $\theta_{\text{wt}}$ drops sharply whenever $K_{d,\text{wt}} > [\text{Ag}]$, intensifying selection stringency for low-$K_d$ mutants.

## 4. Worked Example: Synthetic Germinal Center Clone `SynthGC-5`

Consider a synthetic B-cell clone `SynthGC-5` with $V$-region target length $L_V = 400\text{ bp}$ and SHM rate $r_{\text{SHM}} = 1.0 \times 10^{-3}\text{ mutations/(bp}\cdot\text{division)}$. In the light zone, effective FDC antigen is $[\text{Ag}] = 20.0\text{ nM}$, germline affinity is $K_{d,\text{wt}} = 80.0\text{ nM}$, and an improved mutant achieves $K_{d,\text{mut}} = 5.0\text{ nM}$.

1. **Expected mutations per division and Poisson probabilities:**
   $$\mu_{\text{mut}} = 1.0 \times 10^{-3} \times 400 = 0.400\text{ mutations/division}.$$
   The probability of zero mutations in one division is $P(0) = e^{-0.400} = 0.6703$, and the probability of exactly one mutation is $P(1) = 0.400 \, e^{-0.400} = 0.2681$.
2. **Fractional antigen capture in the light zone:**
   $$\theta_{\text{wt}} = \frac{20.0}{20.0 + 80.0} = 0.2000, \qquad \theta_{\text{mut}} = \frac{20.0}{20.0 + 5.0} = 0.8000.$$
   The mutant captures $0.8000 / 0.2000 = 4.00$-fold more antigen per unit surface BCR.
3. **Multi-cycle clonal takeover:** Suppose per-cycle net expansion ratios scale so $s_{\text{mut}} / s_{\text{wt}} = 1.50$, and the mutant starts at ratio $N_{\text{mut}}(0)/N_{\text{wt}}(0) = 0.010$ (1% of the GC). After $G = 10$ cycles:
   $$\frac{N_{\text{mut}}(10)}{N_{\text{wt}}(10)} = 0.010 \times (1.50)^{10} = 0.010 \times 57.665 = 0.5767,$$
   and after $G = 15$ cycles, the ratio reaches $0.010 \times 1.50^{15} = 4.379$, flipping the mutant into the majority clone.

## 5. Model Assumptions and Non-Operational Boundaries

Geometric cycle selection treats light-zone antigen concentration $[\text{Ag}]$ and cycle duration as constant and neglects spatial stochastic drift, Tfh contact-time saturation, and class-switch recombination coupling. All parameters (`SynthGC-5`) are synthetic educational models; no vaccine schedule optimization, clinical antibody engineering, or human dosing calculations are presented.
