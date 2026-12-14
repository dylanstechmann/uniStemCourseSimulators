# Coupled Modular Facility Multi-Constraint Trade-Offs: Mass, Envelope, Hydrology, and Schedule

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no architectural permit, PE seal, or procurement specification.

## 1. Why Subsystem Optimizations Collide in Modular Construction

Optimizing structural framing, geotechnical footings, building thermal envelopes, stormwater drainage, and construction schedules in isolation creates unintended cross-domain penalties. A change in one subsystem alters state variables across several others simultaneously:
- **Slab and cladding mass ($D$):** Thickening concrete slabs or adding heavy masonry thermal mass increases dead weight $D$, driving higher factored gravity bending $M_u$, larger footing bearing pressures $q_{\max}$, heavier crane pick weights $W_{\text{dyn}}$, and potentially larger primary consolidation settlement $S_c$ on compressible clay.
- **Footprint area vs. roof-runoff coupling ($B, A_{\text{roof}}$):** Spreading a single-story facility horizontally reduces column axial loads and foundation stress increments $\Delta\sigma'_v$, yet expands impervious roof area $A_{\text{roof}}$ (raising Rational peak runoff $Q_p$) and exterior roof/wall envelope area $A_{\text{env}}$ (raising conductive loss $U_{\text{eff}} A_{\text{env}} \Delta T$).
- **Wall stud spacing and structural framing ($f_{\text{bridge}}$):** Tightening stud or structural-girt spacing boosts lateral wind/axial capacity, yet raises the thermal-bridge fraction $f_{\text{bridge}}$, inflating $U_{\text{eff}}$ unless continuous exterior insulation offsets the bridge.
- **Prefabrication module size ($L_{\text{mod}}, W_{\text{mod}}$):** Consolidating into fewer, larger volumetric modules reduces field critical-path assembly joints and tolerance-stack interfaces ($\Delta_{\text{RSS}}$), yet forces heavier dynamic crane picks at larger boom radii ($M_{\text{OT}} = W_{\text{dyn}} r_{\text{boom}} + W_{\text{boom}} r_b$).

## 2. Coupled Sensitivity Ratios for Preliminary Trade-Offs

To compare competing facility layouts quantitatively before running full finite-element or dynamic hydrological solvers, write normalized sensitivity margins around a baseline design:

1. **Structural mass–bearing coupling:** Raising total building dead load by $\Delta D$ shifts footing contact pressure linearly by $\Delta q = \Delta D / (N_{\text{pad}} B^2)$ and shifts consolidation settlement logarithmically by $\Delta S_c \propto \log_{10}\!\left(1 + \frac{\Delta\sigma'_v}{\sigma'_{v0} + \Delta\sigma'_{v,\text{base}}}\right)$. Notice that widening footing width $B$ quadratically reduces $q_{\text{act}} \propto B^{-2}$ while increasing footing concrete volume (self-weight) roughly as $B^2 t_f$.
2. **Envelope–bridging trade-off:** Given cavity transmittance $U_{\text{cav}}$ and bridge transmittance $U_{\text{stud}}$, adding continuous exterior thermal break resistance $\Delta R_{\text{ext}}$ reduces *both* paths in series:
   $$U'_{\text{eff}} = \frac{1 - f_{\text{bridge}}}{R_{\text{cav}} + \Delta R_{\text{ext}}} + \frac{f_{\text{bridge}}}{R_{\text{stud}} + \Delta R_{\text{ext}}},$$
   yielding sharply nonlinear returns because $\Delta R_{\text{ext}}$ eliminates the parallel short-circuit across the studs.
3. **Runoff–conveyance vs. detention trade-off:** When impervious roof expansion lifts $Q_p$ above existing swale capacity $Q_{\text{cap}}$ ($\eta_Q = Q_p / Q_{\text{cap}} > 1$), either swale cross-sectional depth/width must increase (via Manning $Q_{\text{cap}} \propto A_w R_h^{2/3}$) or on-site detention storage $\Delta V \approx (Q_p - Q_{\text{cap}})\Delta t$ must absorb the surge.

## 3. Worked Example: Multi-Constraint Trade-Off Between Two Modular Layouts

Compare two synthetic $600\text{ m}^2$ modular lab configurations (`Layout-S1` single-story $20\times 30\text{ m}$ vs. `Layout-S2` two-story $15\times 20\text{ m}$ footprint) on identical site soil ($q_{\text{ult}} = 300.0\text{ kPa}$, compressible clay $C_c H_0 / (1+e_0) = 250.0\text{ mm}$, $\sigma'_{v0} = 100.0\text{ kPa}$) and storm intensity ($i = 72.0\text{ mm/h}$, $C_{\text{roof}} = 0.90$, swale capacity $Q_{\text{cap}} = 0.100\text{ m}^3/\text{s}$).

- **`Layout-S1` ($A_{\text{roof}} = 600\text{ m}^2 = 0.060\text{ ha}$, $8$ perimeter/interior pads of $B = 2.00\text{ m}$, total load $2400\text{ kN} \to 300\text{ kN/pad}$):**
  - Footing pressure: $q_{\text{act}} = 300 / 4.00 = 75.0\text{ kPa} \implies \text{FS}_{\text{bear}} = 300 / 75 = 4.00$.
  - With $\Delta\sigma'_v = 20.0\text{ kPa}$ at clay mid-depth: $S_c = 250 \log_{10}(120/100) = 19.80\text{ mm}$.
  - Roof runoff: $Q_p = 0.90 \times 72.0 \times 0.060 / 360 = 0.0108\text{ m}^3/\text{s}$ ($\eta_Q = 0.108$).
  - Envelope wall + roof area (height $3.5\text{ m}$): $A_{\text{env}} = 600 + 2(20+30)(3.5) = 950\text{ m}^2$. At $U_{\text{eff}} = 0.28\text{ W/(m}^2\cdot\text{K)}$ and $\Delta T = 25\text{ K}$, $Q_{\text{cond}} = 0.28 \times 950 \times 25 = 6650\text{ W}$.
- **`Layout-S2` (two-story $300\text{ m}^2$ footprint $= 0.030\text{ ha}$, $6$ shared pads of $B = 2.00\text{ m}$, total load $2700\text{ kN} \to 450\text{ kN/pad}$):**
  - Footing pressure jumps to $q_{\text{act}} = 450 / 4.00 = 112.5\text{ kPa} \implies \text{FS}_{\text{bear}} = 300 / 112.5 = 2.667$ (below a $\text{FS} \ge 3.00$ screening target!).
  - Higher $\Delta\sigma'_v = 35.0\text{ kPa}$ raises settlement to $S_c = 250 \log_{10}(135/100) = 32.58\text{ mm}$.
  - Yet roof runoff halves ($Q_p = 0.0054\text{ m}^3/\text{s}$) and compact envelope area ($A_{\text{env}} = 300 + 2(15+20)(7.0) = 790\text{ m}^2$) drops conductive heat loss by $16.8\%$ to $5530\text{ W}$.
  Reconciling `Layout-S2` requires widening each pad from $2.00\text{ m}$ to $2.25\text{ m}$ ($q_{\text{act}} = 88.9\text{ kPa}$, $\text{FS} = 3.375$), illustrating how envelope and hydrology savings must be checked against foundation capacity.

## 4. Model Assumptions and Non-Operational Boundaries

Coupled screening equations treat structural, geotechnical, hygrothermal, and hydrological subsystems as quasi-static algebraic balances without dynamic soil–structure interaction, 3D thermal conduction, or unsteady flood routing. All layouts, weights, and costs are synthetic teaching models; no architectural design seal, building permit, or construction execution instruction is provided.
