# In Vitro-In Vivo Extrapolation (IVIVE) Scaling and Conceptual Extrapolation Limits

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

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

## 4. Worked Example: Synthetic Bottom-Up IVIVE Scaling Chain

Consider a synthetic hepatocyte MPS measurement with apparent clearance $CL_{\text{int,app}} = 18.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot(10^6\text{ cells})^{-1}$, incubation free fraction $f_{u,\text{inc}} = 0.750$, $\text{HPGL} = 1.20 \times 10^8\text{ cells/g}$ ($120 \times 10^6\text{ cells/g}$), synthetic reference liver mass $W_L = 1500\text{ g}$, blood flow $Q_H = 1500\text{ mL/min}$, $f_{u,p} = 0.050$, and $R_B = 1.00$:

1. **Unbound cellular intrinsic clearance:** $CL_{\text{int,u,cell}} = 18.0 / 0.750 = 24.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot(10^6\text{ cells})^{-1}$.
2. **Whole-organ scaled unbound intrinsic clearance:** $CL_{\text{int,u,scaled}} = 24.0 \times 120 \times 1500 = 4.32 \times 10^6\ \mu\text{L/min} = 4320\text{ mL/min}$.
3. **Well-stirred organ clearance:** $f_{u,b}\,CL_{\text{int,u,scaled}} = 0.050 \times 4320 = 216.0\text{ mL/min}$, yielding $CL_{H,\text{scaled}} = 1500 \times \frac{216.0}{1500 + 216.0} = 188.8\text{ mL/min}$ (extraction ratio $E_H = 0.1259$).

## 5. Model Assumptions and Scope Boundaries

The scaling chain assumes homogeneous hepatocyte viability, constant $R_B$ across concentrations, negligible extrahepatic metabolism, and exact $f_{u,\text{inc}}$ measurement. All scaling outputs are theoretical educational sensitivity demonstrations and are strictly excluded from human dosing, clinical trial design, or regulatory filings.
