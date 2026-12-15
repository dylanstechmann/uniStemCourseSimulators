# In-Vitro Permeability, Efflux Ratios, and Transwell Mass-Balance Closure

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. Apparent Permeability ($P_{\text{app}}$) and Sink Conditions

Passive transcellular membrane permeation and active transporter-mediated efflux are quantified preclinically using artificial lipid membranes (PAMPA) or polarized epithelial monolayers (such as Caco-2 or MDCK) mounted on permeable Transwell inserts separating apical ($A$) and basolateral ($B$) chambers. Under initial sink conditions ($C_{\text{receiver}}(t) \ll C_{\text{donor}}(0)$ so back-flux is negligible), the steady-state molar appearance rate $dQ/dt$ in the receiver compartment yields the apparent permeability coefficient $P_{\text{app}}$ ($\text{cm/s}$):

$$P_{\text{app}} = \frac{dQ / dt}{A\,C_0},$$

where $A$ is the membrane surface area ($\text{cm}^2$) and $C_0$ is the initial donor concentration. When $dQ/dt$ is expressed in $\text{pmol/s}$ ($10^{-12}\text{ mol/s}$), $A$ in $\text{cm}^2$, and $C_0$ in $\mu\text{M}$ ($10^{-6}\text{ mol/L} = 10^{-9}\text{ mol/cm}^3$), dividing gives $P_{\text{app}}$ in units of $10^{-3}\text{ cm/s}$; multiplying by $1000$ reports $P_{\text{app}}$ in standard units of $10^{-6}\text{ cm/s}$.

## 2. Transwell Mass-Balance Recovery and Non-Specific Plastic Binding

Lipophilic compounds frequently adsorb onto polystyrene well walls, filter membranes, or intracellular lipids, or undergo cellular esterase/CYP metabolism during incubation. Measuring only receiver appearance without assaying post-incubation donor concentration $C_{D,\text{end}}$ and receiver concentration $C_{R,\text{end}}$ can dramatically underestimate $P_{\text{app}}$. Fractional mass-balance recovery ($R_{\text{MB}}$) is

$$R_{\text{MB}} = \frac{V_D\,C_{D,\text{end}} + V_R\,C_{R,\text{end}}}{V_D\,C_0} \times 100\%,$$

where $V_D$ and $V_R$ are donor and receiver chamber volumes. Recoveries below $70\text{–}75\%$ invalidate naive $P_{\text{app}}$ calculations using nominal $C_0$; replacing $C_0$ with the geometric or arithmetic mean of donor concentration over the interval partially diagnoses depletion, while serum-protein supplementation or glass/low-bind inserts diagnose plastic adsorption.

## 3. Bidirectional Efflux Ratio ($ER$) and Unstirred Water Layer Limits

Comparing basolateral-to-apical ($B \to A$) transport against apical-to-basolateral ($A \to B$) transport detects active apical efflux transporters such as P-glycoprotein (P-gp / MDR1) or BCRP:

$$ER = \frac{P_{\text{app}, B\to A}}{P_{\text{app}, A\to B}}.$$

Under pure passive diffusion without pH gradient, $ER \approx 1.0$. An efflux ratio $ER > 2.0\text{–}2.5$ that collapses back toward $1.0$ upon co-incubation with a selective transporter inhibitor confirms active efflux liability.

Additionally, total permeation resistance sums the aqueous unstirred water layer (UWL) resistances on both sides of the monolayer and the intrinsic membrane resistance:

$$\frac{1}{P_{\text{app}}} = \frac{1}{P_{\text{UWL}}} + \frac{1}{P_m}.$$

Because $P_{\text{UWL}} \sim D_{\text{aq}} / h_{\text{UWL}}$ is bounded near $20\text{–}50 \times 10^{-6}\text{ cm/s}$ under standard shaking speeds, highly lipophilic compounds ($P_m \gg P_{\text{UWL}}$) hit an upper UWL ceiling where $P_{\text{app}}$ saturates regardless of further increases in $\log D_{7.4}$.

## 4. Worked Example: Synthetic Caco-2 Bidirectional Assay & Mass-Balance Audit

A synthetic small molecule is dosed at $C_0 = 10.0\text{ }\mu\text{M}$ across a $A = 1.12\text{ cm}^2$ monolayer ($V_A = 0.500\text{ mL}$, $V_B = 1.50\text{ mL}$) for $3600\text{ s}$:
1. **$A \to B$ permeability:** Receiver accumulation is $Q_B = 262.08\text{ pmol}$ over $3600\text{ s}$ ($dQ/dt = 0.07280\text{ pmol/s}$):
   $$P_{\text{app},A\to B} = \frac{0.07280 \times 10^{-12}\text{ mol/s}}{1.12\text{ cm}^2 \times 1.00 \times 10^{-8}\text{ mol/cm}^3} = 6.50 \times 10^{-6}\text{ cm/s}.$$
2. **Efflux ratio:** Parallel $B \to A$ testing yields $P_{\text{app},B\to A} = 19.5 \times 10^{-6}\text{ cm/s}$, giving
   $$ER = \frac{19.5}{6.50} = 3.00 > 2.50,$$
   flagging active apical efflux.
3. **Mass-balance closure:** At $t = 3600\text{ s}$, measured concentrations are $C_{A,\text{end}} = 8.10\text{ }\mu\text{M}$ and $C_{B,\text{end}} = 0.1747\text{ }\mu\text{M}$. Initial moles are $0.500 \times 10.0 = 5.00\text{ nmol}$; recovered moles are $0.500(8.10) + 1.50(0.1747) = 4.050 + 0.2621 = 4.312\text{ nmol}$, so
   $$R_{\text{MB}} = \frac{4.312}{5.00} \times 100\% = 86.24\% \ge 75\%,$$
   confirming acceptable recovery without severe plastic adsorption.

## 5. Model Assumptions and Scope Boundaries

The linear sink equation assumes $<10\%$ donor depletion and receiver concentration remaining well below $10\%$ of donor concentration; longer incubations require the exact non-sink exponential approach equation. Caco-2 monolayers underexpress certain metabolizing enzymes and overexpress specific efflux pumps relative to heterogeneous native epithelia. All quantities are synthetic in-vitro transport exercises and provide no human bioavailability or dosing guidance.
