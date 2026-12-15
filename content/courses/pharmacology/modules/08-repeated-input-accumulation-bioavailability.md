# Intermittent Superposition, Accumulation Ratio, and First-Order Absorption

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Linear Superposition of Periodic Impulses

By linearity of the one-compartment ODE $V dC/dt = -CL\,C$, injecting identical synthetic impulses $M_0$ ($C_0 = M_0/V$) at uniform interval $\Delta t$ superposes geometric decay series. Immediately after the $n$-th impulse, peak concentration is:

$$C_{\max,n} = C_0 \sum_{j=0}^{n-1} e^{-j k_e \Delta t} = C_0\,\frac{1 - e^{-n k_e \Delta t}}{1 - e^{-k_e \Delta t}}.$$

As $n \to \infty$, the periodic steady-state peak, trough, and accumulation ratio $R_{\text{acc}}$ converge to:

$$C_{\text{ss,max}} = \frac{C_0}{1 - e^{-k_e \Delta t}}, \qquad C_{\text{ss,min}} = \frac{C_0 e^{-k_e \Delta t}}{1 - e^{-k_e \Delta t}}, \qquad R_{\text{acc}} = \frac{1}{1 - e^{-k_e \Delta t}}.$$

Notice that $C_{\text{ss,max}} - C_{\text{ss,min}} = C_0$ at steady state because mass eliminated during one interval $\Delta t$ exactly equals the injected impulse $M_0$. Meanwhile, time-averaged steady-state concentration depends only on average input rate: $\bar{C}_{\text{ss}} = \frac{M_0}{CL\,\Delta t}$.

## 2. Two-Step First-Order Absorption: The Bateman Function

When an external input reservoir initially holds transferable mass $F M_0$ (where $F \in (0, 1]$ represents fractional delivery into the central chamber) and transfers at first-order rate $k_a \neq k_e$, coupled ODEs $dA_{\text{in}}/dt = -k_a A_{\text{in}}$ and $V dC/dt = k_a A_{\text{in}} - CL\,C$ integrate to:

$$C(t) = \frac{F M_0 k_a}{V(k_a - k_e)}\left(e^{-k_e t} - e^{-k_a t}\right).$$

Setting $dC/dt = 0$ locates peak concentration time $t_{\max}$ and peak height $C_{\max}$:

$$t_{\max} = \frac{\ln(k_a / k_e)}{k_a - k_e}, \qquad C_{\max} = \frac{F M_0}{V}\,e^{-k_e t_{\max}}.$$

Total exposure still obeys mass conservation: $\text{AUC}_{0\to\infty} = \frac{F M_0}{CL}$.

## 3. Worked Example: Periodic Accumulation and Absorption Peak

Consider a synthetic chamber ($V = 20.0\text{ L}, CL = 2.3105\text{ L/h} \implies t_{1/2} = 6.0\text{ h}, k_e = 0.11552\text{ h}^{-1}$) receiving repeated impulses $M_0 = 40.0\text{ mg}$ ($C_0 = 2.0\text{ mg/L}$) every $\Delta t = 6.0\text{ h}$. Because $e^{-k_e \Delta t} = 0.50$, the accumulation ratio is $R_{\text{acc}} = 1/(1 - 0.50) = 2.0$, yielding $C_{\text{ss,max}} = 4.0\text{ mg/L}$, $C_{\text{ss,min}} = 2.0\text{ mg/L}$, and $\bar{C}_{\text{ss}} = 40.0 / (2.3105 \times 6.0) = 2.885\text{ mg/L}$.

Separately, for a first-order reservoir ($F = 0.75, M_0 = 80.0\text{ mg}, V = 20.0\text{ L}, k_a = 0.90\text{ h}^{-1}, k_e = 0.15\text{ h}^{-1}$), peak time and peak concentration are:

$$t_{\max} = \frac{\ln(0.90 / 0.15)}{0.90 - 0.15} = \frac{\ln(6)}{0.75} = 2.389\text{ h}, \qquad C_{\max} = \frac{0.75(80.0)}{20.0} e^{-0.15(2.389)} = 3.0(0.6988) = 2.096\text{ mg/L}.$$

## 4. Model Assumptions and Scope Boundaries

Superposition and Bateman equations assume linear first-order kinetics, instantaneous central mixing, and invariant $F, k_a, k_e$. All scenarios model abstract synthetic reservoirs and exclude clinical schedules.
