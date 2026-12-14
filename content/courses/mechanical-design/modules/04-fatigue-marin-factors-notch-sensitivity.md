# High-Cycle Fatigue I: S–N Basquin Curves, Marin Factors, and Notch Sensitivity

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational heat-treatment recipe or qualified aerospace/automotive fatigue life sign-off.

## 1. Rotary-Bending Endurance Limit and Finite-Life Basquin Scaling

Rotating-beam fatigue tests on polished $7.62\text{ mm}$ laboratory specimens subject material to fully reversed sinusoidal stress ($\sigma_m = 0$). For wrought steels with ultimate tensile strength $S_{ut} \le 1400\text{ MPa}$, the uncorrected laboratory endurance limit approximates $S_e' \approx 0.50\,S_{ut}$ (capped near $700\text{ MPa}$ at higher strength where inclusion sensitivity truncates gains). In contrast, aluminum and copper alloys lack a true horizontal endurance plateau and are instead characterized by a finite fatigue strength at $5 \times 10^8$ cycles.

Between $10^3$ and $10^6$ cycles (the high-cycle finite-life regime), log-log $S$–$N$ data follow the **Basquin power law**:

$$S_f(N) = a\,N^b, \qquad a = \frac{(f\,S_{ut})^2}{S_e}, \qquad b = -\frac{1}{3}\log_{10}\!\left(\frac{f\,S_{ut}}{S_e}\right),$$

where $f \approx 0.75\text{–}0.90$ sets the $10^3$-cycle intercept $S_{10^3} = f\,S_{ut}$ and $S_e$ is the corrected endurance limit at $10^6$ cycles. Solving for cycles to failure at fully reversed stress amplitude $\sigma_a > S_e$ yields $N = (\sigma_a / a)^{1/b}$.

## 2. Marin Endurance Modifying Factors

Real machine parts are larger, rougher, sometimes loaded axially or torsionally, and require higher survival reliability than a single laboratory median specimen. Joseph Marin's multiplicative model adjusts $S_e'$ via five dimensionless factors:

$$S_e = k_a\,k_b\,k_c\,k_d\,k_e\,S_e'.$$

- **Surface factor $k_a = a\,S_{ut}^b$ ($S_{ut}$ in MPa):** Micro-scratches act as crack starters. Representative empirical fits use $a = 1.58, b = -0.085$ (ground), $a = 4.51, b = -0.265$ (machined/cold-drawn), and $a = 57.7, b = -0.718$ (hot-rolled), showing why high-strength steels lose disproportionately more endurance when left rough.
- **Size factor $k_b$ (bending/torsion):** Larger stressed volumes carry higher statistical risk of hitting a critical microstructural defect. For rotating circular shafts $7.62 \le d \le 51\text{ mm}$, $k_b = (d / 7.62)^{-0.107}$; for axial loading ($k_c = 0.85$), cross-sectional stress is uniform so $k_b = 1.0$.
- **Load factor $k_c$:** $k_c = 1.0$ (bending), $0.85$ (axial), and $0.59$ (torsion, converting tensile endurance to shear endurance via $1/\sqrt{3} \approx 0.577$).
- **Temperature factor $k_d$:** Near $1.0$ at ambient temperatures for carbon steels, degrading above $350\,^\circ\text{C}$.
- **Reliability factor $k_e$:** Accounts for the ~$8\%$ coefficient of variation in endurance data ($1.000$ at $50\%$, $0.897$ at $90\%$, $0.814$ at $99\%$, and $0.702$ at $99.99\%$).

## 3. Notch Sensitivity $q$ and Fatigue Stress Concentration $K_f$

Real notched components often survive higher cyclic stresses than $S_e / K_t$ predicts because grain-scale plasticity and steep stress gradients reduce effective notch severity. Defining **notch sensitivity** $q \in [0, 1]$ through Neuber's constant $\sqrt{a}$ and notch root radius $r$ ($q = (1 + \sqrt{a/r})^{-1}$) gives:

$$K_f = 1 + q\,(K_t - 1), \qquad K_{fs} = 1 + q_s\,(K_{ts} - 1).$$

Notice that $K_f$ increases toward $K_t$ both as notch radius $r$ grows large and as alloy strength $S_{ut}$ rises (since higher-strength steels have smaller $\sqrt{a}$ and less crack-tip plasticity). Multiplying nominal alternating stress by $K_f$ places the stress concentration cleanly on the demand side of the high-cycle check.

## 4. Worked Example: Marin $S_e$ and Notch Factor $K_f$

Consider a machined steel shaft ($S_{ut} = 700\text{ MPa}$, $S_e' = 350\text{ MPa}$, $d = 30.0\text{ mm}$) designed for $99\%$ reliability ($k_e = 0.814$) in ambient rotating bending ($k_c = k_d = 1.0$) with a shoulder fillet ($K_t = 2.20$, $q = 0.80$):

1. **Surface and size factors:** $k_a = 4.51 \times 700^{-0.265} = 0.7950$, and $k_b = (30.0 / 7.62)^{-0.107} = 0.8635$.
2. **Corrected endurance limit:** $S_e = 0.7950 \times 0.8635 \times 1.0 \times 1.0 \times 0.814 \times 350 = 195.6\text{ MPa}$.
3. **Fatigue stress concentration:** $K_f = 1 + 0.80(2.20 - 1) = 1.960$.

## 5. Model Assumptions and Scope Boundaries

Marin factors assume uniform ambient air without corrosive pitting, fretting wear, or severe residual machining tensile stresses, and high-cycle elastic nominal stress ($N > 10^3$; low-cycle plastic strain fatigue requires Coffin-Manson strain-life analysis). All material constants and reliability tables are synthetic instructional summaries and do not certify physical components.
