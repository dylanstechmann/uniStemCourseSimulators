# Two-zone transfer and local exposure

A single well-mixed oxygen balance uses one concentration as both a state and the transfer driving-force reference. That can conceal spatial structure when transfer and consumption occur in different regions. This original two-zone model makes internal exchange explicit, derives steady local states, and shows why a bulk average can pass a threshold while one region fails it. All concentrations, volumes, rates and thresholds are normalized synthetic inputs. They do not specify a vessel, tissue or culture process.

## Declare the two control volumes

Let the two liquid zones have fixed volumes $V_1, V_2$ and uniform local dissolved-oxygen concentrations $C_1(t), C_2(t)$. A symmetric internal volumetric exchange rate $E > 0$ transfers oxygen at amount rate $E(C_1 - C_2)$ from zone $1$ to zone $2$. Each zone has its own volumetric transfer coefficient $k_j$ and constant volumetric consumption rate $u_j$ relative to a common gas-equilibrium concentration $C^*$. Writing the amount-rate balances first, and then dividing each equation by its own zone volume, yields the coupled linear state-space system:

$$
\begin{aligned}
V_1 \frac{\mathrm{d}C_1}{\mathrm{d}t} &= k_1 V_1(C^* - C_1) - u_1 V_1 - E(C_1 - C_2), \\[4pt]
V_2 \frac{\mathrm{d}C_2}{\mathrm{d}t} &= k_2 V_2(C^* - C_2) - u_2 V_2 + E(C_1 - C_2), \\[6pt]
\frac{\mathrm{d}}{\mathrm{d}t}\begin{pmatrix} C_1 \\ C_2 \end{pmatrix}
  &= \underbrace{\begin{pmatrix} -k_1 - E/V_1 & E/V_1 \\ E/V_2 & -k_2 - E/V_2 \end{pmatrix}}_{A}
     \begin{pmatrix} C_1 \\ C_2 \end{pmatrix}
   + \begin{pmatrix} k_1 C^* - u_1 \\ k_2 C^* - u_2 \end{pmatrix}.
\end{aligned}
$$

Internal exchange enters the two amount equations with equal and opposite signs; it redistributes oxygen without creating or destroying mass. Dividing each equation by its own volume produces distinct concentration-rate exchange coefficients $E/V_1$ and $E/V_2$ whenever $V_1 \ne V_2$. Using the same coefficient $E/V_1$ in both concentration equations would violate the total oxygen ledger unless $V_1 = V_2$. For $E > 0$ and $k_1 + k_2 > 0$, $\operatorname{tr}(A) = -(k_1 + k_2 + E/V_1 + E/V_2) < 0$ and $\det(A) = k_1 k_2 + E(k_1/V_2 + k_2/V_1) > 0$, confirming that all linear relaxation modes are asymptotically stable.

Adding the two amount balances eliminates internal exchange and gives the total liquid-oxygen conservation equation in terms of total volume $V_{\mathrm{tot}} = V_1 + V_2$ and volume-weighted mean concentration $\overline{C}$:

$$
\begin{aligned}
\overline{C} &= \frac{V_1 C_1 + V_2 C_2}{V_1 + V_2}, \qquad
\overline{k} = \frac{k_1 V_1 + k_2 V_2}{V_1 + V_2}, \\[6pt]
(V_1 + V_2)\frac{\mathrm{d}\overline{C}}{\mathrm{d}t}
  &= \bigl[k_1 V_1(C^* - C_1) + k_2 V_2(C^* - C_2)\bigr] - (u_1 V_1 + u_2 V_2), \\[6pt]
k_1 V_1 C_1 + k_2 V_2 C_2 - (k_1 V_1 + k_2 V_2)\overline{C}
  &= \frac{V_1 V_2}{V_1 + V_2}\,(k_1 - k_2)(C_1 - C_2).
\end{aligned}
$$

The final identity proves explicitly why total external transfer cannot generally be replaced by $\overline{k}\,V_{\mathrm{tot}}(C^* - \overline{C})$: the spatial covariance term $\frac{V_1 V_2}{V_1 + V_2}(k_1 - k_2)(C_1 - C_2)$ vanishes only when transfer is spatially uniform ($k_1 = k_2$) or concentration is spatially uniform ($C_1 = C_2$).

## Solve a localized-transfer case

Set $k_2 = 0$, so all external gas–liquid transfer occurs in zone $1$. At steady state ($C_1' = C_2' = 0$), the zone-$2$ balance sets the interzone exchange flux equal to zone-$2$ consumption, and the total ledger fixes $C_1$:

$$
\begin{aligned}
E(C_1 - C_2) &= u_2 V_2 \implies C_1 - C_2 = \frac{u_2 V_2}{E}, \\[6pt]
k_1 V_1(C^* - C_1) &= u_1 V_1 + u_2 V_2
  \implies C_1 = C^* - \frac{u_1 V_1 + u_2 V_2}{k_1 V_1}, \qquad
           C_2 = C_1 - \frac{u_2 V_2}{E}.
\end{aligned}
$$

Both expressions require strictly positive transfer ($k_1 > 0$) and exchange ($E > 0$) coefficients. A negative predicted concentration invalidates the constant-uptake model in that region rather than producing a negative physical concentration. Even when both concentrations are positive, a specified lower admissible threshold $C_{\min}$ can impose a stricter design constraint than the total supply ledger alone.

**Worked case:** set $V_1 = 1$, $V_2 = 3$, $k_1 = 4$, $k_2 = 0$, $C^* = 1$, $u_1 = u_2 = 0.2$, and $E = 1$:

$$
\begin{aligned}
u_1 V_1 + u_2 V_2 &= 0.2(1) + 0.2(3) = 0.8, \\[4pt]
C_1 &= 1 - \frac{0.8}{4(1)} = 0.8, \qquad
C_1 - C_2 = \frac{0.2(3)}{1} = 0.6 \implies C_2 = 0.8 - 0.6 = 0.2, \\[4pt]
\overline{C} &= \frac{1(0.8) + 3(0.2)}{1 + 3} = \frac{1.4}{4} = 0.35, \\[4pt]
k_1 V_1(C^* - C_1) &= 4(1)(1 - 0.8) = 0.8 = u_1 V_1 + u_2 V_2.
\end{aligned}
$$

At a lower admissible concentration $C_{\min} = 0.3$, the volume-weighted mean ($\overline{C} = 0.35 > 0.3$) passes while zone $2$ ($C_2 = 0.2 < 0.3$) fails. A falsely uniform one-zone reduction would use effective coefficient $k_{\mathrm{avg}} = (4 \times 1 + 0 \times 3)/4 = 1$ and average uptake $0.2$, predicting $C_{\mathrm{uniform}} = 1 - 0.2/1 = 0.8$ everywhere—far above the true mean $0.35$ because the real transfer driving force belongs to zone $1$ ($1 - 0.8 = 0.2$), not to the bulk average. A closed total ledger alone does not establish local exposure.

## Exchange and capacity answer different questions

In this localized-transfer, constant-demand model, raising $E$ leaves $C_1$ unchanged because total supply in zone $1$ still matches the same total uptake, while shrinking the interzone gap $C_1 - C_2$ and lifting $C_2$. For zone $2$ to satisfy $C_2 \ge C_{\min}$, two separate conditions must hold simultaneously—sufficient global transfer capacity ($C_1 > C_{\min}$) and sufficient internal exchange ($E \ge E_{\min}$):

$$
\begin{aligned}
C_2 = C_1 - \frac{u_2 V_2}{E} \ge C_{\min}
  &\iff C_1 > C_{\min} \quad \text{and} \quad E \ge E_{\min} = \frac{u_2 V_2}{C_1 - C_{\min}}, \\[6pt]
\text{Worked case }(C_{\min} = 0.3)\text{:}\quad
  E_{\min} &= \frac{0.2(3)}{0.8 - 0.3} = \frac{0.6}{0.5} = 1.2, \\[4pt]
\text{Perturbation }(E = 2)\text{:}\quad
  C_1 - C_2 &= \frac{0.6}{2} = 0.3 \implies C_2 = 0.5, \qquad
  \overline{C} = \frac{1(0.8) + 3(0.5)}{4} = 0.575.
\end{aligned}
$$

This is an explicitly controlled comparison holding transfer, uptake, and volumes fixed; in an actual bioreactor those coefficients can covary. If $C_1$ itself falls below $C_{\min}$, no finite positive exchange $E$ can satisfy $C_2 \ge C_{\min}$: better internal mixing cannot substitute for missing total oxygen-transfer capacity under these fixed assumptions.

## Distinct rehearsal

Use $V_1 = V_2 = 2$, $k_1 = 3$, $k_2 = 0$, $C^* = 1$, $u_1 = u_2 = 0.3$, and baseline exchange $E = 1.5$:

$$
\begin{aligned}
u_1 V_1 + u_2 V_2 &= 0.3(2) + 0.3(2) = 1.2, \qquad
C_1 = 1 - \frac{1.2}{3(2)} = 0.8, \\[4pt]
C_1 - C_2 &= \frac{0.3(2)}{1.5} = 0.4 \implies C_2 = 0.4, \qquad
\overline{C} = \frac{0.8 + 0.4}{2} = 0.6, \\[6pt]
\text{Threshold }(C_{\min} = 0.5)\text{:}\quad
  E_{\min} &= \frac{0.6}{0.8 - 0.5} = 2, \\[4pt]
\text{Perturbation }(E = 3)\text{:}\quad
  C_2 &= 0.8 - \frac{0.6}{3} = 0.6, \qquad
  \overline{C} = \frac{0.8 + 0.6}{2} = 0.7.
\end{aligned}
$$

At level $0.5$ the bulk average ($\overline{C} = 0.6$) passes while zone $2$ ($C_2 = 0.4$) fails; raising exchange to $E = 3$ lifts $C_2$ above the threshold to $0.6$. Reconstruct the two original amount equations rather than checking only their sum.

## Dynamic and evidence checks

Implement the two concentration equations with their separate volume divisions ($E/V_1$ and $E/V_2$). Track total amount $V_1 C_1 + V_2 C_2$, external transfer, total demand, and the internal exchange residual. Derive the linear system matrix $A$ and verify that its stable modes for the selected positive coefficients agree with a numerical transient. Constant uptake can drive a trajectory outside the admissible domain ($C_j < 0$); define a stopping event rather than hiding that failure by clipping concentrations.

A bulk trace alone generally cannot determine every local state, transfer coefficient, and uptake. Compare candidate models with a second spatial observation or another justified perturbation; a lower fit residual is not a unique mechanism result. The [MIT OCW 10.442 Spring 2005 calendar](https://ocw.mit.edu/courses/10-442-biochemical-engineering-spring-2005/pages/calendar/) design/mass-transfer/scale-up/scale-down strands are link-only scope comparators. All derivations and tasks are original and AI-assisted. CFD, spatially resolved tissue metabolism, validated exposure limits and actual process design remain outside this model. The course remains partial and unreviewed.
