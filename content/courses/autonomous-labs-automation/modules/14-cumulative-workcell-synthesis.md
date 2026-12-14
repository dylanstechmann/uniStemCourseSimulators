# Cumulative Quantitative Synthesis: End-to-End Error Propagation Across an Autonomous Workcell

In real autonomous campaigns, errors cascade multiplicatively and additively across subsystems: a gantry positioning error shifts a tip onto the well wall, altering meniscus height; an air-cushion pressure drop under-delivers reagent, shifting Beer-Lambert absorbance downward; and unflagged missing channels corrupt the Gaussian-process surrogate driving the next plate batch. Synthesizing the entire physical-to-computational chain reveals which bottlenecks actually govern overall campaign fidelity.

## 1. Coupled Error Propagation from Kinematics to Surrogate Updates

Trace a single reagent transfer through four linked stages:
1. **Kinematics ($\sigma_{xy}$):** Gantry repeatability, fiducial registration residual, and rotational lever-arm backlash establish whether the tip enters the well center without wall grazing.
2. **Fluidics ($\Delta V_{\text{boyle}},\ \Delta P_{\text{HP}},\ \tau_{\text{lag}}$):** Air-cushion compliance and viscous tip resistance attenuate delivered volume $V_{\text{del}} = V_t - \Delta V_{\text{boyle}} - V_{\text{lag}}$ and dictate minimum post-stroke dwell wait $4\tau_{\text{lag}}$.
3. **Metrology ($V_{\text{grav}},\ c_{\text{opt}},\ \sigma_{\text{metrology}}$):** Buoyancy-corrected gravimetry validates $V_{\text{del}}$, while plate-reader Beer-Lambert inversion relates measured absorbance $A$ to effective well concentration $c_{\text{opt}}$. Combining independent relative volumetric uncertainty $u_V / V$ and optical absorbance uncertainty $u_A / A$ in quadrature (NIST TN 1297) gives relative concentration uncertainty:
   $$\frac{u_c}{c} = \sqrt{\left(\frac{u_V}{V}\right)^2 + \left(\frac{u_A}{A}\right)^2 + \left(\frac{u_\ell}{\ell}\right)^2}$$
4. **Closed-loop optimizer & schedule ($\sigma_n,\ \text{TP},\ \Delta t_{\text{margin}}$):** Setting the GP noise floor $\sigma_n \ge \sigma_{\text{metrology}}$ prevents overfitting measurement variance, while scheduling enforces pipeline cycle $T_{\text{bn}}$ and watchdog clearing margin $\Delta t_{\text{margin}} > 0$.

## 2. Identifying Dominant Uncertainty & Bottleneck Terms

When multiple variance sources combine via RSS, squaring amplifies dominance rapidly: if volumetric relative error is $3.0\%$ while optical absorbance uncertainty is $0.50\%$, total variance is $3.0^2 + 0.50^2 = 9.25\%^2 \implies u_c / c = 3.04\%$. Spending engineering effort upgrading the plate reader from $0.50\%$ to $0.10\%$ noise reduces $u_c / c$ only from $3.04\%$ to $3.00\%$—virtually zero improvement—until the $3.0\%$ fluidic error is fixed first!

The exact dual holds in scheduling: halving pipetting time when an incubator with $N_{\text{slots}}$ slots binds $T_{\text{bn}} = t_{\text{inc}} / N_{\text{slots}}$ yields zero steady-state throughput gain.

## 3. Worked Numerical Example: End-to-End Workcell `SynthCell-14`

Evaluate synthetic workcell `SynthCell-14` transferring $V_t = 100.0\ \mu\text{L}$ of buffer ($\rho = 1000\text{ kg/m}^3$, $\mu = 5.00\text{ mPa}\cdot\text{s}$) with air cushion $V_d = 200.0\ \mu\text{L}$, head $h = 50.0\text{ mm}$, tip $L_{\text{tip}} = 12.0\text{ mm}$, $r_{\text{tip}} = 0.30\text{ mm}$, and flow $Q = 50.0\ \mu\text{L/s}$:

1. **Boyle deficit:** $\Delta P_h = 490.33\text{ Pa} \implies \Delta V_{\text{boyle}} = 200.0 \times (490.33 / 100834.67) = 0.9725\ \mu\text{L}$ ($0.973\%$).
2. **Hagen-Poiseuille pressure drop and pneumatic RC lag:**
   $$R_{\text{hyd}} = \frac{8(0.0050)(0.0120)}{\pi (3.00 \times 10^{-4})^4} = 1.8863 \times 10^{10}\text{ Pa}\cdot\text{s/m}^3$$
   $$\Delta P_{\text{HP}} = (1.8863 \times 10^{10})(5.00 \times 10^{-8}) = 943.1\text{ Pa}$$
   $$\tau_{\text{lag}} = R_{\text{hyd}} \frac{2.00 \times 10^{-7}}{101325} = 0.03723\text{ s}$$
   Requiring $4\tau_{\text{lag}} = 0.1489\text{ s}$ post-aspiration wait.
3. **Combined concentration uncertainty:** If volume relative uncertainty is $u_V / V = 1.20\%$, absorbance uncertainty is $u_A / A = 0.80\%$, and meniscus pathlength uncertainty is $u_\ell / \ell = 1.50\%$:
   $$\frac{u_c}{c} = \sqrt{1.20^2 + 0.80^2 + 1.50^2} = \sqrt{1.44 + 0.64 + 2.25} = \sqrt{4.33} = 2.081\%$$
4. **Watchdog & Schedule check:** With $t_{\text{pipette}} = 180\text{ s}$, $t_{\text{reader}} = 120\text{ s}$, $t_{\text{inc}} = 1000\text{ s}$ ($N_{\text{slots}} = 5$), $T_{\text{bn}} = 200\text{ s/plate}$ ($\text{TP} = 18.0\text{ plates/h}$), and $T_{\text{wd}} = 0.600\text{ s}$, $t_{\text{poll}} = 0.120\text{ s}$, $t_{\text{actuate}} = 0.110\text{ s}$, watchdog margin is $\Delta t_{\text{margin}} = 0.370\text{ s}$.

## 4. Model Boundaries

This linear RSS synthesis omits cross-correlations between well fill volume $V$ and vertical optical pathlength $\ell = V / (\pi r_w^2)$; when $\ell$ scales directly with $V$, volume error affects concentration readout through both dilution and optical pathlength unless measured independently.
