# Cell-Free TX-TL Kinetics, Resource Depletion & Retroactivity Prototyping

## Learning aims

Cell-free transcription-translation (TX-TL) extracts—clarified biochemical reactions containing RNA polymerase, ribosomes, tRNAs, amino acids, and energy-regeneration buffers without living dividing cells—serve as rapid open-bench testbeds for prototyping synthetic genetic circuits before in vivo implementation. Because batch TX-TL reactions lack cell division (so stable proteins experience zero dilution, $\gamma_p \approx 0$) and run on finite, non-renewed chemical energy and nucleotide pools, their kinetic behavior differs fundamentally from exponentially growing cells. In this module we formulate batch TX-TL kinetics under exponential energy/resource depletion, compute exact asymptotic reporter yields under both transcription-limited and coupled transcription-translation depletion, quantify Michaelis-Menten template saturation, and derive Del Vecchio's **retroactivity loading factor** $\mathcal{R}$ caused by downstream DNA operator sites.

## Batch TX-TL kinetics versus living exponential cells

Three physical differences distinguish a batch TX-TL tube from an exponentially growing bacterial host:
1. **Absence of cell-division dilution:** Without active proteolytic degradation tags, reporter protein decay rate is approximately zero ($\gamma_p \approx 0$), meaning protein concentration accumulates monotonically ($dP/dt \ge 0$) rather than relaxing to a synthesis-dilution steady state $P_{\mathrm{ss}} = \beta / \gamma_p$.
2. **Finite energy and resource lifetime:** ATP/GTP regeneration, amino-acid pools, and enzyme activity decline over $2$–$8$ hours in batch reactions, shutting off synthesis at an effective resource depletion rate $k_{\mathrm{dep}}$ ($\mathrm{min}^{-1}$) and capping total final protein yield $P_\infty$.
3. **Direct template-concentration titration and acute retroactivity:** Because DNA template concentration $[D]$ (in $\mathrm{nM}$) can be varied smoothly across orders of magnitude without plasmid replication dynamics, transcriptional saturation and downstream binding-site **retroactivity** (loading of an upstream transcription factor by downstream operators) appear cleanly and reproducibly.

## Derivation: Resource-depletion yields, template saturation, and retroactivity loading

### 1. Template-saturated transcription and exponential resource depletion

For a benign synthetic reporter template present at DNA concentration $[D]$ competing for finite RNAP with effective half-saturation constant $K_D$:

$$\alpha_m([D]) = k_{\mathrm{TX,max}}\,\frac{[D]}{K_D + [D]}.$$

At low template concentration ($[D] \ll K_D$), transcription rate scales linearly with $[D]$; at high concentration ($[D] \gg K_D$), RNAP saturates at ceiling $k_{\mathrm{TX,max}}$, so adding more plasmid template no longer increases output and instead steals RNAP from co-expressed circuits.

Now model finite batch lifetime by multiplying synthesis by an exponentially decaying resource activity factor $E(t) = \exp(-k_{\mathrm{dep}} t)$. Starting from $M(0) = 0$ and $P(0) = 0$ with mRNA decay rate $\gamma_m \neq k_{\mathrm{dep}}$:

$$\begin{aligned}
\frac{dM}{dt} &= \alpha_m \exp(-k_{\mathrm{dep}} t) - \gamma_m M, \\
M(t) &= \frac{\alpha_m}{\gamma_m - k_{\mathrm{dep}}}\Big(\exp(-k_{\mathrm{dep}} t) - \exp(-\gamma_m t)\Big).
\end{aligned}$$

Just as in the I1-FFL pulse of Module 6, mRNA rises transiently to a unique peak time before collapsing as NTP/energy supplies fade:

$$t_{\mathrm{peak},m} = \frac{\ln(\gamma_m / k_{\mathrm{dep}})}{\gamma_m - k_{\mathrm{dep}}}.$$

To compute the exact final batch protein yield $P_\infty = \lim_{t \to \infty} P(t)$ for a stable reporter ($\gamma_p = 0$), examine two instructive resource-depletion regimes:

- **Regime A (Transcription-limited depletion, constant translation rate $k_{\mathrm{TL}}$ per mRNA):**
  Integrating $\frac{dM}{dt} = \alpha_m e^{-k_{\mathrm{dep}} t} - \gamma_m M$ from $t = 0$ to $\infty$ gives $0 - 0 = \frac{\alpha_m}{k_{\mathrm{dep}}} - \gamma_m \int_0^\infty M(t)\,dt$, yielding the exact closed-form integral regardless of whether $\gamma_m = k_{\mathrm{dep}}$:

$$\begin{aligned}
\int_0^\infty M(t)\,dt &= \frac{\alpha_m}{\gamma_m k_{\mathrm{dep}}}, \\
P_\infty^{(\mathrm{TX})} &= k_{\mathrm{TL}} \int_0^\infty M(t)\,dt = \frac{k_{\mathrm{TL}}\,\alpha_m}{\gamma_m k_{\mathrm{dep}}}.
\end{aligned}$$

- **Regime B (Coupled transcription + translation energy depletion, $\frac{dP}{dt} = k_{\mathrm{TL}} \exp(-k_{\mathrm{dep}} t) M(t)$):**
  Integrating directly over $[0, \infty)$:

$$\begin{aligned}
P_\infty^{(\mathrm{coupled})} &= \frac{k_{\mathrm{TL}}\,\alpha_m}{\gamma_m - k_{\mathrm{dep}}}\left(\frac{1}{2 k_{\mathrm{dep}}} - \frac{1}{\gamma_m + k_{\mathrm{dep}}}\right)
= \frac{k_{\mathrm{TL}}\,\alpha_m}{2\,k_{\mathrm{dep}}\big(\gamma_m + k_{\mathrm{dep}}\big)}.
\end{aligned}$$

Notice the exact comparison: when mRNA turns over rapidly compared to resource depletion ($\gamma_m \gg k_{\mathrm{dep}}$), coupled TX+TL depletion halves final batch yield relative to TX-only depletion ($P_\infty^{(\mathrm{coupled})} \approx \frac{1}{2} P_\infty^{(\mathrm{TX})}$)! Moreover, extending energy lifetime (halving $k_{\mathrm{dep}}$ via microfluidic continuous exchange) doubles batch yield linearly!

### 2. Downstream operator retroactivity loading factor $\mathcal{R}$

In idealized modular engineering (Module 1), connecting a downstream promoter with operator sites $p$ to an upstream transcription factor $X$ should not alter $X(t)$'s own dynamics. In physical biochemistry, binding of $X$ to downstream DNA sites ($X + p \rightleftharpoons C$ with dissociation constant $K_d$ and total operator concentration $p_{\mathrm{tot}} = [p] + [C]$) sequesters $X$ in the bound complex $C = \frac{p_{\mathrm{tot}} x}{K_d + x}$, where $x = [X]_{\mathrm{free}}$.

Assuming rapid binding quasi-steady state while total factor $x_{\mathrm{tot}} = x + C$ obeys $\frac{dx_{\mathrm{tot}}}{dt} = u(t) - \gamma x$, apply the chain rule to $x_{\mathrm{tot}}(x)$:

$$\begin{aligned}
\frac{dx_{\mathrm{tot}}}{dt} &= \left(1 + \frac{dC}{dx}\right)\frac{dx}{dt} = \big(1 + \mathcal{R}(x)\big)\frac{dx}{dt}, \\
\mathcal{R}(x) &= \frac{dC}{dx} = \frac{p_{\mathrm{tot}}\,K_d}{(K_d + x)^2}, \\
\frac{dx}{dt} &= \frac{u(t) - \gamma x}{1 + \mathcal{R}(x)}.
\end{aligned}$$

The dimensionless **retroactivity factor** $\mathcal{R}(x) \ge 0$ acts identically to a capacitive load in an electrical circuit:
- It leaves steady state ($u = \gamma x^*$) unchanged if bound complexes are not degraded, YET **slows the transient response rate** by factor $1 / (1 + \mathcal{R}(x))$!
- Retroactivity is strongest at low signal ($x \ll K_d$, where $\mathcal{R}(0) = p_{\mathrm{tot}} / K_d$) and whenever downstream operator copy number exceeds binding affinity ($p_{\mathrm{tot}} \gtrsim K_d$).
- Adding an insulation stage (such as a fast enzymatic phosphorylation cycle or high-gain buffer with low $p_{\mathrm{tot}} / K_d$) attenuates retroactivity before feeding downstream logic gates!

## Fully worked example

1. **Batch TX-TL mRNA peak and asymptotic reporter yields:**
   A synthetic batch TX-TL reaction runs with $\alpha_m = 4.0\ \mathrm{nM/min}$, mRNA decay rate $\gamma_m = 0.080\ \mathrm{min}^{-1}$, resource depletion rate $k_{\mathrm{dep}} = 0.020\ \mathrm{min}^{-1}$ (resource half-life $\ln 2 / 0.020 = 34.66\ \mathrm{min}$), and translation rate constant $k_{\mathrm{TL}} = 0.50\ \mathrm{min}^{-1}$:

$$\begin{aligned}
t_{\mathrm{peak},m} &= \frac{\ln(0.080 / 0.020)}{0.080 - 0.020} = \frac{\ln 4}{0.060} = 23.10\ \mathrm{min}, \\
P_\infty^{(\mathrm{TX})} &= \frac{0.50 \times 4.0}{0.080 \times 0.020} = \frac{2.00}{0.0016} = 1{,}250\ \mathrm{nM}\ (1.25\ \mu\mathrm{M}), \\
P_\infty^{(\mathrm{coupled})} &= \frac{0.50 \times 4.0}{2(0.020)(0.080 + 0.020)} = \frac{2.00}{0.0040} = 500.0\ \mathrm{nM}.
\end{aligned}$$

2. **Template saturation check:**
   If RNAP half-saturation is $K_D = 5.0\ \mathrm{nM}$ and $k_{\mathrm{TX,max}} = 6.0\ \mathrm{nM/min}$, doubling template concentration from $[D] = 5.0\ \mathrm{nM}$ ($\alpha_m = 3.0\ \mathrm{nM/min}$) to $[D] = 10.0\ \mathrm{nM}$ raises transcription only to $6.0 \times (10 / 15) = 4.0\ \mathrm{nM/min}$ ($+33.3\%$, well below the naive $+100\%$ linear scaling!).

3. **Retroactivity loading slowdown:**
   An upstream synthetic repressor ($K_d = 10.0\ \mathrm{nM}$) drives downstream operator sites at total concentration $p_{\mathrm{tot}} = 40.0\ \mathrm{nM}$:
   - At operating point $x = 10.0\ \mathrm{nM}$:

$$\mathcal{R}(10) = \frac{40.0 \times 10.0}{(10.0 + 10.0)^2} = \frac{400}{400} = 1.00,$$

     cutting the local relaxation speed in half ($1 / (1 + 1.00) = 0.50$)!
   - Near turn-on ($x = 0$): $\mathcal{R}(0) = 40.0 / 10.0 = 4.00$, creating a $5$-fold initial response slowdown ($1 / 5.00 = 0.20$)!

## Regimes, model breakdown and biosafety/non-clinical scope

Exponential resource-decay ODEs capture early-to-mid batch TX-TL trajectories cleanly, yet fail when translating parameters directly into living cells:
- **Byproduct poisoning vs. simple substrate depletion:** Inorganic phosphate accumulation and pH drift in batch extracts cause nonlinear sharp synthesis arrest rather than smooth exponential decay.
- **Absence of growth-rate feedback and dilution:** Circuits that appear stable in batch TX-TL (where $\gamma_p = 0$) can fail or lose bistability in vivo once cell division dilutes repressors and ribosomal burden slows host growth (Module 7); conversely, batch TX-TL cannot sustain long-duration limit-cycle oscillations without continuous microfluidic exchange!
- **Active proteolysis on bound complexes:** If cellular proteases degrade bound complexes $C$ differently from free $x$, retroactivity shifts steady-state concentrations in addition to transient timing.

All TX-TL rates, yields, and retroactivity parameters in this module are strictly benign `synthetic-original` teaching models. This content is unreviewed, formative-only, non-clinical, and non-GMP, with zero wet-lab extract preparation recipes or biosafety authorization.
