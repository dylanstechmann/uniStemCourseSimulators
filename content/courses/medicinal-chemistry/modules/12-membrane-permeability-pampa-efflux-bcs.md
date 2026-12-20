# Membrane Permeability: PAMPA $P_e$, Caco-2 Efflux Ratio ($ER$), and Unbound Brain Partition ($K_{p,uu}$)

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Passive Diffusion, Polarized Active Efflux, and BCS Coupling

Traversing intestinal enterocytes, cell membranes, or the tight-junction blood–brain barrier (BBB) requires balancing passive diffusion against active ATP-dependent efflux and dissolution. **Parallel Artificial Membrane Permeability Assay (PAMPA)** isolates passive flux across an artificial lipid filter separating donor ($V_D$) and acceptor ($V_A$) chambers without transporter interference. Living polarized monolayers (**Caco-2**, **MDR1-MDCK**) layer apical efflux pumps—chiefly **P-glycoprotein (P-gp / MDR1)** and **BCRP**—onto passive diffusion, quantified by the bidirectional **Efflux Ratio ($ER$)** and unbound brain-to-plasma partition **$K_{p,uu}$**.

Reducing hydrogen-bond donors ($\text{HBD} \le 1\text{–}2$), holding $\text{TPSA} \le 90\text{ \AA}^2$, masking $\text{NH}/\text{OH}$ via intramolecular H-bonding, or lowering basic $\text{p}K_a$ suppresses P-gp efflux and boosts passive permeation. Macroscopically, the **Biopharmaceutics Classification System (BCS)** maps solubility, permeability, and particle dissolution onto three dimensionless transport numbers ($D_o, A_n, D_n$).

## 2. First-Principles Derivations

### 2.1 Passive PAMPA Logarithmic Flux Permeability ($P_e$) From Fick's First Law

Consider donor well ($V_D$, $C_D(0) = C_{D,0}$) and acceptor well ($V_A$, $C_A(0) = 0$) separated by a lipid filter of area $A$ and effective permeability $P_e = K_{\text{mem}} D_{\text{mem}} / h$ ($\text{cm/s}$). Under Fickian flux $J = P_e(C_D - C_A)$ and $100\%$ aqueous mass recovery (retention $R = 0$), mass balance gives:

$$V_D\frac{dC_D}{dt} = -A\,P_e\left(C_D - C_A\right), \qquad V_A\frac{dC_A}{dt} = +A\,P_e\left(C_D - C_A\right).$$

Summing conserves total mass: $V_D C_D(t) + V_A C_A(t) = V_D C_{D,0} = (V_D + V_A) C_{\text{eq}}$, where $C_{\text{eq}} = \frac{V_D C_{D,0}}{V_D + V_A}$. Defining $\Delta C(t) \equiv C_D(t) - C_A(t)$ and subtracting $\dot{C}_A$ from $\dot{C}_D$ yields a single decoupled linear ODE:

$$\frac{d(\Delta C)}{dt} = -A\,P_e\,\frac{V_D + V_A}{V_D V_A}\,\Delta C \implies \frac{\Delta C(t)}{C_{D,0}} = \exp\!\left[-A\,P_e\,t\,\frac{V_D + V_A}{V_D V_A}\right].$$

Eliminating $C_D(t)$ via mass conservation gives $\frac{\Delta C(t)}{C_{D,0}} = 1 - \frac{C_A(t)}{C_{\text{eq}}}$. Taking logarithms isolates the exact **PAMPA permeability equation**:

$$P_e = -\frac{V_D\,V_A}{(V_D + V_A)\,A\,t}\ln\!\left(1 - \frac{C_A(t)}{C_{\text{eq}}}\right).$$

With nonzero membrane retention $R = 1 - \frac{V_D C_D(t) + V_A C_A(t)}{V_D C_{D,0}}$, $C_{\text{eq}}$ must be corrected by $(1 - R)$; unrecorded blank acceptor channels must never be imputed as zero.

### 2.2 Directional Caco-2/MDCK Efflux Ratio ($ER$) With Saturable P-gp Kinetics

Model a polarized monolayer with symmetric membrane passive permeability $P_{\text{pass}}$ plus a saturable apical P-gp efflux flux $J_{\text{eff}}(C_{\text{cell}}) = \frac{J_{\max} C_{\text{cell}}}{K_{m,\text{Pgp}} + C_{\text{cell}}}$, defining effective efflux permeability $P_{\text{eff}}(C) \equiv \frac{J_{\max}}{K_{m,\text{Pgp}} + C_{\text{cell}}}$. Under sink receiver conditions, steady-state cellular flux balance yields bidirectional apparent permeabilities:

$$P_{\text{app},A\to B}(C) = \frac{P_{\text{pass}}}{2 + \dfrac{P_{\text{eff}}(C)}{P_{\text{pass}}}}, \qquad P_{\text{app},B\to A}(C) = P_{\text{pass}}\,\frac{1 + \dfrac{P_{\text{eff}}(C)}{P_{\text{pass}}}}{2 + \dfrac{P_{\text{eff}}(C)}{P_{\text{pass}}}}.$$

Dividing $P_{\text{app},B\to A}$ by $P_{\text{app},A\to B}$ gives the **saturable P-gp efflux ratio**:

$$ER(C) = \frac{P_{\text{app},B\to A}(C)}{P_{\text{app},A\to B}(C)} = 1 + \frac{P_{\text{eff}}(C)}{P_{\text{pass}}} = 1 + \frac{J_{\max}}{P_{\text{pass}}\left(K_{m,\text{Pgp}} + C_{\text{cell}}\right)}.$$

Three key regimes follow immediately:
1. **Linear unsaturated limit ($C_{\text{cell}} \ll K_{m,\text{Pgp}}$):** $ER_0 = 1 + CL_{\text{efflux}}/CL_{\text{pass}}$. At the BBB, steady-state unbound transport balance yields **$K_{p,uu}$** free of tissue-binding bias ($f_{u,\text{brain}} \neq f_{u,\text{plasma}}$):
   $$K_{p,uu} = \frac{C_{u,\text{brain}}}{C_{u,\text{plasma}}} = \frac{CL_{\text{pass}} + CL_{\text{influx}}}{CL_{\text{pass}} + CL_{\text{efflux}}} \xrightarrow{CL_{\text{influx}} = 0} \frac{1}{ER_0}.$$
2. **High passive rescue ($P_{\text{pass}} \gg P_{\text{eff}}$):** Rapid passive diffusion masks moderate P-gp affinity ($ER \lesssim 2$).
3. **Michaelis–Menten saturation ($C_{\text{cell}} \gg K_{m,\text{Pgp}}$):** High luminal concentration saturates P-gp ($ER \to 1$), whereas low unbound plasma levels at the BBB remain unsaturated ($K_{p,uu} \ll 1$).

### 2.3 Dimensionless BCS Dose, Absorption, and Dissolution Numbers ($D_o, A_n, D_n$)

Amidon's plug-flow cylindrical intestinal model (radius $R_{\text{int}}$, transit time $t_{\text{res}}$, reference fluid volume $V_0 = 250\text{ mL}$) collapses dissolution and permeation of a reference oral test mass $M_0$ of spherical particles (radius $r_0$, solid density $\rho$, aqueous diffusivity $D_{\text{aq}}$, equilibrium solubility $C_s$, wall permeability $P_{\text{eff}}$) into three dimensionless groups:

1. **Dose Number ($D_o$):** Ratio of nominal luminal concentration to solubility:
   $$D_o = \frac{M_0 / V_0}{C_s}.$$
   $D_o \le 1$ indicates complete solubility in $V_0$; $D_o > 1$ indicates solubility-limited dissolution.
2. **Absorption Number ($A_n$):** Ratio of transit time to radial permeation time $t_{\text{abs}} = R_{\text{int}} / P_{\text{eff}}$:
   $$A_n = \frac{P_{\text{eff}}\,t_{\text{res}}}{R_{\text{int}}}.$$
   For dissolved solute ($D_o \le 1$) inside a tube of surface-to-volume ratio $2/R_{\text{int}}$, integrating $dC/dt = -(2 P_{\text{eff}}/R_{\text{int}})C$ gives fractional absorption $F_a = 1 - e^{-2 A_n}$ ($F_a > 0.90$ once $A_n \ge 1.15$).
3. **Dissolution Number ($D_n$):** For a spherical particle of instantaneous radius $r(t)$ dissolving into sink fluid with diffusion boundary thickness $\delta \approx r$ (Sherwood number $\text{Sh} = 2$), the Noyes–Whitney mass flux $-\frac{d}{dt}(\frac{4}{3}\pi r^3 \rho) = 4\pi r^2 \frac{D_{\text{aq}}}{r} C_s$ simplifies to $-\frac{dr}{dt} = \frac{D_{\text{aq}} C_s}{\rho r}$. Integrating $\int_{r_0}^0 r\,dr$ gives complete spherical dissolution time $t_{\text{diss,full}} = \frac{\rho r_0^2}{2 D_{\text{aq}} C_s}$, while Amidon's standard volumetric dissolution timescale uses $t_{\text{diss}} = \frac{\rho r_0^2}{3 D_{\text{aq}} C_s}$. Taking the ratio $t_{\text{res}} / t_{\text{diss}}$ yields:
   $$D_n = \frac{t_{\text{res}}}{t_{\text{diss}}} = \frac{3\,D_{\text{aq}}\,C_s\,t_{\text{res}}}{\rho\,r_0^2}.$$
   Because $D_n \propto r_0^{-2}$, halving particle radius quadruples $D_n$, rescuing dissolution-rate-limited Class II compounds ($D_n < 1$).

## 3. Quantitative Scaling & Regime Comparison

| Transport / BCS Regime | Dimensionless Criterion | Governing Relation | Optimization Strategy |
| --- | --- | --- | --- |
| High passive PAMPA | $P_e > 10 \times 10^{-6}\text{ cm/s}$, $R < 0.2$ | $P_e = -\dfrac{V_D V_A}{(V_D+V_A)At}\ln(1 - C_A/C_{\text{eq}})$ | Passive flux adequate; audit P-gp efflux next |
| Polar permeability wall | $P_e < 1 \times 10^{-6}\text{ cm/s}$, $\text{TPSA} > 120\text{ \AA}^2$ | Steep HBD/TPSA desolvation cost | Cut HBD, shield via IMHB, or use ester prodrug |
| Low P-gp efflux | $ER \le 2.0\text{–}2.5$ | $K_{p,uu} \approx 1/ER \ge 0.4$ ($CL_{\text{influx}} = 0$) | Favorable epithelial/CNS permeation |
| Active P-gp liability | $ER > 2.5$ at $C \ll K_{m,\text{Pgp}}$ | $ER = 1 + J_{\max}/[P_{\text{pass}}(K_{m,\text{Pgp}} + C)]$ | Cut HBD ($\le 1$), drop $\text{TPSA} \le 75\text{ \AA}^2$ and basicity |
| BCS Class I | $D_o \le 1$, $A_n \gtrsim 1.2$, $D_n \gtrsim 1$ | $F_a \approx 1 - e^{-2 A_n} > 0.90$ | Complete passive absorption expected |
| BCS Class II | $D_o > 1$, $A_n \gtrsim 1.2$ | Solubility / dissolution limited ($D_n \propto r_0^{-2}$) | Cut $T_m$/$\log P$, use salts/prodrugs, micronize $r_0$ |
| BCS Class III | $D_o \le 1$, $A_n \ll 1$ | Permeability limited ($F_a \approx 2 A_n$) | Cut HBD/TPSA or leverage uptake carriers |
| BCS Class IV | $D_o > 1$, $A_n \ll 1$ | Dual solubility and flux bottleneck | Redesign scaffold core to raise LLE |

## 4. Worked Example: PAMPA $P_e$, Unbound $K_{p,uu}$, and BCS Dissolution Number

Evaluate a synthetic scaffold in PAMPA ($V_D = V_A = 0.250\text{ mL}$, $A = 0.300\text{ cm}^2$, $t = 14{,}400\text{ s}$, $C_{D,0} = 100\ \mu\text{M}$, $C_A(t) = 15.0\ \mu\text{M}$), MDCK-MDR1 ($CL_{\text{pass}} = 16.0$, $CL_{\text{efflux}} = 24.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{g}^{-1}$), and BCS dissolution ($D_{\text{aq}} = 6.00 \times 10^{-6}\text{ cm}^2/\text{s}$, $C_s = 5.00 \times 10^{-5}\text{ g/cm}^3$, $t_{\text{res}} = 10{,}800\text{ s}$, $\rho = 1.20\text{ g/cm}^3$, $r_0 = 2.50 \times 10^{-3}\text{ cm}$):

1. **PAMPA $C_{\text{eq}}$ and $P_e$:**
   $$C_{\text{eq}} = 50.0\ \mu\text{M}, \qquad \frac{V_D V_A}{(V_D + V_A) A t} = 2.8935 \times 10^{-5}\text{ cm/s}, \qquad P_e = -2.8935 \times 10^{-5}\,\ln\!\left(1 - \frac{15.0}{50.0}\right) = 1.032 \times 10^{-5}\text{ cm/s}.$$
2. **Unbound $K_{p,uu}$ and unsaturated $ER_0$:**
   $$K_{p,uu} = \frac{16.0}{16.0 + 24.0} = 0.400, \qquad ER_0 = 1 + \frac{24.0}{16.0} = 2.50 = \frac{1}{K_{p,uu}}.$$
3. **BCS Dissolution, Dose, and Absorption Numbers ($D_n, D_o, A_n$):**
   $$D_n = \frac{3\,(6.00 \times 10^{-6})(5.00 \times 10^{-5})(10{,}800)}{(1.20)(2.50 \times 10^{-3})^2} = \frac{9.72 \times 10^{-6}}{7.50 \times 10^{-6}} = 1.296.$$
   For a nominal test amount $M_0 = 50.0\text{ mg}$ in reference volume $V_0 = 250\text{ mL}$ ($C_s = 0.0500\text{ mg/mL}$), $D_o = \frac{50.0 / 250}{0.0500} = 4.00 > 1$ (solubility-limited), while an intestinal permeability $P_{\text{eff}} = 2.0 \times 10^{-4}\text{ cm/s}$ across $R_{\text{int}} = 1.75\text{ cm}$ yields $A_n = \frac{(2.0 \times 10^{-4})(10{,}800)}{1.75} = 1.23$ (high permeability), placing this model firmly in **BCS Class II**. Doubling particle radius $r_0$ to $50\ \mu\text{m}$ cuts $D_n$ fourfold to $0.324$, causing incomplete dissolution during transit.

## 5. Model Breakdown & Experimental Confounders

- **Unstirred water layer (UWL) ceiling:** Series boundary-layer resistance ($1/P_{\text{app}} = 1/P_{\text{mem}} + 1/P_{\text{UWL}}$) caps apparent permeability of highly lipophilic leads near $P_{\text{UWL}} \sim 50 \times 10^{-6}\text{ cm/s}$, flattening SAR unless stirring or double-sink surfactant acceptors are used.
- **Lipid retention and asymmetric recovery:** Lipophilic bases ($\log D_{7.4} > 4$) trap in PAMPA lipids and Caco-2 plasticware ($R > 0.50$), understating $P_e$ and skewing $ER$ when $A \to B$ and $B \to A$ recoveries diverge.
- **Paracellular leakage and compromised tight junctions:** Small polar solutes ($\text{MW} < 250\text{ Da}$) permeate Caco-2 paracellularly (exceeding PAMPA), whereas low TEER or high Lucifer Yellow flux invalidates monolayer $ER$.
- **Bile-salt micelles and active uptake:** Biorelevant intestinal micelles elevate effective $C_s$ (lowering $D_o$) while active influx carriers (PEPT1, OATP, LAT1) enable $K_{p,uu} > 1$ or high $F_a$ for polar BCS Class III scaffolds.

All permeability and BCS metrics are synthetic nonclinical in vitro transport models excluding human pharmacokinetic scaling, formulation manufacturing, regulatory claims, or dosing calculations.
