# Coupled Structural-Geotechnical-Hydrologic Facility Trade-Offs

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping, municipal permit, or contractor cost claims.

## 1. Coupled Load, Stress-Bulb, and Footprint Interactions

Real facility design rarely optimizes one structural, geotechnical, or hydrologic variable in isolation because architectural bay spacing, framing material, foundation width, and site impervious cover couple across subsystem boundaries:
- **Bay span vs. foundation stress bulb:** Widening structural bay spans reduces column count while concentrating vertical service load $P_{\text{serv}}$ onto fewer spread footings. Using a simplified $2:1$ stress-spread model at clay mid-depth $z_c$ beneath a square footing of width $B$, vertical effective stress increment is $\Delta\sigma' = P_{\text{serv}} / (B + z_c)^2$. Notice that doubling $B$ reduces surface contact pressure $q_{\text{app}} = P_{\text{serv}}/B^2$ by $75\%$, yet reduces deeper stress $\Delta\sigma'$ much more modestly because the pressure bulb expands deeper into underlying compressible strata.
- **Superstructure mass vs. seismic and bearing demand:** Replacing heavy cast-in-place roof slabs with lighter steel decking lowers effective seismic weight $W = \sum w_i$ and ELF base shear $V = C_s W$, simultaneously easing lateral brace demands, column axial overturning couples, and footing eccentricities.
- **Impervious cover vs. detention volume:** Enlarging roof and paved service yards raises composite Curve Number $\text{CN}$ and Rational $C_{\text{comp}}$ while reducing time of concentration $t_c$. First-order detention volume scales with post-minus-pre runoff surplus $V_{\text{det}} = (Q_{d,\text{post}} - Q_{d,\text{pre}}) A$.

## 2. Decoupled vs. Tightly Coupled Sensitivity Levers

When an integrated candidate fails a single threshold, diagnosing whether a sensitivity lever is tightly coupled or nearly decoupled prevents cascading re-work. Adjusting downstream detention basin storage or outlet orifice area raises detention efficiency $\eta_{\text{det}}$ and lowers $Q_{\text{out}}$ without altering superstructure dead weight, column $KL/r$, or footing contact pressure. Conversely, shifting column spacing alters RC girder $M_u$, steel column $P_u$, footing width $B$, and consolidation settlement $\Delta H$ simultaneously.

## 3. Worked Example: 2:1 Stress-Bulb Settlement and Detention Surplus

1. **Stress-bulb coupling:** A column carrying $P_{\text{serv}} = 2400\text{ kN}$ on a $B = 3.00\text{ m}$ square footing above a $H_0 = 3.20\text{ m}$ NC clay layer ($e_0 = 0.85$, $C_c = 0.25$, $\sigma'_0 = 110.0\text{ kPa}$) at mid-depth $z_c = 3.00\text{ m}$ imposes $\Delta\sigma' = 2400 / (3.00 + 3.00)^2 = 66.67\text{ kPa}$ and settlement $\Delta H = (3200/1.85)(0.25)\log_{10}(176.67/110.0) = 89.03\text{ mm}$. Widening $B$ to $4.00\text{ m}$ drops surface pressure by $43.8\%$ yet lowers $\Delta\sigma'$ to $2400/49 = 48.98\text{ kPa}$ ($-26.5\%$), reducing settlement to $69.25\text{ mm}$.
2. **Detention surplus:** Raising 24-hour SCS runoff depth on a $2.40\text{ ha}$ parcel from $Q_{d,\text{pre}} = 36.0\text{ mm}$ to $Q_{d,\text{post}} = 68.0\text{ mm}$ requires $V_{\text{det}} = (0.068 - 0.036)(24{,}000) = 768.0\text{ m}^3$ of detention volume.

## 4. Model Assumptions and Scope Boundaries

The $2:1$ stress spread approximates elastic Boussinesq integration within $\sim 10\%$ beneath square footings, and scalar $V_{\text{det}}$ provides preliminary volumetric sizing prior to Modified Puls hydrograph routing. Commercial cost bidding, PE stamping, and municipal permits remain out of scope.
