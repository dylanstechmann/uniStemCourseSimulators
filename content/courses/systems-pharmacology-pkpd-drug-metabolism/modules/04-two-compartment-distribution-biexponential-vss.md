# Two-Compartment Distribution: Bi-Exponential Decay, V_ss & Q_12

## Learning aims

Semi-logarithmic IV bolus concentration-time plots for most lipophilic small molecules do not form single straight lines. Instead, they exhibit a steep early decline followed by a shallower terminal straight segment—a **concave-upward** curve reflecting finite intercompartmental mass transfer between a rapidly perfused central space (plasma plus well-perfused organs such as heart, lung, kidney, and liver) and a slower peripheral tissue space (skeletal muscle, skin, and adipose). Fitting a one-compartment model to such multi-exponential data systematically distorts initial peaks, clearance, and terminal washout horizons.

This module derives the linear two-compartment mammillary system from coupled mass-balance ODEs, solves the $2 \times 2$ Jacobian characteristic equation for the hybrid macro-rate constants $\alpha$ and $\beta$, derives closed-form bi-exponential coefficients $A$ and $B$ alongside total exposure $\mathrm{AUC}_{0\to\infty} = A/\alpha + B/\beta$, computes steady-state volume $V_{ss} = V_1 + V_2 = V_1 + Q_{12}/k_{21}$, and proves the universal volume hierarchy $V_1 < V_{ss} < V_\beta$ driven by peripheral back-flux during terminal decay.

All compounds (`Compound X-14`, `Probe L-08`), volumes, intercompartmental clearances, and bi-exponential curves are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it provides zero human clinical dosing regimens, zero clinical anesthesia or critical-care infusion calculators, zero medical advice, zero regulatory approval guidance, and zero academic credentialing claims.

## Mammillary topology and bidirectional mass flux

A standard **two-compartment mammillary model** connects a central sampling compartment (volume $V_1$, concentration $C_1$, amount $A_1 = V_1 C_1$) reversibly to a single peripheral compartment (volume $V_2$, concentration $C_2$, amount $A_2 = V_2 C_2$) via symmetric **intercompartmental clearance** $Q_{12}$ (in $\mathrm{L/h}$), while systemic elimination $CL$ occurs exclusively from the central compartment.

Expressing intercompartmental flux in terms of clearance $Q_{12}$ rather than arbitrary micro-rates makes the physical equilibrium condition immediately transparent:

$$
\text{Net flux } 1 \to 2 = Q_{12}(C_1 - C_2) = k_{12} A_1 - k_{21} A_2,
$$

where the three micro-rate constants (units $\mathrm{h}^{-1}$) are:

$$
k_{10} = \frac{CL}{V_1}, \qquad k_{12} = \frac{Q_{12}}{V_1}, \qquad k_{21} = \frac{Q_{12}}{V_2}.
$$

At true steady state under a constant-rate infusion into compartment 1, net peripheral flux vanishes ($dA_2/dt = 0$), forcing $C_2 = C_1 = C_{ss}$. Total body amount then equals $A_{1,ss} + A_{2,ss} = (V_1 + V_2) C_{ss}$, defining the **steady-state volume of distribution**:

$$
V_{ss} = V_1 + V_2 = V_1\left(1 + \frac{k_{12}}{k_{21}}\right) = V_1 + \frac{Q_{12}}{k_{21}}.
$$

Notice that $V_{ss}$ depends purely on thermodynamic distribution volumes ($V_1$ and $V_2$) and is completely independent of systemic clearance $CL$!

## Derivation: eigenvalues, bi-exponential response & the $V_1 < V_{ss} < V_\beta$ inequality

### 1. Coupled linear ODEs and characteristic eigenvalues

Mass conservation across the central and peripheral compartments after an IV bolus $D$ into compartment 1 ($A_1(0) = D$, $A_2(0) = 0$) gives:

$$
\frac{dA_1}{dt} = -(k_{10} + k_{12}) A_1 + k_{21} A_2, \qquad \frac{dA_2}{dt} = k_{12} A_1 - k_{21} A_2.
$$

Writing the $2 \times 2$ system matrix $M$ yields eigenvalues $-\alpha$ and $-\beta$ ($\alpha > \beta > 0$) satisfying the trace and determinant invariants:

$$
\alpha + \beta = k_{10} + k_{12} + k_{21}, \qquad \alpha \beta = k_{10} k_{21}.
$$

Hence $\alpha$ and $\beta$ are the two real positive roots of the characteristic quadratic:

$$
\lambda^2 - (k_{10} + k_{12} + k_{21})\lambda + k_{10} k_{21} = 0,
$$

with explicit roots:

$$
\alpha, \beta = \frac{(k_{10} + k_{12} + k_{21}) \pm \sqrt{(k_{10} + k_{12} + k_{21})^2 - 4 k_{10} k_{21}}}{2}.
$$

Crucially, neither $\alpha$ nor $\beta$ equals a single micro-rate constant: every physiological perturbation to $CL$, $Q_{12}$, $V_1$, or $V_2$ shifts both hybrid eigenvalues simultaneously. Furthermore, evaluating the quadratic at $\lambda = k_{21}$ gives $-k_{12} k_{21} < 0$, proving the strict interlacing order $\beta < k_{21} < \alpha$ and similarly $\beta < k_{10} < \alpha$.

### 2. Closed-form bi-exponential concentration and total exposure

Solving the initial-value problem via Laplace transforms yields the central plasma concentration $C_1(t) = A_1(t) / V_1$:

$$
C_1(t) = A e^{-\alpha t} + B e^{-\beta t},
$$

where the macro-intercepts (with $C_0 = D / V_1 = A + B$) are:

$$
A = \frac{D}{V_1}\frac{\alpha - k_{21}}{\alpha - \beta}, \qquad B = \frac{D}{V_1}\frac{k_{21} - \beta}{\alpha - \beta}.
$$

Integrating $C_1(t)$ analytically from $t = 0$ to $\infty$ recovers total systemic exposure:

$$
\mathrm{AUC}_{0\to\infty} = \frac{A}{\alpha} + \frac{B}{\beta} = \frac{D}{V_1} \frac{\beta(\alpha - k_{21}) + \alpha(k_{21} - \beta)}{\alpha \beta (\alpha - \beta)} = \frac{D}{V_1}\frac{k_{21}}{\alpha\beta} = \frac{D}{V_1 k_{10}} = \frac{D}{CL}.
$$

Thus, mass conservation guarantees $\mathrm{AUC}_{0\to\infty} = D / CL$ in multi-compartment linear systems just as cleanly as in one-compartment systems!

### 3. Why $V_1 < V_{ss} < V_\beta$ always holds strictly

During the early $\alpha$-phase ($t \ll 1/\alpha$), central concentration exceeds peripheral concentration ($C_1 > C_2$), driving rapid net transfer into tissue. Eventually $C_1$ falls below $C_2$, reversing net flux so peripheral tissue feeds compound back into the central compartment throughout the terminal $\beta$-phase. Because $A_2(t) / A_1(t) \to k_{12} / (k_{21} - \beta)$ as $t \to \infty$ and $k_{21} - \beta < k_{21}$, the terminal peripheral-to-central mass ratio strictly exceeds the true steady-state ratio $k_{12} / k_{21}$!

Consequently, the **terminal-phase volume of distribution** $V_\beta$ (also called $V_{\mathrm{area}}$):

$$
V_\beta \equiv \frac{CL}{\beta} = \frac{k_{10} V_1}{\beta} = V_1\left(1 + \frac{k_{12}}{k_{21} - \beta}\right)
$$

always satisfies the strict inequality:

$$
V_1 < V_{ss} = V_1\left(1 + \frac{k_{12}}{k_{21}}\right) < V_\beta = V_1\left(1 + \frac{k_{12}}{k_{21} - \beta}\right).
$$

Unlike $V_{ss}$, $V_\beta$ depends on systemic clearance $CL$ because higher clearance pulls $C_1$ farther below $C_2$ during post-bolus washout, widening the gap between $V_\beta$ and $V_{ss}$.

## Fully worked example

Analyze the exact two-compartment parameterization of synthetic `Compound X-14` ($D = 200.0\ \mathrm{mg}$, $V_1 = 20.0\ \mathrm{L}$, $CL = 8.00\ \mathrm{L/h}$, $Q_{12} = 9.00\ \mathrm{L/h}$, $k_{21} = 0.250\ \mathrm{h}^{-1}$) and `Probe L-08`:

1. **Steady-state volume $V_{ss}$ for `Compound X-14` ($k_{21} = 0.250\ \mathrm{h}^{-1}$ vs. halved $k_{21} = 0.125\ \mathrm{h}^{-1}$):**
   At baseline $k_{21} = 0.250\ \mathrm{h}^{-1}$, peripheral volume is $V_2 = Q_{12} / k_{21} = 9.00 / 0.250 = 36.0\ \mathrm{L}$, so:
   $$
   V_{ss} = 20.0 + 36.0 = 56.00\ \mathrm{L}.
   $$
   If stronger peripheral retention halves $k_{21}$ to $0.125\ \mathrm{h}^{-1}$ at fixed $Q_{12} = 9.00\ \mathrm{L/h}$, peripheral volume doubles to $V_2 = 9.00 / 0.125 = 72.0\ \mathrm{L}$ and:
   $$
   V_{ss} = 20.0 + 72.0 = 92.00\ \mathrm{L}.
   $$

2. **Micro-rates and exact hybrid eigenvalues $\alpha$ and $\beta$:**
   Computing micro-rates gives $k_{10} = 8.00 / 20.0 = 0.400\ \mathrm{h}^{-1}$, $k_{12} = 9.00 / 20.0 = 0.450\ \mathrm{h}^{-1}$, and $k_{21} = 0.250\ \mathrm{h}^{-1}$. Their invariants are:
   $$
   \alpha + \beta = 0.400 + 0.450 + 0.250 = 1.100\ \mathrm{h}^{-1}, \qquad \alpha \beta = (0.400)(0.250) = 0.100\ \mathrm{h}^{-2}.
   $$
   Factoring $\lambda^2 - 1.100 \lambda + 0.100 = (\lambda - 1.000)(\lambda - 0.100) = 0$ yields exact eigenvalues $\alpha = 1.000\ \mathrm{h}^{-1}$ ($t_{1/2,\alpha} = 0.693\ \mathrm{h}$) and $\beta = 0.100\ \mathrm{h}^{-1}$ ($t_{1/2,\beta} = 6.931\ \mathrm{h}$).

3. **Bi-exponential intercepts and integrated exposure after $D = 200.0\ \mathrm{mg}$ IV bolus:**
   With $C_0 = 200.0 / 20.0 = 10.00\ \mathrm{mg/L}$:
   $$
   A = 10.00 \times \frac{1.000 - 0.250}{1.000 - 0.100} = \frac{7.50}{0.900} = 8.333\ \mathrm{mg/L}, \qquad B = 10.00 \times \frac{0.250 - 0.100}{0.900} = \frac{1.50}{0.900} = 1.667\ \mathrm{mg/L}.
   $$
   Integrating the bi-exponential curve gives:
   $$
   \mathrm{AUC}_{0\to\infty} = \frac{8.333}{1.000} + \frac{1.667}{0.100} = 8.333 + 16.667 = 25.00\ \mathrm{mg\cdot h/L},
   $$
   matching $D / CL = 200.0 / 8.00 = 25.00\ \mathrm{mg\cdot h/L}$ identically.

4. **Terminal-phase volume $V_\beta$ and strict hierarchy verification:**
   $$
   V_\beta = \frac{CL}{\beta} = \frac{8.00\ \mathrm{L/h}}{0.100\ \mathrm{h}^{-1}} = 80.00\ \mathrm{L},
   $$
   verifying $V_1 (20.0\ \mathrm{L}) < V_{ss} (56.0\ \mathrm{L}) < V_\beta (80.0\ \mathrm{L})$ cleanly.

5. **Recovering $V_1$ for `Probe L-08` ($D = 180.0\ \mathrm{mg}$, $A = 7.20\ \mathrm{mg/L}$, $B = 1.80\ \mathrm{mg/L}$):**
   Initial central concentration is $C_0 = A + B = 7.20 + 1.80 = 9.00\ \mathrm{mg/L}$, giving:
   $$
   V_1 = \frac{180.0\ \mathrm{mg}}{9.00\ \mathrm{mg/L}} = 20.00\ \mathrm{L}.
   $$

## Regimes and model breakdown

Two-compartment mammillary models capture biphasic plasma profiles well, yet four important pitfalls arise in quantitative work:

- **Sparse early sampling collapses $\alpha$:** If the first plasma sample is collected only after distribution has nearly finished ($t \gg 1/\alpha$), the $\alpha$-phase becomes practically invisible, biasing estimated $V_1$ upward toward $V_\beta$ and underestimating early peak exposure.
- **Deep third compartments ($\gamma$-phase):** Highly lipophilic compounds sequestered in bone or adipose can display a very slow third exponential $\gamma$-phase below initial assay detection limits, causing steady-state accumulation during prolonged infusions to exceed two-compartment predictions.
- **Context-sensitive half-time:** Unlike a one-compartment model whose post-infusion decline always has half-life $t_{1/2}$, a two-compartment system's $50\%$ post-infusion drop time increases with prior infusion duration because longer infusions load the peripheral compartment more deeply, slowing subsequent central clearance.
- **Peripheral elimination identifiability:** Assigning elimination exclusively to compartment 1 is a standard convention; if elimination occurs simultaneously in compartment 2, central plasma measurements alone cannot distinguish peripheral from central clearance without orthogonal metabolite or tissue sampling.

All compounds, eigenvalues, and volumes in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, medical advice, regulatory, or credentialing claims.
