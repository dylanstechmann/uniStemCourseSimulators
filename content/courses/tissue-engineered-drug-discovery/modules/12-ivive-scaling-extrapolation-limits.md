# In Vitro-In Vivo Extrapolation (IVIVE) Scaling and Conceptual Extrapolation Limits

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Bottom-Up Hepatocellularity and Organ-Mass Scaling Factors

In vitro–in vivo extrapolation (IVIVE) translates cellular intrinsic clearance measured in an engineered liver construct ($CL_{\text{int,cell}}$, typically $\mu\text{L}\cdot\text{min}^{-1}\cdot(10^6\text{ cells})^{-1}$) into a theoretical whole-organ intrinsic clearance benchmark ($CL_{\text{int,organ}}$) using physiological scaling factors: hepatocellularity per gram of liver (HPGL, e.g., $1.20 \times 10^8\text{ cells/g}$) and reference organ mass $W_L$ (e.g., $1500\text{ g}$):

$$CL_{\text{int,u,scaled}} = \frac{CL_{\text{int,app}}}{f_{u,\text{inc}}}\,\times\,\text{HPGL}\,\times\,W_L,$$

where $f_{u,\text{inc}}$ corrects for non-specific binding inside the incubation medium or chip matrix. To embed this unbound intrinsic clearance into a well-stirred organ clearance model with reference plasma unbound fraction $f_{u,p}$ and blood-to-plasma partitioning $R_B$ ($f_{u,b} = f_{u,p} / R_B$), one evaluates:

$$CL_{H,\text{scaled}} = Q_H\,\frac{f_{u,b}\,CL_{\text{int,u,scaled}}}{Q_H + f_{u,b}\,CL_{\text{int,u,scaled}}}.$$

## 2. Empirical Scaling Factors and Why Naive IVIVE Diverges

Even when incubation binding $f_{u,\text{inc}}$ and PDMS sorption are corrected accurately, bottom-up IVIVE from 2D hepatocytes or early 3D MPS commonly underpredicts reference clearance by $2\times$ to $5\times$. Major mechanistic drivers include:
- **Cytochrome P450 and transporter dedifferentiation:** Loss of polar bile-canaliculi architecture or oxygen-gradient zonation lowers per-cell catalytic turnover relative to freshly isolated parenchyma.
- **Perfusion–diffusion masking:** High Thiele modulus ($\phi > 1$) inside thick spheroids or hydrogels hides true $CL_{\text{int}}$ behind effectiveness factor $\eta < 1$.
- **Inter-donor biological variance:** Enzyme abundance varies across cell donors and passage numbers; propagating multiplicative uncertainty across $f_{u,\text{inc}}$, $CL_{\text{int,cell}}$, and HPGL widens prediction intervals substantially.

## 3. Strict Conceptual Scope Limits on IVIVE Calculations

Within this educational course, bottom-up IVIVE equations serve solely to analyze mathematical sensitivity, unit consistency, and bias propagation across synthetic scaling chains. Synthetic IVIVE benchmarks **never** establish human first-in-human starting doses, clinical therapeutic windows, patient dosing adjustments, or regulatory waiver submissions.

## 4. First-Principles Derivation: Bottom-Up IVIVE Scaling Chain, Log-Variance Error Budget, and Underprediction Bias Diagnostics

### 4.1 Complete Bottom-Up IVIVE Dimensional Scaling Chain (Hepatocyte and Recombinant ISEF Routes)

Begin from a linear substrate-depletion time course $C(t) = C_0 e^{-k_{\text{dep}} t}$ measured in an engineered hepatocyte suspension or perfused liver chip containing viable cell density $C_{\text{cell}}$ (in $10^6\text{ cells/mL}$, or $N_{\text{cell}}/V_{\text{inc}}$). Because first-order depletion rate satisfies $k_{\text{dep}} = f_{u,\text{inc}}\,CL_{\text{int,u,cell}}\,C_{\text{cell}}$, dividing by cell density and incubation unbound fraction isolates intrinsic unbound cellular clearance:

$$CL_{\text{int,u,cell}} = \frac{k_{\text{dep}}}{C_{\text{cell}}\,f_{u,\text{inc}}} = \frac{CL_{\text{int,app}}}{f_{u,\text{inc}}} \quad \left[\mu\text{L}\cdot\text{min}^{-1}\cdot(10^6\text{ cells})^{-1}\right].$$

Multiplying by hepatocellularity per gram liver ($\text{HPGL}$, in $10^6\text{ cells/g}$) and reference liver weight ($W_{\text{liver}}$, in $\text{g}$), then applying the $10^{-3}\text{ mL}/\mu\text{L}$ unit conversion yields the bottom-up whole-organ unbound intrinsic clearance:

$$CL_{\text{int,in\,vivo}} = CL_{\text{int,u,cell}} \times \text{HPGL} \times W_{\text{liver}} \times 10^{-3}\ \text{mL}/\mu\text{L}.$$

For recombinant individual CYP enzyme kinetics (expressed per pmol enzyme), the analogous pathway sums across isoforms $j$ weighted by the **intersystem extrapolation factor** ($\text{ISEF}_j$, correcting recombinant-to-native catalytic efficiency), microsomal isoform abundance ($\text{Abund}_j$, $\text{pmol CYP/mg protein}$), and microsomal protein per gram liver ($\text{MPPGL}$, $\text{mg/g}$):

$$CL_{\text{int,in\,vivo}} = \left(\sum_j \text{ISEF}_j \times CL_{\text{int,u,rCYP},j} \times \text{Abund}_j\right) \times \text{MPPGL} \times W_{\text{liver}} \times 10^{-3}.$$

Finally, converting plasma unbound fraction $f_{u,p}$ to blood unbound fraction $f_{u,b} = f_{u,p}/R_B$ (so blood-based clearance respects total blood flow $Q_H$) maps $Y = f_{u,b}\,CL_{\text{int,in\,vivo}}$ into theoretical organ clearance $CL_H = Q_H Y / (Q_H + Y)$.

### 4.2 Log-Variance Error-Propagation Budget Across $f_{u,\text{inc}}$, $f_{u,p}$, and $\text{ISEF}$

Because the bottom-up scaling chain multiplies six uncertain biological and analytical quantities, errors compound multiplicatively rather than additively. Introduce an overall empirical/enzymatic scaling factor $\text{ISEF}$ (representing isoform scaling or cellular-activity factor) into the single-pathway product:

$$Y = f_{u,b}\,CL_{\text{int,in\,vivo}} = \frac{f_{u,p}\,CL_{\text{int,app}}\,\text{ISEF}\,\text{HPGL}\,W_{\text{liver}}}{R_B\,f_{u,\text{inc}}}.$$

Taking the natural logarithm linearizes all multiplicative ratios into sums and differences:

$$\ln Y = \ln f_{u,p} + \ln CL_{\text{int,app}} + \ln \text{ISEF} + \ln \text{HPGL} + \ln W_{\text{liver}} - \ln R_B - \ln f_{u,\text{inc}}.$$

Assuming independent log-normal input uncertainties with log-variances $\sigma_{\ln X}^2 = \ln(1 + \text{CV}_X^2) \approx \text{CV}_X^2$ (for small CVs), the variance of $\ln Y$ equals the **exact sum of individual log-variances**—even for factors sitting in the denominator ($f_{u,\text{inc}}, R_B$), because $(-1)^2 = +1$:

$$\sigma_{\ln Y}^2 = \sigma_{\ln CL_{\text{int,app}}}^2 + \sigma_{\ln f_{u,\text{inc}}}^2 + \sigma_{\ln f_{u,p}}^2 + \sigma_{\ln R_B}^2 + \sigma_{\ln \text{ISEF}}^2 + \sigma_{\ln \text{HPGL}}^2 + \sigma_{\ln W_{\text{liver}}}^2.$$

Now propagate $\sigma_{\ln Y}^2$ and flow uncertainty $\sigma_{\ln Q_H}^2$ through the nonlinear well-stirred relation $CL_H = \frac{Q_H Y}{Q_H + Y}$. Differentiating $\ln CL_H = \ln Q_H + \ln Y - \ln(Q_H + Y)$ gives the two dimensionless **sensitivity elasticities**:

$$\frac{\partial \ln CL_H}{\partial \ln Y} = \frac{Q_H}{Q_H + Y} = 1 - E_H = F_H, \qquad \frac{\partial \ln CL_H}{\partial \ln Q_H} = \frac{Y}{Q_H + Y} = E_H.$$

Applying first-order delta-method error propagation proves the **well-stirred IVIVE log-variance budget**:

$$\sigma_{\ln CL_H}^2 = (1 - E_H)^2\,\sigma_{\ln Y}^2 + E_H^2\,\sigma_{\ln Q_H}^2.$$

The symmetric $95\%$ multiplicative fold-uncertainty interval around median predicted $CL_H$ is $\left[CL_H / \text{FE}_{95},\; CL_H \cdot \text{FE}_{95}\right]$ where $\text{FE}_{95} = \exp(1.96\,\sigma_{\ln CL_H})$. This reveals an essential regime split: for low-extraction compounds ($E_H \ll 1$), $(1 - E_H)^2 \approx 1$ transmits every upstream error in $f_{u,\text{inc}}, f_{u,p}, \text{ISEF}$ directly into $CL_H$; for high-extraction compounds ($E_H \to 1$), intrinsic parameter errors are strongly damped by $(1 - E_H)^2$ while hepatic flow variance $\sigma_{\ln Q_H}^2$ dominates!

### 4.3 Systematic Underprediction Bias Diagnostics (AFE, AAFE, and Mechanistic Decomposition)

Across a benchmark panel of $N$ synthetic reference compounds with predicted clearances $\hat{CL}_i$ and reference values $CL_{\text{ref},i}$, separate systematic directional bias from random scatter using **average fold error** (AFE) and **absolute average fold error** (AAFE):

$$\text{AFE} = 10^{\frac{1}{N}\sum_{i=1}^N \log_{10}(\hat{CL}_i / CL_{\text{ref},i})}, \qquad \text{AAFE} = 10^{\frac{1}{N}\sum_{i=1}^N \left|\log_{10}(\hat{CL}_i / CL_{\text{ref},i})\right|}.$$

An unbiased but noisy model gives $\text{AFE} \approx 1.0$ with $\text{AAFE} > 1.5$, whereas systematic underprediction yields $\text{AFE} < 0.5$ alongside $\text{AAFE} \approx 1/\text{AFE}$. Mechanistically, three unmodeled assay artifacts multiply into observed intrinsic clearance:

$$\frac{CL_{\text{int,obs}}}{CL_{\text{int,true}}} = \eta(\Phi)\cdot \delta_{\text{CYP}}\cdot \frac{f_{u,\text{inc,assumed}}}{f_{u,\text{inc,true}}}\cdot f_{\text{free,PDMS}},$$

where $\eta(\Phi) < 1$ is 3D Thiele diffusion masking, $\delta_{\text{CYP}} < 1$ is culture-induced enzyme loss, and $f_{\text{free,PDMS}} < 1$ is uncorrected wall loss. Applying a single global empirical scaling factor $\text{ESF} = \text{AFE}^{-1}$ may force $\text{AFE} = 1$ on the calibration set, but fails completely out-of-sample whenever a new compound shifts across $\log P$ ($f_{\text{free,PDMS}}$) or turnover speed ($\eta(\Phi)$).

## 5. Worked Example: Synthetic Bottom-Up IVIVE Scaling Chain and Log-Variance Budget

Consider a synthetic hepatocyte MPS measurement with apparent clearance $CL_{\text{int,app}} = 18.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot(10^6\text{ cells})^{-1}$, incubation free fraction $f_{u,\text{inc}} = 0.750$, $\text{HPGL} = 1.20 \times 10^8\text{ cells/g}$ ($120 \times 10^6\text{ cells/g}$), synthetic reference liver mass $W_L = 1500\text{ g}$, blood flow $Q_H = 1500\text{ mL/min}$, $f_{u,p} = 0.050$, and $R_B = 1.00$:

1. **Unbound cellular intrinsic clearance:** $CL_{\text{int,u,cell}} = 18.0 / 0.750 = 24.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot(10^6\text{ cells})^{-1}$.
2. **Whole-organ scaled unbound intrinsic clearance:** $CL_{\text{int,u,scaled}} = 24.0 \times 120 \times 1500 \times 10^{-3} = 4320\text{ mL/min}$.
3. **Well-stirred organ clearance:** $f_{u,b}\,CL_{\text{int,u,scaled}} = 0.050 \times 4320 = 216.0\text{ mL/min}$, yielding $CL_{H,\text{scaled}} = 1500 \times \frac{216.0}{1500 + 216.0} = 188.8\text{ mL/min}$ (extraction ratio $E_H = 0.1259$, $F_H = 0.8741$).
4. **Log-variance uncertainty budget:** Suppose independent log-standard deviations are $\sigma_{\ln CL_{\text{int,app}}} = 0.25$, $\sigma_{\ln f_{u,\text{inc}}} = 0.20$, $\sigma_{\ln f_{u,p}} = 0.30$, $\sigma_{\ln \text{ISEF}} = 0.35$, and $\sigma_{\ln \text{HPGL}} = 0.15$ (with exact $R_B, W_L$ and $\sigma_{\ln Q_H} = 0.15$). Then $\sigma_{\ln Y}^2 = 0.25^2 + 0.20^2 + 0.30^2 + 0.35^2 + 0.15^2 = 0.3375$ ($\sigma_{\ln Y} = 0.5809$). At $E_H = 0.1259$, $\sigma_{\ln CL_H} = \sqrt{(0.8741)^2(0.3375) + (0.1259)^2(0.0225)} = 0.5082$, giving a $95\%$ fold-uncertainty factor of $\exp(1.96 \times 0.5082) = 2.71\times$ around $188.8\text{ mL/min}$—dominated by $\text{ISEF}$ ($36\%$ of $\sigma_{\ln Y}^2$) and $f_{u,p}$ ($27\%$).

## 6. Quantitative Scaling & Regime Comparison Table

| IVIVE Scaling / Error Regime | Controlling Parameter / Criterion | Scaling / Variance Formula | Extrapolation & Diagnostic Implication |
| --- | --- | --- | --- |
| Low-extraction capacity limit | $E_H < 0.20$ ($F_H > 0.80$) | $\sigma_{\ln CL_H} \approx \sigma_{\ln Y}$ | Full $f_{u,\text{inc}}, f_{u,p}, \text{ISEF}$ uncertainty propagates into $CL_H$ |
| High-extraction flow limit | $E_H > 0.80$ ($F_H < 0.20$) | $\sigma_{\ln CL_H} \approx E_H \sigma_{\ln Q_H}$ | Intrinsic enzyme error damped by $(1 - E_H)^2$; flow uncertainty dominates |
| Neglected incubation binding | True $f_{u,\text{inc}} < 1$, assumed $1$ | $CL_{\text{int,bias}} = f_{u,\text{inc}} < 1$ | Systematically underpredicts intrinsic clearance of lipophilic bases |
| High-protein-binding boundary | $f_{u,p} < 0.01$ | Large $\sigma_{\ln f_{u,p}}$, $f_{u,p}/f_{u,\text{inc}}$ ratio | Equilibrium dialysis error dominates total log-variance budget |
| Systematic bias (underprediction) | $\text{AFE} < 0.5$, $\text{AAFE} \approx \text{AFE}^{-1}$ | $\text{AFE} = \eta\,\delta_{\text{CYP}}\,f_{\text{free}}$ | Diagnoses mechanistic dedifferentiation or Thiele masking before ESF fitting |
| Random donor / assay scatter | $\text{AFE} \approx 1.0$, $\text{AAFE} > 2.0$ | $\text{FE}_{95} = \exp(1.96\,\sigma_{\ln CL_H})$ | Cannot be fixed by constant ESF; requires tighter $f_u$/donor control |

## 7. Model Breakdown & Experimental Confounders

Bottom-up hepatocyte and recombinant-CYP IVIVE chains break down under five major scientific and experimental confounders:

1. **Correlated errors in $f_{u,p}$ and $f_{u,\text{inc}}$:** When both plasma binding and incubation binding are measured with the same rapid-equilibrium dialysis protocol, non-specific membrane loss cancels partially in the ratio $f_{u,p}/f_{u,\text{inc}}$ ($\text{Cov}(\ln f_{u,p}, \ln f_{u,\text{inc}}) > 0$), making independent variance summation slightly conservative unless covariance is estimated.
2. **Extrahepatic, biliary, and renal clearance omissions:** Scaling hepatic hepatocyte depletion alone ignores intestinal first-pass CYP3A4, renal OAT/OCT secretion, and canalicular bile efflux, causing systematic discrepancy when compared to whole-body clearance benchmarks.
3. **Active hepatic uptake rate limitation:** For BCS Class 3/4 acids cleared via OATP1B1/1B3, intracellular unbound concentration $C_{u,\text{cell}}$ differs from extracellular $C_{u,\text{blood}}$ ($K_{p,uu} \neq 1$), invalidating single-step hepatocyte metabolic scaling without explicit uptake–efflux–metabolism deconvolution.
4. **Confounding of Thiele masking with biological dedifferentiation:** Fitting a single empirical ESF across both low- and high-turnover substrates masks diffusion-limited $\eta(\Phi)$ attenuation inside 3D spheroids as apparent enzyme loss, causing non-transferable extrapolations across chip geometries.
5. **Non-operational scope boundaries:** All scaling equations, log-variance budgets, and fold-error diagnostics are theoretical educational sensitivity demonstrations and are strictly excluded from human dosing, first-in-human dose selection, clinical trial design, commercialization, or FDA/EMA regulatory filings.
