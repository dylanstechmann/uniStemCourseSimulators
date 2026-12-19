# Biomaterial Cyclic Fatigue, Basquin-Goodman Life, and Miner Damage Accumulation

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Stress Concentrations and Notch Sensitivity

Load-bearing biomedical flexures, orthopedic plates, and peristaltic pump linkages experience millions of cyclic load reversals. Geometric discontinuities such as holes, fillets, or laser-cut struts amplify nominal stress by theoretical stress-concentration factor $K_t$. Because localized plasticity and grain-scale averaging blunt sharp peaks in ductile alloys, cyclic design uses the fatigue notch factor $K_f$:

$$K_f = 1 + q\left(K_t - 1\right),$$

where $q \in [0, 1]$ is the material notch sensitivity ($q \to 0$ for blunt/insensitively ductile geometries, $q \to 1$ for hard brittle alloys or large radii). Multiplying alternating stress amplitude $\sigma_a$ by $K_f$ captures local notch fatigue severity.

## 2. Modified Goodman Mean-Stress Equivalence and Safety Factor

Cyclic loads typically oscillate between $\sigma_{\min}$ and $\sigma_{\max}$ with alternating amplitude $\sigma_a = (\sigma_{\max} - \sigma_{\min})/2$ and nonzero mean stress $\sigma_m = (\sigma_{\max} + \sigma_{\min})/2$. Tensile mean stress ($\sigma_m > 0$) lowers allowable alternating stress relative to the fully reversed endurance limit $\sigma_e$. The modified Goodman linear interaction criterion defines fatigue safety factor $n_f$:

$$\frac{K_f\,\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_u} = \frac{1}{n_f}, \qquad n_f = \left(\frac{K_f\,\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_u}\right)^{-1},$$

where $\sigma_u$ is ultimate tensile strength. Notice that Goodman uses $\sigma_u$ (less conservative than Soderberg's yield-strength line $\sigma_y$, so designers also verify static yielding via $K_f\sigma_a + \sigma_m < \sigma_y$). Setting $n_f = 1$ yields the equivalent fully reversed stress amplitude $\sigma_{\text{eq}} = \frac{K_f\,\sigma_a}{1 - \sigma_m/\sigma_u}$.

## 3. Basquin Stress-Life Power Law and Palmgren-Miner Damage

In the high-cycle fatigue regime ($10^3 \le N_f \le 10^7$ cycles), the Basquin power law relates equivalent stress amplitude $\sigma_{\text{eq}}$ to cycles to failure $N_f$:

$$\sigma_{\text{eq}} = \sigma_f'\,(2 N_f)^b \implies N_f = \frac{1}{2}\left(\frac{\sigma_{\text{eq}}}{\sigma_f'}\right)^{1/b},$$

where $\sigma_f'$ is the fatigue strength coefficient and $b < 0$ is the Basquin exponent. Under variable-amplitude block loading ($n_i$ cycles applied at stress level $i$ having constant-amplitude life $N_i$), the Palmgren-Miner linear damage fraction is:

$$D = \sum_{i=1}^k \frac{n_i}{N_i} \le D_{\text{crit}}.$$

Nominal Miner failure is predicted at $D = 1.0$, though conservative design specifications often cap allowable cumulative damage at $D_{\text{crit}} = 0.25\text{–}0.50$ to account for load-sequence effects.

## 4. Worked Example: Notched Flexure Fatigue Safety and Life

Analyze a synthetic Ti-alloy flexure ($K_t = 1.50$, $q = 0.80$, $\sigma_e = 320\text{ MPa}$, $\sigma_u = 900\text{ MPa}$, $\sigma_f' = 1400\text{ MPa}$, $b = -0.095$) operating at $\sigma_a = 110\text{ MPa}$ and $\sigma_m = 180\text{ MPa}$:

1. **Fatigue notch factor:** $K_f = 1 + 0.80(1.50 - 1) = 1.40$.
2. **Goodman safety factor:**
   $$n_f = \left(\frac{1.40 \times 110}{320} + \frac{180}{900}\right)^{-1} = (0.48125 + 0.20000)^{-1} = 1.468.$$
3. **Equivalent stress and Basquin life:**
   $$\sigma_{\text{eq}} = \frac{1.40 \times 110}{1 - 180/900} = \frac{154.0}{0.800} = 192.5\text{ MPa}, \qquad N_f = \frac{1}{2}\left(\frac{192.5}{1400}\right)^{-1/0.095} = 5.65 \times 10^8\text{ cycles}.$$

## 5. Model Assumptions and Scope Boundaries

Stress-life Basquin-Goodman models assume macroscopically elastic cyclic behavior, smooth environmental chemistry (neglecting corrosion-fatigue pit initiation in physiological saline), and load-order independence in Miner's rule. Pre-existing flaws require linear-elastic fracture mechanics ($\Delta K$ Paris-law crack growth). These calculations are strictly pre-clinical structural benchmarks.
