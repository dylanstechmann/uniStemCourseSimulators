# Catalyst Deactivation Kinetics (Sintering, Coking, Poisoning), Time-on-Stream Decay & Regeneration Cycles

## Learning aims

No real heterogeneous catalyst sustains its fresh initial turnover rate indefinitely. Across hours, weeks, or years on stream, catalytic performance declines through thermal nanoparticle agglomeration (**sintering**), carbonaceous deposit accumulation (**coking/fouling**), strong chemisorption of trace feed impurities (**poisoning**), or mechanical attrition and active-phase leaching. Ignoring deactivation causes severe under-sizing of reactor beds, runaway temperature excursions during misguided temperature-ramping attempts, and broken plant economics whenever regeneration downtime exceeds budget. This module formalizes separable catalyst activity functions $a(t)$, derives first-order exponential decay and second-order thermal sintering rate laws, calculates Arrhenius constant-conversion temperature-ramping trajectories $T(t)$, models time-on-stream conversion decay inside packed-bed reactors, and optimizes cyclic run-length versus regeneration-downtime schedules to maximize time-averaged production throughput.

## Physical mechanisms of catalyst deactivation

Catalyst deactivation pathways divide into four primary physical-chemical mechanisms with sharply different timescales and reversibility:

1. **Fouling / coking (often reversible via controlled burn-off or solvent wash):** Side reactions deposit low-volatility oligomers or carbonaceous overlayers that physically block active sites and constrict pore mouths. Coke mass commonly grows sub-linearly with time via the empirical **Voorhies law** ($C_{\mathrm{coke}} = A_V t^n$, with $n \approx 0.5$ to $1.0$). Because carbonaceous fouling does not inherently fuse the underlying metal lattice, careful low-temperature oxidative or solvent regeneration can often restore a large fraction of original activity—provided exotherm spikes during regeneration do not overheat the catalyst!
2. **Thermal sintering (generally irreversible):** Elevated operating temperatures mobilize surface atoms (Ostwald ripening or crystallite migration and coalescence), shrinking metal dispersion $D$ and collapsing porous support area. Sintering rate rises steeply with temperature above the Tammann temperature ($T_{\mathrm{Tam}} \approx 0.5\,T_{\mathrm{melt}}$ in Kelvin) and commonly follows second-order power-law kinetics in remaining active surface area ($-da/dt = k_s a^2$).
3. **Chemical poisoning (reversible or irreversible depending on binding strength):** Trace feed contaminants (such as sulfur, halide, or heavy-metal impurities in industrial feeds—modeled here strictly via benign generic trace spectator $P$) chemisorb far more strongly than reactants onto active sites. Reversible poisoning clears when the feed is purified; irreversible poisoning permanently removes sites and requires upstream guard beds (modeled via fixed-bed adsorption in Module 11!).
4. **Attrition, crushing, and leaching (irreversible):** Mechanical abrasion in fluidized beds or liquid-phase dissolution physically removes active solid mass from the reactor.

## Derivation: separable activity decay, temperature compensation, and cyclic optimization

### 1. Separable kinetics and power-law deactivation orders

Levenspiel formulated **separable catalyst deactivation** by factoring the time-dependent observed reaction rate into fresh kinetic dependence on concentration and temperature times a dimensionless **catalyst activity function** $a(t)$ ($a(0) = 1$, $0 \le a(t) \le 1$):

$$
-r_A(C_A, T, t) = a(t)\,\left[-r_{A,0}(C_A, T)\right].
$$

For concentration-independent (time-only) decay of kinetic order $d$, activity evolves according to

$$
-\frac{da}{dt} = k_d\,a^d, \qquad a(0) = 1.
$$

Integrating directly produces the two cornerstone analytical decay trajectories:
- **First-order decay ($d = 1$, characteristic of independent coking or uniform poisoning):**
  $$
  \frac{da}{a} = -k_d\,dt \implies a(t) = \exp(-k_d t), \qquad t_{1/2} = \frac{\ln 2}{k_d}.
  $$
- **Second-order decay ($d = 2$, characteristic of thermal crystallite sintering coalescence):**
  $$
  -\frac{da}{a^2} = k_s\,dt \implies \frac{1}{a(t)} - 1 = k_s t \implies a(t) = \frac{1}{1 + k_s t}, \qquad t_{1/2} = \frac{1}{k_s}.
  $$

Compare the long-time tails: although both curves start with identical initial slope $-k$ at $t = 0$, second-order sintering drops swiftly at early times and then slows into a persistent hyperbolic tail ($a \propto t^{-1}$), whereas first-order exponential decay plunges relentlessly toward zero activity!

### 2. Constant-activity temperature-ramping trajectory $T(t)$

In steady industrial-style packed beds, operators frequently compensate for gradual activity loss by slowly raising inlet temperature $T(t)$ from initial $T_0$ so that the effective rate product $k(T(t))\,a(t)$ stays constant at $k(T_0)\cdot 1$:

$$
A_0 \exp\!\left(-\frac{E_a}{R_g T(t)}\right)\,a(t) = A_0 \exp\!\left(-\frac{E_a}{R_g T_0}\right).
$$

Taking natural logarithms and solving explicitly for $1/T(t)$ gives the exact **constant-conversion temperature ramp**:

$$
\frac{1}{T(t)} = \frac{1}{T_0} + \frac{R_g}{E_a}\ln a(t).
$$

Because $a(t) < 1$ implies $\ln a(t) < 0$, $1/T(t)$ decreases and required temperature $T(t)$ rises steadily over the run! Crucially, if the deactivation constant $k_d(T)$ itself has a higher activation energy than the main reaction ($E_d > E_a$), temperature ramping creates a **positive-feedback acceleration** where hotter operation destroys remaining catalyst ever faster until the run hits a strict upper thermal/metallurgical ceiling $T_{\max}$ (End-of-Run, EOR).

### 3. Time-on-stream packed-bed conversion and optimal regeneration cycle

Inside an isothermal plug-flow packed bed running a first-order reaction with fresh Damköhler number $\mathrm{Da}_0 = k_0 \tau$ and slow quasi-steady activity decay $a(t)$, instantaneous conversion at time on stream $t$ is

$$
X(t) = 1 - \exp\!\left(-\mathrm{Da}_0\,a(t)\right).
$$

Suppose the catalyst is operated for active run duration $t_{\mathrm{run}}$, then taken offline for fixed regeneration/turnaround duration $t_{\mathrm{reg}}$ that restores activity to $a = 1$ (neglecting irreversible permanent loss per cycle). Under first-order decay $a(t) = e^{-k_d t}$, the **cycle-average fractional activity** $\bar{a}_{\mathrm{cyc}}$ (including downtime!) is:

$$
\bar{a}_{\mathrm{cyc}} = \frac{1}{t_{\mathrm{run}} + t_{\mathrm{reg}}}\int_0^{t_{\mathrm{run}}} e^{-k_d t}\,dt = \frac{1 - e^{-k_d t_{\mathrm{run}}}}{k_d\,(t_{\mathrm{run}} + t_{\mathrm{reg}})}.
$$

Look closely at the trade-off embedded in $\bar{a}_{\mathrm{cyc}}(t_{\mathrm{run}})$: very short runs ($t_{\mathrm{run}} \ll t_{\mathrm{reg}}$) keep catalyst fresh yet waste most calendar time in regeneration downtime, whereas overly long runs ($k_d t_{\mathrm{run}} \gg 1$) keep the reactor online while running an almost dead catalyst! Setting $d\bar{a}_{\mathrm{cyc}}/dt_{\mathrm{run}} = 0$ yields the exact transcendental condition for the **throughput-maximizing optimal run length** $t_{\mathrm{run}}^*$:

$$
\exp(k_d t_{\mathrm{run}}^*) = 1 + k_d\,(t_{\mathrm{run}}^* + t_{\mathrm{reg}}).
$$

Meanwhile, the active-run average activity (averaged strictly over the on-stream window $0 \le t \le t_{\mathrm{run}}$ without downtime) is $\bar{a}_{\mathrm{run}} = (1 - e^{-k_d t_{\mathrm{run}}})/(k_d t_{\mathrm{run}})$, which directly enters cycle-average packed-bed conversion audits in the Week 13 capstone!

## Fully worked example

Analyze deactivation, temperature ramping, conversion decay, and regeneration cycle productivity for a synthetic benign fixed-bed catalytic unit initially operating at $T_0 = 500.0\ \mathrm{K}$ with activation energy $E_a = 80.0\ \mathrm{kJ/mol}$ and fresh first-order Damköhler number $\mathrm{Da}_0 = 2.50$.

1. **First-order coking decay ($k_d = 0.00400\ \mathrm{h^{-1}}$):**
   - At $t = 200.0\ \mathrm{h}$ on stream ($k_d t = 0.800$):
     $$
     a(200\ \mathrm{h}) = e^{-0.800} = 0.4493.
     $$
   - Extending to $t = 300.0\ \mathrm{h}$ ($k_d t = 1.200$) reduces activity further to $a(300\ \mathrm{h}) = e^{-1.200} = 0.3012$.

2. **Second-order thermal sintering comparison ($k_s = 0.00500\ \mathrm{h^{-1}}$):**
   At $t = 400.0\ \mathrm{h}$:
   $$
   a_{\mathrm{sint}}(400\ \mathrm{h}) = \frac{1}{1 + 0.00500 \times 400.0} = \frac{1}{3.000} = 0.3333.
   $$
   Notice that first-order decay at the same initial constant $k_d = 0.00500\ \mathrm{h^{-1}}$ would have fallen all the way to $e^{-2.0} = 0.1353$ by $400\ \mathrm{h}$—confirming the slower hyperbolic tail of second-order sintering!

3. **Constant-conversion temperature compensation:**
   To maintain fresh kinetic productivity when activity declines to $a(t) = 0.400$ ($\ln(0.400) = -0.91629$):
   $$
   \frac{1}{T(t)} = \frac{1}{500.0} + \frac{8.3145}{80{,}000}(-0.91629) = 0.0020000 - 0.00009523 = 0.00190477\ \mathrm{K^{-1}},
   $$
   $$
   T(t) = 525.0\ \mathrm{K}\ (+25.0\ \mathrm{K}\text{ ramp above }T_0).
   $$

4. **Isothermal PFR conversion decay at $t = 200\ \mathrm{h}$ ($a = 0.4493$):**
   - Fresh PFR conversion: $X(0) = 1 - e^{-2.50} = 0.9179$ ($91.79\%$).
   - Conversion after $200\ \mathrm{h}$ at constant $T_0$ ($\mathrm{Da}(200\ \mathrm{h}) = 2.50 \times 0.4493 = 1.1233$):
     $$
     X(200\ \mathrm{h}) = 1 - \exp(-1.1233) = 0.6748\ (67.48\%),
     $$
     a severe $24.3$-percentage-point conversion loss if temperature or feed rate is left unadjusted!

5. **Cycle-average fractional activity with regeneration downtime:**
   For a cyclic coking catalyst with $k_d = 0.00500\ \mathrm{h^{-1}}$, active run length $t_{\mathrm{run}} = 200.0\ \mathrm{h}$ ($k_d t_{\mathrm{run}} = 1.000$), and regeneration downtime $t_{\mathrm{reg}} = 20.0\ \mathrm{h}$ (total cycle $220.0\ \mathrm{h}$):
   $$
   \bar{a}_{\mathrm{cyc}} = \frac{1 - e^{-1.000}}{0.00500 \times (200.0 + 20.0)} = \frac{0.63212}{1.1000} = 0.5747.
   $$
   Compare active-only run mean $\bar{a}_{\mathrm{run}} = 0.6321$ against calendar cycle mean $0.5747$ (a $9.1\%$ downtime penalty).

## Regimes, assumptions, and non-operational scope boundaries

Separable time-only deactivation assumes uniform decay across the entire catalyst bed and neglects spatially non-uniform poisoning fronts (pore-mouth poisoning, where strong poisons kill the outer rim of pellets first, shifting the effective Thiele modulus and creating a much steeper rate collapse than uniform poisoning!). Similarly, parallel coking (from reactant $A$) deactivates the reactor inlet fastest, whereas series coking (from product $B$) deactivates the reactor outlet fastest—requiring coupled concentration-dependent deactivation PDEs $da/dt = -k_d C_i^m a^d$ for full axial-profile modeling. Finally, real oxidative regeneration requires strict dilute-oxygen mass-flow and thermal-wave control to prevent localized bed overheating and permanent sintering; this educational module provides **no physical catalyst burn-off or hazardous regeneration procedure**. All kinetic curves and cycle schedules in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational tools (`unreviewed`, `formative-only`) conferring **no industrial plant or pressure-vessel approval, PE stamp, academic credit, or HR credentialing**.
