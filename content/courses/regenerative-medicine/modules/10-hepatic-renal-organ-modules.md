# Parenchymal Organ-Module Models I: Hepatic Clearance & Renal Filtration Surrogates

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Functional Parenchymal Metrics Beyond Cell Viability

Alive cells are not automatically a functional organ construct. Engineered hepatic and renal tissue modules must perform quantitative **mass-balance transport and transformation**—clearing solutes via enzymatic metabolism (hepatic constructs) or generating selective filtrate via hydraulic-oncotic Starling forces and tubular reabsorption (renal constructs). Modeling these modules connects cellular intrinsic capacity directly to organ-module perfusion rates.

## 2. Hepatic Construct Clearance: Well-Stirred vs. Parallel-Tube Limits

Consider a perfused hepatic bioreactor module receiving volumetric flow $Q_H$ ($\text{mL/min}$) with inlet solute concentration $C_{\text{in}}$, unbound fraction $f_u$, and total intrinsic metabolic clearance $CL_{\text{int}} = N_{\text{hep}} \cdot cl_{\text{cell}}$ (cell count times single-cell enzymatic $V_{\text{max}}/K_m$).

Two bounding flow-mixing models predict outlet concentration $C_{\text{out}}$, extraction ratio $E_H = (C_{\text{in}} - C_{\text{out}}) / C_{\text{in}}$, and module clearance $CL_H = Q_H E_H$:
1. **Well-stirred (venous equilibrium) model**, assuming instantaneous internal mixing so intracellular enzyme sees $C_{\text{out}}$:
   $$E_{H,\text{WS}} = \frac{f_u CL_{\text{int}}}{Q_H + f_u CL_{\text{int}}}, \qquad CL_{H,\text{WS}} = \frac{Q_H f_u CL_{\text{int}}}{Q_H + f_u CL_{\text{int}}}.$$
2. **Parallel-tube (plug-flow sinusoid) model**, assuming exponential axial depletion along unmixed channels:
   $$E_{H,\text{PT}} = 1 - \exp\!\left(-\frac{f_u CL_{\text{int}}}{Q_H}\right), \qquad CL_{H,\text{PT}} = Q_H \left[1 - \exp\!\left(-\frac{f_u CL_{\text{int}}}{Q_H}\right)\right].$$

Inspect the two physical limits using the **extraction number** $N_E = f_u CL_{\text{int}} / Q_H$:
- **Capacity-limited ($N_E \ll 1$):** Both models converge to $CL_H \approx f_u CL_{\text{int}}$ (doubling viable hepatocyte number doubles clearance).
- **Flow-limited ($N_E \gg 1$):** Both converge to $CL_H \approx Q_H$ ($E_H \to 1$); adding more cells cannot raise clearance unless perfusion flow $Q_H$ also increases! Moreover, for intermediate $N_E$, $E_{H,\text{PT}} > E_{H,\text{WS}}$ because upstream cells in plug flow see higher substrate concentration $C_{\text{in}}$.

## 3. Renal Construct Ultrafiltration and Tubular Reabsorption Balance

A synthetic glomerular–tubular module combines a **filtration barrier** (ultrafiltration coefficient $K_f$, reflection coefficient $\sigma_p \approx 1$ for albumin) with an active **tubular epithelium**. Net filtration rate ($GFR_{\text{mod}}$) obeys the Starling balance averaged along the glomerular capillary:

$$GFR_{\text{mod}} = K_f \Delta P_{\text{net}} = K_f \left[(P_{\text{GC}} - P_{\text{BS}}) - (\pi_{\text{GC}} - \pi_{\text{BS}})\right],$$

where $P_{\text{GC}}$ and $P_{\text{BS}}$ are hydrostatic pressures in the capillary and Bowman's space, and $\pi_{\text{GC}}$ and $\pi_{\text{BS}}$ are oncotic pressures.

Filtered load of solute $X$ (assuming sieving coefficient $s_X = 1$) is $F_X = GFR_{\text{mod}} \cdot P_X$, where $P_X$ is perfusate concentration. If the synthetic proximal-tubule channel reabsorbs solute at net flux $T_{\text{reab},X}$ (bounded by active transporter capacity $T_{\text{max},X}$), **urinary-channel excretion rate** is:

$$E_X = F_X - T_{\text{reab},X}, \qquad \text{fractional reabsorption } FR_X = \frac{T_{\text{reab},X}}{F_X}, \qquad \text{fractional excretion } FE_X = 1 - FR_X.$$

## 4. Worked Example: Hepatic Mixing Bounds and Renal Starling–Tubular Balance

1. **Hepatic module:** Suppose $Q_H = 12.0\text{ mL/min}$, $f_u = 0.50$, and $CL_{\text{int}} = 24.0\text{ mL/min}$, so $f_u CL_{\text{int}} = 12.0\text{ mL/min}$ ($N_E = 1.00$).
   - Well-stirred: $E_{H,\text{WS}} = 12.0 / (12.0 + 12.0) = 0.500$, $CL_{H,\text{WS}} = 6.00\text{ mL/min}$.
   - Parallel-tube: $E_{H,\text{PT}} = 1 - e^{-1.00} = 1 - 0.3679 = 0.6321$, $CL_{H,\text{PT}} = 12.0 \times 0.6321 = 7.585\text{ mL/min}$.
2. **Renal module:** Suppose $K_f = 0.250\text{ mL}/(\text{min}\cdot\text{mmHg})$, $P_{\text{GC}} = 48.0\text{ mmHg}$, $P_{\text{BS}} = 12.0\text{ mmHg}$, $\pi_{\text{GC}} = 24.0\text{ mmHg}$, and $\pi_{\text{BS}} = 0.0\text{ mmHg}$.
   - Net filtration pressure: $\Delta P_{\text{net}} = (48.0 - 12.0) - (24.0 - 0.0) = 12.0\text{ mmHg}$.
   - Module filtration rate: $GFR_{\text{mod}} = 0.250 \times 12.0 = 3.00\text{ mL/min}$.
   - For a freely filtered model solute at $P_X = 5.00\text{ mmol/L}$ ($5.00\ \mu\text{mol/mL}$), filtered load is $F_X = 3.00 \times 5.00 = 15.0\ \mu\text{mol/min}$. If tubular transport saturates at $T_{\text{max},X} = 12.0\ \mu\text{mol/min}$, then excretion is $E_X = 15.0 - 12.0 = 3.00\ \mu\text{mol/min}$ and fractional excretion is $FE_X = 3.00 / 15.0 = 0.200$ ($20.0\%$).

## 5. Model Boundaries

Both models assume linear first-order enzyme kinetics ($C \ll K_m$), uniform solute distribution across perfused channels, and axial-averaged glomerular oncotic pressure (neglecting filtration equilibrium along high-$K_f$ capillaries). All rates are synthetic organ-module parameters and establish no human physiological dosing or renal replacement protocol.
