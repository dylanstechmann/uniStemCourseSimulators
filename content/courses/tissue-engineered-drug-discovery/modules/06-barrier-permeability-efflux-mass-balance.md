# Transwell and MPS Barrier Transport: Apparent Permeability, Mass Balance, and Efflux Polarity

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Sink-Condition Apparent Permeability and Series Resistances

Barrier transport assays measure the rate of compound appearance $dQ/dt$ ($\text{mol/s}$) in a receiver compartment after dosing a donor compartment at initial concentration $C_0$ ($\text{mol/cm}^3$) across barrier area $A_{\text{mem}}$ ($\text{cm}^2$). Under linear **sink conditions**—defined operationally as receiver concentration remaining below $10\%$ of donor concentration and donor depletion remaining below $10\%$—the apparent permeability coefficient $P_{\text{app}}$ ($\text{cm/s}$) is:

$$P_{\text{app}} = \frac{dQ / dt}{A_{\text{mem}}\,C_0}.$$

Just as electrical resistors add in series, mass-transfer resistances across the donor unstirred boundary layer (UBL), the cellular monolayer, the porous support membrane, and the receiver UBL add in series:

$$\frac{1}{P_{\text{total}}} = \frac{1}{P_{\text{cell}}} + \frac{1}{P_{\text{insert}}} + \frac{1}{P_{\text{UBL}}}.$$

For highly lipophilic compounds where $P_{\text{cell}}$ is rapid ($> 5 \times 10^{-5}\text{ cm/s}$), $1/P_{\text{UBL}}$ or $1/P_{\text{insert}}$ can dominate $1/P_{\text{total}}$, capping observed $P_{\text{app}}$ and obscuring true transcellular differences unless fluid flow or orbital agitation thins the boundary layer ($P_{\text{UBL}} = D / \delta_{\text{UBL}}$).

## 2. Bidirectional Efflux Ratio and Active Transporter Polarity

Polarized epithelial and endothelial barriers express ATP-binding cassette efflux transporters (such as P-gp and BCRP) asymmetrically on the apical membrane. Measuring transport in both apical-to-basolateral ($A \to B$) and basolateral-to-apical ($B \to A$) directions yields the **efflux ratio** (ER):

$$\text{ER} = \frac{P_{\text{app}}(B \to A)}{P_{\text{app}}(A \to B)}.$$

Passive diffusion yields $\text{ER} \approx 1.0$. Values $\text{ER} \ge 2.0$ that collapse toward $1.0$ upon adding a selective transporter inhibitor indicate net active apical efflux; conversely, $\text{ER} < 0.5$ suggests net absorptive uptake or basolateral efflux bias.

## 3. Non-Sink Correction and Mass-Balance Recovery Closure

When high-permeability compounds violate sink conditions over long sampling windows, integrating the exact two-compartment linear donor–receiver equilibration balance yields:

$$C_{\text{rec}}(t) = \frac{V_d C_0}{V_d + V_r}\left[1 - \exp\left(-P_{\text{app}}\,A_{\text{mem}}\,t\,\frac{V_d + V_r}{V_d\,V_r}\right)\right],$$

where $V_d$ and $V_r$ are donor and receiver volumes. Always pair $P_{\text{app}}$ with **mass-balance recovery** $R_{\text{MB}}$:

$$R_{\text{MB}} = \frac{M_{\text{donor,end}} + M_{\text{receiver,end}} + M_{\text{cell/membrane}}}{M_{\text{dosed}}}.$$

Recovery below $80\%$ signals compound precipitation, metabolism, or container sorption, invalidating nominal $C_0$ in the $P_{\text{app}}$ denominator.

## 4. First-Principles Derivation: Two-Compartment Transwell Flux ODE, Sink-Condition Breakdown, and Active Efflux Polarity

### 4.1 Exact Two-Compartment Apical–Basolateral Flux ODE and Linear Sink Limit

Consider well-mixed donor (volume $V_d$, concentration $C_d(t)$) and receiver (volume $V_r$, concentration $C_r(t)$) chambers separated by a planar cell barrier of area $A_{\text{mem}}$ and symmetric passive permeability $P_{\text{app}}$. With zero intracellular retention or wall loss, molar flux across the barrier is $J_{\text{mol}} = P_{\text{app}} A_{\text{mem}}(C_d - C_r)$, yielding the coupled linear ODEs:

$$V_d\,\frac{dC_d}{dt} = -P_{\text{app}}\,A_{\text{mem}}\,(C_d - C_r), \qquad V_r\,\frac{dC_r}{dt} = +P_{\text{app}}\,A_{\text{mem}}\,(C_d - C_r),$$

subject to initial conditions $C_d(0) = C_0$ and $C_r(0) = 0$. Summing both equations immediately confirms exact total-mass conservation: $V_d C_d(t) + V_r C_r(t) = V_d C_0$, giving the asymptotic equilibrium concentration $C_{\text{eq}} = \frac{V_d C_0}{V_d + V_r}$. Subtracting the second divided by $V_r$ from the first divided by $V_d$ produces a single closed ODE for the driving gradient $\Delta C(t) = C_d(t) - C_r(t)$:

$$\frac{d(\Delta C)}{dt} = -k_{\text{eq}}\,\Delta C, \qquad k_{\text{eq}} = P_{\text{app}}\,A_{\text{mem}}\left(\frac{1}{V_d} + \frac{1}{V_r}\right) = P_{\text{app}}\,A_{\text{mem}}\,\frac{V_d + V_r}{V_d\,V_r}.$$

Integrating from $\Delta C(0) = C_0$ yields $\Delta C(t) = C_0 e^{-k_{\text{eq}} t}$. Substituting $C_d = C_r + \Delta C$ into mass conservation $V_d(C_r + \Delta C) + V_r C_r = V_d C_0$ proves the exact receiver trajectory and exact non-sink permeability estimator:

$$C_r(t) = C_{\text{eq}}\left(1 - e^{-k_{\text{eq}} t}\right), \qquad P_{\text{app,exact}} = -\frac{V_d\,V_r}{(V_d + V_r)\,A_{\text{mem}}\,t}\,\ln\!\left(1 - \frac{C_r(t)}{C_{\text{eq}}}\right).$$

Taking the early-time Taylor expansion $1 - e^{-k_{\text{eq}} t} = k_{\text{eq}} t - \frac{1}{2}(k_{\text{eq}} t)^2 + \mathcal{O}\!\left((k_{\text{eq}} t)^3\right)$ collapses $V_r C_r(t) \approx V_r C_{\text{eq}} k_{\text{eq}} t = P_{\text{app}} A_{\text{mem}} C_0 t$, recovering the standard linear sink expression $P_{\text{app}} = \frac{dQ/dt}{A_{\text{mem}} C_0}$ where $Q(t) = V_r C_r(t)$.

### 4.2 Quantifying Sink-Condition Breakdown ($C_r / C_d > 0.1$) and Linear Estimator Bias

When an investigator applies the linear sink formula $P_{\text{app,lin}} = \frac{V_r C_r(t)}{A_{\text{mem}} C_0 t}$ at finite equilibration fraction $\xi_{\text{eq}} = k_{\text{eq}} t$, the ratio of naive linear to true permeability equals:

$$\frac{P_{\text{app,lin}}}{P_{\text{app,true}}} = \frac{1 - e^{-\xi_{\text{eq}}}}{\xi_{\text{eq}}} \approx 1 - \frac{\xi_{\text{eq}}}{2} + \frac{\xi_{\text{eq}}^2}{6}.$$

To link $\xi_{\text{eq}}$ directly to the operational receiver-to-donor concentration ratio $\rho = C_r(t) / C_d(t)$, express both concentrations in terms of $e^{-\xi_{\text{eq}}}$ and volume ratio $\gamma_V = V_d / V_r$:

$$\rho = \frac{C_r(t)}{C_d(t)} = \frac{\gamma_V(1 - e^{-\xi_{\text{eq}}})}{\gamma_V + e^{-\xi_{\text{eq}}}} \implies e^{-\xi_{\text{eq}}} = \frac{\gamma_V(1 - \rho)}{\gamma_V + \rho}.$$

Thus, at equal chamber volumes ($\gamma_V = 1$), hitting the $10\%$ sink boundary ($\rho = 0.10$) corresponds to $e^{-\xi_{\text{eq}}} = 0.90/1.10 = 0.8182$, or $\xi_{\text{eq}} = 0.2007$, where naive linear $P_{\text{app,lin}}$ already underestimates true $P_{\text{app}}$ by $9.4\%$. Pushing to $\rho = 0.50$ ($\xi_{\text{eq}} = 1.099$) causes a $39\%$ systematic underestimation! Conversely, shrinking $V_d$ relative to $V_r$ (typical $24$-well Transwells have $V_d = 0.20\text{ mL}$, $V_r = 0.80\text{ mL}$, $\gamma_V = 0.25$) keeps $C_r$ low while rapidly depleting donor concentration $C_d(t)$, so **both** $C_r/C_d \le 0.10$ and $(C_0 - C_d)/C_0 \le 0.10$ must be enforced.

### 4.3 Three-Compartment Mechanistic Derivation of the Active Efflux Ratio ($\text{ER}$)

To link macroscopic bidirectional efflux ratio $\text{ER}$ to cellular transporter activity, write steady-state intracellular mass conservation for unbound cytosolic concentration $C_c$ across an epithelial monolayer bounded by apical ($A$) and basolateral ($B$) membranes, each with passive bidirectional clearance $P_{\text{pas}} A_{\text{mem}}$, plus an apical ATP-driven efflux pump with unidirectional $C \to A$ clearance $P_{\text{eff}} A_{\text{mem}}$ (linear regime $C_c \ll K_m$):

1. **Absorptive ($A \to B$) experiment ($C_A = C_0$, $C_B = 0$):** Steady cytosolic balance equates influx from $A$ to total efflux back to $A$ (passive + active) and forward to $B$:
   $$P_{\text{pas}}\,C_0 = \left(2 P_{\text{pas}} + P_{\text{eff}}\right) C_{c,AB} \implies C_{c,AB} = \frac{P_{\text{pas}}}{2 P_{\text{pas}} + P_{\text{eff}}}\,C_0.$$
   Net appearance in basolateral receiver $B$ is $J_{AB} = P_{\text{pas}} A_{\text{mem}} C_{c,AB}$, giving:
   $$P_{\text{app}}(A \to B) = \frac{P_{\text{pas}}^2}{2 P_{\text{pas}} + P_{\text{eff}}}.$$
2. **Secretory ($B \to A$) experiment ($C_B = C_0$, $C_A = 0$):** Steady cytosolic balance gives $P_{\text{pas}} C_0 = (2 P_{\text{pas}} + P_{\text{eff}}) C_{c,BA}$ (same intracellular $C_c$!), while net appearance in apical receiver $A$ adds passive and active efflux, $J_{BA} = (P_{\text{pas}} + P_{\text{eff}}) A_{\text{mem}} C_{c,BA}$:
   $$P_{\text{app}}(B \to A) = \frac{P_{\text{pas}}\,(P_{\text{pas}} + P_{\text{eff}})}{2 P_{\text{pas}} + P_{\text{eff}}}.$$

Taking the ratio cancels the denominator identically and yields the fundamental kinetic efflux law:

$$\text{ER} = \frac{P_{\text{app}}(B \to A)}{P_{\text{app}}(A \to B)} = 1 + \frac{P_{\text{eff}}}{P_{\text{pas}}}.$$

Notice two critical corollaries: (i) passive-only compounds ($P_{\text{eff}} = 0$) have $P_{\text{app}} = P_{\text{pas}}/2$ (two membranes in series) and $\text{ER} = 1$; (ii) adding paracellular leakage $P_{\text{para}}$ in parallel to both directions yields $\text{ER}_{\text{obs}} = \frac{P_{\text{app}}(B\to A) + P_{\text{para}}}{P_{\text{app}}(A\to B) + P_{\text{para}}}$, shrinking observed $\text{ER}$ toward $1$ whenever tight junctions are leaky!

## 5. Worked Example: Synthetic Series Permeability, Non-Sink Check, Efflux Ratio, and Recovery Audit

Consider a synthetic compound dosed at $C_0 = 10.0\ \mu\text{M}$ ($10.0\text{ nmol/cm}^3$) into a donor chamber ($V_d = 0.200\text{ cm}^3$, $V_r = 0.800\text{ cm}^3$, $A_{\text{mem}} = 0.330\text{ cm}^2$) with receiver appearance rate $dQ/dt = 6.60 \times 10^{-5}\text{ nmol/s}$ ($A \to B$) and $2.31 \times 10^{-4}\text{ nmol/s}$ ($B \to A$):

1. **Apparent permeability ($A \to B$ and $B \to A$):** $P_{\text{app}}(A \to B) = \frac{6.60 \times 10^{-5}}{0.330 \times 10.0} = 2.00 \times 10^{-5}\text{ cm/s}$, and $P_{\text{app}}(B \to A) = \frac{2.31 \times 10^{-4}}{0.330 \times 10.0} = 7.00 \times 10^{-5}\text{ cm/s}$, giving efflux ratio $\text{ER} = 7.00 / 2.00 = 3.50$ (indicating $P_{\text{eff}} / P_{\text{pas}} = \text{ER} - 1 = 2.50$ in the zero-leak limit).
2. **Insert resistance correction:** If blank cell-free insert-plus-UBL permeability is $P_{\text{blank}} = 1.00 \times 10^{-4}\text{ cm/s}$, true cellular permeability in $A \to B$ is $\frac{1}{P_{\text{cell}}} = \frac{1}{2.00 \times 10^{-5}} - \frac{1}{1.00 \times 10^{-4}} = 4.00 \times 10^4\text{ s/cm}$, so $P_{\text{cell}} = 2.50 \times 10^{-5}\text{ cm/s}$.
3. **Mass balance:** Over $3600\text{ s}$, $M_{\text{dosed}} = 2.00\text{ nmol}$. If $M_{\text{donor,end}} = 1.52\text{ nmol}$, $M_{\text{receiver,end}} = 0.24\text{ nmol}$, and $M_{\text{cell}} = 0.08\text{ nmol}$, recovery is $R_{\text{MB}} = (1.52 + 0.24 + 0.08)/2.00 = 0.920$ ($92.0\%$).
4. **Non-sink bias check ($B \to A$):** For the faster $B \to A$ flux over $t = 3600\text{ s}$ with $V_d = 0.800\text{ cm}^3$ and $V_r = 0.200\text{ cm}^3$, $k_{\text{eq}} t = 7.00 \times 10^{-5} \times 0.330 \times 3600 \times (1/0.800 + 1/0.200) = 0.5198$, so naive linear extraction would underestimate true $P_{\text{app}}(B \to A)$ by $1 - (1 - e^{-0.5198})/0.5198 = 22.0\%$ unless sampled earlier or inverted with $P_{\text{app,exact}}$!

## 6. Quantitative Scaling & Regime Comparison Table

| Barrier Transport Regime | Controlling Parameter / Criterion | Governing Equation | Diagnostic Signature |
| --- | --- | --- | --- |
| Linear sink regime | $C_r/C_d \le 0.10$ and $k_{\text{eq}} t \ll 0.1$ | $P_{\text{app}} = (dQ/dt)/(A_{\text{mem}} C_0)$ | Constant receiver appearance slope; $< 5\%$ back-flux bias |
| Non-sink equilibration | $C_r/C_d > 0.10$ or $k_{\text{eq}} t > 0.2$ | $P_{\text{app,exact}} = -\frac{V_d V_r}{(V_d+V_r)A t}\ln(1 - C_r/C_{\text{eq}})$ | Concave-down $C_r(t)$; linear fit severely underestimates high $P_{\text{app}}$ |
| Membrane-limited transcellular | $P_{\text{cell}} \ll P_{\text{UBL}}, P_{\text{insert}}$ | $P_{\text{total}} \approx P_{\text{cell}}$ | Transport insensitive to flow/stirring speed; resolves true lipophilicity |
| UBL- or insert-limited | $P_{\text{cell}} \gg P_{\text{UBL}} = D/\delta_{\text{UBL}}$ | $P_{\text{total}} \approx P_{\text{UBL}}$ | Apparent permeability plateaus near $5\text{–}10 \times 10^{-5}\text{ cm/s}$; rises with stirring |
| Active apical efflux polarity | $P_{\text{eff}} \ge P_{\text{pas}}$, $P_{\text{para}} \ll P_{\text{app}}$ | $\text{ER} = 1 + P_{\text{eff}}/P_{\text{pas}} \ge 2$ | Inhibitor collapses $\text{ER} \to 1$; asymmetric directional transport |
| Sorption / metabolism loss | $R_{\text{MB}} < 0.80$ | $C_{d,\text{free}} < C_0$ | Nominal $C_0$ underestimates true $P_{\text{app}}$; may create false asymmetric ER |

## 7. Model Breakdown & Experimental Confounders

Two-compartment linear permeability and constant-ER models break down under five experimental confounders:

1. **Efflux transporter saturation ($C_c \gtrsim K_m$):** Replacing linear $P_{\text{eff}}$ with Michaelis–Menten flux $\frac{J_{\max} C_c}{K_m + C_c}$ collapses $\text{ER}$ toward $1.0$ at high donor concentrations, causing false-negative P-gp screening if assays run above $K_m$.
2. **Intracellular first-pass metabolism:** Intestinal Caco-2 or primary enterocyte barriers expressing CYP3A4 or UGT enzymes metabolize substrate during transit, depressing both $P_{\text{app}}(A\to B)$ and mass-balance recovery $R_{\text{MB}}$ unless metabolite appearance is summed into total recovery.
3. **Asymmetric protein binding or pH gradients:** Adding $4\%$ BSA to the basolateral receiver to mimic plasma sink conditions lowers basolateral unbound concentration $f_{u,B} C_B$, driving artificial unidirectional transport ($\text{ER} \neq 1$) even for purely passive compounds unless fluxes are normalized to **unbound** concentrations.
4. **Paracellular leak masking active polarity:** Incomplete confluence or low TEER injects symmetric $P_{\text{para}}$ into both $A\to B$ and $B\to A$ fluxes, diluting $\text{ER}$ toward unity and obscuring strong transporter substrates.
5. **Non-operational scope boundaries:** All permeability, UBL, and efflux metrics are synthetic assay-engineering benchmarks and do not establish biopharmaceutics classification waivers, clinical bioavailability, human dosing schedules, or FDA/EMA regulatory approval.
