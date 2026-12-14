# Modular Prefabrication Tolerance Stacks, Rigging Sling Tension, and Crane Stability Margins

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no crane-lift permit, OSHA rigging plan, or operational lifting SOP.

## 1. Worst-Case Versus Root-Sum-Square Tolerance Stacks

Modular construction fabricates wall cassettes, volumetric pods, and steel frames off-site and assembles them on pre-poured foundations. When $n$ independent manufacturing dimensions $x_i$ with symmetric tolerances $\pm \Delta_i$ stack along a joint gap $G$, two bounding accumulation models govern fit-up:

1. **Worst-case linear stack ($\Delta_{\text{WC}}$):** assumes every component hits its extreme tolerance limit simultaneously in the same direction:
   $$\Delta_{\text{WC}} = \sum_{i=1}^{n} |\Delta_i|.$$
2. **Root-sum-square statistical stack ($\Delta_{\text{RSS}}$):** models each $\Delta_i$ as an independent zero-mean dispersion scaled identically (e.g., $\pm 3\sigma_i$), so variances add:
   $$\Delta_{\text{RSS}} = \sqrt{\sum_{i=1}^{n} \Delta_i^2}.$$

While $\Delta_{\text{RSS}} < \Delta_{\text{WC}}$ allows tighter joint clearances when dimensions are genuinely independent, systematic calibration bias (such as thermal expansion of a steel jig or foundation anchor-bolt offset) violates zero-mean independence and adds **linearly** to $\Delta_{\text{RSS}}$.

## 2. Sling-Angle Tension Amplification in Rigging Geometry

Lifting a prefabricated module of static weight $W$ with a symmetric two-leg bridle sling inclined at angle $\theta$ above the horizontal (or sling length $L_s$ spanning vertical rise $H_s$ above pick points, so $\sin\theta = H_s / L_s$) requires vertical equilibrium $2 T_{\text{sling}} \sin\theta = W_{\text{dyn}}$:

$$T_{\text{sling}} = \frac{W_{\text{dyn}}}{2 \sin\theta} = \frac{W_{\text{dyn}} L_s}{2 H_s}, \qquad W_{\text{dyn}} = (1 + a_{\text{dyn}}) W,$$

where $a_{\text{dyn}} \ge 0$ is a synthetic dynamic inertial amplification factor for acceleration during hoist or slewing. Notice the nonlinear geometric penalty: at $\theta = 60^\circ$, $T_{\text{sling}} = 0.577 W_{\text{dyn}}$; at $\theta = 30^\circ$, $T_{\text{sling}} = 1.000 W_{\text{dyn}}$ (each leg carries the full load!); and as $\theta \to 15^\circ$, $T_{\text{sling}} = 1.932 W_{\text{dyn}}$, nearly quadrupling horizontal inward compression on the module roof frame ($F_{\text{comp}} = T_{\text{sling}} \cos\theta = \frac{W_{\text{dyn}}}{2 \tan\theta}$). Using a spreader beam keeps $\theta$ steeper without needing excessive vertical headroom.

## 3. Crane Tipping Stability Margin

At a given boom radius $r_{\text{boom}}$ from the crane's tipping fulcrum (outrigger line), static overturning moment combines the lifted dynamic module weight ($W_{\text{dyn}} r_{\text{boom}}$) and boom dead-weight moment ($W_{\text{boom}} r_b$). Counteracting this overturning demand are the counterweight and chassis stabilizing moments ($M_{\text{stab}} = M_{\text{cw}} + M_{\text{chassis}}$):

$$M_{\text{OT}} = W_{\text{dyn}} r_{\text{boom}} + W_{\text{boom}} r_b, \qquad \text{FS}_{\text{tip}} = \frac{M_{\text{stab}}}{M_{\text{OT}}}.$$

In mobile-crane mechanics, rated capacity at large radii is usually governed by **tipping stability** ($1 / r_{\text{boom}}$ scaling) rather than structural boom buckling—doubling pick radius halves allowable tipping load!

## 4. Worked Example: Assembly Gap Stack, Bridle Sling, and Tipping Margin

Analyze a synthetic 3-module facade run (`SynthMod-10`) fabricated with three bays of $\pm 3.0\text{ mm}$ panel tolerance, one $\pm 4.0\text{ mm}$ joint seal tolerance, and one $\pm 2.0\text{ mm}$ anchor-plate offset.

1. **Tolerance stack comparison:**
   - Worst-case stack: $\Delta_{\text{WC}} = 3(3.0) + 4.0 + 2.0 = 15.0\text{ mm}$.
   - Statistical RSS stack: $\Delta_{\text{RSS}} = \sqrt{3(3.0^2) + 4.0^2 + 2.0^2} = \sqrt{27 + 16 + 4} = \sqrt{47} = 6.856\text{ mm}$.
   If the foundation slab exhibits a systematic $+4.0\text{ mm}$ shrinkage bias across the bay, the combined bound becomes $4.0 + 6.856 = 10.86\text{ mm}$.
2. **Sling tension and inward compression:** One module weighs $W = 120.0\text{ kN}$ with dynamic factor $a_{\text{dyn}} = 0.15$ ($W_{\text{dyn}} = 138.0\text{ kN}$), lifted by a two-leg bridle of sling length $L_s = 5.00\text{ m}$ at vertical height $H_s = 3.00\text{ m}$ ($\sin\theta = 0.600$, $\theta = 36.87^\circ$, $\cos\theta = 0.800$).
   - Sling tension per leg: $T_{\text{sling}} = \frac{138.0}{2(0.600)} = 115.0\text{ kN}$.
   - Horizontal inward compression on roof beam: $F_{\text{comp}} = 115.0 \times 0.800 = 92.0\text{ kN}$.
   If vertical headroom drops to $H_s = 1.50\text{ m}$ ($\sin\theta = 0.300$), sling tension doubles to $230.0\text{ kN}$ per leg!
3. **Tipping stability check:** A synthetic crane has stabilizing moment $M_{\text{stab}} = 4200\text{ kN}\cdot\text{m}$ about its outrigger fulcrum, boom weight $W_{\text{boom}} = 80.0\text{ kN}$ at center-of-gravity radius $r_b = 7.50\text{ m}$, and lifts $W_{\text{dyn}} = 138.0\text{ kN}$ at radius $r_{\text{boom}} = 16.0\text{ m}$:
   $$M_{\text{OT}} = 138.0(16.0) + 80.0(7.50) = 2208 + 600 = 2808\text{ kN}\cdot\text{m}, \qquad \text{FS}_{\text{tip}} = \frac{4200}{2808} = 1.496.$$

## 5. Model Assumptions and Non-Operational Boundaries

Two-leg sling equilibrium assumes symmetric center of gravity; an offset center of gravity shifts load unevenly onto the closer leg, and four-leg rigid spreader picks can carry all weight on two diagonally opposite legs! Crane tipping calculations ignore wind sail area, outrigger soil bearing pressure, and dynamic boom-deflection radius growth. All figures are synthetic mechanical exercises; no rigging certification, OSHA lift plan, or crane-chart approval is implied.
