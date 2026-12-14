# Transcription Biophysics: RNAP Initiation, Boltzmann TF Occupancy, and Elongation Pauses

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Promoter Architecture, Closed-to-Open Isomerization, and Clearance

Transcription initiation by RNA polymerase (RNAP) proceeds through sequential physical steps rather than a single elementary collision:
1. **Promoter recognition and closed complex ($\text{RP}_c$):** Bacterial $\sigma^{70}$-RNAP recognizes $-35$ and $-10$ consensus hexamers (or eukaryotic TBP/TFIIB/RNAP II assembles on TATA/Inr motifs).
2. **Strand melting and open complex ($\text{RP}_o$):** RNAP unwinds $\sim 12\text{–}14\text{ bp}$ around the transcription start site ($+1$), storing negative twist inside the transcription bubble.
3. **Abortive initiation vs. promoter clearance:** Early RNA transcripts ($2\text{–}10\text{ nt}$) undergo abortive cycling until steric clash with the $\sigma$ finger or TFIIB triggers promoter escape into a stable **elongation complex (EC)**.

If closed-complex binding has equilibrium dissociation $K_B^{-1}$ and irreversible open-complex isomerization occurs at rate $k_2$, steady-state promoter flux in the rapid-equilibrium limit obeys Michaelis–Menten-like initiation kinetics:

$$r_{\text{init}} = \frac{k_2 [P_{\text{free}}]}{K_B^{-1} + [P_{\text{free}}]} = \frac{k_2 P_{\text{RNAP}} e^{-\Delta\varepsilon_{\text{pd}}/(k_B T)} / N_{\text{NS}}}{1 + P_{\text{RNAP}} e^{-\Delta\varepsilon_{\text{pd}}/(k_B T)} / N_{\text{NS}}},$$

where $P_{\text{RNAP}}$ is the number of free RNAP holoenzymes competing across $N_{\text{NS}}$ nonspecific genomic DNA sites ($\approx 4.6 \times 10^6\text{ bp}$ in a bacterial genome model) and $\Delta\varepsilon_{\text{pd}} < 0$ is the specific-minus-nonspecific binding free energy.

## 2. Statistical-Mechanical Boltzmann Models of Transcription Factor Occupancy

Statistical mechanics links transcription-factor copy number directly to **promoter occupancy** $p_{\text{bound}}$ and **fold-change** in gene expression by enumerating microstates on a reservoir of $N_{\text{NS}}$ nonspecific sites.

### Case A: Simple Repression (Mutually Exclusive Repressor and RNAP)
Suppose $R$ repressor copies bind an operator overlapping the promoter with specific-minus-nonspecific energy $\Delta\varepsilon_{\text{rd}} < 0$, sterically preventing RNAP from binding. The grand-canonical / canonical partition sum over the three promoter states (empty, RNAP-bound, repressor-bound) is:

$$Z = 1 + \frac{P}{N_{\text{NS}}} e^{-\Delta\varepsilon_{\text{pd}}/(k_B T)} + \frac{R}{N_{\text{NS}}} e^{-\Delta\varepsilon_{\text{rd}}/(k_B T)}.$$

In the **weak-promoter limit** ($\frac{P}{N_{\text{NS}}} e^{-\Delta\varepsilon_{\text{pd}}/(k_B T)} \ll 1$), the probability of RNAP occupancy is $p_{\text{bound}}(R) \approx \frac{(P/N_{\text{NS}}) e^{-\Delta\varepsilon_{\text{pd}}/(k_B T)}}{1 + (R/N_{\text{NS}}) e^{-\Delta\varepsilon_{\text{rd}}/(k_B T)}}$. Dividing by the unregulated occupancy ($R = 0$) gives the famous **repression fold-change**:

$$\text{FC}_{\text{rep}}(R) = \frac{p_{\text{bound}}(R)}{p_{\text{bound}}(0)} = \frac{1}{1 + \frac{R}{N_{\text{NS}}} \exp\!\left(-\frac{\Delta\varepsilon_{\text{rd}}}{k_B T}\right)}.$$

Notice that $P$ cancels cleanly in the weak-promoter limit!

### Case B: Simple Activation (Recruiting Co-Binding)
Now suppose $A$ activator copies bind adjacent to the promoter with energy $\Delta\varepsilon_{\text{ad}} < 0$ and make a favorable protein–protein contact $\omega_{\text{ap}} < 0$ (in $k_B T$ units; cooperativity factor $f = e^{-\omega_{\text{ap}}/(k_B T)} > 1$) with RNAP:

$$Z = 1 + \frac{P}{N_{\text{NS}}} e^{-\Delta\varepsilon_{\text{pd}}/(k_B T)} + \frac{A}{N_{\text{NS}}} e^{-\Delta\varepsilon_{\text{ad}}/(k_B T)} + \frac{P}{N_{\text{NS}}}\frac{A}{N_{\text{NS}}} e^{-(\Delta\varepsilon_{\text{pd}} + \Delta\varepsilon_{\text{ad}} + \omega_{\text{ap}})/(k_B T)}.$$

In the weak-promoter limit, the **activation fold-change** is:

$$\text{FC}_{\text{act}}(A) = \frac{1 + \frac{A}{N_{\text{NS}}} e^{-\Delta\varepsilon_{\text{ad}}/(k_B T)} f}{1 + \frac{A}{N_{\text{NS}}} e^{-\Delta\varepsilon_{\text{ad}}/(k_B T)}}.$$

Even as $A \to \infty$, activation saturates at $\text{FC}_{\text{act}} \to f = e^{-\omega_{\text{ap}}/(k_B T)}$ (provided the weak-promoter approximation remains valid; for strong promoters, RNAP saturation compresses dynamic range).

## 3. Elongation Pauses, Backtracking, and Transcriptional Traffic

During elongation, RNAP advances at $v_{\text{el}} \approx 20\text{–}80\text{ nt/s}$ in a Brownian ratchet biased by NTP binding and pyrophosphate release. Sequence motifs or misincorporation trigger **elemental pauses** (state $E_1$, entry rate $k_p$, exit rate $k_{-p}$) that can branch into deeper **backtracked pauses** where the $3'$ RNA end extrudes through the secondary channel until GreA/GreB or TFIIS stimulates cleavage.

For a gene of length $L_{\text{gene}}$ with $n_p$ pause sites each having mean dwell $\tau_p = 1 / k_{-p}$ visited with probability $p_{\text{pause}}$, the effective average elongation time is:

$$\langle T_{\text{el}} \rangle = \frac{L_{\text{gene}}}{v_0} + n_p \, p_{\text{pause}} \, \tau_p, \qquad v_{\text{eff}} = \frac{L_{\text{gene}}}{\langle T_{\text{el}} \rangle}.$$

Furthermore, because promoter clearance requires RNAP to vacate its footprint $l_{\text{RNAP}} \approx 35\text{ bp}$, trailing polymerases cannot initiate faster than $k_{\text{max}} = v_{\text{eff}} / l_{\text{RNAP}}$ without steric queuing.

## 4. Worked Example: Boltzmann Repression, Activation Saturation, and Pause-Adjusted Elongation

Consider a synthetic weak promoter `SynthProm-5A` on a chromosome of $N_{\text{NS}} = 4.6 \times 10^6\text{ bp}$.

1. **Simple repression:** A repressor at copy number $R = 400$ has specific binding advantage $-\Delta\varepsilon_{\text{rd}}/(k_B T) = 13.5$. Then:
   $$\frac{R}{N_{\text{NS}}} e^{13.5} = \frac{400}{4.6 \times 10^6} \times 7.294 \times 10^5 = 63.43, \qquad \text{FC}_{\text{rep}} = \frac{1}{1 + 63.43} = 0.01552\ (64.4\times\text{ repression}).$$
2. **Simple activation:** Suppose an activator ($A = 300$, $-\Delta\varepsilon_{\text{ad}}/(k_B T) = 12.0$) recruits RNAP with contact energy $\omega_{\text{ap}} = -3.00\,k_B T$ ($f = e^{3.00} = 20.09$). Its dimensionless occupancy weight is $x = (300 / 4.6 \times 10^6) e^{12.0} = 10.61$, so:
   $$\text{FC}_{\text{act}} = \frac{1 + 10.61(20.09)}{1 + 10.61} = \frac{214.18}{11.61} = 18.44.$$
3. **Pause-delayed elongation:** Along a $L_{\text{gene}} = 1800\text{ nt}$ transcript with intrinsic speed $v_0 = 60\text{ nt/s}$ ($30.0\text{ s}$ baseline) and $n_p = 4$ pause sites each entered with $p_{\text{pause}} = 0.50$ and mean dwell $\tau_p = 7.5\text{ s}$, total pause overhead is $4 \times 0.50 \times 7.5 = 15.0\text{ s}$, yielding $\langle T_{\text{el}} \rangle = 45.0\text{ s}$ and $v_{\text{eff}} = 1800 / 45.0 = 40.0\text{ nt/s}$.

## 5. Model Assumptions and Non-Operational Boundaries

Statistical-mechanical promoter models assume thermodynamic quasi-equilibrium between RNAP/TF binding and slow irreversible isomerization, fixed non-overlapping $N_{\text{NS}}$ reservoir, and no DNA-looping strain unless explicitly included as an additional Boltzmann term. All copy numbers and energies are synthetic instructional parameters with no clinical or genetic-engineering protocol claims.
