# Transcription Biophysics: RNAP Initiation, Boltzmann TF Occupancy, and Elongation Pauses

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Promoter Architecture, Closed-to-Open Isomerization, and Clearance

Transcription initiation by RNA polymerase (RNAP) proceeds through distinct biophysical intermediates rather than a single elementary collision:
1. **Closed complex ($\text{RP}_c$):** Bacterial $\sigma^{70}$-RNAP recognizes $-35$ and $-10$ consensus hexamers (or eukaryotic TBP/TFIIB/RNAP II assembles on TATA/Inr motifs).
2. **Open complex ($\text{RP}_o$):** RNAP melts $\sim 12\text{–}14\text{ bp}$ around $+1$, storing negative twist in the transcription bubble.
3. **Abortive cycling vs. promoter escape:** Short nascent RNAs ($2\text{–}10\text{ nt}$) undergo abortive release until steric clearance of the $\sigma$ finger/TFIIB transitions RNAP into a processive **elongation complex (EC)**.

In the rapid-equilibrium binding limit with closed-complex association $K_B$ and forward isomerization $k_2$, steady initiation flux obeys:

$$r_{\text{init}} = \frac{k_2 [P_{\text{free}}]}{K_B^{-1} + [P_{\text{free}}]} = \frac{k_2 (P/N_{\text{NS}}) e^{-\Delta\varepsilon_{\text{pd}}/(k_B T)}}{1 + (P/N_{\text{NS}}) e^{-\Delta\varepsilon_{\text{pd}}/(k_B T)}},$$

where $P$ free polymerases distribute across $N_{\text{NS}}$ nonspecific genomic sites ($\approx 4.6 \times 10^6\text{ bp}$ in bacterial models) and $\Delta\varepsilon_{\text{pd}} < 0$ is specific-minus-nonspecific binding free energy.

## 2. First-Principles Derivation: Shea–Ackers Boltzmann Transcription and McClure Isomerization Kinetics

### A. Canonical Partition Function for Simple Repression and Activation
Consider $P$ RNAP holoenzymes and $R$ repressor copies distributed across $N_{\text{NS}} \gg P, R$ nonspecific genomic sites (binding energies $\varepsilon_p^{\text{NS}}, \varepsilon_r^{\text{NS}}$) plus a single target promoter/operator (specific energies $\varepsilon_p^{\text{S}}, \varepsilon_r^{\text{S}}$). Define the specific binding advantages $\Delta\varepsilon_{\text{pd}} = \varepsilon_p^{\text{S}} - \varepsilon_p^{\text{NS}} < 0$ and $\Delta\varepsilon_{\text{rd}} = \varepsilon_r^{\text{S}} - \varepsilon_r^{\text{NS}} < 0$.

Enumerating microstates where the promoter is empty, RNAP-bound (leaving $P - 1$ polymerases on $N_{\text{NS}}$ sites), or repressor-bound (leaving $R - 1$ repressors on $N_{\text{NS}}$ sites) yields the canonical partition sum using $\binom{N_{\text{NS}}}{P-1}/\binom{N_{\text{NS}}}{P} = \frac{P}{N_{\text{NS}} - P + 1}$:

$$Z_{\text{tot}} = \binom{N_{\text{NS}}}{P}\binom{N_{\text{NS}}}{R} e^{-\beta(P \varepsilon_p^{\text{NS}} + R \varepsilon_r^{\text{NS}})} \left[1 + \frac{P}{N_{\text{NS}} - P + 1} e^{-\beta\Delta\varepsilon_{\text{pd}}} + \frac{R}{N_{\text{NS}} - R + 1} e^{-\beta\Delta\varepsilon_{\text{rd}}}\right].$$

Because the genomic reservoir satisfies $N_{\text{NS}} \gg P, R$, pulling one molecule off nonspecific DNA changes reservoir entropy by $-k_B \ln(N_{\text{NS}}/P)$, setting an effective chemical potential $\mu_p = \varepsilon_p^{\text{NS}} + k_B T \ln(P/N_{\text{NS}})$. Factoring out the shared reservoir prefactor produces the dimensionless Shea–Ackers promoter partition function with weights $w_p = \frac{P}{N_{\text{NS}}} e^{-\beta\Delta\varepsilon_{\text{pd}}}$ and $w_r = \frac{R}{N_{\text{NS}}} e^{-\beta\Delta\varepsilon_{\text{rd}}} = \frac{[R]}{K_R}$ (where $K_R = c_{\text{NS}} e^{+\beta\Delta\varepsilon_{\text{rd}}}$ maps copy number onto molar dissociation constant):

$$Z_{\text{rep}} = 1 + w_p + w_r = 1 + \frac{P}{N_{\text{NS}}} e^{-\beta\Delta\varepsilon_{\text{pd}}} + \frac{[R]}{K_R}.$$

The exact RNAP promoter occupancy is $p_{\text{bound}}(R) = \frac{w_p}{1 + w_p + w_r}$, giving the exact repression fold-change:

$$\text{FC}_{\text{rep}}(R) = \frac{p_{\text{bound}}(R)}{p_{\text{bound}}(0)} = \frac{1 + w_p}{1 + w_p + w_r} \xrightarrow{w_p \ll 1} \frac{1}{1 + w_r} = \left(1 + \frac{[R]}{K_R}\right)^{-1} = \frac{1}{1 + \frac{R}{N_{\text{NS}}} e^{-\Delta\varepsilon_{\text{rd}}/(k_B T)}}.$$

In the **weak-promoter limit** ($w_p \ll 1$), RNAP copy number $P$ cancels identically, collapsing data across promoters of varying basal strength onto a single universal curve $\text{FC}_{\text{rep}} = (1 + [R]/K_R)^{-1}$. Conversely, on a strong promoter ($w_p \gtrsim 1$), RNAP directly competes against repressor occupancy, shifting the half-repression concentration upward from $K_R$ to $K_R(1 + w_p)$.

For **simple activation**, $A$ activators bind an adjacent site (weight $w_a = \frac{A}{N_{\text{NS}}} e^{-\beta\Delta\varepsilon_{\text{ad}}} = [A]/K_A$) and stabilize co-bound RNAP by contact energy $\omega_{\text{ap}} < 0$ (cooperativity factor $f = e^{-\beta\omega_{\text{ap}}} > 1$):

$$Z_{\text{act}} = 1 + w_p + w_a + w_p w_a f \implies \text{FC}_{\text{act}}(A) = \frac{p_{\text{bound}}(A)}{p_{\text{bound}}(0)} = \frac{(1 + w_p)(1 + w_a f)}{1 + w_a + w_p(1 + w_a f)} \xrightarrow{w_p \ll 1} \frac{1 + w_a f}{1 + w_a}.$$

Activation saturates at ceiling $\text{FC}_{\text{act}} \to f$ for weak promoters, or at $(1 + w_p)f / (1 + w_p f) < f$ when strong-promoter RNAP saturation compresses dynamic range.

### B. Open-Complex Isomerization Kinetics (McClure $\tau$-Plot Derivation)
Thermodynamic occupancy models assume closed-complex binding equilibrates rapidly before irreversible melting ($\text{R} + \text{P} \xrightleftharpoons[k_{-1}]{k_1} \text{RP}_c \xrightarrow{k_2} \text{RP}_o$). Let $U(t) = [\text{P}_{\text{free\_prom}}] + [\text{RP}_c]$ be the total fraction of promoters not yet open. Under rapid pre-equilibrium $K_B = k_1 / k_{-1} = [\text{RP}_c] / ([\text{P}_{\text{free}}][\text{P}_{\text{free\_prom}}])$, the fraction of unopened promoters currently in $\text{RP}_c$ is $\frac{K_B [P_{\text{free}}]}{1 + K_B [P_{\text{free}}]}$.

Because open-complex conversion drains $U(t)$ at rate $k_2 [\text{RP}_c]$:

$$\frac{dU}{dt} = -k_2 [\text{RP}_c] = -\left(\frac{k_2 K_B [P_{\text{free}}]}{1 + K_B [P_{\text{free}}]}\right) U \equiv -k_{\text{obs}}\,U.$$

Inverting the apparent first-order open-complex formation rate $k_{\text{obs}}$ yields the exact **McClure $\tau$-plot linear equation**:

$$\tau_{\text{obs}} = \frac{1}{k_{\text{obs}}} = \frac{1}{k_2} + \frac{1}{K_B k_2 [P_{\text{free}}]}.$$

Plotting $\tau_{\text{obs}}$ versus $1/[P_{\text{free}}]$ cleanly separates **recruiting activators** (which steepen slope $1/(K_B k_2)$ by raising $K_B$) from **isomerization activators** (which lower vertical intercept $1/k_2$ by accelerating strand melting $k_2$).

## 3. Elongation Pauses, Backtracking, and Transcriptional Traffic

Elongating RNAP advances at $v_0 \approx 20\text{–}80\text{ nt/s}$ along a Brownian ratchet biased by NTP binding and pyrophosphate release. Sequence motifs or misincorporation trigger elemental and backtracked pauses (rescued by GreA/GreB or TFIIS). Across a transcript of length $L_{\text{gene}}$ carrying $n_p$ pause sites entered with probability $p_{\text{pause}}$ and mean dwell $\tau_p$:

$$\langle T_{\text{el}} \rangle = \frac{L_{\text{gene}}}{v_0} + n_p \, p_{\text{pause}} \, \tau_p, \qquad v_{\text{eff}} = \frac{L_{\text{gene}}}{\langle T_{\text{el}} \rangle}.$$

Because each RNAP occupies footprint $l_{\text{RNAP}} \approx 35\text{ bp}$, trailing polymerases cannot clear the promoter faster than $k_{\text{max}} = v_{\text{eff}} / l_{\text{RNAP}}$ without steric queuing.

## 4. Worked Example: Boltzmann Regulation, Isomerization Kinetics, and Pauses

Consider synthetic weak promoter `SynthProm-5A` on a chromosome of $N_{\text{NS}} = 4.6 \times 10^6\text{ bp}$.

1. **Simple repression:** With $R = 400$ and $-\Delta\varepsilon_{\text{rd}}/(k_B T) = 13.5$:
   $$w_r = \frac{400}{4.6 \times 10^6} e^{13.5} = 63.43, \qquad \text{FC}_{\text{rep}} = \frac{1}{1 + 63.43} = 0.01552\ (64.4\times\text{ repression}).$$
2. **Simple activation:** With $A = 300$, $-\Delta\varepsilon_{\text{ad}}/(k_B T) = 12.0$, and $\omega_{\text{ap}} = -3.00\,k_B T$ ($f = e^{3.00} = 20.09$), $w_a = (300/4.6 \times 10^6)e^{12.0} = 10.61$, giving:
   $$\text{FC}_{\text{act}} = \frac{1 + 10.61(20.09)}{1 + 10.61} = 18.44.$$
3. **McClure $\tau$-plot separation:** Suppose $K_B = 2.00 \times 10^{-2}\text{ nM}^{-1}$ and $k_2 = 0.0500\text{ s}^{-1}$ ($1/k_2 = 20.0\text{ s}$). At $[P_{\text{free}}] = 50.0\text{ nM}$, $\tau_{\text{obs}} = 20.0 + \frac{1}{(0.0200)(0.0500)(50.0)} = 40.0\text{ s}$; quadrupling $[P_{\text{free}}]$ to $200.0\text{ nM}$ reduces $\tau_{\text{obs}}$ only to $25.0\text{ s}$ because open-complex isomerization ($20.0\text{ s}$) caps speed.
4. **Pause-delayed elongation:** Along $L_{\text{gene}} = 1800\text{ nt}$ ($v_0 = 60\text{ nt/s}$) with $n_p = 4$ pauses ($p_{\text{pause}} = 0.50$, $\tau_p = 7.5\text{ s}$), pause overhead is $15.0\text{ s}$, giving $\langle T_{\text{el}} \rangle = 45.0\text{ s}$ and $v_{\text{eff}} = 40.0\text{ nt/s}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Transcriptional Control Regime | Controlling Parameter / Criterion | Scaling Law | Regulatory & Kinetic Outcome |
| --- | --- | --- | --- |
| Weak-promoter simple repression | $w_p \ll 1$, $w_r = [R]/K_R$ | $\text{FC}_{\text{rep}} = (1 + [R]/K_R)^{-1}$ | RNAP copy number cancels; clean log-linear decay for $[R] \gg K_R$ |
| Strong-promoter competition | $w_p \gtrsim 1$ | $\text{FC}_{\text{rep}} = \frac{1 + w_p}{1 + w_p + w_r}$ | RNAP resists repression; shifts midpoint from $K_R$ to $K_R(1 + w_p)$ |
| Simple recruiting activation | Contact $f = e^{-\beta\omega_{\text{ap}}} > 1$ | $\text{FC}_{\text{act}} = \frac{1 + w_a f}{1 + w_a}$ | Saturates at $\text{FC}_{\max} = f$ when $w_p \ll 1$; compressed if $w_p f \gtrsim 1$ |
| Binding-limited initiation | $K_B [P_{\text{free}}] \ll 1$ | $\tau_{\text{obs}} \approx (K_B k_2 [P_{\text{free}}])^{-1}$ | Initiation scales linearly with RNAP availability and $K_B$ |
| Isomerization-limited initiation | $K_B [P_{\text{free}}] \gg 1$ | $\tau_{\text{obs}} \to 1 / k_2$ | Saturates at promoter melting ceiling independent of $[P_{\text{free}}]$ |
| Pause-dominated elongation | $n_p p_{\text{pause}} \tau_p \gg L_{\text{gene}}/v_0$ | $v_{\text{eff}} \approx L_{\text{gene}} / (n_p p_{\text{pause}} \tau_p)$ | Reduces effective velocity and lowers steric queuing ceiling $v_{\text{eff}}/l_{\text{RNAP}}$ |

## 6. Model Breakdown & Experimental Confounders

Equilibrium Shea–Ackers weights and two-step McClure kinetics break down under four confounders:

1. **Slow TF unbinding and non-equilibrium kinetic trapping:** When repressor residence time ($k_{\text{off}}^{-1}$) approaches or exceeds promoter clearance or mRNA lifetime, rapid quasi-equilibrium averaging fails and bursty switching replaces smooth Boltzmann fold-change.
2. **Competing high-copy plasmids and regulator titration:** Placing operators on multi-copy plasmids depletes free $R$, breaking the single-copy reservoir assumption $R_{\text{free}} \approx R$ and creating steep titration thresholds.
3. **Supercoiling torque feedback and RNAP traffic jams:** Twin-domain supercoiling generated by elongating RNAP alters upstream/downstream $k_2$ dynamically, while trailing polymerases can push stalled leading polymerases out of backtracked pauses.
4. **Strict non-operational scope boundaries:** All promoter weights, copy numbers, and kinetic constants are original synthetic educational models; clinical genetic engineering, expression-host optimization recipes, and wet-lab footprinting protocols are strictly excluded.
