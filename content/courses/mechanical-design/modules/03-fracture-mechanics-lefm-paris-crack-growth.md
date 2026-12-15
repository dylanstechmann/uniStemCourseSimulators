# Linear Elastic Fracture Mechanics (LEFM) and Paris Law Crack Growth

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE certification, nondestructive-inspection (NDE) qualification, or aerospace/pressure-vessel regulatory sign-off.

## 1. Mode I Stress Intensity Factor $K_I$ and Plane-Strain Fracture Toughness $K_{Ic}$

Real manufactured components contain microvoids, inclusions, weld lack-of-fusion, or machining scratches. Classical stress concentration factors $K_t$ break down as a notch radius approaches zero because linear elasticity predicts an inverse-square-root singularity $\sigma_{ij}(r) \propto K_I / \sqrt{2\pi r}$ ahead of an atomically sharp crack tip. Irwin showed that the amplitude of this singular field—the **Mode I (opening) stress intensity factor** $K_I$—governs unstable crack propagation:

$$K_I = Y\,\sigma\,\sqrt{\pi a} \quad [\text{MPa}\sqrt{\text{m}}],$$

where $\sigma$ is the remote nominal tensile stress, $a$ is the crack half-length for an internal center crack (or full depth for an edge crack), and $Y$ is a dimensionless geometry factor ($Y = 1.0$ for a central crack in an infinite plate, $Y \approx 1.12$ for a shallow edge crack). Notice carefully that $K_I$ carries units $\text{MPa}\sqrt{\text{m}}$, so $a$ **must** be entered in meters when $\sigma$ is in megapascals.

Brittle fracture occurs suddenly when $K_I$ reaches the material's **plane-strain fracture toughness** $K_{Ic}$ (applicable once plate thickness $B \ge 2.5 (K_{Ic}/S_y)^2$ constrains through-thickness contraction). Solving for the critical crack length $a_c$ at operating stress $\sigma$:

$$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\,\sigma}\right)^2.$$

Because $a_c$ scales inversely with $\sigma^2$, doubling the allowable working stress cuts the tolerable defect size by a factor of four! High-strength steels or titanium alloys often have lower $K_{Ic}$ than softer grades, creating a fundamental trade-off: raising $S_y$ can shrink $a_c$ below the minimum flaw size detectable by ultrasonic or radiographic inspection.

## 2. Small-Scale Yielding and Yield-Before-Fracture Design

LEFM remains valid only when the crack-tip plastic zone radius $r_p \approx \frac{1}{6\pi}(K_I/S_y)^2$ (plane strain) is much smaller than $a$, ligament depth, and thickness $B$. Comparing gross yielding ($\sigma = S_y$) against brittle fracture ($\sigma = K_{Ic} / (Y\sqrt{\pi a})$) defines a transition flaw size $a_T$. Selecting alloys with large $(K_{Ic}/S_y)^2$ ensures gross yielding or leak-before-break occurs prior to catastrophic fast fracture.

## 3. Subcritical Fatigue Crack Propagation: The Paris-Erdogan Law

Even when $K_{\max} < K_{Ic}$, cyclic tensile stress range $\Delta\sigma = \sigma_{\max} - \sigma_{\min} > 0$ drives incremental crack advance per cycle, $da/dN$. Across the log-log linear Stage II propagation regime (above threshold $\Delta K_{\text{th}}$ and below unstable tearing), crack growth follows the **Paris law**:

$$\frac{da}{dN} = C\,(\Delta K)^m, \qquad \Delta K = Y\,\Delta\sigma\,\sqrt{\pi a},$$

where $C$ and $m$ (typically $m \approx 2.5\text{–}4.0$ for metals) are empirical constants whose units depend on $m$. Assuming $Y$ stays constant over $[a_i, a_c]$ and $m \neq 2$, separating variables and integrating from initial detected flaw $a_i$ to critical size $a_c$ gives closed-form cycle life:

$$N_f = \int_{a_i}^{a_c} \frac{da}{C\,(Y\,\Delta\sigma\,\sqrt{\pi a})^m} = \frac{a_i^{1 - m/2} - a_c^{1 - m/2}}{\left(\frac{m}{2} - 1\right)\,C\,(Y\,\Delta\sigma\,\sqrt{\pi})^m}.$$

Notice the extreme sensitivity to $a_i$: when $m = 3$ or $4$, most fatigue crack-growth cycles are spent growing from $a_i$ to $2a_i$, making initial NDE detection sensitivity vastly more influential than precise knowledge of $a_c$.

## 4. Worked Example: Critical Flaw Size and Paris Integration

Consider a synthetic alloy plate ($K_{Ic} = 54.0\text{ MPa}\sqrt{\text{m}}$, $Y = 1.12$) under remote stress $\sigma = 240\text{ MPa}$, with Paris constants $C = 1.5 \times 10^{-11}\text{ m/cycle}/(\text{MPa}\sqrt{\text{m}})^3$ and $m = 3.0$:

1. **Critical edge-crack depth:** $a_c = \frac{1}{\pi}\left(\frac{54.0}{1.12 \times 240}\right)^2 = 0.01284\text{ m} = 12.84\text{ mm}$.
2. **Paris cycle count from $a_i = 1.20\text{ mm}$ to $a_f = 12.0\text{ mm}$ under $\Delta\sigma = 150\text{ MPa}$:**
   With $(Y\Delta\sigma\sqrt{\pi})^3 = (1.12 \times 150 \times 1.77245)^3 = 2.6401 \times 10^7$ and $1 - m/2 = -0.5$:
   $$N_f = \frac{0.0012^{-0.5} - 0.0120^{-0.5}}{0.5 \times 1.5 \times 10^{-11} \times 2.6401 \times 10^7} = \frac{28.8675 - 9.1287}{1.9801 \times 10^{-4}} = 9.969 \times 10^4\text{ cycles} \approx 1.00 \times 10^5\text{ cycles}.$$

*(Note: verify $a_i$ vs. $a_f$ bounds carefully when $Y$ varies with crack-to-width ratio $a/W$; numerical trapezoidal integration handles variable $Y(a/W)$.)*

## 5. Model Assumptions and Scope Boundaries

Closed-form Paris integration assumes constant $Y$, positive stress ratio $R \ge 0$ without crack closure or overload retardation, linear elasticity (small-scale yielding), and isothermal inert environments. All flaw sizes and Paris constants are synthetic instructional inputs and must not be used for fitness-for-service certification, pressure-vessel inspection intervals, or safety sign-off.
