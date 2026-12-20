# Site Hydrology and Drainage Hydraulics: Rational Runoff, SCS Retention, Manning Flow, and Detention

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no floodplain permit, municipal stormwater sign-off, or dam-safety authority.

## 1. Rational Peak Runoff and SCS Curve Number Depth

Replacing infiltrative ground with roofs and pavement raises both peak storm discharge and total runoff volume. For small site catchments ($< 80\text{ ha}$) under uniform rainfall intensity $i$ lasting at least time of concentration $t_c$, the **Rational formula** gives peak discharge $Q_p$:

$$Q_p = C\, i\, A \quad (\text{consistent units}), \qquad Q_p = \frac{\bar{C}\, i_{\text{mm/h}}\, A_{\text{ha}}}{360} \quad [\text{m}^3/\text{s}], \qquad \bar{C} = \frac{\sum_j C_j A_j}{\sum_j A_j},$$

where $C \in (0, 1]$ is the runoff coefficient ($0.20\text{–}0.35$ turf vs. $0.80\text{–}0.95$ roofs/asphalt) and $1/360 = 10{,}000 / (1000 \times 3600)$. To quantify cumulative storm runoff depth $Q_{\text{run}}$ ($\text{mm}$) from total rainfall $P$ ($\text{mm}$), the **SCS Curve Number** ($\text{CN} \in (0, 100]$) sets potential soil retention $S = \frac{25{,}400}{\text{CN}} - 254$ ($\text{mm}$) and initial abstraction $I_a = 0.2 S$:

$$Q_{\text{run}} = \begin{cases} 0 & \text{if } P \le I_a, \\[4pt] \dfrac{(P - I_a)^2}{P - I_a + S} = \dfrac{(P - 0.2 S)^2}{P + 0.8 S} & \text{if } P > I_a. \end{cases}$$

At $\text{CN} = 100$, $S = 0$ and $Q_{\text{run}} = P$; lowering $\text{CN}$ from $90$ to $70$ raises $S$ from $28.2\text{ mm}$ to $108.9\text{ mm}$. Total storm volume is $V_{\text{run}} = 10^{-3} Q_{\text{run}} A_{\text{m}^2}$.

## 2. Manning Open-Channel Flow and Detention Storage

Gravity drainage swales and culverts under steady uniform flow follow **Manning's equation** using roughness $n$, bed slope $S_0$, wetted area $A_w$, wetted perimeter $P_w$, and hydraulic radius $R_h = A_w / P_w$:

$$V = \frac{1}{n} R_h^{2/3} S_0^{1/2}, \qquad Q_{\text{cap}} = \frac{1}{n} A_w R_h^{2/3} S_0^{1/2}.$$

For a trapezoidal swale of bottom width $b$, flow depth $y$, and side slope $z:1$, $A_w = (b + z y)y$ and $P_w = b + 2 y\sqrt{1 + z^2}$. When post-development peak inflow $I(t)$ exceeds allowable outlet release $O(t)$, detention basins buffer excess volume through continuity $I - O = dS/dt$.

## 3. First-Principles Derivation: Rational Continuity, SCS Retention Proof, Manning Momentum Balance, and Orifice–Weir Detention Routing

### 3.1 Kinematic Continuity Proof of the Rational Formula ($Q = C i A$)

Model a small catchment of total area $A$ with constant effective rainfall intensity $i_e = C i$ beginning at $t = 0$. Let $A(t)$ denote the contributing sub-area whose runoff travel time to the outlet is $\le t$. For an idealized uniform-width catchment with linear travel-time distribution, $A(t) = A\,(t / t_c)$ for $0 \le t \le t_c$ and $A(t) = A$ for $t \ge t_c$. By mass conservation of incompressible overland sheet flow without channel storage attenuation:

$$Q(t) = i_e A(t) = \begin{cases} C\,i\,A\,\dfrac{t}{t_c} & 0 \le t < t_c, \\[6pt] C\,i\,A & t \ge t_c. \end{cases}$$

Peak discharge $Q_p = C i A$ occurs precisely when storm duration $t_d$ reaches $t_c$ so the entire catchment contributes simultaneously. Shorter storms ($t_d < t_c$) engage only partial area $A(t_d/t_c)$, whereas longer storms ($t_d > t_c$) carry lower intensity $i(t_d)$ along the site IDF curve, making $t_d = t_c$ the critical design duration.

### 3.2 SCS Proportionality Hypothesis and Excess-Rainfall Derivation

Partition cumulative storm depth $P$ after runoff starts ($P > I_a$) into initial abstraction $I_a$ (interception, depression storage, pre-ponding infiltration), continuing cumulative infiltration $F$, and direct runoff $Q_{\text{run}}$:

$$P = I_a + F + Q_{\text{run}} \implies F = (P - I_a) - Q_{\text{run}}.$$

The SCS empirical proportionality hypothesis posits that the ratio of actual continuing retention to maximum potential retention equals the ratio of actual runoff to maximum potential runoff ($P - I_a$):

$$\frac{F}{S} = \frac{Q_{\text{run}}}{P - I_a}.$$

Substituting $F = (P - I_a) - Q_{\text{run}}$ and solving algebraically for $Q_{\text{run}}$ yields the exact SCS excess-rainfall law:

$$\frac{(P - I_a) - Q_{\text{run}}}{S} = \frac{Q_{\text{run}}}{P - I_a} \implies (P - I_a)^2 = Q_{\text{run}}(P - I_a + S) \implies Q_{\text{run}} = \frac{(P - I_a)^2}{P - I_a + S}.$$

Checking limits confirms consistency: as $P \to \infty$, $F = \frac{S(P - I_a)}{P - I_a + S} \to S$ (soil saturates at $S$) and marginal runoff $dQ_{\text{run}}/dP \to 1$.

### 3.3 Steady Uniform Open-Channel Momentum Balance and Manning's Conveyance

Consider a straight channel reach of length $L$, bed slope $S_0 = \sin\theta \approx \tan\theta$, wetted area $A_w$, and wetted perimeter $P_w$ in steady uniform flow (zero convective acceleration). Balancing the downslope gravity force $\rho g A_w L S_0$ against boundary friction shear $\tau_0 P_w L$ gives mean wall shear stress:

$$\tau_0 = \rho g \frac{A_w}{P_w} S_0 = \rho g R_h S_0.$$

Substituting the Darcy–Weisbach turbulent boundary stress $\tau_0 = \frac{f}{8}\rho V^2$ solves for Chézy's velocity law $V = C_z \sqrt{R_h S_0}$ with $C_z = \sqrt{8 g / f}$. Empirically, rough turbulent channels follow $f \propto (k_s / R_h)^{1/3}$ (Strickler scaling), so $C_z = R_h^{1/6} / n$ produces Manning's velocity and conveyance formulas $V = \frac{1}{n} R_h^{2/3} S_0^{1/2}$ and $Q = \frac{1}{n} A_w R_h^{2/3} S_0^{1/2}$.

### 3.4 Orifice–Weir Outlet Hydraulics and Detention Continuity ($I - O = dS/dt$)

Mass conservation across a detention basin of stage $h(t)$ and storage $S(h)$ requires:

$$\frac{dS}{dt} = I(t) - O(h), \qquad O(h) = O_{\text{orif}}(h) + O_{\text{weir}}(h).$$

1. **Submerged orifice outflow:** Bernoulli's equation between basin surface ($p = 0, v \approx 0$) and vena contracta jet at head $h$ yields Torricelli speed $\sqrt{2 g h}$; applying contraction/velocity coefficient $C_d$ over orifice area $A_o$ gives $O_{\text{orif}} = C_d A_o \sqrt{2 g h}$.
2. **Rectangular broad- or sharp-crested weir (crest elevation $h_{\text{crest}}$, head $h_w = \max(0, h - h_{\text{crest}})$):** integrating strip flow $L_w \sqrt{2 g y}\,dy$ from $y = 0$ to $h_w$ yields $O_{\text{weir}} = \frac{2}{3} C_{dw}\sqrt{2 g}\,L_w h_w^{3/2} = C_w L_w h_w^{3/2}$.
3. **Modified Puls discrete routing:** integrating $I - O = dS/dt$ by the trapezoidal rule over step $\Delta t$ separates unknown stage $k+1$ from known stage $k$:
   $$\frac{2 S_{k+1}}{\Delta t} + O_{k+1} = (I_k + I_{k+1}) + \left(\frac{2 S_k}{\Delta t} - O_k\right).$$

## 4. Worked Example: Rational Flow, SCS Depth, Swale Capacity, and Detention Balance

Evaluate synthetic $3.00\text{ ha}$ site `SynthHydro-8` ($1.80\text{ ha}$ roof/paving at $C_1 = 0.90$, $1.20\text{ ha}$ turf at $C_2 = 0.35$, design storm $i = 72.0\text{ mm/h}$, $P = 90.0\text{ mm}$, $\text{CN} = 80$).

1. **Composite Rational peak:** $\bar{C} = [0.90(1.80) + 0.35(1.20)] / 3.00 = 0.680$; $Q_p = 0.680(72.0)(3.00)/360 = 0.4080\text{ m}^3/\text{s}$.
2. **SCS depth and volume:** $S = 25{,}400/80 - 254 = 63.50\text{ mm}$, $I_a = 12.70\text{ mm}$, giving $Q_{\text{run}} = (90.0 - 12.70)^2 / (90.0 + 0.8 \times 63.50) = 42.44\text{ mm}$ and $V_{\text{run}} = 0.04244(30{,}000) = 1273.2\text{ m}^3$.
3. **Trapezoidal swale ($b = 1.00\text{ m}, y = 0.40\text{ m}, z = 2.0, S_0 = 0.010, n = 0.030$):** $A_w = 0.720\text{ m}^2$, $P_w = 1.00 + 0.80\sqrt{5} = 2.789\text{ m}$, $R_h = 0.2582\text{ m}$, $V = (1/0.030)(0.2582)^{2/3}(0.100) = 1.352\text{ m/s}$, and $Q_{\text{cap}} = 0.973\text{ m}^3/\text{s} > 0.408\text{ m}^3/\text{s}$.
4. **Orifice outlet check:** If a low-flow orifice ($C_d = 0.62, A_o = 0.045\text{ m}^2$) operates at head $h = 1.40\text{ m}$ under inflow $I = 0.408\text{ m}^3/\text{s}$, then $O_{\text{orif}} = 0.62(0.045)\sqrt{2(9.81)(1.40)} = 0.146\text{ m}^3/\text{s}$, so basin storage rises at $dS/dt = 0.408 - 0.146 = 0.262\text{ m}^3/\text{s}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Hydrologic / Hydraulic Regime | Controlling Parameter | Governing Scaling Law | Dominant Engineering Effect |
| --- | --- | --- | --- |
| Small urban catchment peak | $t_d = t_c$, $A < 80\text{ ha}$ | $Q_p = C i A / 360$ | Impervious cover boosts $C$ $3\times$ and shortens $t_c$ (raising $i$) |
| Low vs. high CN storm depth | $P > 0.2 S$ | $Q_{\text{run}} = (P - 0.2 S)^2 / (P + 0.8 S)$ | Small storms fully absorbed at low CN; high CN tracks $P$ linearly |
| Uniform gravity swale | Roughness $n$, slope $S_0$ | $Q_{\text{cap}} \propto n^{-1} A_w R_h^{2/3} S_0^{1/2}$ | Deeper flow raises both $A_w$ and $R_h$; vegetation growth lifts $n$ |
| Orifice-controlled detention | Head $h < h_{\text{crest}}$ | $O_{\text{orif}} = C_d A_o \sqrt{2 g h} \propto h^{1/2}$ | Weak head growth caps peak discharge across rising storm stages |
| Weir-controlled emergency spill | $h > h_{\text{crest}}$ | $O_{\text{weir}} = C_w L_w (h - h_{\text{crest}})^{3/2}$ | Steep $3/2$-power overflow protects embankment freeboard |

## 6. Model Breakdown & Field Confounders

Rational peaks, SCS curve numbers, Manning uniform flow, and level-pool routing break down under four field confounders:
1. **Antecedent soil moisture and storm temporal shape:** SCS CN shifts substantially between dry (AMC I) and saturated (AMC III) pre-storm soil states, and real front-loaded or multi-peak cloudbursts invalidate constant-intensity Rational storms.
2. **Backwater curves, tailwater submergence, and culvert inlet control:** Downstream junctions or submerged outlets create gradually varied backwater profiles ($dy/dx \neq 0$) that slash actual conveyance below normal-depth Manning capacity.
3. **Debris clogging and erosion scour:** Leaves or sediment blocking small low-flow orifices force premature weir spill, while excessive swale velocity ($V > 1.5\text{–}2.0\text{ m/s}$ on turf) strips lining and alters roughness $n$.
4. **Non-operational boundaries:** All rainfall intensities, curve numbers, and hydraulic parameters (`SynthHydro-8`) are synthetic teaching values; no watershed floodplain permit, culvert sign-off, or municipal drainage approval is implied.
