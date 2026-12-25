# CRISPRi / dCas9 Competitive Repression Kinetics & Synthetic Locus Specificity

## Learning aims

Catalytically inactive Cas9 (dCas9) guided by programmable single-guide RNAs (sgRNAs) enables modular transcriptional repression—**CRISPR interference (CRISPRi)**—by sterically blocking RNA polymerase binding or elongation without cleaving DNA. From a systems-engineering viewpoint, CRISPRi replaces fixed protein-operator pairs with a single shared effector pool (dCas9) multiplexed across arbitrary synthetic reporter loci. Yet sharing one dCas9 protein pool introduces **competitive loading (resource titration)** across co-expressed guides and forces quantitative attention to **mismatch-dependent binding specificity**. In this module we model dCas9–sgRNA assembly and steric repression kinetics strictly on abstract, benign synthetic reporter promoters (`SYN_P1`–`SYN_P4`), derive exact fold-repression and competitive multiplexing crosstalk laws, and quantify thermodynamic mismatch specificity ratios.

## Abstract kinetic architecture of CRISPRi on synthetic promoters

Consider a strictly abstract computational model of CRISPRi regulating benign synthetic fluorescent reporter promoters (`SYN_P1`, `SYN_P2`, ...) inside a simplified chassis model. Repression proceeds in two coupled binding equilibria:
1. **Guide loading into the shared dCas9 pool:** Free dCas9 ($D_{\mathrm{free}}$) binds guide RNA $g_i$ with dissociation constant $K_{g,i}$ to form active ribonucleoprotein complex $C_i = \mathrm{dCas9}\text{--}g_i$.
2. **Steric promoter occlusion:** Active complex $C_i$ binds its cognate synthetic target operator $O_i$ with dissociation constant $K_{d,i}$ (in $\mathrm{nM}$), blocking transcriptional initiation from `SYN_P_i` except for a small basal escape fraction $\epsilon_i \in [0, 1)$.

Notice the striking mathematical isomorphism to both Module 2 (Hill promoter occupancy with $n = 1$) and Module 7 (competitive resource partitioning across shared host ribosomes)!

## Derivation: Steric fold-repression, shared-dCas9 crosstalk, and mismatch specificity

### 1. Single-target CRISPRi fold-repression with basal escape floor

At quasi-steady state with free active complex concentration $[C_i]_{\mathrm{free}}$ well above operator copy number ($[C_i]_{\mathrm{free}} \gg [O_i]_{\mathrm{tot}}$), the bound operator fraction is $\theta_{\mathrm{bound}} = \frac{[C_i]_{\mathrm{free}}}{K_{d,i} + [C_i]_{\mathrm{free}}}$ and the unbound fraction is $1 - \theta_{\mathrm{bound}} = \frac{K_{d,i}}{K_{d,i} + [C_i]_{\mathrm{free}}}$. If occupied promoters still allow fractional transcriptional read-through/escape $\epsilon_i \ge 0$, relative promoter activity is:

$$\frac{y_{\mathrm{rep}}}{y_{\mathrm{max}}} = (1 - \theta_{\mathrm{bound}}) + \epsilon_i\,\theta_{\mathrm{bound}} = \frac{K_{d,i} + \epsilon_i [C_i]_{\mathrm{free}}}{K_{d,i} + [C_i]_{\mathrm{free}}}.$$

Inverting this expression gives the exact **CRISPRi fold-repression ($\mathrm{FR}$)**:

$$\begin{aligned}
\mathrm{FR}_i &= \frac{y_{\max}}{y_{\mathrm{rep}}} = \frac{1 + [C_i]_{\mathrm{free}} / K_{d,i}}{1 + \epsilon_i\,[C_i]_{\mathrm{free}} / K_{d,i}}.
\end{aligned}$$

Two limiting regimes govern design performance:
- **Zero-leak limit ($\epsilon_i = 0$):** $\mathrm{FR}_i = 1 + [C_i]_{\mathrm{free}} / K_{d,i}$, growing linearly without bound as complex concentration increases.
- **Saturated escape-floor limit ($[C_i]_{\mathrm{free}} / K_{d,i} \gg 1/\epsilon_i$):** $\mathrm{FR}_i \to 1 / \epsilon_i$! Even infinite dCas9 concentration cannot surpass $50$-fold repression if basal escape is $\epsilon_i = 0.02$.

### 2. Multiplexed competitive dCas9 partitioning ("sponge crosstalk")

Now co-express $M$ distinct synthetic guides ($g_1, \dots, g_M$) competing for a single conserved cellular pool of dCas9 with total concentration $D_{\mathrm{tot}} = [D]_{\mathrm{free}} + \sum_{j=1}^M [C_j]$. At quasi-steady binding equilibrium $[C_j] = [D]_{\mathrm{free}} ([g_j] / K_{g,j})$, define each guide's dimensionless **dCas9 loading demand** $w_j = [g_j] / K_{g,j}$. Solving for $[D]_{\mathrm{free}}$ immediately yields:

$$\begin{aligned}
[D]_{\mathrm{free}} &= \frac{D_{\mathrm{tot}}}{1 + \sum_{j=1}^M w_j}, \\
[C_i] &= D_{\mathrm{tot}}\,\frac{w_i}{1 + \sum_{j=1}^M w_j}.
\end{aligned}$$

Evaluate the impact of multiplexing $M$ identical strong guides ($w_1 = \cdots = w_M = w \gg 1$):
- When $M = 1$ (single guide): $[C_1] \approx D_{\mathrm{tot}}$, achieving maximum single-target repression $\mathrm{FR}_1 \approx 1 + D_{\mathrm{tot}} / K_d$.
- When $M$ equal guides are expressed simultaneously: each guide receives only $[C_i] \approx D_{\mathrm{tot}} / M$! Consequently, adding $M - 1$ competitor guides **de-represses** Target 1 by dropping its complex concentration $M$-fold—an unintended positive crosstalk coupling across nominally orthogonal synthetic logic gates!

More generally, when guide $1$ ($w_1$) operates alone versus alongside a competitor guide $2$ ($w_2$), the fractional retention of active complex $C_1$ is:

$$\frac{[C_1]_{\mathrm{with}\ g_2}}{[C_1]_{\mathrm{alone}}} = \frac{1 + w_1}{1 + w_1 + w_2}.$$

### 3. Thermodynamic mismatch penalty and synthetic off-target specificity ratio

How strongly does a base mismatch in a synthetic off-target locus reduce unintended CRISPRi repression? Under a simplified Boltzmann free-energy model, a mismatch introducing free-energy penalty $\Delta \Delta G_{\mathrm{mm}} > 0$ (expressed in dimensionless $k_B T$ units as $\Delta \tilde{G} = \Delta \Delta G_{\mathrm{mm}} / (k_B T)$) weakens binding affinity exponentially:

$$K_{d,\mathrm{off}} = K_{d,\mathrm{on}}\,\exp(\Delta \tilde{G}).$$

For zero-leak steric repression ($\epsilon = 0$), the **excess repression specificity ratio** $S_{\mathrm{spec}}$ compares on-target against off-target occupancy odds:

$$S_{\mathrm{spec}} = \frac{\mathrm{FR}_{\mathrm{on}} - 1}{\mathrm{FR}_{\mathrm{off}} - 1} = \frac{[C] / K_{d,\mathrm{on}}}{[C] / K_{d,\mathrm{off}}} = \frac{K_{d,\mathrm{off}}}{K_{d,\mathrm{on}}} = \exp(\Delta \tilde{G}).$$

Look closely at the trade-off between maximum on-target repression and off-target leakage when $[C]$ is cranked too high! Even if $S_{\mathrm{spec}} = 100$ ($K_{d,\mathrm{off}} = 100\,K_{d,\mathrm{on}}$), pushing $[C] = 500\,K_{d,\mathrm{on}}$ achieves strong on-target repression ($\mathrm{FR}_{\mathrm{on}} = 501$-fold) at the steep cost of **6-fold unintended off-target repression** ($\mathrm{FR}_{\mathrm{off}} = 1 + 500/100 = 6.0$-fold)! Optimal circuit specificity therefore operates at moderate $[C]$ positioned geometrically between $K_{d,\mathrm{on}}$ and $K_{d,\mathrm{off}}$:

$$[C]_{\mathrm{opt}} = \sqrt{K_{d,\mathrm{on}}\,K_{d,\mathrm{off}}},$$

which maximizes the on-target versus off-target occupancy contrast!

## Fully worked example

Analyze a synthetic computational CRISPRi system targeting benign fluorescent reporter promoters `SYN_P1` and `SYN_P2` with total pool $D_{\mathrm{tot}} = 100.0\ \mathrm{nM}$ and on-target dissociation constant $K_{d,\mathrm{on}} = 5.0\ \mathrm{nM}$.

1. **Single-guide repression with and without basal escape floor:**
   Suppose Guide 1 has strong loading demand $w_1 = 19.0$, giving active complex concentration:

$$[C_1]_{\mathrm{alone}} = 100.0 \times \frac{19.0}{1 + 19.0} = 95.0\ \mathrm{nM}.$$

   - With zero basal escape ($\epsilon = 0$): $\mathrm{FR}_1 = 1 + 95.0 / 5.0 = 20.0$-fold ($95.0\%$ repression).
   - With $2.0\%$ basal escape ($\epsilon = 0.020$):

$$\mathrm{FR}_{1,\mathrm{leaky}} = \frac{1 + 19.0}{1 + 0.020 \times 19.0} = \frac{20.0}{1.380} = 14.49\text{-fold}.$$

2. **Competitive multiplexing crosstalk when a second guide ($w_2 = 20.0$) is induced:**
   Adding Guide 2 raises total demand from $20.0$ to $40.0$, cutting $[C_1]$ exactly in half:

$$\begin{aligned}
[C_1]_{\mathrm{mux}} &= 100.0 \times \frac{19.0}{1 + 19.0 + 20.0} = \frac{1{,}900}{40.0} = 47.5\ \mathrm{nM}, \\
\mathrm{FR}_{1,\mathrm{mux}}\ (\epsilon = 0) &= 1 + \frac{47.5}{5.0} = 10.50\text{-fold}.
\end{aligned}$$

   Merely expressing an unrelated second sgRNA nearly doubles the steady-state reporter leak of `SYN_P1` ($1/20.0 = 5.0\%$ rising to $1/10.5 = 9.52\%$) purely via shared dCas9 competition!

3. **Mismatch specificity ratio and optimal complex concentration:**
   Suppose a synthetic off-target promoter carries mismatches with free-energy penalty $\Delta \tilde{G} = 4.605$ ($\exp(4.605) = 100.0$), giving $K_{d,\mathrm{off}} = 5.0 \times 100.0 = 500.0\ \mathrm{nM}$ and specificity ratio $S_{\mathrm{spec}} = 100.0$.
   - At $[C_1] = 95.0\ \mathrm{nM}$, on-target repression is $20.0$-fold while off-target repression is $1 + 95.0/500.0 = 1.190$-fold ($16.0\%$ unwanted drop).
   - The geometric-mean contrast optimum is $[C]_{\mathrm{opt}} = \sqrt{5.0 \times 500.0} = 50.0\ \mathrm{nM}$, delivering $11.0$-fold on-target repression ($90.9\%$ blocked) with only $1.10$-fold off-target perturbation ($9.1\%$ drop)!

## Regimes, model breakdown and biosafety/non-clinical scope

Equilibrium binding models capture steady-state CRISPRi scaling when DNA replication does not frequently dislodge bound complexes and guide concentrations remain steady. Three biophysical effects cause deviations:

- **Non-equilibrium dissociation and replication-fork clearing:** Because dCas9–sgRNA dissociates extremely slowly in vitro, actual effective unbinding inside dividing cells is often dominated by DNA replication forks sweeping complexes off the promoter once per cell cycle rather than thermal $k_{\mathrm{off}}$!
- **dCas9 cellular toxicity at excessive expression:** Overexpressing dCas9 to overcome multiplexing competition increases nonspecific PAM scanning across the host chromosome, causing ribosomal and transcriptional burden (Module 7) and growth slowdown.
- **Position-dependent PAM and seed nonlinearities:** Mismatch free-energy penalties are strongly non-additive across the PAM-proximal seed region versus PAM-distal bases, requiring empirical positional models rather than uniform single-mismatch scaling.

All CRISPRi models, synthetic target loci (`SYN_P1`–`SYN_P4`), and specificity ratios in this module are strictly benign computational teaching abstractions. This package is unreviewed, formative-only, non-clinical, and non-GMP; it contains zero actionable guide-design workflows, zero wet-lab genome-editing or cloning protocols, zero pathogen/virulence targets, and confers no biosafety or clinical authorization.
