# CQA Mass Accounting, Step-Yield Coupling, and Impurity Partitioning

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercial lot-release claims.

## 1. Multi-Step Compounding Yields and Upstream Sizing

A downstream train connects $m$ unit operations in series (harvest clarification, affinity capture, intermediate polishing, final polishing, and formulation UF/DF), each with fractional product step yield $Y_k = M_{\text{out},k} / M_{\text{in},k}$. Neglecting recycle streams, overall train recovery compounds multiplicatively:

$$Y_{\text{overall}} = \prod_{k=1}^{m} Y_k, \qquad M_{\text{harvest}} = \frac{M_{\text{purified,target}}}{Y_{\text{overall}}}.$$

Because yields multiply, even moderate per-step losses compound rapidly: five steps averaging $88\%$ yield deliver only $0.88^5 = 52.8\%$ overall recovery, nearly doubling required bioreactor scale and resin volume.

## 2. Product-Normalized Impurity Accounting (ppm) and Clearance Factors

Process-related impurities such as host cell proteins (HCP) and residual DNA are tracked relative to product mass rather than absolute fluid concentration, because concentration/dilution steps change both species together. Defining impurity-to-product ratio in parts per million ($\text{ppm} = \text{mg impurity} / \text{kg product} = \mu\text{g/g}$):

$$R_{\text{imp}} = \frac{C_{\text{imp}}}{C_{\text{prod}}} \times 10^6 \quad [\text{ppm}].$$

Across step $k$ with product step yield $Y_{p,k}$ and impurity carryover fraction $Y_{\text{imp},k} = M_{\text{imp,out},k} / M_{\text{imp,in},k}$, the true **impurity clearance factor** $CF_k$ is:

$$CF_k = \frac{R_{\text{imp,in},k}}{R_{\text{imp,out},k}} = \frac{Y_{p,k}}{Y_{\text{imp},k}}, \qquad R_{\text{imp,out},k} = \frac{R_{\text{imp,in},k}}{CF_k}.$$

Notice that a step losing half its product ($Y_{p,k} = 0.50$) while removing $50\%$ of impurity ($Y_{\text{imp},k} = 0.50$) achieves $CF_k = 1.0$—zero net purification on a product-normalized ppm basis!

## 3. Elution Pooling Cut-Points and Yield–Purity Pareto Trade-Offs

Product-related impurities such as high-molecular-weight aggregates ($M_{\text{agg}}$) co-elute partially with active monomer ($M_{\text{mono}}$) in polishing columns. Narrowing collection cut-points rejects tailing aggregates (boosting monomer fraction $f_{\text{mono}} = M_{\text{mono}} / (M_{\text{mono}} + M_{\text{agg}})$) at the direct expense of discarded monomer yield, forming an operational Pareto frontier.

## 4. Worked Example: Synthetic Four-Step Yield and HCP Clearance Audit

Suppose a target purified output of $M_{\text{target}} = 3.60\text{ kg}$ traverses four sequential units with yields $[0.95, 0.90, 0.92, 0.96]$, and Step 2 receives $1800\text{ ppm}$ HCP with $Y_{p,2} = 0.90$ and $Y_{\text{imp},2} = 0.020$:

1. **Overall yield and harvest load:** $Y_{\text{overall}} = 0.95 \times 0.90 \times 0.92 \times 0.96 = 0.7551$, requiring $M_{\text{harvest}} = 3.60 / 0.7551 = 4.767\text{ kg}$ in the bioreactor.
2. **Step 2 HCP clearance:** $CF_2 = \frac{0.90}{0.020} = 45.0$, lowering post-Step-2 HCP to $1800 / 45.0 = 40.0\text{ ppm}$.
3. **Polishing monomer fraction:** If Step 3 collects $86.0\text{ g}$ monomer alongside $1.10\text{ g}$ aggregate per cycle, monomer purity is $f_{\text{mono}} = \frac{86.0}{86.0 + 1.10} \times 100\% = 98.74\%$.

## 5. Model Assumptions and Scope Boundaries

Fixed step yields and clearance factors assume feed-invariant partitioning within validated load ranges; extreme feed HCP surges can saturate bind-and-elute polishing resins and degrade $CF_k$. All specifications and impurity values are synthetic teaching models with no clinical or commercial release implications.
