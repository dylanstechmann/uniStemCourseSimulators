# Constant-Rate IV Infusion, Loading vs Maintenance Scaling & Accumulation Ratio

## Learning aims

Single-bolus washout curves reveal how fast a synthetic compound exits a compartment, but sustained target engagement in computational pharmacodynamics requires maintaining exposure inside a target concentration window over extended horizons. Two classical input architectures achieve sustained exposure in linear compartmental theory: continuous zero-order constant-rate IV infusion and periodic intermittent bolus administration. Both follow directly from linear superposition of the fundamental one-compartment impulse response derived in Module 1.

This module derives the exact zero-order constant-rate infusion trajectory $C(t) = (R_0 / CL)(1 - e^{-k_e t})$, proves why the fractional approach timescale depends strictly on elimination half-life $t_{1/2}$ rather than infusion rate $R_0$, sizes the theoretical loading mass $D_L = C_{ss} V_d$ to bypass approach lag in one compartment, analyzes mismatched loading-plus-infusion transitions, and derives the exact geometric-series accumulation ratio $R_{ac} = 1 / (1 - e^{-k_e \tau})$ and peak-to-trough fluctuation bounds under repeated intermittent boluses.

All compounds (`Compound X-14`, `Probe L-08`, `Analogue K-22`), input rates, volumes, and numerical schedules in this module are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero human clinical infusion protocols, zero medical advice, zero patient dosing tables, zero regulatory approval guidance, and zero academic credentialing claims.

## Linear superposition and the steady-state balance principle

In any linear, time-invariant (LTI) compartmental system, concentration responses obey the **principle of superposition**: the total concentration produced by a sum of inputs equals the sum of the concentrations each individual input would produce independently. Superposition holds strictly when clearance $CL$ and distribution volume $V_d$ remain constant across the entire concentration range—that is, when enzymes, transporters, and plasma binding sites are far from saturation and no time-dependent auto-induction or auto-inhibition occurs.

During a continuous constant-rate input $R_0$ (units $\mathrm{mg/h}$), plasma concentration initially rises rapidly because elimination rate $CL \cdot C(t)$ starts at zero. As concentration builds, elimination accelerates until outgoing mass flux exactly matches incoming mass flux:

$$
\text{Input rate } R_0 = \text{Elimination rate } CL \cdot C_{ss} \implies C_{ss} = \frac{R_0}{CL}.
$$

Observe the clean division of labor between the two primary parameters: clearance $CL$ sets the **steady-state plateau height** $C_{ss} = R_0 / CL$, whereas apparent distribution volume $V_d$ enters $k_e = CL / V_d$ and sets **how long** the compartment takes to fill up to $C_{ss}$ and how large an initial bolus $D_L = C_{ss} V_d$ is needed to jump directly onto the plateau.

## Derivation: constant-rate infusion, combined loading & intermittent superposition

### 1. Zero-order IV infusion ODE and approach timescale

Adding a constant input rate $R_0$ to the one-compartment mass balance yields:

$$
V_d \frac{dC}{dt} = R_0 - CL \cdot C(t) \implies \frac{dC}{dt} + k_e C(t) = \frac{R_0}{V_d}.
$$

Multiplying through by the integrating factor $e^{k_e t}$ and integrating from initial condition $C(0) = 0$ produces the saturation-approach trajectory:

$$
C(t) = \frac{R_0}{k_e V_d}\left(1 - e^{-k_e t}\right) = \frac{R_0}{CL}\left(1 - e^{-k_e t}\right) = C_{ss}\left(1 - 2^{-t / t_{1/2}}\right).
$$

Dividing both sides by $C_{ss}$ shows that the fractional approach to steady state, $f_{ss}(t) = 1 - 2^{-t / t_{1/2}}$, is completely independent of $R_0$:

$$
t = t_{1/2} \frac{\ln(1 / (1 - f_{ss}))}{\ln 2}.
$$

Reaching $50\%$ of steady state always requires exactly $1.00$ half-life; $75\%$ requires $2.00$ half-lives; $90\%$ requires $\log_2(10) = 3.322$ half-lives; and $96.875\%$ requires $5.00$ half-lives. Doubling $R_0$ doubles $C_{ss}$ without shortening the time needed to reach $90\%$ of that new plateau by a single second.

### 2. Combined loading bolus and maintenance infusion

When $t_{1/2}$ is long, waiting $3.3$ to $5$ half-lives for a synthetic infusion to plateau may be impractical in a simulation study. By superposition, injecting an initial bolus $D_L$ at $t = 0$ simultaneously with starting maintenance infusion $R_0$ produces:

$$
C(t) = \frac{D_L}{V_d} e^{-k_e t} + \frac{R_0}{CL}\left(1 - e^{-k_e t}\right).
$$

Choosing the exact matched loading mass $D_L = C_{ss} V_d = R_0 / k_e$ makes the exponential terms cancel identically:

$$
C(t) = C_{ss} e^{-k_e t} + C_{ss}\left(1 - e^{-k_e t}\right) = C_{ss} \qquad \text{for all } t \ge 0.
$$

If the loading bolus is mismatched ($D_L \neq C_{ss} V_d$), the trajectory is a convex exponential transition between $C(0) = D_L / V_d$ and the unchanged final asymptote $C_{ss} = R_0 / CL$. An undersized loading bolus ($D_L < C_{ss} V_d$) rises monotonically toward $C_{ss}$, while an oversized bolus ($D_L > C_{ss} V_d$) decays monotonically downward toward $C_{ss}$.

### 3. Intermittent bolus superposition and accumulation ratio $R_{ac}$

Now suppose identical IV bolus doses $D$ are injected periodically every interval $\tau$ (at $t = 0, \tau, 2\tau, \dots$). Immediately after the $n$-th bolus, each preceding dose has decayed by integer powers of the persistence factor $r \equiv e^{-k_e \tau} \in (0, 1)$. Summing the finite geometric series gives the $n$-th peak concentration:

$$
C_{\max,n} = C_0 \left(1 + r + r^2 + \dots + r^{n-1}\right) = \frac{D}{V_d} \frac{1 - e^{-n k_e \tau}}{1 - e^{-k_e \tau}}.
$$

As $n \to \infty$, the system approaches periodic steady state with peak $C_{ss,\max}$, trough $C_{ss,\min}$, and **accumulation ratio** $R_{ac}$:

$$
R_{ac} \equiv \frac{C_{ss,\max}}{C_0} = \frac{1}{1 - e^{-k_e \tau}}, \qquad C_{ss,\max} = R_{ac}\frac{D}{V_d}, \qquad C_{ss,\min} = C_{ss,\max} e^{-k_e \tau}.
$$

Notice two remarkable identities at periodic steady state. First, the peak-to-trough difference equals exactly the single-bolus jump $C_0 = D / V_d$:

$$
C_{ss,\max} - C_{ss,\min} = \frac{D}{V_d}\frac{1 - e^{-k_e \tau}}{1 - e^{-k_e \tau}} = \frac{D}{V_d}.
$$

Second, integrating $C_{ss}(t) = C_{ss,\max} e^{-k_e t}$ across one steady-state interval $[0, \tau]$ proves that steady-state interval exposure equals single-dose infinite exposure:

$$
\mathrm{AUC}_{0\to\tau,ss} = \int_0^\tau C_{ss,\max} e^{-k_e t}\,dt = \frac{D}{V_d}\frac{1 - e^{-k_e \tau}}{k_e (1 - e^{-k_e \tau})} = \frac{D}{CL} = \mathrm{AUC}_{0\to\infty,\text{single}},
$$

so the time-averaged steady-state concentration equals $C_{ss,\mathrm{avg}} = \mathrm{AUC}_{0\to\tau,ss}/\tau = D / (CL \cdot \tau)$. Splitting a fixed input rate into smaller, more frequent boluses (for instance, halving both $D$ and $\tau$) leaves $C_{ss,\mathrm{avg}}$ strictly invariant while compressing peak-to-trough swing toward the flat constant-rate infusion limit.

## Fully worked example

Evaluate five synthetic infusion and superposition benchmarks across `Compound X-14`, `Probe L-08`, and `Analogue K-22`:

1. **Steady-state concentration for `Compound X-14` ($CL = 9.00\ \mathrm{L/h}$, $V_d = 45.0\ \mathrm{L}$) at $R_0 = 36.0\ \mathrm{mg/h}$ vs. $54.0\ \mathrm{mg/h}$:**
   At $R_0 = 36.0\ \mathrm{mg/h}$:
   $$
   C_{ss} = \frac{36.0\ \mathrm{mg/h}}{9.00\ \mathrm{L/h}} = 4.000\ \mathrm{mg/L}.
   $$
   Raising input rate by $50\%$ to $R_0 = 54.0\ \mathrm{mg/h}$ scales steady state linearly to:
   $$
   C_{ss} = \frac{54.0\ \mathrm{mg/h}}{9.00\ \mathrm{L/h}} = 6.000\ \mathrm{mg/L},
   $$
   while the elimination rate constant $k_e = 9.00 / 45.0 = 0.200\ \mathrm{h}^{-1}$ ($t_{1/2} = 3.466\ \mathrm{h}$) remains unchanged.

2. **Pre-steady-state infusion concentration for `Probe L-08` ($R_0 = 40.0\ \mathrm{mg/h}$, $CL = 8.00\ \mathrm{L/h}$, $k_e = 0.200\ \mathrm{h}^{-1}$) at $t = 5.00\ \mathrm{h}$:**
   Here $C_{ss} = 40.0 / 8.00 = 5.00\ \mathrm{mg/L}$ and $k_e t = (0.200)(5.00) = 1.00$:
   $$
   C(5.00\ \mathrm{h}) = (5.00\ \mathrm{mg/L})\left(1 - e^{-1.00}\right) = (5.00)(0.63212) = 3.161\ \mathrm{mg/L}.
   $$

3. **Theoretical one-compartment loading mass for `Compound X-14` targeting $C_{ss} = 4.00\ \mathrm{mg/L}$ ($V_d = 45.0\ \mathrm{L}$):**
   $$
   D_L = C_{ss} V_d = (4.00\ \mathrm{mg/L})(45.0\ \mathrm{L}) = 180.0\ \mathrm{mg}.
   $$

4. **Accumulation ratio when dosing interval equals one half-life ($\tau = t_{1/2} = 6.00\ \mathrm{h}$):**
   Because $e^{-k_e t_{1/2}} = 0.500$:
   $$
   R_{ac} = \frac{1}{1 - 0.500} = 2.000.
   $$

5. **Steady-state peak, trough, and interval-splitting invariance for `Analogue K-22` ($D = 120.0\ \mathrm{mg}$ every $\tau = 8.00\ \mathrm{h}$, $V_d = 30.0\ \mathrm{L}$, $t_{1/2} = 8.00\ \mathrm{h}$):**
   Single-dose jump is $C_0 = 120.0 / 30.0 = 4.00\ \mathrm{mg/L}$ and $R_{ac} = 2.000$, giving:
   $$
   C_{ss,\max} = (2.000)(4.00\ \mathrm{mg/L}) = 8.000\ \mathrm{mg/L}, \qquad C_{ss,\min} = 8.000 \times 0.500 = 4.000\ \mathrm{mg/L}.
   $$
   Switching to $60.0\ \mathrm{mg}$ every $4.00\ \mathrm{h}$ keeps average input rate $15.0\ \mathrm{mg/h}$ (and therefore $C_{ss,\mathrm{avg}}$) identical while narrowing peak-to-trough swing from $4.00\ \mathrm{mg/L}$ to $2.00\ \mathrm{mg/L}$.

## Regimes and model breakdown

Superposition and single-compartment loading formulas break down cleanly in several well-known pharmacokinetic regimes:

- **Two-compartment loading overshoot:** In a two-compartment system (Module 4) where $V_1 \ll V_{ss}$, injecting a rapid bolus sized to $C_{ss} V_{ss}$ pushes initial central plasma concentration to $C_{ss} (V_{ss} / V_1)$—potentially several-fold above target $C_{ss}$ before peripheral distribution completes. Multi-compartment loading therefore uses staged or exponentially tapered infusions rather than an instantaneous $C_{ss} V_{ss}$ bolus.
- **Saturable elimination (Michaelis–Menten):** When rising accumulation pushes concentrations toward $K_m$ (Module 6), clearance declines progressively with each successive dose. Superposition fails, $\mathrm{AUC}_{0\to\tau,ss}$ exceeds single-dose $\mathrm{AUC}_{0\to\infty}$, and time to steady state lengthens dramatically.
- **Auto-induction or mechanism-based enzyme inactivation:** If a synthetic compound induces or inactivates its own metabolizing CYP isoform over multiple days (Module 11), $CL(t)$ drifts with time so $\mathrm{AUC}_{0\to\tau,ss}$ departs sharply from single-dose $\mathrm{AUC}_{0\to\infty}$.
- **Post-infusion washout:** Turning off a constant-rate infusion at $t = T_{\mathrm{inf}}$ initiates mono-exponential decay $C(t) = C(T_{\mathrm{inf}}) e^{-k_e (t - T_{\mathrm{inf}})}$ regardless of whether steady state had been reached before termination.

All compounds, input rates, and accumulation schedules in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, medical advice, regulatory, or credentialing claims.
