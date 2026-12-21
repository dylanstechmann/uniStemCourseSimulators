# Dilutions and dilution series

Diluting is the most frequent calculation at a bench: a 10× buffer to 1×, a stock drug to its working concentration, a culture to countable numbers of colonies, a protein standard into a series. The arithmetic is simple, but the conventions for naming dilutions are inconsistent, and errors compound along a series. This lesson fixes the conventions, sets out serial and parallel series, and shows how pipetting error accumulates.

## Learning objectives

By the end of this lesson, you should be able to:

1. Use C₁V₁ = C₂V₂ to plan a single dilution, and state the dilution factor unambiguously.
2. Design a serial dilution series to reach a target dilution, and compute the dilution of every tube.
3. Back-calculate a concentration in the original sample from a count or a reading in a diluted tube.
4. Compare serial and parallel dilution series, and estimate how pipetting errors propagate along a series.

## One dilution: C₁V₁ = C₂V₂

The amount of solute does not change when solvent is added, so the concentration times the volume is the same before and after: C₁V₁ = C₂V₂. To make 500 mL of 1× buffer from a 10× stock, V₁ = 1 × 500/10 = 50 mL of stock, made up to 500 mL, which means adding 450 mL of water.

A **dilution factor** is the ratio of the final volume to the volume of the sample: 50 mL made up to 500 mL is a tenfold dilution, written 1:10, 1/10 or 10⁻¹. Here 1:10 means one part in ten parts total. Some fields write "1:9" for one part sample plus nine parts diluent, which is the same tenfold dilution. Because the two readings differ, write the volumes in a protocol (for example "100 µL into 900 µL") rather than a ratio alone.

## Serial dilution series

In a serial dilution each tube is made from the previous one. With a constant step of factor f, after n steps the dilution is f⁻ⁿ. A tenfold series of 100 µL into 900 µL, or 10 mL into 90 mL as in the [plate-count protocol](#/bench/decimal-dilution-aerobic-plate-count), gives 10⁻¹, 10⁻², 10⁻³ and so on. A fivefold series of 200 µL into 800 µL reaches 5⁻⁴ = 1/625 after four steps.

Serial series are the only practical way to reach very large dilutions, which is why microbiology uses them to bring a sample containing millions of cells per millilitre down to tens or hundreds of colonies on a plate. The cost is that each tube inherits every earlier error.

**Back-calculation.** The concentration in the original sample is the measured quantity divided by the volume plated and by the dilution of the tube it came from. If 47 colonies grow from 0.1 mL of the 10⁻⁵ tube, the original concentration is 47/(0.1 mL × 10⁻⁵) = 4.7 × 10⁷ CFU/mL. The [plate-count protocol](#/bench/decimal-dilution-aerobic-plate-count) uses the same reasoning to combine plates from several dilutions, as FDA BAM Chapter 3 describes: total colonies on the countable plates divided by the total amount of sample they received.

## Parallel dilution series

In a parallel series every tube is made directly from the same stock. A protein standard curve from a 2.00 mg/mL stock might use 5, 10, 20 and 40 µL each made up to 200 µL, giving 0.0500, 0.100, 0.200 and 0.400 mg/mL. Errors do not accumulate, because no tube depends on another, but very large dilutions would need impractically small volumes of stock. Standard curves usually use parallel series or short serial series for this reason.

## How errors propagate

Suppose each transfer is accurate to within a relative error e, independent from step to step. After n serial steps:

- **Random errors** add in quadrature, so the relative error of the final tube is about e√n. With e = 1% and six steps, about 2.4%.
- **Systematic errors** multiply. A pipette that always delivers 1% too much makes each step slightly stronger than intended, and after six steps the final tube is 1.01⁶ − 1 = 6.2% too concentrated.

A transfer that loses liquid systematically is just as bad. Delivering 98 µL instead of 100 µL into 900 µL gives 98/998 = 0.0982 of the intended 0.1, about 2% low per step. A reused tip or pipet is worse in the other direction: liquid left in it from a stronger tube is carried into a weaker one. In the plate-count simulation a reused pipet carrying 0.1 mL back from a dilution ten times stronger makes each step about 10% too strong, which roughly doubles the count by the fifth dilution.

Three habits keep serial series honest: mix each tube thoroughly before taking from it, use a fresh tip for every transfer, and check pipettes regularly, as in the [gravimetric verification protocol](#/bench/micropipette-gravimetric-verification).

## First-principles derivation

Both single dilutions and multi-step dilution series obey exact solute-mole conservation coupled with multiplicative error propagation across consecutive liquid transfers.

### 1. Solute conservation across geometric serial dilutions

At step $i$ of a dilution series, an aliquot of volume $v_i$ drawn from tube $i - 1$ (concentration $C_{i-1}$) is mixed with diluent of volume $d_i$ to reach total mixed volume $V_i = v_i + d_i$ (assuming dilute-solution volume additivity). Conservation of solute moles (or viable colony-forming units in expectation) requires $C_i V_i = C_{i-1} v_i$, so

$$
C_i = C_{i-1}\,\frac{v_i}{V_i} = C_{i-1}\,r_i = \frac{C_{i-1}}{f_i}
$$

where $r_i = v_i / V_i < 1$ is the step dilution ratio (fraction carried forward) and $f_i = V_i / v_i = 1 / r_i > 1$ is the step dilution factor. Unrolling this recurrence from the undiluted stock $C_0$ across $k$ consecutive transfers gives the geometric dilution law:

$$
C_k = C_0 \prod_{i=1}^{k} \frac{v_i}{V_i} = C_0\,r^k = \frac{C_0}{f^k}
$$

where the last two equalities hold for a uniform step ratio $r = v/V$ (factor $f = V/v$). When a plate receives volume $V_{\text{plate}}$ from tube $k$ and yields $N_{\text{col}}$ colonies, solving the mass balance $N_{\text{col}} = C_k V_{\text{plate}} = C_0 r^k V_{\text{plate}}$ recovers the back-calculation formula $C_0 = N_{\text{col}} / (V_{\text{plate}}\,r^k)$.

### 2. Quadrature propagation of multiplicative random pipetting error

Because $C_k$ is a product and quotient of $2k$ volumetric deliveries ($k$ transfers $v_1,\dots,v_k$ and $k$ final tube volumes $V_1,\dots,V_k$), taking the natural logarithm linearizes the error structure:

$$
\ln C_k = \ln C_0 + \sum_{i=1}^{k} \ln v_i - \sum_{i=1}^{k} \ln V_i
$$

Taking the first-order differential around the nominal values gives

$$
\frac{d C_k}{C_k} = \frac{d C_0}{C_0} + \sum_{i=1}^{k} \left(\frac{d v_i}{v_i} - \frac{d V_i}{V_i}\right)
$$

When $C_0$ is treated as fixed and each step's random transfer fluctuation $\delta v_i / v_i$ (standard deviation $\delta v / v$) and final-volume fluctuation $\delta V_i / V_i$ (standard deviation $\delta V / V$) are mutually independent with zero mean, the cross terms average to zero and variances add:

$$
\frac{\delta C_k}{C_k} = \sqrt{\sum_{i=1}^{k}\left[\left(\frac{\delta v_i}{v_i}\right)^2 + \left(\frac{\delta V_i}{V_i}\right)^2\right]} = \sqrt{k\left[\left(\frac{\delta v}{v}\right)^2 + \left(\frac{\delta V}{V}\right)^2\right]}
$$

Notice a subtle refinement when tubes are pre-filled with independent diluent volume $d_i$ so that $V_i = v_i + d_i$ shares the same delivery $v_i$ in numerator and denominator. Differentiating $\ln\!\left(\frac{v_i}{v_i + d_i}\right)$ with respect to $v_i$ and $d_i$ yields $\frac{\partial \ln r_i}{\partial \ln v_i} = \frac{d_i}{v_i + d_i} = 1 - r_i$ and $\frac{\partial \ln r_i}{\partial \ln d_i} = -(1 - r_i)$, multiplying the quadrature sum by $(1 - r)$. In a $1{:}10$ series ($r = 0.1$), $(1 - r) = 0.90$, whereas in a $1{:}2$ series ($r = 0.5$), $(1 - r) = 0.50$, meaning small-step serial dilutions partially self-damp transfer variance in $v_i$ because extra sample volume also enlarges total tube volume $V_i$. In the dilute-aliquot limit ($r \ll 1$), $(1 - r) \to 1$ and the independent $(v, V)$ formula above is recovered directly.

### 3. Systematic transfer bias and tip carryover compounding

Unlike zero-mean random noise (which grows as $\sqrt{k}$), a constant systematic relative bias $\epsilon$ per step has identical sign at every transfer and compounds exponentially:

$$
\frac{C_k^{\text{sys}}}{C_{k,\text{nom}}} = (1 + \epsilon)^k \implies \frac{\Delta C_k}{C_{k,\text{nom}}} = (1 + \epsilon)^k - 1 = k\epsilon + \frac{k(k - 1)}{2}\epsilon^2 + \cdots
$$

When the same pipette delivers $v(1 + \epsilon_v)$ into an exact pre-filled diluent volume $d$, the realized step ratio is $r_{\text{actual}} = \frac{v(1+\epsilon_v)}{d + v(1+\epsilon_v)} = r\,\frac{1+\epsilon_v}{1 + r\epsilon_v}$. For $\epsilon_v = -0.02$ ($98\,\mu\text{L}$ instead of $100\,\mu\text{L}$ into $900\,\mu\text{L}$), $r_{\text{actual}} = 98/998 = 0.0982$ ($-1.80\%$ per step rather than $-2.00\%$). Conversely, if a reused tip retains residual carryover volume $v_c$ from tube $i - 1$ when transferring from tube $i$ (where $C_{i-1} = f C_i$), the effective solute delivered into tube $i + 1$ rises by $(v C_i + v_c C_{i-1}) / (v C_i) = 1 + f(v_c/v)$—so even $1\%$ volume retention in a $10$-fold series adds roughly $+10\%$ systematic positive bias at every single step, multiplying into $(1.10)^5 \approx 1.61\times$ or more by tube 5.

## Quantitative scaling and regime comparison

The table below compares serial and parallel designs for reaching $10^{-6}$ or spanning a $16$-fold calibration window, assuming per-step random error $\delta v/v = 1.0\%$, $\delta V/V = 0.5\%$, and systematic bias $\epsilon = +1.0\%$ per step (synthetic model):

| Dilution strategy | Steps $k$ | Step factor $f$ | Total dilution | Random RSD $\delta C_k / C_k$ | Systematic bias $(1+\epsilon)^k - 1$ | Practical bench trade-off |
| --- | --- | --- | --- | --- | --- | --- |
| Parallel direct (calibration) | $1$ | $16$ | $6.25\times 10^{-2}$ | $1.12\%$ | $+1.00\%$ | Zero compounding; needs minimum reliable pipette volume |
| Two-step intermediate + parallel | $2$ | $100 \times 100$ | $10^{-4}$ | $1.58\%$ | $+2.01\%$ | Balances pipetting floor against small step count |
| Standard decimal serial | $6$ | $10$ | $10^{-6}$ | $2.74\%$ | $+6.15\%$ | Standard microbiology range; tip change mandatory |
| Twofold serial to $10^{-6}$ | $20$ | $2$ | $9.54\times 10^{-7}$ | $5.00\%$ (or $2.50\%$ coupled) | $+22.0\%$ | Extreme systematic drift; avoid for deep dilutions |
| Parallel direct to $10^{-6}$ | $1$ | $10^6$ | $10^{-6}$ | Infeasible | Infeasible | Requires $1\,\text{nL}$ into $1\text{ L}$ or $1\,\mu\text{L}$ into $1000\text{ L}$ |

## Model breakdown and bench confounders

- **Incomplete mixing and stratification.** Conservation $C_i = C_{i-1} r_i$ assumes uniform mixing before each transfer. Dense stocks (glycerol enzymes, concentrated sucrose) sink to tube bottoms; aspirating without vortexing injects unpredictable jumps that cannot be averaged out.
- **Discrete Poisson variance at low counts.** Continuous back-calculation breaks down at small colony counts because discrete cell arrival carries Poisson RSD $1/\sqrt{N_{\text{col}}}$ ($50\%$ at $4$ colonies), explaining why FDA BAM Chapter 3 restricts countable plates to $25\text{--}250$ (or $30\text{--}300$ in teaching practice).
- **Wall adsorption and clumping.** At dilutions beyond $10^{-5}$, proteins adsorb to tube walls and clumped cells grow as single colonies, undercounting viable concentration unless validated buffer additives are used.
- **Growth or osmotic lysis during delays.** Cells held in nutrient broth divide while cells in pure water lyse; isotonic buffered diluent and prompt plating preserve constant cell numbers.

## Common mistakes

- Reading "1:10" as one part plus ten parts when the protocol meant one part in ten.
- Forgetting the dilution of the plated volume itself (0.1 mL plated is another factor of 10 relative to per-millilitre counts).
- Taking from a tube before mixing it, so the sample is not representative.
- Reusing a tip along a series, which carries stronger solution forward.
- Extrapolating a single high-dilution result back to the sample without checking the neighbouring dilutions.

## Worked example

**Problem.** A culture is thought to contain about 10⁸ CFU/mL. You want plates with 30–300 colonies from 0.1 mL spread plates. Which tubes of a tenfold series should you plate, and how do you back-calculate if 152 colonies grow from the 10⁻⁶ tube?

**Step 1: target concentration.** 30–300 colonies from 0.1 mL means 300–3000 CFU/mL in the plated tube.

**Step 2: dilution needed.** 10⁸/3000 to 10⁸/300 is about 10⁻⁴·⁵ to 10⁻⁵·⁵. Plate 10⁻⁵ and the neighbours 10⁻⁴ and 10⁻⁶, because the estimate of 10⁸ could be off by tenfold.

**Step 3: back-calculation.** 152/(0.1 mL × 10⁻⁶) = 1.52 × 10⁹ CFU/mL, so the culture was denser than thought, and the 10⁻⁶ tube was the right one to rely on.

## Limits of this lesson

Error estimates assume independent, normally distributed transfer errors and perfect mixing. Counting statistics (the Poisson spread of colony counts), the ranges and rounding rules of specific counting methods, and plate-to-plate variation are only touched on; the plate-count protocol follows FDA BAM Chapter 3 for those.
