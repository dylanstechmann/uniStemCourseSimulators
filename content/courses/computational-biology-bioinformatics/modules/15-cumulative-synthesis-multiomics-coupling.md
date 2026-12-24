# Cumulative Synthesis: Sequence, Expression, Regulatory ODE & Metabolic Flux Coupling

## Learning aims

Modern computational biology rarely stops at a single data modality. A cis-regulatory promoter variant alters transcription-factor binding affinity $K$, which shifts steady-state mRNA abundance and gene expression fold-change, which in turn alters enzyme abundance $E_{\max}$ and upper flux bounds in a metabolic network, ultimately reshaping cellular growth rate and multi-omics phenotypes. Yet linking sequence, expression, regulation, and metabolism also propagates measurement noise, scaling ambiguities, and structural model assumptions down the entire chain. In this synthesis module we couple all four quantitative layers into one self-consistent analytical model, propagate parameter perturbations across layers, and diagnose where linear intuition breaks down.

## Multi-scale architecture: from motif affinity to metabolic flux

Consider a synthetic four-layer regulatory-metabolic cascade governing an inducible carbon-uptake transporter enzyme $T$:

1. **Sequence motif & binding energetics (Layer 1 — Modules 1 & 10):**
   A transcription factor $X$ binds a cis-regulatory DNA motif with position-specific weight matrix (PWM) log-odds score $S_{\mathrm{PWM}}$ (in bits). Under a simplified Boltzmann statistical-mechanics mapping, a point mutation reducing PWM score by $\Delta S_{\mathrm{PWM}} < 0$ bits weakens binding free energy by $\Delta \Delta G \approx -(\ln 2) k_B T \, \Delta S_{\mathrm{PWM}} > 0$, multiplying the Hill dissociation constant $K$ exponentially:

$$K_{\mathrm{mut}} = K_{\mathrm{wt}} \exp\!\left(\frac{\Delta \Delta G}{k_B T}\right) = K_{\mathrm{wt}} \, 2^{-\Delta S_{\mathrm{PWM}}}.$$

A loss of just $1.0$ bit in motif binding affinity doubles $K$; a loss of $2.0$ bits quadruples $K$.

2. **Cooperative transcriptional activation & steady-state mRNA/enzyme abundance (Layer 2 — Modules 6 & 10):**
   With activator concentration $x$ and Hill cooperativity $n = 2$, steady-state transporter enzyme abundance $E_{\mathrm{ss}}$ balances regulated synthesis $\beta \theta(x)$ against first-order dilution/degradation $\gamma$:

$$\begin{aligned}
\theta(x; K) &= \frac{x^2}{K^2 + x^2}, \\
E_{\mathrm{ss}}(x; K) &= \frac{\beta}{\gamma} \, \theta(x; K), \\
\log_2 \mathrm{FC}_{\mathrm{mut/wt}} &= \log_2\!\left(\frac{E_{\mathrm{ss}}(x; K_{\mathrm{mut}})}{E_{\mathrm{ss}}(x; K_{\mathrm{wt}})}\right) = \log_2\!\left(\frac{K_{\mathrm{wt}}^2 + x^2}{K_{\mathrm{mut}}^2 + x^2}\right).
\end{aligned}$$

Notice how the mRNA/enzyme fold change is **nonlinearly buffered** when $x \gg K_{\mathrm{mut}}$ (saturated promoter), yet highly sensitive when $x \approx K_{\mathrm{wt}}$!

3. **Enzyme-constrained substrate uptake & FBA growth coupling (Layer 3 — Module 9):**
   Suppose maximum substrate uptake flux scales linearly with transporter enzyme abundance via turnover number $k_{\mathrm{cat}}$:

$$u_{\max} = k_{\mathrm{cat}} \, E_{\mathrm{ss}}.$$

Entering $u_{\max}$ into our core synthetic FBA network ($S v = [0, 0, m_{\mathrm{ATPM}}]^\top$ with oxygen cap $o_{\max}$ and maintenance $m_{\mathrm{ATPM}}$) yields optimal biomass flux:

$$v_{\mathrm{bio}}^*(u_{\max}, o_{\max}) = \min\!\left(\frac{2 u_{\max} + 10 o_{\max} - m_{\mathrm{ATPM}}}{20},\; \frac{22 u_{\max} - m_{\mathrm{ATPM}}}{30}\right),$$

whenever $2 u_{\max} + 10 \min(o_{\max}, 2 u_{\max}) \ge m_{\mathrm{ATPM}}$, and **infeasible** below the maintenance cliff!

4. **Stochastic noise propagation & statistical detectability (Layer 4 — Modules 6, 7, 11):**
   At low enzyme copy number, transcriptional bursting ($F_E = 1 + b / (1 + \gamma_p / \gamma_m)$) broadens cell-to-cell enzyme variability, while RNA-seq overdispersion ($\mathrm{Var}(Y) = \mu + \alpha \mu^2$) and Benjamini-Hochberg multiplicity ($p_{\mathrm{crit}} = k q / m$) limit whether a modest fold change is statistically distinguishable from background noise.

## Derivation: Local log-sensitivity (elasticity) chain rule across biological scales

How strongly does a fractional perturbation in binding affinity $\delta K / K$ propagate into fractional growth flux $\delta v_{\mathrm{bio}}^* / v_{\mathrm{bio}}^*$? Applying the logarithmic chain rule defines the **multi-scale response elasticity** $\mathcal{E}_{K}^{v_{\mathrm{bio}}}$:

$$\begin{aligned}
\mathcal{E}_{K}^{v_{\mathrm{bio}}}
&= \frac{\partial \ln v_{\mathrm{bio}}^*}{\partial \ln K}
 = \underbrace{\frac{\partial \ln v_{\mathrm{bio}}^*}{\partial \ln u_{\max}}}_{C_{u}^{v_{\mathrm{bio}}}}
   \cdot \underbrace{\frac{\partial \ln u_{\max}}{\partial \ln E_{\mathrm{ss}}}}_{= 1}
   \cdot \underbrace{\frac{\partial \ln \theta}{\partial \ln K}}_{\mathcal{E}_{K}^{\theta}}.
\end{aligned}$$

Differentiating the Hill activation function $\theta = x^n / (K^n + x^n)$ directly gives:

$$\begin{aligned}
\frac{\partial \theta}{\partial K} &= -\frac{n x^n K^{n-1}}{(K^n + x^n)^2} = -\frac{n}{K}\,\theta(1 - \theta), \\
\mathcal{E}_{K}^{\theta} &= \frac{K}{\theta}\frac{\partial \theta}{\partial K} = -n(1 - \theta).
\end{aligned}$$

Meanwhile, the metabolic flux control coefficient $C_{u}^{v_{\mathrm{bio}}}$ jumps discontinuously across the FBA vertex boundary!
- In the **oxygen-limited overflow regime** ($v_{\mathrm{bio}}^* = (2 u_{\max} + 10 o_{\max} - m_{\mathrm{ATPM}})/20$):

$$C_{u}^{v_{\mathrm{bio}}} = \frac{2 u_{\max}}{20 v_{\mathrm{bio}}^*} = \frac{u_{\max}}{10 v_{\mathrm{bio}}^*}.$$

- In the **carbon-limited respiratory regime** ($v_{\mathrm{bio}}^* = (22 u_{\max} - m_{\mathrm{ATPM}})/30$):

$$C_{u}^{v_{\mathrm{bio}}} = \frac{22 u_{\max}}{30 v_{\mathrm{bio}}^*}.$$

This piecewise elasticity explains a classic empirical paradox in systems biology: a cis-regulatory mutation that drops transporter mRNA by $50\%$ ($\log_2\mathrm{FC} = -1$) produces only a tiny growth defect when cells are oxygen-limited (because $C_u^{v_{\mathrm{bio}}} \approx 0.15$ and most carbon was spilling into overflow fermentation anyway!), yet causes a massive $>50\%$ growth collapse once oxygen is abundant and carbon uptake becomes rate-limiting ($C_u^{v_{\mathrm{bio}}} > 1$ because maintenance $m_{\mathrm{ATPM}}$ acts as a fixed tax!).

## Fully worked example

Trace a synthetic 1-bit promoter motif mutation ($\Delta S_{\mathrm{PWM}} = -1.0$ bit) through all four layers. Baseline wild-type parameters: $K_{\mathrm{wt}} = 20\ \mathrm{nM}$, $x = 40\ \mathrm{nM}$, $n = 2$, maximum capacity $k_{\mathrm{cat}} (\beta / \gamma) = 12.5\ \mathrm{mmol/(g\cdot h)}$, oxygen cap $o_{\max} = 12.0\ \mathrm{mmol/(g\cdot h)}$, and maintenance $m_{\mathrm{ATPM}} = 4.0\ \mathrm{mmol/(g\cdot h)}$.

1. **Wild-type chain:**
   - Promoter occupancy: $\theta_{\mathrm{wt}} = 40^2 / (20^2 + 40^2) = 1{,}600 / 2{,}000 = 0.8000$.
   - Substrate uptake capacity: $u_{\max,\mathrm{wt}} = 12.5 \times 0.8000 = 10.00\ \mathrm{mmol/(g\cdot h)}$.
   - FBA growth flux: $v_{\mathrm{bio,wt}}^* = \min\big((20 + 120 - 4)/20,\; (220 - 4)/30\big) = \min(6.80, 7.20) = 6.80\ \mathrm{mmol/(g\cdot h)}$ (oxygen-limited, overflow $v_{\mathrm{ferm}} = 1.20$).

2. **Mutant chain ($\Delta S_{\mathrm{PWM}} = -1.0$ bit $\implies K_{\mathrm{mut}} = 20 \times 2^{1} = 40\ \mathrm{nM}$):**
   - Promoter occupancy: $\theta_{\mathrm{mut}} = 40^2 / (40^2 + 40^2) = 0.5000$.
   - Transcript/enzyme expression shift: $\log_2\mathrm{FC} = \log_2(0.50 / 0.80) = \log_2(0.625) = -0.6781$ ($37.5\%$ drop).
   - Substrate uptake capacity: $u_{\max,\mathrm{mut}} = 12.5 \times 0.5000 = 6.25\ \mathrm{mmol/(g\cdot h)}$.
   - FBA growth flux: check both regimes!
     - Oxygen-limited candidate: $(2(6.25) + 120 - 4) / 20 = 128.5 / 20 = 6.425$.
     - Carbon-limited candidate: $(22(6.25) - 4) / 30 = 133.5 / 30 = 4.450$.
     Because $4.450 < 6.425$, the mutation pushes the cell **across the metabolic phase boundary** from oxygen-limited overflow into strict carbon-limited respiration ($v_{\mathrm{ferm}} = 0$)!
   - Overall growth drop: $(4.450 - 6.800) / 6.800 = -34.56\%$.

3. **Compare against local linear elasticity at the wild-type point:**
   At wild type ($\theta = 0.80$, oxygen-limited): $\mathcal{E}_K^\theta = -2(1 - 0.80) = -0.40$ and $C_u^{v_{\mathrm{bio}}} = 10.0 / (10 \times 6.80) = 0.1471$, predicting a tiny local elasticity $\mathcal{E}_K^{v_{\mathrm{bio}}} = -0.0588$ (only $-5.9\%$ growth drop per doubling of $K$ if it stayed oxygen-limited!). The actual $-34.6\%$ drop is nearly $6\times$ larger because the finite perturbation crossed the FBA overflow-to-respiration vertex!

## Regimes, model breakdown and non-clinical scope

Multi-scale coupling clarifies how sequence, transcriptional, and metabolic constraints interact, yet every bridge between layers introduces idealizations: PWM additivity neglects dinucleotide DNA shape; steady-state mRNA abundance correlates imperfectly with active enzyme concentration due to translation rates and post-translational phosphorylation; FBA assumes instantaneous metabolic optimality; and linear elasticities fail across regime transitions or bifurcations.

All coupled parameters, motif scores, and metabolic responses in this synthesis are synthetic-original instructional models. They are strictly formative and non-clinical and must not be used to predict clinical variant effects in patients, metabolic disease severity, or therapeutic dosage responses.
