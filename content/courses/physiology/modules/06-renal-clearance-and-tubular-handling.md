# Renal clearance: measuring filtration, plasma flow and tubular handling

The kidneys filter roughly the whole plasma volume many times a day and then reclaim almost all of it, adjusting what remains to keep the body's water, salt, and acid balance. Clearance is the single idea that turns urine and plasma measurements into rates of filtration, secretion, and reabsorption. This lesson defines clearance, uses it to measure glomerular filtration rate and renal plasma flow with synthetic data, and shows how comparing a substance's clearance with filtration reveals what the tubules do to it.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate clearance from urine concentration, urine flow and plasma concentration, and use suitable markers to estimate GFR and renal plasma flow.
2. Compute filtered load and predict urinary excretion of a reabsorbed solute with a transport maximum.
3. Infer net tubular secretion or reabsorption by comparing a substance's clearance with GFR, and evaluate the limits of creatinine-based estimates.

## Clearance

Clearance is the virtual volume of plasma from which a substance $x$ is completely removed per unit time:

$$
C_x = \frac{U_x\,\dot{V}}{P_x},
$$

with $U_x$ the urine concentration, $\dot{V}$ the urine flow rate, and $P_x$ the plasma concentration. It is a rate of volume (for example $\mathrm{mL/min}$), not of mass, and it is a virtual quantity: no particular milliliter of plasma is physically stripped clean.

## Measuring GFR

A substance that is freely filtered, neither reabsorbed nor secreted, not metabolized by the kidney, and nontoxic has a mass excretion rate equal to its filtered load, so its clearance equals the glomerular filtration rate ($\mathrm{GFR}$). Inulin, a plant polysaccharide, meets these conditions. For synthetic infusion data $U_{\mathrm{in}} = 30\;\mathrm{mg/mL}$, $\dot{V} = 1.0\;\mathrm{mL/min}$, and $P_{\mathrm{in}} = 0.25\;\mathrm{mg/mL}$:

$$
\mathrm{GFR}\cdot P_{\mathrm{in}} = U_{\mathrm{in}}\,\dot{V} \implies \mathrm{GFR} = C_{\mathrm{in}} = \frac{(30\;\mathrm{mg/mL})(1.0\;\mathrm{mL/min})}{0.25\;\mathrm{mg/mL}} = 120\;\mathrm{mL/min}.
$$

## Measuring renal plasma flow

At low plasma concentrations, para-aminohippurate (PAH) is both filtered and secreted so efficiently that almost none leaves in renal venous plasma ($P_{v,\mathrm{PAH}} \approx 0$). By renal Fick mass balance, its clearance approximates effective renal plasma flow ($\mathrm{RPF}$). With $U_{\mathrm{PAH}} = 12\;\mathrm{mg/mL}$, $P_{\mathrm{PAH}} = 0.02\;\mathrm{mg/mL}$, and $\dot{V} = 1.0\;\mathrm{mL/min}$, the clearance and **filtration fraction** ($\mathrm{FF}$) are

$$
\begin{aligned}
\mathrm{RPF} \approx C_{\mathrm{PAH}} &= \frac{(12\;\mathrm{mg/mL})(1.0\;\mathrm{mL/min})}{0.02\;\mathrm{mg/mL}} = 600\;\mathrm{mL/min}, \\
\mathrm{FF} &= \frac{\mathrm{GFR}}{\mathrm{RPF}} = \frac{120\;\mathrm{mL/min}}{600\;\mathrm{mL/min}} = 0.20.
\end{aligned}
$$

About one-fifth of the plasma entering the glomeruli is filtered into Bowman's space.

## Filtered load and a transport maximum

The **filtered load** of a freely filtered solute is $\dot{F}_x = \mathrm{GFR}\cdot P_x$. Glucose is freely filtered and then reclaimed by saturable proximal-tubule carriers. In an idealized sharp-threshold model with a whole-kidney transport maximum $T_m = 375\;\mathrm{mg/min}$ and $\mathrm{GFR} = 120\;\mathrm{mL/min}$:

$$
\begin{aligned}
\dot{F}_{\mathrm{glu}} &= \mathrm{GFR}\cdot P_{\mathrm{glu}}, \qquad \dot{E}_{\mathrm{glu}} = \max\!\left(0,\; \mathrm{GFR}\cdot P_{\mathrm{glu}} - T_m\right), \\
P_{\mathrm{glu}} = 1.0\;\mathrm{mg/mL}:&\quad \dot{F}_{\mathrm{glu}} = 120\;\mathrm{mg/min} < T_m \implies \dot{E}_{\mathrm{glu}} = 0\;\mathrm{mg/min}, \\
P_{\mathrm{glu}} = 4.0\;\mathrm{mg/mL}:&\quad \dot{F}_{\mathrm{glu}} = 480\;\mathrm{mg/min} > T_m \implies \dot{E}_{\mathrm{glu}} = 480 - 375 = 105\;\mathrm{mg/min}.
\end{aligned}
$$

Real kidneys exhibit "splay": glucose begins to appear in urine before the whole-kidney $T_m$ is reached because individual nephrons differ in their filtration-to-reabsorption capacity and because transporter affinity is finite.

## Reading clearance against GFR

Writing the tubular mass balance $U_x\,\dot{V} = \mathrm{GFR}\cdot P_x + \dot{S}_x - \dot{R}_x$ and dividing by $P_x$ links clearance directly to net tubular handling and **fractional excretion** ($\mathrm{FE}_x$):

$$
\begin{aligned}
C_x &= \mathrm{GFR} + \frac{\dot{S}_x - \dot{R}_x}{P_x}, \qquad \mathrm{FE}_x = \frac{C_x}{\mathrm{GFR}} = \frac{U_x\,\dot{V}}{\mathrm{GFR}\cdot P_x}, \\
C_x = \mathrm{GFR} &\implies \text{net filtration only (or }\dot{R}_x = \dot{S}_x\text{)}, \\
C_x < \mathrm{GFR} &\implies \text{net reabsorption }(\dot{R}_x > \dot{S}_x), \\
C_x > \mathrm{GFR} &\implies \text{net secretion }(\dot{S}_x > \dot{R}_x).
\end{aligned}
$$

For a synthetic freely filtered drug X with $U_x = 2.4\;\mathrm{mg/mL}$, $P_x = 0.04\;\mathrm{mg/mL}$, and $\dot{V} = 1.0\;\mathrm{mL/min}$:

$$
C_x = \frac{(2.4\;\mathrm{mg/mL})(1.0\;\mathrm{mL/min})}{0.04\;\mathrm{mg/mL}} = 60\;\mathrm{mL/min} < 120\;\mathrm{mL/min} = \mathrm{GFR},
$$

showing net reabsorption ($\mathrm{FE}_x = 0.50$). If a solute is bound to plasma protein with unbound fraction $f_u$, only the free concentration $f_u P_x$ is filtered, so filtered load is $\mathrm{GFR}\cdot f_u P_x$ and net handling must be compared against $f_u\,\mathrm{GFR}$.

## Creatinine as a practical marker

Infusing inulin is impractical in routine care, so endogenous creatinine—produced continuously by skeletal muscle at rate $\dot{G}_{\mathrm{Cr}}$—is used instead. At steady state, treating creatinine as filtered only gives the inverse hyperbolic relation

$$
\dot{G}_{\mathrm{Cr}} = \mathrm{GFR}\cdot P_{\mathrm{Cr}} \implies P_{\mathrm{Cr}} = \frac{\dot{G}_{\mathrm{Cr}}}{\mathrm{GFR}}.
$$

Creatinine clearance slightly overestimates $\mathrm{GFR}$ because a small fraction is secreted by the tubule. Equations that estimate $\mathrm{GFR}$ from plasma creatinine alone assume steady state and typical muscle production for the person's characteristics. Lower muscle mass, common in older adults, lowers $\dot{G}_{\mathrm{Cr}}$, so a "normal" $P_{\mathrm{Cr}}$ can coexist with a reduced $\mathrm{GFR}$. $\mathrm{GFR}$ on average declines with age, and this confounding by production rate is one reason measured values and alternative markers are used when precision matters.

## Common mistakes

- Treating clearance as a mass rate or as plasma that is physically cleaned, when it is a virtual volume per unit time.
- Using the total plasma concentration for a protein-bound substance, when only the free fraction $f_u P_x$ is filtered.
- Comparing a substance's clearance with $\mathrm{GFR}$ when it is not freely filtered or is metabolized by the kidney.
- Assuming a sharp transport maximum, when splay makes glucose appear in urine earlier.
- Reading a normal plasma creatinine as a normal $\mathrm{GFR}$ in a person with low muscle mass.
- Applying clearance equations while plasma levels are changing rather than steady.

## Worked example

**Problem.** In a synthetic steady state, muscle produces creatinine at $\dot{G}_{\mathrm{Cr}} = 1.2\;\mathrm{mg/min}$ and $\mathrm{GFR} = 120\;\mathrm{mL/min}$. Treat creatinine as filtered only. Find plasma creatinine $P_{\mathrm{Cr}}$ at baseline, and evaluate what happens if $\mathrm{GFR}$ halves, with and without a parallel fall in production.

**Step 1–3: baseline, halved GFR, and confounded production drop.**

$$
\begin{aligned}
\text{Baseline:}&\quad P_{\mathrm{Cr}} = \frac{\dot{G}_{\mathrm{Cr}}}{\mathrm{GFR}} = \frac{1.2\;\mathrm{mg/min}}{120\;\mathrm{mL/min}} = 0.010\;\mathrm{mg/mL} = 1.0\;\mathrm{mg/dL}, \\
\text{Halved GFR (fixed }\dot{G}_{\mathrm{Cr}}\text{):}&\quad P_{\mathrm{Cr}} = \frac{1.2\;\mathrm{mg/min}}{60\;\mathrm{mL/min}} = 0.020\;\mathrm{mg/mL} = 2.0\;\mathrm{mg/dL}, \\
\text{Halved GFR and }\dot{G}_{\mathrm{Cr}} = 0.6\;\mathrm{mg/min}:&\quad P_{\mathrm{Cr}} = \frac{0.6\;\mathrm{mg/min}}{60\;\mathrm{mL/min}} = 0.010\;\mathrm{mg/mL} = 1.0\;\mathrm{mg/dL}.
\end{aligned}
$$

When production stays constant, halving $\mathrm{GFR}$ doubles steady-state $P_{\mathrm{Cr}}$ so that excretion ($\mathrm{GFR}\cdot P_{\mathrm{Cr}}$) matches production again. When lower muscle mass halves $\dot{G}_{\mathrm{Cr}}$ alongside $\mathrm{GFR}$, $P_{\mathrm{Cr}}$ returns to $0.010\;\mathrm{mg/mL}$—half the filtration is invisible in plasma creatinine alone. This is the arithmetic behind the caution in the previous section, and why estimating equations include demographic or body-composition terms that track production.

## Limits of this lesson

All numbers are synthetic. The idealized $T_m$ model ignores splay, and the lesson does not cover the clinical equations used to estimate $\mathrm{GFR}$ or their calibration.
