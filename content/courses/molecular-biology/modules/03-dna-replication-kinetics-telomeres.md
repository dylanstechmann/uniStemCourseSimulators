# DNA Replication Kinetics, Processivity, Okazaki Timing, and Telomere Scaling

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Replication Origins, Licensing, and Fork Architecture

Semiconservative DNA replication copies an entire genome **exactly once per cell cycle**. Eukaryotes prevent re-replication by temporally separating **origin licensing** (loading inactive $\text{MCM2–7}$ helicases in low-CDK G1) from **origin firing** (CDK/DDK activation of Cdc45–MCM–GINS in S phase while blocking new loading). Because all DNA polymerases extend $3'\text{-OH}$ primers strictly $5' \to 3'$, antiparallel templates force fork asymmetry: continuous **leading-strand** synthesis versus discontinuous **lagging-strand** synthesis in **Okazaki fragments** ($\sim 1000\text{–}2000\text{ nt}$ in bacteria; $\sim 100\text{–}200\text{ nt}$ in eukaryotes), initiated by primase/Pol $\alpha$ and matured by Pol $\delta$, FEN1/RNase H, and DNA ligase.

## 2. Processivity, Fork Completion Time, and Multiplicative Fidelity

If nucleotide incorporation proceeds at rate $k_{\text{pol}}$ and polymerase dissociation at $k_{\text{off}}$, single-step continuation probability $p = k_{\text{pol}}/(k_{\text{pol}} + k_{\text{off}})$ yields geometric **mean processive run length**:

$$\langle N_{\text{run}} \rangle = \frac{k_{\text{pol}}}{k_{\text{off}}} = \frac{1}{1 - p},$$

boosted from $\sim 10^1\text{ nt}$ to $> 10^4\text{ nt}$ by sliding clamps ($\beta$-clamp, PCNA). Across a genome of length $G$ with $M$ synchronous bidirectional origins moving at $v_{\text{fork}}$, minimum S-phase duration and Okazaki cycle period are:

$$T_{\text{rep, min}} = \frac{G}{2 M v_{\text{fork}}}, \qquad \tau_{\text{Ok}} = \frac{L_{\text{Ok}}}{v_{\text{fork}}}.$$

Because stochastic origin spacing makes the longest replicon $L_{\max}$ set $L_{\max}/(2 v_{\text{fork}})$, dormant backup origins prevent random-completion failure. Replication accuracy compounds multiplicatively across base insertion ($\epsilon_{\text{ins}} \sim 10^{-5}$), $3' \to 5'$ exonuclease proofreading ($\epsilon_{\text{proof}} \sim 10^{-2}$), and post-replicative mismatch repair ($\epsilon_{\text{MMR}} \sim 10^{-3}$):

$$\epsilon_{\text{net}} = \epsilon_{\text{ins}} \cdot \epsilon_{\text{proof}} \cdot \epsilon_{\text{MMR}} \sim 10^{-10}\text{ errors/bp}.$$

## 3. First-Principles Derivation: Okazaki Balance, Proofreading Partitioning, and Telomere Recurrences

### A. Leading–Lagging Okazaki Synthesis Kinetic Balance
In a coupled trombone-loop replisome advancing at constant helicase speed $v_{\text{fork}}$, unwound lagging-strand template lengthens at rate $v_{\text{fork}}$. Completing one Okazaki fragment of length $L_{\text{Ok}}$ consumes sequential durations for RNA priming ($\tau_{\text{prime}}$), clamp loading and polymerase switching ($\tau_{\text{switch}}$), and active lagging-strand elongation ($L_{\text{Ok}} / v_{\text{lag}}$). Preventing runaway growth of the single-stranded loop requires total cycle time not to exceed fork progression period $\tau_{\text{Ok}} = L_{\text{Ok}}/v_{\text{fork}}$:

$$\tau_{\text{prime}} + \tau_{\text{switch}} + \frac{L_{\text{Ok}}}{v_{\text{lag}}} \le \frac{L_{\text{Ok}}}{v_{\text{fork}}}.$$

Solving at equality isolates the minimum sustainable lagging-strand elongation velocity $v_{\text{lag,min}}$:

$$\frac{L_{\text{Ok}}}{v_{\text{lag,min}}} = \frac{L_{\text{Ok}}}{v_{\text{fork}}} - (\tau_{\text{prime}} + \tau_{\text{switch}}) \implies v_{\text{lag,min}} = \frac{v_{\text{fork}}}{1 - (\tau_{\text{prime}} + \tau_{\text{switch}})\,v_{\text{fork}} / L_{\text{Ok}}}.$$

Define the dimensionless overhead fraction $\phi_{\text{oh}} = (\tau_{\text{prime}} + \tau_{\text{switch}}) v_{\text{fork}} / L_{\text{Ok}} < 1$. Whenever priming and handover consume finite time ($\phi_{\text{oh}} > 0$), **lagging-strand polymerization must outpace leading-strand fork progression** ($v_{\text{lag}} > v_{\text{fork}}$) to absorb the transient ssDNA trombone loop $L_{\text{loop,peak}} = v_{\text{fork}}(\tau_{\text{prime}} + \tau_{\text{switch}})$ shielded by SSB/RPA.

### B. Polymerase Exonuclease Proofreading Error Suppression ($f_{\text{err}} = f_{\text{pol}} \cdot f_{\text{exo}}$)
Suppose nucleotide insertion places a wrong base at the $3'$ primer terminus with probability $f_{\text{pol}} = k_{\text{ins,mm}}/(k_{\text{ins,cor}} + k_{\text{ins,mm}}) \ll 1$. From the resulting frayed mismatch complex $E \cdot D_{\text{mm}}$, two irreversible kinetic branches compete:
- **Mismatch extension** locking in the error at rate $k_{\text{ext,mm}} = k_{\text{cat,mm}} \frac{[\text{dNTP}]}{K_{m,\text{mm}} + [\text{dNTP}]}$.
- **Exonuclease transfer and cleavage** melting $3\text{–}4\text{ bp}$ into the $3' \to 5'$ editing pocket at rate $k_{\text{exo,mm}}$.

Because a terminal mismatch slows polymerization ($k_{\text{ext,mm}} \ll k_{\text{ext,cor}}$) while destabilizing the primer end toward editing ($k_{\text{exo,mm}} \gg k_{\text{exo,cor}}$), the probability that an inserted mismatch escapes excision is the exact branching ratio:

$$f_{\text{exo}} = \frac{k_{\text{ext,mm}}}{k_{\text{ext,mm}} + k_{\text{exo,mm}}}.$$

Because excised primers return to the template position where correct insertion succeeds with probability $1 - f_{\text{pol}} \approx 1$, net polymerase error rate prior to MMR multiplies cleanly:

$$f_{\text{err}} = f_{\text{pol}} \cdot f_{\text{exo}} = f_{\text{pol}}\left(\frac{k_{\text{ext,mm}}}{k_{\text{ext,mm}} + k_{\text{exo,mm}}}\right).$$

This branching law directly explains two classic experimental signatures of DNA polymerases:
1. **The next-nucleotide effect:** Raising intracellular $[\text{dNTP}]$ accelerates $k_{\text{ext,mm}}$ without accelerating $k_{\text{exo,mm}}$, increasing $f_{\text{exo}}$ and elevating mutagenesis even in a wild-type exonuclease domain.
2. **Energetic idling cost:** Because correct $3'$ termini occasionally fray into the exonuclease pocket at small but nonzero rate $k_{\text{exo,cor}}$, a fraction $k_{\text{exo,cor}}/(k_{\text{ext,cor}} + k_{\text{exo,cor}})$ of correctly inserted dNTPs is futilely excised to $\text{dNMP} + \text{PP}_i$, representing the thermodynamic dissipation that powers kinetic proofreading beyond single-step base-pairing equilibrium.

### C. End-Replication Telomere Attrition Recurrence and Homeostasis
On linear chromosomes, excising the terminal $5'$ RNA primer and processing the $3'$ overhang removes $\Delta L_{\text{end}}$ base pairs per division. Without telomerase, telomere length obeys the first-order difference recurrence:

$$L_{n+1} = L_n - \Delta L_{\text{end}} \implies L_n = L_0 - n\,\Delta L_{\text{end}},$$

obtained by telescoping $\sum_{k=0}^{n-1}(L_{k+1} - L_k) = -n\,\Delta L_{\text{end}}$, reaching shelterin-uncapping threshold $L_{\text{crit}}$ at $n_{\text{crit}} = (L_0 - L_{\text{crit}})/\Delta L_{\text{end}}$.

When telomerase operates under linear shelterin protein-counting inhibition ($\text{gain}(L_n) = G_0 - \kappa L_n$, $0 < \kappa < 1$), the recurrence becomes:

$$L_{n+1} = (1 - \kappa) L_n + (G_0 - \Delta L_{\text{end}}).$$

Setting $L_{n+1} = L_n = L^*$ gives the homeostatic fixed point $L^* = (G_0 - \Delta L_{\text{end}})/\kappa$. Subtracting $L^*$ yields $L_{n+1} - L^* = (1 - \kappa)(L_n - L^*)$, iterating to exact geometric relaxation:

$$L_n = L^* + (L_0 - L^*)(1 - \kappa)^n,$$

stabilizing telomere length with characteristic convergence scale $\tau_{\text{div}} = -1/\ln(1 - \kappa) \approx 1/\kappa$ divisions.

## 4. Worked Example: Fork Timing, Exonuclease Partitioning, and Telomere Recurrence

Consider synthetic linear chromosome `SynthChrom-3A` ($G = 1.20 \times 10^8\text{ bp}$, $M = 2000$ bidirectional origins, $v_{\text{fork}} = 1500\text{ bp/min}$, $L_{\text{Ok}} = 180\text{ nt}$).

1. **Minimum S-phase duration and Okazaki cycle balance:**
   $$T_{\text{rep, min}} = \frac{1.20 \times 10^8}{2(2000)(1500)} = 20.0\text{ min}, \qquad \tau_{\text{Ok}} = \frac{180}{1500} = 0.120\text{ min} = 7.20\text{ s}.$$
   At $v_{\text{lag}} = 2400\text{ bp/min}$, extension requires $180/2400 = 0.0750\text{ min} = 4.50\text{ s}$, leaving $\tau_{\text{oh}} = 2.70\text{ s}$ for priming and clamp loading (peak transient ssDNA loop $L_{\text{loop,peak}} = (1500/60)(2.70) = 67.5\text{ nt}$).
2. **Proofreading partitioning and genome error count:** With $f_{\text{pol}} = \epsilon_{\text{ins}} = 2.0 \times 10^{-5}$, $k_{\text{ext,mm}} = 0.25\text{ s}^{-1}$, and $k_{\text{exo,mm}} = 24.75\text{ s}^{-1}$:
   $$f_{\text{exo}} = \frac{0.25}{0.25 + 24.75} = 1.0 \times 10^{-2}, \qquad f_{\text{err}} = 2.0 \times 10^{-7}.$$
   Adding MMR ($\epsilon_{\text{MMR}} = 2.0 \times 10^{-3}$) gives $\epsilon_{\text{net}} = 4.0 \times 10^{-10}\text{ errors/bp}$, or $1.20 \times 10^8 \times 4.0 \times 10^{-10} = 0.048\text{ errors/division}$.
3. **Telomere attrition vs. shelterin homeostasis:** Starting at $L_0 = 9000\text{ bp}$ with $\Delta L_{\text{end}} = 75\text{ bp/division}$ and $L_{\text{crit}} = 3000\text{ bp}$, telomerase-negative lineages hit threshold in $(9000 - 3000)/75 = 80\text{ divisions}$. Under active feedback telomerase ($G_0 = 375\text{ bp/division}$, $\kappa = 0.050\text{ division}^{-1}$), $L^* = (375 - 75)/0.050 = 6000\text{ bp}$ and $L_{20} = 6000 + 3000(0.95)^{20} = 7075\text{ bp}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Replication & Fidelity Regime | Controlling Parameter / Criterion | Scaling Law | Physical & Genomic Outcome |
| --- | --- | --- | --- |
| Uniform bidirectional origins | Origin count $M$, speed $v_{\text{fork}}$ | $T_{\text{rep,min}} = G / (2 M v_{\text{fork}})$ | Inverse scaling with $M$; dormant origins buffer stochastic gaps |
| Okazaki trombone balance | Overhead fraction $\phi_{\text{oh}} = \tau_{\text{oh}} v_{\text{fork}} / L_{\text{Ok}}$ | $v_{\text{lag,min}} = v_{\text{fork}} / (1 - \phi_{\text{oh}})$ | Forces $v_{\text{lag}} > v_{\text{fork}}$; $\phi_{\text{oh}} \to 1$ decouples fork |
| Clamped processivity | Ratio $k_{\text{pol}} / k_{\text{off}}$ | $\langle N_{\text{run}} \rangle = k_{\text{pol}} / k_{\text{off}}$ | Jumps from $\sim 10^1\text{ nt}$ (free) to $> 10^4\text{ nt}$ (PCNA/$\beta$-clamp) |
| Exonuclease proofreading | Branching $k_{\text{ext,mm}} / k_{\text{exo,mm}}$ | $f_{\text{err}} = f_{\text{pol}} \frac{k_{\text{ext,mm}}}{k_{\text{ext,mm}} + k_{\text{exo,mm}}}$ | $\sim 10^2$-fold error drop; weakened by high/imbalanced $[\text{dNTP}]$ |
| Telomerase-negative attrition | Constant end loss $\Delta L_{\text{end}}$ | $L_n = L_0 - n\,\Delta L_{\text{end}}$ | Linear decline to uncapping limit $L_{\text{crit}}$ in $n_{\text{crit}}$ divisions |
| Shelterin feedback homeostasis | Feedback slope $0 < \kappa < 1$ | $L_n = L^* + (L_0 - L^*)(1-\kappa)^n$ | Geometric convergence to $L^* = (G_0 - \Delta L_{\text{end}})/\kappa$ |

## 6. Model Breakdown & Experimental Confounders

Uniform fork velocity, independent fidelity filters, and deterministic telomere recurrences fail under four confounders:

1. **Fork stalling and translesion switching:** R-loops, G-quadruplexes, and replication–transcription collisions stall replicative polymerases and recruit error-prone TLS polymerases, breaking constant $v_{\text{fork}}$ and uniform $f_{\text{pol}}$.
2. **Stochastic origin firing dispersion:** Probabilistic firing across early-euchromatin and late-heterochromatin timing domains makes extreme inter-origin gaps—not mean spacing—limit actual S-phase completion.
3. **Stochastic single-telomere truncation:** Oxidative breaks inside G-rich repeats induce abrupt kilobase deletions; cellular checkpoint arrest responds to the **shortest individual telomere** rather than population mean length.
4. **Strict non-operational scope boundaries:** All origin densities, proofreading constants, and telomere parameters are original synthetic teaching inputs; clinical senescence diagnostics, oncology prognostics, and therapeutic telomerase-modulation claims are strictly excluded.
