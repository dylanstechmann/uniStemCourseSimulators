# Translation Initiation, Ribosome Kinetic Proofreading, Codon Dwell Times, and Polysome Flux

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Initiation Mechanics and Rate-Limiting Commitment

Protein synthesis translates mRNA codons into polypeptides through initiation, elongation, termination, and ribosome recycling. Because every initiation event commits a ribosome to synthesizing hundreds of peptide bonds, initiation typically dominates steady-state protein output:
- **Bacteria:** The $30\text{S}$ subunit base-pairs its anti-Shine–Dalgarno $16\text{S}$ rRNA motif with the mRNA Shine–Dalgarno (SD) site upstream of $\text{AUG}$, assisted by $\text{IF1, IF2, IF3}$ and $\text{fMet-tRNA}_i^{\text{fMet}}$.
- **Eukaryotes:** The $43\text{S}$ pre-initiation complex engages the $5'\ \text{m}^7\text{G}$ cap via $\text{eIF4F}$ ($\text{eIF4E/eIF4G}$) and scans $5' \to 3'$ until $\text{AUG}$ recognition triggers $\text{eIF2}$-GTP hydrolysis and $60\text{S}$ joining.

If initiation attempts occur at rate $k_{\text{init}}$ on an mRNA whose start footprint $l_{\text{rib}} \approx 10\text{ codons}$ clears in time $\tau_{\text{clear}} = l_{\text{rib}} / v_{\text{el}}$, steric self-blocking limits effective flux to $\alpha_p = k_{\text{init}} / (1 + k_{\text{init}}\tau_{\text{clear}})$.

## 2. First-Principles Derivation: Hopfield–Ninio Kinetic Proofreading and TASEP Ribosome Traffic

### A. Steady-State Hopfield–Ninio Kinetic Proofreading in tRNA Decoding
A single $\text{G:U}$ wobble mismatch in the A-site codon–anticodon minihelix differs in binding free energy from a cognate $\text{G:C}$ pair by only $\Delta\Delta G^\circ \approx 2.5\text{–}3.5\text{ kcal/mol}$. At thermodynamic equilibrium, detailed balance caps fidelity at $\eta_0 = \exp(-\Delta\Delta G^\circ / RT) \sim 5 \times 10^{-3}\text{–}1.5 \times 10^{-2}$, roughly two orders of magnitude noisier than observed translation error ($\sim 10^{-4}\text{–}10^{-3}$).

The ribosome breaks the equilibrium floor by coupling codon recognition to irreversible $\text{EF-Tu}\cdot\text{GTP}$ hydrolysis ($\Delta G_{\text{GTP}} \ll -10\,k_B T$) in a branched two-stage network for ternary complex $T$ binding ribosome $R$:

$$R + T \xrightleftharpoons[k_{-1}]{k_1} RT \xrightarrow{k_p} RT^* \xrightarrow{k_{\text{acc}}} \text{peptide}, \qquad RT^* \xrightarrow{k_{\text{rej}}} R + T.$$

Here $k_p$ is GTPase activation/hydrolysis producing the post-hydrolysis state $RT^*$ (with $\text{EF-Tu}\cdot\text{GDP}$ released so $RT^* \to RT$ is negligible), $k_{\text{acc}}$ is peptidyl-transfer accommodation, and $k_{\text{rej}}$ is irreversible proofreading rejection of unshielded aa-tRNA. Solving the steady-state kinetic equations $\frac{d[RT]}{dt} = 0$ and $\frac{d[RT^*]}{dt} = 0$:

$$k_1 [R][T] = (k_{-1} + k_p)[RT] \implies [RT] = \frac{k_1 [R][T]}{k_{-1} + k_p},$$

$$k_p [RT] = (k_{\text{rej}} + k_{\text{acc}})[RT^*] \implies v_{\text{prod}} = k_{\text{acc}}[RT^*] = \frac{k_1 k_p k_{\text{acc}} [R][T]}{(k_{-1} + k_p)(k_{\text{rej}} + k_{\text{acc}})}.$$

Consider conservative binding-only discrimination where cognate ($\text{cog}$) and near-cognate ($\text{near}$) complexes share identical $k_1, k_p, k_{\text{acc}}$ and equal intracellular concentrations $[T]$, while the weaker near-cognate minihelix dissociates faster by factor $\eta_0^{-1} = e^{\Delta\Delta G^\circ/(RT)}$ at both steps ($k_{-1,\text{near}} = \eta_0^{-1} k_{-1,\text{cog}}$, $k_{\text{rej,near}} = \eta_0^{-1} k_{\text{rej,cog}}$). Taking the exact flux ratio yields:

$$f_{\text{err}} = \frac{v_{\text{prod,near}}}{v_{\text{prod,cog}}} = \left(\frac{k_{-1,\text{cog}} + k_p}{k_{-1,\text{near}} + k_p}\right)\!\left(\frac{k_{\text{rej,cog}} + k_{\text{acc}}}{k_{\text{rej,near}} + k_{\text{acc}}}\right).$$

In the **slow-forward, high-accuracy limit** ($k_p \ll k_{-1,\text{cog}}$ and $k_{\text{acc}} \ll k_{\text{rej,cog}}$), both fractions approach $\eta_0$, multiplying to beat equilibrium quadratically:

$$f_{\text{err}} \longrightarrow \left(\frac{k_{-1,\text{cog}}}{k_{-1,\text{near}}}\right)\!\left(\frac{k_{\text{rej,cog}}}{k_{\text{rej,near}}}\right) = \eta_0^2 = \exp\!\left(-\frac{2\,\Delta\Delta G^\circ}{RT}\right).$$

Crucially, proofreading incurs an unavoidable **speed–accuracy–energy trade-off**: each cognate accommodation consumes on average $W_{\text{GTP}} = \frac{k_{\text{acc}} + k_{\text{rej,cog}}}{k_{\text{acc}}} = 1 + \frac{k_{\text{rej,cog}}}{k_{\text{acc}}}$ molecules of GTP. Pushing $k_{\text{acc}} \ll k_{\text{rej,cog}}$ to approach $\eta_0^2$ wastes many GTPs per cognate amino acid and slows elongation, whereas real ribosomes also exploit induced-fit conformational acceleration ($k_{p,\text{cog}} > k_{p,\text{near}}$) to retain both high speed and low GTP waste.

### B. TASEP Polysome Ribosome Traffic Flux Derivation
Along an mRNA of $L_{\text{codons}}$ codons with codon dwell times $\tau_i$, single-ribosome transit time is $T_{\text{el}} = \sum_{i=1}^{L_{\text{codons}}} \tau_i$ and average speed is $\bar{v}_{\text{el}} = L_{\text{codons}} / T_{\text{el}}$. At dilute ribosome density $\rho = \langle N_{\text{rib}} \rangle / L_{\text{codons}}$, Little's law gives $\langle N_{\text{rib}} \rangle = J T_{\text{el}}$ and linear current $J = \rho \bar{v}_{\text{el}}$.

When ribosomes carry a steric footprint of $\ell \approx 9\text{–}10\text{ codons}$ and hop uniformly at rate $v_0$, a ribosome can advance one codon only if the codon immediately ahead is empty. In a simplified mean-field continuum exclusion model where the fraction of uncovered codons is simply $1 - \ell \rho$, the ribosome traffic current takes the parabolic form:

$$J_{\text{cont}}(\rho) = \rho\,v_0\,(1 - \ell \rho).$$

Differentiating $\frac{dJ_{\text{cont}}}{d\rho} = v_0(1 - 2\ell\rho) = 0$ gives peak density $\rho^*_{\text{cont}} = \frac{1}{2\ell}$ and maximal flux $J_{\max,\text{cont}} = \frac{v_0}{4\ell}$.

However, for extended particles of size $\ell > 1$ on a discrete 1D lattice (**Totally Asymmetric Simple Exclusion Process, TASEP**), the MacDonald–Gibbs–Pipkin configurational entropy correction accounts for the fact that an empty site can be followed by either an empty site or a ribosome front, yielding conditional forward vacancy probability $p_{\text{empty}} = \frac{1 - \ell\rho}{1 - (\ell - 1)\rho}$:

$$J(\rho) = \frac{\rho\,v_0\,(1 - \ell\rho)}{1 - (\ell - 1)\rho}.$$

Setting $\frac{dJ}{d\rho} = 0$ reduces the numerator derivative to $(1 - 2\ell\rho)(1 - (\ell - 1)\rho) + \rho(1 - \ell\rho)(\ell - 1) = 1 - 2\ell\rho + \ell(\ell - 1)\rho^2 = 0$. Taking the physical root $\rho^* < 1/\ell$ produces the exact TASEP maximal-current density and capacity:

$$\rho^* = \frac{1}{\sqrt{\ell}(\sqrt{\ell} + 1)}, \qquad J_{\max} = \frac{v_0}{(\sqrt{\ell} + 1)^2}.$$

Both formulas reduce to $J_{\max} = v_0/4$ at $\ell = 1$, while for realistic footprint $\ell = 9$, exact lattice exclusion permits $J_{\max} = v_0 / 16$ versus $v_0 / 36$ in the naive continuum formula. Exceeding $J_{\max}$ at initiation or hitting a rare-codon bottleneck ($v_{\text{slow}}$) shifts the transcript from the **initiation-limited (low-density)** phase into a **jammed (high-density)** phase that triggers ribosome collisions and Ribosome-Associated Quality Control (RQC).

## 3. Worked Example: Proofreading Kinetics, Polysome Spacing, and TASEP Capacity

Consider synthetic mRNA `SynthORF-9A` of length $L_{\text{codons}} = 300\text{ codons}$ with ribosome footprint $\ell = 9\text{ codons}$ ($\sqrt{\ell} = 3$).

1. **Thermodynamic vs. finite-rate Hopfield proofreading:** For $\Delta\Delta G^\circ = 2.80\text{ kcal/mol}$ at $310\text{ K}$ ($RT = 0.616\text{ kcal/mol}$), equilibrium floor is $\eta_0 = f_{\text{eq}} = \exp(-2.80/0.616) = 1.062 \times 10^{-2}$ ($1$ error in $94$ codons), while ideal two-step proofreading reaches $\eta_0^2 = 1.127 \times 10^{-4}$ ($1$ error in $8870$ codons). At finite forward rates ($k_{-1,\text{cog}} = 4.0\text{ s}^{-1}$, $k_p = 20.0\text{ s}^{-1}$, $k_{\text{rej,cog}} = 2.0\text{ s}^{-1}$, $k_{\text{acc}} = 18.0\text{ s}^{-1}$, and $50$-fold faster near-cognate off-rates $200.0\text{ s}^{-1}$ and $100.0\text{ s}^{-1}$):
   $$f_{\text{err}} = \left(\frac{24.0}{220.0}\right)\!\left(\frac{20.0}{118.0}\right) = 0.1091 \times 0.1695 = 0.01849\ (54.1\times\text{ selectivity}),$$
   beating the $50\times$ equilibrium ceiling at low GTP tax $W_{\text{GTP}} = 1 + 2.0/18.0 = 1.111\text{ GTP/amino acid}$.
2. **Codon dwell and polysome occupancy:** With $280$ fast codons ($\tau_{\text{fast}} = 0.050\text{ s}$, $14.0\text{ s}$) and $20$ slow codons ($\tau_{\text{slow}} = 0.300\text{ s}$, $6.0\text{ s}$), $T_{\text{el}} = 20.0\text{ s}$ and $\bar{v}_{\text{el}} = 15.0\text{ codons/s}$. At initiation flux $J = 0.400\text{ s}^{-1}$, Little's law yields $\langle N_{\text{rib}} \rangle = 0.400 \times 20.0 = 8.00\text{ ribosomes}$ (spacing $37.5\text{ codons}$).
3. **TASEP capacity vs. continuum limit:** With $v_0 = 16.0\text{ codons/s}$ and $\ell = 9$, simplified $J_{\max,\text{cont}} = 16.0/36 = 0.444\text{ s}^{-1}$ underestimates exact lattice capacity:
   $$J_{\max} = \frac{16.0}{(\sqrt{9} + 1)^2} = \frac{16.0}{16} = 1.00\text{ proteins/s} \qquad (\rho^* = 0.0833\text{ codons}^{-1}).$$
   If a stall cluster lowers local velocity to $v_{\text{slow}} = 2.00\text{ codons/s}$, local capacity drops to $2.00/16 = 0.125\text{ s}^{-1} < 0.400\text{ s}^{-1}$, making ribosome queuing and collisions unavoidable.

## 4. Quantitative Scaling & Regime Comparison Table

| Translation & Traffic Regime | Controlling Parameter / Criterion | Scaling Law | Biophysical & Proteomic Outcome |
| --- | --- | --- | --- |
| Equilibrium tRNA decoding | Single binding step ($\Delta\Delta G^\circ$) | $\eta_0 = \exp(-\Delta\Delta G^\circ/RT) \sim 10^{-2}$ | Too error-prone to sustain long multi-domain proteins |
| Ideal Hopfield proofreading | $k_p \ll k_{-1}$, $k_{\text{acc}} \ll k_{\text{rej}}$ | $f_{\text{err}} \to \eta_0^2$, $W_{\text{GTP}} = 1 + k_{\text{rej,cog}}/k_{\text{acc}}$ | Quadratic accuracy gain at high GTP dissipation and slower speed |
| Induced-fit + proofreading | $k_{p,\text{cog}} > k_{p,\text{near}}$ + GTP branch | $f_{\text{err}} \ll \eta_0$ with $W_{\text{GTP}} \approx 1.05\text{–}1.2$ | Simultaneous fast elongation ($\sim 15\text{–}20\text{ aa/s}$) and $10^{-4}$ fidelity |
| Dilute initiation-limited polysome | $k_{\text{init}} \ll J_{\max}$, $\ell\rho \ll 1$ | $\langle N_{\text{rib}} \rangle = J T_{\text{el}}$, $J \approx k_{\text{init}}$ | Protein output scales linearly with initiation; rare collisions |
| Continuum vs. lattice TASEP max | Footprint $\ell \approx 9\text{–}10\text{ codons}$ | $J_{\max,\text{cont}} = \frac{v_0}{4\ell}$ vs. $J_{\max} = \frac{v_0}{(\sqrt{\ell}+1)^2}$ | Exact $\ell$-mer entropy sustains higher peak flux before jamming |
| Rare-codon bottleneck jam | $k_{\text{init}} > v_{\text{slow}}/(\sqrt{\ell}+1)^2$ | Upstream queue density $\rho \to 1/\ell$ | Disome collisions trigger RQC and No-Go mRNA decay |

## 5. Model Breakdown & Experimental Confounders

Two-stage Hopfield kinetics and homogeneous mean-field TASEP break down under four experimental confounders:

1. **Aminoacyl-tRNA competition and starved codon depletion:** Real cells hold unequal cognate versus near-cognate ternary-complex pools; amino-acid starvation collapses cognate $[T]$ locally, raising misincorporation and frameshifting far above equal-pool $\eta_0^2$ bounds.
2. **mRNA secondary-structure unwinding and nascent-chain mechanics:** Stable stem-loops downstream of the A-site and electrostatic arrest peptides inside the exit tunnel create sequence-dependent dwell barriers violated by uniform-$v_0$ TASEP.
3. **Ribosome profiling footprint biases:** Translation-inhibitor pretreatment, nuclease digestion preferences, and disome-protected fragments that escape monosome size selection distort inferred codon dwell times $\tau_i$ and local density $\rho$.
4. **Strict non-operational scope boundaries:** All codon dwell times, kinetic proofreading constants, and TASEP capacities are original synthetic educational parameters; clinical mRNA sequence optimization, therapeutic protein dosing, and cell-free synthesis recipes are strictly excluded.
