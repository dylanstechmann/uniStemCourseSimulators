# Site Earthwork and Mass-Haul Accounting: Bank–Loose–Compacted Volumes and Haul Moments

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no contractor bid pricing, earthmoving fleet dispatch, or excavation safety authority.

## 1. Dry-Soil Mass Conservation Across Earthwork States

Excavating, hauling, and compacting site soil alters bulk porosity without changing solid mineral mass (neglecting moisture gain or loss). Tracking earthwork requires keeping three distinct volume bases strictly separate:
- **Bank volume ($V_B$, $\text{bm}^3$):** undisturbed in-situ soil volume at dry unit weight $\gamma_{d,B}$.
- **Loose volume ($V_L$, $\text{lm}^3$):** excavated, aerated soil in buckets or haul beds at lower dry unit weight $\gamma_{d,L} < \gamma_{d,B}$.
- **Compacted volume ($V_C$, $\text{cm}^3$):** engineered embankment fill rolled to higher dry unit weight $\gamma_{d,C}$.

Conserving total dry solid weight $W_s = \gamma_d V$ across states gives exact conversion identities:

$$V_B \gamma_{d,B} = V_L \gamma_{d,L} = V_C \gamma_{d,C}.$$

Defining the **swell factor** $S_w$ (percent expansion from bank to loose) and **shrinkage factor** $S_h$ (fractional contraction from bank to compacted) from dry densities:

$$V_L = V_B (1 + S_w), \qquad 1 + S_w = \frac{\gamma_{d,B}}{\gamma_{d,L}},$$
$$V_C = V_B (1 - S_h) = V_B \frac{\gamma_{d,B}}{\gamma_{d,C}} \implies V_{B,\text{req}} = \frac{V_C}{1 - S_h} = V_C \frac{\gamma_{d,C}}{\gamma_{d,B}}.$$

Notice the two classic accounting traps: (1) adding loose bucket volumes directly to compacted fill volumes ignores porosity change and misbalances cut/fill ledgers by $20\%\text{–}40\%$; and (2) dividing bank-to-compacted by $(1 + S_h)$ instead of multiplying or dividing by $(1 - S_h)$ violates solid conservation.

## 2. Mass-Haul Ordinates, Free-Haul, and Overhaul Moments

Along a linear site alignment (stations $x_0, x_1, \dots, x_n$), every station interval $i$ has a net cut volume $V_{\text{cut},i}$ (measured in bank $\text{bm}^3$) and a compacted fill requirement $V_{\text{fill},C,i}$ converted into **equivalent bank volume** $V_{\text{fill},B,i} = V_{\text{fill},C,i} / (1 - S_h)$. Defining cut as positive and fill as negative, the cumulative **mass-haul ordinate** $M_k$ at station $k$ is:

$$M_k = \sum_{i=1}^k \left(V_{\text{cut},i} - V_{\text{fill},B,i}\right) \quad [\text{bm}^3].$$

Key properties of a mass-haul diagram:
- Rising segments ($M_k$ increasing) denote net excavation (cut); falling segments denote net embankment (fill).
- Between any two stations where $M_a = M_b$ (a **balance loop**), cut and equivalent-bank fill balance exactly internally with zero net borrow or waste.
- If the alignment finishes at $M_n > 0$, excess bank soil must be wasted off-site; if $M_n < 0$, $-M_n\text{ bm}^3$ of borrow soil must be imported.
- Across a balanced loop spanning horizontal width $L_{\text{loop}}$ and peak height $V_{\text{loop}}$, any earth moved within a specified free-haul distance $d_{\text{free}}$ incurs base excavation/placement effort, whereas volume $V_{\text{OH}}$ hauled beyond $d_{\text{free}}$ at average haul distance $\bar{d} > d_{\text{free}}$ generates an **overhaul moment**:

$$\text{OH} = V_{\text{OH}} \left(\bar{d} - d_{\text{free}}\right) \quad [\text{bm}^3\cdot\text{m} \text{ or } \text{bm}^3\cdot\text{km}].$$

## 3. Haul-Cycle Productivity Accounting

Evaluating earthmoving throughput depends on matching haul-unit capacity in **loose volume** $V_{\text{truck},L}$ (or payload mass limit!) against bank-volume demand. For cycle time $T_{\text{cyc}}$ ($\text{min}$, summing load, haul, dump, return, and wait) and operational efficiency factor $\eta \in (0, 1]$ (accounting for non-productive minutes per hour), hourly loose delivery and equivalent bank production are:

$$Q_L = \frac{60\,\eta}{T_{\text{cyc}}}\, V_{\text{truck},L} \quad [\text{lm}^3/\text{h}], \qquad Q_B = \frac{Q_L}{1 + S_w} \quad [\text{bm}^3/\text{h}].$$

If moist soil has bulk unit weight $\gamma_{\text{moist},L}$, mass payload $M_{\text{pay}}$ can restrict fill below geometric struck/heaped volume: $V_{\text{eff},L} = \min(V_{\text{truck},L}, M_{\text{pay}} / \rho_{\text{moist},L})$.

## 4. Worked Example: Cut–Fill Balance, Shrinkage, and Overhaul Moment

Consider a synthetic 4-zone linear utility corridor (`SynthGrade-7`) in soil with in-situ dry unit weight $\gamma_{d,B} = 17.0\text{ kN/m}^3$, loose dry unit weight $\gamma_{d,L} = 13.6\text{ kN/m}^3$, and compacted fill dry unit weight $\gamma_{d,C} = 18.7\text{ kN/m}^3$.

1. **Swell and shrinkage factors:**
   - $1 + S_w = 17.0 / 13.6 = 1.250 \implies S_w = 0.250$ ($25.0\%$ swell).
   - $1 - S_h = 17.0 / 18.7 = 0.9091 \implies S_h = 0.09091$ ($9.09\%$ shrinkage).
   Equivalently, $1.00\text{ cm}^3$ of compacted fill requires $18.7 / 17.0 = 1.100\text{ bm}^3$ of bank cut!
2. **Station-by-station mass-haul ledger:**
   - Segment 1 ($0\text{–}200\text{ m}$): Cut $= 3300\text{ bm}^3$, Compacted Fill $= 1000\text{ cm}^3$ ($1100\text{ bm}^3$ equiv.) $\implies \Delta M_1 = +2200\text{ bm}^3$, $M_1 = +2200\text{ bm}^3$.
   - Segment 2 ($200\text{–}400\text{ m}$): Cut $= 500\text{ bm}^3$, Compacted Fill $= 2500\text{ cm}^3$ ($2750\text{ bm}^3$ equiv.) $\implies \Delta M_2 = -2250\text{ bm}^3$, $M_2 = -50\text{ bm}^3$.
   - Segment 3 ($400\text{–}600\text{ m}$): Cut $= 200\text{ bm}^3$, Compacted Fill $= 1500\text{ cm}^3$ ($1650\text{ bm}^3$ equiv.) $\implies \Delta M_3 = -1450\text{ bm}^3$, $M_3 = -1500\text{ bm}^3$.
   Because $M_3 = -1500\text{ bm}^3$, the site faces a **net borrow deficit of $1500\text{ bm}^3$** (equal to $1500 \times 1.25 = 1875\text{ lm}^3$ of loose trucked import!).
3. **Overhaul moment on a separate balanced loop:** Suppose a single balanced loop moves $1200\text{ bm}^3$ across an average haul distance $\bar{d} = 450\text{ m}$ where free haul is $d_{\text{free}} = 150\text{ m}$. Then overhaul moment is:
   $$\text{OH} = 1200 \times (450 - 150) = 360{,}000\text{ bm}^3\cdot\text{m} = 360.0\text{ bm}^3\cdot\text{km}.$$
4. **Truck productivity:** A dump truck with $V_{\text{truck},L} = 15.0\text{ lm}^3$ running a $T_{\text{cyc}} = 12.0\text{ min}$ cycle at $\eta = 0.80$ delivers $Q_L = (60 \times 0.80 / 12.0) \times 15.0 = 60.0\text{ lm}^3/\text{h}$, which equals $Q_B = 60.0 / 1.250 = 48.0\text{ bm}^3/\text{h}$.

## 5. Model Assumptions and Non-Operational Boundaries

Mass-haul ledgers assume uniform soil swell/shrinkage across strata, zero organic topsoil stripping loss unless explicitly deducted, and unimpeded haul-road grades. Real earthwork requires geotechnical moisture-density Proctor curves, rock-ripping classification, and shoring plans. All figures are synthetic accounting exercises; no bidding estimate, truck dispatching schedule, or excavation permit is implied.
