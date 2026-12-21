# Doubling-Time Kinetics, Split-Ratio Seeding Balances, and Cumulative PDL Ledgers

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative instructional reading using synthetic pedagogical models; provides no wet-lab culture recipe, line-specific passaging SOP, GMP cell-bank expansion protocol, or clinical cell-manufacturing authorization.

## 1. Conceptual Overview: Biomass Balances Across Serial Subculture

Proliferating mammalian and human pluripotent stem-cell (hPSC) cultures expand continuously through cycles of seeding, attachment recovery, exponential division, and subculture harvest. Treating subculture maintenance as fixed calendar intervals ("split every three days at $1:6$") obscures biological drift because small shifts in post-passage attachment survival, lag duration, or intrinsic cell-cycle period compound exponentially across passages.

This reading develops first-principles derivations for (1) lag-corrected exponential growth kinetics and apparent doubling-time bias, (2) plating-efficiency confounding between initial attachment loss and true kinetic lag, (3) cumulative Population Doubling Level (PDL) versus operational passage number, (4) split-ratio mass conservation and passage-interval timing, and (5) logistic deceleration near confluence alongside clonal-selection takeover dynamics.

## 2. First-Principles Derivation: Lag-Corrected Exponential Kinetics and Plating Confounding

### 2.1 Piecewise Lag-Exponential Integration

Suppose a uniform population of viable dividing cells has constant per-cell division rate $\mu_{\text{div}}$ and constant per-cell death rate $k_{\text{death}}$, yielding net specific growth rate $\mu = \mu_{\text{div}} - k_{\text{death}}$. Following enzymatic or mechanical subculture at $t = 0$, cells undergo an attachment and metabolic-recovery lag interval of duration $t_{\text{lag}}$ during which net division pauses ($dN/dt = 0$ on $0 \le t < t_{\text{lag}}$), followed by balanced exponential growth for $t \ge t_{\text{lag}}$:

$$\frac{dN}{dt} = \mu \, N(t) \implies \int_{N_0}^{N(t)} \frac{dN'}{N'} = \int_{t_{\text{lag}}}^{t} \mu \, dt' \implies N(t) = N_0 \, e^{\mu (t - t_{\text{lag}})} \quad (t \ge t_{\text{lag}}).$$

Define the **doubling time** $t_d$ as the time required for $N$ to increase by a factor of $2$ during exponential growth: $e^{\mu t_d} = 2 \implies t_d = \ln(2) / \mu$. Rewriting the exponential law in base $2$ makes net doublings explicit:

$$N(t) = N_0 \, 2^{(t - t_{\text{lag}})/t_d}, \qquad \Delta\text{PDL} = \log_2\!\left(\frac{N_f}{N_0}\right) = \frac{\ln(N_f / N_0)}{\ln 2}.$$

Solving directly for $\mu$ and $t_d$ from harvest count $N_f$ at elapsed time $t > t_{\text{lag}}$ yields

$$\mu = \frac{\ln(N_f / N_0)}{t - t_{\text{lag}}}, \qquad t_d = \frac{t - t_{\text{lag}}}{\log_2(N_f / N_0)}.$$

If an analyst ignores a non-zero lag phase and reports the naïve apparent doubling time $t_{d,\text{app}} = t / \Delta\text{PDL}$, the exact upward bias is

$$t_{d,\text{app}} - t_d = \frac{t_{\text{lag}}}{\Delta\text{PDL}}.$$

Because the bias scales inversely with $\Delta\text{PDL}$, short passages with low expansion folds suffer far larger apparent doubling-time distortion than longer expansions.

### 2.2 Attachment Efficiency Confounding

Suppose only a fraction $\eta_{\text{attach}} \in (0, 1]$ of seeded viable cells $N_0$ actually attach and survive to enter the exponential phase, so effective starting biomass is $N_{0,\text{eff}} = \eta_{\text{attach}} N_0$. Substituting $N_{0,\text{eff}}$ into the exponential balance gives

$$N_f = (\eta_{\text{attach}} N_0)\, 2^{(t - t_{\text{lag}})/t_d} = N_0 \, 2^{(t - t_{\text{lag}} + t_d \log_2 \eta_{\text{attach}})/t_d}.$$

Taking $\log_2(N_f / N_0)$ reveals two coupled consequences:
1. **True versus apparent net doublings:** $\Delta\text{PDL}_{\text{true}} = \log_2\!\left(\frac{N_f}{\eta_{\text{attach}} N_0}\right) = \log_2\!\left(\frac{N_f}{N_0}\right) - \log_2(\eta_{\text{attach}})$. Because $\eta_{\text{attach}} < 1$ implies $\log_2(\eta_{\text{attach}}) < 0$, unattached losses force surviving cells to undergo **more** actual divisions than the raw $N_f / N_0$ ratio suggests.
2. **Effective lag degeneracy:** Defining $t_{\text{lag,eff}} = t_{\text{lag}} - t_d \log_2(\eta_{\text{attach}})$, an endpoint harvest $N_f$ at a single time $t$ obeys $N_f = N_0 \, 2^{(t - t_{\text{lag,eff}})/t_d}$. Thus a $50\%$ attachment loss ($\eta_{\text{attach}} = 0.50$, $-\log_2(0.50) = +1.0$) mimics an entire extra doubling time $t_d$ of lag phase unless attachment is measured independently after seeding.

## 3. First-Principles Derivation: Cumulative PDL, Split-Ratio Balances, and Passage Timing

### 3.1 Why Cumulative PDL Diverges from Passage Number

Passage number $P$ counts discrete subculture events ($P_{k+1} = P_k + 1$) regardless of harvest expansion, whereas cumulative **Population Doubling Level** ($\text{PDL}$) sums true multiplicative biomass growth across passages:

$$\text{PDL}_k = \text{PDL}_0 + \sum_{j=1}^{k} \log_2\!\left(\frac{N_{f,j}}{N_{0,j}}\right).$$

When harvested cells $N_f$ are suspended homogeneously in volume $V_{\text{susp}}$ at concentration $C_{\text{harvest}} = N_f / V_{\text{susp}}$ and aliquot $V_{\text{seed}}$ is transferred into a matching vessel of identical growth area, conservation of cell number defines the volumetric **split ratio** $S$:

$$S = \frac{V_{\text{susp}}}{V_{\text{seed}}} = \frac{N_f}{N_{0,\text{next}}}.$$

In steady-state serial passaging where every passage returns to the same target harvest biomass $N_f$ before splitting $1:S$, each cycle contributes $\Delta\text{PDL} = \log_2(S)$ doublings and requires an exact passage interval

$$t_{\text{pass}} = t_{\text{lag}} + t_d \log_2(S).$$

Thus ten passages split at $1:4$ accumulate $10 \log_2(4) = 20.0\text{ PDL}$, whereas ten passages split at $1:16$ accumulate $10 \log_2(16) = 40.0\text{ PDL}$—twice as many mitotic divisions and DNA replication rounds at the exact same nominal passage number $P = 10$.

### 3.2 Surface-Area Seeding Volume Planning

Rather than relying on arbitrary split fractions across differing plate formats, quantitative seeding targets a specified viable surface density $\rho_{\text{seed}}$ ($\text{cells/cm}^2$) across $m$ destination wells of area $A_{\text{well}}$ each. Conservation of viable cells ($C_{\text{harvest}} V_{\text{seed,tot}} = \rho_{\text{seed}} A_{\text{well}} m$) yields

$$V_{\text{seed,tot}} = \frac{\rho_{\text{seed}} \, A_{\text{well}} \, m}{C_{\text{harvest}}}.$$

### 3.3 Logistic Deceleration Near Confluence

Once cell density approaches vessel surface carrying capacity $K$ (confluence) or nutrient exhaustion, per-capita proliferation declines linearly with occupancy under the Verhulst logistic model:

$$\frac{dN}{dt} = \mu \, N \left(1 - \frac{N}{K}\right).$$

Separating variables via partial fractions, $\left(\frac{1}{N} + \frac{1}{K - N}\right) dN = \mu \, dt$, and integrating from $N(0) = N_0$ produces

$$N(t) = \frac{K}{1 + \left(\frac{K}{N_0} - 1\right) e^{-\mu t}}.$$

As $N$ climbs past $0.5 K$, instantaneous effective doubling time lengthens continuously toward infinity; harvesting an over-confluent dish therefore severely overestimates intrinsic $t_d$ even when the cells divided rapidly during the first two days.

## 4. Quantitative Scaling and Regime Comparison

The table below compares steady-state serial passaging regimes for a synthetic hPSC line with intrinsic $t_d = 22.0\text{ h}$ and post-passage lag $t_{\text{lag}} = 12.0\text{ h}$ returning to a constant harvest density each cycle.

| Split ratio $1:S$ | $\Delta\text{PDL}$ per passage | Exact interval $t_{\text{pass}}$ ($\text{h}$) | Naïve apparent $t_{d,\text{app}}$ ($\text{h}$) | Lag bias $t_{d,\text{app}} - t_d$ ($\text{h}$) | Cumulative $\text{PDL}$ after $10$ passages |
| --- | --- | --- | --- | --- | --- |
| $1:2$ | $1.00$ | $34.0$ | $34.00$ | $+12.00$ | $10.0$ |
| $1:4$ | $2.00$ | $56.0$ | $28.00$ | $+6.00$ | $20.0$ |
| $1:8$ | $3.00$ | $78.0$ | $26.00$ | $+4.00$ | $30.0$ |
| $1:16$ | $4.00$ | $100.0$ | $25.00$ | $+3.00$ | $40.0$ |
| $1:32$ | $5.00$ | $122.0$ | $24.40$ | $+2.40$ | $50.0$ |

Notice the dramatic operational contrast: frequent $1:2$ splits inflate naïve doubling time by $+54.5\%$ due to repeated lag overhead, whereas wide $1:32$ splits push passage intervals beyond $5$ days and risk sparse-seeding survival loss or mid-passage nutrient depletion.

## 5. Worked Example: Lag-Corrected Kinetics, Plating Correction, and Well Seeding

1. **Baseline lag-corrected kinetics:** A synthetic culture seeded at $N_0 = 2.00 \times 10^5$ viable cells reaches $N_f = 1.60 \times 10^6$ cells at $t = 78.0\text{ h}$ following $t_{\text{lag}} = 12.0\text{ h}$. Net expansion is $\Delta\text{PDL} = \log_2(1.60 \times 10^6 / 2.00 \times 10^5) = \log_2(8) = 3.00$, giving $t_d = (78.0 - 12.0) / 3.00 = 22.0\text{ h}$ and $\mu = \ln(2) / 22.0 = 0.03151\text{ h}^{-1}$. Omitting the lag term would erroneously yield $78.0 / 3.00 = 26.0\text{ h}$.
2. **Plating-efficiency correction:** Suppose a separate synthetic culture is seeded with $N_0 = 2.00 \times 10^5$ viable cells, achieves attachment efficiency $\eta_{\text{attach}} = 0.75$ ($N_{0,\text{eff}} = 1.50 \times 10^5$), experiences $t_{\text{lag}} = 8.0\text{ h}$, and harvests $N_f = 2.40 \times 10^6$ cells at $t = 80.0\text{ h}$. True net expansion is $\Delta\text{PDL}_{\text{true}} = \log_2(2.40 \times 10^6 / 1.50 \times 10^5) = \log_2(16) = 4.00$, giving $t_d = (80.0 - 8.0) / 4.00 = 18.0\text{ h}$ (compared with $20.08\text{ h}$ if $\eta_{\text{attach}}$ were ignored).
3. **Multi-well seeding balance:** To seed $m = 6$ wells ($A_{\text{well}} = 9.60\text{ cm}^2$) at $\rho_{\text{seed}} = 2.50 \times 10^4\text{ cells/cm}^2$ from $C_{\text{harvest}} = 1.20 \times 10^6\text{ cells/mL}$, total cells required equal $1.44 \times 10^6$, yielding $V_{\text{seed,tot}} = 1.44 \times 10^6 / 1.20 \times 10^6 = 1.20\text{ mL}$ ($0.200\text{ mL/well}$).

## 6. Model Breakdown and Experimental Confounders

Single-compartment exponential and logistic equations omit several real-culture failure modes that distort apparent growth trajectories:
- **Clonal takeover by culture-adapted variants:** If a small subclone (initial fraction $f_0$) acquires a faster net growth rate $\mu_2 > \mu_1$ (for example, via a recurrent survival-advantage copy-number gain), its odds ratio grows exponentially as $\frac{f(t)}{1 - f(t)} = \frac{f_0}{1 - f_0} e^{(\mu_2 - \mu_1) t}$. Bulk population $t_d$ appears to accelerate smoothly across passages while genetic homogeneity silently collapses.
- **Dissociation-induced anoikis:** Single-cell enzymatic dissociation of hPSCs causes substantial acute apoptosis unless survival signaling is protected, driving $\eta_{\text{attach}}$ well below $1$ and confounding lag estimates unless attached counts are verified directly.
- **Metabolic inhibition before spatial confluence:** High-density colonies can exhaust glucose or accumulate inhibitory lactate and ammonium before reaching visual $100\%$ surface coverage, bending growth curves downward well below geometric carrying capacity $K$.
- **Unmixed aliquoting and dead-cell carryover:** Rapid settling in harvest tubes biases actual split ratio $S$ across sequential wells, while counting total rather than dye-excluding viable cells corrupts both $N_0$ and $N_f$.
- **Scope boundary:** All growth rates, seeding densities, and split schedules are synthetic conceptual models. Nothing in this reading constitutes a wet-lab passaging recipe, bench SOP, GMP cell-expansion batch record, or clinical manufacturing protocol.
