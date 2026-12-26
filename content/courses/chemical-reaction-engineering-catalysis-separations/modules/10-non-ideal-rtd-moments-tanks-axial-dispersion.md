# Non-Ideal Residence Time Distributions (RTD): Moments, Tanks-in-Series & Axial Dispersion Peclet Models

## Learning aims

Real packed beds, trickle beds, stirred tanks, and fluidized beds almost never exhibit pure plug flow (PFR) or pure perfect mixing (CSTR). Baffle wakes trap stagnant **dead zones**, cracked catalyst packings or wall-void pathways create fast **bypass channeling**, and turbulent eddies induce **axial backmixing** that smears concentration fronts backward against bulk flow. Measuring an inert tracer pulse at the reactor outlet yields the **Residence Time Distribution (RTD)** $E(t)$—a direct hydrodynamic fingerprint that quantifies non-ideal mixing without opening the vessel. This module derives exact moment diagnostics ($t_m$, $\sigma^2$, $\sigma_\theta^2$) and dead-volume detection ($t_m < \tau = V/Q$), maps experimental RTD variance onto both the **Tanks-in-Series (TIS)** model ($N = 1/\sigma_\theta^2$) and the **closed–closed vs. open–open axial dispersion Peclet ($\mathrm{Pe}$) models**, calculates first-order non-ideal conversion shortfalls relative to ideal plug flow, and distinguishes macromixing bounds (**segregation** vs. **maximum mixedness**) for nonlinear reaction orders ($n \neq 1$).

## Experimental RTD functions and moment bookkeeping

Injecting an instantaneous Dirac pulse of inert non-adsorbing tracer mass $M_{\mathrm{tr}}$ into a steady constant-density reactor inlet ($t = 0$) and recording outlet tracer concentration $C(t)$ defines the **exit-age probability density function** $E(t)$ ($\mathrm{s^{-1}}$) and the **cumulative residence time distribution** $F(t)$ (equivalently measured directly from a unit step-change tracer test $C_{\mathrm{step}}(t)/C_0$):

$$
E(t) = \frac{C(t)}{\int_0^\infty C(t')\,dt'}, \qquad F(t) = \int_0^t E(t')\,dt', \qquad \int_0^\infty E(t)\,dt = 1.
$$

Two central moments summarize the RTD quantitatively:
1. **Mean residence time ($t_m$):** The first moment about the origin,
   $$
   t_m = \int_0^\infty t\,E(t)\,dt.
   $$
   In a closed, constant-density reactor with zero stagnant zones and complete tracer mass recovery ($Q\int_0^\infty C(t)\,dt = M_{\mathrm{tr}}$), $t_m$ equals the geometric space time $\tau = V / Q$ identically! Conversely, if stagnant pockets trap fluid long past the measurement window (dead volume $V_{\mathrm{dead}}$), the active flowing volume is smaller ($V_{\mathrm{act}} = Q t_m < V$), revealing the **dead-volume fraction**:
   $$
   f_{\mathrm{dead}} = \frac{V_{\mathrm{dead}}}{V} = 1 - \frac{t_m}{\tau}.
   $$
2. **Variance ($\sigma^2$) and dimensionless variance ($\sigma_\theta^2$):** The second central moment measuring age-distribution spread around $t_m$:
   $$
   \sigma^2 = \int_0^\infty (t - t_m)^2\,E(t)\,dt = \int_0^\infty t^2\,E(t)\,dt - t_m^2, \qquad \sigma_\theta^2 = \frac{\sigma^2}{t_m^2}.
   $$
   For an ideal PFR (sharp impulse $E(t) = \delta(t - \tau)$), $\sigma_\theta^2 = 0$; for an ideal CSTR (exponential decay $E(t) = \frac{1}{\tau}e^{-t/\tau}$), $\sigma_\theta^2 = 1$. Real tubular reactors typically fall in $0 < \sigma_\theta^2 < 1$, whereas reactors with severe internal bypassing plus dead-zone tailing can even exceed $\sigma_\theta^2 > 1$!

## Derivation: Tanks-in-Series, axial dispersion Peclet models, and macromixing bounds

### 1. Tanks-in-Series (TIS) model and first-order conversion

Model a non-ideal tubular reactor as a cascade of $N$ identical well-mixed CSTRs in series, each with mean residence time $t_m / N$. Convolving $N$ identical exponential CSTR distributions yields the Gamma (Erlang) exit-age density:

$$
E_{\mathrm{TIS}}(t) = \frac{N^N}{(N - 1)!\,t_m}\left(\frac{t}{t_m}\right)^{N-1}\exp\!\left(-N\,\frac{t}{t_m}\right).
$$

Evaluating the exact second central moment of the Gamma distribution yields $\sigma^2 = t_m^2 / N$, giving the remarkably clean parameter mapping:

$$
\sigma_\theta^2 = \frac{1}{N} \implies N = \frac{1}{\sigma_\theta^2} = \frac{t_m^2}{\sigma^2}.
$$

For an irreversible first-order reaction ($-r_A = k C_A$) with reactor Damköhler number $\mathrm{Da} = k t_m$, each tank attenuates concentration by $(1 + k t_m / N)^{-1}$, so $N$ tanks in series give exact conversion:

$$
X_{\mathrm{TIS}} = 1 - \left(1 + \frac{\mathrm{Da}}{N}\right)^{-N}.
$$

Verify both physical limits: at $N = 1$, $X_{\mathrm{TIS}} = \mathrm{Da}/(1 + \mathrm{Da})$ recovers the ideal CSTR; as $N \to \infty$, $(1 + \mathrm{Da}/N)^{-N} \to e^{-\mathrm{Da}}$, recovering the ideal PFR conversion $X_{\mathrm{PFR}} = 1 - e^{-\mathrm{Da}}$! Because $(1 + \mathrm{Da}/N)^{-N} > e^{-\mathrm{Da}}$ for every finite $N$, axial backmixing **always reduces** isothermal positive-order conversion below plug flow!

### 2. Axial dispersion model and Danckwerts boundary conditions

Alternatively, superimpose Fickian-like axial turbulent/eddy dispersion (effective axial dispersion coefficient $D_{ax}$, $\mathrm{m^2/s}$) onto plug flow along reactor length $L$ at interstitial velocity $u_i$:

$$
\frac{\partial C}{\partial t} + u_i \frac{\partial C}{\partial z} = D_{ax}\frac{\partial^2 C}{\partial z^2}.
$$

Non-dimensionalizing $z/L$ and $t/t_m$ introduces the **axial Peclet number** $\mathrm{Pe} = u_i L / D_{ax}$ (ratio of convective transport rate to axial dispersive backmixing rate; $\mathrm{Pe} \to \infty$ is plug flow, $\mathrm{Pe} \to 0$ is perfect mixing). Solving the variance moments depends critically on inlet and outlet boundary conditions:
- **Closed–closed vessel (Danckwerts boundary conditions — zero dispersion in narrow feed/exit pipes, dispersion active strictly inside the packed section):**
  $$
  \sigma_\theta^2 = \frac{2}{\mathrm{Pe}} - \frac{2}{\mathrm{Pe}^2}\left(1 - e^{-\mathrm{Pe}}\right).
  $$
- **Open–open vessel (dispersion extends upstream and downstream of injection/detection planes, such as inline probes inside a uniform long pipe):**
  $$
  \sigma_\theta^2 = \frac{2}{\mathrm{Pe}} + \frac{8}{\mathrm{Pe}^2}.
  $$

For weak dispersion ($\mathrm{Pe} > 50$), both boundary conditions converge to $\sigma_\theta^2 \approx 2/\mathrm{Pe}$, giving the handy equivalence $N \approx \mathrm{Pe}/2$. At moderate dispersion ($\mathrm{Pe} \approx 5$–$20$), however, closed–closed and open–open formulas diverge substantially—so misapplying open–open equations to a closed packed bed biases extracted $D_{ax}$ badly!

### 3. Segregation vs. maximum mixedness (micromixing bounds)

Does knowing $E(t)$ uniquely determine reactor conversion? **Only for linear (first-order) kinetics!** For first-order reactions, individual fluid molecules react independently of their neighbors, so the **complete segregation model** (imagining fluid travels as isolated batch globules mixing only at the exit) yields exact conversion identically equal to the opposite **maximum mixedness (Zwietering)** limit:

$$
X_{\mathrm{seg}} = \int_0^\infty X_{\mathrm{batch}}(t)\,E(t)\,dt \qquad \left(\text{exact for }n = 1\text{ regardless of micromixing!}\right).
$$

For nonlinear reaction orders ($n \neq 1$), fluid-element encounter timing (micromixing) matters:
- For **$n > 1$** (e.g., second-order bimolecular reactions), keeping concentrated reactant segregated raises average $C_A^n$, so **$X_{\mathrm{seg}} > X_{\mathrm{MM}}$** (segregation is the upper conversion bound).
- For **$0 < n < 1$** (including saturated LHHW regimes), early dilution helps, reversing the inequality to **$X_{\mathrm{MM}} > X_{\mathrm{seg}}$**!

## Fully worked example

Analyze a synthetic pulse-tracer RTD experiment on a non-ideal catalytic packed-bed module with geometric volume $V = 0.0500\ \mathrm{m^3}$ and steady volumetric flow rate $Q = 0.00100\ \mathrm{m^3/s}$ (nominal space time $\tau = V/Q = 50.0\ \mathrm{s}$). Numerical integration of the normalized outlet tracer peak yields mean residence time $t_m = 40.0\ \mathrm{s}$ and variance $\sigma^2 = 320.0\ \mathrm{s^2}$. The module runs an isothermal benign first-order reaction with $k = 0.0625\ \mathrm{s^{-1}}$ ($\mathrm{Da} = k t_m = 2.50$).

1. **Dead-volume diagnostic ($t_m$ vs. $\tau$):**
   Because $t_m = 40.0\ \mathrm{s} < \tau = 50.0\ \mathrm{s}$, $20.0\%$ of the nominal reactor volume behaves as an unaccessible stagnant dead zone:
   $$
   f_{\mathrm{dead}} = 100\left(1 - \frac{40.0}{50.0}\right) = 20.0\% \quad \left(V_{\mathrm{act}} = 0.0400\ \mathrm{m^3},\ V_{\mathrm{dead}} = 0.0100\ \mathrm{m^3}\right).
   $$

2. **Tanks-in-Series parameter $N$ and conversion $X_{\mathrm{TIS}}$:**
   - Dimensionless variance and effective tank count:
     $$
     \sigma_\theta^2 = \frac{320.0}{(40.0)^2} = 0.2000, \qquad N = \frac{1}{0.2000} = 5.00\ \text{tanks}.
     $$
     (Halving variance to $\sigma^2 = 160.0\ \mathrm{s^2}$ at $t_m = 40.0\ \mathrm{s}$ doubles tank count to $N = 10.0$.)
   - First-order conversion in $N = 5.00$ tanks at $\mathrm{Da} = 2.50$:
     $$
     X_{\mathrm{TIS}} = 100\left[1 - \left(1 + \frac{2.50}{5.00}\right)^{-5.00}\right] = 100\left(1 - 1.500^{-5}\right) = 100\,(1 - 0.13169) = 86.83\%.
     $$

3. **Comparison against ideal plug flow ($\mathrm{Da} = 2.50$):**
   $$
   X_{\mathrm{PFR}} = 100\left(1 - e^{-2.50}\right) = 100\,(1 - 0.082085) = 91.79\%.
   $$
   Axial dispersion alone costs $91.79 - 86.83 = 4.96\ \mathrm{pp}$ of conversion (and if compared against a dead-zone-free PFR at full $\tau = 50.0\ \mathrm{s}$ with $\mathrm{Da}_\tau = 3.125$, ideal conversion would be $95.61\%$—meaning dead volume plus dispersion together cost $8.78\ \mathrm{pp}$!).

4. **Closed–closed axial dispersion variance at $\mathrm{Pe} = 10.0$:**
   $$
   \sigma_\theta^2(\mathrm{Pe} = 10.0) = \frac{2}{10.0} - \frac{2}{100.0}\left(1 - e^{-10.0}\right) = 0.2000 - 0.0200\,(0.999955) = 0.1800.
   $$
   Notice that an open–open formula at $\mathrm{Pe} = 10.0$ would give $0.20 + 0.08 = 0.2800$—a massive $+55.6\%$ discrepancy at identical Peclet number!

## Regimes, assumptions, and non-operational scope boundaries

Single-parameter TIS and axial dispersion models describe mild-to-moderate symmetric spreading around a single main flow path, yet they **fail catastrophically** when a reactor suffers bimodal short-circuit bypassing (a small fraction $f_{\mathrm{bp}}$ of feed shooting straight to the outlet in seconds—as demonstrated in our Week 12 Virtual Lab row `RT5`!). In bimodal bypass, fitting one global variance $\sigma^2$ masks the severe unconverted leakage cap ($X \le 1 - f_{\mathrm{bp}}$), requiring explicit multi-zone compartmental models (active zone + bypass + stagnant exchange). Moreover, RTD pulse experiments require strictly **inert, non-adsorbing tracers**: if a tracer adsorbs reversibly onto porous catalyst walls, chromatographic retention artificially inflates apparent $t_m$ above $\tau$ and broadens $\sigma^2$! All tracer curves and RTD models in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational constructions (`unreviewed`, `formative-only`) conferring **no industrial vessel qualification, hazardous tracer handling protocol, PE stamp, academic credit, or HR credentialing**.
