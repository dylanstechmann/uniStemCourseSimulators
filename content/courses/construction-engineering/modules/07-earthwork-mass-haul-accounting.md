# Site Earthwork and Mass-Haul Accounting: Bank–Loose–Compacted Volumes and Haul Moments

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no contractor bid pricing, earthmoving fleet dispatch, or excavation safety authority.

## 1. Dry-Soil Mass Conservation Across Earthwork States

Excavating, hauling, and compacting soil alters bulk porosity without changing solid mineral mass (neglecting moisture change). Earthwork accounting separates three volume bases strictly:
- **Bank volume ($V_B$, $\text{bm}^3$):** undisturbed in-situ soil at dry unit weight $\gamma_{d,B}$.
- **Loose volume ($V_L$, $\text{lm}^3$):** excavated, aerated soil in buckets or haul beds at $\gamma_{d,L} < \gamma_{d,B}$.
- **Compacted volume ($V_C$, $\text{cm}^3$):** engineered embankment fill rolled to higher dry unit weight $\gamma_{d,C}$.

Conserving dry solid weight $W_s = \gamma_d V$ establishes exact state conversions via **swell factor** $S_w$ and **shrinkage factor** $S_h$:

$$V_B \gamma_{d,B} = V_L \gamma_{d,L} = V_C \gamma_{d,C},$$
$$V_L = V_B (1 + S_w) \quad \left(1 + S_w = \frac{\gamma_{d,B}}{\gamma_{d,L}}\right), \qquad V_C = V_B (1 - S_h) \implies V_{B,\text{req}} = \frac{V_C}{1 - S_h} = V_C \frac{\gamma_{d,C}}{\gamma_{d,B}}.$$

Two accounting traps corrupt cut–fill ledgers: adding loose bucket volumes directly to compacted fill volumes (20%–40% error) and dividing compacted fill by $(1 + S_h)$ instead of $(1 - S_h)$, which violates solid-mass conservation.

## 2. Mass-Haul Ordinates and Haul-Cycle Productivity

Along a linear site alignment ($x_0, x_1, \dots, x_n$), converting compacted fill into **equivalent bank volume** $V_{\text{fill},B,i} = V_{\text{fill},C,i} / (1 - S_h)$ defines the cumulative **mass-haul ordinate** $M_k = \sum_{i=1}^k (V_{\text{cut},i} - V_{\text{fill},B,i})$ ($\text{bm}^3$). Rising slopes mark net excavation (cut), falling slopes mark net embankment (fill), any horizontal chord ($M_a = M_b$) closes a **balance loop** with zero net import/export, and terminal values $M_n > 0$ or $M_n < 0$ denote net waste or borrow. Hauling volume $V_{\text{OH}}$ beyond free-haul distance $d_{\text{free}}$ at average distance $\bar{d} > d_{\text{free}}$ incurs overhaul moment $\text{OH} = V_{\text{OH}}(\bar{d} - d_{\text{free}})$.

For haul units of loose bed capacity $V_{\text{truck},L}$, cycle time $T_{\text{cyc}}$ ($\text{min}$), and operational efficiency $\eta \in (0, 1]$, hourly loose and equivalent bank production satisfy:

$$Q_L = \frac{60\,\eta}{T_{\text{cyc}}} V_{\text{truck},L} \quad [\text{lm}^3/\text{h}], \qquad Q_B = \frac{Q_L}{1 + S_w} \quad [\text{bm}^3/\text{h}],$$

with payload mass $M_{\text{pay}}$ capping effective fill at $V_{\text{eff},L} = \min(V_{\text{truck},L}, M_{\text{pay}}/\rho_{\text{moist},L})$.

## 3. First-Principles Derivation: Void-Ratio State Conservation, Cumulative Mass-Haul Integrals, Centroid-Distance Overhaul Proof, and Balance-Line Shifting

### 3.1 Void-Ratio Derivation of Swell and Shrinkage

Let an earthwork parcel contain constant mineral solid volume $V_s$ and specific gravity $G_s$ (solid dry weight $W_s = G_s \gamma_w V_s$). In any porosity state with void ratio $e = V_v / V_s$, total volume is $V = V_s(1 + e)$ and dry unit weight is $\gamma_d = W_s / V = \frac{G_s \gamma_w}{1 + e}$. Eliminating $V_s$ across bank ($B$), loose ($L$), and compacted ($C$) states proves that swell and shrinkage are strictly void-ratio transformations:

$$1 + S_w = \frac{V_L}{V_B} = \frac{1 + e_L}{1 + e_B} = \frac{\gamma_{d,B}}{\gamma_{d,L}}, \qquad 1 - S_h = \frac{V_C}{V_B} = \frac{1 + e_C}{1 + e_B} = \frac{\gamma_{d,B}}{\gamma_{d,C}}.$$

Because water added or evaporated during rolling alters bulk wet unit weight $\gamma_{\text{wet}} = \gamma_d(1 + w)$ without changing $V_s$, earthwork volume balancing must always use **dry** unit weights $\gamma_d$ rather than wet unit weights!

### 3.2 Continuous Mass-Haul Cumulative Integral and Grade-Point Extrema

Let cross-sectional cut area $A_{\text{cut}}(x)$ and compacted fill area $A_{\text{fill},C}(x)$ vary continuously along alignment station $x$. Converting fill to bank equivalent via $1/(1 - S_h)$ yields the continuous **mass-haul function**:

$$V(x) = \int_0^x \left[A_{\text{cut}}(\xi) - \frac{A_{\text{fill},C}(\xi)}{1 - S_h}\right] d\xi.$$

By the Fundamental Theorem of Calculus, $V'(x) = A_{\text{cut}}(x) - A_{\text{fill},B}(x)$. Consequently:
- Local maxima ($V'(x) = 0, V''(x) < 0$) mark **cut-to-fill grade transitions** where haul proceeds forward (left to right);
- Local minima ($V'(x) = 0, V''(x) > 0$) mark **fill-to-cut transitions** where haul proceeds backward (right to left);
- Discrete station increments between $x_i$ and $x_{i+1}$ ($\Delta x_i$) are approximated by average-end-area $\Delta V_i = \frac{\Delta x_i}{2}(A_i + A_{i+1})$ or Simpson's prismoidal rule $\Delta V_i = \frac{\Delta x_i}{6}(A_i + 4 A_{\text{mid}} + A_{i+1})$ when cross-sections taper nonlinearly.

### 3.3 Area-Under-Curve Proof of Free-Haul vs. Overhaul Centroid Distance

Consider a single balanced cut–fill loop above a horizontal balance line $V = V_0$ spanning $[x_1, x_2]$ with peak ordinate $V_{\max}$ (total loop volume $V_{\text{loop}} = V_{\max} - V_0$). Slice the loop horizontally into infinitesimal bank parcels $dv$ excavated on the rising cut limb at station $x_{\text{cut}}(v)$ and placed on the falling fill limb at station $x_{\text{fill}}(v)$. Each parcel travels exact haul distance $d(v) = x_{\text{fill}}(v) - x_{\text{cut}}(v)$, so total haul moment integrates by Fubini's theorem to the exact geometric area enclosed inside the loop:

$$\mathcal{H}_{\text{tot}} = \int_{V_0}^{V_{\max}} \left[x_{\text{fill}}(v) - x_{\text{cut}}(v)\right] dv = \int_{x_1}^{x_2} \left[V(x) - V_0\right] dx = V_{\text{loop}}\,\bar{d}.$$

Because $d(v)$ decreases monotonically from $x_2 - x_1$ at the base ($v = V_0$) to $0$ at the peak ($v = V_{\max}$), a unique horizontal chord at height $v = V_f$ spans exact free-haul width $x_{\text{fill}}(V_f) - x_{\text{cut}}(V_f) = d_{\text{free}}$. Parcels above $V_f$ ($V_{\text{FH}} = V_{\max} - V_f$) haul free of charge, whereas parcels below $V_f$ ($V_{\text{OH}} = V_f - V_0$) travel average distance $\bar{d}_{\text{OH}} = \frac{1}{V_{\text{OH}}}\int_{V_0}^{V_f} d(v)\,dv$ (the horizontal distance between the cut and fill centroids of the overhauled band!), yielding exact overhaul moment:

$$\text{OH} = \int_{V_0}^{V_f} \left[d(v) - d_{\text{free}}\right] dv = V_{\text{OH}}\left(\bar{d}_{\text{OH}} - d_{\text{free}}\right).$$

### 3.4 Balance-Line Shifting and Limit of Economic Haul (LEH)

When a long loop exceeds economic haul distance, shifting the balance line upward by $\Delta V$ replaces hauling $\Delta V$ over loop base width $d$ (at unit overhaul rate $c_{\text{OH}}$ per $\text{bm}^3\cdot\text{m}$) with wasting $\Delta V$ of cut (unit cost $c_w$ per $\text{bm}^3$) and importing $\Delta V$ of equivalent bank borrow (unit cost $c_b$ per $\text{bm}^3$, or $c_{b,L}(1 + S_w)$ if borrow is priced per loose trucked $\text{lm}^3$). Equating marginal haul cost to waste-plus-borrow cost defines the **Limit of Economic Haul (LEH)**:

$$c_{\text{OH}}(\text{LEH} - d_{\text{free}}) = c_b + c_w \implies \text{LEH} = d_{\text{free}} + \frac{c_b + c_w}{c_{\text{OH}}}.$$

In multi-loop alignments with alternating cut and fill peaks, the optimal balance line satisfies $\sum d_{\text{forward}} = \sum d_{\text{backward}}$ across adjoining loops so shifting the line vertically yields zero net change in total haul cost.

## 4. Worked Example: Cut–Fill Ledger, Overhaul Moment, and Economic Haul Limit

Evaluate synthetic corridor `SynthGrade-7` with $\gamma_{d,B} = 17.0\text{ kN/m}^3$, $\gamma_{d,L} = 13.6\text{ kN/m}^3$, and $\gamma_{d,C} = 18.7\text{ kN/m}^3$.

1. **Swell and shrinkage:** $1 + S_w = 17.0/13.6 = 1.250$ ($S_w = 25.0\%$), and $1 - S_h = 17.0/18.7 = 0.9091$ ($S_h = 9.09\%$), so $1.00\text{ cm}^3$ of compacted fill demands $1.100\text{ bm}^3$ of bank cut.
2. **Station-by-station ledger:**
   - Segment 1 ($0\text{–}200\text{ m}$): Cut $3300\text{ bm}^3$, Fill $1000\text{ cm}^3$ ($1100\text{ bm}^3$) $\implies M_1 = +2200\text{ bm}^3$.
   - Segment 2 ($200\text{–}400\text{ m}$): Cut $500\text{ bm}^3$, Fill $2500\text{ cm}^3$ ($2750\text{ bm}^3$) $\implies M_2 = -50\text{ bm}^3$.
   - Segment 3 ($400\text{–}600\text{ m}$): Cut $200\text{ bm}^3$, Fill $1500\text{ cm}^3$ ($1650\text{ bm}^3$) $\implies M_3 = -1500\text{ bm}^3$ (net borrow deficit $1500\text{ bm}^3 = 1875\text{ lm}^3$).
3. **Overhaul, LEH, and truck rate:** Moving $1200\text{ bm}^3$ over $\bar{d} = 450\text{ m}$ ($d_{\text{free}} = 150\text{ m}$) yields $\text{OH} = 1200(300) = 360.0\text{ bm}^3\cdot\text{km}$. If waste costs $c_w = 1.65\text{ units}/\text{bm}^3$, loose borrow costs $c_{b,L} = 4.20\text{ units}/\text{lm}^3$ ($c_b = 4.20 \times 1.25 = 5.25\text{ units}/\text{bm}^3$), and $c_{\text{OH}} = 0.015\text{ units}/(\text{bm}^3\cdot\text{m})$, then $\text{LEH} = 150 + (5.25 + 1.65)/0.015 = 610.0\text{ m}$. A $15.0\text{ lm}^3$ truck ($T_{\text{cyc}} = 12.0\text{ min}, \eta = 0.80$) delivers $Q_L = 60.0\text{ lm}^3/\text{h}$ ($Q_B = 48.0\text{ bm}^3/\text{h}$).

## 5. Quantitative Scaling & Regime Comparison Table

| Earthwork / Mass-Haul Regime | Controlling Parameter | Governing Relation | Operational Impact |
| --- | --- | --- | --- |
| Rock blast cut ($S_w \approx 0.40\text{–}0.60$) | $\gamma_{d,C} < \gamma_{d,B}$ (net swell) | $V_C > V_B$ ($S_h < 0$) | Blasted rock expands permanently; less bank cut fills embankment |
| Soft clay/silt fill ($S_h \approx 0.10\text{–}0.20$) | $\gamma_{d,C} > \gamma_{d,B}$ | $V_{B,\text{req}} = V_C / (1 - S_h)$ | Requires $11\%\text{–}25\%$ extra bank excavation per compacted unit |
| Short loop ($L_{\text{loop}} \le d_{\text{free}}$) | $d(v) \le d_{\text{free}}$ everywhere | $\text{OH} = 0$ | Balanced internally at zero overhaul surcharge |
| Long loop ($L_{\text{loop}} > \text{LEH}$) | $c_{\text{OH}}(d - d_{\text{free}}) > c_b + c_w$ | Shift balance line upward | Cheaper to waste cut and import local borrow than haul end-to-end |
| Mass-limited wet haul | $\rho_{\text{moist},L} V_{\text{truck},L} > M_{\text{pay}}$ | $V_{\text{eff},L} = M_{\text{pay}} / \rho_{\text{moist},L}$ | Heavy wet clay hits truck axle limits before filling bed volume |

## 6. Model Breakdown & Field Confounders

Idealized mass-haul integration and constant-factor conversions break down under four field confounders:
1. **Topsoil stripping, unsuitable organic pockets, and moisture shifts:** Stripped organic topsoil cannot serve as structural fill, wet clay requires drying or lime conditioning to reach Proctor optimum moisture, and varying lithology changes $S_w$ and $S_h$ station by station.
2. **Average-end-area overestimation on curved or tapered cuts:** When cross-sectional areas change sharply (e.g., daylighting into a zero-area grade point), average-end-area overestimates pyramid/cone volume by up to $50\%$ relative to the prismoidal formula.
3. **Haul-road rolling resistance, grades, and queuing bunching:** Steep temporary ramps and wet subgrades cut truck speed and cycle efficiency $\eta$ nonlinearly, while excavator–truck mismatch causes queue wait-time growth.
4. **Non-operational boundaries:** All volumes, rates, and unit costs (`SynthGrade-7`) are synthetic accounting exercises; no bidding estimate, fleet dispatch order, or excavation permit is implied.
