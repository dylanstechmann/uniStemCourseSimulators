# Shallow Foundation Bearing Capacity and 1D Consolidation Settlement

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or geotechnical site certification.

## 1. Terzaghi Bearing Capacity and Groundwater Table Corrections

Shallow spread footings transfer column loads into near-surface soil strata without triggering general shear failure. For a square footing of width $B$ embedded at depth $D_f$ on soil with effective cohesion $c'$ and Terzaghi bearing factors $(N_c, N_q, N_\gamma)$ governed by internal friction angle $\phi'$, ultimate bearing pressure is:

$$q_u = 1.3\,c'\,N_c + \bar{q}\,N_q + 0.4\,\gamma_{\text{eff}}\,B\,N_\gamma, \qquad q_{\text{all}} = \frac{q_u}{FS}, \qquad Q_{\text{all}} = q_{\text{all}}\,B^2.$$

Groundwater elevation strongly alters both overburden surcharge $\bar{q}$ and shear-wedge unit weight $\gamma_{\text{eff}}$. Whenever soil lies below the water table, buoyant submerged unit weight $\gamma' = \gamma_{\text{sat}} - \gamma_w$ ($\gamma_w = 9.81\text{ kN/m}^3$) replaces $\gamma_{\text{sat}}$. Specifically, when the water table sits at the footing base ($z_w = D_f$), dry unit weight $\gamma_{\text{dry}}$ governs overburden $\bar{q} = \gamma_{\text{dry}} D_f$ while submerged $\gamma_{\text{eff}} = \gamma'$ governs the $0.4 \gamma_{\text{eff}} B N_\gamma$ failure wedge, cutting that term roughly in half.

## 2. Footing Eccentricity and Kern Limits

When a footing resists both vertical force $V$ and overturning moment $M$, resultant eccentricity $e = M/V$ shifts contact pressure toward the toe. Because soil cannot sustain tension, keeping $e \le B/6$ (inside the middle-third kern) preserves full compressive contact with trapezoidal edge stresses:

$$q_{\max,\min} = \frac{V}{B L}\left(1 \pm \frac{6e}{B}\right).$$

Once $e > B/6$ (still $< B/2$), the heel lifts off and contact narrows to a triangular wedge of length $3(B/2 - e)$, amplifying peak toe stress.

## 3. Two-Branch 1D Consolidation and Terzaghi Time Rate

Saturated fine-grained clays expel pore water gradually under sustained effective stress increment $\Delta\sigma'$. Depending on preconsolidation pressure $\sigma'_p = \text{OCR}\,\sigma'_0$, the $e$-$\log\sigma'$ curve traverses a stiff recompression slope $C_r$ up to $\sigma'_p$ and a softer virgin compression slope $C_c$ above $\sigma'_p$. When $\sigma'_0 < \sigma'_p < \sigma'_0 + \Delta\sigma'$, total 1D primary consolidation settlement in a stratum of thickness $H_0$ and initial void ratio $e_0$ sums both branches:

$$\Delta H = \frac{H_0}{1 + e_0}\left[C_r \log_{10}\left(\frac{\sigma'_p}{\sigma'_0}\right) + C_c \log_{10}\left(\frac{\sigma'_0 + \Delta\sigma'}{\sigma'_p}\right)\right].$$

Whereas $C_r, C_c, e_0, H_0$ set final settlement magnitude $\Delta H$, vertical consolidation coefficient $c_v$ and maximum drainage path length $H_{dr}$ control consolidation rate via dimensionless time factor $T_v = c_v t / H_{dr}^2$. For $U \le 60\%$, $T_v \approx \frac{\pi}{4} U^2$ ($T_v = 0.197$ at $U = 50\%$). Converting a double-drained clay layer ($H_{dr} = H_0/2$) to single drainage ($H_{dr} = H_0$) quadruples $t_{50}$.

## 4. Worked Example: Submerged Footing and OC-to-NC Clay Settlement

1. **Bearing capacity:** A $B = 2.60\text{ m}$ square footing ($D_f = 1.20\text{ m}$) with water table at $z_w = D_f$ ($\gamma_{\text{dry}} = 17.5\text{ kN/m}^3$, $\gamma_{\text{sat}} = 19.2\text{ kN/m}^3$, $c' = 15.0\text{ kPa}$, $N_c = 25.13$, $N_q = 12.72$, $N_\gamma = 9.70$) has $\bar{q} = 21.0\text{ kPa}$, $\gamma' = 9.39\text{ kN/m}^3$, and $q_u = 490.04 + 267.12 + 94.73 = 851.88\text{ kPa}$, giving $Q_{\text{all}} = (851.88/3.0)(2.60)^2 = 1919.6\text{ kN}$.
2. **Consolidation:** A $4.00\text{ m}$ clay layer ($e_0 = 0.90$, $C_r = 0.045$, $C_c = 0.30$, $\sigma'_0 = 100\text{ kPa}$, $\sigma'_p = 130\text{ kPa}$, $\Delta\sigma' = 70\text{ kPa}$) settles $\Delta H = \frac{4000}{1.90}[0.045\log_{10}(1.30) + 0.30\log_{10}(170/130)] = 84.53\text{ mm}$. With $H_{dr} = 2.00\text{ m}$ and $c_v = 2.50\text{ m}^2/\text{yr}$, $t_{50} = 0.197(4.00)/2.50 \times 365 = 115.0\text{ days}$.

## 5. Model Assumptions and Scope Boundaries

Terzaghi bearing equations assume rigid-plastic general shear in homogeneous soil, neglecting local punching shear and adjacent footing interference. 1D consolidation assumes zero lateral strain and constant $c_v$. All profiles are synthetic teaching models without field boring or PE sign-off.
