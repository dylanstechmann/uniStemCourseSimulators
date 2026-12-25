# Metabolic & Ribosomal Burden: Host Growth-Rate Feedback & Proteome Allocation

## Learning aims

Early synthetic biology treated the host cell as an inexhaustible, static chassis providing constant RNA polymerase, ribosome, ATP, and amino-acid pools regardless of circuit expression level. In reality, expressing heterologous synthetic circuits diverts finite cellular ribosomes and metabolic precursors away from endogenous biomass synthesis, slowing host specific growth rate $g$. Because growth rate in turn sets protein dilution ($\gamma_p = \gamma_{\mathrm{deg}} + g$) and global synthesis capacity, host physiology and synthetic circuits form a **bidirectional closed feedback loop**. In this module we derive the Scott-Hwa linear proteome-partitioning growth-rate feedback law $g(c) = g_0 / (1 + b c)$, solve the exact volumetric productivity optimum under burden, quantify unintended resource-competition crosstalk between nominally independent synthetic genes, and diagnose growth-rate feedback runaway and bistability.

## Proteome partitioning and the cost of heterologous expression

In exponentially growing microbes, the total active proteome (excluding a fixed core housekeeping sector $\phi_Q$) divides into three competing mass fractions constrained by a fixed ceiling $\phi_{\max} = 1 - \phi_Q$:
1. **Ribosomal sector ($\phi_R$):** translates all cellular proteins; total translation flux supports specific growth rate $g = \kappa_t \phi_R$ (where $\kappa_t$ is translational elongation efficiency).
2. **Metabolic/catabolic sector ($\phi_E$):** imports and processes nutrients to feed amino-acid synthesis, sustaining growth rate $g = \kappa_n \phi_E$ (where $\kappa_n$ is nutrient quality).
3. **Heterologous synthetic sector ($\phi_{\mathrm{het}}$):** non-growth-supporting synthetic reporters, repressors, or pathway enzymes.

Because $\phi_R + \phi_E + \phi_{\mathrm{het}} = \phi_{\max}$ is conserved, forcing the cell to allocate fraction $\phi_{\mathrm{het}}$ of its proteome to a synthetic circuit compresses the remaining growth-supporting proteome fraction $(\phi_R + \phi_E)$ linearly!

## Derivation: Growth-rate feedback law, productivity optimum, and resource crosstalk

### 1. Proteome allocation and the rational burden growth law

In balanced growth without heterologous load ($\phi_{\mathrm{het}} = 0$), matching translational and metabolic flux gives $g_0 = \kappa_t \phi_{R,0} = \kappa_n \phi_{E,0}$, so $\phi_{R,0} + \phi_{E,0} = g_0(\kappa_t^{-1} + \kappa_n^{-1}) = \phi_{\max}$. When heterologous expression occupies fraction $\phi_{\mathrm{het}} \in [0, \phi_{\max})$ of total proteome (or normalized share $\tilde{\phi}_{\mathrm{het}} = \phi_{\mathrm{het}} / \phi_{\max} \in [0, 1)$), the remaining budget yields the linear Scott-Hwa growth-rate trade-off:

$$g = g_0\big(1 - \tilde{\phi}_{\mathrm{het}}\big).$$

Now link $\tilde{\phi}_{\mathrm{het}}$ directly to synthetic circuit **translational demand index** $c \ge 0$ (proportional to plasmid copy number $\times$ promoter PoPS $\times$ RBS affinity) competing against the host's endogenous mRNA pool (normalized to $1$) with burden sensitivity coefficient $b > 0$. By competitive ribosome binding:

$$\begin{aligned}
\tilde{\phi}_{\mathrm{het}}(c) &= \frac{b c}{1 + b c}, \\
1 - \tilde{\phi}_{\mathrm{het}}(c) &= \frac{1}{1 + b c}, \\
g(c) &= \frac{g_0}{1 + b c}.
\end{aligned}$$

Notice the exact inverse-linear rational form $g(c) = g_0 / (1 + b c)$! Every unit of dimensionless load $u = b c$ cuts host growth rate by factor $1 / (1 + u)$ and imposes an exact **relative fitness cost (selective disadvantage)** relative to an unburdened plasmid-free or mutated host cell:

$$s(c) = \frac{g_0 - g(c)}{g_0} = 1 - \frac{1}{1 + b c} = \frac{b c}{1 + b c} = \tilde{\phi}_{\mathrm{het}}(c).$$

### 2. Exact volumetric productivity optimum ($b c = 1$)

A classic bioengineering trap is assuming that maximizing promoter and RBS strength ($c \to \infty$) maximizes steady-state heterologous protein production rate per culture volume. Compute the specific volumetric production rate $P_{\mathrm{rate}}(c)$ (proportional to heterologous proteome share $\tilde{\phi}_{\mathrm{het}}(c)$ multiplied by total cellular protein synthesis rate $g(c)$, with scaling constant $k_{\mathrm{prod}}$):

$$\begin{aligned}
P_{\mathrm{rate}}(c) &= k_{\mathrm{prod}}\,\tilde{\phi}_{\mathrm{het}}(c)\,g(c)
= k_{\mathrm{prod}}\,g_0\,\frac{b c}{(1 + b c)^2}.
\end{aligned}$$

Let $u = b c \ge 0$ and differentiate with respect to $u$:

$$\frac{d}{du}\!\left[\frac{u}{(1 + u)^2}\right] = \frac{(1 + u)^2 - 2 u (1 + u)}{(1 + u)^4} = \frac{1 - u}{(1 + u)^3} = 0 \implies u^* = b c^* = 1.$$

At the unique interior maximum $c^* = 1 / b$:
- Heterologous share equals $\tilde{\phi}_{\mathrm{het}}^* = 0.50$,
- Host growth rate drops to exactly half its unburdened value ($g(c^*) = g_0 / 2$), and
- Maximum achievable productivity is $P_{\mathrm{rate,max}} = \frac{1}{4}\,k_{\mathrm{prod}}\,g_0$!

Pushing expression demand beyond $b c = 1$ **decreases** both host growth rate AND total protein productivity (the overloaded collapse regime), while accelerating evolutionary selection against the circuit (Module 8)! Furthermore, real hosts exhibit a minimum **viability floor** $g_{\min}$ below which essential division and repair stall (`viability-collapsed` in `labs/burden-growth-feedback-synthetic.csv`).

### 3. Indirect resource-competition crosstalk between unlinked genes

Suppose two completely unlinked synthetic cassettes—Reporter $A$ (load $b c_A$) and Circuit Module $B$ (load $b c_B$)—share the same finite host ribosome pool. Because total competing translational demand is $1 + b c_A + b c_B$, the realized output flux of Reporter $A$ drops when Module $B$ is induced even though **zero** transcription factor connects $B$ to $A$:

$$\begin{aligned}
P_A(c_A, c_B) &= \frac{P_{A,\mathrm{ideal}}}{1 + b c_A + b c_B}, \\
\frac{P_A(c_A, c_B)}{P_A(c_A, 0)} &= \frac{1 + b c_A}{1 + b c_A + b c_B}.
\end{aligned}$$

On a plot of $P_A$ versus $P_B$, varying $c_B$ traces an exact **isocost line** with negative slope—a universal diagnostic signature of host-ribosome loading that can invert the logic of poorly buffered synthetic circuits!

### 4. Growth-rate feedback runaway and bistability

When a stable synthetic protein $y$ (diluted solely by growth, $\gamma_p = g(y)$) itself slows growth according to $g(y) = g_0 / (1 + y / K_g)$ while expressed at constant rate $\beta$:

$$\frac{dy}{dt} = \beta - g(y)\,y = \beta - \frac{g_0 y}{1 + y / K_g}.$$

Because the removal rate $\frac{g_0 y}{1 + y / K_g}$ saturates asymptotically at ceiling $g_0 K_g$ as $y \to \infty$, a finite steady state $y^* = \frac{\beta / g_0}{1 - \beta / (g_0 K_g)}$ exists **only if $\beta < g_0 K_g$**! Crossing $\beta \ge g_0 K_g$ triggers **growth-arrest runaway**: slower growth reduces dilution, which elevates $y$, which slows growth even further until division collapses! If $\beta(y)$ is also weakly activated (even with $n = 1$ non-cooperative positive feedback!), growth-dilution slowdown supplies extra effective nonlinearity, creating **emergent host-coupled bistability** that never appears in fixed-$\gamma$ models!

## Fully worked example

Reconcile the synthetic burden series from `labs/burden-growth-feedback-synthetic.csv` with unburdened growth rate $g_0 = 1.20\ \mathrm{h}^{-1}$, burden coefficient $b = 0.05$, and productivity scale $k_{\mathrm{prod}} = 100.0\ \mathrm{RPU}$ (so $k_{\mathrm{prod}} g_0 = 120.0\ \mathrm{RPU/h}$).

1. **Growth rate, selective cost, and productivity across $c = 0, 10, 20, 40$:**

$$\begin{aligned}
c = 0: &\quad b c = 0.00,\quad g = 1.200\ \mathrm{h}^{-1},\quad s = 0.000,\quad P_{\mathrm{rate}} = 0.00\ \mathrm{RPU/h}, \\
c = 10: &\quad b c = 0.50,\quad g = \frac{1.20}{1.50} = 0.800\ \mathrm{h}^{-1},\quad s = \frac{0.50}{1.50} = 0.3333,\quad P_{\mathrm{rate}} = 120.0\frac{0.50}{2.25} = 26.67\ \mathrm{RPU/h}, \\
c = 20: &\quad b c = 1.00,\quad g = \frac{1.20}{2.00} = 0.600\ \mathrm{h}^{-1},\quad s = 0.5000,\quad P_{\mathrm{rate}} = 120.0\frac{1.00}{4.00} = 30.00\ \mathrm{RPU/h}, \\
c = 40: &\quad b c = 2.00,\quad g = \frac{1.20}{3.00} = 0.400\ \mathrm{h}^{-1},\quad s = \frac{2.00}{3.00} = 0.6667,\quad P_{\mathrm{rate}} = 120.0\frac{2.00}{9.00} = 26.67\ \mathrm{RPU/h}.
\end{aligned}$$

   Observe the exact productivity peak at $c^* = 1 / 0.05 = 20.0$ ($30.00\ \mathrm{RPU/h}$)! Doubling expression demand from $c = 20$ to $c = 40$ cuts growth rate by a third and drops productivity back down to $26.67\ \mathrm{RPU/h}$.

2. **Indirect ribosome-competition crosstalk:**
   Reporter $A$ has load $b c_A = 0.25$ and baseline output $100.0\ \mathrm{RPU}$ when Module $B$ is OFF ($c_B = 0$). Inducing Module $B$ to load $b c_B = 0.50$ reduces Reporter $A$ purely through shared ribosome competition to:

$$P_A = 100.0 \times \frac{1 + 0.25}{1 + 0.25 + 0.50} = 100.0 \times \frac{1.25}{1.75} = 71.43\ \mathrm{RPU}\ (-28.57\%).$$

3. **Growth-arrest runaway threshold:**
   If a constitutive burden protein has $g_0 = 1.20\ \mathrm{h}^{-1}$ and $K_g = 50.0\ \mathrm{nM}$, the runaway ceiling is $g_0 K_g = 60.0\ \mathrm{nM/h}$. At $\beta = 36.0\ \mathrm{nM/h}$ ($60\%$ of ceiling), steady state stays bounded at $y^* = (36/1.20)/(1 - 0.60) = 30.0 / 0.40 = 75.0\ \mathrm{nM}$, whereas pushing $\beta \ge 60.0\ \mathrm{nM/h}$ eliminates the finite steady state completely!

## Regimes, model breakdown and biosafety/non-clinical scope

The linear proteome-partitioning model $g(c) = g_0 / (1 + b c)$ accurately predicts steady-state exponential bacterial burden for benign cytosolic proteins up to moderate loads ($s \lesssim 0.60$). It breaks down when:
- **Specific metabolic toxicity or intermediate accumulation** (rather than generic ribosome competition) damages membranes or depletes cofactors, causing steep threshold collapse well before $b c = 1$.
- **Stringent response and stress regulons** trigger nonlinear transcriptional reprogramming at low growth rates, shifting effective $b$ and $g_0$.
- **Dynamic batch depletion** alters nutrient quality $\kappa_n(t)$ continuously rather than holding $g_0$ constant.

All host growth parameters, burden indices, and productivity curves in this module are strictly benign `synthetic-original` teaching models. This content is unreviewed, formative-only, non-clinical, and non-GMP, with zero wet-lab instructions or biosafety authorization.
