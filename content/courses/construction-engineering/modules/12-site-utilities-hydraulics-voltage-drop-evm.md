# Site Utility Routing and Earned-Value Tracking: Pipe Head Loss, Feeder Drop, and EVM

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no electrical utility interconnection approval, plumbing code sign-off, or financial audit authority.

## 1. Pressurized Pipe Head Loss: Darcy–Weisbach and Hazen–Williams

Temporary and permanent site water supply lines must deliver target flow $Q$ over trench length $L$ and pipe internal diameter $D$ without excessive pressure drop $\Delta p = \rho g h_f$. Two complementary head-loss relations quantify pipe friction:

1. **Darcy–Weisbach equation (physically general across fluids and temperatures):**
   $$h_f = f \frac{L}{D} \frac{V^2}{2g}, \qquad V = \frac{4 Q}{\pi D^2},$$
   where $f$ is the dimensionless Darcy friction factor (from Moody/Colebrook roughness and Reynolds number) and $g = 9.81\text{ m/s}^2$. Because $V \propto Q / D^2$, head loss scales extraordinarily steeply with diameter: $h_f \propto Q^2 / D^5$!
2. **Hazen–Williams equation (empirical water-supply sizing near ambient temperature):**
   $$h_f = 10.67\, L\, Q^{1.852}\, C_{\text{HW}}^{-1.852}\, D^{-4.87} \quad [\text{m, with } L, D \text{ in m},\; Q \text{ in m}^3/\text{s}],$$
   where $C_{\text{HW}}$ is a dimensionless smoothness coefficient (e.g., $C_{\text{HW}} = 140\text{–}150$ for smooth polymer pipe vs. $100$ for aged corroded iron). Notice again the near-$D^{-5}$ sensitivity: increasing pipe diameter by just $25\%$ ($1.25^{-4.87} = 0.337$) cuts friction head loss by roughly two-thirds.

## 2. Site Feeder Voltage Drop

Site electrical feeders supplying temporary workshops or modular buildings experience ohmic and reactive line drop over one-way cable length $L$ carrying load current $I$ at power factor $\cos\phi$:
- **Single-phase two-wire circuit (round-trip length $2L$):**
  $$\Delta V_{1\phi} = 2\, I\, L\, R'_{\text{eff}} \quad [\text{V}],$$
- **Balanced three-phase circuit (line-to-line drop):**
  $$\Delta V_{3\phi} = \sqrt{3}\, I\, L\, \left(R'\cos\phi + X'\sin\phi\right) \quad [\text{V}],$$
where $R'$ and $X'$ are conductor resistance and reactance per unit length ($\Omega/\text{m}$ or $\Omega/\text{km}$). Dividing $\Delta V$ by nominal source voltage $V_{\text{nom}}$ gives fractional voltage drop ($\Delta V / V_{\text{nom}}$), commonly kept below synthetic serviceability bounds ($3\%\text{–}5\%$) to prevent motor stalling.

## 3. Earned Value Management (EVM) Cost and Schedule Tracking

Tracking construction progress on paper expenditures alone misleads managers: spending less than planned may simply mean work is behind schedule! **Earned Value Management** separates physical accomplishment from cash burn using three currency-unit ledgers at reporting time $t$:
- **Planned Value ($\text{PV}$):** budgeted cost of work *scheduled* to be completed by $t$.
- **Earned Value ($\text{EV}$):** budgeted cost of work *actually performed* by $t$.
- **Actual Cost ($\text{AC}$):** real cost *incurred* to accomplish $\text{EV}$.
- **Budget at Completion ($\text{BAC}$):** total baseline budget.

From these three numbers follow exact variance and dimensionless performance indices:

$$\text{CV} = \text{EV} - \text{AC}, \qquad \text{SV} = \text{EV} - \text{PV},$$
$$\text{CPI} = \frac{\text{EV}}{\text{AC}}, \qquad \text{SPI} = \frac{\text{EV}}{\text{PV}}, \qquad \text{EAC}_{\text{typ}} = \frac{\text{BAC}}{\text{CPI}}.$$

A project with $\text{CPI} < 1.0$ is over budget per unit of work completed; $\text{SPI} < 1.0$ is behind schedule in budgeted work volume (though non-critical work ahead of schedule can mask critical-path delays in aggregate $\text{SPI}$!).

## 4. Worked Example: Trench Head Loss, Feeder Drop, and EVM Forecast

Evaluate a synthetic utility corridor (`SynthUtil-12`) with a $L = 240.0\text{ m}$ HDPE water line ($D = 0.100\text{ m}$, Darcy $f = 0.020$) carrying $Q = 0.01571\text{ m}^3/\text{s}$ ($V = 2.00\text{ m/s}$), a $120.0\text{ m}$ single-phase $240\text{ V}$ feeder ($I = 40.0\text{ A}$, $R'_{\text{eff}} = 0.80\text{ m}\Omega/\text{m}$), and Month-3 EVM data ($\text{BAC} = 600{,}000$, $\text{PV} = 250{,}000$, $\text{EV} = 200{,}000$, $\text{AC} = 250{,}000$ synthetic cost units).

1. **Darcy–Weisbach friction loss:**
   $$h_f = 0.020 \left(\frac{240.0}{0.100}\right) \frac{2.00^2}{2(9.81)} = 48.0 \times \frac{4.00}{19.62} = 9.786\text{ m}\text{ of water} \quad (\Delta p = 9.81 \times 9.786 = 96.0\text{ kPa}).$$
   For comparison, Hazen–Williams with $C_{\text{HW}} = 140$ gives $h_f = 10.67(240.0)(0.01571)^{1.852}(140)^{-1.852}(0.100)^{-4.87} = 9.33\text{ m}$.
2. **Single-phase voltage drop:**
   $$\Delta V_{1\phi} = 2(40.0)(120.0)(0.80 \times 10^{-3}) = 7.68\text{ V}, \qquad \frac{\Delta V_{1\phi}}{240} = 3.20\%.$$
3. **EVM status and forecast:**
   - $\text{CV} = 200{,}000 - 250{,}000 = -50{,}000$ (cost overrun); $\text{SV} = 200{,}000 - 250{,}000 = -50{,}000$ (behind schedule).
   - $\text{CPI} = 200{,}000 / 250{,}000 = 0.800$, $\text{SPI} = 200{,}000 / 250{,}000 = 0.800$.
   - Assuming current cost efficiency persists: $\text{EAC}_{\text{typ}} = 600{,}000 / 0.800 = 750{,}000$ units (projected $+150{,}000$ overrun). Notice that comparing $\text{AC}$ against $\text{PV}$ ($250{,}000$ vs. $250{,}000$) would have falsely appeared "on budget"!

## 5. Model Assumptions and Non-Operational Boundaries

Darcy–Weisbach assumes steady incompressible full-pipe flow and excludes minor fitting losses unless $K$-factors are added; feeder voltage drop uses lumped steady resistance/reactance and neglects fault short-circuit transients. EVM aggregates monetary work across tasks without tracking critical-path float separately. All values are synthetic teaching models; no utility permit, electrical installation instruction, or accounting audit certification is provided.
