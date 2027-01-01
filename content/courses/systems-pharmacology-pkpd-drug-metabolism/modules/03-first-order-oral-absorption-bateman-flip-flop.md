# First-Order Oral Absorption, Bateman Equation, Bioavailability & Flip-Flop Kinetics

## Learning aims

Extravascular oral administration introduces an absorption compartment upstream of the systemic circulation, coupling dissolution, membrane permeation, gut-wall metabolism, and hepatic first-pass extraction to systemic elimination. Unlike an instantaneous IV bolus where concentration starts at its peak $C_0$, an oral input begins at $C(0) = 0$, rises as influx outpaces elimination, reaches a peak $(t_{\max}, C_{\max})$ where absorption flux equals elimination flux exactly, and then decays toward zero.

This module derives the one-compartment **Bateman equation** from coupled two-stage mass balance, proves that peak time $t_{\max}$ is strictly dose-invariant in linear kinetics, evaluates the resonant limit $k_a = k_e$, decomposes absolute oral bioavailability $F = f_a F_G F_H$ into sequential physiological barriers, introduces apparent oral clearance $CL/F$, and diagnoses **flip-flop kinetics** ($k_a < k_e$)—showing mathematically why oral concentration-time profiles alone suffer exact $(k_a, k_e)$ swap symmetry unless anchored by an IV bolus reference.

All compounds (`Compound X-14`, `Probe L-08`, `Analogue K-22`), oral inputs, bioavailability fractions, and numerical examples are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it provides zero human clinical oral dosing regimens, zero formulation manufacturing or regulatory bioequivalence filings, zero medical advice, and zero academic credentialing claims.

## Sequential first-pass barriers and the extravascular depot

Between swallowing a nominal synthetic oral dose $D_{\mathrm{PO}}$ and measuring compound in systemic venous plasma, three sequential loss barriers act multiplicatively before the molecule ever reaches the systemic circulation:

1. **Fraction absorbed across the gut lumen ($f_a$):** Incomplete dissolution, low passive membrane permeability, luminal chemical degradation, or efflux back into the lumen limit the fraction entering enterocytes to $f_a \in [0, 1]$.
2. **Gut-wall metabolic survival ($F_G$):** Intestinal enterocytes express high levels of metabolizing enzymes (such as CYP3A-like oxidases and UGT transferases) that convert a fraction $E_G = 1 - F_G$ during transcellular passage into the mesenteric portal vein.
3. **Hepatic first-pass survival ($F_H$):** Because portal venous blood drains directly through the liver prior to reaching the systemic circulation, hepatic extraction removes a fraction $E_H = 1 - F_H$ on the very first pass (analyzed mechanistically in Module 7).

Multiplying these three serial survival probabilities defines **absolute oral bioavailability**:

$$
F = f_a \cdot F_G \cdot F_H.
$$

Because $F$ is a product of probabilities bounded by unity, a single severe bottleneck (such as $F_H = 0.20$ for high-extraction `Probe L-08`) caps overall $F \le 20\%$ even if dissolution and gut-wall survival are $100\%$.

## Derivation: Bateman equation, peak timing, exposure invariance & flip-flop symmetry

### 1. Coupled gut-depot and central-compartment ODEs

Let $A_g(t)$ denote the remaining absorbable mass in the gut depot (initialized at the bioavailable amount $A_g(0) = F D_{\mathrm{PO}}$) draining into the central compartment at first-order absorption rate constant $k_a$ ($\mathrm{h}^{-1}$):

$$
\frac{dA_g}{dt} = -k_a A_g \implies A_g(t) = F D_{\mathrm{PO}}\,e^{-k_a t}.
$$

The systemic compartment receives absorption influx $k_a A_g(t)$ while losing mass at elimination rate $k_e A(t)$:

$$
\frac{dA}{dt} = k_a F D_{\mathrm{PO}}\,e^{-k_a t} - k_e A(t), \qquad A(0) = 0.
$$

Solving this linear first-order inhomogeneous ODE for $k_a \neq k_e$ and dividing by apparent distribution volume $V_d$ yields the classical **Bateman equation**:

$$
C(t) = \frac{F D_{\mathrm{PO}}}{V_d} \frac{k_a}{k_a - k_e}\left(e^{-k_e t} - e^{-k_a t}\right).
$$

In the degenerate resonant case $k_a = k_e = k$, applying L'Hôpital's rule as $k_a \to k_e$ gives:

$$
C(t) = \frac{F D_{\mathrm{PO}}}{V_d}\,k\,t\,e^{-k t},
$$

which peaks smoothly at $t_{\max} = 1 / k$.

### 2. Peak time $t_{\max}$ and peak concentration $C_{\max}$

At peak concentration, net systemic flux vanishes ($dC/dt = 0$), meaning instantaneous absorption rate equals elimination rate:

$$
\frac{dC}{dt} = \frac{F D_{\mathrm{PO}}}{V_d} \frac{k_a}{k_a - k_e}\left(-k_e e^{-k_e t_{\max}} + k_a e^{-k_a t_{\max}}\right) = 0 \implies k_a e^{-k_a t_{\max}} = k_e e^{-k_e t_{\max}}.
$$

Taking logarithms isolates the peak time:

$$
t_{\max} = \frac{\ln(k_a / k_e)}{k_a - k_e}.
$$

Notice that neither $D_{\mathrm{PO}}$, $F$, nor $V_d$ appears in $t_{\max}$: doubling a linear oral dose doubles $C_{\max}$ and $\mathrm{AUC}_{0\to\infty}$ without shifting $t_{\max}$! Furthermore, substituting $e^{-k_a t_{\max}} = (k_e / k_a) e^{-k_e t_{\max}}$ back into the Bateman formula cancels $(k_a - k_e)$ cleanly and yields a remarkably compact peak concentration expression:

$$
C_{\max} = \frac{F D_{\mathrm{PO}}}{V_d} \exp(-k_e t_{\max}).
$$

### 3. Oral exposure, apparent clearance $CL/F$ & bioavailability ratio

Integrating the Bateman equation from $t = 0$ to $\infty$:

$$
\mathrm{AUC}_{0\to\infty,\mathrm{PO}} = \frac{F D_{\mathrm{PO}}}{V_d} \frac{k_a}{k_a - k_e}\left(\frac{1}{k_e} - \frac{1}{k_a}\right) = \frac{F D_{\mathrm{PO}}}{k_e V_d} = \frac{F D_{\mathrm{PO}}}{CL}.
$$

Just as $V_d$ cancelled from IV exposure, $k_a$ cancels identically from linear oral $\mathrm{AUC}_{0\to\infty,\mathrm{PO}}$: speeding up or slowing down formulation release alters $C_{\max}$ and $t_{\max}$ while preserving total exposure whenever $F$ and $CL$ remain fixed. Rearranging defines **apparent oral clearance** $CL/F = D_{\mathrm{PO}} / \mathrm{AUC}_{0\to\infty,\mathrm{PO}}$. Comparing dose-normalized oral and IV exposures in the same linear system measures absolute bioavailability directly:

$$
F = \frac{\mathrm{AUC}_{0\to\infty,\mathrm{PO}} / D_{\mathrm{PO}}}{\mathrm{AUC}_{0\to\infty,\mathrm{IV}} / D_{\mathrm{IV}}}.
$$

### 4. Flip-flop kinetics and exact swap symmetry

In normal immediate-release kinetics ($k_a > k_e$), $e^{-k_a t}$ decays faster than $e^{-k_e t}$, so the late-time semi-log terminal slope equals $-k_e$. In **flip-flop kinetics** ($k_a < k_e$, common in slow-release matrices or poorly soluble compounds), elimination is faster than absorption, so $e^{-k_e t}$ vanishes first and the terminal slope equals $-k_a$ instead!

Why can oral plasma data alone never distinguish $(k_a, k_e)$ from the swapped pair $(k_e, k_a)$? Swapping $k_a \leftrightarrow k_e$ in the Bateman equation multiplies $e^{-k_e t} - e^{-k_a t}$ by $-1$ and multiplies $1 / (k_a - k_e)$ by $-1$, leaving the time-shape factor unchanged while multiplying the front prefactor by $k_e / k_a$:

$$
C_{\mathrm{swap}}(t) = \left[\left(\frac{F}{V_d}\right)\frac{k_e}{k_a}\right] D_{\mathrm{PO}} \frac{k_a}{k_a - k_e}\left(e^{-k_e t} - e^{-k_a t}\right).
$$

Because $F / V_d$ is unknown from oral data alone, rescaling $F / V_d$ by $k_a / k_e$ reproduces the exact same concentration curve at every single instant $t \ge 0$! Only an orthogonal **IV bolus reference** (measuring true $k_e$ directly without absorption) breaks this structural swap ambiguity.

## Fully worked example

Evaluate five synthetic oral Bateman and bioavailability benchmarks across `Compound X-14`, `Probe L-08`, and `Analogue K-22`:

1. **Peak time $t_{\max}$ for `Compound X-14` ($k_a = 1.00\ \mathrm{h}^{-1}$, $k_e = 0.200\ \mathrm{h}^{-1}$) and faster-clearing variant ($k_a = 1.20\ \mathrm{h}^{-1}$, $k_e = 0.300\ \mathrm{h}^{-1}$):**
   At baseline rates:
   $$
   t_{\max} = \frac{\ln(1.00 / 0.200)}{1.00 - 0.200} = \frac{\ln(5.00)}{0.800} = \frac{1.60944}{0.800} = 2.012\ \mathrm{h}.
   $$
   For the shifted variant ($k_a = 1.20$, $k_e = 0.300\ \mathrm{h}^{-1}$):
   $$
   t_{\max} = \frac{\ln(1.20 / 0.300)}{1.20 - 0.300} = \frac{\ln(4.00)}{0.900} = \frac{1.38629}{0.900} = 1.540\ \mathrm{h}.
   $$

2. **Peak concentration $C_{\max}$ for `Compound X-14` ($D_{\mathrm{PO}} = 200.0\ \mathrm{mg}$, $F = 0.750$, $V_d = 30.0\ \mathrm{L}$, $k_e = 0.200\ \mathrm{h}^{-1}$, $t_{\max} = 2.0118\ \mathrm{h}$):**
   The bioavailable concentration scale is $F D_{\mathrm{PO}} / V_d = (0.750)(200.0) / 30.0 = 5.00\ \mathrm{mg/L}$, so:
   $$
   C_{\max} = (5.00\ \mathrm{mg/L})\exp(-0.200 \times 2.0118) = (5.00)(0.66874) = 3.344\ \mathrm{mg/L}.
   $$

3. **Absolute bioavailability $F$ of `Probe L-08` from IV vs. oral AUCs ($\mathrm{AUC}_{\mathrm{IV}} = 50.0\ \mathrm{mg\cdot h/L}$ at $100.0\ \mathrm{mg}$ IV; $\mathrm{AUC}_{\mathrm{PO}} = 60.0\ \mathrm{mg\cdot h/L}$ at $200.0\ \mathrm{mg}$ PO):**
   $$
   F = \frac{60.0 / 200.0}{50.0 / 100.0} = \frac{0.300}{0.500} = 0.600 = 60.00\%.
   $$

4. **Multiplicative first-pass bioavailability of `Analogue K-22` ($f_a = 0.850$, $F_G = 0.800$, $F_H = 0.700$):**
   $$
   F = (0.850)(0.800)(0.700) = 0.4760 = 47.60\%.
   $$

5. **Flip-flop resolution for sustained-release `Probe L-08`:**
   An oral curve shows slow terminal slope $0.100\ \mathrm{h}^{-1}$ and fast absorption-like phase $0.600\ \mathrm{h}^{-1}$, while a separate IV bolus confirms true elimination $k_e = 0.600\ \mathrm{h}^{-1}$. Because true $k_e$ matches the faster exponent, the terminal slope belongs strictly to slow absorption: $k_a = 0.100\ \mathrm{h}^{-1}$.

## Regimes and model breakdown

Real extravascular absorption frequently departs from single-exponent first-order Bateman kinetics:

- **Absorption lag time ($t_{\mathrm{lag}}$) and gastric emptying variability:** Delayed tablet disintegration or erratic gastric emptying shifts arrival into the small intestine by $t_{\mathrm{lag}}$ or produces double peaks (requiring transit-compartment chains rather than one $k_a$).
- **Solubility-limited and zero-order dissolution:** When luminal dose exceeds aqueous solubility, gut concentration saturates and absorption proceeds at a nearly constant zero-order rate until solid dissolves, producing dose-dependent decreases in $f_a$ and sub-proportional $\mathrm{AUC}$.
- **Saturable gut-wall metabolism or P-gp efflux:** High local enterocyte concentrations can saturate intestinal CYP3A or P-glycoprotein efflux, causing bioavailability $F$ to **increase** supra-proportionally with oral dose.
- **Enterohepatic recirculation (EHR):** Biliary secretion of parent compound or hydrolyzable glucuronide conjugates followed by intestinal reabsorption generates secondary concentration humps hours after $t_{\max}$ and stretches apparent terminal half-life.

All compounds, oral AUCs, and rate constants in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, medical advice, regulatory, or credentialing claims.
