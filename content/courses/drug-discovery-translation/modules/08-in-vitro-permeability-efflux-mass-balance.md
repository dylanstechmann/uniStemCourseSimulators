# In-Vitro Permeability, Efflux Ratios, and Transwell Mass-Balance Closure

**Course:** Drug Discovery and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading for educational and preclinical modeling only, with no clinical trial, regulatory submission or FDA/EMA approval, prescribing, medical-advice, commercialization, or human dosing claims.

## 1. Apparent Permeability ($P_{\text{app}}$) and Sink Conditions

Passive transcellular membrane permeation and active transporter-mediated efflux are quantified preclinically using artificial lipid membranes (PAMPA) or polarized epithelial monolayers (such as Caco-2 or MDCK) grown on porous Transwell inserts separating apical ($A$) and basolateral ($B$) chambers. Under initial sink conditions ($C_{\text{receiver}}(t) \ll C_{\text{donor}}(0)$ with negligible donor depletion so back-flux is absent), the linear steady-state molar appearance rate $dQ/dt$ in the receiver compartment yields the apparent permeability coefficient $P_{\text{app}}$ ($\text{cm/s}$):

$$P_{\text{app}} = \frac{dQ / dt}{A\,C_0},$$

where $A$ is the membrane surface area ($\text{cm}^2$) and $C_0$ is the initial donor concentration. Careful dimensional tracking is essential: when $dQ/dt$ is expressed in $\text{pmol/s}$ ($10^{-12}\text{ mol/s}$), $A$ in $\text{cm}^2$, and $C_0$ in $\mu\text{M}$ ($10^{-6}\text{ mol/L} = 10^{-9}\text{ mol/cm}^3$, since $1\text{ L} = 1{,}000\text{ cm}^3$), dividing gives $P_{\text{app}}$ in $10^{-3}\text{ cm/s}$; multiplying by $1{,}000$ therefore converts directly into the standard preclinical reporting unit of $10^{-6}\text{ cm/s}$.

## 2. First-Principles Derivation: Non-Sink Two-Compartment Equilibration, UWL–Ionization Series Resistance, and Efflux Kinetics

### 2.1 Exact Two-Compartment Non-Sink Equilibration and Recovery of the Sink Limit

Suppose a passive compound with permeability $P_{\text{app}}$ crosses a membrane of area $A$ separating a well-mixed donor compartment (volume $V_D$, concentration $C_D(t)$, initial $C_D(0) = C_0$) and receiver compartment (volume $V_R$, concentration $C_R(t)$, initial $C_R(0) = 0$) with complete mass conservation ($V_D C_D(t) + V_R C_R(t) = V_D C_0$). Fick's first-order flux conservation across the barrier gives two coupled ODEs:

$$V_D\,\frac{dC_D}{dt} = -P_{\text{app}} A\,(C_D - C_R), \qquad V_R\,\frac{dC_R}{dt} = +P_{\text{app}} A\,(C_D - C_R).$$

From mass conservation, express $C_D(t)$ in terms of $C_R(t)$ and the final equilibrium concentration $C_{\text{eq}} = \frac{V_D C_0}{V_D + V_R}$:

$$C_D(t) - C_R(t) = C_0 - \left(1 + \frac{V_R}{V_D}\right)C_R(t) = \frac{V_D + V_R}{V_D}\big(C_{\text{eq}} - C_R(t)\big).$$

Substituting into the receiver equation produces a separable linear ODE with exact relaxation rate $k_{\text{perm}} = P_{\text{app}} A\left(\frac{1}{V_D} + \frac{1}{V_R}\right)$:

$$\frac{dC_R}{dt} = P_{\text{app}} A\left(\frac{1}{V_D} + \frac{1}{V_R}\right)\big(C_{\text{eq}} - C_R\big) \implies C_R(t) = C_{\text{eq}}\!\left[1 - \exp\!\left(-P_{\text{app}} A\left(\frac{1}{V_D} + \frac{1}{V_R}\right)t\right)\right].$$

Inverting this exact exponential yields the **non-sink apparent permeability equation**:

$$P_{\text{app}} = -\frac{V_D V_R}{(V_D + V_R)\,A\,t}\,\ln\!\left(1 - \frac{C_R(t)}{C_{\text{eq}}}\right).$$

Now check the early-time sink limit ($C_R(t) \ll C_{\text{eq}}$, so $-\ln(1 - u) \approx u + \frac{1}{2}u^2$):

$$P_{\text{app}} \approx \frac{V_D V_R}{(V_D + V_R)\,A\,t}\cdot\frac{C_R(t)}{V_D C_0 / (V_D + V_R)} = \frac{V_R\,C_R(t) / t}{A\,C_0} = \frac{dQ/dt}{A\,C_0}.$$

Notice the second-order truncation error! Retaining the $\frac{1}{2}u^2$ term shows that applying the naive linear sink formula when $C_R / C_{\text{eq}} = 0.50$ underestimates true $P_{\text{app}}$ by $1 - \frac{0.50}{\ln 2} = 27.9\%$; even at $C_R / C_{\text{eq}} = 0.20$, linear sink already underestimates true $P_{\text{app}}$ by $10.4\%$. Keeping receiver equilibration below $10\%$ (or using the exact logarithmic non-sink formula) eliminates back-flux bias.

### 2.2 Mass-Balance Closure ($R_{\text{MB}}$) Under Plastic Adsorption and Cellular Loss

Lipophilic molecules routinely adsorb onto polystyrene plates, polycarbonate filters, or intracellular lipids, or undergo esterase/CYP metabolism inside Caco-2 cells. Measuring receiver appearance without quantifying both post-incubation donor concentration $C_{D,\text{end}}$ and receiver concentration $C_{R,\text{end}}$ hides compound loss and severely underestimates $P_{\text{app}}$. Fractional mass-balance recovery is

$$R_{\text{MB}} = \frac{V_D\,C_{D,\text{end}} + V_R\,C_{R,\text{end}}}{V_D\,C_0} \times 100\%.$$

Recoveries below $70\text{–}75\%$ invalidate nominal-$C_0$ calculations. When recovery drops due to rapid initial binding to donor plastic walls (before steady-state permeation), replacing nominal $C_0$ with the time-averaged donor concentration $\bar{C}_D = \frac{1}{2}(C_0 + C_{D,\text{end}})$ or geometric mean $\sqrt{C_0\,C_{D,\text{end}}}$ bounds the bias, while adding $1\text{–}4\%$ BSA to the receiver chamber restores sink capture and diagnoses adsorption.

### 2.3 Series-Resistance Derivation of the UWL Ceiling and pH-Partition Permeability

Permeating a monolayer requires traversing three resistances in series: the donor unstirred water layer (UWL), the lipid/epithelial membrane barrier ($P_m$), and the receiver UWL. Because resistances add reciprocally, combining both aqueous boundary layers into $P_{\text{UWL}} \approx D_{\text{aq}} / h_{\text{UWL,tot}}$ gives

$$\frac{1}{P_{\text{app}}} = \frac{1}{P_{\text{UWL}}} + \frac{1}{P_m} \implies P_{\text{app}} = \frac{P_m\,P_{\text{UWL}}}{P_m + P_{\text{UWL}}}.$$

For an ionizable monoprotic species whose neutral microspecies has intrinsic lipid permeability $P_0$ and aqueous neutral fraction $f_0(\text{pH})$ (from Henderson–Hasselbalch: $f_0 = (1 + 10^{\text{pH}-\text{p}K_a})^{-1}$ for acids and $(1 + 10^{\text{p}K_a-\text{pH}})^{-1}$ for bases), $P_m = f_0(\text{pH})\,P_0$. Substituting into the series resistance equation reveals two distinct asymptotes:
- **Membrane-limited regime ($P_m \ll P_{\text{UWL}}$):** $P_{\text{app}} \approx f_0(\text{pH})\,P_0$; modifying $\text{TPSA}$, $\text{HBD}$, or $\text{p}K_a$ directly shifts permeability.
- **UWL-limited ceiling ($P_m \gg P_{\text{UWL}}$):** $P_{\text{app}} \to P_{\text{UWL}} \approx 20\text{–}50 \times 10^{-6}\text{ cm/s}$ under standard plate agitation. Pushing $\log D_{7.4}$ above $3.5$ yields diminishing permeability returns because aqueous diffusion across the $100\text{–}500\text{ }\mu\text{m}$ stagnant water layer caps transport! Increasing orbital shaking speed thins $h_{\text{UWL}}$ and raises $P_{\text{app}}$ only in the UWL-limited regime.

### 2.4 Polarized Monolayer Efflux Ratio ($ER$) and Transporter Saturation

Comparing basolateral-to-apical ($B \to A$) transport against apical-to-basolateral ($A \to B$) transport quantifies active apical efflux by P-glycoprotein (P-gp / MDR1) or BCRP:

$$ER = \frac{P_{\text{app}, B\to A}}{P_{\text{app}, A\to B}}.$$

In a simplified symmetric two-membrane epithelial cell with passive permeability $P_p$ across both apical and basolateral membranes plus linear apical efflux clearance $P_{\text{eff}} = \frac{J_{\max}}{K_{m,\text{eff}} + C_{\text{cell}}}$ pumping drug back into the apical chamber, steady-state intracellular mass balance yields:
- In the $A \to B$ direction, intracellular drug faces parallel escape routes ($P_p + P_{\text{eff}}$ back to apical vs. $P_p$ into basolateral), reducing net throughput to $P_{\text{app},A\to B} = \frac{P_p^2}{2 P_p + P_{\text{eff}}}$.
- In the $B \to A$ direction, efflux *assists* apical exit, elevating throughput to $P_{\text{app},B\to A} = \frac{P_p (P_p + P_{\text{eff}})}{2 P_p + P_{\text{eff}}}$.

Dividing the two exact expressions cancels $(2 P_p + P_{\text{eff}})$ cleanly:

$$ER = \frac{P_{\text{app}, B\to A}}{P_{\text{app}, A\to B}} = 1 + \frac{P_{\text{eff}}}{P_p} = 1 + \frac{J_{\max} / (K_{m,\text{eff}} + C_{\text{cell}})}{P_p}.$$

This derivation explains two vital experimental behaviors: (1) an active efflux signature ($ER > 2.0\text{–}2.5$) collapses back toward $ER \approx 1.0$ upon co-incubation with a selective P-gp/BCRP inhibitor ($J_{\max} \to 0$), AND (2) dosing the donor chamber at very high concentration ($C_0 \gg K_{m,\text{eff}}$) saturates the transporter, artificially depressing $ER$ toward $1.0$ and hiding a genuine efflux liability!

## 3. Quantitative Scaling and Regime Comparison

The table below compares synthetic Transwell transport regimes across passive membrane permeability, UWL resistance, active efflux, and mass-balance integrity (assuming $P_{\text{UWL}} = 30 \times 10^{-6}\text{ cm/s}$).

| Transport regime | $P_{\text{app},A\to B}$ ($10^{-6}\text{ cm/s}$) | $P_{\text{app},B\to A}$ ($10^{-6}\text{ cm/s}$) | Efflux ratio $ER$ | Recovery $R_{\text{MB}}$ | Shaking-speed sensitivity | Required diagnostic / optimization step |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Low passive (high TPSA/HBD) | $0.80$ | $0.85$ | $1.06$ | $94\%$ | None ($P_m \ll P_{\text{UWL}}$) | Lower $\text{HBD}$ count or intramolecularly mask polarity |
| Clean moderate passive | $10.0$ | $10.5$ | $1.05$ | $91\%$ | Mild | Meets typical preclinical permeability gate ($\ge 5$) |
| UWL-saturated lipophile | $25.0$ | $26.0$ | $1.04$ | $85\%$ | Strong ($P_{\text{app}}$ rises with rpm) | Further $\log D_{7.4}$ gains waste solubility without gain |
| Active apical efflux (P-gp) | $6.50$ | $19.5$ | $3.00$ | $86\%$ | Mild | Co-incubate zosuquidar/elacridar; test at $1\text{ }\mu\text{M}$ vs. $10\text{ }\mu\text{M}$ |
| Severe adsorption loss | $1.20$ (apparent) | $1.50$ (apparent) | $1.25$ | $42\%$ | Variable | Invalid $P_{\text{app}}$; add receiver BSA or low-bind glass inserts |

## 4. Worked Example: Synthetic Caco-2 Bidirectional Assay & Mass-Balance Audit

A synthetic small molecule is dosed at $C_0 = 10.0\text{ }\mu\text{M}$ ($1.00 \times 10^{-8}\text{ mol/cm}^3$) across a $A = 1.12\text{ cm}^2$ monolayer ($V_A = 0.500\text{ mL}$, $V_B = 1.50\text{ mL}$) for $t = 3{,}600\text{ s}$:
1. **$A \to B$ permeability:** Receiver accumulation is $Q_B = 262.08\text{ pmol}$ over $3{,}600\text{ s}$, giving steady-state flux $dQ/dt = 0.07280\text{ pmol/s} = 7.280 \times 10^{-14}\text{ mol/s}$:
   $$P_{\text{app},A\to B} = \frac{7.280 \times 10^{-14}\text{ mol/s}}{1.12\text{ cm}^2 \times 1.00 \times 10^{-8}\text{ mol/cm}^3} = 6.50 \times 10^{-6}\text{ cm/s}.$$
2. **Efflux ratio:** Parallel $B \to A$ testing yields $P_{\text{app},B\to A} = 19.5 \times 10^{-6}\text{ cm/s}$, giving
   $$ER = \frac{19.5}{6.50} = 3.00 > 2.50,$$
   flagging probable active apical efflux (requiring inhibitor co-incubation confirmation).
3. **Mass-balance closure and sink check:** At $t = 3{,}600\text{ s}$, measured concentrations are $C_{A,\text{end}} = 8.10\text{ }\mu\text{M}$ and $C_{B,\text{end}} = 0.1747\text{ }\mu\text{M}$ (matching $262.08\text{ pmol} / 1.50\text{ mL} = 0.17472\text{ }\mu\text{M}$). Initial moles are $0.500 \times 10.0 = 5.00\text{ nmol}$; recovered moles are $0.500(8.10) + 1.50(0.1747) = 4.050 + 0.2621 = 4.312\text{ nmol}$, giving
   $$R_{\text{MB}} = \frac{4.312}{5.00} \times 100\% = 86.24\% \ge 75\%,$$
   confirming acceptable recovery without severe adsorption. *Reconciliation note:* Receiver concentration reached only $0.1747 / 2.50 = 7.0\%$ of equilibrium $C_{\text{eq}} = 2.50\text{ }\mu\text{M}$ (clean sink back-flux condition), while total donor dropped by $19.0\%$ ($5.2\%$ transported plus $13.8\%$ unrecovered retention/binding); evaluating $P_{\text{app}}$ against the arithmetic donor mean $\bar{C}_A = 9.05\text{ }\mu\text{M}$ would give $7.18 \times 10^{-6}\text{ cm/s}$, bounding the modest recovery uncertainty.

## 5. Model Breakdown and Experimental Confounders

1. **Non-sink back-flux in long or high-$P_{\text{app}}$ incubations:** When $P_{\text{app}} > 20 \times 10^{-6}\text{ cm/s}$ over a $2\text{ h}$ incubation, $C_R$ quickly exceeds $20\text{–}40\%$ of $C_{\text{eq}}$, causing the linear sink formula to underestimate true permeability substantially unless replaced by the non-sink logarithmic inversion or shorter sampling intervals ($30\text{–}60\text{ min}$).
2. **Asymmetric recovery distorting $ER$:** Because the apical and basolateral chambers differ in volume ($0.5\text{ mL}$ vs. $1.5\text{ mL}$) and surface-area-to-volume ratio, asymmetric plastic adsorption or filter retention can produce $ER > 2.5$ or $ER < 0.5$ even without active transporters; bidirectional recovery ($R_{\text{MB},A\to B}$ and $R_{\text{MB},B\to A}$) must both exceed $75\%$.
3. **Transporter saturation at excessive $C_0$:** Screening at $50\text{ }\mu\text{M}$ to ease LC-MS detection saturates P-gp ($K_{m,\text{eff}}$ often $1\text{–}10\text{ }\mu\text{M}$), compressing $ER$ toward $1.0$ and yielding false negatives for efflux liability.
4. **Compromised tight junctions:** Monolayer holes or compound cytotoxicity open paracellular leaks that elevate $P_{\text{app},A\to B}$ artificially; every Transwell insert must pass pre- and post-assay transepithelial electrical resistance ($\text{TEER}$) and paracellular marker (e.g., Lucifer Yellow) exclusion checks.

## 6. Model Assumptions and Scope Boundaries

Linear sink equations assume $<10\%$ receiver equilibration, intact monolayer tight junctions, mass-balance recovery $\ge 75\%$, and nonsaturating linear transport. Polarized Caco-2 monolayers differ in transporter and metabolizing-enzyme expression profiles from heterogeneous native tissues. All numerical constants represent synthetic preclinical in-vitro transport exercises and provide no human bioavailability, clinical trial, regulatory submission, prescribing, medical-advice, commercialization, or human dosing guidance.
