# Hepatic Well-Stirred & Parallel-Tube Extraction Models

## Learning aims

Systemic clearance $CL$ treated in Modules 1–6 as a lumped black-box parameter is physically the sum of parallel organ clearances, dominated for most lipophilic xenobiotics by hepatic biotransformation and biliary excretion. Linking molecular enzymology (unbound intrinsic clearance $CL_{\mathrm{int}}$) to whole-organ physiology (hepatic blood flow $Q_H$ and unbound blood fraction $f_{u,b}$) requires an explicit mass-balance model of blood flowing past metabolizing hepatocytes inside the hepatic sinusoids.

This module derives the two foundational physiological liver models—the **well-stirred (venous equilibrium / CSTR) model** and the **parallel-tube (undispersed plug-flow) model**—directly from organ mass balance. You will establish blood-to-plasma clearance conversion ($CL_b = CL_p / R_B$), classify low-extraction (capacity-limited) versus high-extraction (perfusion-limited) regimes, prove the celebrated well-stirred oral flow cancellation ($\mathrm{AUC}_{\mathrm{PO}} = D / (f_{u,b} CL_{\mathrm{int}})$), quantify multi-fold divergence in oral first-pass survival $F_H$ between well-stirred and parallel-tube geometries at high extraction, and delineate when sinusoidal transporters force replacement by the extended clearance model.

All compounds (`Compound X-14`, `Probe L-08`), hepatic blood flows ($Q_H = 90.0\ \mathrm{L/h}$ nominal teaching value), intrinsic clearances, and extraction ratios are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero clinical hepatology or cirrhosis dosing adjustments, zero medical advice, zero regulatory guidance, and zero academic credentialing claims.

## Organ mass balance and the blood-to-plasma ratio $R_B$

At steady state across any perfused eliminating organ receiving arterial/portal blood flow $Q_H$ (in $\mathrm{L/h}$) at inlet blood concentration $C_{\mathrm{in}}$ and discharging hepatic venous blood at concentration $C_{\mathrm{out}}$, conservation of mass defines organ **extraction ratio** $E_H \in [0, 1]$, **first-pass survival** $F_H$, and **hepatic blood clearance** $CL_H$:

$$
E_H = \frac{C_{\mathrm{in}} - C_{\mathrm{out}}}{C_{\mathrm{in}}}, \qquad F_H = 1 - E_H = \frac{C_{\mathrm{out}}}{C_{\mathrm{in}}}, \qquad CL_H = Q_H E_H.
$$

Because $C_{\mathrm{out}} \ge 0$, mass conservation strictly caps hepatic blood clearance at hepatic blood flow ($CL_H \le Q_H$). A classic bioanalytical trap arises because assays typically measure **plasma** concentration $C_p$ rather than whole-**blood** concentration $C_b$. Let $R_B \equiv C_b / C_p$ denote the blood-to-plasma partitioning ratio. Mass elimination rate is identical whether referenced to blood or plasma ($CL_b C_b = CL_p C_p$), which dictates:

$$
CL_b = \frac{CL_p}{R_B}, \qquad f_{u,b} = \frac{f_{u,p}}{R_B}.
$$

For an acidic compound excluded from red blood cells at hematocrit $0.45$, $R_B \approx 0.55$, meaning true blood clearance $CL_b$ is nearly double plasma clearance $CL_p$! Comparing raw $CL_p$ directly against hepatic blood flow $Q_H$ without dividing by $R_B$ can conceal an impossible hepatic extraction ($CL_b > Q_H$) that actually signals extrahepatic metabolism or measurement bias.

## Derivation: well-stirred vs. parallel-tube extraction & oral flow cancellation

### 1. Well-stirred (venous equilibrium) liver model

Model the liver as a single continuously stirred tank reactor (CSTR) where intrahepatic sinusoidal blood is instantaneously mixed to the uniform venous exit concentration $C_{\mathrm{out}}$. Under rapid passive permeation across hepatocyte membranes, unbound intracellular concentration equals unbound exit blood concentration ($C_{u,\mathrm{hep}} = f_{u,b} C_{\mathrm{out}}$). Equating convective net loss to metabolic elimination rate $CL_{\mathrm{int}} C_{u,\mathrm{hep}}$ gives:

$$
Q_H (C_{\mathrm{in}} - C_{\mathrm{out}}) = f_{u,b}\,CL_{\mathrm{int}}\,C_{\mathrm{out}}.
$$

Solving for $C_{\mathrm{out}} / C_{\mathrm{in}} = F_H$ and $CL_H = Q_H (1 - F_H)$ yields the landmark **well-stirred hepatic clearance equation**:

$$
F_{H,\mathrm{WS}} = \frac{Q_H}{Q_H + f_{u,b} CL_{\mathrm{int}}}, \qquad E_{H,\mathrm{WS}} = \frac{f_{u,b} CL_{\mathrm{int}}}{Q_H + f_{u,b} CL_{\mathrm{int}}}, \qquad CL_{H,\mathrm{WS}} = \frac{Q_H\,f_{u,b}\,CL_{\mathrm{int}}}{Q_H + f_{u,b} CL_{\mathrm{int}}}.
$$

Writing clearance in reciprocal resistance form, $1 / CL_H = 1 / Q_H + 1 / (f_{u,b} CL_{\mathrm{int}})$, clarifies both limiting regimes immediately:

- **Low-extraction (capacity-limited, $f_{u,b} CL_{\mathrm{int}} \ll Q_H$, $E_H < 0.3$):** $CL_H \approx f_{u,b} CL_{\mathrm{int}}$. IV clearance is insensitive to blood flow $Q_H$ but shifts proportionally with $f_{u,b}$ and $CL_{\mathrm{int}}$ (while unbound IV exposure $\mathrm{AUC}_u = f_{u,b} D / CL_H \approx D / CL_{\mathrm{int}}$ remains invariant to $f_{u,b}$!).
- **High-extraction (perfusion-limited, $f_{u,b} CL_{\mathrm{int}} \gg Q_H$, $E_H > 0.7$):** $CL_H \approx Q_H$. IV clearance tracks hepatic blood flow directly and is largely buffered against modest changes in $CL_{\mathrm{int}}$ or $f_{u,b}$.

### 2. Well-stirred oral blood-flow cancellation

Now evaluate oral exposure for a compound eliminated solely by the well-stirred liver with complete luminal absorption and zero gut-wall loss ($f_a = F_G = 1$, so $F = F_H$). Substituting $F_{H,\mathrm{WS}}$ and $CL_{H,\mathrm{WS}}$ into $\mathrm{AUC}_{\mathrm{PO}} = F_H D / CL_H$ produces an exact algebraic cancellation of $Q_H$:

$$
\mathrm{AUC}_{\mathrm{PO,blood}} = \frac{F_{H,\mathrm{WS}}\,D}{CL_{H,\mathrm{WS}}} = \frac{\frac{Q_H}{Q_H + f_{u,b} CL_{\mathrm{int}}}\,D}{\frac{Q_H f_{u,b} CL_{\mathrm{int}}}{Q_H + f_{u,b} CL_{\mathrm{int}}}} = \frac{D}{f_{u,b}\,CL_{\mathrm{int}}}.
$$

Multiplying by $f_{u,b}$ yields an even cleaner invariant for oral unbound exposure: $\mathrm{AUC}_{u,\mathrm{PO}} = D / CL_{\mathrm{int}}$, independent of **both** hepatic blood flow $Q_H$ and unbound fraction $f_{u,b}$—even for high-extraction compounds! Changing $Q_H$ alters $F_H$ and $CL_H$ by the exact same factor in the well-stirred model, leaving total oral AUC unchanged.

### 3. Parallel-tube (plug-flow) liver model and high-$E_H$ divergence

Real hepatic sinusoids resemble narrow parallel capillaries rather than a single stirred beaker. Modeling the liver as identical plug-flow tubes of dimensionless axial coordinate $z \in [0, 1]$ with zero axial mixing gives the differential spatial mass balance:

$$
Q_H \frac{dC}{dz} = -f_{u,b}\,CL_{\mathrm{int}}\,C(z).
$$

Integrating from $C(0) = C_{\mathrm{in}}$ to $C(1) = C_{\mathrm{out}}$ yields the **parallel-tube extraction model** parameterized by the dimensionless efficiency number $D_N \equiv f_{u,b} CL_{\mathrm{int}} / Q_H$:

$$
F_{H,\mathrm{PT}} = \exp\!\left(-\frac{f_{u,b} CL_{\mathrm{int}}}{Q_H}\right), \qquad E_{H,\mathrm{PT}} = 1 - \exp\!\left(-\frac{f_{u,b} CL_{\mathrm{int}}}{Q_H}\right), \qquad CL_{H,\mathrm{PT}} = Q_H\left(1 - e^{-D_N}\right).
$$

Because $e^{-D_N} < 1 / (1 + D_N)$ strictly for all $D_N > 0$, the parallel-tube model always predicts **higher extraction** and **lower oral first-pass survival $F_H$** than the well-stirred model at identical $Q_H$ and $f_{u,b} CL_{\mathrm{int}}$. Physically, plug flow exposes upstream hepatocytes to higher inlet concentrations $C(z) > C_{\mathrm{out}}$, whereas well-stirred mixing dilutes the entire liver down to $C_{\mathrm{out}}$ immediately. At low extraction ($D_N \ll 1$), both converge to $CL_H \approx f_{u,b} CL_{\mathrm{int}}$; at high extraction ($D_N \ge 3$), their predicted oral survival $F_H$ diverges dramatically!

## Fully worked example

Evaluate five synthetic hepatic extraction benchmarks at nominal hepatic blood flow $Q_H = 90.0\ \mathrm{L/h}$:

1. **Well-stirred clearance and first-pass survival of `Compound X-14` ($f_{u,b} = 0.100$, $CL_{\mathrm{int}} = 300.0\ \mathrm{L/h}$) vs. high-extraction `Probe L-08` ($f_{u,b} = 0.200$, $CL_{\mathrm{int}} = 1800.0\ \mathrm{L/h}$):**
   For `Compound X-14`, $f_{u,b} CL_{\mathrm{int}} = (0.100)(300.0) = 30.0\ \mathrm{L/h}$:
   $$
   CL_H = \frac{(90.0)(30.0)}{90.0 + 30.0} = \frac{2700}{120.0} = 22.50\ \mathrm{L/h}, \qquad E_H = 25.00\%, \qquad F_H = 75.00\%.
   $$
   For high-extraction `Probe L-08`, $f_{u,b} CL_{\mathrm{int}} = (0.200)(1800.0) = 360.0\ \mathrm{L/h}$:
   $$
   CL_H = \frac{(90.0)(360.0)}{90.0 + 360.0} = \frac{32400}{450.0} = 72.00\ \mathrm{L/h}, \qquad E_H = 80.00\%, \qquad F_H = \frac{90.0}{450.0} = 20.00\%.
   $$

2. **Parallel-tube extraction at efficiency number $D_N = 1.00$ ($f_{u,b} = 0.100$, $CL_{\mathrm{int}} = 900.0\ \mathrm{L/h}$, $Q_H = 90.0\ \mathrm{L/h}$):**
   $$
   E_{H,\mathrm{PT}} = 100\left(1 - e^{-1.00}\right) = 63.21\%,
   $$
   exceeding the well-stirred prediction $E_{H,\mathrm{WS}} = 100 \times 1/(1 + 1) = 50.00\%$.

3. **High-extraction $F_H$ divergence at $D_N = 3.00$ ($f_{u,b} CL_{\mathrm{int}} = 270.0\ \mathrm{L/h}$, $Q_H = 90.0\ \mathrm{L/h}$):**
   Well-stirred survival equals $F_{H,\mathrm{WS}} = 100 / (1 + 3.00) = 25.00\%$, whereas parallel-tube survival drops fivefold to:
   $$
   F_{H,\mathrm{PT}} = 100\,e^{-3.00} = 4.979\%.
   $$

4. **Well-stirred oral exposure cancellation ($D = 100.0\ \mathrm{mg}$, $f_a = F_G = 1$, $f_{u,b} = 0.200$, $CL_{\mathrm{int}} = 1000.0\ \mathrm{L/h}$):**
   $$
   \mathrm{AUC}_{\mathrm{PO,blood}} = \frac{100.0\ \mathrm{mg}}{(0.200)(1000.0\ \mathrm{L/h})} = \frac{100.0}{200.0} = 0.5000\ \mathrm{mg\cdot h/L},
   $$
   strictly independent of $Q_H$.

5. **Blood-to-plasma ratio mass-balance check ($CL_p = 66.0\ \mathrm{L/h}$, $R_B = 0.55$):**
   Converting to whole-blood clearance gives $CL_b = 66.0 / 0.55 = 120.0\ \mathrm{L/h} > Q_H = 90.0\ \mathrm{L/h}$, immediately proving that clearance cannot be purely hepatic!

## Regimes and model breakdown

Both classical liver models rely on simplifying hydrodynamic and membrane assumptions that break down under four mechanisms:

- **Active sinusoidal uptake and efflux transporters (Extended Clearance Model):** Many anionic and zwitterionic compounds cross the sinusoidal hepatocyte membrane slowly via passive diffusion ($PS_{\mathrm{pd}}$) and depend on active uptake transporters (OATPs, $PS_{\mathrm{inf}}$) and basolateral efflux ($PS_{\mathrm{eff}}$). Replacing $CL_{\mathrm{int}}$ with the extended effective clearance $CL_{\mathrm{int,all}} = (PS_{\mathrm{inf}} + PS_{\mathrm{pd}})(CL_{\mathrm{met}} + CL_{\mathrm{bile}}) / (PS_{\mathrm{eff}} + PS_{\mathrm{pd}} + CL_{\mathrm{met}} + CL_{\mathrm{bile}})$ shows that when uptake is rate-limiting, inhibiting metabolic CYP enzymes changes plasma AUC minimally even while spiking intrahepatic concentration!
- **Intermediate axial dispersion:** Real sinusoidal beds exhibit partial mixing between well-stirred (infinite dispersion number) and parallel-tube (zero dispersion) limits, modeled by the axial dispersion model ($D_N$ near $0.17$).
- **Zonal enzyme heterogeneity:** Periportal versus pericentral hepatocytes express different CYP and UGT isoforms; sequential zonation alters extraction when metabolism is saturable or oxygen-dependent.
- **Albumin-mediated facilitated dissociation:** For extremely tightly bound compounds ($f_u < 0.005$), transient binding-protein interactions near the hepatocyte surface can accelerate apparent dissociation beyond bulk $f_{u,b}$ predictions.

All compounds, hepatic blood flows, and clearance equations in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, hepatology guidance, regulatory, or credentialing claims.
