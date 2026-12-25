# Circuit-Design Uncertainty Budgets, Metrology Calibration (MEFL/RPU) & Sensitivity Propagation

## Learning aims

Quantitative synthetic biology fails to scale into predictive engineering whenever fluorescence measurements remain trapped in instrument-specific "arbitrary units" (a.u.) or whenever designers quote nominal transfer-curve numbers without uncertainty bounds. Drawing on measurement-science principles aligned with national bio-metrology frameworks (such as NIST reference calibration concepts), reliable circuit characterization converts raw optical readings into background-subtracted **Relative Promoter Units ($\mathrm{RPU}$)** or calibrated **Molecules of Equivalent Fluorescein ($\mathrm{MEFL}$)** and compiles formal **uncertainty budgets** separating random repeatability (Type A) from systematic calibration error (Type B). In this module we derive RPU and MEFL calibration equations, apply first-order Taylor variance propagation (Root-Sum-of-Squares, RSS) across multiplicative and nonlinear Hill circuit models, identify dominant variance bottlenecks, and construct guard-band design margins.

## Quantitative bio-metrology: background subtraction, RPU, and MEFL

Raw fluorescence readings from a flow cytometer or microplate reader depend arbitrarily on laser power, photomultiplier gain, optical filter bandwidth, and cell size. Two complementary calibration standards restore cross-laboratory comparability:
1. **Relative Promoter Units ($\mathrm{RPU}$):** Normalizes a test circuit's background-subtracted steady-state reporter signal $(F_{\mathrm{sample}} - F_{\mathrm{auto}})$ against an identical host carrying a standard constitutive reference promoter $(F_{\mathrm{ref}} - F_{\mathrm{auto}})$ measured in the same run:

$$\mathrm{RPU} = \frac{F_{\mathrm{sample}} - F_{\mathrm{auto}}}{F_{\mathrm{ref}} - F_{\mathrm{auto}}},$$

   where $F_{\mathrm{auto}}$ is the cellular autofluorescence of a reporter-free control strain. Failing to subtract $F_{\mathrm{auto}}$ artificially inflates apparent basal leakiness $y_{\min}$ and depresses measured dynamic range!
2. **Molecules of Equivalent Fluorescein ($\mathrm{MEFL}$):** Uses rainbow calibration beads carrying known fluorophore-equivalent molecule counts per bead to establish an absolute instrument gain slope $C_{\mathrm{bead}}$ ($\mathrm{MEFL / a.u.}$) or conversion factor $C_{\mathrm{MEFL/RPU}}$ ($\mathrm{MEFL / RPU}$):

$$\mathrm{MEFL}_{\mathrm{sample}} = C_{\mathrm{bead}}\big(F_{\mathrm{sample}} - F_{\mathrm{auto}}\big) = C_{\mathrm{MEFL/RPU}} \cdot \mathrm{RPU}.$$

## Derivation: Type A/B uncertainty budgets and first-order Taylor RSS propagation

### 1. Separating Type A repeatability from Type B systematic uncertainty

Following the Guide to the Expression of Uncertainty in Measurement (GUM), total standard uncertainty $u_c$ combines two independent categories in quadrature:
- **Type A uncertainty ($u_A$):** Evaluated statistically from $n_{\mathrm{rep}}$ independent biological or experimental replicates with sample standard deviation $s_{\mathrm{rep}}$:

$$u_A = \frac{s_{\mathrm{rep}}}{\sqrt{n_{\mathrm{rep}}}}.$$

- **Type B uncertainty ($u_B$):** Evaluated from non-replicate information such as calibration bead lot tolerance, pipetting bias, or reference-promoter drift (for a uniform half-width tolerance $\pm a$, $u_B = a / \sqrt{3}$).

Assuming Type A and Type B errors are uncorrelated, combined standard uncertainty and $95\%$ expanded coverage uncertainty ($k_p = 2$) are:

$$\begin{aligned}
u_c &= \sqrt{u_A^2 + u_B^2}, \\
U_{95\%} &= 2\,u_c.
\end{aligned}$$

Notice a vital experimental-design insight: if systematic calibration uncertainty dominates ($u_B \gg u_A$), running $100$ extra plate-reader replicates shrinks $u_A \to 0$ yet leaves $u_c \ge u_B$ virtually unchanged!

### 2. First-order Taylor (RSS) variance propagation and fractional variance shares

Suppose a derived circuit performance metric $Y = f(\theta_1, \theta_2, \dots, \theta_p)$ depends on $p$ mutually independent measured or modeled inputs $\theta_i$ with standard uncertainties $u_i$. Expanding $f$ to first order around the nominal operating point gives the **combined variance** and **fractional variance contribution** $w_i$ of each input:

$$\begin{aligned}
u_c^2(Y) &= \sum_{i=1}^p \left(\frac{\partial f}{\partial \theta_i}\right)^2 u_i^2, \\
w_i &= \frac{\left(\partial f / \partial \theta_i\right)^2 u_i^2}{u_c^2(Y)}, \qquad \sum_{i=1}^p w_i = 1.
\end{aligned}$$

For any **power-law or ratio metric** $Y = A\,\theta_1^{a_1} \theta_2^{a_2} \cdots \theta_p^{a_p}$ (such as dynamic range $\mathrm{DR} = y_{\max} / y_{\min}$ or PoPS/RIPS steady-state protein $P_{\mathrm{ss}} \propto N_c \Phi_P k_{\mathrm{RBS}} / (\gamma_m \gamma_p)$), logarithmic differentiation simplifies propagation into dimensionless **relative standard uncertainties** $r_i = u_i / |\theta_i|$:

$$r_c(Y) = \frac{u_c(Y)}{|Y|} = \sqrt{\sum_{i=1}^p a_i^2\,r_i^2}.$$

Now apply logarithmic sensitivities directly to the ideal dimeric Hill repressor transfer function $y = \frac{V_{\max} K^2}{K^2 + R^2}$ with independent relative uncertainties $(r_V, r_K, r_R)$:

$$\begin{aligned}
\frac{\partial \ln y}{\partial \ln V_{\max}} &= 1, \\
\frac{\partial \ln y}{\partial \ln K} &= \frac{2 R^2}{K^2 + R^2} = 2\,\theta_{\mathrm{occ}}, \\
\frac{\partial \ln y}{\partial \ln R} &= -\frac{2 R^2}{K^2 + R^2} = -2\,\theta_{\mathrm{occ}}, \\
r_c(y) &= \sqrt{r_V^2 + \big(2\,\theta_{\mathrm{occ}}\big)^2\big(r_K^2 + r_R^2\big)}.
\end{aligned}$$

Look at how sensitivity shifts across the dose-response curve:
- At $R \ll K$ ($\theta_{\mathrm{occ}} \to 0$, unrepressed plateau), output uncertainty equals $r_V$ alone!
- At the midpoint $R = K$ ($\theta_{\mathrm{occ}} = 0.50$, so $2\,\theta_{\mathrm{occ}} = 1.0$), $V_{\max}$, $K$, and $R$ enter with equal unit weight: $r_c(y) = \sqrt{r_V^2 + r_K^2 + r_R^2}$!
- At deep repression $R \gg K$ ($\theta_{\mathrm{occ}} \to 1$, so $2\,\theta_{\mathrm{occ}} \to 2.0$), relative errors in $K$ and $R$ are **amplified $2\times$ in amplitude ($4\times$ in variance!)** by dimeric cooperativity!

### 3. Worst-case linear stack versus RSS quadrature guard-banding

Compare the conservative **worst-case linear bound** $u_{\mathrm{wc}} = \sum_i |\partial f / \partial \theta_i|\,u_i$ (which assumes every error pushes simultaneously in the worst direction) against statistical **RSS quadrature** $u_c = \sqrt{\sum_i (\partial f / \partial \theta_i)^2 u_i^2}$. To ensure a circuit meets a lower specification limit (for instance $\mathrm{DR} \ge \mathrm{DR}_{\mathrm{spec}} = 25.0$) despite uncertainty $u_c$, engineers apply a $k_p$-sigma **guard band**: $\mathrm{DR}_{\mathrm{nominal}} \ge \mathrm{DR}_{\mathrm{spec}} + k_p\,u_c(\mathrm{DR})$.

## Fully worked example

1. **Background-subtracted RPU and MEFL calibration:**
   A synthetic promoter yields raw fluorescence $F_{\mathrm{sample}} = 5{,}200\ \mathrm{a.u.}$, reference promoter yields $F_{\mathrm{ref}} = 2{,}700\ \mathrm{a.u.}$, and empty-chassis autofluorescence is $F_{\mathrm{auto}} = 200\ \mathrm{a.u.}$, with bead calibration factor $C_{\mathrm{MEFL/RPU}} = 1{,}000\ \mathrm{MEFL/RPU}$:

$$\begin{aligned}
\mathrm{RPU} &= \frac{5{,}200 - 200}{2{,}700 - 200} = \frac{5{,}000}{2{,}500} = 2.000\ \mathrm{RPU}, \\
\mathrm{MEFL} &= 2.000 \times 1{,}000 = 2{,}000\ \mathrm{MEFL}.
\end{aligned}$$

   Omitting autofluorescence subtraction would yield $5{,}200 / 2{,}700 = 1.926\ \mathrm{RPU}$—a $-3.7\%$ bias that grows far worse near basal leakage $y_{\min}$!

2. **Dynamic-range uncertainty budget ($\mathrm{DR} = y_{\max} / y_{\min}$):**
   Measured $y_{\max} = 100.0 \pm 3.0\ \mathrm{RPU}$ ($r_{\max} = 0.030$) and $y_{\min} = 2.00 \pm 0.20\ \mathrm{RPU}$ ($r_{\min} = 0.100$), giving nominal $\mathrm{DR} = 50.0$:

$$\begin{aligned}
r_c(\mathrm{DR}) &= \sqrt{0.030^2 + 0.100^2} = \sqrt{0.0009 + 0.0100} = \sqrt{0.0109} = 0.1044\ (10.44\%), \\
u_c(\mathrm{DR}) &= 50.0 \times 0.1044 = 5.220\text{-fold}, \\
w_{\min} &= \frac{0.0100}{0.0109} = 0.9174\ (91.74\%\ \text{of total variance!}).
\end{aligned}$$

   Even though $y_{\max}$ is $50\times$ larger numerically, relative noise in tiny basal leakiness $y_{\min}$ generates **$91.7\%$** of the entire dynamic-range uncertainty budget!

3. **Type A vs. Type B uncertainty combination:**
   Nine biological replicates give sample standard deviation $s_{\mathrm{rep}} = 3.00\ \mathrm{RPU}$ ($u_A = 3.00 / \sqrt{9} = 1.00\ \mathrm{RPU}$), while bead calibration contributes systematic $u_B = 2.40\ \mathrm{RPU}$:

$$\begin{aligned}
u_c &= \sqrt{1.00^2 + 2.40^2} = \sqrt{6.76} = 2.60\ \mathrm{RPU}, \qquad U_{95\%} = 2 \times 2.60 = 5.20\ \mathrm{RPU}, \\
w_B &= \frac{5.76}{6.76} = 0.8521\ (85.21\%\ \text{systematic!}).
\end{aligned}$$

4. **Hill midpoint propagation ($R = K$, $n = 2$):**
   With independent relative uncertainties $r_V = 5.0\%$, $r_K = 8.0\%$, $r_R = 6.0\%$, RSS yields $r_c(y) = \sqrt{5^2 + 8^2 + 6^2}\% = \sqrt{125}\% = 11.18\%$ (versus $19.0\%$ worst-case linear sum).

## Regimes, model breakdown and biosafety/non-clinical scope

First-order Taylor RSS propagation assumes uncorrelated Gaussian errors that are small relative to local curvature of $f(\theta)$. It breaks down when:
- **Strong nonlinearity or bifurcation proximity:** Near a toggle-switch pitchfork ($\alpha \approx 2$) or viability floor ($g \approx g_{\min}$), small symmetric parameter noise produces strongly skewed or bimodal output distributions requiring Monte Carlo sampling rather than linear Taylor expansion.
- **Correlated systematic errors:** When $y_{\max}$ and $y_{\min}$ share the same multiplicative bead-gain error $C_{\mathrm{bead}}$, the covariance term $-2\,r_{\mathrm{bead}}^2$ cancels in the ratio $\mathrm{DR} = y_{\max} / y_{\min}$—ignoring positive correlation overestimates ratio uncertainty!
- **Lognormal single-cell distributions:** Flow-cytometry gene-expression intensities are heavily right-skewed (lognormal), so geometric mean and geometric standard deviation are more robust than arithmetic mean and standard deviation.

All metrology conversions, uncertainty budgets, and variance shares in this module are strictly benign `synthetic-original` teaching exercises. This content is unreviewed, formative-only, non-clinical, and non-GMP, with zero laboratory calibration SOPs or regulatory certification.
