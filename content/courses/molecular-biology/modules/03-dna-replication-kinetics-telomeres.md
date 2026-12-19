# DNA Replication Kinetics, Processivity, Okazaki Timing, and Telomere Scaling

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Replication Origins, Licensing, and Fork Architecture

Semiconservative DNA replication must copy an entire genome **exactly once per cell cycle**. To prevent re-replication, eukaryotes temporally separate **origin licensing** (loading inactive $\text{MCM2–7}$ double-hexamer helicases onto origins during G1 when CDK activity is low) from **origin firing** (CDK/DDK phosphorylation activating Cdc45–MCM–GINS helicases in S phase while blocking new MCM loading).

Because all known DNA polymerases catalyze $5' \to 3'$ phosphodiester synthesis using $3'\text{-OH}$ primers and dNTP substrates, antiparallel strands force asymmetry at every replication fork:
- The **leading strand** extends continuously in the direction of helicase unwinding.
- The **lagging strand** extends discontinuously away from the fork in **Okazaki fragments** ($\sim 1000\text{–}2000\text{ nt}$ in bacteria; $\sim 100\text{–}200\text{ nt}$ in eukaryotes), each initiated by an RNA primer from primase/Pol $\alpha$ and matured by Pol $\delta$, RNase H / FEN1 flap cleavage, and DNA ligase.

## 2. Polymerase Processivity, Error Budget, and Fork Completion Time

A polymerase's **processivity** measures how many nucleotides it incorporates per template-binding encounter. If nucleotide addition occurs at rate $k_{\text{pol}}$ and enzyme dissociation occurs at rate $k_{\text{off}}$, the single-step continuation probability is $p = k_{\text{pol}} / (k_{\text{pol}} + k_{\text{off}})$, giving a geometric distribution with **mean processive run length**:

$$\langle N_{\text{run}} \rangle = \frac{k_{\text{pol}}}{k_{\text{off}}} = \frac{1}{1 - p}.$$

Clamping proteins ($\beta$-clamp in bacteria, PCNA in eukaryotes) dramatically suppress $k_{\text{off}}$, raising $\langle N_{\text{run}} \rangle$ from $\sim 10^1\text{ nt}$ to $> 10^4\text{ nt}$.

At the genome scale, suppose $M$ bidirectional origins fire synchronously across a genome of length $G$ bp, with each fork advancing at speed $v_{\text{fork}}\ (\text{bp/min})$. Since each origin launches two diverging forks, $2M$ active forks duplicate the genome in minimum S-phase time:

$$T_{\text{rep, min}} = \frac{G}{2 M v_{\text{fork}}}.$$

However, because origin firing is stochastic and inter-origin spacing varies, the **longest replicon** $L_{\max}$ sets the deterministic completion bound $L_{\max} / (2 v_{\text{fork}})$, motivating dormant backup origins to prevent random-gap failure.

Fidelity operates multiplicatively across three sequential filters: base selection during insertion (error $\epsilon_{\text{ins}} \sim 10^{-5}$), $3' \to 5'$ exonuclease proofreading (error $\epsilon_{\text{proof}} \sim 10^{-2}$), and post-replicative mismatch repair (MMR, error $\epsilon_{\text{MMR}} \sim 10^{-3}$), yielding net per-base error rate:

$$\epsilon_{\text{net}} = \epsilon_{\text{ins}} \cdot \epsilon_{\text{proof}} \cdot \epsilon_{\text{MMR}} \sim 10^{-10}\text{ errors/bp}.$$

## 3. Okazaki Fragment Timing and Trombone-Loop Coordination

For the lagging strand to keep pace with a fork moving at $v_{\text{fork}}$, a new Okazaki fragment of length $L_{\text{Ok}}$ must be initiated every cycle period:

$$\tau_{\text{Ok}} = \frac{L_{\text{Ok}}}{v_{\text{fork}}}.$$

Within that period $\tau_{\text{Ok}}$, primase synthesis, clamp loading, and lagging-strand polymerization must complete. If lagging-strand polymerase speed $v_{\text{lag}}$ exceeds $v_{\text{fork}}$, the lagging polymerase finishes an Okazaki fragment in $L_{\text{Ok}} / v_{\text{lag}} < \tau_{\text{Ok}}$ and releases to join the next primer without stalling the helicase. Conversely, if primer synthesis delays initiation by $\tau_{\text{prime}}$, the fork advances by $v_{\text{fork}} \tau_{\text{prime}}$ during priming, lengthening the DNA loop or spacing between fragments.

## 4. The End-Replication Problem and Telomere Length Dynamics

On linear chromosomes, removal of the terminal RNA primer at the extreme $5'$ end of each newly synthesized lagging strand leaves a $3'$ single-stranded overhang that cannot be filled by conventional $5' \to 3'$ DNA polymerases. Without telomerase, telomere length $L_n$ shortens with each cell division $n$:

$$L_n = L_0 - n\,\Delta L_{\text{end}},$$

where $\Delta L_{\text{end}}$ (typically $50\text{–}150\text{ bp/division}$ in synthetic eukaryotic models, set by overhang processing and primer footprint) leads to a division-count limit $n_{\text{crit}} = (L_0 - L_{\text{crit}}) / \Delta L_{\text{end}}$ when $L_n$ hits a critical shelterin-uncapping threshold $L_{\text{crit}}$.

When telomerase is active, reverse-transcriptase repeat addition competes with end-replication loss. In **protein-counting negative-feedback models**, telomere-bound shelterin proteins inhibit telomerase access proportionally to current length $L_n$, yielding a linear steady-state balance:

$$\Delta L(L_n) = \text{gain}(L_n) - \Delta L_{\text{end}} = a_{\text{tel}} e^{-L_n / L_{\text{scale}}} - \Delta L_{\text{end}} \quad \text{or} \quad \max(0, G_0 - \kappa L_n) - \Delta L_{\text{end}},$$

which stabilizes telomeres around a homeostatic set point $L^*$ where extension equals per-cycle loss.

## 5. Worked Example: Fork Timing, Error Budget, and Telomere Attrition

Consider a synthetic linear chromosome model `SynthChrom-3A` of length $G = 1.20 \times 10^8\text{ bp}$ replicated by $M = 2000$ evenly spaced bidirectional origins at fork speed $v_{\text{fork}} = 1500\text{ bp/min}$, with Okazaki fragment length $L_{\text{Ok}} = 180\text{ nt}$.

1. **Minimum S-phase duration:**
   $$T_{\text{rep, min}} = \frac{1.20 \times 10^8}{2(2000)(1500)} = \frac{1.20 \times 10^8}{6.00 \times 10^6} = 20.0\text{ min}.$$
2. **Okazaki cycle period:**
   $$\tau_{\text{Ok}} = \frac{180\text{ nt}}{1500\text{ bp/min}} = 0.120\text{ min} = 7.20\text{ s}.$$
   If lagging-strand synthesis runs at $v_{\text{lag}} = 2400\text{ bp/min}$, extension time is $180 / 2400 = 4.50\text{ s}$, leaving $2.70\text{ s}$ for priming and clamp loading per cycle.
3. **Genome error count per replication:** With $\epsilon_{\text{ins}} = 2.0 \times 10^{-5}$, $\epsilon_{\text{proof}} = 1.0 \times 10^{-2}$, and $\epsilon_{\text{MMR}} = 2.0 \times 10^{-3}$, the net per-base error rate is $\epsilon_{\text{net}} = 4.0 \times 10^{-10}\text{ errors/bp}$. Across $G = 1.20 \times 10^8\text{ bp}$, expected mutations per division are $1.20 \times 10^8 \times 4.0 \times 10^{-10} = 0.048\text{ errors/division}$.
4. **Telomere shortening:** Starting from $L_0 = 9000\text{ bp}$ with $\Delta L_{\text{end}} = 75\text{ bp/division}$ and uncapping threshold $L_{\text{crit}} = 3000\text{ bp}$, divisions until threshold are $(9000 - 3000) / 75 = 80\text{ divisions}$.

## 6. Model Assumptions and Non-Operational Boundaries

Constant-velocity replicon calculations neglect replication-fork stalling at R-loops, fragile sites, and heterochromatin late-firing zones, as well as stochastic origin firing dispersion. Telomere attrition equations treat $\Delta L_{\text{end}}$ as deterministic rather than stochastic across chromosomes. All parameters are synthetic educational inputs; no clinical senescence diagnostics, oncology prognostics, or therapeutic telomerase-modulation claims are made.
