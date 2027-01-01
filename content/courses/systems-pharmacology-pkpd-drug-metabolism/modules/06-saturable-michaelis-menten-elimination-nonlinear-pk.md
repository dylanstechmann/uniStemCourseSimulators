# Saturable Michaelis–Menten Elimination & Dose-Disproportionality

## Learning aims

Linear pharmacokinetics assumes that metabolizing enzymes and active renal or biliary transporters operate far below their substrate binding affinity ($C \ll K_m$), so elimination velocity rises proportionally with concentration and clearance stays constant. Whenever a synthetic compound's plasma or intrahepatic concentration approaches or exceeds $K_m$, catalytic sites begin to saturate. Elimination transitions continuously from first-order linear kinetics to zero-order capacity-limited kinetics, invalidating superposition, rendering elimination half-life concentration-dependent, and generating steep **supra-proportional exposure jumps** in response to modest increases in input rate.

This module derives capacity-limited elimination directly from Michaelis–Menten enzyme saturation inside a one-compartment mass balance, analyzes concentration-dependent clearance $CL(C) = V_{\max}/(K_m + C)$, derives the hyperbolic steady-state concentration $C_{ss} = K_m R_0 / (V_{\max} - R_0)$ and its runaway instability threshold at $R_0 \ge V_{\max}$, integrates the exact analytical IV bolus exposure $\mathrm{AUC}_{0\to\infty} = (D / V_{\max})(K_m + C_0 / 2)$, and contrasts the concave-downward semi-log decay curve of saturable kinetics against the concave-upward signature of two-compartment linear distribution.

All compounds (`Compound X-14`, `Probe L-08`, `Analogue K-22`), kinetic capacities $V_{\max}$, Michaelis constants $K_m$, and trajectories are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it provides zero clinical titration algorithms, zero phenytoin/ethanol/clinical narrow-therapeutic-index prescribing protocols, zero medical advice, and zero academic credentialing claims.

## From linear clearance to catalytic capacity limits

In enzymatic biotransformation or carrier-mediated transport, total catalyst concentration is finite. When unbound substrate concentration $C$ interacts with an enzyme pool possessing maximal mass elimination velocity $V_{\max}$ (in $\mathrm{mg/h}$) and Michaelis constant $K_m$ (in $\mathrm{mg/L}$, the concentration producing half-maximal elimination velocity $V_{\max}/2$), the instantaneous mass elimination rate follows the hyperbolic Michaelis–Menten rate law:

$$
\text{Elimination rate } v(C) = \frac{V_{\max}\,C}{K_m + C}.
$$

Dividing elimination rate by concentration defines **concentration-dependent apparent clearance**:

$$
CL(C) \equiv \frac{v(C)}{C} = \frac{V_{\max}}{K_m + C}.
$$

Inspect the two asymptotic regimes cleanly:

- **Low-concentration linear regime ($C \ll K_m$):** The denominator simplifies to $K_m$, giving constant intrinsic clearance $CL_{\mathrm{lin}} = V_{\max} / K_m$, constant half-life $t_{1/2,\mathrm{lin}} = (\ln 2) V_d K_m / V_{\max}$, and linear dose-proportionality.
- **High-concentration saturated regime ($C \gg K_m$):** Elimination rate caps at $v(C) \approx V_{\max}$ (zero-order constant mass removed per hour), while clearance collapses inversely with concentration as $CL(C) \approx V_{\max} / C$. At $C = K_m$ exactly, apparent clearance sits at half its linear maximum: $CL(K_m) = V_{\max} / (2 K_m)$.

## Derivation: hyperbolic steady states, instability & exact bolus AUC integration

### 1. Constant-rate infusion steady state and runaway threshold

Inserting Michaelis–Menten elimination into a one-compartment mass balance driven by constant-rate input $R_0$ ($\mathrm{mg/h}$) yields the nonlinear ODE:

$$
V_d \frac{dC}{dt} = R_0 - \frac{V_{\max}\,C}{K_m + C}.
$$

Setting $dC/dt = 0$ to find steady state $C_{ss}$ requires $R_0 (K_m + C_{ss}) = V_{\max} C_{ss}$. Solving algebraically isolates:

$$
C_{ss} = \frac{K_m\,R_0}{V_{\max} - R_0} \qquad (0 \le R_0 < V_{\max}).
$$

This hyperbolic equation exhibits extraordinary local sensitivity near capacity. Computing the logarithmic elasticity (fractional change in $C_{ss}$ per fractional change in $R_0$) reveals:

$$
\frac{R_0}{C_{ss}}\frac{dC_{ss}}{dR_0} = \frac{V_{\max}}{V_{\max} - R_0} = 1 + \frac{C_{ss}}{K_m}.
$$

When $R_0 = 0.80\,V_{\max}$, elasticity equals $5.0$—a small $+20\%$ bump in $R_0$ pushes $R_0$ to $0.96\,V_{\max}$? Wait: at $R_0 = 0.80\,V_{\max}$ (`80/120 = 0.6667` in our benchmark below), elasticity is already $3.0$, and increasing $R_0$ by $+20\%$ doubles $C_{ss}$! Even more critically, if $R_0 \ge V_{\max}$, the denominator becomes zero or negative and **no finite positive steady state exists**. In a single-pathway saturated system with $R_0 > V_{\max}$, once $C \gg K_m$ concentration climbs relentlessly at asymptotic linear drift rate:

$$
\frac{dC}{dt} \approx \frac{R_0 - V_{\max}}{V_d} > 0.
$$

### 2. Exact analytical integration of single-bolus exposure $\mathrm{AUC}_{0\to\infty}$

After an IV bolus $D$ into volume $V_d$ ($C_0 = D / V_d$) with zero subsequent input ($R_0 = 0$), rearrange the ODE by separating variables:

$$
V_d \frac{dC}{dt} = -\frac{V_{\max}\,C}{K_m + C} \implies C\,dt = -\frac{V_d}{V_{\max}}(K_m + C)\,dC.
$$

Integrating both sides directly from $t = 0$ ($C = C_0$) to $t = \infty$ ($C = 0$) requires no Lambert $W$ function and yields an exact closed-form expression for total exposure:

$$
\mathrm{AUC}_{0\to\infty} = \int_0^\infty C(t)\,dt = \frac{V_d}{V_{\max}} \int_0^{C_0} (K_m + C)\,dC = \frac{V_d}{V_{\max}}\left(K_m C_0 + \frac{C_0^2}{2}\right).
$$

Factoring out $D = V_d C_0$ produces the canonical Michaelis–Menten bolus exposure law:

$$
\mathrm{AUC}_{0\to\infty} = \frac{D}{V_{\max}}\left(K_m + \frac{C_0}{2}\right) = \frac{D\,K_m}{V_{\max}} + \frac{D^2}{2\,V_{\max}\,V_d}.
$$

Because of the quadratic $D^2$ term, doubling bolus dose $D$ always increases $\mathrm{AUC}_{0\to\infty}$ **more than twofold** (supra-proportional dose-disproportionality)!

### 3. Concave-downward semi-log diagnostic signature

Taking the instantaneous fractional decay rate (the slope on a semi-log plot of $\ln C$ versus $t$) gives:

$$
\frac{d(\ln C)}{dt} = \frac{1}{C}\frac{dC}{dt} = -\frac{V_{\max}}{V_d(K_m + C)}.
$$

Differentiating once more shows that as $C(t)$ falls with time, the magnitude of the negative slope **increases** monotonically from small zero-order $-V_{\max}/(V_d C_0)$ early on toward the steep first-order limit $-V_{\max}/(V_d K_m)$ late in washout. Visually, Michaelis–Menten semi-log decay is **concave downward** ("hockey-stick" bending steeper downward at low $C$), in exact geometric opposition to two-compartment linear decay (Module 4), which is always **concave upward**.

## Fully worked example

Evaluate five synthetic nonlinear elimination benchmarks across `Compound X-14`, `Probe L-08`, and `Analogue K-22`:

1. **Concentration-dependent clearance of `Compound X-14` ($V_{\max} = 120.0\ \mathrm{mg/h}$, $K_m = 6.00\ \mathrm{mg/L}$) at $C = 6.00\ \mathrm{mg/L}$ vs. $C = 18.0\ \mathrm{mg/L}$:**
   In the low-concentration limit, linear clearance is $CL_{\mathrm{lin}} = 120.0 / 6.00 = 20.0\ \mathrm{L/h}$. At $C = K_m = 6.00\ \mathrm{mg/L}$:
   $$
   CL(6.00\ \mathrm{mg/L}) = \frac{120.0}{6.00 + 6.00} = 10.00\ \mathrm{L/h}.
   $$
   At $C = 18.0\ \mathrm{mg/L}$ ($3 K_m$), clearance drops to one-quarter of the linear limit:
   $$
   CL(18.0\ \mathrm{mg/L}) = \frac{120.0}{6.00 + 18.0} = \frac{120.0}{24.0} = 5.000\ \mathrm{L/h}.
   $$

2. **Steady-state concentration at $R_0 = 90.0\ \mathrm{mg/h}$ for `Compound X-14`:**
   $$
   C_{ss} = \frac{(6.00\ \mathrm{mg/L})(90.0\ \mathrm{mg/h})}{120.0 - 90.0\ \mathrm{mg/h}} = \frac{540.0}{30.0} = 18.00\ \mathrm{mg/L}.
   $$

3. **Supra-proportional steady-state jump for $+20\%$ higher input rate ($R_0 = 80.0 \to 96.0\ \mathrm{mg/h}$):**
   At $R_0 = 80.0\ \mathrm{mg/h}$, $C_{ss} = (6.00)(80.0) / (120.0 - 80.0) = 480.0 / 40.0 = 12.00\ \mathrm{mg/L}$. Raising $R_0$ by just $+20\%$ to $96.0\ \mathrm{mg/h}$ pushes $C_{ss}$ to:
   $$
   C_{ss} = \frac{(6.00)(96.0)}{120.0 - 96.0} = \frac{576.0}{24.0} = 24.00\ \mathrm{mg/L},
   $$
   a $+100\%$ doubling of exposure from a modest $+20\%$ input increase!

4. **Exact IV bolus $\mathrm{AUC}_{0\to\infty}$ for `Probe L-08` ($D = 300.0\ \mathrm{mg}$, $V_d = 25.0\ \mathrm{L}$, $V_{\max} = 100.0\ \mathrm{mg/h}$, $K_m = 8.00\ \mathrm{mg/L}$):**
   Initial concentration is $C_0 = 300.0 / 25.0 = 12.0\ \mathrm{mg/L}$, giving:
   $$
   \mathrm{AUC}_{0\to\infty} = \frac{300.0}{100.0}\left(8.00 + \frac{12.0}{2}\right) = (3.00)(14.00) = 42.00\ \mathrm{mg\cdot h/L}.
   $$

5. **Runaway accumulation when $R_0 > V_{\max}$ for `Analogue K-22` ($V_{\max} = 100.0\ \mathrm{mg/h}$, $K_m = 5.00\ \mathrm{mg/L}$, $V_d = 20.0\ \mathrm{L}$, $R_0 = 110.0\ \mathrm{mg/h}$):**
   Because $R_0 > V_{\max}$, no finite positive steady state exists, and at $C \gg K_m$ concentration climbs steadily at:
   $$
   \frac{dC}{dt} \approx \frac{110.0 - 100.0}{20.0} = 0.500\ \mathrm{mg/(L\cdot h)}.
   $$

## Regimes and model breakdown

Real nonlinear PK systems often contain secondary escape pathways or binding nonlinearities beyond a single Michaelis–Menten term:

- **Parallel linear escape clearance ($CL_{\mathrm{lin}} C + V_{\max} C / (K_m + C)$):** Most real compounds retain passive glomerular filtration or a high-$K_m$ secondary enzyme alongside a saturable high-affinity CYP pathway. Adding a parallel linear escape term guarantees that a finite steady state still exists even when $R_0 > V_{\max}$, though $C_{ss}$ still surges steeply across the saturation transition.
- **Target-mediated drug disposition (TMDD):** High-affinity biologics and covalent probes exhibit saturable clearance driven by reversible binding and internalization of a finite pharmacological target receptor pool, producing sharp low-concentration clearance acceleration rather than simple metabolic saturation.
- **Product inhibition and cofactor depletion:** Accumulation of a competitive metabolite or depletion of hepatic UDPGA/glutathione cofactors makes apparent $V_{\max}$ and $K_m$ time-dependent during prolonged high exposures.
- **Saturable plasma protein binding:** When plasma concentrations exceed albumin or $\alpha_1$-acid glycoprotein binding capacity, $f_u(C)$ rises with concentration (Module 9), increasing total clearance and creating **sub-proportional** total plasma AUC even when unbound clearance stays linear!

All compounds, $V_{\max}$, $K_m$, and trajectories in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, titration, medical advice, regulatory, or credentialing claims.
