# Cumulative Synthesis: End-to-End Parts, Transfer Function, Burden, Drift & Escape Coupling

## Learning aims

Throughout this course we modeled individual scales of synthetic biology—from promoter/RBS parts (Module 1) and Hill transfer functions (Module 2) to host ribosomal burden (Module 7), plasmid evolutionary drift (Module 8), and layered biocontainment reliability (Module 12). Yet in any real bioengineering chassis, turning a single molecular knob—such as strengthening a ribosome binding site ($k_{\mathrm{RBS}}$) to achieve tighter repression—sends coupled nonlinear ripples through *every* downstream layer simultaneously! Stronger translation raises repressor concentration and sharpens gate repression, YET increases ribosomal load $c$, slows host growth $g(c)$, can push volumetric productivity *past* its interior optimum ($b c = 1$), accelerates mutant takeover (shrinking $T_{50}$), and alters total cumulative escape trials across a fermentation batch. In this cumulative synthesis module we couple all five layers into one analytical chain, derive exact multi-scale logarithmic elasticities, and demonstrate why local linear intuition fails catastrophically across nonlinear host optima.

## End-to-end coupled synthetic circuit-host architecture

Consider a single tunable design variable—the dimensionless **heterologous expression load index** $c > 0$ (proportional to plasmid copy number $N_c \times$ promoter $\mathrm{PoPS} \times$ RBS initiation rate $k_{\mathrm{RBS}}$)—driving an upstream synthetic repressor cassette whose output controls a benign downstream fluorescent reporter inverter `INV_syn`:

1. **Parts-to-repressor scaling (Layer 1 — Module 1):**
   Below saturation, repressor steady-state concentration scales proportionally with expression demand $c$:

$$R(c) = \kappa_R\,c.$$

2. **Hill transfer repression (Layer 2 — Module 2):**
   Repressor $R(c)$ inhibits a dimeric ($n = 2$, threshold $K$, maximal rate $V_{\max}$, idealized zero-leak limit for analytical clarity) downstream reporter promoter:

$$y(c) = \frac{V_{\max}\,K^2}{K^2 + R(c)^2} = \frac{V_{\max}}{1 + (\kappa_R c / K)^2}.$$

3. **Host ribosomal burden and volumetric productivity (Layer 3 — Module 7):**
   Simultaneously, expressing the circuit imposes dimensionless ribosomal load $u = b c$, reducing host specific growth rate $g(c)$ and shaping volumetric heterologous productivity $P_{\mathrm{rate}}(c)$:

$$\begin{aligned}
g(c) &= \frac{g_0}{1 + b c}, \qquad s(c) = \frac{b c}{1 + b c}, \\
P_{\mathrm{rate}}(c) &= k_{\mathrm{prod}}\,g_0\,\frac{b c}{(1 + b c)^2}.
\end{aligned}$$

4. **Evolutionary circuit half-life (Layer 4 — Module 8):**
   The burden-induced selective cost $s(c)$ sets the generational half-life $T_{50}(c)$ before broken mutants (initial fraction $f_0$) reach $50\%$ of the population:

$$T_{50}(c) = \frac{\ln\!\big((1 - f_0) / f_0\big)}{s(c)} = \left(1 + \frac{1}{b c}\right)\ln\!\left(\frac{1 - f_0}{f_0}\right).$$

5. **Containment reliability over cumulative operational cells (Layer 5 — Module 12):**
   Running a culture through $N_{\mathrm{tot}}$ viable cells under layered containment with effective escape probability $p_{\mathrm{eff}}$ (accounting for any common-mode floor $p_{\mathrm{cm}}$) gives cumulative escape probability $P_{\mathrm{esc}} = 1 - \exp(-N_{\mathrm{tot}} p_{\mathrm{eff}})$. Worse still, if excessive circuit burden triggers stress-induced mutagenesis or selective pressure against leaky containment modules, effective $p_{\mathrm{eff}}$ increases alongside declining $T_{50}$!

## Derivation: Multi-scale logarithmic elasticities and nonlinear peak-crossing breakdown

To diagnose how a small fractional tweak in RBS/expression demand ($\delta c / c$) propagates into every circuit and host performance metric simultaneously, compute the exact **logarithmic elasticity** $\mathcal{E}_c^{Z} = \frac{\partial \ln Z}{\partial \ln c} = \frac{c}{Z}\frac{dZ}{dc}$ for each layer!

Let $u = b c > 0$ denote dimensionless host burden and $\theta_{\mathrm{occ}} = \frac{R^2}{K^2 + R^2} \in (0, 1)$ denote repressor operator occupancy:

$$\begin{aligned}
\mathcal{E}_c^{y} &= \frac{\partial \ln y}{\partial \ln R}\cdot\frac{\partial \ln R}{\partial \ln c} = -2\,\theta_{\mathrm{occ}}, \\
\mathcal{E}_c^{g} &= -\frac{b c}{1 + b c} = -\frac{u}{1 + u} = -s(c), \\
\mathcal{E}_c^{s} &= \frac{1}{1 + b c} = \frac{1}{1 + u}, \\
\mathcal{E}_c^{T_{50}} &= -\mathcal{E}_c^{s} = -\frac{1}{1 + u}, \\
\mathcal{E}_c^{P_{\mathrm{rate}}} &= \mathcal{E}_c^{s} + \mathcal{E}_c^{g} = \frac{1 - u}{1 + u}.
\end{aligned}$$

Examine the rich engineering trade-offs revealed by these five exact closed-form elasticities:
1. **Unavoidable Pareto front between repression tightness and evolutionary longevity:** $\mathcal{E}_c^{y} < 0$ (stronger repression) and $\mathcal{E}_c^{T_{50}} < 0$ (shorter evolutionary survival) move in opposite desirability directions for *every* $c > 0$! Tightening a weak promoter by increasing $c$ always spends evolutionary lifetime $T_{50}$ unless you instead tighten molecular binding affinity ($K$) without raising protein mass!
2. **Sign reversal of productivity elasticity at $u = 1$:** For $u < 1$, $\mathcal{E}_c^{P_{\mathrm{rate}}} = (1 - u)/(1 + u) > 0$, so small increases in RBS strength raise productivity; at $u = 1$, $\mathcal{E}_c^{P_{\mathrm{rate}}} = 0$; for $u > 1$, $\mathcal{E}_c^{P_{\mathrm{rate}}} < 0$! Consequently, **linear elasticity extrapolation from $u_0 < 1$ fails completely whenever a finite RBS upgrade jumps across $u = 1$**!
3. **Asymptotic burden saturation vs. absolute growth loss:** At small burden ($u \ll 1$), $\mathcal{E}_c^{T_{50}} \approx -1$ (doubling $c$ nearly halves evolutionary lifetime $T_{50}$!), whereas $\mathcal{E}_c^{g} \approx -u$ looks deceptively gentle—explaining why a modest-looking $10\% \to 20\%$ growth penalty cuts evolutionary lifetime by a full factor of $2$!

## Fully worked example

Trace a finite **$4\times$ RBS upgrade** from baseline $c_0 = 10.0$ to upgraded $c_1 = 40.0$ on a synthetic coupled system with $\kappa_R = 2.0\ \mathrm{nM}$ per load unit, $K = 20.0\ \mathrm{nM}$, $V_{\max} = 100.0\ \mathrm{RPU}$, $g_0 = 1.20\ \mathrm{h}^{-1}$, $b = 0.05$, $k_{\mathrm{prod}} = 100.0\ \mathrm{RPU}$, and $f_0 = 0.001$ ($\ln(999) = 6.9068$).

1. **Baseline state ($c_0 = 10.0$, $u_0 = b c_0 = 0.500$, $R_0 = 20.0\ \mathrm{nM}$):**

$$\begin{aligned}
\theta_{\mathrm{occ},0} &= \frac{20.0^2}{20.0^2 + 20.0^2} = 0.500, \qquad y_0 = 100.0 \times 0.500 = 50.00\ \mathrm{RPU}, \\
g_0^{\prime} &= \frac{1.20}{1.50} = 0.800\ \mathrm{h}^{-1}, \qquad s_0 = \frac{0.50}{1.50} = 0.3333, \\
P_{\mathrm{rate},0} &= 120.0 \times \frac{0.50}{1.50^2} = 26.67\ \mathrm{RPU/h}, \\
T_{50,0} &= \frac{6.9068}{1/3} = 20.72\ \text{generations}.
\end{aligned}$$

   At $c_0 = 10.0$, the local logarithmic elasticities are $\mathcal{E}_c^{y} = -1.000$, $\mathcal{E}_c^{g} = -0.3333$, $\mathcal{E}_c^{T_{50}} = -0.6667$, and $\mathcal{E}_c^{P_{\mathrm{rate}}} = (1 - 0.50)/(1 + 0.50) = +0.3333$. A naive linear extrapolation of $+0.3333$ across a $+300\%$ jump in $c$ would falsely predict a $+100\%$ surge in productivity (to $53.33\ \mathrm{RPU/h}$)!

2. **Upgraded $4\times$ RBS state ($c_1 = 40.0$, $u_1 = b c_1 = 2.000$, $R_1 = 80.0\ \mathrm{nM}$):**

$$\begin{aligned}
y_1 &= 100.0 \times \frac{20.0^2}{20.0^2 + 80.0^2} = 100.0 \times \frac{400}{6{,}800} = 5.882\ \mathrm{RPU}\ (8.50\times\ \text{tighter repression!}), \\
g_1 &= \frac{1.20}{3.00} = 0.400\ \mathrm{h}^{-1}\ (-50.0\%\ \text{growth loss}), \\
s_1 &= \frac{2.00}{3.00} = 0.6667\ (2.00\times\ \text{selective cost!}), \\
P_{\mathrm{rate},1} &= 120.0 \times \frac{2.00}{3.00^2} = 26.67\ \mathrm{RPU/h}\ (0.0\%\ \text{net productivity gain!}), \\
T_{50,1} &= \frac{6.9068}{2/3} = 10.36\ \text{generations}\ (-50.0\%\ \text{evolutionary lifetime!}).
\end{aligned}$$

   Because the $4\times$ RBS jump leaped cleanly across the $u^* = 1.0$ ($c^* = 20.0$) peak from $u_0 = 0.50$ to its exact mirror point $u_1 = 2.00$ ($0.50 / 1.50^2 = 2.00 / 3.00^2 = 2/9$!), productivity returned to the exact same $26.67\ \mathrm{RPU/h}$ while host growth and evolutionary lifetime $T_{50}$ were cut in half! A vastly superior engineering solution would hold $c = 10.0$ (or lower $c$ to $5.0$) and instead tighten operator affinity $K$ from $20\ \mathrm{nM}$ to $5\ \mathrm{nM}$—delivering identical $y = 5.882\ \mathrm{RPU}$ repression with ZERO additional ribosomal burden!

## Regimes, model breakdown and biosafety/non-clinical scope

End-to-end deterministic coupling clarifies why single-part optimization fails at the systems level, yet every inter-layer link carries simplifying assumptions: linear scaling $R(c) = \kappa_R c$ neglects translational saturation and dilution-rate feedback ($R \propto c / g(c)$ actually rises superlinearly as growth slows, creating even sharper burden feedback!); deterministic $T_{50}$ neglects Luria-Delbrück stochastic jackpot mutations; and independent containment escape probabilities assume no stress-induced mutation elevation under high burden.

All coupled part strengths, burden indices, evolutionary lifetimes, and containment figures in this synthesis are strictly benign `synthetic-original` teaching models. This package is unreviewed, formative-only, non-clinical, and non-GMP, and confers zero wet-lab, manufacturing, or biosafety authorization.
