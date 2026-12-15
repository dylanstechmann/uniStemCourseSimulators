# Cumulative Quantitative Synthesis: Coupled Assay Conservation and QSP Limits

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. End-to-End Preclinical Evidence Chaining

Robust preclinical translation chains measurements across distinct physical scales—from microplate quality controls and biophysical binding kinetics to cellular permeability and enzymatic clearance—while enforcing mass conservation and consistent thermodynamic units at every link. Breaking unit consistency or omitting unbound-fraction corrections at a single intermediate step propagates multiplicative errors downstream into mechanistic quantitative systems pharmacology (QSP) models.

Consider chaining five sequential preclinical checks on a single synthetic lead molecule:
1. **Primary screen fidelity:** $Z'$-factor and $\text{SSMD}$ establish whether observed signal separation supports quantitative $\text{IC}_{50}$ fitting rather than plate noise.
2. **Intrinsic affinity & thermodynamics:** Correcting $\text{IC}_{50}$ for enzyme depletion ($[E]_T/2$) and substrate competition ($1 + [S]/K_m$) yields intrinsic $K_i$, which cross-checks against SPR $k_{\text{off}}/k_{\text{on}}$ and ITC $\Delta G^\circ = RT\ln K_D$.
3. **Efficiency & permeation:** Converting $K_i$ to $pK_i$ yields $\text{LLE} = pK_i - \log D_{7.4}$, while Transwell flux closure ($R_{\text{MB}}$) validates $P_{\text{app},A\to B}$ and efflux ratio $ER$.
4. **Clearance & occupancy:** Correcting substrate depletion $k_{\text{dep}}$ by $f_{u,\text{inc}}$ yields $CL_{\text{int,u}}$ and isolated organ-perfusion extraction $E_H$, while $f_{u,\text{assay}}$ converts total assay concentration into free concentration $C_u$ driving occupancy $\theta = C_u/(C_u + K_D)$.
5. **Statistical validity:** Cluster design effects $\text{DEFF} = 1 + (m - 1)\rho$ and BH FDR thresholds determine whether the observed pathway effect represents genuine biological modulation or Winner's curse inflation.

## 2. Asymptotic Limiting Checks Across Discovery Equations

Before trusting any multi-step QSP spreadsheet or script, verify four exact asymptotic limits:
- **Zero-noise HTS limit ($\sigma_p, \sigma_n \to 0$):** $Z' \to 1.0$, whereas overlapping means ($\mu_p \to \mu_n$) drive $Z' \to -\infty$.
- **Zero-substrate and tight-binding floors:** As $[S]/K_m \to 0$ with $[E]_T \to 0$, $\text{IC}_{50} \to K_i$; as $K_i^{\text{app}} \to 0$ at fixed enzyme $[E]_T$, $\text{IC}_{50} \to [E]_T/2$ (stoichiometric titration limit).
- **Extraction saturation limits:** In the well-stirred perfusion model $E_H = \frac{f_{u,b} CL_{\text{int,u}}}{Q_H + f_{u,b} CL_{\text{int,u}}}$, as $f_{u,b} CL_{\text{int,u}} \ll Q_H$, $E_H \approx f_{u,b} CL_{\text{int,u}} / Q_H$ (enzyme-limited); as $f_{u,b} CL_{\text{int,u}} \gg Q_H$, $E_H \to 1$ and $CL_H \to Q_H$ (perfusion-limited).
- **Pseudoreplication floor ($m \to \infty$):** Infinite technical replicates per biological batch yield $\text{Var}(\bar{Y}) \to \sigma_b^2 / N > 0$, never zero.

## 3. Worked Example: Synthetic Integrated Preclinical Audit

A synthetic small molecule enters integrated audit with $[E]_T = 10.0\text{ nM}$, $[S]/K_m = 4.00$, observed Morrison $\text{IC}_{50} = 45.0\text{ nM}$, $\log D_{7.4} = 2.40$, Caco-2 $P_{\text{app},A\to B} = 9.00 \times 10^{-6}\text{ cm/s}$ ($P_{\text{app},B\to A} = 13.5 \times 10^{-6}\text{ cm/s}$), hepatocyte $k_{\text{dep}} = 0.0180\text{ min}^{-1}$ ($C_{\text{cell}} = 1.00 \times 10^6\text{ cells/mL}$, $f_{u,\text{inc}} = 0.60$), and cellular assay $f_{u,\text{assay}} = 0.250$:
1. **Intrinsic $K_i$:** $K_i^{\text{app}} = \text{IC}_{50} - [E]_T/2 = 45.0 - 5.00 = 40.0\text{ nM}$, so $K_i = 40.0 / (1 + 4.00) = 8.00\text{ nM}$ ($pK_i = 9 - \log_{10} 8.00 = 8.0969$).
2. **Efficiency & efflux:** $\text{LLE} = 8.0969 - 2.40 = 5.6969$, and $ER = 13.5 / 9.00 = 1.50$.
3. **Clearance & isolated perfusion extraction:** $CL_{\text{int,u}} = \frac{0.0180 \times 1000}{1.00 \times 0.60} = 30.0\text{ }\mu\text{L/(min}\cdot 10^6\text{ cells)}$. Scaling across $2.00 \times 10^9\text{ cells}$ gives $CL_{\text{int,u,total}} = 60.0\text{ mL/min}$; with $f_{u,b} = 0.150$ and $Q_H = 18.0\text{ mL/min}$, $E_{H,\text{WS}} = \frac{9.00}{18.0 + 9.00} = 0.3333$.
4. **Target occupancy at $C_{\text{total}} = 128\text{ nM}$:** $C_u = 0.250 \times 128 = 32.0\text{ nM}$, yielding $\theta = \frac{32.0}{32.0 + 8.00} = 0.800$.

## 4. Model Assumptions and Scope Boundaries

Chaining linearized steady-state models neglects non-stationary intracellular accumulation, metabolite inhibition, and time-dependent enzyme inactivation. Every parameter above is synthetic and non-clinical; human dosing, clinical efficacy prediction, regulatory submission, and product distribution are explicitly excluded.
