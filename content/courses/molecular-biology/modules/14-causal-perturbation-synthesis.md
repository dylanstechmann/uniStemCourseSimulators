# Cumulative Quantitative Synthesis: Coupled Central-Dogma Control and Multi-Scale Budgets

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. End-to-End Flux Coupling Across the Central Dogma

In a living or synthetic regulatory module, DNA accessibility, transcriptional initiation, mRNA processing/decay, translational proofreading, and stochastic bursting operate as a coupled cascade rather than isolated textbook chapters. Tracing a single perturbation across all scales reveals how upstream thermodynamics propagate into downstream protein abundance and variance.

Consider a locus whose promoter is partially occluded by a nucleosome with unwrapping equilibrium $K_{\text{acc}} = \exp(-\Delta G_{\text{unwrap}} / (k_B T)) \ll 1$, regulated by repressor $R_{\text{tf}}$ and transcribed into an mRNA with synthesis rate $\alpha_m$, splicing inclusion fraction $\Psi$, decay rate $\gamma_m$, and translation rate $k_{\text{tl}}$ per mRNA into protein decaying at rate $\gamma_p$ (including cell-division dilution $\mu$). At deterministic steady state:

$$m_{\text{ss}} = \frac{\alpha_{m,0} \, \text{FC}_{\text{reg}}}{\gamma_m}, \qquad p_{\text{ss}} = \frac{k_{\text{tl}} \, m_{\text{ss}}}{\gamma_p} = \frac{\alpha_{m,0} \, \text{FC}_{\text{reg}} \, k_{\text{tl}}}{\gamma_m \, \gamma_p}.$$

Meanwhile, the **noise amplification factor** from mRNA to protein when $\gamma_p \ll \gamma_m$ satisfies:

$$\eta_{p,\text{int}}^2 \approx \frac{1}{\mu_p} + \frac{F_m}{\mu_m}\left(\frac{\gamma_p}{\gamma_p + \gamma_m}\right) \approx \frac{F_m}{\mu_m}\frac{\gamma_p}{\gamma_m} + \frac{1}{\mu_p},$$

showing that achieving identical mean protein $\mu_p$ via **rare large transcriptional bursts** ($\mu_m$ small, $b_{\text{tx}}$ large, high $k_{\text{tl}}$) generates vastly larger cell-to-cell noise than achieving the same $\mu_p$ via **frequent small bursts** ($\mu_m$ large, modest $k_{\text{tl}}$)!

## 2. ATP/GTP Free-Energy Budgets of Fidelity and Turnover

High molecular precision carries an explicit thermodynamic price:
- **DNA replication & repair:** Each base added consumes $2\text{ phosphoanhydride bonds}$ ($1\text{ dNTP} \to \text{dNMP} + \text{PP}_i \to 2\text{ P}_i$), plus additional ATP/dNTP expenditure whenever proofreading excises misincorporated or even occasional cognate nucleotides.
- **Translation elongation & proofreading:** Every peptide bond consumes at least $4\text{ high-energy phosphate equivalents}$ ($2$ for aminoacyl-tRNA charging + $1\text{ EF-Tu}\cdot\text{GTP}$ + $1\text{ EF-G}\cdot\text{GTP}$), and ribosome proofreading rejects near-cognate (and some cognate) ternary complexes after GTP hydrolysis.
- **Dynamic mRNA/protein turnover:** Maintaining rapid response time $t_{1/2} = \ln 2 / \gamma_m$ requires high synthesis flux $\alpha_m = m_{\text{ss}} \gamma_m$ even at steady state! Halving $t_{1/2}$ at fixed steady-state copy number $m_{\text{ss}}$ doubles transcriptional ATP/NTP expenditure.

## 3. Multi-Scale Timescale Separation and Quasi-Steady-State Validity

Analytical gene-circuit equations rely on **timescale separation**:
1. TF binding/unbinding ($\tau_{\text{TF}} \sim 10^{-1}\text{–}10^{1}\text{ s}$) is usually much faster than mRNA turnover ($\tau_m \sim 10^{2}\text{–}10^{3}\text{ s}$), justifying thermodynamic Boltzmann promoter occupancy.
2. However, **chromatin/nucleosome state switching** or **tight dCas9 R-loop residence** ($\tau_{\text{unbind}} \sim 10^{3}\text{–}10^{4}\text{ s}$) can match or exceed $\tau_m$ and cell-cycle time $\tau_{\text{div}}$! When $\tau_{\text{TF}} \gtrsim \tau_m$, rapid-equilibrium promoter averaging fails and slow promoter switching drives bimodal expression distributions instead of unimodal graded responses.

## 4. Worked Example: Comparing Low-Noise vs. High-Noise Expression Regimes

Consider two synthetic designs `Design-LowBurst` and `Design-HighBurst` engineered to maintain the exact same steady-state protein count $\mu_p = 1000\text{ molecules/cell}$ with protein decay $\gamma_p = 0.010\text{ min}^{-1}$ and mRNA decay $\gamma_m = 0.100\text{ min}^{-1}$ ($\frac{\gamma_p}{\gamma_p + \gamma_m} = \frac{0.010}{0.110} = 0.09091$).

- **Design-LowBurst:** Mean mRNA $\mu_m = 20.0\text{ molecules/cell}$ with Fano factor $F_m = 1.50$, and translation rate $k_{\text{tl}} = 0.500\text{ min}^{-1}$ (checking mean protein: $\mu_p = 20.0 \times 0.500 / 0.010 = 1000$).
  $$\eta_{p,\text{int}}^2 = \frac{1}{1000} + \frac{1.50}{20.0}(0.09091) = 0.00100 + 0.00682 = 0.00782 \implies \text{CV}_{\text{int}} = 8.84\%.$$
- **Design-HighBurst:** Mean mRNA $\mu_m = 2.00\text{ molecules/cell}$ with Fano factor $F_m = 15.0$, and $10\times$ higher translation rate $k_{\text{tl}} = 5.00\text{ min}^{-1}$ ($\mu_p = 2.00 \times 5.00 / 0.010 = 1000$).
  $$\eta_{p,\text{int}}^2 = \frac{1}{1000} + \frac{15.0}{2.00}(0.09091) = 0.00100 + 0.6818 = 0.6828 \implies \text{CV}_{\text{int}} = 82.6\%.$$

Both constructs yield the identical mean protein level ($\mu_p = 1000$), yet `Design-HighBurst` has $87\times$ higher intrinsic protein variance! Moreover, increasing transcriptional burst frequency $k_{\text{on}}$ while keeping $k_{\text{tx}}$ and $k_{\text{tl}}$ balanced halves mRNA cost only if $F_m$ stays bounded.

## 5. Model Assumptions and Non-Operational Boundaries

Steady-state cascade equations assume constant cell volume, non-saturating RNAP/ribosome pools (neglecting translational resource competition across host genes), and exponential decay lifetimes. All copy numbers and noise variances are synthetic mathematical quantities with no clinical, therapeutic, or experimental protocol claims.
