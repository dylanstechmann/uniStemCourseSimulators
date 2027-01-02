# Indirect-Response & Effect-Compartment Hysteresis (k_e0, k_in, k_out)

## Learning aims

Direct-effect pharmacodynamic curves (Module 12) collapse concentration and response onto a single instantaneous curve $E(C)$. In many physiological pathways, however, peak pharmacological response arrives hours after peak plasma concentration $C_p(t)$, and biological effect persists long after plasma levels have washed out. Plotting instantaneous effect $E(t)$ vertically against simultaneous plasma concentration $C_p(t)$ horizontally opens into a closed trajectory called a **hysteresis loop**. Failing to diagnose whether hysteresis arises from distribution lag, slow biomarker turnover, or acute receptor tolerance leads directly to severe model misspecification.

This module develops the two canonical dynamical PK/PD delay architectures: the **Sheiner effect-compartment (link) model** ($dC_e/dt = k_{e0}(C_p - C_e)$) for biophase equilibration lag, and the four **Indirect Response (IDR / turnover) models** ($dR/dt = k_{\mathrm{in}} H_1(C) - k_{\mathrm{out}} H_2(C)\,R$) for physiological biomarkers synthesized at zero-order rate $k_{\mathrm{in}}$ and degraded at first-order rate $k_{\mathrm{out}}$. You will compute biophase equilibration half-lives $t_{1/2,e0}$, resonant peak timing, baseline steady states $R_0 = k_{\mathrm{in}}/k_{\mathrm{out}}$, inhibited and stimulated steady plateaus, interpret **counter-clockwise versus clockwise hysteresis loops**, and design escalating-dose experiments that separate linear link delay from nonlinear turnover delay cleanly.

All compounds (`Compound X-14`), rate constants ($k_{e0}, k_{\mathrm{in}}, k_{\mathrm{out}}$), and biomarker units are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero clinical anticoagulation, oncology, or hormone dosing algorithms, zero medical advice, and zero academic credentialing claims.

## Hysteresis loop geometry: delay versus acute tolerance

After an IV bolus or rapid oral peak, plasma concentration $C_p(t)$ moves first to high values and later falls back toward zero. Plotting $(C_p(t), E(t))$ in chronological order reveals three diagnostic phase-plane geometries:

1. **Collapsed single curve (zero loop area):** Effect equilibrates instantaneously with plasma ($t_{1/2,\mathrm{PD}} \ll t_{1/2,\mathrm{PK}}$), validating a direct Hill $E_{\max}$ model.
2. **Counter-clockwise hysteresis loop:** At any matched plasma concentration $C_p$, effect is **lower on the rising/early limb** and **higher on the falling/late limb**. Counter-clockwise loops diagnose **temporal delay**—caused by slow biophase permeation ($k_{e0}$), slow receptor binding kinetics, slow active-metabolite formation, or slow physiological biomarker turnover ($k_{\mathrm{out}}$).
3. **Clockwise hysteresis loop:** At any matched plasma concentration $C_p$, effect is **higher early on** and **lower on the descending limb**. Clockwise loops diagnose **acute tolerance (tachyphylaxis)**, rapid receptor desensitization/internalization, depletion of an endogenous neurotransmitter pool, or accumulation of an antagonistic metabolite.

## Derivation: Sheiner effect compartment & Indirect Response Models I–IV

### 1. Sheiner effect-compartment (link) model

When delay reflects finite mass transfer from central plasma $C_p(t)$ to a hypothetical effect site ("biophase") $C_e(t)$ holding negligible drug mass (so plasma PK is completely unperturbed), first-order equilibration is governed by a single parameter—the **effect-compartment exit rate constant** $k_{e0}$ ($\mathrm{h}^{-1}$):

$$
\frac{dC_e}{dt} = k_{e0}\left(C_p(t) - C_e(t)\right), \qquad C_e(0) = 0,
$$

with characteristic **biophase equilibration half-life**:

$$
t_{1/2,e0} = \frac{\ln 2}{k_{e0}}.
$$

The instantaneous pharmacodynamic response then feeds $C_e(t)$ into a standard Hill $E_{\max}$ function, collapsing the $(C_e, E)$ hysteresis loop onto one single curve! Following a one-compartment IV bolus $C_p(t) = C_0 e^{-k_e t}$:

$$
C_e(t) = C_0 \frac{k_{e0}}{k_{e0} - k_e}\left(e^{-k_e t} - e^{-k_{e0} t}\right) \qquad (k_{e0} \neq k_e),
$$

peaking at $t_{\max,e} = \ln(k_{e0}/k_e) / (k_{e0} - k_e)$ (or $t_{\max,e} = 1 / k_{e0}$ in the resonant limit $k_{e0} = k_e$). Notice the signature diagnostic property of a linear link model: **the time to peak biophase concentration $t_{\max,e}$ (and peak effect) is strictly independent of dose!**

### 2. Indirect Response (IDR) turnover models (Types I–IV)

When a compound acts rapidly on an enzyme, ion channel, or receptor that modulates the synthesis ($k_{\mathrm{in}}$, units $\mathrm{units/h}$) or degradation ($k_{\mathrm{out}}$, units $\mathrm{h}^{-1}$) of a downstream physiological biomarker $R(t)$ (such as a circulating cytokine, clotting precursor, or lipid pool), the biomarker itself turns over with natural baseline steady state:

$$
\frac{dR}{dt} = k_{\mathrm{in}} - k_{\mathrm{out}}\,R \implies R_0 = \frac{k_{\mathrm{in}}}{k_{\mathrm{out}}} \qquad (\text{at } C = 0).
$$

Inserting a saturable inhibitory function $I(C) = I_{\max} C / (\mathrm{IC}_{50} + C)$ ($0 < I_{\max} \le 1$) or stimulatory function $S(C) = S_{\max} C / (\mathrm{SC}_{50} + C)$ ($S_{\max} > 0$) produces the four classic **Dayneka–Garg–Jusko Indirect Response Models**:

- **Model I (Inhibition of $k_{\mathrm{in}}$ — lowers $R$ below $R_0$):**
  $$
  \frac{dR}{dt} = k_{\mathrm{in}}\!\left(1 - \frac{I_{\max}\,C}{\mathrm{IC}_{50} + C}\right) - k_{\mathrm{out}}\,R, \qquad R_{ss}(C_{ss}) = R_0\!\left(1 - \frac{I_{\max}\,C_{ss}}{\mathrm{IC}_{50} + C_{ss}}\right).
  $$
- **Model II (Inhibition of $k_{\mathrm{out}}$ — raises $R$ above $R_0$):**
  $$
  \frac{dR}{dt} = k_{\mathrm{in}} - k_{\mathrm{out}}\!\left(1 - \frac{I_{\max}\,C}{\mathrm{IC}_{50} + C}\right) R, \qquad R_{ss}(C_{ss}) = \frac{R_0}{1 - \frac{I_{\max}\,C_{ss}}{\mathrm{IC}_{50} + C_{ss}}}.
  $$
- **Model III (Stimulation of $k_{\mathrm{in}}$ — raises $R$ above $R_0$):**
  $$
  \frac{dR}{dt} = k_{\mathrm{in}}\!\left(1 + \frac{S_{\max}\,C}{\mathrm{SC}_{50} + C}\right) - k_{\mathrm{out}}\,R, \qquad R_{ss}(C_{ss}) = R_0\!\left(1 + \frac{S_{\max}\,C_{ss}}{\mathrm{SC}_{50} + C_{ss}}\right).
  $$
- **Model IV (Stimulation of $k_{\mathrm{out}}$ — lowers $R$ below $R_0$):**
  $$
  \frac{dR}{dt} = k_{\mathrm{in}} - k_{\mathrm{out}}\!\left(1 + \frac{S_{\max}\,C}{\mathrm{SC}_{50} + C}\right) R, \qquad R_{ss}(C_{ss}) = \frac{R_0}{1 + \frac{S_{\max}\,C_{ss}}{\mathrm{SC}_{50} + C_{ss}}}.
  $$

### 3. Separating link delay from turnover delay via dose escalation

At a single dose, both a link model and an IDR model generate counter-clockwise hysteresis loops that look remarkably alike. How do you distinguish them cleanly? Run a **multi-dose IV escalation** spanning well below and well above $\mathrm{EC}_{50}$ / $\mathrm{IC}_{50}$!

- In a linear **effect-compartment model**, $t_{\max,e}$ stays completely fixed across all doses.
- In an **Indirect Response Model**, pushing dose far above $\mathrm{IC}_{50}$ keeps the modulation term saturated near $I_{\max}$ for a longer portion of the PK washout curve, causing the biomarker to continue falling (or rising) longer—**shifting $t_{\max,R}$ progressively later as dose increases**!

## Fully worked example

Evaluate five synthetic effect-compartment and indirect-response benchmarks for `Compound X-14`:

1. **Biophase equilibration half-life $t_{1/2,e0}$ at $k_{e0} = 0.34657\ \mathrm{h}^{-1}$ vs. slower $k_{e0} = 0.17329\ \mathrm{h}^{-1}$:**
   At baseline $k_{e0} = 0.34657\ \mathrm{h}^{-1}$:
   $$
   t_{1/2,e0} = \frac{\ln 2}{0.34657\ \mathrm{h}^{-1}} = \frac{0.693147}{0.34657} = 2.000\ \mathrm{h}.
   $$
   Halving biophase transfer rate to $k_{e0} = 0.17329\ \mathrm{h}^{-1}$ doubles equilibration half-life to:
   $$
   t_{1/2,e0} = \frac{0.693147}{0.17329\ \mathrm{h}^{-1}} = 4.000\ \mathrm{h}.
   $$

2. **Resonant biophase peak timing ($k_e = k_{e0} = 0.400\ \mathrm{h}^{-1}$):**
   Applying the resonant limit $C_e(t) = C_0 k_{e0} t e^{-k_{e0} t}$ yields peak biophase timing at:
   $$
   t_{\max,e} = \frac{1}{k_{e0}} = \frac{1}{0.400\ \mathrm{h}^{-1}} = 2.500\ \mathrm{h},
   $$
   accompanied by a counter-clockwise $(C_p, E)$ hysteresis loop.

3. **Indirect Response Model I baseline steady state ($k_{\mathrm{in}} = 18.0\ \mathrm{units/h}$, $k_{\mathrm{out}} = 0.150\ \mathrm{h}^{-1}$):**
   $$
   R_0 = \frac{18.0\ \mathrm{units/h}}{0.150\ \mathrm{h}^{-1}} = 120.0\ \mathrm{units}.
   $$

4. **Model I steady-state biomarker nadir under constant $C_{ss} = 30.0\ \mathrm{nM}$ ($R_0 = 120.0\ \mathrm{units}$, $I_{\max} = 0.800$, $\mathrm{IC}_{50} = 10.0\ \mathrm{nM}$):**
   Fractional inhibition equals $0.800 \times (30.0 / (10.0 + 30.0)) = 0.800 \times 0.750 = 0.600$, giving:
   $$
   R_{ss} = (120.0\ \mathrm{units})(1 - 0.600) = 48.00\ \mathrm{units}.
   $$

5. **Model III steady-state stimulation plateau under constant $C_{ss} = \mathrm{SC}_{50} = 20.0\ \mathrm{nM}$ ($R_0 = 50.0\ \mathrm{units}$, $S_{\max} = 3.00$):**
   At $C_{ss} = \mathrm{SC}_{50}$, stimulation adds $S_{\max} / 2 = 1.50$ to unity:
   $$
   R_{ss} = (50.0\ \mathrm{units})\left(1 + 3.00 \times \frac{20.0}{40.0}\right) = (50.0)(2.50) = 125.0\ \mathrm{units}.
   $$

## Regimes and model breakdown

Dynamic PK/PD models encounter four key complexities in advanced systems pharmacology:

- **Transit-compartment maturation cascades:** Cellular differentiation chains (e.g., hematopoietic cell maturation or multi-step transcription–translation–secretion pathways) display sharp onset lags ("bell-shaped" delays) that a single first-order $k_{\mathrm{out}}$ compartment cannot fit; chaining $N$ sequential transit compartments of rate $k_{\mathrm{tr}}$ reproduces Erlang-distributed maturation lags accurately.
- **Homeostatic feedback and rebound:** When physiological biomarkers regulate their own synthesis via negative feedback (such as endocrine axes), stopping an inhibitor triggers **rebound overshoot** above $R_0$—requiring an auxiliary moderator/feedback compartment beyond Models I–IV.
- **Slow target-binding residence time ($k_{\mathrm{off}}$):** High-affinity compounds with slow dissociation rate constants ($t_{1/2,\mathrm{off}} = \ln 2 / k_{\mathrm{off}}$ of hours) generate counter-clockwise hysteresis directly at the receptor complex even when tissue distribution and biomarker turnover are instantaneous.
- **Non-stationary circadian baselines:** Endogenous cortisol, cytokines, and metabolic enzymes oscillate over $24\ \mathrm{h}$ cycles ($k_{\mathrm{in}}(t)$ periodic); ignoring baseline rhythms falsely attributes diurnal drift to drug effect.

All compounds, rate constants, and biomarker levels in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, biomarker interpretation, medical advice, regulatory, or credentialing claims.
