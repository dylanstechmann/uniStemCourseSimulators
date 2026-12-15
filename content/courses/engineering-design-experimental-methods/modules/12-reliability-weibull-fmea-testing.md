# Reliability Engineering: Weibull Hazard Scaling, Redundancy, FMEA RPN, and Accelerated Life Testing

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Weibull Distribution, Hazard Rate, and $B_p$ Life Quantiles

Time-to-failure modeling in engineering reliability captures changing failure physics across component life through the two-parameter **Weibull distribution** with shape parameter $\beta > 0$ and characteristic life (scale) parameter $\eta > 0$ (where $R(\eta) = e^{-1} \approx 0.3679$):

$$R(t) = \exp\!\left[-\left(\frac{t}{\eta}\right)^{\beta}\right], \qquad h(t) = \frac{f(t)}{R(t)} = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}.$$

The shape $\beta$ diagnoses the dominant failure regime on the bathtub curve:
- **$\beta < 1$ (decreasing hazard):** Infant mortality from manufacturing defects or burn-in flaws.
- **$\beta = 1$ (constant hazard $h = 1/\eta$):** Memoryless exponential random failures (MTTF $= \eta$).
- **$\beta > 1$ (increasing hazard):** Wear-out physics such as fatigue crack growth, bearing spalling, or insulation aging.

Inverting $R(B_p) = 1 - p/100$ gives the $B_p$ quantile life (for example, $B_{10}$ life where $10\%$ fail and $90\%$ survive):

$$B_p = \eta\,\left[-\ln\!\left(1 - \frac{p}{100}\right)\right]^{1/\beta}, \qquad \ln\!\left[-\ln R(t)\right] = \beta\ln t - \beta\ln\eta.$$

## 2. Series/Parallel Redundancy, FMEA, and Arrhenius Acceleration

For independent subsystems, a **series** architecture fails if any element fails ($R_{\text{sys}} = \prod_{i=1}^{m} R_i$), whereas an active **parallel** architecture fails only if every element fails ($R_{\text{sys}} = 1 - \prod_{i=1}^{m}(1 - R_i)$).

Design Failure Modes and Effects Analysis (**FMEA**) prioritizes failure modes qualitatively via Severity ($S \in 1..10$), Occurrence ($O \in 1..10$), and Detection ($D \in 1..10$), forming Risk Priority Number $RPN = S \times O \times D$. Crucially, a high-severity hazard ($S = 10$, catastrophic failure) with low $O$ and easy $D$ can yield a smaller $RPN$ than a trivial nuisance mode ($S = 3, O = 7, D = 7 \implies RPN = 147$), so design reviews must evaluate Severity directly rather than thresholding on $RPN$ alone.

To compress multi-year wear-out tests into feasible lab schedules, **Arrhenius Accelerated Life Testing (ALT)** elevates absolute temperature $T_{\text{test}} > T_{\text{use}}$ (in kelvins) when degradation follows single-mechanism thermal activation energy $E_a$ ($k_B = 8.6173 \times 10^{-5}\text{ eV/K}$):

$$AF = \exp\!\left[\frac{E_a}{k_B}\left(\frac{1}{T_{\text{use}}} - \frac{1}{T_{\text{test}}}\right)\right], \qquad t_{\text{use}} = AF \cdot t_{\text{test}}.$$

## 3. Worked Example: Synthetic Weibull $B_{10}$ Life, Parallel Redundancy, and Arrhenius Factor

Consider a synthetic seal assembly modeled with Weibull parameters $\beta = 2.00$ and $\eta = 4000\text{ h}$, operating at $T_{\text{use}} = 310\text{ K}$ and accelerated at $T_{\text{test}} = 360\text{ K}$ with $E_a = 0.700\text{ eV}$:

1. **Reliability at $t = 1200\text{ h}$ & $B_{10}$ life:** $R(1200) = \exp(-(1200/4000)^{2.0}) = \exp(-0.0900) = 0.91393$, and $B_{10} = 4000\,[-\ln(0.90)]^{1/2.0} = 4000\,(0.105361)^{0.5} = 1298.4\text{ h}$.
2. **Parallel backup:** Two independent parallel units each having $R = 0.91393$ achieve $R_{\text{par}} = 1 - (1 - 0.91393)^2 = 1 - 0.08607^2 = 0.99259$.
3. **Arrhenius acceleration:** $AF = \exp\!\left[\frac{0.700}{8.6173 \times 10^{-5}}\left(\frac{1}{310} - \frac{1}{360}\right)\right] = \exp(8123.2 \times 4.4803 \times 10^{-4}) = \exp(3.6394) = 38.07$, compressing $38{,}070\text{ h}$ into $1000\text{ h}$ of test time.

## 4. Assumptions and Scope Boundaries

Series/parallel formulas assume statistically independent failures (ignoring common-cause power, thermal, or vibration shocks). Arrhenius scaling fails if elevated temperature crosses a phase transition or activates a new failure mode absent at $T_{\text{use}}$. All models here are synthetic engineering reliability studies and exclude clinical shelf-life claims or regulatory certification.
