# Parenchymal Organ-Module Models I: Hepatic Clearance & Renal Filtration Surrogates

**Course:** Regenerative Medicine (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Functional Parenchymal Metrics Beyond Cell Viability

Alive cells are not automatically a functional organ construct. Engineered hepatic and renal tissue modules must perform quantitative **mass-balance transport and transformation**—clearing solutes via enzymatic metabolism (hepatic bioreactors) or generating selective ultrafiltrate via hydraulic–oncotic Starling forces and active tubular reabsorption (renal bioreactors). Modeling these hollow-fiber modules links cellular enzymatic and transporter capacities directly to macro-scale perfusate flow rates.

## First-Principles Derivation

### A. Well-Mixed vs. Plug-Flow Hollow-Fiber Hepatic Bioreactor Clearance

Consider a perfused hollow-fiber hepatic bioreactor receiving volumetric perfusate flow $Q$ (also written $Q_H$, $\text{mL/min}$) at inlet solute concentration $C_{\text{in}}$, unbound fraction $f_u$, and total intrinsic first-order metabolic clearance $\text{CL}_{\text{int,eff}} = f_u \text{CL}_{\text{int}} = f_u N_{\text{hep}} (V_{\max} / K_m)$ (for an unbound model solute with $f_u = 1$, $\text{CL}_{\text{int,eff}} = \text{CL}_{\text{int}}$). Define the **extraction ratio** $E = (C_{\text{in}} - C_{\text{out}}) / C_{\text{in}}$ and overall **module clearance** $\text{CL} = Q E$.

**1. Well-Mixed (CSTR / Venous Equilibrium) Bound:**
Assume rapid radial and axial recirculation inside the extracapillary shell so every hepatocyte experiences the uniform outlet concentration $C_{\text{out}}$. Steady-state solute mass conservation equates net convective inflow minus metabolic elimination to zero:

$$Q C_{\text{in}} - Q C_{\text{out}} - \text{CL}_{\text{int,eff}} C_{\text{out}} = 0 \implies C_{\text{out}} \left(Q + \text{CL}_{\text{int,eff}}\right) = Q C_{\text{in}}.$$

Solving for the surviving concentration ratio $C_{\text{out}} / C_{\text{in}} = \frac{Q}{Q + \text{CL}_{\text{int,eff}}}$ yields the well-mixed extraction ratio and clearance:

$$E_{\text{WM}} = 1 - \frac{C_{\text{out}}}{C_{\text{in}}} = \frac{\text{CL}_{\text{int,eff}}}{Q + \text{CL}_{\text{int,eff}}}, \qquad \text{CL}_{\text{WM}} = Q E_{\text{WM}} = \frac{Q\,\text{CL}_{\text{int,eff}}}{Q + \text{CL}_{\text{int,eff}}}$$

(written $\text{CL}_{\text{WM}} = \frac{Q\,\text{CL}_{\text{int}}}{Q + \text{CL}_{\text{int}}}$ for $f_u = 1$).

**2. Plug-Flow (PFR / Parallel-Tube Sinusoid) Bound:**
Now model the hollow-fiber bundle as $M$ unmixed parallel axial channels of length $L$ with negligible axial dispersion ($\text{Pe}_z \gg 1$) and uniformly distributed enzymatic capacity $\text{CL}_{\text{int,eff}} / L$ per unit length. Over an infinitesimal axial slice $[z, z + dz]$, solute depletion obeys:

$$Q\, C(z) - Q\, C(z + dz) - \left(\frac{\text{CL}_{\text{int,eff}}}{L}\, dz\right) C(z) = 0 \implies \frac{dC}{dz} = -\frac{\text{CL}_{\text{int,eff}}}{Q L}\, C(z).$$

Separating variables and integrating from inlet $z = 0$ ($C = C_{\text{in}}$) to outlet $z = L$ ($C = C_{\text{out}}$):

$$\int_{C_{\text{in}}}^{C_{\text{out}}} \frac{dC}{C} = -\frac{\text{CL}_{\text{int,eff}}}{Q L} \int_0^L dz \implies \ln\!\left(\frac{C_{\text{out}}}{C_{\text{in}}}\right) = -\frac{\text{CL}_{\text{int,eff}}}{Q} \implies \frac{C_{\text{out}}}{C_{\text{in}}} = \exp\!\left(-\frac{\text{CL}_{\text{int,eff}}}{Q}\right).$$

Thus the plug-flow extraction ratio and clearance are:

$$E_{\text{PF}} = 1 - \exp\!\left(-\frac{\text{CL}_{\text{int,eff}}}{Q}\right), \qquad \text{CL}_{\text{PF}} = Q \left[1 - \exp\!\left(-\frac{\text{CL}_{\text{int,eff}}}{Q}\right)\right]$$

(written $\text{CL}_{\text{PF}} = Q (1 - e^{-\text{CL}_{\text{int}} / Q})$ when $f_u = 1$).

### B. Rigorous Extraction-Ratio Bounds and Limiting Regimes

Introduce the dimensionless **extraction number** (hepatic Damköhler number) $N_E = \frac{\text{CL}_{\text{int,eff}}}{Q} > 0$. By strict convexity of the exponential function, $e^{N_E} > 1 + N_E$ for all $N_E > 0$. Taking reciprocals reverses the inequality:

$$e^{-N_E} < \frac{1}{1 + N_E} \implies E_{\text{PF}} = 1 - e^{-N_E} > 1 - \frac{1}{1 + N_E} = \frac{N_E}{1 + N_E} = E_{\text{WM}}.$$

Physically, plug-flow perfusion always extracts strictly more solute than a well-mixed module of identical cell mass and flow rate because upstream hepatocytes see elevated inlet concentration $C_{\text{in}}$ rather than diluted outlet concentration $C_{\text{out}}$. Any real hollow-fiber cartridge with intermediate axial dispersion ($0 < \text{Pe}_z < \infty$) is therefore strictly bracketed:

$$\text{CL}_{\text{WM}} \le \text{CL}_{\text{actual}} \le \text{CL}_{\text{PF}}.$$

Inspect the asymptotic bounds:
- **Capacity-limited regime ($N_E \ll 1$):** Expanding both models to first order gives $E_{\text{WM}} \approx N_E$ and $E_{\text{PF}} \approx N_E$, so $\text{CL} \approx \text{CL}_{\text{int,eff}}$; clearance scales linearly with viable cell count and is insensitive to flow mixing.
- **Flow-limited regime ($N_E \gg 1$):** Both models saturate at $E \to 1$ and $\text{CL} \to Q$; seeding additional cells cannot increase clearance unless perfusion rate $Q$ rises.
- **Peak mixing divergence:** Differentiating $\Delta E(N_E) = (1 - e^{-N_E}) - \frac{N_E}{1 + N_E}$ sets $e^{-N_E} = (1 + N_E)^{-2}$, peaking at $N_E \approx 2.513$ where plug flow outperforms well-mixed extraction by $\Delta E_{\max} = 0.2036$ ($20.4$ percentage points)!

### C. Renal Hollow-Fiber Starling Ultrafiltration and Tubular Mass Balance

In a synthetic glomerular–tubular hollow-fiber module (ultrafiltration coefficient $K_f$, protein reflection coefficient $\sigma_p \approx 1$), net ultrafiltration rate ($GFR_{\text{mod}}$) obeys the Starling hydrostatic–oncotic balance:

$$GFR_{\text{mod}} = K_f \Delta P_{\text{net}} = K_f \left[(P_{\text{GC}} - P_{\text{BS}}) - (\pi_{\text{GC}} - \pi_{\text{BS}})\right].$$

Because impermeable proteins concentrate as protein-free ultrafiltrate exits along the fiber, capillary oncotic pressure rises axially with local filtration fraction $\text{FF}(z) = Q_{\text{filt}}(z) / Q_{\text{plasma,in}}$ roughly as $\pi_{\text{GC}}(z) \approx \pi_0 / (1 - \text{FF}(z))$. Filtration ceases once **filtration equilibrium** ($\Delta P_{\text{net}} = 0$) is reached, establishing a thermodynamic ceiling $\text{FF}_{\max} = 1 - \frac{\pi_0}{P_{\text{GC}} - P_{\text{BS}}}$.

For a freely filtered solute $X$ (sieving coefficient $s_X = 1$) at perfusate concentration $P_X$, filtered load is $F_X = GFR_{\text{mod}} \cdot P_X$. Downstream tubular epithelium reabsorbs solute at flux $T_{\text{reab},X} = \min(F_X, T_{\max,X})$, giving net excretion $E_X = F_X - T_{\text{reab},X}$, fractional reabsorption $FR_X = T_{\text{reab},X} / F_X$, and fractional excretion $FE_X = 1 - FR_X$.

## Quantitative Scaling & Regime Comparison

| Organ-Module Regime | Dimensionless Parameter | Governing Equation / Bound | Sensitivity to Cell Count vs. Flow | Primary Design Limit |
| --- | --- | --- | --- | --- |
| Hepatic capacity-limited | $N_E = f_u \text{CL}_{\text{int}} / Q \ll 1$ | $\text{CL}_{\text{WM}} \approx \text{CL}_{\text{PF}} \approx f_u \text{CL}_{\text{int}}$ | Proportional to viable cell mass $N_{\text{hep}}$ | Low enzymatic activity or loss of CYP differentiation |
| Hepatic intermediate mixing | $N_E \approx 0.5\text{–}5.0$ | $\text{CL}_{\text{WM}} < \text{CL}_{\text{actual}} < \text{CL}_{\text{PF}}$ | Sensitive to both flow distribution and cell mass | Peak $20.4\%$ extraction gap at $N_E \approx 2.51$ |
| Hepatic flow-limited | $N_E = f_u \text{CL}_{\text{int}} / Q \gg 1$ | $E \to 1$, $\text{CL} \to Q$ | Proportional to flow $Q$; blind to extra cells | Pumping shear and oxygen supply cap maximum $Q$ |
| Renal pressure-limited | $\text{FF} < \text{FF}_{\max}$, $F_X \le T_{\max,X}$ | $GFR_{\text{mod}} = K_f \Delta P_{\text{net}}$, $E_X = 0$ | Complete reabsorption ($FR_X = 1$, $FE_X = 0$) | Membrane fouling lowers $K_f$ over time |
| Renal splay / overflow | Filtered load $F_X > T_{\max,X}$ | $E_X = F_X - T_{\max,X}$, $FE_X = 1 - T_{\max,X}/F_X$ | Linear spillover above transport maximum | Insufficient tubular cell density or apical polarization |

## 4. Worked Example: Hepatic Mixing Bounds and Renal Starling–Tubular Balance

1. **Hepatic module:** Suppose $Q_H = 12.0\text{ mL/min}$, $f_u = 0.50$, and $\text{CL}_{\text{int}} = 24.0\text{ mL/min}$, so $f_u \text{CL}_{\text{int}} = 12.0\text{ mL/min}$ ($N_E = 1.00$).
   - Well-stirred: $E_{\text{WM}} = 12.0 / (12.0 + 12.0) = 0.500$, $\text{CL}_{\text{WM}} = 6.00\text{ mL/min}$.
   - Plug-flow: $E_{\text{PF}} = 1 - e^{-1.00} = 0.6321$, $\text{CL}_{\text{PF}} = 12.0 \times 0.6321 = 7.585\text{ mL/min}$ ($26.4\%$ higher clearance solely from eliminating axial back-mixing).
2. **Renal module:** Suppose $K_f = 0.250\text{ mL}/(\text{min}\cdot\text{mmHg})$, $P_{\text{GC}} = 48.0\text{ mmHg}$, $P_{\text{BS}} = 12.0\text{ mmHg}$, $\pi_{\text{GC}} = 24.0\text{ mmHg}$, and $\pi_{\text{BS}} = 0.0\text{ mmHg}$.
   - Net filtration pressure: $\Delta P_{\text{net}} = (48.0 - 12.0) - (24.0 - 0.0) = 12.0\text{ mmHg}$, giving $GFR_{\text{mod}} = 0.250 \times 12.0 = 3.00\text{ mL/min}$.
   - At perfusate concentration $P_X = 5.00\text{ mmol/L}$ ($5.00\ \mu\text{mol/mL}$), filtered load is $F_X = 15.0\ \mu\text{mol/min}$. Saturating tubular reabsorption at $T_{\max,X} = 12.0\ \mu\text{mol/min}$ yields excretion $E_X = 3.00\ \mu\text{mol/min}$ and fractional excretion $FE_X = 0.200$ ($20.0\%$).

## Model Breakdown & Experimental Confounders

1. **Michaelis–Menten enzyme saturation ($C \gtrsim K_m$):** Both linear clearance formulas assume first-order kinetics ($C \ll K_m$). When inlet substrate approaches or exceeds $K_m$, upstream plug-flow hepatocytes saturate to zero-order velocity $V_{\max}$, collapsing the advantage of $\text{CL}_{\text{PF}}$ over $\text{CL}_{\text{WM}}$.
2. **Extracapillary shell mass-transfer resistance and channeling:** In hollow-fiber cartridges, solutes must diffuse across porous polymer walls before reaching outer-shell hepatocytes; membrane permeability limits and uneven fiber packing create flow maldistribution that drags real clearance below $\text{CL}_{\text{PF}}$ and can even fall below ideal $\text{CL}_{\text{WM}}$.
3. **Metabolic zonation along the sinusoid axis:** Native hepatic sinusoids segregate periportal (oxidative, urea-cycle) and pericentral (CYP-rich) phenotypes along an axial oxygen gradient; hypoxic depletion at the outlet of a long plug-flow bioreactor suppresses downstream enzyme activity rather than keeping $\text{CL}_{\text{int}} / L$ constant.
4. **Non-specific polymer adsorption and protein fouling:** Hydrophobic solutes adsorb onto silicone tubing and polysulfone fibers—masquerading as elevated apparent hepatic clearance $E$ if acellular blank cartridges are not subtracted—while albumin fouling steadily lowers renal $K_f$ and shifts oncotic pressure.
5. **Non-clinical scope boundary:** All clearance, filtration, and reabsorption models are synthetic educational tools and establish no human dosing, dialysis prescription, or clinical organ-support protocol.
