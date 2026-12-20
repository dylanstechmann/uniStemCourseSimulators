# Site Utility Routing and Earned-Value Tracking: Pipe Head Loss, Feeder Drop, and EVM

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no electrical utility interconnection approval, plumbing code sign-off, or financial audit authority.

## 1. Pressurized Pipe Head Loss and Site Feeder Voltage Drop

Site water mains delivering volumetric flow $Q$ over length $L$ and diameter $D$ experience frictional head loss $h_f$ ($\Delta p = \rho g h_f$) modeled by **Darcy–Weisbach** (physically general) or **Hazen–Williams** (empirical ambient-water sizing):

$$h_f = f \frac{L}{D} \frac{V^2}{2g} \quad \left(V = \frac{4 Q}{\pi D^2}\right), \qquad h_f = 10.67\, L\, Q^{1.852}\, C_{\text{HW}}^{-1.852}\, D^{-4.87} \quad [\text{m}],$$

where $f$ is the dimensionless Darcy friction factor, $g = 9.81\text{ m/s}^2$, and $C_{\text{HW}}$ is Hazen–Williams smoothness ($140\text{–}150$ smooth polymer vs. $100$ aged iron). Both laws exhibit steep inverse-fifth diameter scaling ($h_f \propto D^{-5}$ to $D^{-4.87}$).

Site electrical feeders of one-way length $L$ carrying current $I$ at power factor $\cos\phi$ through conductors with per-length resistance $R'$ and reactance $X'$ experience single-phase two-wire or balanced three-phase line-to-line drop:

$$\Delta V_{1\phi} = 2\,I\,L\,R'_{\text{eff}}, \qquad \Delta V_{3\phi} = \sqrt{3}\,I\,L\,(R'\cos\phi + X'\sin\phi),$$

typically bounded within synthetic serviceability ceilings ($\Delta V / V_{\text{nom}} \le 3\%\text{–}5\%$).

## 2. Earned Value Management (EVM) Performance Metrics

Comparing cash spent (**Actual Cost**, $\text{AC}$) against planned spend (**Planned Value**, $\text{PV}$) alone conflates budget efficiency with schedule progress. Introducing **Earned Value** ($\text{EV}$, budgeted cost of work actually performed) alongside **Budget at Completion** ($\text{BAC}$) separates cost and schedule variances cleanly:

$$\text{CV} = \text{EV} - \text{AC}, \qquad \text{SV} = \text{EV} - \text{PV}, \qquad \text{CPI} = \frac{\text{EV}}{\text{AC}}, \qquad \text{SPI} = \frac{\text{EV}}{\text{PV}}, \qquad \text{EAC}_{\text{typ}} = \frac{\text{BAC}}{\text{CPI}}.$$

Values $\text{CPI} < 1$ signal cost overrun per unit of physical work; $\text{SPI} < 1$ signals behind-schedule work volume.

## 3. First-Principles Derivation: Pipe Momentum Head Loss, AC Feeder Phasor Projection, and EVM Forecast Algebra

### 3.1 Control-Volume Momentum Derivation of Darcy–Weisbach and $D^{-5}$ Scaling

Consider steady, incompressible, fully developed turbulent flow inside a horizontal circular pipe of internal diameter $D$, cross-sectional area $A = \pi D^2 / 4$, wetted perimeter $P_w = \pi D$, and length $L$. Balancing axial pressure drop $\Delta p\,A$ against uniform wall shear stress $\tau_w P_w L$ gives:

$$\Delta p \left(\frac{\pi D^2}{4}\right) = \tau_w (\pi D L) \implies h_f = \frac{\Delta p}{\rho g} = \frac{4 \tau_w L}{\rho g D}.$$

Defining the dimensionless Darcy friction factor $f = 8 \tau_w / (\rho V^2)$ and substituting $V = 4 Q / (\pi D^2)$ yields both the velocity form and the exact discharge form of Darcy–Weisbach:

$$h_f = f \frac{L}{D} \frac{V^2}{2g} = \frac{8 f L Q^2}{\pi^2 g D^5}.$$

Differentiating logarithmically at fixed $Q$ and $f$ proves $\frac{dh_f}{h_f} = -5 \frac{dD}{D}$: enlarging pipe diameter by just $20\%$ slashes head loss by $1 - 1.20^{-5} = 59.8\%$. In the smooth-turbulent Blasius regime ($f = 0.316\,\text{Re}^{-0.25}$ with $\text{Re} = 4 Q / (\pi \nu D)$), substituting $f \propto Q^{-0.25} D^{0.25}$ yields $h_f \propto L Q^{1.75} D^{-4.75}$—revealing directly why empirical Hazen–Williams exponents ($Q^{1.852} D^{-4.87}$) sit midway between smooth Blasius ($1.75, -4.75$) and fully rough quadratic turbulence ($2.00, -5.00$)! For two parallel pipes sharing head loss $h_f$, hydraulic conductances add as $Q_{\text{tot}} = \sum_k K_k h_f^{1/2}$ with $K_k \propto D_k^{5/2} / \sqrt{f_k L_k}$.

### 3.2 Phasor-Projection Derivation of Single- and Three-Phase Feeder Voltage Drop

Take receiving-end phase voltage phasor $\mathbf{V}_r = V_r \angle 0^\circ$ as reference and lagging load current phasor $\mathbf{I} = I(\cos\phi - j\sin\phi)$ flowing through a single conductor of series impedance $\mathbf{Z} = R + j X = L(R' + j X')$. By Kirchhoff's voltage law, sending-end phase voltage is:

$$\mathbf{V}_s = \mathbf{V}_r + \mathbf{I}\mathbf{Z} = \left[V_r + I(R\cos\phi + X\sin\phi)\right] + j\,I(X\cos\phi - R\sin\phi).$$

Because the imaginary quadrature term $\Delta V_q = I(X\cos\phi - R\sin\phi)$ is small relative to $V_r$ ($\Delta V_q / V_r \ll 1$), expanding $|\mathbf{V}_s| = \sqrt{(V_r + \Delta V_p)^2 + \Delta V_q^2}$ to first order in $\Delta V_q / V_r$ cancels the quadrature error to second order $O(\Delta V_q^2 / (2 V_r))$, giving single-conductor drop $\Delta V_{\text{cond}} \approx I L (R'\cos\phi + X'\sin\phi)$.
- **Single-phase two-wire circuit:** current travels out on the phase conductor and returns through the neutral over total loop length $2 L$, doubling the drop: $\Delta V_{1\phi} = 2 I L (R'\cos\phi + X'\sin\phi)$ (reducing to $2 I L R'_{\text{eff}}$ when $R'_{\text{eff}} = R'\cos\phi + X'\sin\phi$).
- **Balanced three-phase circuit:** neutral return current sums identically to zero ($\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = \mathbf{0}$), so only one phase drop occurs per line while line-to-line voltage scales by $\sqrt{3}$: $\Delta V_{3\phi} = \sqrt{3}\,I L (R'\cos\phi + X'\sin\phi)$. At equal line-to-line voltage $V_{LL}$ and real power $P = \sqrt{3} V_{LL} I_{3\phi}\cos\phi = V_{LL} I_{1\phi}\cos\phi$, balanced three-phase current is $I_{3\phi} = I_{1\phi} / \sqrt{3}$, cutting percentage line voltage drop exactly in half ($\frac{\sqrt{3}(I_{1\phi}/\sqrt{3})}{2 I_{1\phi}} = \frac{1}{2}$)!

### 3.3 EVM Variance, Composite $\text{EAC}$, and To-Complete Performance Index ($\text{TCPI}$)

Decompose total projected cost at completion into sunk actual cost $\text{AC}$ plus remaining budgeted work $\text{BAC} - \text{EV}$ divided by an assumed future cost efficiency $\text{CPI}_{\text{rem}}$:

$$\text{EAC} = \text{AC} + \frac{\text{BAC} - \text{EV}}{\text{CPI}_{\text{rem}}}.$$

Three standard forecast regimes follow directly from the choice of $\text{CPI}_{\text{rem}}$:
1. **Typical persistent efficiency ($\text{CPI}_{\text{rem}} = \text{CPI} = \text{EV}/\text{AC}$):**
   $$\text{EAC}_{\text{typ}} = \text{AC} + \frac{\text{BAC} - \text{EV}}{\text{EV}/\text{AC}} = \text{AC} + \frac{\text{BAC}\cdot\text{AC}}{\text{EV}} - \text{AC} = \frac{\text{BAC}}{\text{CPI}}.$$
2. **Composite cost–schedule penalty ($\text{CPI}_{\text{rem}} = \text{CPI}\cdot\text{SPI}$):** when a behind-schedule project ($\text{SPI} < 1$) must crash to hold its completion date, future productivity degrades further by $\text{SPI}$, yielding:
   $$\text{EAC}_{cs} = \text{AC} + \frac{\text{BAC} - \text{EV}}{\text{CPI}\cdot\text{SPI}}.$$
3. **To-Complete Performance Index ($\text{TCPI}_{\text{BAC}}$):** setting $\text{EAC} = \text{BAC}$ and solving for the required future efficiency gives:
   $$\text{TCPI}_{\text{BAC}} = \frac{\text{BAC} - \text{EV}}{\text{BAC} - \text{AC}}.$$
   Whenever $\text{TCPI}_{\text{BAC}}$ exceeds current $\text{CPI}$ by more than $0.10\text{–}0.15$ (or $\text{TCPI}_{\text{BAC}} > 1.15$), completing within baseline budget is mathematically implausible without scope reduction.

## 4. Worked Example: Trench Head Loss, Feeder Drop, and EVM Forecast

Evaluate synthetic corridor `SynthUtil-12`: $L = 240.0\text{ m}$ HDPE line ($D = 0.100\text{ m}$, $f = 0.020$, $Q = 0.01571\text{ m}^3/\text{s}$, $V = 2.00\text{ m/s}$), $120.0\text{ m}$ single-phase $240\text{ V}$ feeder ($I = 40.0\text{ A}$, $R'_{\text{eff}} = 0.80\text{ m}\Omega/\text{m}$), and Month-3 EVM ($\text{BAC} = 600{,}000$, $\text{PV} = 250{,}000$, $\text{EV} = 200{,}000$, $\text{AC} = 250{,}000$ synthetic cost units).

1. **Pipe friction loss:** Darcy–Weisbach gives $h_f = 0.020(240.0/0.100)(2.00^2 / 19.62) = 9.786\text{ m}$ ($\Delta p = 96.0\text{ kPa}$); Hazen–Williams ($C_{\text{HW}} = 140$) predicts $9.33\text{ m}$.
2. **Feeder voltage drop:** $\Delta V_{1\phi} = 2(40.0)(120.0)(0.80 \times 10^{-3}) = 7.68\text{ V}$ ($3.20\%$ of $240\text{ V}$).
3. **EVM status and forecasts:** $\text{CV} = -50{,}000$, $\text{SV} = -50{,}000$, $\text{CPI} = 0.800$, $\text{SPI} = 0.800$. Persistent efficiency gives $\text{EAC}_{\text{typ}} = 600{,}000 / 0.800 = 750{,}000$; composite cost–schedule gives $\text{EAC}_{cs} = 250{,}000 + 400{,}000/(0.800 \times 0.800) = 875{,}000$; and holding baseline budget requires $\text{TCPI}_{\text{BAC}} = 400{,}000 / 350{,}000 = 1.143$ (a $43\%$ jump over current $\text{CPI} = 0.800$).

## 5. Quantitative Scaling & Regime Comparison Table

| Utility / Control Regime | Controlling Parameter | Governing Scaling Law | Practical Diagnostic |
| --- | --- | --- | --- |
| Turbulent pressurized main | Pipe diameter $D$, flow $Q$ | $h_f = 8 f L Q^2 / (\pi^2 g D^5)$ | Upsizing $D$ by $25\%$ cuts head loss by $67\%$ |
| Single- vs. three-phase feeder | Equal $P$ and $V_{LL}$ | $\Delta V_{3\phi} / \Delta V_{1\phi} = 0.50$ | Balanced three-phase halves percentage drop via zero neutral return |
| Cost-only EVM overrun | $\text{CPI} < 1$, $\text{SPI} \ge 1$ | $\text{EAC}_{\text{typ}} = \text{BAC} / \text{CPI}$ | On schedule but burning budget faster than planned |
| Dual cost–schedule slip | $\text{CPI} < 1$, $\text{SPI} < 1$ | $\text{EAC}_{cs} = \text{AC} + (\text{BAC}-\text{EV})/(\text{CPI}\cdot\text{SPI})$ | Crashing to recover schedule compounds cost overrun |
| Budget-recovery feasibility | $\text{TCPI}_{\text{BAC}} > 1.15$ | $\text{TCPI}_{\text{BAC}} = (\text{BAC} - \text{EV})/(\text{BAC} - \text{AC})$ | Signals mathematically unrealistic recovery without re-baselining |

## 6. Model Breakdown & Field Confounders

Lumped pipe friction, steady feeder voltage drop, and aggregate EVM indices break down under four field confounders:
1. **Minor fitting losses, water hammer, and pipe aging:** Elbows, valves, and tees add $\sum K_L V^2/(2g)$ losses that dominate short site manifolds, rapid valve closure induces Joukowsky pressure surges ($\Delta p = \rho c \Delta V$), and biofouling/scaling degrades $C_{\text{HW}}$ over service life.
2. **Motor-starting inrush, unbalanced phases, and conductor heating:** Locked-rotor motor start currents ($5\text{–}7\times$ steady $I$) cause transient voltage dips, unbalanced loads restore neutral drop, and elevated copper temperature raises $R'$ via $\alpha_{\text{Cu}} \approx 0.0039\text{ K}^{-1}$.
3. **EVM critical-path blindness and front-loaded procurement:** Aggregate $\text{SPI} > 1.0$ can mask severe critical-path delays if crews bill early off-critical material deliveries ($\text{EV}$ inflated) while critical foundation tasks stall; Earned Schedule ($ES_t$) and CPM float must pair with EVM.
4. **Non-operational boundaries:** All hydraulic, electrical, and budget values (`SynthUtil-12`) are synthetic educational models conferring no utility permit, electrical installation instruction, or financial audit certification.
