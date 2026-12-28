# Site Grading, Cut-Fill Earthwork Balancing, and Stormwater Runoff

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no municipal grading-permit or FEMA floodplain approval.

## 1. Cut-Fill Earthwork Accounting Across Soil States

Excavation and embankment mass-balance calculations must distinguish three volumetric soil states: undisturbed in-situ **bank** volume ($V_{\text{bank}}$), disturbed excavated **loose** volume ($V_{\text{loose}}$), and engineered **compacted** fill ($V_{\text{comp}}$). Because heavy compaction densifies disturbed earthwork below its natural bank void ratio, bank-to-compacted shrinkage factor $s_{\text{shrink}} = V_{\text{comp}} / V_{\text{bank}}$ is typically $0.85$–$0.95$ (while hauling capacity uses swell factor $s_{\text{swell}} = V_{\text{loose}} / V_{\text{bank}} \approx 1.15$–$1.35$). Comparing total cut against structural pad fill demand requires converting both onto one common volume basis:

$$V_{\text{comp,avail}} = s_{\text{shrink}}\,V_{\text{bank,cut}}, \qquad V_{\text{bank,req}} = \frac{V_{\text{comp,fill}}}{s_{\text{shrink}}}.$$

If available compacted cut falls short of compacted fill demand, the site incurs a borrow import deficit; excess compacted cut represents spoil waste haul-off.

## 2. Composite Rational Peak Runoff

For small engineered catchments (typically $< 80\text{ ha}$) with rapid overland sheet flow, the Rational equation relates peak stormwater discharge $Q_p$ to composite runoff coefficient $C_{\text{comp}}$, design rainfall intensity $i$ at storm duration equal to catchment time of concentration $t_c$, and total drainage area $A$:

$$C_{\text{comp}} = \frac{\sum_{j} C_j A_j}{\sum_{j} A_j}, \qquad Q_p = \frac{C_{\text{comp}}\,i_{\text{mm/h}}\,A_{\text{ha}}}{360}\quad [\text{m}^3/\text{s}].$$

The exact denominator $360$ arises directly from SI unit conversion: $(10^{-3}\text{ m/mm} \times 10^4\text{ m}^2/\text{ha}) / (3600\text{ s/h}) = 1/360$. Selecting rainfall duration $t_d = t_c$ maximizes peak discharge because the entire catchment contributes simultaneously at the highest sustainable intensity $i(t_c)$ on the Intensity–Duration–Frequency (IDF) curve.

## 3. SCS Curve Number Runoff Volume

Whereas the Rational method estimates peak discharge rate $Q_p$, the Soil Conservation Service (SCS / NRCS) Curve Number method computes cumulative direct storm runoff depth $Q_d$ and runoff volume $V_r$ from 24-hour rainfall depth $P$ and land-cover/soil hydrologic index $\text{CN} \in (0, 100]$. In millimeter units:

$$S = \frac{25{,}400}{\text{CN}} - 254\text{ [mm]}, \qquad I_a = 0.2\,S, \qquad Q_d = \begin{cases} 0, & P \le I_a, \\[4pt] \dfrac{(P - I_a)^2}{P - I_a + S}, & P > I_a, \end{cases} \qquad V_r = \frac{Q_d}{1000}\,A_{\text{m}^2}.$$

Raising $\text{CN}$ toward $100$ (completely impervious pavement) drives potential maximum retention $S \to 0$ and initial abstraction $I_a \to 0$, converting $100\%$ of rainfall $P$ into direct runoff $Q_d \to P$.

## 4. First-Principles Derivation: Kinematic-Wave Sheet Flow $t_c$, SCS-CN Hydrograph Scaling, and Prismoidal Earthwork Volumes

### 4.1 Kinematic-Wave / Manning Overland Sheet-Flow Time of Concentration

Overland runoff across a uniform planar catchment of length $L$, bed slope $S_0$, and Manning overland roughness $n$ under spatially uniform effective rainfall excess intensity $i_e$ (in $\text{m/s}$) obeys 1D shallow-water mass continuity:

$$\frac{\partial y}{\partial t} + \frac{\partial q}{\partial x} = i_e,$$

where $y(x, t)$ is sheet-flow depth and $q(x, t)$ is unit discharge per unit width. Under the **kinematic-wave approximation**, local inertia and pressure-gradient terms in the Saint-Venant momentum equation are negligible compared to gravity and bed friction ($S_f \approx S_0$), closing the system with Manning's wide-sheet rating curve ($R_h \approx y$):

$$q = \alpha\,y^{m}, \qquad \alpha = \frac{S_0^{1/2}}{n}, \qquad m = \frac{5}{3}.$$

Expanding $\frac{\partial q}{\partial x} = \frac{dq}{dy}\frac{\partial y}{\partial x} = m \alpha y^{m-1}\frac{\partial y}{\partial x}$ transforms continuity into a first-order quasilinear hyperbolic PDE solvable by the method of characteristics:

$$\frac{dx}{dt} = m \alpha y^{m-1}, \qquad \frac{dy}{dt} = i_e.$$

Tracking the characteristic wave launched from the upstream divide ($x = 0, t = 0$, $y = 0$) yields depth growth $y(t) = i_e t$ along the characteristic, so characteristic position evolves as:

$$\frac{dx}{dt} = m \alpha \left(i_e t\right)^{m-1} \implies x(t) = \int_0^t m \alpha i_e^{m-1} \tau^{m-1}\,d\tau = \alpha i_e^{m-1} t^m.$$

Equilibrium time of concentration $t_c$ is the exact travel time for this upstream disturbance to reach catchment outlet $x(t_c) = L$:

$$L = \alpha\,i_e^{m-1}\,t_c^m \implies t_c = \left(\frac{L}{\alpha\,i_e^{m-1}}\right)^{1/m} = \frac{L^{3/5}\,n^{3/5}}{i_e^{2/5}\,S_0^{3/10}}.$$

Notice the nonlinear intensity feedback: heavier storms ($i_e \uparrow$) deepen overland sheet flow, increasing hydraulic radius and wave speed so $t_c$ shrinks as $i_e^{-2/5}$, which in turn selects an even higher IDF rainfall intensity if solved iteratively.

### 4.2 SCS Curve Number Conservation Proof and Triangular Unit-Hydrograph Peak Scaling

The SCS runoff equation follows directly from two elementary conservation statements after initial abstraction $I_a$ (interception, depression storage, and pre-ponding infiltration) has been satisfied. Define effective rainfall $P_e = P - I_a = F + Q_d$, where $F$ is cumulative continuing infiltration after runoff begins and $Q_d$ is cumulative direct runoff. SCS postulates that the ratio of actual continuing infiltration to maximum potential retention $S$ equals the ratio of actual runoff to potential maximum runoff $P_e$:

$$\frac{F}{S} = \frac{Q_d}{P_e}.$$

Substituting $F = P_e - Q_d$ into this proportionality eliminates $F$ immediately:

$$\frac{P_e - Q_d}{S} = \frac{Q_d}{P_e} \implies P_e^2 - P_e Q_d = S Q_d \implies Q_d = \frac{P_e^2}{P_e + S} = \frac{(P - I_a)^2}{P - I_a + S}.$$

Differentiating with respect to rainfall gives instantaneous incremental runoff ratio $\frac{dQ_d}{dP} = 1 - \frac{S^2}{(P - I_a + S)^2}$, which increases smoothly from $0$ at $P = I_a$ toward $1$ as the soil saturates ($P \gg S$).

To scale runoff volume $Q_d$ into peak discharge $q_p$, the NRCS dimensionless triangular unit hydrograph assumes time to peak $T_p = \frac{D}{2} + 0.6\,t_c$ (storm duration $D$) and recession duration $T_r = 1.67\,T_p$, giving total hydrograph base $T_b = T_p + T_r = 2.67\,T_p$. Equating triangular hydrograph area $\frac{1}{2} q_p T_b$ to total runoff volume $A Q_d$ yields:

$$q_p = \frac{2 A Q_d}{2.67\,T_p} = \frac{0.75\,A Q_d}{T_p} \xrightarrow{\text{km}^2,\;\text{mm},\;\text{h}} \frac{0.208\,A_{\text{km}^2}\,Q_{d,\text{mm}}}{T_{p,\text{h}}}\quad [\text{m}^3/\text{s}],$$

demonstrating explicitly why urbanizing a parcel (shortening $t_c$ and $T_p$ while raising $\text{CN}$ and $Q_d$) compounds peak discharge multiplicatively via both numerator ($Q_d \uparrow$) and denominator ($T_p \downarrow$).

### 4.3 Cut-Fill Earthwork Prismoidal Volume Derivation and Shrinkage Balance

Along a roadway or graded channel reach of station length $L$ bounded by end cross-sectional areas $A_1$ and $A_2$ (with mid-station cross-sectional area $A_m$ at $x = L/2$), linear grading transitions between trapezoidal templates make cross-sectional area $A(x)$ a quadratic polynomial in longitudinal station coordinate $x$ ($A(x) = a_0 + a_1 x + a_2 x^2$). Integrating $V = \int_0^L A(x)\,dx$ exactly via Simpson's one-third rule derives the **prismoidal volume formula**:

$$V_p = \frac{L}{6}\left(A_1 + 4 A_m + A_2\right).$$

By contrast, the simpler **average-end-area** rule $V_{\text{AEA}} = \frac{L}{2}(A_1 + A_2)$ integrates linearly between end areas. For a bilinearly tapered channel or embankment whose width $w(x)$ and depth $d(x)$ vary linearly from $(w_1, d_1)$ to $(w_2, d_2)$, midpoint area is $A_m = \frac{w_1 + w_2}{2}\cdot\frac{d_1 + d_2}{2} = \frac{A_1 + A_2}{4} + \frac{w_1 d_2 + w_2 d_1}{4}$, exposing the exact **prismoidal correction** $C_p = V_{\text{AEA}} - V_p$:

$$C_p = \frac{L}{12}\left(w_1 - w_2\right)\left(d_1 - d_2\right).$$

Whenever width and depth both grow (or both shrink) together—such as pyramidal ramp tie-ins or tapered cut slopes—$C_p > 0$, meaning average-end-area systematically overestimates bank volume and must be corrected before applying $s_{\text{shrink}}$ to compute net borrow or spoil.

## 5. Worked Example: Pad Grading, Kinematic $t_c$, Rational Peak, and SCS Volume

1. **Grading borrow:** Constructing an $18{,}000\text{ m}^3$ compacted structural pad with $s_{\text{shrink}} = 0.90$ requires $V_{\text{bank}} = 18{,}000 / 0.90 = 20{,}000\text{ m}^3$ of bank excavation.
2. **Kinematic-wave overland $t_c$:** Across a graded grassed apron of overland length $L = 60.0\text{ m}$, Manning roughness $n = 0.040\text{ s/m}^{1/3}$, slope $S_0 = 0.015$, and rainfall excess $i_e = 72.0\text{ mm/h} = 2.00 \times 10^{-5}\text{ m/s}$, $t_c = \frac{60.0^{0.6} \times 0.040^{0.6}}{(2.00 \times 10^{-5})^{0.4} \times 0.015^{0.3}} = \frac{11.665 \times 0.14496}{0.013195 \times 0.28365} = 451.7\text{ s} = 7.53\text{ min}$.
3. **Rational peak:** A $4.50\text{ ha}$ site containing $1.40\text{ ha}$ pavement ($C = 0.85$), $2.20\text{ ha}$ turf ($C = 0.35$), and $0.90\text{ ha}$ gravel ($C = 0.65$) has $\sum C_j A_j = 1.190 + 0.770 + 0.585 = 2.545\text{ ha}$. Under $i = 90.0\text{ mm/h}$, $Q_p = 2.545(90.0)/360 = 0.6363\text{ m}^3/\text{s}$.
4. **SCS runoff volume:** With $\text{CN} = 80.0$ and $P = 110.0\text{ mm}$, $S = 25{,}400/80 - 254 = 63.50\text{ mm}$, $I_a = 12.70\text{ mm}$, $Q_d = (110.0 - 12.70)^2 / (110.0 - 12.70 + 63.50) = 58.88\text{ mm}$, and $V_r = 0.058876 \times 45{,}000 = 2649.4\text{ m}^3$.

## 6. Quantitative Scaling & Regime Comparison Table

| Grading / Hydrology Regime | Controlling Parameter | Governing Scaling Law | Site-Design Engineering Effect |
| --- | --- | --- | --- |
| Bank-to-compacted earthwork | Shrinkage factor $s_{\text{shrink}}$ | $V_{\text{bank,req}} = V_{\text{comp,fill}} / s_{\text{shrink}}$ | $10\%$ compaction shrinkage adds $11.1\%$ extra bank excavation demand |
| Tapered cut-fill reach | $\Delta w \cdot \Delta d$ product | $V_p = \frac{L}{6}(A_1 + 4 A_m + A_2)$, $C_p = \frac{L}{12}\Delta w\Delta d$ | Average-end-area overestimates pyramidal transitions; prismoidal is exact |
| Overland sheet flow | $L, n, S_0, i_e$ | $t_c = L^{3/5} n^{3/5} i_e^{-2/5} S_0^{-3/10}$ | Paving lowers $n$ by $\sim 3\times$–$10\times$, halving $t_c$ and spiking IDF $i$ |
| Small-site Rational runoff | $C_{\text{comp}}, i(t_c), A$ | $Q_p = C_{\text{comp}} i A / 360$ (SI) | Peak-only estimate; ignores detention storage volume and hydrograph shape |
| SCS-CN direct runoff | $\text{CN}, P, I_a = 0.2 S$ | $Q_d = (P - I_a)^2 / (P - I_a + S)$ | Nonlinear threshold: zero runoff below $I_a$, asymptotic slope $\to 1$ at large $P$ |
| NRCS unit-hydrograph peak | $Q_d, A, T_p$ | $q_p = 0.208 A Q_d / T_p$ | Urbanization boosts both $Q_d$ and $1/T_p$, often tripling post-development peaks |

## 7. Model Breakdown & Field Confounders

Idealized earthwork shrinkage factors, Rational peaks, and lumped SCS-CN hydrology break down under four field confounders:
1. **Connected vs. disconnected imperviousness and area-weighted $\text{CN}$ bias:** Averaging $\text{CN}$ across pavement and pervious lawn before computing $Q_d$ underestimates small-storm runoff because $Q_d(\text{CN})$ is convex—runoff must be computed separately per sub-area and area-weighted, while distinguishing directly piped roofs from sheet-flow roofs draining across permeable turf.
2. **Antecedent moisture condition (AMC) and initial abstraction ratio:** Soil saturation from prior storms shifts effective Curve Number sharply upward (AMC II to AMC III), and modern watershed analyses often find $I_a \approx 0.05 S$ fits humid urban basins better than legacy $I_a = 0.20 S$.
3. **Sheet-to-rill transition and subsurface rock/topsoil stripping:** Kinematic sheet flow destabilizes into shallow concentrated rills beyond $L \approx 30$–$90\text{ m}$ (where sheet-flow $t_c$ overestimates travel time), while stripping organic topsoil or encountering unrippable bedrock breaks uniform bank-shrinkage earthwork balances.
4. **Non-operational scope boundaries:** All grading volumes, catchment areas, and storm intensities above are synthetic instructional models; municipal grading permits, stormwater regulatory compliance, OSHA trenching sign-offs, and FEMA floodplain determinations are strictly excluded.
