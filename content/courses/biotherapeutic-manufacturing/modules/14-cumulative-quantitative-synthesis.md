# Cumulative Quantitative Synthesis: End-to-End Bioprocess Mass, Buffer, and Quality Conservation

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational manufacturing claims.

## 1. End-to-End Bioprocess Conservation Chain

Synthesizing a full biotherapeutic train requires enforcing mass, volume, and impurity conservation across every unit boundary:

$$M_{\text{harv}} = 10^{-6}\,V_{\text{br}}\,\bar{q}_p\,\text{IVCD} \quad [\text{kg}], \qquad M_{\text{purified}} = M_{\text{harv}}\,\prod_{k=1}^{m} Y_k.$$

Downstream sizing links directly to post-clarification load $M_{\text{cap}} = M_{\text{harv}}\,Y_{\text{cent}}\,Y_{\text{depth}}$, setting capture cycle count $N_{\text{cyc}} = M_{\text{cap}} / (\text{DBC}\,V_{\text{col}})$ and aggregate aqueous buffer budget $V_{\text{buf}} = N_{\text{cyc}}\,n_{\text{CV}}\,V_{\text{col}} + N_D\,V_{\text{ret}}$. Simultaneously, solute washout $C_{\text{salt}} = C_0 e^{-N_D(1 - \sigma_s)}$ and impurity reduction $\text{HCP}_{\text{out}} = \text{HCP}_{\text{in}} / (CF_{\text{cap}}\,CF_{\text{pol}})$ track purity.

## 2. Asymptotic Physical Limit Checks

Before trusting any numerical spreadsheet or simulation, verify limiting physical regimes:
- **Zero diafiltration ($N_D \to 0$) or impermeable solute ($\sigma_s \to 1$):** $C_{\text{salt}}/C_0 = e^{-N_D(1 - \sigma_s)} \to 1$ (zero washout).
- **Infinite centrifuge area ($\Sigma \to \infty$):** $Q/\Sigma \to 0$ and $Y_{\text{cent}} = e^{-k_c Q/\Sigma} \to 1$ (complete laminar settling).
- **Zero chromatographic velocity ($u \to 0$):** Van Deemter $H = A + B/u + C u \to \infty$ due to axial diffusion $B/u$ broadening.
- **High concentration limit ($K_L C \to \infty$):** Langmuir capacity saturates smoothly at $q \to q_{\max}$.

## 3. Lumped Uncertainty Propagation

When chaining independent multiplicative yields $Y_{\text{tot}} = \prod Y_k$ with relative uncertainties $\sigma_{Y_k}/Y_k$, first-order fractional variance sums in quadrature:

$$\left(\frac{\sigma_{Y_{\text{tot}}}}{Y_{\text{tot}}}\right)^2 \approx \sum_{k=1}^{m} \left(\frac{\sigma_{Y_k}}{Y_k}\right)^2.$$

## 4. Worked Example: End-to-End Synthetic Train Conservation Audit

Consider a $1600\text{ L}$ bioreactor with $\text{IVCD} = 4000 \times 10^6\text{ cells}\cdot\text{h/mL}$ and $\bar{q}_p = 1.25\text{ pg}/(\text{cell}\cdot\text{h})$, followed by five steps with yields $[0.95, 0.96, 0.90, 0.92, 0.97]$, capture $\text{DBC} = 45.0\text{ g/L}$ on $V_{\text{col}} = 35.0\text{ L}$ ($n_{\text{CV}} = 24.0$), and TFF ($V_{\text{ret}} = 80.0\text{ L}$, $N_D = 7.5$, $\sigma_s = 0.04$, $C_0 = 150\text{ mM}$):

1. **Harvest and purified mass:** $C_{\text{titer}} = 10^{-3}(1.25)(4000) = 5.00\text{ g/L}$, $M_{\text{harv}} = 8.00\text{ kg}$, $Y_{\text{tot}} = 0.7322$, giving $M_{\text{purified}} = 5.858\text{ kg}$.
2. **Capture load and buffers:** $M_{\text{cap}} = 8000 \times 0.95 \times 0.96 = 7296\text{ g}$, $N_{\text{cyc}} = 7296 / (45.0 \times 35.0) = 4.632$, and $V_{\text{buf}} = 4.632(24.0)(35.0) + 7.5(80.0) = 4491\text{ L}$.
3. **Residual salt:** $C_{\text{salt}} = 150\,e^{-7.5(0.96)} = 0.1120\text{ mM}$.

## 5. Model Assumptions and Scope Boundaries

End-to-end algebraic chaining omits hold-time stability degradation and nonlinear recycle coupling; all values are synthetic pedagogical models with no clinical or commercial manufacturing claims.
