# Lateral Force-Resisting Braced and Moment Frames

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or seismic code certification.

## 1. Concentrically Braced Frame Stiffness and Drift

Wind and seismic horizontal forces travel from roof and floor diaphragms into vertical lateral force-resisting systems. Concentrically braced frames mobilize axial truss stiffness rather than flexural frame bending, yielding substantially smaller lateral drift per unit steel mass than unbraced moment frames. For a single-bay tension-only diagonal brace spanning bay width $L_{\text{bay}}$ and story height $h$ (brace length $L_b = \sqrt{L_{\text{bay}}^2 + h^2}$, inclination $\cos\theta = L_{\text{bay}}/L_b$), applying lateral shear $V$ induces brace axial force $N_b = V/\cos\theta$. Neglecting column shortening, virtual work gives the brace-driven story drift:

$$\Delta_{\text{brace}} = \frac{V\,L_b}{E\,A_b\,\cos^2\theta}.$$

In chevron (inverted-V) braced bays, both braces share lateral shear elastically until the compression brace buckles; thereafter, the yielding tension brace's vertical force component ($T_y \sin\theta$) exceeds the buckled compression brace's post-buckling residual vertical component ($0.3 P_{cr} \sin\theta$), imposing a large net downward unbalanced force at beam midspan that must be resisted without forming a plastic mechanism in the beam.

## 2. Moment Frames and Strong-Column / Weak-Beam Hierarchy

Unbraced moment-resisting frames carry lateral shear via reverse-curvature bending in columns and girders, so story drift scales with $h^3 / (12 E \sum I_c)$ amplified by finite girder rotational compliance. Under extreme seismic shaking, plastic hinging of columns at a single story concentrates inelastic drift into a destructive soft-story collapse mechanism. Ductile moment-frame detailing therefore enforces a strong-column / weak-beam capacity hierarchy at every interior joint:

$$\frac{\sum M^*_{pc}}{\sum M^*_{pb}} > 1.0,$$

where $\sum M^*_{pc}$ sums reduced column plastic moment capacities (accounting for axial gravity compression $P_u$) above and below the joint and $\sum M^*_{pb}$ sums expected beam plastic moments (projected to column centerline) framing into the joint, forcing energy-dissipating hinges into distributed girders.

## 3. Rigid Diaphragm Chords and Collector Elements

Idealizing a floor or roof slab as a deep horizontal beam spanning $L_d$ between lateral frames with structural depth $d_d$ under uniform lateral wind or seismic line load $w_u$, maximum diaphragm bending moment $M_{\max} = w_u L_d^2 / 8$ resolves into perimeter flange chord tension and compression forces:

$$T_{\text{chord}} = C_{\text{chord}} = \frac{M_{\max}}{d_d}.$$

When a braced bay occupies only a short segment of a diaphragm line, collector (drag) struts aligned with the frame accumulate unit diaphragm shear along the unbraced perimeter and deliver it axially into the braced bay.

## 4. First-Principles Derivation: Approximate Frame Analysis, Lateral Stiffness Comparison, and Second-Order $P$-$\Delta$ Amplification

### 4.1 Portal vs. Cantilever Approximate Lateral Frame Analysis

A multi-story, multi-bay rigid frame is highly statically indeterminate. Two classical kinematic approximations render lateral story forces statically determinate by inserting assumed inflection points (zero-moment pins) at all column mid-heights and girder mid-spans:

1. **Portal method (shear-dominated low- to mid-rise frames):** Treats each bay as an independent portal frame so interior columns shared by two adjacent bays carry twice the shear of exterior columns. For an $m$-bay equal-width story carrying total lateral shear $V_s = \sum_{j \ge s} F_j$:

   $$V_{\text{ext}} = \frac{V_s}{2 m}, \qquad V_{\text{int}} = \frac{V_s}{m}, \qquad M_{\text{col}} = V_{\text{col}}\,\frac{h}{2}.$$

   Joint moment equilibrium at each exterior joint determines girder end moments $M_g = M_{\text{col,above}} + M_{\text{col,below}}$, from which girder shear $V_g = 2 M_g / L_{\text{bay}}$ transfers overturning axial compression/tension strictly into the exterior windward and leeward columns (interior column axial forces cancel in equal bays).

2. **Cantilever method (flexural-overturning tall slender frames, $H/B \gtrsim 4$):** Treats the entire building cross section as a vertical cantilever beam whose plane horizontal sections remain plane under total story overturning moment $M_{\text{story}}$. Column axial stress $\sigma_i = P_i / A_i$ therefore scales linearly with horizontal distance $x_i$ from the centroidal neutral axis $\bar{x} = \sum A_i x_i / \sum A_i$:

   $$P_i = \frac{M_{\text{story}}\,A_i x_i}{I_{\text{frame}}}, \qquad I_{\text{frame}} = \sum_{k} A_k x_k^2.$$

   Once column axial forces $P_i$ are known above and below every floor, vertical joint equilibrium solves girder shears $V_g$, midspan inflection points give girder moments $M_g = V_g (L_{\text{bay}}/2)$, and joint moment balance yields column moments and shears.

### 4.2 Concentric Braced Frame vs. Moment Frame Lateral Stiffness Derivation

To compare structural efficiency quantitatively, derive the elastic horizontal story stiffness $k = V / \Delta$ of both systems on a single-bay portal of width $L_{\text{bay}}$ and story height $h$:

- **Concentric diagonal braced frame (CBF):** Under horizontal shear $V$, the single diagonal brace carries axial force $N_b = V / \cos\theta$ and elongates by $\delta_b = N_b L_b / (E A_b)$. Applying virtual work with a unit horizontal load ($n_b = 1/\cos\theta$) yields lateral displacement $\Delta_{\text{br}} = n_b \delta_b = \frac{V L_b}{E A_b \cos^2\theta}$, proving lateral braced stiffness:

  $$k_{\text{br}} = \frac{V}{\Delta_{\text{br}}} = \frac{E A_b \cos^2\theta}{L_b}.$$

  For a fixed story height $h$, writing $L_b = h / \sin\theta$ gives $k_{\text{br}} = \frac{E A_b}{h} \sin\theta \cos^2\theta$, whose derivative $\frac{d}{d\theta}(\sin\theta\cos^2\theta) = \cos\theta(\cos^2\theta - 2\sin^2\theta) = 0$ vanishes at $\tan\theta = 1/\sqrt{2}$ ($\theta \approx 35.3^\circ$, bay aspect ratio $L_{\text{bay}}/h = \sqrt{2} \approx 1.41$), identifying the exact optimal diagonal angle for maximum stiffness per unit steel area.

- **Unbraced moment-resisting frame (MRF):** For $n_c$ identical columns (inertia $I_c$, height $h$) framed into rigid girders ($\theta_{\text{top}} = \theta_{\text{bot}} = 0$), the slope-deflection equation $M_{ij} = \frac{2EI_c}{h}(0 + 0 - 3\Delta/h) = -\frac{6EI_c\Delta}{h^2}$ gives single-column shear $V_c = -(M_{\text{top}} + M_{\text{bot}})/h = \frac{12 E I_c}{h^3}\Delta$. Summing across all $n_c$ columns yields rigid-girder moment-frame stiffness:

  $$k_{\text{mf,rigid}} = \sum_{i=1}^{n_c} \frac{12 E I_c}{h^3}.$$

  When girders have finite flexural stiffness $K_g = I_g / L_{\text{bay}}$ relative to column stiffness $K_c = I_c / h$ (ratio $\rho_g = K_g / (2 K_c)$ in a symmetric story), joint rotations relax column end moments and reduce story stiffness via the Muto stiffness factor:

  $$k_{\text{mf}} = \left(\frac{12 \rho_g}{1 + 2\rho_g}\right)\sum \frac{E I_c}{h^3} \quad \text{or for a symmetric portal: } k_{\text{mf}} = \frac{24 E I_c}{h^3}\left(\frac{6 K_g + K_c}{6 K_g + 4 K_c}\right) \text{ (fixed bases)}.$$

  Comparing $k_{\text{br}} / k_{\text{mf}} \sim (A_b h^2) / (12 I_c) \sim (h / r_c)^2 / 12$ shows that braced frames deliver $5\times$–$20\times$ higher lateral stiffness per ton of steel because axial stiffness scales as $h^{-1}$ whereas flexural stiffness decays as $h^{-3}$.

### 4.3 Second-Order $P$-$\Delta$ Drift Amplification Proof

Consider a story of height $h$ with elastic first-order lateral stiffness $k$ resisting horizontal shear $V$ while simultaneously supporting total gravity load $P = \sum P_i$ across all columns in the story (including gravity-only leaning columns). First-order lateral drift is $\Delta_1 = V / k$. However, once the story displaces horizontally by total second-order drift $\Delta_2$, gravity load $P$ acts eccentrically by $\Delta_2$, creating an overturning couple $P \Delta_2$ that is statically equivalent to an extra fictitious lateral story shear $V_{P\Delta} = P \Delta_2 / h$. Enforcing total story horizontal equilibrium gives:

$$k\,\Delta_2 = V + \frac{P\,\Delta_2}{h} \implies \left(1 - \frac{P}{k h}\right)\Delta_2 = \frac{V}{k} = \Delta_1.$$

Defining the dimensionless story **stability coefficient** $\theta$:

$$\theta = \frac{P}{k h} = \frac{P\,\Delta_1}{V\,h},$$

solves directly for the exact second-order drift and moment amplification factor $B_2$:

$$B_2 = \frac{\Delta_2}{\Delta_1} = \frac{M_2}{M_1} = \frac{1}{1 - \theta} = 1 + \theta + \theta^2 + \theta^3 + \cdots \qquad (\theta < 1).$$

Each term $\theta^n \Delta_1$ in the geometric series represents the $n$-th iterative displacement increment caused by gravity acting on the preceding increment. When $\theta \le 0.10$, second-order amplification stays within $11\%$; as $\theta \to 1$, effective tangent story stiffness $k_{\text{eff}} = k(1 - \theta) \to 0$, signaling global elastic sidesway instability (story buckling).

## 5. Worked Example: Diagonal Braced Bay, Moment Frame $P$-$\Delta$ Drift, and Roof Diaphragm

1. **Braced bay:** Consider $L_{\text{bay}} = 6.00\text{ m}$, $h = 4.00\text{ m}$, $A_b = 3200\text{ mm}^2$, $E = 200{,}000\text{ MPa}$, and $V = 360.0\text{ kN}$. Then $L_b = \sqrt{52} = 7.2111\text{ m}$, $\cos\theta = 6/7.2111 = 0.83205$, brace force $N_b = 360.0/0.83205 = 432.67\text{ kN}$, and lateral drift $\Delta_{\text{brace}} = \frac{360{,}000 \times 7211.1}{200{,}000 \times 3200 \times 0.69231} = 5.86\text{ mm}$ (drift ratio $0.00146$).
2. **Moment frame with $P$-$\Delta$ amplification:** A single-story rigid-girder steel moment frame ($h = 4.20\text{ m}$, $E = 200{,}000\text{ MPa}$) has four identical columns each with $I_c = 1.80 \times 10^8\text{ mm}^4$, carrying lateral shear $V = 280.0\text{ kN}$ and total story gravity load $P = 9600\text{ kN}$. Rigid-girder stiffness is $k_{\text{mf}} = 4 \times \frac{12(200{,}000)(1.80 \times 10^8)}{4200^3} = 23.324\text{ kN/mm}$, yielding first-order drift $\Delta_1 = 280.0 / 23.324 = 12.005\text{ mm}$. The stability coefficient is $\theta = \frac{9600 \times 12.005}{280.0 \times 4200} = 0.0980$, amplifying second-order drift to $\Delta_2 = 12.005 / (1 - 0.0980) = 13.31\text{ mm}$.
3. **Roof diaphragm:** A $L_d = 36.0\text{ m}$ by $d_d = 15.0\text{ m}$ rigid roof diaphragm carrying $w_u = 18.0\text{ kN/m}$ develops $M_{\max} = 18.0(36^2)/8 = 2916\text{ kN}\cdot\text{m}$ and perimeter chord force $T_{\text{chord}} = 2916/15.0 = 194.4\text{ kN}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Lateral System Regime | Controlling Parameter | Stiffness / Drift Scaling | Engineering Trade-Off |
| --- | --- | --- | --- |
| Concentric braced frame (CBF) | Brace angle $\theta$, area $A_b$ | $k_{\text{br}} = \frac{EA_b\cos^2\theta}{L_b} \propto h^{-1}$ | Very high stiffness per ton; optimum angle $\theta \approx 35.3^\circ$; lower cyclic ductility |
| Moment-resisting frame (MRF) | Column inertia $I_c$, girder ratio $K_g/K_c$ | $k_{\text{mf}} \propto \frac{12 E I_c}{h^3}$ | Open architectural bays and high ductility ($R$); drift-governed at tall heights |
| Portal vs. cantilever frame | Building aspect ratio $H/B$ | Shear $V_{\text{int}} = 2V_{\text{ext}}$ vs. axial $P_i \propto A_i x_i$ | Portal governs shear-racking frames; cantilever governs slender overturning frames |
| Negligible $P$-$\Delta$ regime | $\theta = P\Delta_1/(Vh) \le 0.10$ | $B_2 = (1 - \theta)^{-1} \le 1.11$ | First-order analysis remains within $\sim 10\%$ of second-order drift |
| Critical $P$-$\Delta$ instability | $\theta > 0.25$ (inelastic $\theta_{\text{max}}$ cap) | $k_{\text{eff}} = k(1 - \theta)$ degrades rapidly | Negative post-yield stiffness accelerates ratcheting sidesway collapse |
| Rigid vs. flexible diaphragm | Slab in-plane stiffness vs. vertical frames | $T_{\text{chord}} = w_u L_d^2 / (8 d_d)$ | Rigid slabs distribute shear by frame stiffness; flexible decks distribute by tributary area |

## 7. Model Breakdown & Field Confounders

Linear-elastic single-story lateral stiffness and $B_2 = (1-\theta)^{-1}$ models break down under four field confounders:
1. **Panel-zone shear distortion and column axial elongation:** In welded steel moment frames, beam-column web panel-zone shear deformation can add $15\%$–$30\%$ to elastic drift beyond centerline flexural calculations; in tall braced frames, vertical column axial shortening creates global cantilever overturning drift that dominates over diagonal brace elongation.
2. **Inelastic cyclic brace buckling and stiffness degradation:** Under earthquake reversals, compression braces buckle permanently and elongate on subsequent tension cycles, pinching hysteresis loops and amplifying inelastic $P$-$\Delta$ drift far beyond elastic $\theta$.
3. **Diaphragm flexibility and plan torsional eccentricity:** Long narrow roofs ($L_d/d_d > 3$) or bare corrugated metal decks deflect in-plane between braced lines, while offset cores create torsional moment $V e_t$ that overloads perimeter frames on the flexible edge.
4. **Non-operational scope boundaries:** All braced bays, moment frames, and $P$-$\Delta$ drift evaluations above are synthetic teaching models; PE structural stamping, seismic code certification, prequalified connection detailing, and municipal permit submittals are strictly excluded.
