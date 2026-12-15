# Lateral Force-Resisting Braced and Moment Frames

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or seismic code certification.

## 1. Concentrically Braced Frame Stiffness and Drift

Wind and seismic horizontal forces travel from roof and floor diaphragms into vertical lateral force-resisting systems. Concentrically braced frames mobilize axial truss stiffness rather than flexural frame bending, yielding substantially smaller lateral drift per unit steel mass than unbraced moment frames. For a single-bay tension-only diagonal brace spanning bay width $L_{\text{bay}}$ and story height $h$ (brace length $L_b = \sqrt{L_{\text{bay}}^2 + h^2}$, inclination $\cos\theta = L_{\text{bay}}/L_b$), applying lateral shear $V$ induces brace axial force $N_b = V/\cos\theta$. Neglecting column shortening, virtual work gives the brace-driven story drift:

$$\Delta_{\text{brace}} = \frac{V\,L_b}{E\,A_b\,\cos^2\theta}.$$

In chevron (inverted-V) braced bays, both braces share lateral shear elastically until the compression brace buckles; thereafter, the yielding tension brace's vertical force component exceeds the buckled compression brace's residual vertical component, imposing a large net downward unbalanced force at beam midspan.

## 2. Moment Frames and Strong-Column / Weak-Beam Hierarchy

Unbraced moment-resisting frames carry lateral shear via reverse-curvature bending in columns and girders, so story drift scales roughly with $h^3 / (12 E \sum I_c)$ amplified by girder flexibility. Under extreme seismic loading, brittle column flexural hinging at a single story concentrates inelastic drift into a soft-story collapse mechanism. Ductile moment-frame detailing therefore enforces a strong-column / weak-beam capacity hierarchy at every joint:

$$\frac{\sum M^*_{pc}}{\sum M^*_{pb}} > 1.0,$$

where $\sum M^*_{pc}$ sums reduced column plastic moment capacities (accounting for axial load) above and below the joint and $\sum M^*_{pb}$ sums expected girder plastic moments framing into the joint, forcing ductile hinges into distributed beams.

## 3. Rigid Diaphragm Chords and Collector Elements

Idealizing a floor or roof slab as a deep horizontal beam spanning $L_d$ between lateral frames with structural depth $d_d$ under uniform lateral wind line load $w_u$, maximum diaphragm bending moment $M_{\max} = w_u L_d^2 / 8$ resolves into perimeter flange chord tension and compression forces:

$$T_{\text{chord}} = C_{\text{chord}} = \frac{M_{\max}}{d_d}.$$

When a braced bay occupies only a short segment of a diaphragm line, collector (drag) struts aligned with the frame accumulate unit diaphragm shear along the unbraced length and deliver it axially into the braced bay.

## 4. Worked Example: Diagonal Braced Bay and Roof Diaphragm

1. **Braced bay:** Consider $L_{\text{bay}} = 6.00\text{ m}$, $h = 4.00\text{ m}$, $A_b = 3200\text{ mm}^2$, $E = 200{,}000\text{ MPa}$, and $V = 360.0\text{ kN}$. Then $L_b = \sqrt{52} = 7.2111\text{ m}$, $\cos\theta = 6/7.2111 = 0.83205$, brace force $N_b = 360.0/0.83205 = 432.67\text{ kN}$, and lateral drift $\Delta_{\text{brace}} = \frac{360{,}000 \times 7211.1}{200{,}000 \times 3200 \times 0.69231} = 5.86\text{ mm}$ (drift ratio $0.00146$).
2. **Roof diaphragm:** A $L_d = 36.0\text{ m}$ by $d_d = 15.0\text{ m}$ rigid roof diaphragm carrying $w_u = 18.0\text{ kN/m}$ develops $M_{\max} = 18.0(36^2)/8 = 2916\text{ kN}\cdot\text{m}$ and perimeter chord force $T_{\text{chord}} = 2916/15.0 = 194.4\text{ kN}$.

## 5. Model Assumptions and Scope Boundaries

Rigid-diaphragm assumptions break down on narrow high-aspect-ratio roofs or flexible wood/metal decks without concrete fill. Second-order $P$-$\Delta$ amplification, brace gusset buckling, and nonlinear cyclic hysteretic degradation are omitted from these linear-elastic synthetic exercises.
