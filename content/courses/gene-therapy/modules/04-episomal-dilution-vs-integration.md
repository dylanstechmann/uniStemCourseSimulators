# Episomal Dilution Kinetics vs. Integrative Persistence in Dividing Cells

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Episomal Dilution in Proliferating Cell Populations

Non-integrating gene-delivery platforms—including plasmid DNA, linear double-stranded amplicons, and recombinant AAV circular concatemers—persist extrachromosomally inside the nucleus without replicating synchronously with host S-phase chromosomes. When a synthetic cell population expands exponentially with specific division rate $\mu = \ln(2) / t_{\text{div}}$ (where $t_{\text{div}}$ is cell doubling time) and episomes also suffer intrinsic intracellular nuclease degradation or nuclear export loss at first-order rate $k_{\text{deg}}$, the mean episome copy number per cell $E(t)$ decays exponentially:

$$\frac{dE}{dt} = -(k_{\text{deg}} + \mu)\,E(t) \implies E(t) = E_0\,e^{-(k_{\text{deg}} + \mu)t}.$$

Consequently, the effective intracellular persistence half-life of an episomal genome is the harmonic combination of intrinsic stability and cell-division dilution:

$$t_{1/2,\text{eff}} = \frac{\ln(2)}{k_{\text{deg}} + \mu} = \frac{1}{\frac{1}{t_{1/2,\text{deg}}} + \frac{1}{t_{\text{div}}}}.$$

In quiescent or post-mitotic cells ($t_{\text{div}} \to \infty$, $\mu \to 0$), persistence is governed entirely by $k_{\text{deg}}$ and can extend across months or years in synthetic long-lived tissue models. In rapidly dividing cells ($t_{\text{div}} = 24\text{ h}$), mitotic dilution alone halves mean copy number every $24\text{ h}$ even when $k_{\text{deg}} = 0$: after $n = 10$ divisions ($240\text{ h}$), $E(t)/E_0 = 2^{-10} = 9.77 \times 10^{-4}$, a greater than $1000$-fold drop in template density per cell.

## 2. Integrative Persistence and Central-Dogma Expression Coupling

By contrast, integrated proviral or transposon cassettes replicate once per host S-phase alongside host chromosomal DNA, canceling the mitotic dilution term ($\mu_{\text{net}} = 0$ for neutral insertion) so that active template copies evolve solely under epigenetic promoter silencing rate $k_{\text{sil}}$:

$$E_{\text{int}}(t) = E_{\text{int},0}\,e^{-k_{\text{sil}} t}.$$

To link template dynamics $E(t)$ to observable transgene mRNA $M(t)$ and protein $P(t)$, consider the coupled linear central-dogma ODE cascade:

$$\frac{dM}{dt} = \alpha_m\,E(t) - \gamma_m\,M(t), \qquad \frac{dP}{dt} = k_p\,M(t) - \gamma_p\,P(t),$$

where $\alpha_m$ is transcription rate per active DNA copy, $\gamma_m$ is effective mRNA decay rate, $k_p$ is translation rate per transcript, and $\gamma_p = k_{\text{prot,deg}} + \mu$ is effective protein loss rate (explicitly including mitotic dilution $\mu$ in proliferating cells). When $E(t)$ decays much more slowly than mRNA and protein turnover ($\gamma_m, \gamma_p \gg k_{\text{eff}} = k_{\text{deg}} + \mu$), the quasi-steady-state (QSS) approximation tracks template loss instantaneously:

$$M_{\text{qss}}(t) = \frac{\alpha_m}{\gamma_m}\,E(t), \qquad P_{\text{qss}}(t) = \frac{\alpha_m\,k_p}{\gamma_m\,\gamma_p}\,E(t).$$

Under rapid episomal dilution where $k_{\text{eff}}$ approaches or exceeds $\gamma_p$, QSS fails transiently: protein concentration rises to a delayed peak and then decays at the slower of $k_{\text{eff}}$ and $\gamma_p$, generating a finite expression pulse whose total time-integrated protein exposure (area under the curve, $\text{AUC}_P$) still satisfies a remarkably clean conservation law.

## 3. First-Principles Derivation: Discrete Recurrence vs. Continuous Turnover, Exact Central-Dogma AUC, and Chromatin Extinction

### 3.1 Discrete Mitotic Partitioning Recurrence, Continuous Mass Balance, and Clonal Extinction

Track a cohort of cells initialized at $t = 0$ with $N_{\text{cell}}(0)$ cells and $E_0$ non-replicating episomes per cell. Across $n$ discrete synchronized cell divisions with zero intrinsic degradation, each mitosis splits the parent cell's episomes across two daughter cells, enforcing the exact mean recurrence:

$$E_n = \frac{1}{2} E_{n-1} \implies E_n = E_0\,2^{-n}.$$

Writing elapsed time $t = n\,t_{\text{div}}$ (so $n = t / t_{\text{div}}$) converts the discrete geometric halving directly into continuous exponential decay:

$$E(t) = E_0\,2^{-t/t_{\text{div}}} = E_0\,\exp\!\left(-\frac{\ln 2}{t_{\text{div}}}\,t\right) = E_0\,e^{-\mu t}, \qquad \mu = \frac{\ln 2}{t_{\text{div}}}.$$

To incorporate continuous nuclease degradation $k_{\text{deg}}$ rigorously in an asynchronous dividing culture, define total population episomes $N_{\text{ep}}(t) = N_{\text{cell}}(t)\,E(t)$. Total episomes decay only via intracellular degradation ($\frac{dN_{\text{ep}}}{dt} = -k_{\text{deg}} N_{\text{ep}}$), whereas cell count grows as $\frac{dN_{\text{cell}}}{dt} = \mu N_{\text{cell}}$. Applying the quotient rule to $E(t) = N_{\text{ep}}(t) / N_{\text{cell}}(t)$ proves the combined ODE from mass conservation:

$$\frac{dE}{dt} = \frac{1}{N_{\text{cell}}}\frac{dN_{\text{ep}}}{dt} - \frac{N_{\text{ep}}}{N_{\text{cell}}^2}\frac{dN_{\text{cell}}}{dt} = -k_{\text{deg}} E - \mu E = -(k_{\text{deg}} + \mu)\,E(t).$$

Beyond the population mean, discrete symmetric segregation treats each of the $E_0$ founding episomes independently: at every mitosis a given episome enters a chosen daughter lineage with probability $1/2$, so after $n$ divisions the single-lineage episome count $K_n$ follows $\text{Binomial}(E_0, 2^{-n})$. Its exact variance and complete **lineage extinction probability** (zero copies remaining) are:

$$\text{Var}(K_n \mid E_0) = E_0\,2^{-n}\left(1 - 2^{-n}\right), \qquad P_{\text{ext}}(n) = P(K_n = 0 \mid E_0) = \left(1 - 2^{-n}\right)^{E_0} \approx \exp\!\left(-E_0\,2^{-n}\right).$$

When mean episomal copy number drops below $1$ ($2^n > E_0$), most cells lose all episomes entirely while a shrinking subpopulation carries discrete single copies—producing bimodal single-cell expression that bulk averages obscure.

### 3.2 Exact Transient Solution of Central-Dogma Coupling and QSS-Independent AUC Invariance

Set $k_{\text{eff}} = k_{\text{deg}} + \mu$ and solve the linear cascade $dM/dt + \gamma_m M = \alpha_m E_0 e^{-k_{\text{eff}} t}$ with $M(0) = 0$ via integrating factor $e^{\gamma_m t}$ (assuming distinct rates $k_{\text{eff}} \neq \gamma_m \neq \gamma_p$):

$$M(t) = \frac{\alpha_m E_0}{\gamma_m - k_{\text{eff}}}\left(e^{-k_{\text{eff}} t} - e^{-\gamma_m t}\right).$$

In the rapid-mRNA regime ($\gamma_m \gg k_{\text{eff}}, \gamma_p$), $M(t) \approx (\alpha_m/\gamma_m) E_0 e^{-k_{\text{eff}} t}$ drives the protein ODE $dP/dt + \gamma_p P = (\alpha_m k_p E_0 / \gamma_m) e^{-k_{\text{eff}} t}$ with $P(0) = 0$, yielding the classic bi-exponential Bateman pulse:

$$P(t) = \frac{\alpha_m k_p E_0}{\gamma_m(\gamma_p - k_{\text{eff}})}\left(e^{-k_{\text{eff}} t} - e^{-\gamma_p t}\right), \qquad t_{\text{peak},P} = \frac{\ln(\gamma_p / k_{\text{eff}})}{\gamma_p - k_{\text{eff}}}.$$

Crucially, integrate the exact unapproximated ODEs directly from $t = 0$ to $t = \infty$ with boundary conditions $M(0) = M(\infty) = 0$ and $P(0) = P(\infty) = 0$:

$$0 = \alpha_m \int_0^\infty E(t)\,dt - \gamma_m \int_0^\infty M(t)\,dt \implies \int_0^\infty M(t)\,dt = \frac{\alpha_m E_0}{\gamma_m k_{\text{eff}}},$$

$$0 = k_p \int_0^\infty M(t)\,dt - \gamma_p \int_0^\infty P(t)\,dt \implies \text{AUC}_P = \int_0^\infty P(t)\,dt = \frac{\alpha_m\,k_p\,E_0}{\gamma_m\,\gamma_p\,k_{\text{eff}}}.$$

This exact conservation identity proves that total integrated protein output $\text{AUC}_P$ equals $P_{\text{qss}}(0) / k_{\text{eff}}$ **identically even when QSS fails completely**—transient kinetic lag merely delays delivery of the protein pulse without altering its total integral!

### 3.3 Integrative Retention, Epigenetic Extinction, and Crossover Horizon

For an integrating cassette starting at lower copy number $E_{\text{int},0} < E_{\text{ep},0}$ (constrained by VCN ceilings from Module 3), chromosomal replication eliminates mitotic dilution $\mu$, leaving only chromatin-mediated promoter silencing. In a minimal two-state chromatin switch where active proviruses $A(t)$ silence at rate $k_{\text{sil}}$ and reactivate at rate $k_{\text{react}}$:

$$\frac{dA}{dt} = -k_{\text{sil}} A + k_{\text{react}}(E_{\text{int},0} - A) \implies A(t) = E_{\text{int},0}\left[\frac{k_{\text{react}}}{k_{\text{sil}} + k_{\text{react}}} + \frac{k_{\text{sil}}}{k_{\text{sil}} + k_{\text{react}}}\,e^{-(k_{\text{sil}} + k_{\text{react}})t}\right].$$

When silencing is effectively irreversible ($k_{\text{react}} = 0$), active integrated templates decay as $E_{\text{int}}(t) = E_{\text{int},0} e^{-k_{\text{sil}} t}$. Comparing this against a higher-copy episome $E_{\text{ep}}(t) = E_{\text{ep},0} e^{-k_{\text{eff}} t}$ whenever $k_{\text{eff}} > k_{\text{sil}}$ yields the exact **crossover time** $t_{\text{cross}}$ at which the integrating construct overtakes the episome:

$$E_{\text{ep},0}\,e^{-k_{\text{eff}} t_{\text{cross}}} = E_{\text{int},0}\,e^{-k_{\text{sil}} t_{\text{cross}}} \implies t_{\text{cross}} = \frac{\ln(E_{\text{ep},0} / E_{\text{int},0})}{(k_{\text{deg}} + \mu) - k_{\text{sil}}}.$$

Before $t_{\text{cross}}$, high-copy episomes dominate expression; beyond $t_{\text{cross}}$, integrated templates dominate exponentially by factor $\exp[(k_{\text{eff}} - k_{\text{sil}})(t - t_{\text{cross}})]$.

## 4. Worked Example: Quiescent vs. Proliferating Persistence and Crossover Timing

Consider a synthetic episomal construct with $k_{\text{deg}} = 0.0040\text{ h}^{-1}$ ($t_{1/2,\text{deg}} = 173.3\text{ h}$), $\alpha_m = 12.0\text{ mRNA}\cdot\text{copy}^{-1}\cdot\text{h}^{-1}$, $\gamma_m = 0.20\text{ h}^{-1}$, $k_p = 40.0\text{ protein}\cdot\text{mRNA}^{-1}\cdot\text{h}^{-1}$, and $k_{\text{prot,deg}} = 0.050\text{ h}^{-1}$, initialized at $E_0 = 20.0\text{ copies/cell}$.

1. **Quiescent population ($\mu = 0$):**
   $$t_{1/2,\text{eff}} = \frac{\ln 2}{0.0040} = 173.3\text{ h}, \qquad P_{\text{qss}}(0) = \frac{12.0 \times 40.0}{0.20 \times 0.050}\times 20.0 = 9.60 \times 10^5\text{ molecules/cell}.$$
   At $t = 120\text{ h}$, $E(120) = 20.0\,e^{-0.48} = 12.38\text{ copies/cell}$ ($61.9\%$ remaining), and $\text{AUC}_P = 9.60 \times 10^5 / 0.0040 = 2.40 \times 10^8\text{ molecule}\cdot\text{h/cell}$.
2. **Proliferating population ($t_{\text{div}} = 24.0\text{ h}$, $\mu = \ln(2)/24.0 = 0.02888\text{ h}^{-1}$):**
   $$k_{\text{eff}} = 0.0040 + 0.02888 = 0.03288\text{ h}^{-1}, \qquad t_{1/2,\text{eff}} = \frac{\ln 2}{0.03288} = 21.08\text{ h}.$$
   At $t = 120\text{ h}$ ($5$ doublings), $E(120) = 20.0\,e^{-0.03288 \times 120} = 0.386\text{ copies/cell}$ ($1.93\%$ remaining), effective protein turnover increases to $\gamma_p = 0.050 + 0.02888 = 0.07888\text{ h}^{-1}$, and $\text{AUC}_P$ collapses by a factor of $(0.07888/0.050) \times (0.03288/0.0040) = 12.97$-fold to $1.85 \times 10^7\text{ molecule}\cdot\text{h/cell}$.
3. **Episome-vs.-integrated crossover:** Comparing an episome ($E_{\text{ep},0} = 40.0$, $k_{\text{eff}} = 0.0310\text{ h}^{-1}$) against a low-copy integrated vector ($E_{\text{int},0} = 2.00$, $k_{\text{sil}} = 0.0020\text{ h}^{-1}$) gives:
   $$t_{\text{cross}} = \frac{\ln(40.0 / 2.00)}{0.0310 - 0.0020} = \frac{\ln 20}{0.0290} = 103.3\text{ h}.$$

## 5. Quantitative Scaling & Regime Comparison Table

| Persistence & Turnover Regime | Controlling Criterion | Governing Scaling Law | Kinetic Consequence |
| --- | --- | --- | --- |
| Post-mitotic episome | $\mu \ll k_{\text{deg}}$ | $t_{1/2,\text{eff}} \approx \ln(2)/k_{\text{deg}}$ | Durable extrachromosomal expression bounded by nuclease/turnover loss |
| Rapidly dividing episome | $\mu \gg k_{\text{deg}}$ | $E_n = E_0 2^{-n}$, $t_{1/2,\text{eff}} \approx t_{\text{div}}$ | Exponential mitotic washout; $10$ divisions reduce mean copy number $>1000\times$ |
| Low-copy stochastic dilution | $E_0 2^{-n} \lesssim 1$ | $P_{\text{ext}}(n) = (1 - 2^{-n})^{E_0}$ | Bimodal cell population: most daughters drop to zero copies |
| QSS central-dogma tracking | $\gamma_m, \gamma_p \gg k_{\text{eff}}$ | $P(t) \approx (\alpha_m k_p / (\gamma_m \gamma_p)) E(t)$ | Protein mirrors template loss instantaneously with negligible lag |
| Non-QSS transient pulse | $k_{\text{eff}} \sim \gamma_p$ | $t_{\text{peak}} = \frac{\ln(\gamma_p/k_{\text{eff}})}{\gamma_p - k_{\text{eff}}}$, exact $\text{AUC}_P$ invariant | Delayed expression peak; total integrated protein unchanged by lag |
| Integrated vs. episomal | $k_{\text{sil}} < k_{\text{deg}} + \mu$ | $t_{\text{cross}} = \frac{\ln(E_{\text{ep},0}/E_{\text{int},0})}{k_{\text{eff}} - k_{\text{sil}}}$ | Integrated vector overtakes higher-copy episome beyond $t_{\text{cross}}$ |

## 6. Model Breakdown & Experimental Confounders

First-order dilution and linear central-dogma equations break down under four experimental confounders:

1. **Asymmetric mitotic partitioning and micronucleation:** Non-tethered plasmids or AAV concatemers can cluster into large multimeric aggregates that segregate unevenly into one daughter cell or become excluded into cytosolic micronuclei, accelerating population-wide loss of expressing cells faster than independent binomial partitioning predicts.
2. **Episomal tethering and cryptic low-frequency integration:** Viral maintenance elements (such as EBNA1/OriP-like tethers) couple episomes to mitotic chromosomes, while rare double-strand-break capture can integrate a small sub-fraction of nominal episomes, creating a long-lived residual plateau at late times.
3. **Stochastic chromatin variegation and transcriptional saturation:** Promoter methylation and H3K9me3 heterochromatin spreading frequently act as all-or-none stochastic switches across individual loci rather than smooth uniform rate $k_{\text{sil}}$, while high-copy episomes can saturate host transcription factors or ribosomal capacity (breaking linear scaling with $E$).
4. **Strict non-operational scope boundaries:** All copy-number curves, AUCs, and crossover horizons are synthetic pedagogical models; in vivo tissue pharmacokinetics, human organ clearance, clinical durability predictions, and patient redosing protocols are strictly out of scope.
