# Mechanistic Target Occupancy, Non-Specific Binding, and Kinetic Decoupling

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. Free-Drug Hypothesis and Equilibrium Target Occupancy

In preclinical cellular and biochemical assays, pharmacological modulation is driven by the unbound (free) ligand concentration $C_u = f_{u,\text{assay}} C_{\text{total}}$, not by nominal total added concentration $C_{\text{total}}$. Under reversible 1:1 mass-action equilibrium with dissociation constant $K_D$ and negligible receptor depletion ($[R]_T \ll K_D$), fractional target occupancy $\theta \in [0, 1)$ obeys the Langmuir–Hill hyperbola:

$$\theta(C_u) = \frac{[RL]}{[R]_T} = \frac{C_u}{C_u + K_D} = \frac{1}{1 + K_D / C_u}.$$

Notice the steepness constraint of reversible occupancy: moving from $\theta = 0.10$ ($C_u = K_D / 9$) to $\theta = 0.90$ ($C_u = 9 K_D$) requires an $81$-fold span in free concentration, and reaching $\theta = 0.99$ requires $C_u = 99 K_D$. Furthermore, when two assays differ in serum albumin concentration ($10\%$ fetal bovine serum vs. serum-free buffer), shifting $f_{u,\text{assay}}$ from $1.00$ to $0.050$ shifts the nominal total $\text{EC}_{50,\text{total}} = K_D / f_{u,\text{assay}}$ upward by $20$-fold even though intrinsic $K_D$ and cellular free potency $C_u$ remain completely unchanged!

## 2. Dynamic Non-Equilibrium Occupancy and Slow-Off Residence Time

When free ligand concentration in a washout or microfluidic perfusion experiment decays exponentially as $C_u(t) = C_{u,0} e^{-k_e t}$ (for example, media exchange or depletion at rate $k_e$), equilibrium $\theta(C_u(t))$ holds only if dissociation is much faster than concentration decay ($k_{\text{off}} \gg k_e$). Solving the exact kinetic occupancy ODE

$$\frac{d\theta}{dt} = k_{\text{on}}\,C_u(t)\,(1 - \theta) - k_{\text{off}}\,\theta$$

shows that when $k_{\text{off}} \ll k_e$ (long residence time $\tau = 1/k_{\text{off}}$ after transient washout), target occupancy persists long after free ligand vanishes from the medium, decaying as $\theta(t) \approx \theta_0 e^{-k_{\text{off}}(t - t_0)}$ (kinetic hysteresis / counterclockwise occupancy–concentration loop). Conversely, rapid target protein resynthesis or degradation at turnover rate $k_{\text{syn}} = k_{\text{deg}} [R]_T$ caps effective occupancy duration because newly synthesized unliganded target dilutes bound complexes at effective rate $k_{\text{eff}} = k_{\text{off}} + k_{\text{deg}}$.

## 3. Assay Mass-Balance Coupling with Target Depletion

When a high-abundance cellular target $[R]_T$ approaches or exceeds $K_D$ inside a closed microplate well, total added concentration $C_{\text{total}}$ partitions across free ligand $C_u$, non-specifically bound ligand ($C_{\text{NSB}} = \alpha_{\text{NSB}} C_u$), and specifically target-bound ligand ($[R]_T \theta$):

$$C_{\text{total}} = C_u\,(1 + \alpha_{\text{NSB}}) + [R]_T\,\frac{C_u}{C_u + K_D}.$$

Treating $C_{\text{total}}$ as $C_u$ in dense cell lysates or high-receptor-density membrane preparations severely underestimates true intrinsic affinity.

## 4. Worked Example: Synthetic Serum-Shift and Kinetic Washout Occupancy

Consider a synthetic receptor antagonist with intrinsic $K_D = 4.00\text{ nM}$ ($k_{\text{on}} = 2.50 \times 10^5\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 1.00 \times 10^{-3}\text{ s}^{-1}$):
1. **Free vs. serum-shifted nominal occupancy:** At $C_u = 16.0\text{ nM}$, equilibrium occupancy is
   $$\theta = \frac{16.0}{16.0 + 4.00} = 0.800 \quad (80.0\%).$$
   In assay medium containing serum where $f_{u,\text{assay}} = 0.080$, achieving $C_u = 16.0\text{ nM}$ requires nominal total concentration $C_{\text{total}} = 16.0 / 0.080 = 200\text{ nM}$.
2. **Post-washout decay with target turnover:** Following complete medium washout ($C_u = 0$ for $t > 0$) starting from $\theta_0 = 0.800$, if intrinsic target protein degradation rate is $k_{\text{deg}} = 2.50 \times 10^{-4}\text{ s}^{-1}$, the effective occupancy decay rate is $k_{\text{eff}} = k_{\text{off}} + k_{\text{deg}} = 1.25 \times 10^{-3}\text{ s}^{-1}$. At $t = 1000\text{ s}$, occupancy drops to
   $$\theta(1000\text{ s}) = 0.800\,\exp(-1.25 \times 10^{-3} \times 1000) = 0.800\,e^{-1.25} = 0.2292.$$

## 5. Model Assumptions and Scope Boundaries

The free-drug and kinetic-occupancy equations above assume well-mixed in-vitro assay compartments, intact membrane permeability for intracellular targets ($C_{u,\text{intra}} = C_{u,\text{extra}}$ in the absence of active efflux or pH trapping), and constant target synthesis rates. These calculations model preclinical target engagement only and do not establish therapeutic window, human dosing regimens, or clinical efficacy.
