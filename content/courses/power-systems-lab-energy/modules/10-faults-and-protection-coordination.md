# Symmetrical Faults, Sequence Networks, and Overcurrent Coordination

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Symmetrical Components and Sequence Networks ($0, 1, 2$)

Short-circuit faults subject conductors, transformers, and switchgear to severe electromagnetic forces and $I^2 t$ thermal heating. Fortescue's **symmetrical components** theorem decomposes any unbalanced three-phase phasor triplet $(I_a, I_b, I_c)$ into three orthogonal balanced sets using rotation operator $a = e^{j120^\circ}$:
- **Positive sequence ($1$):** $abc$ phase order (driven by synchronous and grid-forming internal EMFs).
- **Negative sequence ($2$):** $acb$ reversed phase order (passive impedance network only).
- **Zero sequence ($0$):** three co-phasal currents returning via neutral or earth ($I_a + I_b + I_c = 3 I_{a0}$), flowing only where grounded wye paths exist (blocked by ungrounded wye or delta transformer sides).

For a **bolted three-phase symmetrical fault** ($Z_f = 0$) on a bus with pre-fault voltage $V_{\text{pf,pu}}$ (usually $1.00\text{ pu}$) and positive-sequence Thévenin impedance $Z_{1,\text{th,pu}}$, only the positive-sequence network participates:

$$I_{\text{sc},3\phi,\text{pu}} = \frac{V_{\text{pf,pu}}}{|Z_{1,\text{th,pu}}|}, \qquad S_{\text{sc},3\phi} = \frac{V_{\text{pf,pu}}^2 S_{\text{base}}}{|Z_{1,\text{th,pu}}|}, \qquad I_{\text{sc},3\phi} = I_{\text{sc},3\phi,\text{pu}} \cdot \frac{S_{\text{base}}}{\sqrt{3}\, V_{\text{base}}}.$$

For an unbalanced **single-line-to-ground (SLG)** fault with fault impedance $Z_f$, the three sequence networks connect in series, yielding faulted-phase current:

$$I_{a,\text{SLG,pu}} = \frac{3 V_{\text{pf,pu}}}{Z_{1,\text{th}} + Z_{2,\text{th}} + Z_{0,\text{th}} + 3 Z_f}.$$

Notice that when $Z_0 < Z_1$ near a solidly grounded $\Delta\text{--}Y_g$ transformer, an SLG fault can actually exceed the bolted three-phase fault current!

## 2. Thermal Let-Through ($I^2 t$) and Inverse-Time Overcurrent Coordination

Switchgear must satisfy two distinct protection limits: **interrupting capacity** (breaker rating $I_{\text{brk}} \ge I_{\text{sc,max}}$ with margin) and **thermal withstand** ($I_{\text{sc}}^2 t_{\text{clear}} \le K_{\text{cond}}^2 A_{\text{cond}}^2$).

To isolate faults selectively—tripping only the nearest upstream breaker while keeping healthy upstream feeders energized—inverse-time overcurrent relays follow standard analytical trip curves as a function of current multiple $M = I_f / I_{\text{pickup}} > 1$:

$$t_{\text{trip}}(M) = \text{TDS} \left(\frac{A}{M^p - 1} + B\right) \quad [\text{s}],$$

where $\text{TDS}$ is the dimensionless Time Dial Setting and $(A, p, B)$ define curve steepness (e.g., IEC Standard Inverse $A = 0.14, p = 0.02, B = 0$; IEEE Very Inverse $A = 19.61, p = 2.0, B = 0.491$). Upstream backup relay `R2` must wait longer than downstream primary relay `R1` across the entire fault-current band by at least the **Coordination Time Interval (CTI)**—typically $0.20\text{–}0.35\text{ s}$ to cover breaker opening time, CT ratio error, and relay overtravel:

$$\text{CTI} = t_{\text{up}}(I_f) - t_{\text{down}}(I_f) \ge \text{CTI}_{\min}.$$

## 3. Worked Example: Fault Current and Relay CTI (`SynthFault-10`)

Consider synthetic $13.8\text{ kV}$ bus `SynthFault-10` on $S_{\text{base}} = 50.0\text{ MVA}$ ($I_{\text{base}} = 50{,}000 / (\sqrt{3}\times 13.8) = 2091.8\text{ A}$) with $X_{1,\text{th}} = X_{2,\text{th}} = 0.200\text{ pu}$, $X_{0,\text{th}} = 0.125\text{ pu}$ (neglecting resistance).

1. **Bolted 3-phase and SLG fault magnitudes:**
   $$S_{\text{sc},3\phi} = \frac{50.0}{0.200} = 250.0\text{ MVA}, \qquad I_{\text{sc},3\phi} = \frac{1.00}{0.200} \times 2091.8 = 10{,}459\text{ A}.$$
   For bolted SLG ($Z_f = 0$), $X_{\Sigma} = 0.200 + 0.200 + 0.125 = 0.525\text{ pu}$, so $I_{\text{SLG}} = (3.00 / 0.525) \times 2091.8 = 11{,}953\text{ A}$ ($14.3\%$ higher than $I_{\text{sc},3\phi}$!).
2. **Relay coordination at $I_f = 3000\text{ A}$ using $t = \text{TDS}\frac{0.14}{M^{0.02}-1}$:**
   Downstream relay `R1` ($I_{\text{pickup}} = 300\text{ A}, M_1 = 10.0, \text{TDS}_1 = 0.15$) trips in $t_1 = 0.15 \times \frac{0.14}{10^{0.02} - 1} = 0.4455\text{ s}$. Upstream relay `R2` ($I_{\text{pickup}} = 500\text{ A}, M_2 = 6.0, \text{TDS}_2 = 0.30$) trips in $t_2 = 0.30 \times \frac{0.14}{6^{0.02} - 1} = 1.1510\text{ s}$, giving $\text{CTI} = 1.1510 - 0.4455 = 0.7055\text{ s}$ (exceeding a $0.30\text{ s}$ target margin).

## 4. Modeling Assumptions and Non-Operational Boundaries

Classical symmetrical-component fault calculations assume stiff sinusoidal internal sources, neglect inverter current-limiting saturation ($1.1\text{–}1.5\text{ pu}$ short-circuit ceiling in GFL/GFM converters versus $5\text{–}10\text{ pu}$ in synchronous machines), and ignore DC offset asymmetry multipliers. All fault values are synthetic teaching inputs with no relay-setting authorization, arc-flash study, or breaker commissioning instruction.
