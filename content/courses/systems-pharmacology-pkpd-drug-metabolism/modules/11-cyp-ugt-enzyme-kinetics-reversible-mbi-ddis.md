# CYP/UGT Enzyme Kinetics, Reversible & Mechanism-Based DDIs

## Learning aims

Polypharmacy and co-exposed xenobiotics frequently compete for or covalently destroy shared hepatic and intestinal metabolic enzymes—principally Cytochrome P450 (CYP) monooxygenases (Phase I oxidation) and UDP-glucuronosyltransferases (UGT, Phase II conjugation). A perpetrator molecule that cuts a victim compound's intrinsic clearance by $80\%$ can multiply victim exposure fivefold if that single enzyme carries almost all systemic elimination ($f_m \to 1$), yet shift exposure by barely $20\%$ if parallel escape routes exist. Predicting such **drug–drug interactions (DDIs)** quantitatively is one of the highest-leverage tasks in systems pharmacology.

This module develops enzyme kinetics for Phase I CYP and Phase II UGT reactions (including competitive Cheng–Prusoff $K_i$ conversion and microsomal UGT fatty-acid latency artifacts), derives the static reversible DDI exposure-ratio equation $\mathrm{AUCR} = 1 / [f_m / (1 + [I]_u / K_i) + (1 - f_m)]$ and its steep nonlinear $1 / (1 - f_m)$ ceiling, models **mechanism-based inactivation (MBI)** via Kitz–Wilson kinetics ($k_{\mathrm{obs}} = k_{\mathrm{inact}} [I] / (K_I + [I])$) coupled to endogenous enzyme turnover ($k_{\mathrm{deg}}$), explains multi-day post-washout persistence, and reconciles synthetic microsomal inhibition replicates in `labs/cyp-inhibition-replicates-synthetic.csv`.

All compounds (`Substrate S-05`, `Inhibitor M-19`, `Mechanism-Based Inactivator M-21`), microsomal rates, $K_i$, and $k_{\mathrm{inact}}/K_I$ values are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero clinical drug-interaction alerts, zero clinical prescribing contraindications, zero FDA/EMA DDI submission templates, and zero academic credentialing claims.

## Reversible competitive inhibition and Cheng–Prusoff $K_i$ extraction

In a synthetic microsomal incubation containing substrate $S$ at concentration $[S]$ and a reversible competitive perpetrator $I$ binding exclusively to free enzyme with inhibition constant $K_i$, apparent Michaelis constant increases by the factor $(1 + [I]/K_i)$ while $V_{\max}$ stays unchanged:

$$
v([S], [I]) = \frac{V_{\max}\,[S]}{K_m\!\left(1 + \frac{[I]}{K_i}\right) + [S]}.
$$

In linear pharmacokinetic regimes ($[S] \ll K_m$), intrinsic clearance $CL_{\mathrm{int}} = v / [S]$ drops cleanly by the factor $(1 + [I]_u / K_i)$:

$$
CL_{\mathrm{int,inhibited}} = \frac{CL_{\mathrm{int,0}}}{1 + [I]_u / K_i}.
$$

When microsomal screening measures half-maximal inhibitory concentration $\mathrm{IC}_{50}$ at a fixed probe substrate concentration $[S]$, the **Cheng–Prusoff equation** converts $\mathrm{IC}_{50}$ to true thermodynamic $K_i$:

$$
\mathrm{IC}_{50} = K_i \left(1 + \frac{[S]}{K_m}\right).
$$

Assaying at the standard benchmark $[S] = K_m$ gives $\mathrm{IC}_{50} = 2 K_i$ (so $K_i = \mathrm{IC}_{50} / 2$ for purely competitive inhibition). Note also two classic enzyme-assay caveats: (1) several CYP isoforms exhibit **atypical non-Michaelis kinetics** (sigmoidal Hill autoactivation or two-site substrate inhibition), and (2) microsomal **UGT1A9/2B7** assays suffer competitive inhibition by endogenous unsaturated long-chain fatty acids released from disrupted membranes—adding fatty-acid-free bovine serum albumin (BSA) sequesters those fatty acids and restores true unbound $CL_{\mathrm{int},u}$ (the "albumin effect").

## Derivation: static reversible AUCR, $f_m$ fragility & mechanism-based inactivation

### 1. Reversible DDI exposure ratio ($\mathrm{AUCR}$) and $f_m$ sensitivity

Consider a synthetic victim compound eliminated linearly across two parallel routes: fraction $f_m \in [0, 1]$ metabolized by the inhibited CYP pathway and fraction $(1 - f_m)$ cleared via uninhibited parallel pathways (other CYPs, UGTs, or renal excretion). Under oral administration of a well-stirred liver substrate (where $\mathrm{AUC}_{\mathrm{PO}} \propto 1 / CL_{\mathrm{int}}$, Module 7), reducing the inhibited pathway's clearance by $(1 + [I]_u / K_i)$ yields the **static reversible DDI exposure ratio**:

$$
\mathrm{AUCR} \equiv \frac{\mathrm{AUC}_{\mathrm{inhibited}}}{\mathrm{AUC}_{\mathrm{control}}} = \frac{1}{\dfrac{f_m}{1 + [I]_u / K_i} + (1 - f_m)}.
$$

Taking the complete-block limit ($[I]_u / K_i \to \infty$) exposes the severe nonlinear victim-fragility ceiling:

$$
\mathrm{AUCR}_{\max} = \frac{1}{1 - f_m}.
$$

Inspect how steeply $\mathrm{AUCR}_{\max}$ accelerates as $f_m \to 1$: at $f_m = 0.50$, even total enzyme destruction caps exposure at $2.0\text{-fold}$; at $f_m = 0.75$, the ceiling reaches $4.0\text{-fold}$; at $f_m = 0.90$, $10\text{-fold}$; and at $f_m = 0.95$, $20\text{-fold}$! Diversifying clearance across multiple enzymes so no single isoform exceeds $f_m \approx 0.50\text{–}0.60$ is therefore a foundational design principle in synthetic ADME optimization.

### 2. Mechanism-based inactivation (MBI) and Kitz–Wilson kinetics

Unlike reversible inhibitors that dissociate instantly once plasma levels fall, a **mechanism-based inactivator** (time-dependent suicide inhibitor) is catalytically activated by the CYP heme into a reactive intermediate that covalently alkylates the apoprotein or heme prosthetic group, destroying the enzyme molecule permanently. In pre-incubation assays (requiring NADPH cofactor and showing time-dependent downward $\mathrm{IC}_{50}$ shift persisting after dilution), the pseudo-first-order inactivation rate constant $k_{\mathrm{obs}}$ follows the hyperbolic **Kitz–Wilson equation**:

$$
k_{\mathrm{obs}}([I]) = \frac{k_{\mathrm{inact}}\,[I]}{K_I + [I]},
$$

where $k_{\mathrm{inact}}$ ($\mathrm{min}^{-1}$) is the maximal inactivation rate constant and $K_I$ ($\mu\mathrm{M}$) is the unbound perpetrator concentration achieving half-maximal inactivation rate.

### 3. Active enzyme turnover balance ($k_{\mathrm{deg}}$) and slow de novo recovery

Let $E(t)$ represent active hepatic enzyme concentration, synthesized at constant zero-order rate $k_{\mathrm{syn}}$ and degraded endogenously at first-order turnover rate $k_{\mathrm{deg}}$ (baseline steady state $E_0 = k_{\mathrm{syn}} / k_{\mathrm{deg}}$, typically $t_{1/2,\mathrm{deg}} \approx 24\text{–}36\ \mathrm{h}$ for CYP3A-like pools). During steady MBI exposure at rate $k_{\mathrm{obs}}$, total enzyme loss rate becomes $(k_{\mathrm{deg}} + k_{\mathrm{obs}}) E$:

$$
\frac{dE}{dt} = k_{\mathrm{syn}} - (k_{\mathrm{deg}} + k_{\mathrm{obs}})\,E \implies \frac{E_{ss}}{E_0} = \frac{k_{\mathrm{deg}}}{k_{\mathrm{deg}} + k_{\mathrm{obs}}}.
$$

Substituting $E_{ss} / E_0$ directly into the $f_m$ clearance ratio gives the **steady-state MBI exposure ratio**:

$$
\mathrm{AUCR}_{\mathrm{MBI}} = \frac{1}{f_m \left(\dfrac{k_{\mathrm{deg}}}{k_{\mathrm{deg}} + k_{\mathrm{obs}}}\right) + (1 - f_m)}.
$$

Once the perpetrator washes out completely ($k_{\mathrm{obs}} \to 0$ at $t = 0$), enzyme activity cannot rebound instantaneously—it recovers strictly via slow **de novo protein synthesis** governed by $k_{\mathrm{deg}}$:

$$
\frac{E(t)}{E_0} = 1 - \left(1 - \frac{E(0)}{E_0}\right) e^{-k_{\mathrm{deg}} t}.
$$

Thus, even an MBI perpetrator with a $2\ \mathrm{h}$ plasma half-life suppresses hepatic clearance for days until hepatocytes synthesize replacement enzyme!

## Fully worked example

Evaluate five synthetic enzyme-inhibition and DDI benchmarks plus `labs/cyp-inhibition-replicates-synthetic.csv`:

1. **Static reversible AUCR for victim `Substrate S-05` with `Inhibitor M-19` ($[I]_u / K_i = 4.00$, $f_m = 0.800$ vs. $f_m = 0.900$):**
   At $f_m = 0.800$:
   $$
   \mathrm{AUCR} = \frac{1}{\frac{0.800}{1 + 4.00} + 0.200} = \frac{1}{0.160 + 0.200} = \frac{1}{0.360} = 2.778\text{-fold}.
   $$
   Raising victim single-pathway reliance to $f_m = 0.900$ at the exact same perpetrator concentration jumps $\mathrm{AUCR}$ to:
   $$
   \mathrm{AUCR} = \frac{1}{\frac{0.900}{5.00} + 0.100} = \frac{1}{0.180 + 0.100} = \frac{1}{0.280} = 3.571\text{-fold}.
   $$

2. **Complete pathway-block ceiling at $f_m = 0.750$:**
   $$
   \mathrm{AUCR}_{\max} = \frac{1}{1 - 0.750} = 4.000\text{-fold}.
   $$

3. **Kitz–Wilson inactivation rate for `Mechanism-Based Inactivator M-21` ($k_{\mathrm{inact}} = 0.0600\ \mathrm{min}^{-1}$, $K_I = 4.00\ \mu\mathrm{M}$, $[I] = 2.00\ \mu\mathrm{M}$):**
   $$
   k_{\mathrm{obs}} = \frac{(0.0600)(2.00)}{4.00 + 2.00} = \frac{0.1200}{6.00} = 0.02000\ \mathrm{min}^{-1}.
   $$

4. **Steady-state MBI exposure ratio ($k_{\mathrm{deg}} = 0.000500\ \mathrm{min}^{-1}$, $k_{\mathrm{obs}} = 0.00200\ \mathrm{min}^{-1}$, $f_m = 0.800$):**
   Residual active enzyme fraction is $0.000500 / (0.000500 + 0.00200) = 0.200$, giving:
   $$
   \mathrm{AUCR}_{\mathrm{MBI}} = \frac{1}{(0.800)(0.200) + 0.200} = \frac{1}{0.360} = 2.778\text{-fold}.
   $$

5. **Post-washout de novo enzyme recovery ($k_{\mathrm{deg}} = 0.02310\ \mathrm{h}^{-1}$, $t_{1/2,\mathrm{deg}} = 30.0\ \mathrm{h}$) from $E(0) = 0$ to $75.0\%$ recovery:**
   Solving $1 - e^{-k_{\mathrm{deg}} t} = 0.750$ gives $e^{-k_{\mathrm{deg}} t} = 0.250$, so:
   $$
   t = \frac{\ln 4}{0.0231049\ \mathrm{h}^{-1}} = 60.00\ \mathrm{h}
   $$
   (exactly two endogenous enzyme turnover half-lives).

6. **Reconciling `labs/cyp-inhibition-replicates-synthetic.csv`:**
   Across $4$ replicates per condition, `vehicle` velocities average $20.00\ \mu\mathrm{M/min}$ at $5.0\ \mu\mathrm{M}$ and $50.00\ \mu\mathrm{M/min}$ at $25.0\ \mu\mathrm{M}$ (matching exact Michaelis–Menten kinetics with $V_{\max} = 80.0\ \mu\mathrm{M/min}$ and $K_m = 15.0\ \mu\mathrm{M}$), whereas `inhibitor_m19` averages $10.00\ \mu\mathrm{M/min}$ at $5.0\ \mu\mathrm{M}$ and $33.33\ \mu\mathrm{M/min}$ at $25.0\ \mu\mathrm{M}$ (consistent with competitive elevation of apparent $K_m'$ from $15.0$ to $35.0\ \mu\mathrm{M}$ at fixed $V_{\max} = 80.0\ \mu\mathrm{M/min}$).

## Regimes and model breakdown

Static DDI equations provide conservative screening flags rather than exact dynamic forecasts:

- **Static peak $[I]_u$ conservatism vs. dynamic PBPK:** Plugging peak hepatic portal-inlet unbound concentration $[I]_{u,\mathrm{inlet},\max}$ into the static AUCR equation treats transient peak inhibition as constant across the entire victim washout window, systematically overpredicting real time-varying dynamic AUCR (making static screens useful conservative upper bounds).
- **Combined gut-wall ($F_G$) and hepatic ($F_H$) interactions:** For oral victims with extensive intestinal CYP3A metabolism ($F_G \ll 1$), perpetrator inhibition boosts both $F_G$ and hepatic survival multiplicatively: $\mathrm{AUCR}_{\mathrm{total}} = (F_G'/F_G) \times \mathrm{AUCR}_H$.
- **Mixed inhibition and induction:** A single compound can simultaneously act as a reversible/MBI CYP inhibitor and a PXR/CAR transcriptional inducer (raising $k_{\mathrm{syn}}$), producing net time-dependent DDI trajectories that switch from net inhibition on day 1 to net induction by day 7!
- **Active circulating metabolites:** Neglecting inhibitory metabolites whose circulating $[M]_u / K_{i,M}$ exceeds parent $[I]_u / K_i$ causes severe underprediction of clinical-analog DDI risk.

All compounds, microsomal velocity tables, and DDI equations in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical prescribing, drug-interaction alert, regulatory, or credentialing claims.
