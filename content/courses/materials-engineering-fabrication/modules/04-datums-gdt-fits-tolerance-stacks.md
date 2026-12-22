# Datums, GD&T concepts, fits and tolerance-stack evidence

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All dimensions, fits, and assemblies are fictional and synthetic. This lesson develops geometric and statistical stack concepts without reproducing any standard, supplying a standard-specific compliance checklist, providing feeds/speeds, or declaring any real drawing conforming or released.

## Learning objectives

1. Explain ordered 3-2-1 datum reference frames, geometric dimensioning and tolerancing (GD&T) attribute separation, and clearance/interference fits as functional communication.
2. Derive worst-case limits, independent root-sum-square (RSS) stacks, correlated covariance stack propagation, and Maximum Material Condition (MMC) virtual-condition bounds while declaring every statistical assumption.
3. Connect tolerance budgets to fixturing, inspection resolution, assembly risk, and unresolved drawing/standards review gates.

## 1. Datums and GD&T connect function to inspection

A **datum reference frame (DRF)** is a mutually orthogonal three-plane coordinate system constructed from physical mating features in a specified precedence order. Because a rigid body in three-dimensional space possesses exactly six degrees of freedom—three translations $(T_x, T_y, T_z)$ and three rotations $(R_x, R_y, R_z)$—the classical **3-2-1 datum hierarchy** removes them sequentially without over-constraining an imperfect real surface:

- **Primary datum A** contacts three non-collinear high points to establish a seating plane, constraining three degrees of freedom: $(T_z, R_x, R_y)$.
- **Secondary datum B** contacts two separated points on an orthogonal surface (or cylinder axis) to arrest rotation and one lateral shift, constraining two degrees of freedom: $(T_y, R_z)$.
- **Tertiary datum C** contacts one point on the remaining orthogonal stop, constraining the final translation $T_x$.

Datum order is physically non-commutative: reversing Primary A and Secondary B on a part whose faces deviate from $90^\circ$ shifts the simulated origin and rotates every downstream coordinate. Simulated datums (granite surface plates, V-blocks, expanding mandrels) also possess form error and clamping compliance that enter inspection uncertainty.

Geometric dimensioning and tolerancing separates **size** from **form** (flatness, cylindricity), **orientation** (perpendicularity, parallelism), **location** (true position), **profile**, and **runout**. A cylindrical bore can pass every two-point micrometer diameter check while being banana-shaped (form error) or tilted (orientation error) enough to jam a mating shaft. In design review, every callout must trace back to a functional assembly failure mode and a feasible metrology path.

## 2. Fits, limiting dimensions, and MMC virtual condition

Clearance and interference are governed by dimensional extremes, never by nominal sizes alone. Let hole diameter lie in $[H_{\min}, H_{\max}]$ and shaft diameter lie in $[S_{\min}, S_{\max}]$. Then:

$$c_{\min} = H_{\min} - S_{\max}, \qquad c_{\max} = H_{\max} - S_{\min}, \qquad i_{\max} = S_{\max} - H_{\min} = -c_{\min}.$$

A clearance fit requires $c_{\min} > 0$; an interference fit requires $c_{\max} < 0$ (so minimum interference $i_{\min} = S_{\min} - H_{\max} > 0$); a transition fit spans $c_{\min} < 0 < c_{\max}$. Always preserve algebraic signs and verify which extreme corresponds to **Maximum Material Condition (MMC)**—smallest hole ($H_{\min}$) and largest shaft ($S_{\max}$)—because MMC governs worst-case physical assembly clearance.

When a hole's position tolerance $t_{\text{pos,MMC}}$ is specified at MMC, the worst-case inscribed functional cylinder guaranteed to clear a mating pin is the **virtual condition**:

$$D_{\text{VC,hole}} = H_{\min} - t_{\text{pos,MMC}}.$$

If an actual manufactured hole measures larger than MMC ($H_{\text{act}} > H_{\min}$ while staying below $H_{\max}$), it gains **bonus position tolerance** $t_{\text{bonus}} = H_{\text{act}} - H_{\min}$, allowing total positional tolerance $t_{\text{avail}} = t_{\text{pos,MMC}} + (H_{\text{act}} - H_{\min})$ without violating the functional gauge envelope $D_{\text{VC,hole}}$. Conversely, bonus tolerance is physically inappropriate when centerline alignment (such as precision gear-mesh center distance or high-speed rotor balance) matters regardless of size.

## 3. First-principles derivation: worst-case, independent RSS, and correlated stacks

Consider a one-dimensional functional assembly gap (closure dimension) $g$ determined by a signed linear chain of $n$ component dimensions $x_1, x_2, \dots, x_n$:

$$g(x_1, \dots, x_n) = \sum_{i=1}^{n} s_i\, x_i, \qquad s_i = \frac{\partial g}{\partial x_i} \in \{+1, -1\} \text{ (or general sensitivity } s_i\text{)}.$$

Let each contributor have nominal center $\mu_i$ and bilateral half-tolerance $t_i \ge 0$, so $x_i \in [\mu_i - t_i, \mu_i + t_i]$.

### A. Worst-case (deterministic extreme) bound

Maximizing $|\Delta g| = \left|\sum_{i=1}^n s_i \Delta x_i\right|$ via the triangle inequality over all $|\Delta x_i| \le t_i$ produces the exact **worst-case stack half-width**:

$$T_{\text{WC}} = \sum_{i=1}^{n} |s_i|\, t_i.$$

Worst-case stacking requires *zero* distributional or statistical independence assumptions: if every individual dimension sits within its specified limits and the geometric loop model omits no angular or form effects, $g$ is guaranteed to stay within $\mu_g \pm T_{\text{WC}}$.

### B. Exact variance propagation and correlated covariance stack

Now treat each manufactured dimension $X_i$ as a random variable with mean $\mu_i$, standard deviation $\sigma_i$, and pairwise correlation coefficient $\rho_{ij} = \frac{\operatorname{Cov}(X_i, X_j)}{\sigma_i \sigma_j} \in [-1, +1]$. Expanding the variance of the linear combination $G = \sum_{i=1}^n s_i X_i$ from first principles ($\operatorname{Var}(G) = \mathbb{E}\left[(G - \mu_g)^2\right]$):

$$\sigma_g^2 = \mathbb{E}\!\left[\left(\sum_{i=1}^{n} s_i (X_i - \mu_i)\right)^2\right] = \sum_{i=1}^{n} s_i^2 \sigma_i^2 + 2 \sum_{1 \le i < j \le n} s_i s_j \rho_{ij} \sigma_i \sigma_j.$$

Two limiting regimes emerge immediately from this single exact equation:

1. **Declared statistical independence ($\rho_{ij} = 0$ for all $i \neq j$):** Every cross-term vanishes, reducing $\sigma_g$ to the classical **root-sum-square (RSS)** formula:
   $$\sigma_{g,\text{RSS}} = \sqrt{\sum_{i=1}^{n} s_i^2 \sigma_i^2} \quad \left(\text{or } T_{\text{RSS}} = \sqrt{\sum_{i=1}^{n} s_i^2 t_i^2} \text{ when } t_i = k\,\sigma_i \text{ shares common } k\right).$$
2. **Perfect positive correlation on same-sign links ($s_i s_j > 0$, $\rho_{ij} = +1$):** The double sum completes the exact square $\left(\sum |s_i|\sigma_i\right)^2$, collapsing back to the **worst-case linear sum** $\sigma_g = \sum |s_i|\sigma_i$! Conversely, perfectly correlated *opposite-sign* links ($s_1 = +1, s_2 = -1, \rho_{12} = +1$, such as matched thermal expansion of two identical alloys) cancel error: $\sigma_g = |\sigma_1 - \sigma_2|$.

This derivation exposes the danger of blind RSS: whenever two same-sign contributors share a common mold cavity, machine thermal drift, fixture wear, or batch heat treatment ($\rho_{ij} > 0$), true stack standard deviation $\sigma_g$ exceeds $\sigma_{g,\text{RSS}}$ and migrates toward worst-case, elevating assembly interference rates far above naive Gaussian predictions.

## 4. Quantitative tolerance-stack regime comparison

| Tolerance Model | Governing Formula | Statistical / Physical Assumptions | Appropriate Engineering Use | Primary Misapplication Hazard |
| --- | --- | --- | --- | --- |
| Worst-case (WC) | $T_{\text{WC}} = \sum |s_i| t_i$ | Bounds hold; no independence required | Safety-critical, low-volume, non-selective fits | Over-tightening tolerances and escalating cost |
| Independent RSS | $T_{\text{RSS}} = \sqrt{\sum s_i^2 t_i^2}$ | $\rho_{ij} = 0$, centered processes, matched $k\sigma$ | High-volume random assembly with verified SPC | Hiding shared thermal/fixture drift ($\rho_{ij} > 0$) |
| Correlated variance | $\sigma_g = \sqrt{\sum s_i^2\sigma_i^2 + 2\sum_{i<j} s_i s_j\rho_{ij}\sigma_i\sigma_j}$ | Declared pairwise $\rho_{ij}$ from process audit | Shared-setup, thermal, or multi-cavity links | Setting unknown $\rho_{ij} = 0$ by convenience |
| Inflated RSS (Bender) | $T_{\text{mod}} = f_B \sqrt{\sum s_i^2 t_i^2}$ ($f_B \approx 1.5$) | Empirical allowance for mean shift ($\pm 1.5\sigma$) | Screening allowance when centering drifts | Treating heuristic $f_B$ as guaranteed zero-defect bound |
| MMC virtual condition | $D_{\text{VC}} = H_{\min} - t_{\text{pos,MMC}}$ | Rigid boundary; no thermal/load deflection | Functional fastener clearance & go-gauging | Applying MMC bonus to precision alignment axes |

## 5. Worked synthetic examples

1. **Worst-case clearance, interference, and WC vs RSS gap:** For smallest hole $H_{\min} = 10.20\text{ mm}$ and largest shaft $S_{\max} = 10.10\text{ mm}$, worst-case minimum clearance is $c_{\min} = 10.20 - 10.10 = 0.10\text{ mm}$. In a separate fictional interference pair ($S_{\max} = 10.16\text{ mm}$, $H_{\min} = 10.00\text{ mm}$), maximum interference is $i_{\max} = 10.16 - 10.00 = 0.16\text{ mm}$. For three declared independent bilateral terms $0.02$, $0.03$, and $0.04\text{ mm}$, $T_{\text{WC}} = 0.09\text{ mm}$ while $T_{\text{RSS}} = \sqrt{0.02^2 + 0.03^2 + 0.04^2} = \sqrt{0.0029} \approx 0.05385\text{ mm}$, leaving a method gap $T_{\text{WC}} - T_{\text{RSS}} \approx 0.03615\text{ mm}$.
2. **Correlated two-link variance propagation:** Suppose two fictional same-sign stack dimensions ($s_1 = s_2 = +1$) have $\sigma_1 = 0.03\text{ mm}$ and $\sigma_2 = 0.05\text{ mm}$ with declared shared thermal-fixture correlation $\rho_{12} = 0.50$. The exact correlated variance is:
   $$\sigma_g^2 = 0.03^2 + 0.05^2 + 2(0.50)(0.03)(0.05) = 0.0009 + 0.0025 + 0.0015 = 0.0049\text{ mm}^2 \implies \sigma_g = 0.07\text{ mm}.$$
   Assuming independence ($\rho_{12} = 0$) would underpredict stack spread as $\sqrt{0.0034} \approx 0.0583\text{ mm}$—a $17\%$ underestimate that pushes real tail fallout steeply upward.

## 6. Fabrication failure modes and model-boundary limits

1. **Unmodeled 2D/3D angular and thermal stack terms:** A 1D linear chain misses cosine projection errors, perpendicularity tilt over long lever arms ($L \Delta\theta$), differential thermal expansion across service temperatures, and elastic bolt-clamping distortion.
2. **Mean-shift erosion of RSS assumptions:** Standard RSS assumes centered Gaussian processes ($\mu_i$ at nominal); tool wear or mold cavity offsets shift $\mu_g$ systematically, adding linearly rather than in quadrature.
3. **Metrology-blind tight tolerances:** Tightening a drawing tolerance to close a spreadsheet stack fails if the inspection gauge lacks adequate resolution and Gauge R&R margin or cannot physically reach the specified datum.
4. **Release boundary:** Passing synthetic worst-case or RSS arithmetic establishes neither formal GD&T standard compliance nor drawing approval or named authorized human release.

## 7. Scope and sources

[MIT 2.008 Spring 2025](https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/pages/calendar/) links assembly/disassembly, design review, quality, and measurement in a broader manufacturing sequence; existing statistics records support variance and covariance concepts. No standard, drawing, symbol table, or dataset is imported, and formal GD&T review and metrology remain outside this partial, unreviewed, formative-only survey.
