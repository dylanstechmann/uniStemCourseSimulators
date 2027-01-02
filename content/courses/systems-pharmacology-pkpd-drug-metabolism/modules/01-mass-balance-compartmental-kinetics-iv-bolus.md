# Mass-Balance Compartmental Kinetics & One-Compartment IV Bolus

## Learning aims

Quantitative pharmacokinetics begins with conservation of mass applied to a well-mixed physiological control volume. Whenever a synthetic xenobiotic enters the systemic circulation, two independent physical processes immediately govern its plasma concentration trajectory: how extensively the molecule partitions between circulating plasma water and extravascular tissues (captured by the apparent volume of distribution $V_d$) and how efficiently eliminating organs—principally liver metabolism and renal excretion—strip the molecule from perfusing blood (captured by systemic clearance $CL$). Confusing these two independent parameters with their derived ratio, the first-order elimination rate constant $k_e = CL / V_d$, is one of the most pervasive conceptual errors in pharmacokinetic modeling.

This opening module develops linear one-compartment intravenous (IV) bolus kinetics from exact differential mass balance. You will derive the mono-exponential washout law $C(t) = C_0 e^{-k_e t}$, express elimination half-life $t_{1/2} = (\ln 2) V_d / CL$ as a hybrid parameter, integrate total systemic exposure $\mathrm{AUC}_{0\to\infty} = \mathrm{Dose} / CL$ to prove why total exposure is invariant to distribution volume, quantify fractional elimination across integer and fractional half-lives, and interpret apparent distribution volumes that exceed total anatomical body water.

Every compound identifier (`Compound X-14`, `Probe L-08`, `Analogue K-22`), clearance value, volume, and numerical benchmark in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This course package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero human clinical dosing schedules, zero medical or prescribing advice, zero therapeutic drug monitoring targets, zero regulatory approval pathways, and zero academic credentialing claims.

## Conservation of mass and physiological meaning of clearance and volume

Treat the entire circulatory and rapidly equilibrating tissue space as a single homogeneous control volume holding total drug amount $A(t)$ (in $\mathrm{mg}$) at uniform measurable plasma concentration $C(t)$ (in $\mathrm{mg/L}$). The proportionality linking total body mass to observable plasma concentration defines the **apparent volume of distribution**:

$$
V_d \equiv \frac{A(t)}{C(t)}.
$$

Crucially, $V_d$ is an apparent mathematical proportionality constant rather than a literal anatomical fluid compartment. A highly water-soluble macromolecule confined strictly inside intravascular plasma displays an apparent volume close to plasma volume ($V_d \approx 3\ \mathrm{L}$ in a nominal $70\ \mathrm{kg}$ teaching model). By contrast, a lipophilic weak base such as synthetic `Analogue K-22` that binds strongly to acidic phospholipids and extravascular tissue proteins leaves very little mass in plasma relative to total body amount $A(t)$. Its apparent volume can reach $V_d = 420\ \mathrm{L}$ or higher—six times total body mass—without violating physical geometry.

Elimination is quantified not by the fraction of mass lost per hour, but by **systemic clearance** $CL$ (in $\mathrm{L/h}$), defined as the hypothetical volume of plasma completely cleared of compound per unit time. Multiplying clearance by instantaneous plasma concentration gives the instantaneous mass elimination rate:

$$
\text{Rate of elimination} = CL \cdot C(t).
$$

Because $CL$ depends on organ blood flow, unbound fraction, and enzymatic or transporter activity, while $V_d$ depends on plasma versus tissue binding affinities, $CL$ and $V_d$ are **physiologically independent primary parameters**. Altering tissue partitioning changes $V_d$ directly without altering organ clearance $CL$; conversely, inhibiting hepatic enzymes reduces $CL$ directly without necessarily shifting $V_d$.

## Derivation: one-compartment IV bolus kinetics, half-life & exposure invariance

### 1. Differential mass balance and mono-exponential washout

Immediately following an idealized instantaneous IV bolus input of mass $D$ (in $\mathrm{mg}$) at $t = 0$ with zero subsequent input, mass conservation states that the rate of change of amount in the compartment equals the negative elimination rate:

$$
\frac{dA}{dt} = -CL \cdot C(t).
$$

Substituting $A(t) = V_d C(t)$ under constant $V_d$ yields the linear first-order ordinary differential equation for plasma concentration:

$$
V_d \frac{dC}{dt} = -CL \cdot C(t) \implies \frac{dC}{dt} = -\left(\frac{CL}{V_d}\right) C(t) = -k_e C(t),
$$

where the **first-order elimination rate constant** is the hybrid ratio $k_e \equiv CL / V_d$ (units $\mathrm{h}^{-1}$). Integrating from the initial condition $C(0) = C_0 = D / V_d$ yields the mono-exponential decay trajectory:

$$
C(t) = C_0 \exp(-k_e t) = \frac{D}{V_d} \exp\!\left(-\frac{CL}{V_d} t\right).
$$

Taking the natural logarithm transforms the decay into a straight line on a semi-logarithmic plot:

$$
\ln C(t) = \ln C_0 - k_e t.
$$

Thus, a constant fractional decline per unit time—the defining property of first-order elimination—produces linear semi-log decline of slope $-k_e$ and vertical intercept $\ln(D / V_d)$.

### 2. Hybrid nature of elimination half-life

The **elimination half-life** $t_{1/2}$ is the time interval required for plasma concentration (and total body amount) to fall by exactly $50\%$:

$$
\frac{C(t + t_{1/2})}{C(t)} = \frac{1}{2} = \exp(-k_e t_{1/2}) \implies t_{1/2} = \frac{\ln 2}{k_e} = \frac{(\ln 2)\,V_d}{CL}.
$$

This equation exposes why $t_{1/2}$ is strictly a **hybrid secondary parameter**: halving $V_d$ at constant $CL$ cuts $t_{1/2}$ in half, just as doubling $CL$ at constant $V_d$ does. Over any elapsed time $t = n\,t_{1/2}$, the remaining fraction is $2^{-n}$ and the cumulative percentage eliminated is:

$$
\%\text{ Eliminated}(t) = 100 \left(1 - 2^{-t / t_{1/2}}\right) = 100 \left(1 - e^{-k_e t}\right).
$$

After $1$, $2$, $3$, $4$, and $5$ half-lives, cumulative elimination reaches $50.0\%$, $75.0\%$, $87.5\%$, $93.75\%$, and $96.875\%$ respectively.

### 3. Total exposure integration and volume invariance

Integrating the mass-balance ODE from $t = 0$ to $t = \infty$ connects total administered mass directly to total integrated concentration exposure, the **area under the curve** $\mathrm{AUC}_{0\to\infty}$:

$$
\int_0^\infty -\frac{dA}{dt}\,dt = A(0) - A(\infty) = D = CL \int_0^\infty C(t)\,dt = CL \cdot \mathrm{AUC}_{0\to\infty}.
$$

Rearranging produces the fundamental linear pharmacokinetic conservation law:

$$
\mathrm{AUC}_{0\to\infty} = \frac{D}{CL} = \frac{C_0}{k_e}.
$$

Notice a profound structural invariance: apparent distribution volume $V_d$ cancels completely from $\mathrm{AUC}_{0\to\infty}$. Doubling $V_d$ at constant $CL$ halves the initial peak $C_0 = D / V_d$ while doubling the half-life $t_{1/2}$, stretching the curve twice as wide at half the height so the total enclosed area $D / CL$ remains strictly identical!

## Fully worked example

Evaluate six canonical synthetic one-compartment benchmarks for `Compound X-14` and `Probe L-08`:

1. **Elimination rate constant and half-life for `Compound X-14` ($CL = 6.00\ \mathrm{L/h}$, $V_d = 48.0\ \mathrm{L}$ vs. halved $V_d = 24.0\ \mathrm{L}$):**
   At baseline volume $V_d = 48.0\ \mathrm{L}$:
   $$
   k_e = \frac{6.00\ \mathrm{L/h}}{48.0\ \mathrm{L}} = 0.125\ \mathrm{h}^{-1}, \qquad t_{1/2} = \frac{\ln 2}{0.125\ \mathrm{h}^{-1}} = \frac{0.693147}{0.125} = 5.545\ \mathrm{h}.
   $$
   Halving distribution volume to $V_d = 24.0\ \mathrm{L}$ at unchanged clearance doubles $k_e$ to $0.250\ \mathrm{h}^{-1}$ and halves half-life to:
   $$
   t_{1/2} = \frac{0.693147}{0.250\ \mathrm{h}^{-1}} = 2.773\ \mathrm{h}.
   $$

2. **Plasma concentration at $t = 8.00\ \mathrm{h}$ and $t = 16.0\ \mathrm{h}$ after a $D = 240.0\ \mathrm{mg}$ synthetic IV bolus ($V_d = 48.0\ \mathrm{L}$, $k_e = 0.125\ \mathrm{h}^{-1}$):**
   The instantaneous extrapolated initial concentration is $C_0 = 240.0 / 48.0 = 5.00\ \mathrm{mg/L}$. Evaluating at one time constant ($k_e t = 1.00$ at $t = 8.00\ \mathrm{h}$) and two time constants ($k_e t = 2.00$ at $t = 16.0\ \mathrm{h}$):
   $$
   C(8.00\ \mathrm{h}) = 5.00 \exp(-1.00) = 1.839\ \mathrm{mg/L},
   $$
   $$
   C(16.0\ \mathrm{h}) = 5.00 \exp(-2.00) = 0.6767\ \mathrm{mg/L}.
   $$

3. **Total systemic exposure $\mathrm{AUC}_{0\to\infty}$ for `Compound X-14` ($D = 240.0\ \mathrm{mg}$, $CL = 6.00\ \mathrm{L/h}$):**
   $$
   \mathrm{AUC}_{0\to\infty} = \frac{240.0\ \mathrm{mg}}{6.00\ \mathrm{L/h}} = 40.00\ \mathrm{mg\cdot h/L}.
   $$
   Checking via $C_0 / k_e = 5.00 / 0.125 = 40.00\ \mathrm{mg\cdot h/L}$ confirms exact mass conservation.

4. **Fractional washout of `Probe L-08` ($t_{1/2} = 4.00\ \mathrm{h}$) at $t = 12.0\ \mathrm{h}$:**
   Exactly $n = 12.0 / 4.00 = 3$ half-lives elapse, leaving $100 \times 2^{-3} = 12.50\%$ intact and eliminating:
   $$
   \%\text{ Eliminated} = 100 \left(1 - 2^{-3}\right) = 87.50\%.
   $$

5. **Calibration washout graph for `Compound X-14` ($C(t) = 32.0 \times 2^{-t/4.0}\ \mathrm{mg/L}$):**
   Triplicate synthetic measurements at $t = 0.0\ \mathrm{h}$ ($31.4, 32.0, 32.6\ \mathrm{mg/L}$), $t = 4.0\ \mathrm{h}$ ($15.7, 16.0, 16.3\ \mathrm{mg/L}$), and $t = 8.0\ \mathrm{h}$ ($7.8, 8.0, 8.2\ \mathrm{mg/L}$) yield exact replicate means of $32.0$, $16.0$, and $8.0\ \mathrm{mg/L}$, halving cleanly every $4.0\ \mathrm{h}$.

6. **Recovering primary parameters from extrapolated $C_0$ and slope for `Probe L-08` ($D = 150.0\ \mathrm{mg}$, $C_0 = 3.00\ \mathrm{mg/L}$, $k_e = 0.200\ \mathrm{h}^{-1}$):**
   First compute $V_d = D / C_0 = 150.0 / 3.00 = 50.0\ \mathrm{L}$, then recover systemic clearance:
   $$
   CL = k_e V_d = (0.200\ \mathrm{h}^{-1})(50.0\ \mathrm{L}) = 10.00\ \mathrm{L/h}.
   $$

## Regimes and model breakdown

A one-compartment linear IV bolus model is an extraordinarily useful baseline teaching abstraction, yet four physical breakdown regimes routinely violate its assumptions in systems pharmacology:

- **Finite multi-organ distribution lag (two- and multi-compartment dynamics):** Real IV inputs do not mix instantaneously throughout skeletal muscle, adipose tissue, and central organs. When peripheral equilibration is slower than cardiac transit, semi-log plots curve concave upward (Module 4), and back-extrapolating the terminal slope grossly overestimates central volume $V_1$ while underestimating initial peak exposure.
- **Saturable enzymatic or transporter elimination:** Whenever plasma concentrations approach or exceed metabolic $K_m$ (Module 6), clearance falls with concentration ($CL(C) = V_{\max}/(K_m + C)$), semi-log profiles bend concave downward, and $\mathrm{AUC}_{0\to\infty}$ grows faster than linearly with dose.
- **Time-varying physiological clearance:** Circadian enzyme oscillation, auto-induction, or mechanism-based enzyme inactivation (Module 11) render $CL(t)$ time-dependent, breaking time-invariance and stationary half-life rules.
- **Sampling below lower limit of quantitation (LLOQ):** Truncating terminal sampling prematurely hides slow deep-tissue washout phases and biases fitted $k_e$ upward.

All compounds, clearance values, volumes, and curves in this module are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, medical advice, regulatory, or credentialing claims.
