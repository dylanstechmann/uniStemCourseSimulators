# Maximum Power Transfer, Efficiency Trade-Offs, and Wheatstone Bridge Diagnostics

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Maximum Power Transfer Theorem (DC Resistive Case)

Consider a linear DC source network reduced at its output port to its Thévenin equivalent $(V_{\text{th}}, R_{\text{th}})$ with strictly positive source resistance $R_{\text{th}} > 0$, driving an adjustable resistive load $R_L \ge 0$. Current $i_L = V_{\text{th}} / (R_{\text{th}} + R_L)$ delivers power to the load:

$$P_L(R_L) = i_L^2 R_L = V_{\text{th}}^2 \frac{R_L}{(R_{\text{th}} + R_L)^2}.$$

When $R_L$ is varied while $V_{\text{th}}$ and $R_{\text{th}}$ remain fixed, load power reaches its unique global maximum at **matched load** $R_L = R_{\text{th}}$, achieving

$$P_{L,\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}}.$$

Crucially, reversing which parameter is held fixed completely changes the optimization: if $R_L$ is *fixed* and $R_{\text{th}}$ can be lowered, $P_L$ increases monotonically as $R_{\text{th}} \to 0$ (not at $R_{\text{th}} = R_L$), approaching $V_{\text{th}}^2 / R_L$.

## 2. Power Transfer vs. Energy Efficiency

At matched load $R_L = R_{\text{th}}$, the external Thévenin efficiency—the ratio of load power $P_L$ to total power delivered by the Thévenin source $V_{\text{th}} i_L = P_L + P_{\text{int}}$—equals exactly $50\%$:

$$\eta_{\text{th}} = \frac{P_L}{P_L + P_{\text{int}}} = \frac{i_L^2 R_L}{i_L^2 (R_{\text{th}} + R_L)} = \frac{R_L}{R_{\text{th}} + R_L}.$$

Half of the reduced Thévenin source's power is lost as Joule heat inside $R_{\text{th}}$. Consequently, engineering systems separate into two fundamentally opposite operating regimes: weak-signal transducer and RF receiver interfaces often approach $R_L \approx R_{\text{th}}$ to maximize harvested signal power above noise, whereas DC power rails and distribution buses operate at $R_L \gg R_{\text{th}}$ so that $\eta_{\text{th}} \to 100\%$ and thermal dissipation stays low.

## 3. Wheatstone Bridge Balance and Port Thévenin Diagnostics

A **Wheatstone bridge** applies DC excitation $V_s$ between top and bottom nodes, splitting it across a left voltage divider $(R_1, R_2)$ feeding detector terminal $A$ and a right voltage divider $(R_3, R_4)$ feeding detector terminal $B$. The open-circuit differential voltage across port $(A, B)$ is

$$v_{AB} = V_{\text{th},AB} = V_s \left(\frac{R_2}{R_1 + R_2} - \frac{R_4}{R_3 + R_4}\right),$$

which vanishes (**null balance**) if and only if the opposite-arm products match: $R_1 R_4 = R_2 R_3$. Shorting the independent excitation $V_s \to 0\text{ V}$ places $R_1 \parallel R_2$ in series with $R_3 \parallel R_4$ between terminals $A$ and $B$, yielding the exact bridge port Thévenin resistance

$$R_{\text{th},AB} = (R_1 \parallel R_2) + (R_3 \parallel R_4).$$

Reducing the bridge to $(V_{\text{th},AB}, R_{\text{th},AB})$ lets one compute the current $i_D = V_{\text{th},AB} / (R_{\text{th},AB} + R_D)$ and power delivered to *any* attached detector resistance $R_D$ in a single step without re-solving four-node KCL equations.

## 4. First-Principles Derivation: Calculus Proof of Maximum Power, Power–Efficiency Parabola, and Wheatstone Bridge Small-Perturbation Linearization

### 4.1 First- and Second-Derivative Proof of DC Maximum Power Transfer

Differentiate $P_L(R_L) = V_{\text{th}}^2 R_L (R_{\text{th}} + R_L)^{-2}$ with respect to $R_L$ for fixed $V_{\text{th}} \neq 0$ and $R_{\text{th}} > 0$:

$$\frac{dP_L}{dR_L} = V_{\text{th}}^2\,\frac{(R_{\text{th}} + R_L)^2 - 2 R_L(R_{\text{th}} + R_L)}{(R_{\text{th}} + R_L)^4} = V_{\text{th}}^2\,\frac{R_{\text{th}} - R_L}{(R_{\text{th}} + R_L)^3}.$$

On the domain $R_L \ge 0$, the denominator is strictly positive, so $dP_L / dR_L > 0$ for $0 \le R_L < R_{\text{th}}$, $dP_L / dR_L = 0$ uniquely at $R_L = R_{\text{th}}$, and $dP_L / dR_L < 0$ for $R_L > R_{\text{th}}$. Differentiating a second time confirms strict local concavity at the critical point:

$$\frac{d^2 P_L}{dR_L^2} = V_{\text{th}}^2\,\frac{-(R_{\text{th}} + R_L) - 3(R_{\text{th}} - R_L)}{(R_{\text{th}} + R_L)^4} = V_{\text{th}}^2\,\frac{2 R_L - 4 R_{\text{th}}}{(R_{\text{th}} + R_L)^4} \implies \left.\frac{d^2 P_L}{dR_L^2}\right|_{R_L = R_{\text{th}}} = -\frac{V_{\text{th}}^2}{8 R_{\text{th}}^3} < 0.$$

Checking the boundary limits $P_L(0) = 0$ and $\lim_{R_L \to \infty} P_L(R_L) = 0$ proves that $R_L = R_{\text{th}}$ is the strict global maximum with value $P_{L,\max} = V_{\text{th}}^2 / (4 R_{\text{th}})$.

### 4.2 Normalized Mismatch Curve and the Exact Power–Efficiency Parabola

Define the dimensionless load-mismatch ratio $k \equiv R_L / R_{\text{th}} \ge 0$. Dividing $P_L$ by $P_{L,\max}$ and expressing $\eta_{\text{th}}$ in terms of $k$ yields two dimensionless universal laws:

$$\frac{P_L(k)}{P_{L,\max}} = \frac{4k}{(1 + k)^2}, \qquad \eta_{\text{th}}(k) = \frac{k}{1 + k}.$$

Notice two remarkable mathematical consequences:
1. **Reciprocal mismatch symmetry:** Replacing $k \mapsto 1/k$ leaves $P_L / P_{L,\max}$ completely unchanged ($\frac{4(1/k)}{(1 + 1/k)^2} = \frac{4k}{(1+k)^2}$), yet shifts efficiency from $\eta_{\text{th}}$ to $1 - \eta_{\text{th}}$! For example, $k = 2$ ($R_L = 2 R_{\text{th}}$) and $k = 1/2$ ($R_L = R_{\text{th}}/2$) both deliver $8/9 = 88.9\%$ of peak power, but $k = 2$ achieves $\eta_{\text{th}} = 66.7\%$ whereas $k = 1/2$ wastes $66.7\%$ as internal heat ($\eta_{\text{th}} = 33.3\%$).
2. **Exact power–efficiency parabola:** Observing that $1 - \eta_{\text{th}} = \frac{1}{1 + k}$, multiplying $\eta_{\text{th}}$ and $(1 - \eta_{\text{th}})$ eliminates $k$ entirely:
   $$\frac{P_L}{P_{L,\max}} = 4\,\eta_{\text{th}}\,(1 - \eta_{\text{th}}).$$
   This inverted parabola peaks at $\eta_{\text{th}} = 0.50$ ($P_L = P_{L,\max}$) and proves quantitatively why high-efficiency power delivery trades off peak fractional utilization: operating at $\eta_{\text{th}} = 0.90$ ($k = 9$) yields $P_L / P_{L,\max} = 4(0.90)(0.10) = 0.36$, while keeping internal dissipation $9\times$ smaller than load power.

### 4.3 Wheatstone Bridge Null Condition and Small-Perturbation Linearization

Consider a nominally balanced quarter-bridge transducer with three fixed precision legs $R_1 = R_2 = R_3 = R_0$ and one sensing resistor perturbed fractionally by $\delta \equiv \Delta R / R_0$ so that $R_4 = R_0(1 + \delta)$. Substituting into the open-circuit bridge formula cancels $R_0$ identically:

$$v_{AB}(\delta) = V_s\left(\frac{R_0}{2 R_0} - \frac{R_0(1 + \delta)}{R_0(2 + \delta)}\right) = V_s\left(\frac{1}{2} - \frac{1 + \delta}{2 + \delta}\right) = -V_s\,\frac{\delta}{4 + 2\delta}.$$

At $\delta = 0$, $v_{AB}(0) = 0$ (exact null balance, insensitive to excitation drift in $V_s$!). For small fractional perturbations $|\delta| \ll 1$, factor $4$ out of the denominator and expand $(1 + \delta/2)^{-1} = \sum_{n=0}^{\infty} (-\delta/2)^n$ as a convergent geometric Taylor series:

$$v_{AB}(\delta) = -\frac{V_s}{4}\,\delta\left(1 + \frac{\delta}{2}\right)^{-1} = -\frac{V_s}{4}\,\delta + \frac{V_s}{8}\,\delta^2 - \frac{V_s}{16}\,\delta^3 + \cdots.$$

Keeping the leading term defines the **quarter-bridge linear approximation** $v_{AB,\text{lin}}(\delta) = -\frac{V_s}{4}\,\delta$ with open-circuit sensitivity $S_Q = |dv_{AB}/d\delta|_{\delta=0} = V_s / 4$. Comparing the exact formula to its linear truncation exposes the exact **relative nonlinearity error**:

$$\epsilon_{\text{nl}}(\delta) \equiv \left|\frac{v_{AB}(\delta) - v_{AB,\text{lin}}(\delta)}{v_{AB,\text{lin}}(\delta)}\right| = \left|\frac{1}{1 + \delta/2} - 1\right| = \frac{|\delta|}{|2 + \delta|} \approx \frac{|\delta|}{2}.$$

Thus a $10\%$ resistance shift ($\delta = +0.10$) produces a $4.76\%$ nonlinearity shortfall below linear prediction! By contrast, a **push–pull half-bridge** with $R_3 = R_0(1 - \delta)$ and $R_4 = R_0(1 + \delta)$ keeps the denominator $R_3 + R_4 = 2 R_0$ strictly constant, eliminating every quadratic and higher-order term to yield an *exact* linear output $v_{AB,\text{half}}(\delta) = -\frac{V_s}{2}\,\delta$ with doubled sensitivity and zero algebraic nonlinearity. Finally, attaching a finite detector resistance $R_D$ across $(A, B)$ with $R_{\text{th},AB} = (R_0/2) + R_0(1+\delta)/(2+\delta) \approx R_0$ scales the measured voltage by the loading factor $R_D / (R_D + R_{\text{th},AB})$.

## 5. Quantitative Scaling and Regime Comparison

| Operating Point / Bridge Configuration | Dimensionless Parameter | Power Fraction $P_L / P_{L,\max}$ or Sensitivity | Efficiency $\eta_{\text{th}}$ or Nonlinearity $\epsilon_{\text{nl}}$ | Canonical Application |
| --- | --- | --- | --- | --- |
| Under-matched load | $k = R_L / R_{\text{th}} = 0.5$ | $P_L / P_{L,\max} = 88.9\%$ | $\eta_{\text{th}} = 33.3\%$ (high source heat) | Generally avoided unless low-$Z$ current drive needed |
| Matched maximum power | $k = R_L / R_{\text{th}} = 1.0$ | $P_L / P_{L,\max} = 100.0\%$ | $\eta_{\text{th}} = 50.0\%$ | Weak-signal RF / sensor power harvesting |
| High-efficiency stage | $k = R_L / R_{\text{th}} = 4.0$ | $P_L / P_{L,\max} = 64.0\%$ | $\eta_{\text{th}} = 80.0\%$ | Moderate-efficiency analog / battery driver |
| Power-bus regulation | $k = R_L / R_{\text{th}} = 19.0$ | $P_L / P_{L,\max} = 19.0\%$ | $\eta_{\text{th}} = 95.0\%$ | Low-loss DC voltage supply rails |
| Quarter-bridge ($R_4 = R_0(1+\delta)$) | $|\delta| \ll 1$ | $S_Q = V_s / 4$ | $\epsilon_{\text{nl}} = |\delta| / |2 + \delta| \approx |\delta|/2$ | Single-gauge foil strain or RTD sensing |
| Push–pull half-bridge ($R_3, R_4 = R_0(1\mp\delta)$) | Any $|\delta| < 1$ | $S_H = V_s / 2$ ($2\times$ quarter) | $\epsilon_{\text{nl}} = 0$ (strictly linear!) | Differential bending-beam bridge transducers |

## 6. Worked Example: Unbalanced Bridge Power Delivery and Sensitivity Check

A synthetic Wheatstone bridge excited by $V_s = 12.0\text{ V}$ uses $R_1 = 100\ \Omega$, $R_2 = 150\ \Omega$, $R_3 = 200\ \Omega$, and $R_4 = 100\ \Omega$.

1. **Open-circuit bridge voltage:**
   $$V_{\text{th},AB} = 12.0\left(\frac{150}{100 + 150} - \frac{100}{200 + 100}\right) = 12.0\left(0.600 - \frac{1}{3}\right) = 3.20\text{ V}.$$
2. **Thévenin port resistance across $(A, B)$:**
   $$R_{\text{th},AB} = (100 \parallel 150) + (200 \parallel 100) = 60.0 + 66.667 = 126.67\ \Omega.$$
3. **Maximum deliverable power to a matched detector $R_D = R_{\text{th},AB} = 126.67\ \Omega$:**
   $$P_{\max} = \frac{(3.20)^2}{4(126.67)} = \frac{10.24}{506.67} = 0.02021\text{ W} = 20.21\text{ mW}.$$
4. **Efficiency sanity check:** Although external Thévenin efficiency at $R_D = 126.67\ \Omega$ is $\eta_{\text{th}} = 50.0\%$, the *actual* bridge draws $I_s \approx 12.0 / (250 \parallel 300) \approx 0.088\text{ A}$ ($P_s \approx 1.06\text{ W}$!) even before attaching $R_D$, so true end-to-end bridge efficiency $P_{\max} / P_s$ is under $2\%$—illustrating starkly why $\eta_{\text{th}}$ measures only reduced-port loss, not original internal power!

## 7. Model Breakdown, Bench Confounders, and Scope Boundaries

### 7.1 Model Breakdown and Bench Confounders

1. **Active negative Thévenin resistance ($R_{\text{th}} \le 0$):** Maximum power transfer assumes $R_{\text{th}} > 0$. If dependent-source feedback produces $R_{\text{th}} \le 0$, load power in the unconstrained linear model diverges as $R_L \to |R_{\text{th}}|$ until physical supply rails clip.
2. **Bridge self-heating error:** Exciting a $120\ \Omega$ quarter-bridge with $V_s = 10\text{ V}$ dissipates $(5\text{ V})^2 / 120\ \Omega = 208\text{ mW}$ per resistor; on a low-thermal-mass strain gauge, the resulting temperature rise shifts resistance by tens of ppm and introduces spurious baseline drift unless $V_s$ is lowered or pulsed.
3. **Lead-wire resistance asymmetry:** In remote bridge probes connected by long cables of wire resistance $r_w$, adding $2 r_w$ solely to leg $R_4$ mimics a permanent strain offset $\delta_{\text{wire}} = 2 r_w / R_0$ and temperature drift unless a three-wire or four-wire Kelvin compensation lead layout balances adjacent arms.
4. **Thermal EMF at dissimilar solder junctions:** Microvolt Seebeck voltages across temperature gradients on bridge terminals add directly to small $v_{AB}$ readings and must be separated from true ohmic unbalance by reversing excitation polarity or using AC lock-in excitation.

### 7.2 Scope Boundaries

All bridge resistors and source ports above are synthetic linear teaching models. Commercial strain-gauge conditioning, instrumentation-amplifier PCB layout, thermal power-stage derating, UL/IEC safety compliance, and clinical transducer certification are explicitly excluded.
