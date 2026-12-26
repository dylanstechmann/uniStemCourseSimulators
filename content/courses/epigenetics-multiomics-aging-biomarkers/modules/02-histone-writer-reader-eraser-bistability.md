# Histone Modification Writer–Reader–Eraser ODEs, Bistable Epigenetic Memory & Noise-Driven Domain Switching

## Learning aims

Multicellular organisms maintain hundreds of stably distinct cell identities using the identical genomic DNA sequence, transmitting active or silenced chromatin domains across dozens of mitotic cell divisions even after the initiating transcription factor has vanished. Because individual histone post-translational modifications turn over enzymatically on timescales of hours and are halved abruptly at every round of DNA replication, epigenetic memory cannot reside in an isolated static chemical bond. Instead, persistent chromatin memory emerges as a collective dynamical attractor built from coupled writer–reader–eraser biochemical feedback loops spanning tens of neighboring nucleosomes. In this module we derive the mean-field ordinary differential equation (ODE) for cooperative histone-mark spreading, solve for the exact saddle-node bistability threshold and unstable separatrix, incorporate mitotic replication-dilution erasure, and quantify Kramers noise-driven domain switching timescales as an exponential function of domain size $N$.

## Biochemical architecture of writer–reader–eraser chromatin feedback

Repressive constitutive heterochromatin (marked by H3K9me3), facultative Polycomb domains (marked by H3K27me3), and active euchromatin (marked by H3K4me3 and H3K27ac) share a conserved dynamical motif: **read–write positive feedback**. In Polycomb repressive complex 2 (PRC2), the EED regulatory subunit ("reader") binds pre-existing H3K27me3 on a nucleosome and allosterically stimulates the adjacent EZH2 methyltransferase catalytic subunit ("writer") to methylate unmodified H3K27 tails on neighboring nucleosomes. Analogously, SUV39H1/Clp4 couples an H3K9me3-binding chromodomain to a SET methyltransferase domain.

Opposing these writers are two distinct erasure channels:
1. **Active enzymatic demethylation and histone turnover ($k_{\mathrm{enz}}$):** JmjC-domain histone demethylases (such as KDM6A/UTX for H3K27me3 or KDM4 for H3K9me3) and replication-independent histone variant exchange (e.g., H3.3 incorporation) remove marks continuously at rate $k_{\mathrm{enz}}$.
2. **Passive mitotic replication dilution ($\ln 2 / T_{\mathrm{div}}$):** During S-phase DNA replication, parental H3–H4 tetramers segregate roughly equally (50:50 binomial partitioning) onto the two daughter duplexes, while newly synthesized unmodified histones fill the remaining half of nucleosome positions. Unless read–write propagation restores mark density before the next cell cycle, successive divisions dilute any passive mark exponentially toward zero.

Importantly, mathematical analysis by Dodd, Micheelsen, Sneppen, and Thon revealed that **linear** first-order recruitment alone ($dm/dt = k_f m(1-m) - k_e m$) produces only a transcritical threshold without bistable hysteresis: above threshold the unmarked state becomes unstable to tiny fluctuations, whereas below threshold the marked state collapses. Robust two-state epigenetic memory requires **nonlinear cooperativity**—arising either from multi-step transitions through an unmodified intermediate between antagonistic marks ($A \leftrightarrow U \leftrightarrow M$) or from higher-order reader–writer recruitment where two marked nucleosomes cooperatively recruit writing onto an unmarked target.

## Derivation: Cooperative writer–reader–eraser ODE, bistability threshold, dilution erasure, and Kramers switching

### 1. Mean-field ODE and exact saddle-node bifurcation

Let $m(t) \in [0, 1]$ denote the fraction of nucleosomes within a chromatin domain carrying a repressive histone mark (such as H3K27me3), leaving unmarked fraction $1 - m$. Combining basal locus-specific writing $k_0$, cooperative quadratic reader–writer positive feedback $k_f m^2$ acting on unmarked nucleosomes $(1 - m)$, and total first-order erasure rate $k_e$ yields the canonical mean-field chromatin memory ODE:

$$\begin{aligned}
\frac{dm}{dt} &= \big(k_0 + k_f m^2\big)(1 - m) - k_e m.
\end{aligned}$$

To expose the analytical bistability boundary cleanly, examine the autonomous memory limit where the initiating nucleation signal has been removed ($k_0 = 0$):

$$\begin{aligned}
\frac{dm}{dt} &= m\big[k_f m(1 - m) - k_e\big] = 0.
\end{aligned}$$

The unmarked active state $m_0^* = 0$ is always linearly stable because the derivative of $dm/dt$ evaluated at $m = 0$ equals $-k_e < 0$. Any nonzero steady states must solve the quadratic equation:

$$\begin{aligned}
m^2 - m + \frac{k_e}{k_f} &= 0 \implies m_{\pm} = \frac{1 \pm \sqrt{1 - 4 k_e / k_f}}{2}.
\end{aligned}$$

Real nonzero equilibria exist if and only if the discriminant is non-negative, defining the sharp **saddle-node bistability threshold**:

$$\begin{aligned}
\frac{k_f}{k_e} &\ge 4 \qquad \Longleftrightarrow \qquad k_{f,c} = 4\,k_e.
\end{aligned}$$

Whenever $k_f > 4 k_e$, the chromatin domain supports two coexisting stable attractors separated by an unstable threshold:
- **$m_0^* = 0$ (stable unmarked attractor):** resists small spontaneous writing fluctuations as long as $m < m_-$.
- **$m_- = \frac{1}{2}(1 - \sqrt{1 - 4 k_e / k_f})$ (unstable separatrix):** the tipping boundary; perturbations crossing above $m_-$ are pulled up to the silenced state, whereas losses pushing $m$ below $m_-$ collapse the domain into the active state.
- **$m_+ = \frac{1}{2}(1 + \sqrt{1 - 4 k_e / k_f})$ (stable silenced attractor):** persists indefinitely in deterministic mean-field dynamics even after the initiating signal $k_0$ returns to zero!

### 2. Coupling active enzymatic erasure with mitotic replication dilution

In proliferating cells dividing with cell-cycle period $T_{\mathrm{div}}$, each replication event halves mark density by a factor of $1/2$. Averaging this periodic $50\%$ dilution into a continuous effective exponential decay rate $\lambda_{\mathrm{dil}} = \frac{\ln 2}{T_{\mathrm{div}}}$ yields the total effective erasure rate entering the feedback balance:

$$\begin{aligned}
k_{e,\mathrm{eff}} &= k_{\mathrm{enz}} + \frac{\ln 2}{T_{\mathrm{div}}}.
\end{aligned}$$

This equation predicts a dramatic **proliferation-induced memory crisis**: if a tissue switches from quiescence ($T_{\mathrm{div}} \to \infty$, $k_{e,\mathrm{eff}} = k_{\mathrm{enz}}$) to rapid transit amplification ($T_{\mathrm{div}}$ small), $\ln 2 / T_{\mathrm{div}}$ can push $k_{e,\mathrm{eff}}$ past $k_f / 4$, triggering an abrupt saddle-node collapse of heterochromatic silencing across rapidly cycling cells.

### 3. Finite-domain stochastic switching and Kramers dwell-time scaling

Real chromatin domains contain a finite number $N$ of nucleosomes (typically $N = 15$ to $100$ spanning $3$ to $20\ \mathrm{kb}$), not an infinite continuum. Discrete stochastic writing, demethylation, and random 50:50 mitotic histone segregation create intrinsic birth–death noise whose variance scales as $1/N$. In a double-well effective quasipotential $\Phi(m)$ with barrier height $\Delta\phi = \Phi(m_-) - \Phi(m_+) > 0$ per nucleosome, Kramers large-deviation escape theory shows that the mean residence (dwell) time $\tau_{\mathrm{dwell}}$ before a spontaneous noise-driven switch from silenced ($m_+$) to active ($m_0^*$) scales exponentially with domain size $N$:

$$\begin{aligned}
\tau_{\mathrm{dwell}}(N) &= \tau_0 \exp\!\big(N\,\Delta\phi\big), \\
\frac{\tau_{\mathrm{dwell}}(N_2)}{\tau_{\mathrm{dwell}}(N_1)} &= \exp\!\big((N_2 - N_1)\,\Delta\phi\big).
\end{aligned}$$

Consequently, doubling a repressed domain from $20$ to $40$ nucleosomes does not merely double epigenetic stability—it multiplies average memory duration exponentially by tens to thousands of fold, explaining why stably imprinted and Polycomb-silenced loci span multi-kilobase blocks flanked by insulator boundaries (such as CTCF sites) rather than single isolated nucleosomes.

## Fully worked example

Consider the synthetic cooperative chromatin domain `SynChrom-2` operating in the autonomous memory regime ($k_0 = 0$) with reader–writer feedback rate $k_f = 0.60\ \mathrm{h}^{-1}$ and total effective erasure rate $k_e = 0.12\ \mathrm{h}^{-1}$:

1. **Bistability verification, silenced attractor $m_+$, and unstable separatrix $m_-$:**
   Compute the feedback-to-erasure ratio $k_f / k_e = 0.60 / 0.12 = 5.00 > 4$, confirming that `SynChrom-2` lies inside the bistable epigenetic memory window. Solving the steady-state roots:

$$\begin{aligned}
\sqrt{1 - \frac{4 k_e}{k_f}} &= \sqrt{1 - \frac{4 \times 0.12}{0.60}} = \sqrt{1 - 0.80} = \sqrt{0.20} = 0.447214, \\
m_+ &= \frac{1 + 0.447214}{2} = 0.723607 \quad (72.36\%\ \text{marked}), \\
m_- &= \frac{1 - 0.447214}{2} = 0.276393 \quad (27.64\%\ \text{separatrix}).
\end{aligned}$$

   Strengthening writer–reader feedback to $k_f = 0.80\ \mathrm{h}^{-1}$ at fixed $k_e = 0.12\ \mathrm{h}^{-1}$ raises the discriminant to $\sqrt{1 - 0.60} = 0.632456$, pushing the silenced steady state upward to $m_+ = 0.816228$ ($81.62\%$) and lowering the separatrix to $m_- = 0.183772$, widening the memory basin. Conversely, for a locus with erasure rate $k_e = 0.080\ \mathrm{h}^{-1}$, the exact minimum feedback rate required to sustain bistability is $k_{f,c} = 4 \times 0.080 = 0.320\ \mathrm{h}^{-1}$.

2. **Effective erasure rate under active demethylation plus $24\ \mathrm{h}$ cell division:**
   Suppose enzymatic demethylation removes marks at $k_{\mathrm{enz}} = 0.015\ \mathrm{h}^{-1}$ in dividing progenitor cells with cycle period $T_{\mathrm{div}} = 24.0\ \mathrm{h}$:

$$\begin{aligned}
k_{e,\mathrm{eff}} &= 0.015 + \frac{\ln 2}{24.0} = 0.015 + \frac{0.693147}{24.0} = 0.015 + 0.028881 = 0.04388\ \mathrm{h}^{-1}.
\end{aligned}$$

   Notice that mitotic replication dilution ($0.02888\ \mathrm{h}^{-1}$) contributes nearly twice the erasure load of active enzymatic demethylation ($0.015\ \mathrm{h}^{-1}$) in rapidly dividing cells!

3. **Kramers exponential dwell-time amplification with domain expansion:**
   Suppose each nucleosome adds an effective quasipotential barrier $\Delta\phi = 0.18$ against noise-driven escape. Expanding a silenced heterochromatin block from $N_1 = 20$ nucleosomes to $N_2 = 40$ nucleosomes amplifies mean epigenetic dwell time by:

$$\begin{aligned}
\frac{\tau_{\mathrm{dwell}}(40)}{\tau_{\mathrm{dwell}}(20)} &= \exp\!\big((40 - 20) \times 0.18\big) = \exp(3.60) = 36.60\ \text{fold}.
\end{aligned}$$

   Shortening the domain in aged cells through boundary erosion or nucleosome loss conversely shrinks memory lifetime exponentially, driving stochastic derepression of silenced repeats and lineage-inappropriate genes.

## Regimes, model breakdown and non-clinical scope

The mean-field cooperative writer–reader–eraser ODE and Kramers barrier approximation provide sharp mechanistic intuition for chromatin bistability, yet depart from real nuclear biology in four critical regimes:
- **Discrete replication jumps versus continuous dilution:** Modeling S-phase histone dilution as a smooth rate $\ln 2 / T_{\mathrm{div}}$ holds when writing is fast compared to $T_{\mathrm{div}}$, but in real cells replication delivers an instantaneous $50\%$ drop in $m$ every cycle. If $0.5\,m_+ < m_-$, a single S-phase jump crosses the separatrix instantaneously even when the time-averaged continuous ODE predicts stability!
- **Spatial 1D versus 3D all-to-all spreading:** Our mean-field model assumes global all-to-all recruitment across the $N$ nucleosomes, capturing 3D polymer looping well; strictly nearest-neighbor 1D spreading exhibits propagating fronts rather than true global bistability and requires boundary elements (insulators) to stop runaway invasion into flanking active genes.
- **Bivalent and multi-mark cross-talk:** Developmental promoters often carry simultaneous H3K4me3 and H3K27me3 marks on opposing tails or adjacent nucleosomes, plus crosstalk with DNA methylation and non-coding RNA tethering—requiring multi-state Markov models beyond a single scalar fraction $m$.
- **Age-associated decline in core histone supply and heterochromatin buffering:** Reduced histone H3/H4 synthesis and lamin nuclear-envelope degradation in aged cells alter effective domain size $N$ and baseline erasure $k_e$ concurrently.

All rate constants and domain sizes for `SynChrom-2` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it provides no university credit, contains zero actionable wet-lab chromatin perturbation protocols, and makes strictly zero clinical, diagnostic, or therapeutic claims.
