# Polymer degradation by chain scission: molecular weight, mass loss and erosion mode

The lesson on hydrogel degradation described mass loss as a first-order process. That is a useful summary of what a balance reads, but it hides what happens inside the material. A polymer does not lose mass when a bond breaks; it loses mass only when the pieces are small enough to dissolve and leave. Long before that, every break shortens a chain, and the properties that depend on chain length, such as strength and toughness, change first. This lesson models random chain scission, computes how the average molar mass falls and when mass loss begins, and uses a critical thickness to decide whether a device degrades throughout or from its surface. All rate constants and sizes are synthetic and chosen for round numbers, not measured on any real polymer.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the fraction of bonds cleaved and the number-average molar mass for random chain scission.
2. Estimate when chains become small enough to dissolve and the mass remaining under a lag model.
3. Classify erosion as bulk or surface using a critical thickness and evaluate which measurements show degradation.

## Random chain-scission ester-bond kinetics versus autocatalytic decay

### Non-autocatalytic random hydrolysis

Suppose every ester bond in the polymer backbone is cleaved independently by water with a first-order rate constant $k$ per bond ($d(1 - p)/dt = -k(1 - p)$). Integrating from $p(0) = 0$ gives the fraction of bonds cleaved at time $t$:

$$p(t) = 1 - e^{-k t}$$

Let $N(t) = 1/M_n(t)$ denote the moles of polymer chains per unit mass, and let $1/M_u$ be the total moles of repeat-unit bonds per unit mass. Because every chain scission creates exactly one additional chain, $N(t) = N(0) + p(t)/M_u$, yielding the exact random-scission law and its small-$p$ ($kt \ll 1$) linear reciprocal form:

$$\frac{1}{M_n(t)} = \frac{1}{M_{n,0}} + \frac{p(t)}{M_u} = \frac{1}{M_{n,0}} + \frac{1 - e^{-k t}}{M_u} \approx \frac{1}{M_{n,0}} + k_h t, \qquad k_h = \frac{k}{M_u}$$

where $M_{n,0}$ is the starting number-average molar mass and $M_u$ is the molar mass of the repeat unit. **Synthetic values:** $M_{n,0} = 100\text{ kDa}$, $M_u = 72\text{ g/mol}$ (so a chain has about $1,389$ bonds) and $k = 0.0002\text{ day}^{-1}$. After $28\text{ days}$ p = **0.56%** and $M_n =$ **11.4 kDa**; after $56\text{ days}$ p = 1.11% and $M_n =$ 6.1 kDa. Breaking about one bond in 179 has already cut the average chain length by 89%, because every break splits a long chain in two. Strength, toughness and the ability to hold a suture depend on chain length, so they can be lost while the device looks and weighs the same.

### Autocatalytic (acid-catalyzed) exponential decay

In thicker aliphatic polyesters (such as poly(lactic-co-glycolic acid) analogs), each ester cleavage generates one carboxylic acid end group ($[\text{COOH}] \propto N(t) = 1/M_n(t)$). When acidic oligomers cannot diffuse out rapidly enough, trapped protons catalyze further hydrolysis so the chain-scission rate becomes proportional to the current chain-end concentration: $dN/dt = k_{\text{auto}} N$. Integrating gives exponential decay of number-average molar mass rather than linear growth of $1/M_n$:

$$\frac{d}{dt}\left(\frac{1}{M_n}\right) = k_{\text{auto}}\left(\frac{1}{M_n}\right) \quad \Longrightarrow \quad M_n(t) = M_{n,0} e^{-k_{\text{auto}} t}, \qquad \ln\!\left(\frac{M_n(t)}{M_{n,0}}\right) = -k_{\text{auto}} t$$

Plotting $1/M_n(t)$ versus $t$ (linear for non-autocatalytic random scission) alongside $\ln M_n(t)$ versus $t$ (linear for autocatalytic hydrolysis) distinguishes the two kinetic regimes from size-exclusion chromatography time courses.

## From molecular weight to mass loss: critical molecular weight $M_c$

Mass is lost only when cleaved oligomers fall below a solubility threshold $M_c$ and diffuse out of the matrix. Under non-autocatalytic random scission, the fraction of bonds cleaved at mass-loss onset and the onset time $t_c$ are:

$$p_{\text{crit}} = M_u\left(\frac{1}{M_c} - \frac{1}{M_{n,0}}\right), \qquad t_{c,\text{rand}} = -\frac{1}{k}\ln\!\left(1 - p_{\text{crit}}\right) \approx \frac{M_u}{k}\left(\frac{1}{M_c} - \frac{1}{M_{n,0}}\right)$$

Under autocatalytic exponential decay, setting $M_n(t_c) = M_c$ gives instead:

$$t_{c,\text{auto}} = \frac{1}{k_{\text{auto}}}\ln\!\left(\frac{M_{n,0}}{M_c}\right)$$

Take our synthetic non-autocatalytic baseline ($M_{n,0} = 100\text{ kDa}$, $M_u = 72\text{ g/mol}$, $k = 0.0002\text{ day}^{-1}$) with critical molar mass $M_c = 5\text{ kDa}$. The fraction of bonds that must be cleaved is $p_{\text{crit}} = 72 \times (1/5000 - 1/100000) = 0.0137$, which takes $t_c = -\ln(1 - p_{\text{crit}})/k =$ **68.9 days**. Until then the mass is essentially unchanged. A simple **lag model** then lets the mass fall first-order with a rate $k_m = 0.02\text{ day}^{-1}$:

$$\frac{M(t)}{M_0} = \begin{cases} 1, & t \le t_c \\ e^{-k_m (t - t_c)}, & t > t_c \end{cases}$$

so 53.7% remains at day 100 and half the mass is gone at $t_c + \ln 2 / k_m =$ 103.5 days. A balance reading at day 60 would show $100\%$ of the mass remaining, and the chains would already be 18 times shorter. By contrast, a thick autocatalytic synthetic polyester ($M_{n,0} = 80.0\text{ kDa}$, $M_c = 5.00\text{ kDa}$, $k_{\text{auto}} = 0.0450\text{ day}^{-1}$) drops to $20.7\text{ kDa}$ by day 30 and hits mass-loss onset at $t_{c,\text{auto}} = \ln(16)/0.0450 = 61.6\text{ days}$, with interior hollowing where acid accumulates. A design for mechanical support must therefore track a chain-length or mechanical measurement, not mass alone.

## Bulk or surface erosion?

The simple picture of the earlier lesson can be made quantitative with a time-scale comparison. Water and oligomers cross a thickness $L$ in about $\tau_D = L^2/D$, while a bond reacts in about $1/k$. If $\tau_D$ is much shorter than $1/k$, water saturates the device before many bonds have broken and degradation takes place throughout (**bulk erosion**); if $\tau_D$ is much longer, bonds break in a surface layer before water penetrates (**surface erosion**). Setting $\tau_D = 1/k$ gives a critical thickness:

$$L_c = \sqrt{\frac{D}{k}}$$

With a synthetic effective diffusion coefficient $D = 0.009\text{ mm}^2/\text{day}$, $L_c = \sqrt{0.009/0.0002} =$ **6.7 mm**. A $1\text{ mm}$ wall has τ_D = 111 days against 1/k = 5,000 days (τ_D k = 0.02), so it degrades in bulk; a $10\text{ mm}$ block has τ_D = 11,111 days (τ_D k = 2.2) and degrades more from the surface inward. The heuristic ignores a real complication: in thick polyester devices, acidic end groups can be trapped inside and speed up degradation there, so the interior can degrade faster than the surface.

### Quantitative polymer-degradation kinetics trade-off table

| Degradation regime | Governing $M_n(t)$ law | Linear diagnostic plot | Onset time $t_c$ to $M_c$ | Spatial profile & primary hazard |
| --- | --- | --- | --- | --- |
| Non-autocatalytic random bulk scission | $1/M_n(t) = 1/M_{n,0} + (1 - e^{-kt})/M_u$ | $1/M_n$ vs. $t$ (small $p$) | $-\frac{1}{k}\ln[1 - M_u(1/M_c - 1/M_{n,0})]$ | Uniform chain shortening; mechanical failure long before mass loss |
| Autocatalytic bulk hydrolysis | $M_n(t) = M_{n,0} e^{-k_{\text{auto}} t}$ | $\ln M_n$ vs. $t$ | $\frac{1}{k_{\text{auto}}}\ln(M_{n,0}/M_c)$ | Core acid trapping causes inside-out hollowing and sudden late collapse |
| Surface erosion ($\tau_D k \gg 1$) | Cleavage confined to outer shell $\sim L_c$ | Remaining radius/thickness vs. $t$ | Immediate mass loss from outer face | Predictable linear shrinkage; intact core mechanics until geometry thins |
| Enzymatic surface/matrix cleavage | Rate limited by enzyme access and $[E]$ | Mass/modulus vs. enzyme exposure | Controlled by pore size & substrate affinity | Spatially heterogeneous resorption driven by local cell infiltration |

## Which measurements show degradation?

- **Molar mass** (by size-exclusion chromatography) shows scission directly and early.
- **Mass** shows loss of soluble fragments and lags.
- **Mechanical properties** show the loss of function, often between the two.
- **Medium pH and degradation products** show what the surroundings receive.

No single measurement tells the whole story, and rate constants measured in buffer at 37 °C are starting estimates for a tissue where enzymes and cells may speed degradation. When specimens are tested, the independent unit is the specimen, not the repeated measurements on it.

## Common mistakes

- Reading unchanged mass as unchanged material.
- Equating the fraction of bonds cleaved with the fraction of mass lost.
- Using the weight-average where the number-average is needed in the scission formula.
- Applying a rate constant per day to a time in weeks without converting.
- Assuming that a thick device degrades from its surface because a thin one degrades in bulk.
- Treating a rate measured in buffer as the rate in tissue.

## Worked example

**Problem.** A synthetic polymer has Mn0 = 60 kDa, M_u = 58 g/mol and k = 0.0004 per day, and chains dissolve below 4 kDa. Find Mn at day 30 and the time at which mass loss begins.

**Step 1: bonds cleaved at day 30.** p = 1 − e^(−0.0004 × 30) = 1.19%.

**Step 2: molar mass.** 1/Mn = 1/60000 + 0.0119/58, so Mn = 4498 g/mol (4.5 kDa), a fall of 93%.

**Step 3: onset of mass loss.** p_crit = 58 × (1/4000 − 1/60000) = 0.01353, so t_c = −ln(1 − 0.01353)/0.0004 = 34.1 days.

**Step 4: reading the result.** Chain length has already fallen by 93% at day 30, yet no mass has been lost; mass loss begins at about day 34.

## Limits of this lesson

All numbers are synthetic. Random scission with a single rate constant is a first model. Real polymers have crystalline regions that degrade more slowly, rate constants that change as acid accumulates, end-group effects, and enzymatic degradation in tissue. The critical-thickness argument is a heuristic. Nothing here is evidence about the degradation of any real polymer or implant.
