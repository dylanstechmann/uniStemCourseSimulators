# Respiratory mechanics and gas exchange: ventilation, dead space, compliance and the alveolar gas equation

Breathing moves air in and out of the lungs, and gas exchange moves oxygen and carbon dioxide across the thin barrier between alveoli and blood. Two numbers organize most of the quantitative reasoning: the ventilation that actually reaches gas-exchanging alveoli, and the partial pressure each gas reaches there. Mechanics—how stiff the lungs and chest wall are, and how much the airways resist flow—sets what that ventilation costs to produce. This lesson computes alveolar ventilation, alveolar gas pressures, compliance, and shunt with synthetic numbers and connects them to the oxygen-delivery lesson.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute minute and alveolar ventilation from tidal volume, breathing rate and dead space, and explain why shallow rapid breathing is less effective.
2. Apply the alveolar gas equation and the relation between alveolar CO₂, CO₂ production and alveolar ventilation.
3. Calculate lung–chest wall compliance and a shunt fraction, and predict the effects of stiff lungs and of shunt on gas exchange.

## Ventilation and dead space

Minute ventilation $\dot{V}_E$ is tidal volume $V_T$ times breathing frequency $f$. Because the conducting airways hold an anatomic **dead-space** volume $V_D$ (about $150\;\mathrm{mL}$ in adults) that does not participate in gas exchange, effective **alveolar ventilation** $\dot{V}_A$ subtracts $V_D$ from every breath:

$$
\dot{V}_E = V_T \cdot f, \qquad \dot{V}_A = (V_T - V_D)\cdot f.
$$

Comparing normal breathing ($V_T = 500\;\mathrm{mL}$, $f = 12\;\mathrm{min}^{-1}$) with shallow rapid breathing ($V_T = 250\;\mathrm{mL}$, $f = 24\;\mathrm{min}^{-1}$) at $V_D = 150\;\mathrm{mL}$:

$$
\begin{aligned}
\text{Normal:}&\quad \dot{V}_E = (500)(12) = 6.0\;\mathrm{L/min}, \qquad \dot{V}_A = (500 - 150)(12) = 4.2\;\mathrm{L/min}, \\
\text{Shallow rapid:}&\quad \dot{V}_E = (250)(24) = 6.0\;\mathrm{L/min}, \qquad \dot{V}_A = (250 - 150)(24) = 2.4\;\mathrm{L/min}.
\end{aligned}
$$

Minute ventilation is identical at $6.0\;\mathrm{L/min}$, yet alveolar ventilation drops from $4.2$ to $2.4\;\mathrm{L/min}$ because dead space is ventilated twice as often.

## Carbon dioxide and alveolar ventilation

At steady state, metabolic carbon dioxide production $\dot{V}_{\mathrm{CO}_2}$ equals alveolar $\mathrm{CO}_2$ elimination $\dot{V}_A F_{A\mathrm{CO}_2}$. Converting between STPD ($\dot{V}_{\mathrm{CO}_2}$ in $\mathrm{mL/min}$) and BTPS ($\dot{V}_A$ in $\mathrm{L/min}$) with partial pressure in $\mathrm{mmHg}$ introduces the conversion factor $0.863$:

$$
P_{A\mathrm{CO}_2} \approx 0.863\,\frac{\dot{V}_{\mathrm{CO}_2}}{\dot{V}_A}.
$$

With $\dot{V}_{\mathrm{CO}_2} = 200\;\mathrm{mL/min}$ and $\dot{V}_A = 4.2\;\mathrm{L/min}$:

$$
P_{A\mathrm{CO}_2} = 0.863\,\frac{200}{4.2} = 41.1\;\mathrm{mmHg}, \qquad \text{halved }\dot{V}_A = 2.1\;\mathrm{L/min} \implies P_{A\mathrm{CO}_2}' = 82.2\;\mathrm{mmHg}.
$$

Because $P_{A\mathrm{CO}_2}$ (closely matching arterial $P_{a\mathrm{CO}_2}$) scales inversely with $\dot{V}_A$, it is the most direct quantitative readout of whether alveolar ventilation matches metabolic $\mathrm{CO}_2$ load.

## The alveolar gas equation

Inspired dry gas is humidified in the upper airways to water vapor pressure $P_{\mathrm{H}_2\mathrm{O}} = 47\;\mathrm{mmHg}$ at $37\;{^\circ\mathrm{C}}$, and alveolar oxygen is displaced by entering $\mathrm{CO}_2$ in proportion to the respiratory exchange ratio $R = \dot{V}_{\mathrm{CO}_2}/\dot{V}_{\mathrm{O}_2} \approx 0.8$. The simplified **alveolar gas equation** and **alveolar–arterial ($\mathrm{A\text{--}a}$) oxygen difference** are

$$
\begin{aligned}
P_{A\mathrm{O}_2} &= F_{I\mathrm{O}_2}(P_B - P_{\mathrm{H}_2\mathrm{O}}) - \frac{P_{a\mathrm{CO}_2}}{R}, \\
\Delta P_{\mathrm{A\text{--}a}} &= P_{A\mathrm{O}_2} - P_{a\mathrm{O}_2}.
\end{aligned}
$$

Evaluating room air at sea level ($P_B = 760\;\mathrm{mmHg}$, $P_B - P_{\mathrm{H}_2\mathrm{O}} = 713\;\mathrm{mmHg}$, $F_{I\mathrm{O}_2} = 0.21$, $R = 0.8$) for baseline $P_{a\mathrm{CO}_2} = 40\;\mathrm{mmHg}$, hypoventilation ($P_{a\mathrm{CO}_2} = 80\;\mathrm{mmHg}$), and oxygen enrichment ($F_{I\mathrm{O}_2} = 0.50$, $P_{a\mathrm{CO}_2} = 40\;\mathrm{mmHg}$):

$$
\begin{aligned}
\text{Room air, normal }\mathrm{CO}_2:&\quad P_{A\mathrm{O}_2} = 0.21(713) - \frac{40}{0.8} = 149.7 - 50.0 = 99.7\;\mathrm{mmHg}, \\
\text{Hypoventilation:}&\quad P_{A\mathrm{O}_2} = 0.21(713) - \frac{80}{0.8} = 49.7\;\mathrm{mmHg}, \\
\text{Enriched }F_{I\mathrm{O}_2} = 0.50:&\quad P_{A\mathrm{O}_2} = 0.50(713) - \frac{40}{0.8} = 306\;\mathrm{mmHg}.
\end{aligned}
$$

With arterial $P_{a\mathrm{O}_2} = 90\;\mathrm{mmHg}$ at baseline, $\Delta P_{\mathrm{A\text{--}a}} = 99.7 - 90 = 9.7\;\mathrm{mmHg}$. Pure hypoventilation lowers both $P_{A\mathrm{O}_2}$ and $P_{a\mathrm{O}_2}$ together and leaves $\Delta P_{\mathrm{A\text{--}a}}$ normal, whereas impaired diffusion, ventilation–perfusion mismatch, or shunt widens $\Delta P_{\mathrm{A\text{--}a}}$.

## Mechanics: compliance and resistance

Respiratory **compliance** is $C = \Delta V / \Delta P$. Because the lungs and chest wall move through the same volume change $\Delta V$ while their recoil pressure changes add ($\Delta P_{\mathrm{total}} = \Delta P_{\mathrm{lung}} + \Delta P_{\mathrm{wall}}$), their compliances combine in series (elastances $1/C$ add):

$$
\frac{1}{C_{\mathrm{total}}} = \frac{1}{C_{\mathrm{lung}}} + \frac{1}{C_{\mathrm{wall}}}, \qquad \Delta P_{\mathrm{total}} = \frac{\Delta V}{C_{\mathrm{total}}}.
$$

With $C_{\mathrm{lung}} = C_{\mathrm{wall}} = 200\;\mathrm{mL/cmH_2O}$, $C_{\mathrm{total}} = 100\;\mathrm{mL/cmH_2O}$. If the lungs stiffen to $C_{\mathrm{lung}}' = 50\;\mathrm{mL/cmH_2O}$:

$$
\frac{1}{C_{\mathrm{total}}'} = \frac{1}{50} + \frac{1}{200} = \frac{5}{200} \implies C_{\mathrm{total}}' = 40\;\mathrm{mL/cmH_2O}, \qquad \frac{\Delta P'}{\Delta P} = \frac{100}{40} = 2.5.
$$

The same tidal volume now demands $2.5$ times the elastic pressure change because the series combination is dominated by the stiffer element.

Airway flow obeys $\Delta P = R_{\mathrm{aw}}\,\dot{V}$, with laminar airway resistance rising steeply as radius narrows (analogous to Poiseuille scaling in hemodynamics). Both increased stiffness and increased airway resistance raise the work of breathing; breathing patterns typically shift shallower and faster in stiff-lung states and slower and deeper under airway obstruction.

## Shunt

Blood that bypasses ventilated alveoli (a **shunt**, flow $\dot{Q}_s$) mixes with end-capillary blood from ventilated alveoli (flow $\dot{Q}_t - \dot{Q}_s$, oxygen content $C_{c\mathrm{O}_2}$) to yield arterial blood (content $C_{a\mathrm{O}_2}$). Conserving oxygen mass flux solves for the **shunt fraction** $\dot{Q}_s / \dot{Q}_t$:

$$
\begin{aligned}
\dot{Q}_t C_{a\mathrm{O}_2} &= (\dot{Q}_t - \dot{Q}_s)\,C_{c\mathrm{O}_2} + \dot{Q}_s C_{v\mathrm{O}_2}, \\
\frac{\dot{Q}_s}{\dot{Q}_t} &= \frac{C_{c\mathrm{O}_2} - C_{a\mathrm{O}_2}}{C_{c\mathrm{O}_2} - C_{v\mathrm{O}_2}}.
\end{aligned}
$$

With synthetic contents $C_{c\mathrm{O}_2} = 20.1$, $C_{a\mathrm{O}_2} = 19.0$, and $C_{v\mathrm{O}_2} = 15.2\;\mathrm{mL/dL}$:

$$
\frac{\dot{Q}_s}{\dot{Q}_t} = \frac{20.1 - 19.0}{20.1 - 15.2} = \frac{1.1}{4.9} \approx 0.22.
$$

A large shunt responds only weakly to raised $F_{I\mathrm{O}_2}$ because shunted blood never contacts ventilated alveoli and already-saturated end-capillary hemoglobin can carry very little extra oxygen; ventilation–perfusion mismatch responds much more strongly.

## Common mistakes

- Equating minute ventilation $\dot{V}_E$ with alveolar ventilation $\dot{V}_A$.
- Forgetting that halving $\dot{V}_A$ at fixed $\dot{V}_{\mathrm{CO}_2}$ doubles $P_{A\mathrm{CO}_2}$.
- Using dry barometric pressure $P_B$ instead of $(P_B - P_{\mathrm{H}_2\mathrm{O}})$ in the alveolar gas equation.
- Treating a normal $\mathrm{A\text{--}a}$ gradient as proof of adequate gas exchange when hypoventilation is present.
- Adding series compliances directly instead of adding their reciprocals ($1/C$).
- Expecting supplemental oxygen to correct arterial hypoxemia caused by a large anatomic shunt.

## Worked example

**Problem.** A synthetic person breathes with $V_T = 400\;\mathrm{mL}$ at $f = 15\;\mathrm{min}^{-1}$ ($V_D = 150\;\mathrm{mL}$) and produces $\dot{V}_{\mathrm{CO}_2} = 250\;\mathrm{mL/min}$. Estimate $\dot{V}_A$, $P_{A\mathrm{CO}_2}$, and $P_{A\mathrm{O}_2}$ in room air ($P_B - P_{\mathrm{H}_2\mathrm{O}} = 713\;\mathrm{mmHg}$, $F_{I\mathrm{O}_2} = 0.21$, $R = 0.8$).

**Step 1–4: ventilation, carbon dioxide, oxygen, and interpretation.**

$$
\begin{aligned}
\dot{V}_A &= (400 - 150)(15) = 3750\;\mathrm{mL/min} = 3.75\;\mathrm{L/min}, \\
P_{A\mathrm{CO}_2} &= 0.863\,\frac{250}{3.75} = 57.5\;\mathrm{mmHg}, \\
P_{A\mathrm{O}_2} &= 0.21(713) - \frac{57.5}{0.8} = 149.7 - 71.9 = 77.8\;\mathrm{mmHg}.
\end{aligned}
$$

Elevated $P_{A\mathrm{CO}_2}$ ($57.5\;\mathrm{mmHg}$) paired with depressed $P_{A\mathrm{O}_2}$ ($77.8\;\mathrm{mmHg}$) points to inadequate alveolar ventilation relative to metabolic load rather than a diffusion barrier defect, which a normal $\mathrm{A\text{--}a}$ gradient would confirm.

## Limits of this lesson

All values are synthetic and round. The alveolar gas equation treats the lung as one uniform ideal alveolus, the $\mathrm{CO}_2$ balance assumes steady state with $\mathrm{CO}_2$-free inspired air, and compliance varies nonlinearly across the lung volume range. The lesson explains reasoning about gas exchange and gives no medical advice.
