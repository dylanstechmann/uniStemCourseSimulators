# Concrete Mixture Proportioning and Maturity-Based Curing Arithmetic: Absolute-Volume Batches and Nurse–Saul Strength–Maturity Estimates

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.5.0; unreviewed and formative-only). **Status:** original synthetic calculation-only instructional reading with no field concrete mix recipe, batching ticket, or operational curing approval.

## 1. Calculation-Only Absolute-Volume Batch Proportioning

Proportioning a concrete batch by the **absolute-volume method** begins with a target batch volume and requires the sum of the absolute volumes of water, cement, fine aggregate, coarse aggregate, and entrained air to equal that target:

$$V_w + V_c + V_{fa} + V_{ca} + V_{air} = V_{batch}.$$

Each solid constituent volume is its mass divided by its density, written with a **specific gravity** $G$ relative to water density $\rho_w \approx 1000\text{ kg/m}^3$:

$$V_w = \frac{m_w}{1000}, \qquad V_c = \frac{m_c}{1000 G_c}, \qquad V_{fa} = \frac{m_{fa}}{1000 G_{fa}}, \qquad V_{ca} = \frac{m_{ca}}{1000 G_{ca}}.$$

Air content is specified as a volume percentage $A$ of the batch, so $V_{air} = (A/100)V_{batch}$. The water-to-cement mass ratio fixes $m_w = (w/c)m_c$, and a chosen aggregate split $f_{fa}$ divides the remaining solid aggregate volume between fine and coarse fractions. Solving the volume balance gives the remaining aggregate volume:

$$V_{agg} = V_{batch} - \frac{m_w}{1000} - \frac{m_c}{1000 G_c} - \frac{A}{100}V_{batch},$$

after which $m_{fa} = f_{fa} V_{agg}(1000 G_{fa})$ and $m_{ca} = (1-f_{fa})V_{agg}(1000 G_{ca})$. This is a **calculation-only synthetic exercise**: the numbers are teaching values, not a ready-mix recipe, specification, or field batching instruction. Real mixtures require trial batches, aggregate moisture correction, admixture compatibility, and code/owner approval.

When a batch volume differs from $1.000\text{ m}^3$, every constituent mass scales linearly with the batch volume. Aggregates in the field carry free moisture, so a synthetic moisture adjustment distinguishes wet aggregate mass $m_{wet} = m_{SSD}(1 + MC)$ from absorbed water and adjusts the added mixing water by the free moisture $m_{SSD}(MC - ABS)$. These arithmetic steps are still calculation-only; they do not authorize a field batch or replace plant moisture meters and batching tickets.

## 2. Nurse–Saul Maturity Index and Strength–Maturity Reasoning

Concrete strength gain depends on both temperature and time. The **Nurse–Saul maturity index** accumulates temperature above a datum temperature $T_0$ (often taken as $-10^\circ\text{C}$ in synthetic examples) over a curing history:

$$M = \sum_i (T_i - T_0)\,\Delta t_i = \int (T(t) - T_0)\,dt.$$

$M$ has units of temperature–time, such as $^\circ\text{C}\cdot\text{h}$. Dividing by the temperature interval above the datum at a chosen reference temperature $T_{ref}$ gives the **equivalent age** at that reference:

$$t_{eq} = \frac{M}{T_{ref} - T_0}.$$

A synthetic **strength–maturity calibration** can then map $M$ to an estimated compressive strength. A convenient bounded teaching form is the hyperbolic relation

$$S(M) = S_u \frac{M}{M + M_{50}},$$

where $S_u$ is a synthetic asymptotic strength scale and $M_{50}$ is the maturity index at half that scale. Different calibrations—logarithmic, exponential, or hyperbolic—can fit the same synthetic data over a limited range; the choice is a model assumption, not a universal law. Concrete mixture proportions, cement type, admixtures, curing temperature range, and specimen history all affect the calibration. High early curing temperatures can accelerate early maturity while altering later strength gain, and the Nurse–Saul index assumes a constant datum temperature and a single equivalent temperature–time effect. None of this constitutes a field curing approval, formwork-removal authorization, or acceptance criterion.

## 3. First-Principles Derivation: Volume Closure and Temperature–Time Accumulation

### 3.1 Absolute-Volume Closure and Aggregate Partition

Start with a unit batch volume $V_{batch}$. The water mass follows from the chosen $w/c$ ratio and cement mass: $m_w = (w/c)m_c$. Dividing each mass by its constituent density converts mass balance into volume balance. The cement and water volumes are fixed once $w/c$ and $m_c$ are chosen, and air occupies a specified fraction $A/100$ of the batch. Rearranging the closure $V_w + V_c + V_{fa} + V_{ca} + V_{air} = V_{batch}$ yields $V_{agg} = V_{batch} - V_w - V_c - V_{air}$. Splitting $V_{agg}$ by volume fraction $f_{fa}$ and multiplying by each aggregate's density converts volume back to mass. The arithmetic is exact within the stated synthetic specific gravities and air content; it is not a substitute for laboratory trial mixing.

### 3.2 Nurse–Saul Accumulation and Equivalent Age

If temperature is piecewise constant at $T_i$ over intervals $\Delta t_i$, integration of the rate $(T(t)-T_0)$ gives $M = \sum_i (T_i - T_0)\Delta t_i$ by additivity. Because the index is linear in duration and temperature above the datum, a history at $10^\circ\text{C}$ contributes half as much per hour as a history at $20^\circ\text{C}$ when $T_0 = -10^\circ\text{C}$. Mapping $M$ to equivalent age at $T_{ref} = 20^\circ\text{C}$ divides by $20 - (-10) = 30^\circ\text{C}$, which preserves the same temperature–time product. The datum temperature is an empirical calibration parameter; changing $T_0$ changes both $M$ and the equivalent-age conversion, so $T_0$ must remain fixed within one calibration.

### 3.3 Strength–Maturity Calibration and Diminishing Returns

The hyperbolic model $S(M) = S_u M/(M + M_{50})$ increases monotonically and has diminishing slope

$$\frac{dS}{dM} = \frac{S_u M_{50}}{(M + M_{50})^2}.$$

Early maturity gains produce large strength increments, whereas later increments approach the asymptote $S_u$ slowly. This shape matches the qualitative deceleration of strength gain at later ages, but it does not make the calibration universal: different mixtures require their own fitted $S_u$ and $M_{50}$, and the model should not be extrapolated beyond the temperature and maturity range used for calibration. It is a synthetic reasoning tool for comparing curing histories, not a field acceptance or curing-approval procedure.

## 4. Worked Example: Synthetic 1.000 m³ Batch and Variable-Temperature Curing

Consider a strictly synthetic calculation-only mixture targeting $V_{batch} = 1.000\text{ m}^3$ with water content $m_w = 180.0\text{ kg/m}^3$, $w/c = 0.45$, cement specific gravity $G_c = 3.15$, fine aggregate specific gravity $G_{fa} = 2.65$, coarse aggregate specific gravity $G_{ca} = 2.70$, air content $A = 6.0\%$, and fine aggregate volume fraction $f_{fa} = 0.40$.

1. **Cement and water volumes:** $m_c = 180.0/0.45 = 400.0\text{ kg/m}^3$; $V_w = 180.0/1000 = 0.180\text{ m}^3$; $V_c = 400.0/(3.15 \times 1000) = 0.126984\text{ m}^3$; $V_{air} = 0.060\text{ m}^3$.
2. **Aggregate absolute volume:** $V_{agg} = 1.000 - 0.180 - 0.126984 - 0.060 = 0.633016\text{ m}^3$.
3. **Aggregate masses:** $V_{fa} = 0.40(0.633016) = 0.253206\text{ m}^3$ gives $m_{fa} = 0.253206(2.65)(1000) = 671.0\text{ kg}$; $V_{ca} = 0.60(0.633016) = 0.379810\text{ m}^3$ gives $m_{ca} = 0.379810(2.70)(1000) = 1025.5\text{ kg}$. The synthetic batch total is $180.0 + 400.0 + 671.0 + 1025.5 = 2276.5\text{ kg/m}^3$.
4. **Batch scaling:** A $0.750\text{ m}^3$ batch uses $0.750$ times each mass, giving $m_{c,batch} = 0.750(180.0/0.45) = 300.0\text{ kg}$ of cement and $135.0\text{ kg}$ of water. These are calculation-only scale factors, not field batch instructions.
5. **Maturity index:** With datum $T_0 = -10.0^\circ\text{C}$, a 3-day history of $20.0^\circ\text{C}$ for $24.0\text{ h}$, $10.0^\circ\text{C}$ for $24.0\text{ h}$, and $25.0^\circ\text{C}$ for $24.0\text{ h}$ gives $M = (30.0 + 20.0 + 35.0)(24.0) = 2040.0^\circ\text{C}\cdot\text{h}$.
6. **Equivalent age and strength estimate:** At $T_{ref} = 20.0^\circ\text{C}$, $t_{eq} = 2040.0/30.0 = 68.0\text{ h} = 2.833\text{ days}$. With synthetic $S_u = 50.0\text{ MPa}$ and $M_{50} = 8000.0^\circ\text{C}\cdot\text{h}$, $S = 50.0(2040.0)/(2040.0 + 8000.0) = 10.16\text{ MPa}$. A constant $20.0^\circ\text{C}$ history for 28 days reaches $M = 30.0(24.0)(28) = 20160^\circ\text{C}\cdot\text{h}$ and $S = 50.0(20160)/(20160 + 8000) = 35.80\text{ MPa}$ on the same synthetic calibration.

All mixture and curing values are synthetic teaching values. They are not a real concrete mix recipe and do not authorize field curing, formwork removal, or loading.

## 5. Quantitative Scaling & Regime Comparison Table

| Proportioning / maturity regime | Governing relation | Scaling consequence | Limitation to watch |
| --- | --- | --- | --- |
| Water content and $w/c$ | $m_w = (w/c)m_c$ | Higher $w/c$ changes paste volume and strength | Synthetic values do not define a field recipe |
| Air content | $V_{air} = (A/100)V_{batch}$ | More air displaces aggregate volume | Entrained air requires admixture control in practice |
| Aggregate split | $V_{fa} = f_{fa}V_{agg}$ | Fine fraction trades off with coarse volume | Workability and grading are not modeled |
| Batch volume scaling | All masses scale with $V_{batch}$ | Linear scaling from 1.000 m³ basis | Moisture and plant yield not included |
| Nurse–Saul maturity | $M = \sum(T_i-T_0)\Delta t_i$ | Warmer hours accumulate faster above datum | Datum and temperature range must be fixed |
| Equivalent age | $t_{eq} = M/(T_{ref}-T_0)$ | Converts variable history to reference duration | Assumes single temperature–time factor |
| Strength–maturity | $S = S_u M/(M+M_{50})$ | Diminishing strength gains with maturity | Calibration is mix- and temperature-specific |

## 6. Model Breakdown & Field Confounders

The calculation-only models above break down when treated as field recipes or approvals:

1. **Constituent variability and moisture:** Real cement, aggregates, and water vary in density, grading, and moisture content. Specific gravity and air content must be measured for a real mixture, and wet aggregate moisture changes the added water; the synthetic values here are not field batch tickets.
2. **Admixtures, temperature, and curing history:** Retarders, accelerators, supplementary cementitious materials, and curing method change strength gain. A hyperbolic calibration fitted to one synthetic history cannot predict another mixture, and high early temperature can bias maturity estimates of later strength.
3. **Datum temperature and calibration range:** Nurse–Saul maturity is sensitive to the chosen datum $T_0$ and assumes a single equivalent temperature–time factor. Extrapolating beyond the calibration maturity or temperature range is unsupported, and strength–maturity relationships are empirical fits rather than fundamental laws.
4. **Specimen and structural differences:** Cylinder or cube compressive strength is not identical to in-place structural strength; size effects, consolidation, curing at depth, and load orientation all matter. Maturity estimates therefore require field correlation and verification in real work.
5. **Non-operational boundaries:** This reading is calculation-only and synthetic. It provides no field concrete mix recipe, batching ticket, curing schedule, formwork-removal approval, loading authorization, code compliance, or PE certification. All examples are original teaching models and must not be used as construction instructions.
