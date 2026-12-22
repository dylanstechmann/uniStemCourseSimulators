# Oxygen delivery: arterial content, the Fick principle and extraction

Every tissue's oxygen supply is the product of how much oxygen each liter of blood carries and how many liters reach it. That product, together with how much the tissue removes, explains why anemia, low cardiac output, and lung disease each threaten tissues in different ways, and why the body has several ways to compensate. The same mass balance underlies how cardiac output was first measured. This lesson computes oxygen content, cardiac output by the Fick principle, delivery, and extraction from synthetic values.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate arterial and venous oxygen content from hemoglobin, saturation and partial pressure.
2. Apply the Fick principle to compute cardiac output, oxygen delivery and the extraction ratio.
3. Predict how anemia and changes in cardiac output alter delivery and extraction, and which compensations are available.

## Oxygen content

Blood carries oxygen in two forms: chemically bound to hemoglobin and physically dissolved in plasma. Each gram of fully saturated hemoglobin binds about $1.34\;\mathrm{mL}$ of $\mathrm{O}_2$, and plasma dissolves about $0.003\;\mathrm{mL}$ per deciliter per $\mathrm{mmHg}$ of partial pressure (Henry's law). Total oxygen content $C_{\mathrm{O}_2}$ (in $\mathrm{mL\;\mathrm{O}_2/dL}$ blood) is therefore

$$
C_{\mathrm{O}_2} = 1.34\,\mathrm{Hb}\,S_{\mathrm{O}_2} + 0.003\,P_{\mathrm{O}_2},
$$

with hemoglobin concentration $\mathrm{Hb}$ in $\mathrm{g/dL}$, fractional oxyhemoglobin saturation $S_{\mathrm{O}_2} \in [0, 1]$, and partial pressure $P_{\mathrm{O}_2}$ in $\mathrm{mmHg}$. For synthetic arterial blood with $\mathrm{Hb} = 15\;\mathrm{g/dL}$, $S_a = 0.98$, and $P_a = 100\;\mathrm{mmHg}$:

$$
\begin{aligned}
C_a &= (1.34)(15)(0.98) + (0.003)(100) = 19.70 + 0.30 = 20.0\;\mathrm{mL/dL} = 200\;\mathrm{mL/L}, \\
\frac{C_{a,\mathrm{dissolved}}}{C_a} &= \frac{0.30}{20.0} = 0.015 \quad (1.5\%).
\end{aligned}
$$

Dissolved oxygen contributes only $1.5\%$ of the total: content depends on hemoglobin and saturation far more than on partial pressure once hemoglobin is nearly saturated. That is why breathing extra oxygen raises the content of normal arterial blood very little.

## The Fick principle

Steady-state mass conservation across the lungs or across the whole systemic circulation states that whole-body oxygen uptake $\dot{V}_{\mathrm{O}_2}$ equals cardiac output $\dot{Q}$ multiplied by the arteriovenous oxygen content difference $(C_a - C_v)$:

$$
\dot{V}_{\mathrm{O}_2} = \dot{Q}\,(C_a - C_v) \implies \dot{Q} = \frac{\dot{V}_{\mathrm{O}_2}}{C_a - C_v}.
$$

Measure any three quantities and the fourth follows. With mixed-venous $S_v = 0.75$ and $P_v = 40\;\mathrm{mmHg}$ at $\mathrm{Hb} = 15\;\mathrm{g/dL}$, and whole-body uptake $\dot{V}_{\mathrm{O}_2} = 250\;\mathrm{mL/min}$:

$$
\begin{aligned}
C_v &= (1.34)(15)(0.75) + (0.003)(40) = 15.08 + 0.12 = 15.20\;\mathrm{mL/dL}, \\
C_a - C_v &= 20.00 - 15.20 = 4.80\;\mathrm{mL/dL} = 48.0\;\mathrm{mL/L}, \\
\dot{Q} &= \frac{250\;\mathrm{mL/min}}{48.0\;\mathrm{mL/L}} = 5.21\;\mathrm{L/min}.
\end{aligned}
$$

Always convert $\mathrm{mL/dL}$ to $\mathrm{mL/L}$ (multiplying by $10$) when expressing $\dot{Q}$ in $\mathrm{L/min}$ and $\dot{V}_{\mathrm{O}_2}$ in $\mathrm{mL/min}$.

## Delivery and extraction

Systemic **oxygen delivery** $D_{\mathrm{O}_2}$ is the rate at which oxygen enters the arterial tree, and the **extraction ratio** ($\mathrm{O_2ER}$) is the fraction of delivered oxygen consumed by tissues:

$$
\begin{aligned}
D_{\mathrm{O}_2} &= \dot{Q}\,C_a = (5.21\;\mathrm{L/min})(200\;\mathrm{mL/L}) = 1041\;\mathrm{mL/min}, \\
\mathrm{O_2ER} &= \frac{\dot{V}_{\mathrm{O}_2}}{D_{\mathrm{O}_2}} = \frac{\dot{Q}\,(C_a - C_v)}{\dot{Q}\,C_a} = \frac{C_a - C_v}{C_a} = \frac{250}{1041} \approx 0.24.
\end{aligned}
$$

At rest the body uses about a quarter of what is delivered, leaving substantial extraction reserve. Extraction varies widely between organs: the myocardium extracts a large fraction even at rest and therefore depends heavily on raising flow when demand rises, whereas the kidney extracts little relative to its large flow.

## Perturbations and compensation

**Anemia.** Lowering hemoglobin to $\mathrm{Hb} = 10\;\mathrm{g/dL}$ at the same $S_a = 0.98$ and $P_a = 100\;\mathrm{mmHg}$ cuts arterial content directly:

$$
\begin{aligned}
C_a' &= (1.34)(10)(0.98) + (0.003)(100) = 13.13 + 0.30 = 13.43\;\mathrm{mL/dL} \approx 13.4\;\mathrm{mL/dL}, \\
\text{Fixed }\dot{Q} = 5.21\;\mathrm{L/min}:&\quad \mathrm{O_2ER}' = \frac{250}{(5.21)(134.3)} \approx 0.36, \\
\text{Fixed }\mathrm{O_2ER} = 0.24:&\quad \dot{Q}' = \frac{250}{(0.24)(134.3)} \approx 7.7\;\mathrm{L/min}.
\end{aligned}
$$

In practice the body uses both pathways: cardiac output rises and tissues extract a larger fraction, lowering mixed-venous saturation.

**Low cardiac output.** Delivery $D_{\mathrm{O}_2} = \dot{Q}\,C_a$ falls in proportion to flow; tissues compensate by raising extraction until venous oxygen partial pressure falls too low to drive diffusion into cells. A falling mixed-venous saturation signals that delivery is not keeping up with demand.

**Low saturation** (for example, at altitude or with lung disease) lowers $C_a$ directly. Over days, the kidney's erythropoietin response raises hemoglobin concentration.

During exercise, uptake can rise more than tenfold in trained people through both higher cardiac output and higher extraction by working muscle. Expressing maximal uptake via the Fick identity isolates the two physiological ceilings:

$$
\dot{V}_{\mathrm{O}_2,\max} = \dot{Q}_{\max}\,(C_a - C_v)_{\max} = \dot{Q}_{\max}\,C_a\,\mathrm{O_2ER}_{\max}.
$$

The maximum, $\dot{V}_{\mathrm{O}_2,\max}$, declines with age on average, and this factorization shows the two places such a decline can come from: maximal flow $\dot{Q}_{\max}$ and maximal extraction $(C_a - C_v)_{\max}$.

## Common mistakes

- Treating dissolved oxygen as a major part of arterial content, when it is about $1.5\%$ at a normal partial pressure.
- Using blood from one peripheral vein as mixed-venous blood in the direct Fick method.
- Mixing units, for example content in $\mathrm{mL/dL}$ with flow in $\mathrm{L/min}$, without converting by a factor of $10$.
- Confusing delivery $D_{\mathrm{O}_2}$ with uptake $\dot{V}_{\mathrm{O}_2}$, or the extraction ratio $\mathrm{O_2ER}$ with hemoglobin saturation $S_{\mathrm{O}_2}$.
- Applying the steady-state Fick equation during a rapid change in workload.
- Assuming that normal arterial saturation guarantees adequate delivery, when hemoglobin and cardiac output matter just as much.

## Worked example

**Problem.** During synthetic hard exercise, whole-body uptake rises to $\dot{V}_{\mathrm{O}_2} = 1500\;\mathrm{mL/min}$. Arterial content stays at $C_a = 20.0\;\mathrm{mL/dL}$, and mixed-venous saturation falls to $S_v = 0.4$ with $P_v = 25\;\mathrm{mmHg}$ (at $\mathrm{Hb} = 15\;\mathrm{g/dL}$). Estimate cardiac output and extraction.

**Step 1: venous content and arteriovenous difference.**

$$
\begin{aligned}
C_v &= (1.34)(15)(0.4) + (0.003)(25) = 8.04 + 0.075 \approx 8.12\;\mathrm{mL/dL}, \\
C_a - C_v &= 20.00 - 8.12 = 11.88\;\mathrm{mL/dL} = 118.8\;\mathrm{mL/L}.
\end{aligned}
$$

**Step 2: Fick cardiac output and extraction ratio.**

$$
\begin{aligned}
\dot{Q} &= \frac{\dot{V}_{\mathrm{O}_2}}{C_a - C_v} = \frac{1500\;\mathrm{mL/min}}{118.8\;\mathrm{mL/L}} \approx 12.6\;\mathrm{L/min}, \\
\mathrm{O_2ER} &= \frac{\dot{V}_{\mathrm{O}_2}}{\dot{Q}\,C_a} = \frac{1500}{(12.6)(200)} \approx 0.59.
\end{aligned}
$$

Uptake rose $6$-fold ($1500/250 = 6.0$), delivered by a $2.4$-fold rise in flow ($12.6/5.21 \approx 2.4$) and a $2.5$-fold rise in extraction ($0.59/0.24 \approx 2.5$). Both factors have upper limits, which together set the maximum uptake.

**Step 3: how this is measured.** The direct Fick method requires a measured oxygen uptake (from expired gas), an arterial sample, and a true mixed-venous sample from the pulmonary artery, because venous blood from different organs differs in content. That invasiveness is why indirect methods are common, and why each method's assumptions are reported with its numbers. The calculation itself is only as good as the steady state it assumes: during a rapid change in workload, uptake measured at the mouth lags what the muscles are using.

## Limits of this lesson

All values are synthetic and round. The constant $1.34\;\mathrm{mL/g}$ is a commonly used approximation (values from $1.31$ to $1.39$ appear), carbon monoxide and abnormal hemoglobins are ignored, and the whole-body Fick estimate assumes a steady state and well-mixed venous blood.
