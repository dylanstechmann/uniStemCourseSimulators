# Parallel gas exchange: mix oxygen content before pressure

Ventilation supplies gas to parallel exchange units while perfusion carries blood through them. Different units can return end-capillary blood at distinct oxygen contents, and their blood flows determine the mixed arterial output. This reading extends [respiratory mechanics](11-respiratory-mechanics-and-gas-exchange.md), [oxygen content/Fick balance](05-oxygen-delivery-and-the-fick-principle.md), and [pressure/flow](10-hemodynamics-pressure-flow-resistance-compliance.md). All curves, pressures, and flows here are invented mathematical inputs, not measured blood values or health targets.

## The conserved quantity in blood mixing

When two blood streams with volumetric flows $Q_1, Q_2$ and total oxygen contents $C_1, C_2$ merge without accumulation or loss, oxygen mass flux (amount per time) is conserved, yielding the flow-weighted mixed arterial content $C_a$:

$$
Q_1 C_1 + Q_2 C_2 = (Q_1 + Q_2)\,C_a \implies C_a = \frac{Q_1 C_1 + Q_2 C_2}{Q_1 + Q_2}.
$$

Express content in $\mathrm{mL\;\mathrm{O}_2/L}$ blood and flow in $\mathrm{L/min}$ under consistent gas-volume reference conditions so that each product $Q_k C_k$ has units of $\mathrm{mL\;\mathrm{O}_2/min}$. Whenever blood oxygen content $C(P)$ is a nonlinear function of partial pressure $P$, averaging partial pressures directly does *not* conserve oxygen mass flux. This reflects nonlinear hemoglobin binding in liquid blood mixing rather than rejecting ideal-gas mixture laws.

Ventilation–perfusion heterogeneity produces uneven unit contents, yet a single measured mixed arterial content $C_a$ cannot uniquely determine each unit's ventilation, perfusion, and diffusion parameters. General physiological context is supported by link-only [OpenStax A&P 2e gas exchange](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange). The nonlinear curve below is an original simplified teaching relation.

## A stipulated nonlinear content curve

Stipulate a saturating Hill-type oxygen content curve $C(P)$ with capacity $C_{\max} > 0$ and half-saturation pressure $K > 0$ (omitting dissolved oxygen and not fitted to human blood). Under uniform binding conditions across all streams, inverting $C(P)$ on $0 < C < C_{\max}$ yields the equivalent partial pressure $P_{\mathrm{eq}} = C^{-1}(C_a)$:

$$
\begin{aligned}
C(P) &= \frac{C_{\max}\,P^2}{K^2 + P^2}, \qquad P(C) = K\sqrt{\frac{C}{C_{\max} - C}} \quad (0 < C < C_{\max}), \\
P_{\mathrm{eq}} &= C^{-1}\!\left(\frac{Q_1 C(P_1) + Q_2 C(P_2)}{Q_1 + Q_2}\right) \neq \frac{Q_1 P_1 + Q_2 P_2}{Q_1 + Q_2} \qquad (\text{noncommutation}).
\end{aligned}
$$

Always conserve content first and invert $C^{-1}(C_a)$ afterward; flow-averaging partial pressures answers a physically different question. If temperature, $\mathrm{pH}$, or binding capacity differed among streams, one shared inverse curve would not apply. As $C \to C_{\max}^-$, $dP/dC \to \infty$ makes the inverse acutely sensitive, and any observation $C \ge C_{\max}$ has no admissible finite pressure under this curve—challenging the supplied model/data pairing rather than justifying taking the square root of a negative number.

## Worked parallel-unit balance

Take $C_{\max} = 200\;\mathrm{mL/L}$, $K = 30$ pressure units, unit pressures $P_1 = 90$ and $P_2 = 30$, and flows $Q_1 = 3\;\mathrm{L/min}$ and $Q_2 = 2\;\mathrm{L/min}$ ($Q_{\mathrm{total}} = 5\;\mathrm{L/min}$):

$$
\begin{aligned}
C_1 &= 200\,\frac{90^2}{30^2 + 90^2} = 180\;\mathrm{mL/L}, \qquad C_2 = 200\,\frac{30^2}{30^2 + 30^2} = 100\;\mathrm{mL/L}, \\
C_a &= \frac{(3)(180) + (2)(100)}{3 + 2} = \frac{540 + 200}{5} = 148\;\mathrm{mL/L}, \\
P_{\mathrm{eq}} &= 30\sqrt{\frac{148}{200 - 148}} = 30\sqrt{\frac{148}{52}} \approx 50.61164 \;\neq\; \bar{P}_Q = \frac{3(90) + 2(30)}{5} = 66.
\end{aligned}
$$

Direct flow-weighted pressure averaging gives $66$, which maps to $C(66) \approx 165.8\;\mathrm{mL/L} \neq 148\;\mathrm{mL/L}$ and violates oxygen conservation.

With stipulated common mixed-venous content $C_v = 60\;\mathrm{mL/L}$ at steady storage, whole-body oxygen delivery, uptake, and extraction ratio satisfy

$$
\begin{aligned}
D_{\mathrm{O}_2} &= Q_{\mathrm{total}}\,C_a = (5)(148) = 740\;\mathrm{mL/min}, \\
\dot{V}_{\mathrm{O}_2} &= Q_{\mathrm{total}}(C_a - C_v) = 5(148 - 60) = 440\;\mathrm{mL/min} = 3(180 - 60) + 2(100 - 60), \\
\mathrm{O_2ER} &= \frac{\dot{V}_{\mathrm{O}_2}}{D_{\mathrm{O}_2}} = \frac{440}{740} = \frac{22}{37} \approx 0.595.
\end{aligned}
$$

Delivery, uptake, and extraction fraction are distinct quantities: knowing $C_a$ alone never determines flow-dependent delivery or uptake.

## Compare flow boundary conditions

What happens when perfusion shifts depends critically on which hydraulic boundary condition is held fixed:

$$
\begin{aligned}
\text{Fixed }Q_{\mathrm{total}} = 5\;\mathrm{L/min}\;(Q_1 = 4,\; Q_2 = 1):&\quad C_a' = \frac{4(180) + 1(100)}{5} = 164\;\mathrm{mL/L}, \quad D_{\mathrm{O}_2}' = 820\;\mathrm{mL/min}, \\
\text{Fixed }\Delta P\;(Q_k = \Delta P / R_k):&\quad R_2 \uparrow \;\implies\; Q_2 \downarrow,\;\; Q_{\mathrm{total}} \downarrow,\;\; C_a \uparrow,\;\; \text{yet } D_{\mathrm{O}_2} = Q_1 C_1 + Q_2 C_2 \downarrow.
\end{aligned}
$$

Redistributing a *fixed* $5\;\mathrm{L/min}$ total flow toward the better-oxygenated unit raises both $C_a$ and delivery (a controlled mixing thought experiment; in vivo changing $Q_k$ also shifts local $\dot{V}/\dot{Q}$ and unit content). By contrast, holding driving pressure $\Delta P$ fixed while raising resistance $R_2$ reduces total flow $Q_{\mathrm{total}}$: mixed arterial content $C_a$ can *rise* even as total oxygen delivery $D_{\mathrm{O}_2}$ *falls*. The [parallel-flow assignment](../assignments/coursework-02-gas-flow-and-evidence.md) works out both cases and requires identifying the held boundary before interpreting a perturbation.

## An equivalent bypass parameter is not a unique mechanism

An alternative two-stream representation mixes well-oxygenated end-capillary blood ($C_{\mathrm{cap}}$) with unoxygenated venous-return blood ($C_v$) in flow fractions $(1 - q)$ and $q$:

$$
C_a = (1 - q)\,C_{\mathrm{cap}} + q\,C_v \implies q = \frac{C_{\mathrm{cap}} - C_a}{C_{\mathrm{cap}} - C_v} \qquad (C_{\mathrm{cap}} \neq C_v).
$$

Applying $C_{\mathrm{cap}} = 180$ and $C_v = 60\;\mathrm{mL/L}$ to our worked mixed content $C_a = 148\;\mathrm{mL/L}$ gives

$$
q = \frac{180 - 148}{180 - 60} = \frac{32}{120} = \frac{4}{15} \approx 0.267, \qquad 0 \le q \le 1.
$$

This equivalent bypass fraction reproduces the exact same arterial content $C_a = 148\;\mathrm{mL/L}$ even though neither original parallel unit was an anatomical shunt. Multiple heterogeneous exchange profiles generate identical $C_a$. Always check admissibility ($0 \le q \le 1$, with $C_a$ lying between the endpoint contents): if $C_{\mathrm{cap}} = C_v$, $q$ is unidentifiable, and $q \notin [0, 1]$ rejects the proposed mixture model/input pairing rather than diagnosing any disease or treatment response.

## Rehearsal and evidence

For rehearsal, take $C_{\max} = 180\;\mathrm{mL/L}$, $K = 20$, $P_1 = 60$, $P_2 = 20$, $Q_1 = 2\;\mathrm{L/min}$, $Q_2 = 1\;\mathrm{L/min}$, and common $C_v = 54\;\mathrm{mL/L}$. Compute both unit contents, $C_a$, $P_{\mathrm{eq}}$, delivery, uptake, and extraction ratio; compare $P_{\mathrm{eq}}$ against flow-weighted pressure $\bar{P}_Q$, keeping full precision and labeling every ratio's numerator and denominator.

A defensible analysis must state the shared content curve, steady storage assumption, held flow boundary condition, and measured endpoints; separating ventilation, diffusion, perfusion, and anatomical bypass mechanisms always requires additional independent evidence. [MIT OCW HST.542J Organ Transport Systems Spring 2004 calendar](https://ocw.mit.edu/courses/hst-542j-quantitative-physiology-organ-transport-systems-spring-2004/pages/calendar/) is a link-only respiratory/integration scope comparator. The explanation, curve, inputs, and tasks are original and developed with substantial AI assistance; no source problem, figure, or measured data was imported. Qualified review and measured workload remain open, and the course remains partial and unreviewed.
