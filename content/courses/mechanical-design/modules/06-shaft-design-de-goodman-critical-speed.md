# Power Transmission Shafts: DE-Goodman Sizing, Deflection, and Critical Speed

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, rotor-dynamics certification, or operational balancing procedure.

## 1. Combined Rotating Bending and Steady Torsion

A rotating power-transmission shaft supported on bearings and loaded by stationary radial forces from spur gears, V-belts, or chain sprockets experiences **completely reversed bending stress** at every revolution ($M_a = M$, $M_m = 0$) because each outer fiber sweeps cyclically from peak tension to peak compression. Simultaneously, steady power delivery $P = T\omega$ imposes a nearly constant mean torque ($T_m = T$, $T_a \approx 0$), though pulsating reciprocating compressors or internal-combustion drives can inject alternating torque $T_a > 0$ and mean bending $M_m > 0$.

Designing a shaft requires checking four distinct criteria concurrently at every stepped shoulder, keyway, and bearing seat: (1) high-cycle combined bending–torsion fatigue (DE-Goodman), (2) peak-cycle static von Mises yielding, (3) transverse deflection and angular slope limits at gear meshes and rolling bearings, and (4) lateral whirling critical-speed separation.

## 2. Stress Concentrations, Stepped Geometry, and Deflection Limits

Shafts require stepped shoulders to locate rolling bearings axially, keyways or splines to lock hubs in torque, and snap-ring grooves for axial retention. Sound mechanical layout keeps sharp keyways and retaining grooves out of peak-moment spans, specifies generous shoulder fillet radii ($r/d \ge 0.06\text{–}0.10$ where bearing inner-ring chamfers permit), and minimizes bearing span $L$.

Crucially, **deflection and slope often govern diameter before fatigue strength does**: cylindrical roller bearings tolerate slopes below $\sim 0.0005\text{–}0.001\text{ rad}$ (deep-groove ball bearings $\sim 0.001\text{–}0.002\text{ rad}$), and spur-gear meshes demand relative transverse deflection below $\sim 0.05\text{–}0.12\text{ mm}$ to avoid severe face-edge loading. Because bending stiffness $EI \propto E\,d^4$ depends on Young's modulus $E \approx 207\text{ GPa}$—nearly identical from low-carbon 1018 to quenched-and-tempered 4340 alloy steel—upgrading steel strength *cannot* cure a deflection-limited or critical-speed-limited shaft.

## 3. First-Principles Derivation

### A. General DE-Goodman Rotating-Shaft Diameter Synthesis Equation

Consider a solid circular shaft cross section of diameter $d$ carrying simultaneous alternating and mean bending moments $(M_a, M_m)$ and alternating and mean torques $(T_a, T_m)$ at a discontinuity with bending fatigue concentration $K_f$ and torsional fatigue concentration $K_{fs}$ (neglecting axial thrust for radial gear/belt drives). At the critical outer fiber ($r = d/2$, $I = \pi d^4/64$, $J = \pi d^4/32$), the notch-amplified alternating and mean normal and shear stress components are:

$$\sigma_a = \frac{32\,K_f\,M_a}{\pi\,d^3}, \qquad \tau_a = \frac{16\,K_{fs}\,T_a}{\pi\,d^3}, \qquad \sigma_m = \frac{32\,K_f\,M_m}{\pi\,d^3}, \qquad \tau_m = \frac{16\,K_{fs}\,T_m}{\pi\,d^3}.$$

Applying the distortion-energy (von Mises) plane-stress invariant independently to the alternating stress tensor and mean stress tensor converts multi-axial bending + torsion into equivalent scalar alternating and mean stresses:

$$\sigma_a' = \sqrt{\sigma_a^2 + 3\,\tau_a^2} = \frac{16}{\pi\,d^3}\left(4(K_f M_a)^2 + 3(K_{fs} T_a)^2\right)^{1/2},$$

$$\sigma_m' = \sqrt{\sigma_m^2 + 3\,\tau_m^2} = \frac{16}{\pi\,d^3}\left(4(K_f M_m)^2 + 3(K_{fs} T_m)^2\right)^{1/2}.$$

Substituting $\sigma_a'$ and $\sigma_m'$ directly into the Modified Goodman failure locus $\frac{1}{n} = \frac{\sigma_a'}{S_e} + \frac{\sigma_m'}{S_{ut}}$ factors out $\frac{16}{\pi d^3}$ cleanly:

$$\frac{1}{n} = \frac{16}{\pi\,d^3}\left[\frac{1}{S_e}\left(4(K_f M_a)^2 + 3(K_{fs} T_a)^2\right)^{1/2} + \frac{1}{S_{ut}}\left(4(K_f M_m)^2 + 3(K_{fs} T_m)^2\right)^{1/2}\right].$$

Solving algebraically for minimum solid shaft diameter $d$ produces the general **DE-Goodman shaft synthesis equation**:

$$d = \left\{\frac{16\,n}{\pi}\left[\frac{1}{S_e}\left(4(K_f M_a)^2 + 3(K_{fs} T_a)^2\right)^{1/2} + \frac{1}{S_{ut}}\left(4(K_f M_m)^2 + 3(K_{fs} T_m)^2\right)^{1/2}\right]\right\}^{1/3}.$$

In the ubiquitous steady-power rotating-shaft special case ($M_m = 0, T_a = 0$), the two radicals reduce cleanly to $2 K_f M_a$ and $\sqrt{3}\,K_{fs} T_m$. Because Marin size factor $k_b(d) = (d/7.62)^{-0.107}$ depends weakly on $d$, one fixed-point iteration updating $S_e(d)$ converges $d$ to within $0.2\%$. Finally, pair every DE-Goodman check with a conservative Langer first-cycle yield check using $\sigma_{\max}' = \left[(\sigma_m + \sigma_a)^2 + 3(\tau_m + \tau_a)^2\right]^{1/2} \le S_y / n_y$.

### B. Rayleigh–Ritz Variational Upper Bound for First Critical Whirling Speed

A spinning shaft with mounted gears or pulleys (lumped masses $m_1, \dots, m_N$) vibrates transversely at natural circular frequencies $\omega_1 < \omega_2 < \dots$, where residual rotor eccentricity $e_c$ amplifies dynamic deflection as $\frac{e_c\,\omega^2}{\omega_1^2 - \omega^2} \to \infty$ at $\omega \to \omega_1$. Suppose the shaft vibrates harmonically in an assumed fundamental mode shape $u(x, t) = y(x)\sin(\omega t)$, where we choose the **static gravitational deflection profile** $y(x)$ produced by hanging the weights $w_i = m_i g$ downward in the direction of the fundamental half-sine mode (reversing the sign of any overhanging mass if it lifts opposite to the midspan sag!).

Because gravity forces $w_i = m_i g$ work gradually from zero to $w_i$ along linear elastic springs to reach static displacements $y_i$, Clapeyron's theorem gives the maximum elastic bending strain energy stored at peak deflection:

$$U_{\max} = \frac{1}{2}\sum_{i=1}^{N} w_i\,y_i = \frac{1}{2}\,g\sum_{i=1}^{N} m_i\,y_i.$$

At the zero-displacement instant of the harmonic cycle, each mass passes through equilibrium at peak velocity $\dot{u}_i = \omega\,y_i$, storing maximum kinetic energy:

$$T_{\max} = \frac{1}{2}\sum_{i=1}^{N} m_i\,(\omega\,y_i)^2 = \frac{1}{2}\,\omega^2\sum_{i=1}^{N} m_i\,y_i^2.$$

By conservation of mechanical energy in an undamped free vibration ($U_{\max} = T_{\max}$), equating both energies yields **Rayleigh's first critical speed** $\omega_R$:

$$\omega_R = \sqrt{\frac{g\sum_{i=1}^{N} m_i\,y_i}{\sum_{i=1}^{N} m_i\,y_i^2}} \quad [\text{rad/s}], \qquad n_{\text{crit}} = \frac{60\,\omega_R}{2\pi} \quad [\text{rpm}].$$

By Rayleigh's variational theorem, any trial shape $y(x)$ that satisfies the geometric boundary conditions but differs slightly from the exact first eigenmode implicitly adds artificial stiffness constraints, guaranteeing $\omega_R \ge \omega_1$ (typically within $1\text{–}3\%$ above the true fundamental speed $\omega_1$).

### C. Dunkerley Lower-Bound Proof via Flexibility-Matrix Trace

To bracket the true first critical speed $\omega_1$ from *below*, express free transverse oscillation of the $N$-mass shaft via elastic influence coefficients $a_{ij}$ (deflection at station $i$ caused by a unit force at station $j$): $\mathbf{y} = \omega^2\,\mathbf{A}\mathbf{M}\,\mathbf{y}$, or $(\mathbf{A}\mathbf{M})\mathbf{y} = \lambda\,\mathbf{y}$ with eigenvalues $\lambda_k = 1 / \omega_k^2$. Because the trace of any square matrix equals the sum of its eigenvalues:

$$\mathrm{tr}(\mathbf{A}\mathbf{M}) = \sum_{i=1}^{N} a_{ii}\,m_i = \sum_{k=1}^{N} \frac{1}{\omega_k^2}.$$

Now recognize that if mass $m_i$ alone sat on the massless shaft, its single-mass static deflection would be $y_{ii} = a_{ii}\,m_i g$ and its isolated natural frequency would satisfy $\frac{1}{\omega_{ii}^2} = \frac{y_{ii}}{g} = a_{ii}\,m_i$. Since every higher mode contributes a strictly positive term $1 / \omega_k^2 > 0$ ($k \ge 2$), dropping those higher modes yields **Dunkerley's rigorous lower bound** $\omega_D$ (optionally including bare-shaft self-mass mode $\omega_s$):

$$\frac{1}{\omega_1^2} < \frac{1}{\omega_1^2} + \frac{1}{\omega_2^2} + \dots + \frac{1}{\omega_N^2} = \frac{1}{\omega_s^2} + \sum_{i=1}^{N} \frac{1}{\omega_{ii}^2} \equiv \frac{1}{\omega_D^2} \implies \omega_D \le \omega_1 \le \omega_R.$$

Crucially, Rayleigh uses the *coupled* total static deflections $y_i$ caused by all masses acting together, whereas Dunkerley uses *uncoupled* single-mass frequencies $\omega_{ii} = \sqrt{g / y_{ii}}$. Together, $\omega_D \le \omega_1 \le \omega_R$ brackets the fundamental whirling speed tightly without a full finite-element eigensolver.

## 4. Quantitative Scaling & Regime Comparison

| Shaft Design Criterion | Controlling Physics | Diameter / Span Scaling | Practical Design Separation Rule |
| --- | --- | --- | --- |
| DE-Goodman fatigue sizing | Combined $\sigma_a' / S_e + \sigma_m' / S_{ut}$ | $d \propto (n\,M_a / S_e)^{1/3}$ | Check every shoulder fillet, groove, and keyway |
| Peak static yielding | $\sigma'_{\max} \le S_y / n_y$ | $d \propto (n_y M_{\max} / S_y)^{1/3}$ | Catch shock-torque overloads & high $T_m$ |
| Bearing slope / gear deflection | Euler–Bernoulli flexure $EI$ | $\delta \propto F L^3 / (E d^4)$, $\theta \propto F L^2 / (E d^4)$ | Independent of $S_{ut}$; keep $\theta < 0.001\text{–}0.002\text{ rad}$ |
| Subcritical whirling speed | Rayleigh $\omega_R$ & Dunkerley $\omega_D$ | $\omega_1 \propto d^2 \sqrt{E / (m L^3)}$ | Keep operating speed $n \le 0.5\,n_{\text{crit}}$ |
| Hollow vs. solid shaft | Mass-efficient $I, J \propto (d_o^4 - d_i^4)$ | $d_i / d_o = 0.6$ cuts mass $36\%$, cuts $I$ only $13\%$ | Raises $\omega_1$ and lowers rotor inertia |

## 5. Worked Example: DE-Goodman Diameter, Rayleigh Speed, and Dunkerley Bracket

Size a rotating steel shaft ($n_f = 1.80$, $M_a = 300\text{ N}\cdot\text{m}$, $T_m = 400\text{ N}\cdot\text{m}$, $M_m = T_a = 0$, $K_f = 1.60$, $K_{fs} = 1.30$, $S_e = 250\text{ MPa}$, $S_{ut} = 740\text{ MPa}$):

1. **DE-Goodman sizing ($1\text{ N}\cdot\text{m} = 10^3\text{ N}\cdot\text{mm}$):**
   $$d = \left\{\frac{16 \times 1.80}{\pi}\left[\frac{2(1.60)(300{,}000)}{250} + \frac{\sqrt{3}(1.30)(400{,}000)}{740}\right]\right\}^{1/3} = \left\{9.1673\,(3840.0 + 1217.1)\right\}^{1/3} = 35.92\text{ mm}.$$
2. **Rayleigh upper bound:** Two mounted gears ($m_1 = 10.0\text{ kg}, m_2 = 15.0\text{ kg}$) produce coupled static deflections $y_1 = 0.15\text{ mm}$ and $y_2 = 0.22\text{ mm}$:
   $$\omega_R = \sqrt{\frac{9.81\,\left[10(1.5 \times 10^{-4}) + 15(2.2 \times 10^{-4})\right]}{10(1.5 \times 10^{-4})^2 + 15(2.2 \times 10^{-4})^2}} = \sqrt{\frac{9.81 \times 0.00480}{9.51 \times 10^{-7}}} = 222.5\text{ rad/s} \;\; (2125\text{ rpm}).$$
3. **Dunkerley lower-bound check:** If separate single-mass static deflections were $y_{11} = 0.15\text{ mm}$ ($\omega_{11} = 255.7\text{ rad/s}$) and $y_{22} = 0.22\text{ mm}$ ($\omega_{22} = 211.2\text{ rad/s}$) on a stiff bare shaft, Dunkerley gives $\omega_D = (255.7^{-2} + 211.2^{-2})^{-1/2} = 162.8\text{ rad/s}$ ($1555\text{ rpm}$).

## 6. Model Breakdown & Field/Tribology Confounders

1. **Bearing and housing support flexibility:** Real rolling bearings and cast-aluminum pedestals deform radially under load, adding compliance in series with the shaft and depressing actual $\omega_1$ by $15\text{–}35\%$ below rigid-pin Rayleigh predictions.
2. **Gyroscopic stiffening and split forward/backward whirl:** Heavy overhung disks or flywheels generate gyroscopic moments proportional to spin speed $\Omega$, splitting critical frequencies into stiffening forward-whirl and softening backward-whirl branches (Campbell diagrams).
3. **Fretting and press-fit stress spikes at hub edges:** Interference-fitted gears and bearings create sharp radial clamping stress and cyclic micro-slip right at the hub entrance, raising effective $K_f$ to $2.0\text{–}3.0$ even where geometric step fillets appear gentle.
4. **Torsional vibration and keyway backlash:** Reciprocating engines or variable-frequency drives can excite torsional natural modes independently of lateral whirling, hammering keyway side walls and amplifying dynamic $T_a$.

All shaft dimensions, stresses, and critical speeds are synthetic instructional cases, not certified industrial rotor designs.
