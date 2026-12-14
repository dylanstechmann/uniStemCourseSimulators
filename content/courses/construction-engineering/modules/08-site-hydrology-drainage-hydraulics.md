# Site Hydrology and Drainage Hydraulics: Rational Runoff, SCS Retention, Manning Flow, and Detention

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no floodplain permit, municipal stormwater sign-off, or dam-safety authority.

## 1. Rational Method Peak Discharge and Composite Land Cover

Grading pads, roofs, and paved yards replace infiltrative soil with low-permeability surfaces, increasing both peak runoff rate and total storm volume. For small synthetic site catchments (typically $< 80\text{ ha}$) under uniform storm intensity $i$ lasting at least the catchment time of concentration $t_c$, the **Rational formula** estimates peak discharge $Q_p$:

$$Q_p = C\, i\, A \quad (\text{consistent units}), \qquad Q_p = \frac{C\, i_{\text{mm/h}}\, A_{\text{ha}}}{360} \quad [\text{m}^3/\text{s}],$$

where $C \in (0, 1]$ is the dimensionless runoff coefficient (e.g., $C \approx 0.20\text{–}0.35$ for vegetated turf vs. $C \approx 0.80\text{–}0.95$ for roofs and asphalt), $i_{\text{mm/h}}$ is rainfall intensity ($\text{mm/h}$), and $A_{\text{ha}}$ is catchment area in hectares ($1\text{ ha} = 10{,}000\text{ m}^2$, and $1\text{ h} = 3600\text{ s}$, giving $10{,}000 / (1000 \times 3600) = 1/360$). For mixed subcatchments, the area-weighted composite coefficient is:

$$\bar{C} = \frac{\sum_j C_j A_j}{\sum_j A_j}.$$

The Rational model yields only a peak flow rate $Q_p$; it does not produce a full runoff volume hydrograph or account for storage routing.

## 2. SCS Curve Number Retention and Direct Runoff Depth

To estimate cumulative storm runoff depth $Q_{\text{run}}$ ($\text{mm}$) from total storm precipitation $P$ ($\text{mm}$), the Soil Conservation Service (SCS) Curve Number ($\text{CN} \in (0, 100]$) parameterizes potential maximum soil retention $S$ ($\text{mm}$) and initial abstraction $I_a = 0.2\,S$:

$$S = \frac{25{,}400}{\text{CN}} - 254 \quad [\text{mm}], \qquad Q_{\text{run}} = \begin{cases} 0 & \text{if } P \le 0.2\,S, \\[4pt] \dfrac{(P - 0.2\,S)^2}{P + 0.8\,S} & \text{if } P > 0.2\,S. \end{cases}$$

When $\text{CN} = 100$ (idealized zero-abstraction impervious sheet), $S = 0$ and $Q_{\text{run}} = P$; lowering $\text{CN}$ from $90$ to $70$ boosts storage $S$ from $28.2\text{ mm}$ to $108.9\text{ mm}$, absorbing small storms entirely before runoff initiates. Multiplying $Q_{\text{run}}$ ($\text{mm}$) by $10^{-3}\text{ m/mm} \times A_{\text{m}^2}$ yields total runoff volume $V_{\text{run}}$ ($\text{m}^3$).

## 3. Open-Channel Conveyance via Manning's Equation and Detention Balance

Drainage swales and storm culverts convey surface runoff by gravity under steady uniform open-channel flow. Manning's empirical resistance relation links cross-sectional mean velocity $V$ ($\text{m/s}$) to channel roughness $n$, longitudinal bed slope $S_0$ ($\text{m/m}$), and **hydraulic radius** $R_h = A_w / P_w$ (wetted cross-sectional area divided by wetted perimeter):

$$V = \frac{1}{n} R_h^{2/3} S_0^{1/2}, \qquad Q_{\text{cap}} = V A_w = \frac{1}{n} A_w R_h^{2/3} S_0^{1/2}.$$

For a trapezoidal swale of bottom width $b$, flow depth $y$, and side slope $z:1$ ($z$ horizontal to $1$ vertical):
$$A_w = (b + z y) y, \qquad P_w = b + 2 y\sqrt{1 + z^2}.$$

When post-development peak inflow $Q_{\text{in}}$ exceeds downstream culvert capacity $Q_{\text{out}}$, a detention basin stores the excess volume over storm duration $\Delta t$:

$$\Delta V_{\text{store}} = \int (Q_{\text{in}}(t) - Q_{\text{out}}(t))\,dt \approx \left(\bar{Q}_{\text{in}} - \bar{Q}_{\text{out}}\right)\Delta t.$$

## 4. Worked Example: Composite Rational Flow, SCS Volume, and Trapezoidal Swale

Evaluate a synthetic $3.00\text{ ha}$ site (`SynthHydro-8`) composed of $1.80\text{ ha}$ roof/paving ($C_1 = 0.90$) and $1.20\text{ ha}$ gravel/turf ($C_2 = 0.35$) under a design storm of $i = 72.0\text{ mm/h}$ and total storm rainfall $P = 90.0\text{ mm}$ ($\text{CN} = 80$).

1. **Composite Rational peak discharge:**
   $$\bar{C} = \frac{0.90(1.80) + 0.35(1.20)}{3.00} = \frac{1.62 + 0.42}{3.00} = 0.680,$$
   $$Q_p = \frac{0.680 \times 72.0 \times 3.00}{360} = 0.4080\text{ m}^3/\text{s}.$$
2. **SCS direct runoff depth and volume:**
   $$S = \frac{25{,}400}{80} - 254 = 317.5 - 254 = 63.50\text{ mm}, \qquad I_a = 0.2(63.50) = 12.70\text{ mm}.$$
   Since $P = 90.0 > 12.70\text{ mm}$:
   $$Q_{\text{run}} = \frac{(90.0 - 12.70)^2}{90.0 + 0.8(63.50)} = \frac{77.30^2}{140.8} = \frac{5975.29}{140.8} = 42.44\text{ mm},$$
   producing total site runoff volume $V_{\text{run}} = 0.04244\text{ m} \times 30{,}000\text{ m}^2 = 1273.2\text{ m}^3$.
3. **Trapezoidal grassed swale capacity:** Check a swale with $b = 1.00\text{ m}$, $y = 0.40\text{ m}$, side slopes $z = 2.0$, bed slope $S_0 = 0.010$, and $n = 0.030$:
   $$A_w = (1.00 + 2.0 \times 0.40)(0.40) = 0.720\text{ m}^2, \qquad P_w = 1.00 + 2(0.40)\sqrt{5} = 2.7889\text{ m},$$
   $$R_h = \frac{0.720}{2.7889} = 0.2582\text{ m}, \qquad V = \frac{1}{0.030}(0.2582)^{2/3}(0.010)^{1/2} = 33.333(0.4055)(0.100) = 1.3516\text{ m/s},$$
   giving $Q_{\text{cap}} = 1.3516 \times 0.720 = 0.973\text{ m}^3/\text{s} > 0.408\text{ m}^3/\text{s}$ (adequate conveyance margin).

## 5. Model Assumptions and Non-Operational Boundaries

Rational $Q_p = CiA$ assumes spatially uniform rainfall intensity over duration $t_c$ and ignores channel attenuation. Manning's equation assumes steady uniform normal depth (free from backwater tailwater chokepoints or supercritical hydraulic jumps). All rainfall and curve numbers here are synthetic; no watershed floodplain permit, culvert certification, or municipal drainage approval is implied.
