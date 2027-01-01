# Renal Filtration, Active Secretion & pH-Dependent Tubular Reabsorption

## Learning aims

Hydrophilic small molecules, charged zwitterions, and polar Phase II conjugates that resist hepatic CYP oxidation are eliminated predominantly through the nephron. Unlike hepatic metabolism, which operates as a single convective-metabolic balance, renal clearance integrates three anatomically and mechanistically distinct transport steps in series along the nephron: passive size- and binding-selective **glomerular filtration**, carrier-mediated **active tubular secretion** in the proximal tubule, and passive or transporter-mediated **tubular reabsorption** along the proximal and distal segments.

This module builds the composite renal clearance equation $CL_R = (f_u\,\mathrm{GFR} + CL_{\mathrm{sec}})(1 - F_{\mathrm{reab}})$ from nephron mass balance, interprets the renal excretion ratio $\mathrm{ER}_R = CL_R / (f_u\,\mathrm{GFR})$ and unchanged urinary fraction $f_e = CL_R / CL_{\mathrm{tot}}$, analyzes saturation of proximal OAT/OCT active secretion transporters, and derives Henderson–Hasselbalch **pH-dependent tubular ion trapping** for synthetic weak acids and weak bases.

All compounds (`Compound X-14`, `Probe L-08`, `Analogue K-22`, `Probe A-04`), nominal teaching glomerular filtration rates ($\mathrm{GFR} = 120.0\ \mathrm{mL/min}$), secretion clearances, and $\mathrm{p}K_a$ benchmarks are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero clinical nephrology dosing adjustments, zero CKD/eGFR prescribing tables, zero clinical toxicology alkalinization procedures, zero medical advice, and zero academic credentialing claims.

## Three transport gates in series along the nephron

Every milliliter of blood perfusing a nominal renal vascular bed encounters three sequential gates before leaving via the ureter:

1. **Glomerular filtration ($CL_{\mathrm{filt}} = f_u\,\mathrm{GFR}$):** Fenestrated glomerular capillaries and negatively charged podocyte slit diaphragms freely filter water and small unbound solutes ($< 5\ \mathrm{kDa}$) while retaining plasma albumin ($66\ \mathrm{kDa}$) and protein-bound drug complexes. Consequently, filtration removes unbound solute strictly at rate $f_u\,\mathrm{GFR} \cdot C_p$.
2. **Active proximal tubular secretion ($CL_{\mathrm{sec}}$):** Unfiltered blood flows directly into peritubular capillaries surrounding proximal tubule epithelial cells. Basolateral uptake transporters—principally organic anion transporters (OAT1/3) and organic cation transporters (OCT2)—coupled with apical efflux pumps (MATE1/2-K, MRP2/4, P-gp) actively pump unbound solute into tubular lumen. Because rapid unbound stripping shifts protein-binding equilibrium rapidly inside peritubular capillaries, high-efficiency secretion can clear nearly $100\%$ of total renal plasma flow ($Q_R \approx 600\ \mathrm{mL/min}$ in nominal teaching physiology), exceeding $f_u\,\mathrm{GFR}$ many-fold!
3. **Tubular reabsorption ($F_{\mathrm{reab}} \in [0, 1]$):** As approximately $99\%$ of filtered water is reabsorbed along the nephron, intraluminal solute concentration climbs dramatically, creating a steep lumen-to-blood concentration gradient. Lipophilic, electrically neutral molecules diffuse passively back across tubular epithelial lipid bilayers into peritubular blood, returning a fraction $F_{\mathrm{reab}}$ of the combined filtered-plus-secreted load back into systemic circulation.

## Derivation: composite renal clearance, excretion ratio & Henderson–Hasselbalch ion trapping

### 1. Composite nephron mass balance and excretion ratio

Total mass entering the proximal tubular lumen per unit time equals $(f_u\,\mathrm{GFR} + CL_{\mathrm{sec}}) C_p$. Multiplying by the un-reabsorbed fraction $(1 - F_{\mathrm{reab}})$ gives urinary excretion rate $dA_u/dt$, defining net **renal clearance**:

$$
CL_R = \frac{dA_u / dt}{C_p} = \left(f_u\,\mathrm{GFR} + CL_{\mathrm{sec}}\right)\left(1 - F_{\mathrm{reab}}\right).
$$

Notice the physiological bounds: $0 \le CL_R \le Q_R$ (renal plasma flow, assuming zero renal metabolism). Comparing observed $CL_R$ against the passive filtration benchmark $f_u\,\mathrm{GFR}$ defines the dimensionless **renal excretion ratio**:

$$
\mathrm{ER}_R \equiv \frac{CL_R}{f_u\,\mathrm{GFR}}.
$$

- If $\mathrm{ER}_R > 1$, net active tubular secretion **must** be present ($CL_{\mathrm{sec}} > 0$) because passive filtration alone cannot exceed $f_u\,\mathrm{GFR}$.
- If $\mathrm{ER}_R < 1$, net tubular reabsorption dominates filtration plus any co-occurring secretion—crucially, $\mathrm{ER}_R < 1$ does **not** prove $CL_{\mathrm{sec}} = 0$, since modest secretion can be masked by extensive reabsorption!

Separately, dividing renal clearance by total systemic clearance $CL_{\mathrm{tot}} = CL_R + CL_H + CL_{\mathrm{other}}$ yields the **fraction excreted unchanged in urine**:

$$
f_e = \frac{CL_R}{CL_{\mathrm{tot}}} = \frac{A_{u,\infty}}{F \cdot D}.
$$

### 2. Saturable active secretion kinetics

Because OAT/OCT transport obeys Michaelis–Menten kinetics with finite carrier density ($V_{\max,\mathrm{sec}}, K_{m,\mathrm{sec}}$), active secretion clearance falls as unbound plasma concentration $C_u$ rises:

$$
CL_{\mathrm{sec}}(C_u) = \frac{f_u\,V_{\max,\mathrm{sec}}}{K_{m,\mathrm{sec}} + C_u} \quad \text{(capacity-limited regime)}.
$$

When $C_u \gg K_{m,\mathrm{sec}}$ (with negligible reabsorption), $CL_{\mathrm{sec}} \to 0$ and total $CL_R$ drops asymptotically toward the passive filtration floor $f_u\,\mathrm{GFR}$ rather than dropping to zero!

### 3. pH-dependent tubular reabsorption and ion trapping

Cell membranes of the distal tubule are lipid bilayers that strongly favor passive diffusion of uncharged neutral species over ionized forms. For a synthetic monoprotic **weak acid** ($\mathrm{HA} \rightleftharpoons \mathrm{H}^+ + \mathrm{A}^-$) with dissociation constant $\mathrm{p}K_a$, the Henderson–Hasselbalch relation gives the equilibrium ionized-to-unionized ratio $[\mathrm{A}^-]/[\mathrm{HA}] = 10^{\mathrm{pH} - \mathrm{p}K_a}$, so the neutral membrane-permeable fraction is:

$$
f_{\mathrm{un,acid}}(\mathrm{pH}) = \frac{[\mathrm{HA}]}{[\mathrm{HA}] + [\mathrm{A}^-]} = \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_a}}.
$$

Raising tubular filtrate $\mathrm{pH}$ above $\mathrm{p}K_a$ (alkalinization) deprotonates the weak acid into impermeant anion $\mathrm{A}^-$, trapping it inside urine, lowering $F_{\mathrm{reab}}$, and elevating $CL_R$.

Conversely, for a synthetic monoprotic **weak base** ($\mathrm{BH}^+ \rightleftharpoons \mathrm{B} + \mathrm{H}^+$), the protonated-to-neutral ratio is $[\mathrm{BH}^+]/[\mathrm{B}] = 10^{\mathrm{p}K_a - \mathrm{pH}}$, so the neutral membrane-permeable fraction is:

$$
f_{\mathrm{un,base}}(\mathrm{pH}) = \frac{[\mathrm{B}]}{[\mathrm{B}] + [\mathrm{BH}^+]} = \frac{1}{1 + 10^{\mathrm{p}K_a - \mathrm{pH}}}.
$$

Lowering tubular filtrate $\mathrm{pH}$ below $\mathrm{p}K_a$ (acidification) protonates the weak base into impermeant cation $\mathrm{BH}^+$, suppressing passive back-diffusion and elevating $CL_R$. Notice that tubular $\mathrm{pH}$ sensitivity is largest when $\mathrm{p}K_a$ sits near physiological tubular $\mathrm{pH}$ ($4.5\text{–}8.0$): very strong acids ($\mathrm{p}K_a < 2$) or permanently charged quaternary ammonium cations stay nearly $100\%$ ionized across all physiological urine $\mathrm{pH}$ values and show negligible $\mathrm{pH}$ sensitivity.

## Fully worked example

Evaluate five synthetic renal clearance and tubular ion-trapping benchmarks at nominal $\mathrm{GFR} = 120.0\ \mathrm{mL/min}$:

1. **Composite renal clearance for `Compound X-14` ($f_u = 0.250$, $CL_{\mathrm{sec}} = 70.0\ \mathrm{mL/min}$, $F_{\mathrm{reab}} = 0.400$ vs. elevated $F_{\mathrm{reab}} = 0.700$):**
   Passive filtration contributes $f_u\,\mathrm{GFR} = (0.250)(120.0) = 30.0\ \mathrm{mL/min}$, so total clearance entering the tubular lumen is $30.0 + 70.0 = 100.0\ \mathrm{mL/min}$. At $F_{\mathrm{reab}} = 0.400$:
   $$
   CL_R = (100.0\ \mathrm{mL/min})(1 - 0.400) = 60.00\ \mathrm{mL/min}.
   $$
   When tubular reabsorption rises to $F_{\mathrm{reab}} = 0.700$:
   $$
   CL_R = (100.0\ \mathrm{mL/min})(1 - 0.700) = 30.00\ \mathrm{mL/min}.
   $$

2. **Renal excretion ratio diagnosing active secretion for `Probe L-08` ($CL_R = 150.0\ \mathrm{mL/min}$, $f_u = 0.500$, $\mathrm{GFR} = 120.0\ \mathrm{mL/min}$):**
   Filtration clearance equals $(0.500)(120.0) = 60.0\ \mathrm{mL/min}$, yielding:
   $$
   \mathrm{ER}_R = \frac{150.0\ \mathrm{mL/min}}{60.0\ \mathrm{mL/min}} = 2.500.
   $$
   Because $\mathrm{ER}_R = 2.500 > 1$, net active tubular secretion unequivocally exceeds reabsorption.

3. **Fraction excreted unchanged for `Analogue K-22` ($CL_R = 45.0\ \mathrm{mL/min}$, $CL_H = 105.0\ \mathrm{mL/min}$):**
   Total systemic clearance is $CL_{\mathrm{tot}} = 45.0 + 105.0 = 150.0\ \mathrm{mL/min}$, giving:
   $$
   f_e = 100 \times \frac{45.0}{150.0} = 30.00\%.
   $$

4. **Alkaline tubular ion trapping of synthetic weak-acid `Probe A-04` ($\mathrm{p}K_a = 5.00$ at tubular $\mathrm{pH} = 7.00$):**
   Here $\mathrm{pH} - \mathrm{p}K_a = 2.00$, so $10^{2.00} = 100$:
   $$
   f_{\mathrm{un,acid}}(7.00) = \frac{100\%}{1 + 100} = 0.9901\%.
   $$
   Over $99\%$ of `Probe A-04` is trapped as impermeant anion $\mathrm{A}^-$, shutting down passive reabsorption.

5. **Acidic tubular ion trapping of a synthetic weak base ($\mathrm{p}K_a = 7.00$ at tubular $\mathrm{pH} = 5.00$ vs. $7.00$):**
   At $\mathrm{pH} = 7.00$, the base is $50.0\%$ neutral. Acidifying tubular fluid to $\mathrm{pH} = 5.00$ sets $\mathrm{p}K_a - \mathrm{pH} = 2.00$, leaving only:
   $$
   f_{\mathrm{un,base}}(5.00) = \frac{100\%}{1 + 100} = 0.9901\%
   $$
   unionized, suppressing passive reabsorption and raising net $CL_R$.

## Regimes and model breakdown

Simple static renal clearance formulas miss four important transport phenomena:

- **Urine flow-rate dependence:** Rapid diuresis shortens tubular transit time and dilutes lumen-to-blood concentration gradients, decreasing passive $F_{\mathrm{reab}}$ and lifting $CL_R$ for passively reabsorbed neutral compounds even when $\mathrm{GFR}$ and $\mathrm{pH}$ stay constant.
- **Active tubular reabsorption and transporter DDIs:** Endogenous substrates (glucose, amino acids, urate) and structural analogues undergo active apical reabsorption (via SGLT, URAT1, PEPT2), while perpetrator inhibitors of OAT1/3 or OCT2/MATE1 can slash $CL_{\mathrm{sec}}$ abruptly and trigger renal drug–drug interactions.
- **Peritubular flow limitation of high-efficiency secretion:** Just as well-stirred liver clearance is bounded by $Q_H$, active tubular secretion is bounded by peritubular renal plasma flow $Q_R - \mathrm{GFR}$; when intrinsic secretion clearance vastly exceeds $Q_R$, renal clearance becomes perfusion-limited rather than transporter-limited.
- **Intrarenal metabolism and glucuronidation:** Renal cortical cells express active UGT1A9/2B7 and peptidases that clear compounds locally inside the kidney without intact parent ever appearing in urine, causing urinary recovery $A_{u,\infty}/D$ to underestimate true total renal contribution.

All compounds, $\mathrm{GFR}$ benchmarks, and $\mathrm{p}K_a$ scenarios in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, nephrology, medical advice, regulatory, or credentialing claims.
