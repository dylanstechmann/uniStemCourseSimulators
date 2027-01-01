# Direct-Effect Pharmacodynamics: Receptor Occupancy, Hill E_max & Schild Analysis

## Learning aims

Pharmacokinetics describes what the biological system does to a compound—delivering a time-varying unbound concentration $C_u(t)$ at the biophase. **Pharmacodynamics (PD)** completes the causal loop by quantifying what unbound concentration does to molecular targets and downstream cellular readouts. When receptor binding and signal transduction equilibrate much faster than plasma pharmacokinetic washout, instantaneous effect $E(t)$ maps algebraically onto simultaneous unbound concentration $C(t)$ with zero phase lag—the **direct-effect pharmacodynamic regime**.

This module connects Langmuir law-of-mass-action receptor occupancy to the **Black–Leff operational transduction model** (explaining how receptor reserve separates functional potency $\mathrm{EC}_{50} = K_d / (1 + \tau_{\mathrm{op}})$ from binding affinity $K_d$), derives the four-parameter **sigmoidal Hill $E_{\max}$ model** and its exact concentration-span law $\mathrm{EC}_{90} / \mathrm{EC}_{10} = 81^{1/\gamma}$, derives **Gaddum–Schild competitive antagonism** ($\mathrm{DR} = 1 + [B]/K_B$, $\mathrm{p}A_2$), contrasts parallel surmountable rightward shifts against non-competitive $E_{\max}$ depression, and diagnoses mechanistic causes of non-unit Schild slopes.

All compounds (`Agonist A-11`, `Antagonist B-07`), potencies, Hill slopes, and response units are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero clinical efficacy or patient response claims, zero clinical dosing targets, zero medical advice, and zero academic credentialing claims.

## Receptor occupancy versus operational signal amplification

Under simple reversible 1:1 mass-action binding between free agonist $C$ and receptor population $R$ with equilibrium dissociation constant $K_d$, fractional **receptor occupancy** $\theta(C)$ follows the Langmuir hyperbola:

$$
\theta(C) = \frac{[C\!R]}{[R]_{\mathrm{tot}}} = \frac{C}{K_d + C}.
$$

Early receptor theory assumed tissue response was directly proportional to occupancy ($\mathrm{EC}_{50} = K_d$). Yet classic pharmacological experiments routinely observe full agonists producing $50\%$ of maximal tissue response while occupying fewer than $10\%$ of receptors—the phenomenon of **receptor reserve ("spare receptors")**.

The **Black–Leff operational model** resolves this cleanly by coupling occupancy $\theta(C)$ to a hyperbolic saturable downstream signaling cascade characterized by the dimensionless **transducer ratio** $\tau_{\mathrm{op}} \equiv [R]_{\mathrm{tot}} / K_E$ (ratio of total receptor density to the agonist-receptor complex concentration needed for half-maximal downstream activation):

$$
E(C) = \frac{E_m\,\tau_{\mathrm{op}}\,C}{K_d + (1 + \tau_{\mathrm{op}})\,C} = \frac{\left(\frac{\tau_{\mathrm{op}}}{1 + \tau_{\mathrm{op}}} E_m\right) C}{\left(\frac{K_d}{1 + \tau_{\mathrm{op}}}\right) + C}.
$$

Reading off the effective maximal response and apparent potency reveals immediately:

$$
E_{\max,\mathrm{app}} = \frac{\tau_{\mathrm{op}}}{1 + \tau_{\mathrm{op}}} E_m, \qquad \mathrm{EC}_{50} = \frac{K_d}{1 + \tau_{\mathrm{op}}}.
$$

When $\tau_{\mathrm{op}} \gg 1$ (strong full agonist with high receptor reserve), $E_{\max,\mathrm{app}} \to E_m$ while $\mathrm{EC}_{50}$ shifts left far below $K_d$! Conversely, when $\tau_{\mathrm{op}} \lesssim 1$ (partial agonist), maximal response stays strictly below tissue maximum $E_m$ even at $100\%$ occupancy, and $\mathrm{EC}_{50}$ approaches $K_d$.

## Derivation: sigmoidal Hill $E_{\max}$, concentration span & Gaddum–Schild regression

### 1. Sigmoidal Hill $E_{\max}$ model and $\mathrm{EC}_{90}/\mathrm{EC}_{10}$ span

To accommodate steep switch-like or shallow graded concentration-response curves empirically across both binding cooperativity and multi-step kinase cascades, introduce baseline $E_0$, maximal response increment $E_{\max}$, potency $\mathrm{EC}_{50}$, and dimensionless **Hill coefficient** $\gamma > 0$:

$$
E(C) = E_0 + \frac{E_{\max}\,C^\gamma}{\mathrm{EC}_{50}^\gamma + C^\gamma}.
$$

How wide a concentration range separates $10\%$ effect ($f = 0.10$) from $90\%$ effect ($f = 0.90$)? Solving $f = (C/\mathrm{EC}_{50})^\gamma / [1 + (C/\mathrm{EC}_{50})^\gamma]$ gives $(C/\mathrm{EC}_{50})^\gamma = f / (1 - f)$. Evaluating at $f = 0.90$ (ratio $9$) and $f = 0.10$ (ratio $1/9$) and dividing yields the exact **Hill span law**:

$$
\left(\frac{\mathrm{EC}_{90}}{\mathrm{EC}_{10}}\right)^\gamma = \frac{9}{1/9} = 81 \implies \frac{\mathrm{EC}_{90}}{\mathrm{EC}_{10}} = 81^{1/\gamma}.
$$

For a standard hyperbolic curve ($\gamma = 1$), spanning $10\%$ to $90\%$ response requires an $81\text{-fold}$ concentration range. Raising $\gamma$ to $2$ compresses the window to $9\text{-fold}$, and $\gamma = 4$ collapses it into an ultra-sharp $3\text{-fold}$ biological switch! Importantly, $\gamma > 1$ is an empirical steepness metric—it reflects cooperative binding, multi-site phosphorylation, or zero-order ultrasensitivity rather than proving strict simultaneous binding of exactly $\gamma$ ligands.

### 2. Gaddum competitive antagonism and Schild regression

Suppose a surmountable reversible **competitive antagonist** $B$ (dissociation constant $K_B$) competes with agonist $C$ for the exact same orthosteric binding pocket without triggering activation. Conservation of receptor states $[R]_{\mathrm{tot}} = [R] + [CR] + [BR]$ yields the **Gaddum equation** for agonist occupancy:

$$
\theta_C = \frac{C}{C + K_d\left(1 + \frac{[B]}{K_B}\right)}.
$$

Substituting into the direct $E_{\max}$ model ($\gamma = 1$, $E_0 = 0$) gives the rational competitive-antagonism pharmacodynamic response:

$$
E(C, B) = \frac{E_{\max}\,C}{C + \mathrm{EC}_{50}\left(1 + \frac{[B]}{K_B}\right)}.
$$

Observe that $E_{\max}$ is completely preserved—sufficiently high agonist concentration always overcomes competitive blockade—while apparent potency shifts rightward in parallel by the **Schild dose ratio** $\mathrm{DR}$:

$$
\mathrm{DR} \equiv \frac{\mathrm{EC}_{50}'}{\mathrm{EC}_{50}} = 1 + \frac{[B]}{K_B} \implies \log_{10}(\mathrm{DR} - 1) = \log_{10}([B]) - \log_{10}(K_B).
$$

Plotting $\log_{10}(\mathrm{DR} - 1)$ versus $\log_{10}([B])$ (a **Schild plot**) for a simple 1:1 reversible competitive antagonist produces a straight line of **exact slope $1.00$** whose horizontal intercept ($\mathrm{DR} = 2$, doubling agonist concentration) defines $\mathrm{p}A_2 \equiv -\log_{10}([B]_{\mathrm{DR}=2}) = -\log_{10}(K_B)$, allowing direct determination of $K_B = 10^{-\mathrm{p}A_2}$ independent of agonist affinity or receptor reserve!

## Fully worked example

Evaluate six synthetic direct-effect pharmacodynamic and Schild antagonism benchmarks for `Agonist A-11` and `Antagonist B-07`:

1. **Sigmoidal Hill response of `Agonist A-11` ($E_0 = 10.0\ \mathrm{units}$, $E_{\max} = 80.0\ \mathrm{units}$, $\mathrm{EC}_{50} = 20.0\ \mathrm{nM}$, $\gamma = 2.00$) at $C = 40.0\ \mathrm{nM}$ vs. $C = 10.0\ \mathrm{nM}$:**
   At $C = 40.0\ \mathrm{nM}$, $C^2 / (\mathrm{EC}_{50}^2 + C^2) = 1600 / (400 + 1600) = 0.800$:
   $$
   E(40.0\ \mathrm{nM}) = 10.0 + (80.0)(0.800) = 74.00\ \mathrm{units}.
   $$
   At $C = 10.0\ \mathrm{nM}$, $100 / (400 + 100) = 0.200$:
   $$
   E(10.0\ \mathrm{nM}) = 10.0 + (80.0)(0.200) = 26.00\ \mathrm{units}.
   $$

2. **Hill concentration-span ratios ($\gamma = 2.00$ vs. $\gamma = 4.00$):**
   $$
   \frac{\mathrm{EC}_{90}}{\mathrm{EC}_{10}}(\gamma = 2) = 81^{1/2} = 9.000\text{-fold}, \qquad \frac{\mathrm{EC}_{90}}{\mathrm{EC}_{10}}(\gamma = 4) = 81^{1/4} = 3.000\text{-fold}.
   $$

3. **Schild potency shift with competitive `Antagonist B-07` ($K_B = 25.0\ \mathrm{nM}$, $[B] = 100.0\ \mathrm{nM}$, baseline $\mathrm{EC}_{50} = 10.0\ \mathrm{nM}$):**
   Dose ratio is $\mathrm{DR} = 1 + 100.0 / 25.0 = 5.00$, shifting apparent potency to:
   $$
   \mathrm{EC}_{50}' = (10.0\ \mathrm{nM})(5.00) = 50.00\ \mathrm{nM}.
   $$

4. **Recovering $K_B$ from unit-slope Schild intercept $\mathrm{p}A_2 = 8.00$:**
   $$
   K_B = 10^{-8.00}\ \mathrm{M} = 10.00\ \mathrm{nM}.
   $$

5. **Direct-effect replicate calibration graph ($E(C) = 80.0\,C / (10.0 + C)\ \mathrm{units}$):**
   Synthetic replicate triplets at $C = 10.0\ \mathrm{nM}$ ($39.2, 40.0, 40.8$), $C = 30.0\ \mathrm{nM}$ ($59.1, 60.0, 60.9$), and $C = 90.0\ \mathrm{nM}$ ($71.1, 72.0, 72.9$) average cleanly to $40.0$, $60.0$, and $72.0\ \mathrm{units}$.

6. **Black–Leff receptor reserve for `Agonist A-11` ($K_d = 100.0\ \mathrm{nM}$, $\tau_{\mathrm{op}} = 9.00$):**
   $$
   \mathrm{EC}_{50} = \frac{100.0\ \mathrm{nM}}{1 + 9.00} = 10.00\ \mathrm{nM},
   $$
   at which fractional receptor occupancy is only $10.0 / (100.0 + 10.0) = 9.09\%$!

## Regimes and model breakdown

Direct algebraic Hill and unit-slope Schild models fail predictably under four biophysical mechanisms:

- **Non-competitive and irreversible antagonism:** An insurmountable or covalent antagonist reduces functional $[R]_{\mathrm{tot}}$ (shrinking $\tau_{\mathrm{op}}$). In high-reserve tissues, low antagonist concentrations first produce a deceptive rightward shift before receptor reserve exhausts and $E_{\max}$ collapses sharply.
- **Non-unit Schild slopes (e.g., slope $0.62 \neq 1.00$):** Slopes significantly below $1.00$ diagnose receptor subtype heterogeneity, saturable antagonist uptake/depletion, incomplete equilibration, or saturable **negative allosteric modulation (NAM)** where rightward shift hits a finite ceiling $1/\alpha$ rather than climbing indefinitely!
- **Tight-binding ligand depletion ($[R]_{\mathrm{tot}} \sim K_d$):** When receptor concentration approaches $K_d$, free agonist is depleted significantly by binding, distorting Hill slopes upward and requiring quadratic Morrison equations.
- **Temporal lag / hysteresis:** Whenever biophase distribution, slow receptor off-rate ($k_{\mathrm{off}}$), or downstream biomarker turnover takes hours, plotting $E(t)$ directly against plasma $C_p(t)$ opens into a hysteresis loop requiring the dynamic ODE models of Module 13.

All compounds, potencies, Hill curves, and Schild constants in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, therapeutic efficacy, regulatory, or credentialing claims.
