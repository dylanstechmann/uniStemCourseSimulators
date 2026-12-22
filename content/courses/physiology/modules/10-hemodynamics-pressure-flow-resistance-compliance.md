# Hemodynamics: pressure, flow, resistance and compliance

The circulation is a pump driving blood through a network of tubes, and the same relations that govern flow in pipes and electrical circuits describe it. A pressure difference drives flow against resistance; elastic vessels store blood during each beat and release it afterward. These relations explain why arterial pressure is the product of cardiac output and resistance, why narrowing a small artery has such a large effect on flow, and why stiffer arteries raise pulse pressure. This lesson develops them with the numbers of one synthetic person at rest.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute cardiac output, total peripheral resistance and the flow through a parallel organ bed from pressures and resistances.
2. Apply Poiseuille's relation to predict how radius changes alter resistance and flow.
3. Use compliance to relate stroke volume to pulse pressure, and estimate mean arterial pressure from systolic and diastolic values.

## Pressure, flow and resistance

Volumetric flow $Q$ through a vessel or vascular bed equals the driving pressure drop $\Delta P$ divided by hydraulic resistance $R$. Across the entire systemic circulation, $\Delta P = \mathrm{MAP} - \mathrm{CVP}$ (mean arterial pressure minus central venous pressure), flow is cardiac output ($\mathrm{CO} = \mathrm{HR}\times\mathrm{SV}$), and resistance is total peripheral resistance ($\mathrm{TPR}$):

$$
\begin{aligned}
Q &= \frac{\Delta P}{R}, \qquad \mathrm{CO} = \mathrm{HR}\times\mathrm{SV}, \\
\mathrm{MAP} - \mathrm{CVP} &= \mathrm{CO}\times\mathrm{TPR}.
\end{aligned}
$$

**Synthetic resting person.** With heart rate $\mathrm{HR} = 80\;\mathrm{min}^{-1}$, stroke volume $\mathrm{SV} = 60\;\mathrm{mL}$, $\mathrm{MAP} = 100\;\mathrm{mmHg}$, and $\mathrm{CVP} = 4\;\mathrm{mmHg}$:

$$
\begin{aligned}
\mathrm{CO} &= (80\;\mathrm{min}^{-1})(60\;\mathrm{mL}) = 4800\;\mathrm{mL/min} = 4.8\;\mathrm{L/min}, \\
\mathrm{TPR} &= \frac{\mathrm{MAP} - \mathrm{CVP}}{\mathrm{CO}} = \frac{100 - 4}{4.8} = 20\;\mathrm{mmHg\cdot min/L}.
\end{aligned}
$$

Read this identity in either direction: at fixed flow, higher resistance requires higher driving pressure; at fixed driving pressure, higher resistance reduces flow.

## Series and parallel networks

Resistances in series add ($R_{\mathrm{series}} = \sum_k R_k$). Major systemic organ beds are perfused in **parallel**, sharing the driving drop $\Delta P = \mathrm{MAP} - \mathrm{CVP}$, so their hydraulic conductances ($1/R_k$) add:

$$
\frac{1}{R_{\mathrm{total}}} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3}, \qquad Q_k = \frac{\Delta P}{R_k}, \qquad \sum_k Q_k = \frac{\Delta P}{R_{\mathrm{total}}}.
$$

For three synthetic beds with resistances $R_1 = 40$, $R_2 = 60$, and $R_3 = 120\;\mathrm{mmHg\cdot min/L}$ across $\Delta P = 96\;\mathrm{mmHg}$:

$$
\begin{aligned}
\frac{1}{R_{\mathrm{total}}} &= \frac{1}{40} + \frac{1}{60} + \frac{1}{120} = \frac{3 + 2 + 1}{120} = \frac{1}{20} \implies R_{\mathrm{total}} = 20\;\mathrm{mmHg\cdot min/L}, \\
Q_1 &= \frac{96}{40} = 2.4\;\mathrm{L/min}, \qquad Q_2 = \frac{96}{60} = 1.6\;\mathrm{L/min}, \qquad Q_3 = \frac{96}{120} = 0.8\;\mathrm{L/min}, \\
Q_1 + Q_2 + Q_3 &= 2.4 + 1.6 + 0.8 = 4.8\;\mathrm{L/min}.
\end{aligned}
$$

Two structural consequences follow. A parallel network always has a lower total resistance than its single lowest-resistance branch, and dilating one organ bed lowers $\mathrm{TPR}$ and diverts flow toward it, requiring compensation if arterial pressure is to be maintained.

## Poiseuille's relation

For steady, fully developed, laminar flow of a Newtonian fluid of viscosity $\mu$ in a rigid cylindrical tube of length $L$ and radius $r$, **Hagen–Poiseuille's law** gives

$$
R = \frac{8\mu L}{\pi r^4}, \qquad Q = \frac{\pi r^4\,\Delta P}{8\mu L}, \qquad \frac{R(r/2)}{R(r)} = 2^4 = 16.
$$

Viscosity $\mu$ and length $L$ enter linearly, whereas radius enters to the fourth power. Halving vessel radius multiplies resistance by $16$ and, at fixed $\Delta P$, divides flow by $16$. This extreme geometric sensitivity explains why small arteries and arterioles—whose smooth muscle actively modulates radius—serve as the primary regulators of vascular resistance and flow distribution. Blood is non-Newtonian (apparent viscosity depends on hematocrit and shear rate/vessel caliber), and real vessels are compliant and branched, so Poiseuille's fourth-power law is a scaling guide rather than an exact vascular calculator.

## Compliance and pulse pressure

The large conduit arteries are elastic: during ventricular ejection they distend to store part of the stroke volume, and during diastole they recoil to sustain peripheral runoff (the Windkessel effect). Vascular **compliance** $C$, approximate **pulse pressure** ($\mathrm{PP} = \mathrm{SBP} - \mathrm{DBP}$), and **mean arterial pressure** ($\mathrm{MAP}$) are related by

$$
C = \frac{\Delta V}{\Delta P}, \qquad \mathrm{PP} \approx \frac{\mathrm{SV}}{C}, \qquad \mathrm{MAP} \approx \mathrm{DBP} + \frac{1}{3}\,\mathrm{PP}.
$$

Because diastole lasts roughly twice as long as systole at rest, $\mathrm{MAP}$ sits closer to diastolic pressure than to systolic pressure. For the synthetic resting person with blood pressure $124/88\;\mathrm{mmHg}$ ($\mathrm{PP} = 36\;\mathrm{mmHg}$) and $\mathrm{SV} = 60\;\mathrm{mL}$, comparing baseline compliance with stiffened arteries ($C' = 1.2\;\mathrm{mL/mmHg}$) at fixed $\mathrm{SV}$ and $\mathrm{MAP}$:

$$
\begin{aligned}
\mathrm{MAP} &\approx 88 + \frac{36}{3} = 100\;\mathrm{mmHg}, \qquad C \approx \frac{60\;\mathrm{mL}}{36\;\mathrm{mmHg}} = 1.67\;\mathrm{mL/mmHg}, \\
\mathrm{PP}' &\approx \frac{60\;\mathrm{mL}}{1.2\;\mathrm{mL/mmHg}} = 50\;\mathrm{mmHg} \implies \mathrm{SBP}'/\mathrm{DBP}' \approx 133/83\;\mathrm{mmHg}.
\end{aligned}
$$

The mean pressure stayed at $100\;\mathrm{mmHg}$, while its pulsatile swing widened from $36$ to $50\;\mathrm{mmHg}$. Arterial stiffening is one of the average changes observed with age, and widened pulse pressure is one of its direct mechanical consequences.

## The heart as pump

Cardiac output equals $\mathrm{HR}\times\mathrm{SV}$. Stroke volume depends on end-diastolic filling (**preload**), the impedance against which the ventricle ejects (**afterload**), and myocardial contractility. The Frank–Starling relation states that, within physiological limits, greater end-diastolic filling increases ejected stroke volume, matching ventricular output to venous return beat by beat. In steady state, cardiac output equals venous return, so shifts in peripheral resistance or vascular capacitance alter both flow and pressure.

## Pressure-volume loops and pump work

A ventricular pressure–volume (PV) loop traces pressure $P$ against chamber volume $V$ over one cardiac cycle: filling increases $V$, isovolumic contraction raises $P$ at fixed $V = \mathrm{EDV}$, ejection reduces $V$ from end-diastolic volume ($\mathrm{EDV}$) to end-systolic volume ($\mathrm{ESV}$), and isovolumic relaxation lowers $P$ at fixed $V = \mathrm{ESV}$. Loop width is stroke volume, and the enclosed area is external stroke work $W_{\mathrm{stroke}}$ per beat:

$$
\begin{aligned}
\mathrm{SV} &= \mathrm{EDV} - \mathrm{ESV}, \qquad W_{\mathrm{stroke}} = \left|\oint P\,dV\right| \approx \bar{P}_{\mathrm{ej}}\cdot\mathrm{SV}, \\
1\;\mathrm{mmHg\cdot mL} &= (133.322\;\mathrm{Pa})\!\left(10^{-6}\;\mathrm{m}^3\right) = 1.33322 \times 10^{-4}\;\mathrm{J}.
\end{aligned}
$$

Always apply the conversion $1\;\mathrm{mmHg\cdot mL} = 1.33322 \times 10^{-4}\;\mathrm{J}$ before reporting joules; a value in $\mathrm{mmHg\cdot mL}$ is not itself an SI energy.

**Synthetic rectangular approximation and afterload-like comparison.** Taking baseline $\mathrm{EDV} = 120\;\mathrm{mL}$, $\mathrm{ESV} = 50\;\mathrm{mL}$, constant ejection pressure $\bar{P}_{\mathrm{ej}} = 100\;\mathrm{mmHg}$ (negligible filling pressure), and $\mathrm{HR} = 75\;\mathrm{beats/min}$ ($1.25\;\mathrm{s}^{-1}$), versus a stipulated afterload-like state with $\mathrm{EDV} = 120\;\mathrm{mL}$, $\mathrm{ESV}' = 70\;\mathrm{mL}$, and $\bar{P}_{\mathrm{ej}}' = 120\;\mathrm{mmHg}$:

$$
\begin{aligned}
\text{Baseline:}&\quad \mathrm{SV} = 70\;\mathrm{mL}, \quad W_{\mathrm{stroke}} = (100)(70) = 7000\;\mathrm{mmHg\cdot mL} = 0.933\;\mathrm{J}, \\
&\quad \mathrm{CO} = (75)(70) = 5250\;\mathrm{mL/min} = 5.25\;\mathrm{L/min}, \quad \bar{\mathcal{P}} = \frac{(75)(0.933\;\mathrm{J})}{60\;\mathrm{s}} \approx 1.17\;\mathrm{W}, \\
\text{Perturbed:}&\quad \mathrm{SV}' = 50\;\mathrm{mL}, \quad W_{\mathrm{stroke}}' = (120)(50) = 6000\;\mathrm{mmHg\cdot mL} = 0.800\;\mathrm{J}, \\
&\quad \mathrm{CO}' = (75)(50) = 3750\;\mathrm{mL/min} = 3.75\;\mathrm{L/min}.
\end{aligned}
$$

Ejection pressure rose while loop width narrowed, so stroke work fell from $0.933\;\mathrm{J}$ to $0.800\;\mathrm{J}$: external work depends jointly on pressure and displaced volume. These paired numbers define one synthetic comparison and do not assert a universal physiological response to afterload.

The rectangle approximates a non-rectangular PV path and omits ejection waveform shape, diastolic filling work, valve dynamics, ventricular wall stress, myocardial oxygen demand, and changes in heart rate or contractility. It is a pump-work calculation from invented values, not a clinical estimate or prediction about a person. The MIT OCW HST.542J undergraduate calendar includes cardiovascular models and “the heart as a pump”; this short local treatment is a comparator-informed addition, not a reproduction of that course.

## Common mistakes

- Adding parallel vascular resistances as if they were in series.
- Forgetting that a parallel network has a lower total resistance than any individual branch.
- Using absolute pressure instead of pressure difference $\Delta P$ in $Q = \Delta P / R$.
- Expecting halving vessel radius to double resistance, when Poiseuille scaling multiplies it by $2^4 = 16$.
- Reading a widened pulse pressure as a raised mean arterial pressure.
- Taking the arithmetic midpoint $(\mathrm{SBP} + \mathrm{DBP})/2$ instead of $\mathrm{DBP} + \mathrm{PP}/3$ for $\mathrm{MAP}$.

## Worked example

**Problem.** In the synthetic resting person, the muscle bed dilates so its resistance halves from $60$ to $30\;\mathrm{mmHg\cdot min/L}$ while the other two beds remain at $40$ and $120$. Find the new total resistance, the uncompensated $\mathrm{MAP}$ at fixed $\mathrm{CO} = 4.8\;\mathrm{L/min}$, and the $\mathrm{CO}$ required to hold $\mathrm{MAP} = 100\;\mathrm{mmHg}$ (with $\mathrm{CVP} = 4\;\mathrm{mmHg}$).

**Step 1–3: new total resistance, pressure drop, and cardiac-output compensation.**

$$
\begin{aligned}
\frac{1}{R_{\mathrm{total}}'} &= \frac{1}{40} + \frac{1}{30} + \frac{1}{120} = \frac{3 + 4 + 1}{120} = \frac{8}{120} = 0.0667 \implies R_{\mathrm{total}}' = 15.00\;\mathrm{mmHg\cdot min/L}, \\
\mathrm{MAP}_{\mathrm{uncomp}} &= (4.8)(15.00) + 4 = 76\;\mathrm{mmHg}, \\
\mathrm{CO}_{\mathrm{comp}} &= \frac{100 - 4}{15.00} = 6.4\;\mathrm{L/min}.
\end{aligned}
$$

To hold $\mathrm{MAP}$ at $100\;\mathrm{mmHg}$, cardiac output must rise to $6.4\;\mathrm{L/min}$, or vascular resistance in other beds must rise—the integrated control problem examined in the compensation-and-reserve lesson.

## Limits of this lesson

All values are synthetic and round. Steady laminar flow in rigid tubes simplifies pulsatile flow in branching, elastic vessels; pulse-pressure and $\mathrm{MAP}$ approximations vary with heart rate and arterial waveform; and real organ resistances are neither independent of one another nor independent of transmural pressure.
