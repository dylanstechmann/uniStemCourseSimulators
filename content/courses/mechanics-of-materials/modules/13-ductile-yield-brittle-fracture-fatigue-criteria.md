# Ductile Yield (Tresca and von Mises), Brittle Fracture, and High-Cycle Fatigue Criteria

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Ductile Yield Envelopes: Tresca vs. von Mises

Ductile metals yield plastically by crystallographic slip driven by shear distortions rather than hydrostatic compression. Consequently, both classical ductile yield theories depend solely on principal stress differences $(\sigma_1 - \sigma_2)$, $(\sigma_2 - \sigma_3)$, and $(\sigma_3 - \sigma_1)$ and are completely insensitive to superimposed hydrostatic pressure $\sigma_m$:
- **Tresca (Maximum Shear Stress) Criterion:** Yielding begins when $\tau_{\text{abs},\max}$ reaches the uniaxial-tension yield shear $\sigma_y / 2$:
  $$\sigma_{\text{Tresca}} = \max\left(|\sigma_1 - \sigma_2|,\;|\sigma_2 - \sigma_3|,\;|\sigma_3 - \sigma_1|\right) = \sigma_y, \qquad \text{SF}_{\text{Tresca}} = \frac{\sigma_y}{\sigma_{\text{Tresca}}}.$$
  Under pure shear ($\sigma_1 = -\sigma_2 = \tau, \sigma_3 = 0$), Tresca predicts shear yield at $\tau_{y,\text{Tresca}} = 0.500\,\sigma_y$.
- **von Mises (Distortion Energy / $J_2$) Criterion:** Yielding begins when elastic shear distortion energy reaches the uniaxial-tension threshold, defining the equivalent von Mises stress $\sigma_{\text{vM}}$:
  $$\sigma_{\text{vM}} = \sqrt{\frac{1}{2}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right]} = \sigma_y.$$
  In plane stress ($\sigma_z = 0$), $\sigma_{\text{vM}} = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2}$. Under pure shear, von Mises predicts $\tau_{y,\text{vM}} = \sigma_y / \sqrt{3} \approx 0.5774\,\sigma_y$, making Tresca more conservative than von Mises by up to $15.5\%$ ($2/\sqrt{3}$).

## 2. Brittle Fracture vs. Ductile Yielding

Brittle ceramics, cast irons, and glass exhibit little plastic flow and typically possess compressive strength $\sigma_{uc}$ several times larger than tensile ultimate strength $\sigma_{ut}$. The **Maximum Normal Stress (Rankine)** theory predicts brittle fracture when $\sigma_1 \ge \sigma_{ut}$ or $|\sigma_3| \ge \sigma_{uc}$, while **Coulomb-Mohr** theory linearly interpolates the failure envelope across tension-compression quadrants ($\frac{\sigma_1}{\sigma_{ut}} - \frac{\sigma_3}{\sigma_{uc}} \ge 1$ for $\sigma_1 \ge 0 \ge \sigma_3$). Unlike ductile yield, brittle fracture is strongly pressure-sensitive and directly amplified by local notch concentrations $K_t$.

## 3. High-Cycle Fatigue: Basquin $S$-$N$ and Modified Goodman Relations

Components subjected to repeated cyclic stresses well below static $\sigma_y$ can nucleate and grow microcracks to fatigue fracture. Characterizing a sinusoidal cycle between $\sigma_{\min}$ and $\sigma_{\max}$ via mean stress $\sigma_m = (\sigma_{\max} + \sigma_{\min})/2$ and alternating amplitude $\sigma_a = (\sigma_{\max} - \sigma_{\min})/2$, fully reversed loading ($\sigma_m = 0, R = -1$) follows Basquin's power law $\sigma_a = \sigma_f' (2 N_f)^b$ down to an endurance limit $S_e$ in ferrous alloys. When tensile mean stress ($\sigma_m > 0$) superimposes on cyclic amplitude $\sigma_a$, the **modified Goodman** linear interaction gives the fatigue safety factor $n_f$:

$$\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}} = \frac{1}{n_f} \quad (\sigma_m \ge 0).$$

Compressive mean stresses ($\sigma_m < 0$) retard crack opening and are commonly evaluated without mean-stress penalty ($\sigma_a / S_e = 1/n_f$), provided static compressive yielding does not occur first.

## 4. Worked Example: Combined Shaft Yielding and Cyclic Fatigue Margin

First, consider a synthetic ductile steel shaft ($\sigma_y = 320.0\text{ MPa}$) carrying combined surface stresses $\sigma_x = 90.0\text{ MPa}$, $\sigma_y = 0$, $\tau_{xy} = 65.0\text{ MPa}$ ($\sigma_z = 0$):
1. **von Mises margin:** $\sigma_{\text{vM}} = \sqrt{90.0^2 + 3(65.0)^2} = 144.14\text{ MPa}$, giving $\text{SF}_{\text{vM}} = \frac{320.0}{144.14} = 2.220$.
2. **Tresca margin:** Principal stresses are $\sigma_1 = 124.06\text{ MPa}$, $\sigma_2 = -34.06\text{ MPa}$, $\sigma_3 = 0$, so $\sigma_{\text{Tresca}} = 124.06 - (-34.06) = 158.11\text{ MPa}$ and $\text{SF}_{\text{Tresca}} = \frac{320.0}{158.11} = 2.024$.

Second, consider an axial bar ($S_{ut} = 600.0\text{ MPa}$, corrected $S_e = 250.0\text{ MPa}$) cycling between $\sigma_{\min} = -80.0\text{ MPa}$ and $\sigma_{\max} = +260.0\text{ MPa}$: $\sigma_m = 90.0\text{ MPa}$ and $\sigma_a = 170.0\text{ MPa}$, giving modified Goodman fatigue factor $n_f = \left(\frac{170.0}{250.0} + \frac{90.0}{600.0}\right)^{-1} = (0.680 + 0.150)^{-1} = 1.205$.

## 5. Model Boundaries

Macroscopic yield and $S$-$N$ criteria assume homogeneous isotropic material without macroscopic pre-existing cracks; sharp crack propagation requires linear-elastic fracture mechanics ($K_{Ic}$ and Paris $da/dN$). All numbers are synthetic pedagogical models without code certification or clinical claims.
