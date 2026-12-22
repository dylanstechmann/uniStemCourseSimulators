# Ideal reactors, selectivity, RTD and model boundaries

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$, $B$, and $S$ with no reactor sizing, recipe, or plant operating claims.

## 1. Ideal Reactor Archetypes and Mixing Hypotheses

Chemical reaction engineering couples species mole balances, constitutive rate laws, mixing assumptions, and energy balances. Three canonical ideal reactors—the **well-mixed Batch reactor**, the **Continuous Stirred-Tank Reactor (CSTR)**, and the **Plug-Flow Reactor (PFR)**—represent opposite limiting idealizations of concentration history and fluid residence time:
- **Ideal Batch:** spatially uniform concentration $C_A(t)$ evolving in time with zero inflow or outflow during reaction.
- **Ideal Steady CSTR:** instantaneous complete backmixing so every fluid element reacts at the low exit concentration $C_{A,\text{out}}$, producing a broad exponential residence-time distribution.
- **Ideal Steady PFR:** zero axial dispersion and flat radial velocity profiles so each fluid plug marches forward like a miniature batch vessel, maintaining high upstream reactant concentration.

A rate law such as first-order consumption $-r_A = k C_A$ is a constitutive model parameterizing reaction speed under stated temperature and phase conditions; fitting a simple empirical rate law never proves an elementary molecular mechanism. Throughout the isothermal reductions below, constant volumetric flow ($v = v_0$, constant density) and constant rate coefficient $k$ are assumed explicitly, and space time is defined by $\tau = V / v_0$.

## 2. First-Principles Derivation

### A. General Mole Balance and First- and Second-Order Design Equations

Starting from the general species $A$ mole balance on reactor volume $V$,

$$\frac{\mathrm{d}N_A}{\mathrm{d}t} = F_{A0} - F_A + \int_{V} r_A\,\mathrm{d}V,$$

defining fractional conversion $X = (F_{A0} - F_A)/F_{A0}$ (or $X = 1 - C_A/C_{A0}$ at constant density) yields the three fundamental design equations:

$$t_{\text{batch}} = C_{A0}\int_{0}^{X} \frac{\mathrm{d}X'}{-r_A(X')}, \qquad \tau_{\text{PFR}} = C_{A0}\int_{0}^{X} \frac{\mathrm{d}X'}{-r_A(X')}, \qquad \tau_{\text{CSTR}} = \frac{C_{A0}\,X}{-r_A(X)}.$$

Geometrically (the **Levenspiel plot** of $1/(-r_A)$ versus $X$), $\tau_{\text{PFR}}/C_{A0}$ equals the area under the curve from $0$ to $X$, whereas $\tau_{\text{CSTR}}/C_{A0}$ equals the enclosing rectangle of height $1/(-r_A(X))$ and width $X$.

For **first-order kinetics** ($-r_A = k C_A = k C_{A0}(1 - X)$) with first-order **Damköhler number** $\mathrm{Da}_1 = k\tau$ (or $k t$ in batch):

$$\text{Batch / PFR:}\quad X = 1 - e^{-\mathrm{Da}_1}, \qquad \text{CSTR:}\quad X = \frac{\mathrm{Da}_1}{1 + \mathrm{Da}_1}, \qquad \frac{V_{\text{CSTR}}}{V_{\text{PFR}}}\bigg|_{\text{same } X} = \frac{X / (1 - X)}{\ln\!\left(\frac{1}{1 - X}\right)}.$$

For **second-order kinetics** ($-r_A = k C_A^2 = k C_{A0}^2(1 - X)^2$) with $\mathrm{Da}_2 = k C_{A0}\tau$:

$$\text{PFR:}\quad \int_{0}^{X} \frac{\mathrm{d}X'}{(1 - X')^2} = \frac{X}{1 - X} = \mathrm{Da}_2 \implies X_{\text{PFR}} = \frac{\mathrm{Da}_2}{1 + \mathrm{Da}_2},$$

$$\text{CSTR:}\quad \mathrm{Da}_2\,(1 - X)^2 = X \implies X_{\text{CSTR}} = \frac{1 + 2\mathrm{Da}_2 - \sqrt{1 + 4\mathrm{Da}_2}}{2\mathrm{Da}_2}, \qquad \frac{V_{\text{CSTR}}}{V_{\text{PFR}}}\bigg|_{\text{same } X} = \frac{1}{1 - X}.$$

Because $1/(-r_A)$ rises strictly with $X$ for every positive reaction order $n > 0$, a PFR requires strictly less volume than a single CSTR for the same positive conversion—and the volume penalty $V_{\text{CSTR}}/V_{\text{PFR}}$ grows steeper at higher conversion and higher order $n$. Conversely, for autocatalytic or substrate-inhibited kinetics where $-r_A$ passes through a maximum, a CSTR operating near that peak rate can outperform a PFR over part of the conversion range.

### B. Parallel-Reaction Point Selectivity and Concentration Trajectory

For competing parallel reactions $A \to B$ (desired, $r_B = k_B C_A^a$) and $A \to S$ (undesired, $r_S = k_S C_A^s$), the local instantaneous selectivity is

$$S_{B/S}(C_A) = \frac{r_B}{r_S} = \frac{k_B}{k_S}\,C_A^{\,a - s}.$$

In the specific teaching example $r_B = k_B C_A$ ($a = 1$) and $r_S = k_S C_A^2$ ($s = 2$), $S_{B/S} = k_B/(k_S C_A)$ decreases as $C_A$ increases: lowering bulk $C_A$ (for example, via backmixing in a CSTR or dilute feeding) suppresses the second-order undesired pathway relative to the first-order desired pathway. If instead $a > s$, keeping $C_A$ elevated in a PFR or batch reactor favors $B$. Conversion tracks total $A$ consumed, whereas selectivity tracks how consumed $A$ partitions between $B$ and $S$; maximizing conversion alone can destroy yield $Y_{B/A}$.

### C. Residence-Time Distribution (RTD) and Tanks-in-Series Bridge

Real vessels exhibit channeling, dead zones, and finite axial dispersion. Injecting an inert pulse tracer defines the exit-age distribution $E(t)$ (units $\text{time}^{-1}$), normalized with mean residence time $\bar{t}$ and dimensionless variance $\sigma_\theta^2$:

$$\int_{0}^{\infty} E(t)\,\mathrm{d}t = 1, \qquad \bar{t} = \int_{0}^{\infty} t\,E(t)\,\mathrm{d}t, \qquad \sigma_t^2 = \int_{0}^{\infty} (t - \bar{t})^2 E(t)\,\mathrm{d}t, \qquad \sigma_\theta^2 = \frac{\sigma_t^2}{\bar{t}^2}.$$

Modeling nonideal flow as a cascade of $N$ equal-volume ideal CSTRs in series with total space time $\tau$ (so each stage has space time $\tau_i = \tau / N$) yields the gamma-family RTD:

$$E(t) = \frac{t^{N - 1}}{(N - 1)!\,\tau_i^{N}}\exp\!\left(-\frac{t}{\tau_i}\right), \qquad \sigma_\theta^2 = \frac{1}{N}.$$

Applying the steady first-order CSTR stage balance $C_{A,j} = C_{A,j-1} / (1 + k\tau_i)$ sequentially across all $N$ stages yields $C_{A,N}/C_{A0} = (1 + k\tau/N)^{-N}$, proving the exact **Tanks-in-Series (TIS) first-order conversion law**:

$$X_{\text{TIS}} = 1 - \frac{1}{\left(1 + \frac{k\tau}{N}\right)^{N}} = 1 - \left(1 + \frac{\mathrm{Da}_1}{N}\right)^{-N}.$$

Taking the two extremes confirms that $N = 1$ ($\sigma_\theta^2 = 1$) recovers $X_{\text{CSTR}} = \mathrm{Da}_1/(1 + \mathrm{Da}_1)$, while taking $N \to \infty$ ($\sigma_\theta^2 \to 0$) via $\lim_{N\to\infty}(1 + \mathrm{Da}_1/N)^{-N} = e^{-\mathrm{Da}_1}$ recovers $X_{\text{PFR}} = 1 - e^{-\mathrm{Da}_1}$! Moreover, for any **first-order linear reaction**, the segregated-flow integral $X_{\text{seg}} = 1 - \int_0^\infty e^{-kt} E(t)\,\mathrm{d}t$ depends *only* on $E(t)$ (micromixing order has zero effect on linear kinetics), whereas for nonlinear kinetics ($n \ne 1$), $E(t)$ alone cannot uniquely fix conversion without specifying early versus late micromixing.

## 3. Quantitative Scaling and Regime Comparison

| Reactor / Mixing Regime | Dimensionless Parameters | Governing Conversion / RTD Law | Mixing Variance $\sigma_\theta^2$ | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Ideal Batch (1st order) | $\mathrm{Da}_1 = k t$ | $X = 1 - e^{-kt}$ | $0$ (uniform age $t$) | Reporting remaining fraction $e^{-kt}$ as conversion $X$ |
| Ideal PFR (1st / 2nd order) | $\mathrm{Da}_1 = k\tau$, $\mathrm{Da}_2 = k C_{A0}\tau$, $\mathrm{Pe}_L \to \infty$ | $1 - e^{-\mathrm{Da}_1}$ (1st); $\frac{\mathrm{Da}_2}{1+\mathrm{Da}_2}$ (2nd) | $\sigma_\theta^2 \to 0$ | Assuming PFR beats CSTR for autocatalytic or $a < s$ selectivity |
| Ideal single CSTR ($N = 1$) | $\mathrm{Da}_1 = k\tau$, $\mathrm{Pe}_L \to 0$ | $X = \frac{\mathrm{Da}_1}{1 + \mathrm{Da}_1}$ (1st order) | $\sigma_\theta^2 = 1$ | Substituting PFR exponential formula into backmixed CSTR |
| $N$ equal CSTRs in series | $\mathrm{Da}_1 = k\tau$, $N = 1/\sigma_\theta^2$ | $X = 1 - (1 + \mathrm{Da}_1/N)^{-N}$ | $\sigma_\theta^2 = 1/N$ | Forgetting to divide total $\tau$ by $N$ per tank |
| Nonideal RTD + nonlinear rate | $E(t)$, $n \ne 1$, micromixing | Bounded between segregation & max mixedness | $0 < \sigma_\theta^2 < 1$ (or $> 1$ with bypass) | Assuming identical $E(t)$ implies identical nonlinear conversion |

## 4. Worked Examples

### Example A: First-Order Batch, CSTR, and PFR Benchmarks

For a synthetic first-order isothermal reaction with $k = 0.2\text{ min}^{-1}$:
- **Batch ($t = 10\text{ min}$, $\mathrm{Da}_1 = 2.0$):** $X = 1 - e^{-2.0} = 0.8646647$ (unconverted fraction is $e^{-2.0} = 0.135335$).
- **CSTR ($\tau = 5\text{ min}$, $\mathrm{Da}_1 = 1.0$):** $X = 1.0 / (1 + 1.0) = 0.50$.
- **PFR ($\tau = 5\text{ min}$, $\mathrm{Da}_1 = 1.0$):** $X = 1 - e^{-1.0} = 0.6321206$.

### Example B: Tanks-in-Series Conversion Interpolation

Consider a nonideal reactor represented by $N = 3$ equal CSTRs in series with total space time $\tau = 6.0\text{ min}$ and first-order rate constant $k = 0.25\text{ min}^{-1}$. Here total Damköhler number is $\mathrm{Da}_1 = 0.25 \times 6.0 = 1.50$, so each stage operates at $\mathrm{Da}_1 / N = 1.50 / 3 = 0.50$:

$$X_{\text{TIS}} = 1 - \left(1 + \frac{1.50}{3}\right)^{-3} = 1 - (1.50)^{-3} = 1 - \frac{8}{27} = \frac{19}{27} \approx 0.703704.$$

Comparing all three mixing regimes at identical $\mathrm{Da}_1 = 1.50$: single CSTR gives $1.50/2.50 = 0.6000$, three-tank cascade gives $0.7037$, and ideal PFR gives $1 - e^{-1.50} = 0.7769$. Omitting the division by $N$ falsely evaluates $1 - (2.50)^{-3} = 0.936$, exceeding even the ideal PFR upper bound!

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Ideal isothermal reactor and RTD models fail under five physical confounders:
1. **Nonisothermal Arrhenius coupling:** Because $k(T) = k_0 \exp(-E_a / R_g T)$ varies exponentially with temperature, evaluating an isothermal formula at an average temperature severely misestimates conversion and misses thermal ignition or extinction.
2. **Gas-phase molar expansion ($\varepsilon_A \ne 0$):** When $\Delta \nu \ne 0$ in a gas-phase reactor, volumetric flow varies as $v = v_0(1 + \varepsilon_A X)(P_0/P)(T/T_0)$, invalidating constant-density $C_A = C_{A0}(1 - X)$.
3. **Internal and external mass-transfer masking:** In heterogeneous porous catalysts, slow film or pore diffusion (Thiele modulus $\phi_T \gg 1$) drops internal effectiveness $\eta < 1$, masking true intrinsic kinetics and distorting apparent activation energy.
4. **Dead volume and bypassing:** When experimental $\bar{t}_{\text{tracer}} < V/v_0$, stagnant zones shrink active volume; using nominal $V/v_0$ overpredicts conversion.
5. **Non-uniqueness of RTD for nonlinear kinetics:** Two different physical flow networks can share identical $E(t)$ yet produce different yields for $n \ne 1$ or coupled series–parallel reactions.

This original reading is part of an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, property and observation is synthetic and fictional; generic labels A, B and S do not identify real chemicals. Worked precision supports reproducible arithmetic, not measurement accuracy. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied. Qualified scientific, engineering, safety and instructional review remains unresolved.
