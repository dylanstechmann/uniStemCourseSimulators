# Transwell and MPS Barrier Transport: Apparent Permeability, Mass Balance, and Efflux Polarity

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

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

## 4. Worked Example: Synthetic Series Permeability, Efflux Ratio, and Recovery Audit

Consider a synthetic compound dosed at $C_0 = 10.0\ \mu\text{M}$ ($10.0\text{ nmol/cm}^3$) into a donor chamber ($V_d = 0.200\text{ cm}^3$, $A_{\text{mem}} = 0.330\text{ cm}^2$) with receiver appearance rate $dQ/dt = 6.60 \times 10^{-5}\text{ nmol/s}$ ($A \to B$) and $2.31 \times 10^{-4}\text{ nmol/s}$ ($B \to A$):

1. **Apparent permeability ($A \to B$ and $B \to A$):** $P_{\text{app}}(A \to B) = \frac{6.60 \times 10^{-5}}{0.330 \times 10.0} = 2.00 \times 10^{-5}\text{ cm/s}$, and $P_{\text{app}}(B \to A) = \frac{2.31 \times 10^{-4}}{0.330 \times 10.0} = 7.00 \times 10^{-5}\text{ cm/s}$, giving efflux ratio $\text{ER} = 7.00 / 2.00 = 3.50$.
2. **Insert resistance correction:** If blank cell-free insert-plus-UBL permeability is $P_{\text{blank}} = 1.00 \times 10^{-4}\text{ cm/s}$, true cellular permeability in $A \to B$ is $\frac{1}{P_{\text{cell}}} = \frac{1}{2.00 \times 10^{-5}} - \frac{1}{1.00 \times 10^{-4}} = 4.00 \times 10^4\text{ s/cm}$, so $P_{\text{cell}} = 2.50 \times 10^{-5}\text{ cm/s}$.
3. **Mass balance:** Over $3600\text{ s}$, $M_{\text{dosed}} = 2.00\text{ nmol}$. If $M_{\text{donor,end}} = 1.52\text{ nmol}$, $M_{\text{receiver,end}} = 0.24\text{ nmol}$, and $M_{\text{cell}} = 0.08\text{ nmol}$, recovery is $R_{\text{MB}} = (1.52 + 0.24 + 0.08)/2.00 = 0.920$ ($92.0\%$).

## 5. Model Assumptions and Scope Boundaries

Linear $P_{\text{app}}$ extraction assumes constant donor concentration, negligible intracellular metabolic loss during the sampling interval, and intact monolayer confluence. All permeability values are synthetic benchmarking quantities and do not establish biopharmaceutics classification waivers, clinical bioavailability, or regulatory approval.
