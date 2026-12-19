# Hemocytometry Chamber Geometry, Poisson Counting Statistics, and Viability Error Propagation

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no clinical hematology or validated assay qualification.

## 1. Chamber Geometry and Concentration Conversion

A standard Neubauer-type hemocytometer traps an aliquot beneath a coverglass held at nominal depth $h = 0.10\text{ mm}$ ($0.010\text{ cm}$) above an etched $1.0\text{ mm} \times 1.0\text{ mm}$ primary square. Each large corner square therefore encloses a defined volume

$$V_{\text{sq}} = (0.10\text{ cm})(0.10\text{ cm})(0.010\text{ cm}) = 1.0 \times 10^{-4}\text{ mL}.$$

If $N_{\text{live}}$ unstained (dye-excluding) cells are tallied across $k$ large squares after mixing the cell suspension with Trypan Blue at total dilution factor $D = V_{\text{total}} / V_{\text{sample}}$ (for example, $1:1$ mixing gives $D = 2.0$), the estimated viable-cell concentration in the original suspension is

$$C_v = \frac{N_{\text{live}}}{k}\,D\,(10^4\text{ mL}^{-1}).$$

Consistent boundary rules (such as counting cells touching the top and left borders while excluding bottom and right borders) prevent systematic double-counting along grid lines.

## 2. Poisson Counting Statistics and Sample-Size Planning

When a suspension is uniformly mixed and cells enter each $10^{-4}\text{ mL}$ grid square independently at low volume fraction, the total tally $N$ across $k$ squares follows a Poisson distribution with mean $\lambda = k\bar{n}$ and variance $\sigma_N^2 = \lambda$. Estimating the standard deviation directly from the observed total count gives $\hat{\sigma}_N = \sqrt{N}$ and relative standard error (coefficient of variation)

$$\text{CV}_N = \frac{\sqrt{N}}{N} = \frac{1}{\sqrt{N}}.$$

This simple square-root scaling governs experimental precision: counting only $25$ cells produces $\text{CV} = 20\%$, whereas attaining a target relative precision $\text{CV}_{\text{target}}$ requires counting at least

$$N_{\text{req}} = \frac{1}{\text{CV}_{\text{target}}^2}$$

cells across sufficient squares or replicate chamber loadings. Notice that averaging across $4$ squares helps only insofar as it increases total tallied events $N = k\bar{n}$—if each square contains only $10$ cells ($N = 40$), the Poisson CV remains $15.8\%$.

## 3. Binomial Viability and Propagated Concentration Uncertainty

In a Trypan Blue exclusion assay, each counted cell is classified as viable ($N_{\text{live}}$) or dye-permeable non-viable ($N_{\text{dead}}$), with $N_{\text{tot}} = N_{\text{live}} + N_{\text{dead}}$. Conditioning on $N_{\text{tot}}$ yields the sample viability fraction $\hat{v} = N_{\text{live}} / N_{\text{tot}}$ with binomial standard error

$$\text{SE}(\hat{v}) = \sqrt{\frac{\hat{v}(1 - \hat{v})}{N_{\text{tot}}}}.$$

When pipetting dilution uncertainty $\sigma_D/D$ and chamber depth tolerance $\sigma_h/h$ are independent of Poisson counting noise, fractional variances add in quadrature:

$$\left(\frac{\sigma_{C_v}}{C_v}\right)^2 = \frac{1}{N_{\text{live}}} + \left(\frac{\sigma_D}{D}\right)^2 + \left(\frac{\sigma_h}{h}\right)^2.$$

Importantly, Poisson formulas capture **random sampling variance only**. They cannot correct systematic errors such as cell settling in a tube prior to loading, capillary separation from an improperly seated coverglass, cell lysis during prolonged Trypan Blue exposure, or clumped hPSC aggregates that violate single-particle independence.

## 4. Worked Example: Multi-Square Viable Count and Uncertainty

Suppose $k = 4$ corner squares yield $N_{\text{live}} = 216$ live cells and $N_{\text{dead}} = 54$ blue cells ($N_{\text{tot}} = 270$) at dilution factor $D = 2.0$:
1. **Viable concentration:** $\bar{n}_{\text{live}} = 216/4 = 54.0$ cells/square, so $C_v = 54.0 \times 2.0 \times 10^4 = 1.08 \times 10^6\text{ cells/mL}$.
2. **Poisson counting CV:** $\text{CV}_{\text{live}} = 1/\sqrt{216} = 6.80\%$. To tighten $\text{CV}$ to $5.0\%$, one needs $N_{\text{req}} = 1/(0.050)^2 = 400$ live cells.
3. **Viability and SE:** $\hat{v} = 216/270 = 0.800$ ($80.0\%$), with $\text{SE}(\hat{v}) = \sqrt{0.800 \times 0.200 / 270} = 0.0243$ ($2.43$ percentage points).

## 5. Model Assumptions and Scope Boundaries

Poisson counting assumes a homogeneous, monodisperse suspension of non-interacting single cells; multi-cell hPSC clumps follow compound-Poisson overdispersion where cluster-to-cluster variance exceeds $\sqrt{N}$. Dye exclusion detects membrane integrity loss rather than early apoptosis or metabolic arrest. All numbers are synthetic pedagogical benchmarks.
