# Transverse Shear Stress (Jourawski Formula), Shear Flow in Built-Up Beams, and Shear Center

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Transverse Shear Stress and the Jourawski Formula

Whenever bending moment varies along a beam ($V = dM/dx \neq 0$), longitudinal flexure stresses $\sigma_x = -My/I$ differ between adjacent cross sections. Horizontal equilibrium of any partial cross-sectional slice above cut coordinate $y_1$ demands a balancing longitudinal shear stress $\tau_{yx}$, which by Cauchy symmetry equals the vertical transverse shear stress $\tau_{xy}$:

$$\tau(y_1) = \frac{V\,Q(y_1)}{I\,t(y_1)}, \qquad Q(y_1) = \int_{A^*} y\,dA = \bar{y}^*\,A^*.$$

Here $Q(y_1)$ is the first moment of the isolated partial area $A^*$ (between $y_1$ and the outer free edge) evaluated strictly about the **entire cross section's neutral axis**, $I$ is the total centroidal second moment of area, and $t(y_1)$ is the total cut width at $y_1$.

In a solid rectangle ($b \times h$), $\tau(y)$ varies parabolically from zero at top and bottom surfaces to $\tau_{\max} = \frac{3}{2}\frac{V}{bh}$ at the neutral axis. In a solid circle, peak neutral-axis shear reaches $\tau_{\max} = \frac{4}{3}\frac{V}{A}$. In a wide-flange I-beam, the abrupt width drop from wide flange $b_f$ to slender web $t_w$ concentrates over $90\%$ of vertical shear resistance inside the web, where shear stress stays nearly uniform across the web depth.

## 2. Shear Flow in Built-Up Beams and Longitudinal Fastener Pitch

When individual planks, flanges, or cover plates are joined by nails, bolts, rivets, or continuous welds to form a composite I-beam or box girder, the horizontal shear force transmitted per unit beam length across the connection interface is the **shear flow** $q$:

$$q = \frac{V\,Q_{\text{attached}}}{I} \quad [\text{N/m}].$$

If $n_r$ parallel rows of fasteners spaced at longitudinal pitch $s$ transfer this shear flow and each fastener has allowable shear capacity $F_{\text{allow}}$, horizontal equilibrium over one pitch length requires $n_r F_{\text{allow}} \ge q s$, giving the maximum permitted fastener spacing $s_{\max} = n_r F_{\text{allow}} / q$. Crucially, $Q_{\text{attached}}$ belongs strictly to the attached piece(s) isolated by the cut through the fastener plane(s), never automatically to the entire half-section above the neutral axis.

## 3. Thin-Walled Open Sections and the Shear Center

In an open thin-walled section lacking an axis of symmetry parallel to the shear load—such as a C-channel loaded vertically—horizontal shear flows in the top and bottom flanges point in opposite horizontal directions, forming an internal horizontal force couple $F_f h$ in addition to the vertical web resultant $V$. If the external load $V$ acts through the geometric centroid, that internal couple twists the beam as it bends. Pure bending without torsion occurs only when the line of action of $V$ passes through the **shear center** (located at distance $e$ behind the web centerline of a C-channel):

$$e = \frac{b_f^2\,h^2\,t}{4\,I_z}.$$

Notably, the shear center of a C-channel lies entirely outside the physical cross section on the back side of the web.

## 4. First-Principles Derivation

### A. Differential Beam Sub-Element Equilibrium and Jourawski Formula Proof

Consider a prismatic beam segment of infinitesimal length $dx$ spanning from station $x$ (bending moment $M$) to station $x + dx$ (bending moment $M + dM$). Slice this segment horizontally at elevation $y = y_1$ and isolate the upper sub-element of cross-sectional area $A^*$ (from $y = y_1$ to the free top surface $y = c_{\text{top}}$) with bottom cut area $t(y_1)\,dx$. On the left face ($x$), the axial normal force acting on $A^*$ is $F_L = \int_{A^*} \left(-\frac{M y}{I}\right)dA$; on the right face ($x + dx$), it is $F_R = \int_{A^*} \left(-\frac{(M + dM)y}{I}\right)dA$. Because the upper surface of the beam is traction-free, horizontal force balance ($\sum F_x = 0$) requires the net unbalanced axial force on $A^*$ to be equilibrated by the horizontal shear stress $\tau_{yx}$ across the bottom cut face of width $t(y_1)$:

$$\tau_{yx}\,t(y_1)\,dx + F_R - F_L = 0 \implies \tau_{yx}\,t(y_1)\,dx = \frac{dM}{I}\int_{A^*} y\,dA.$$

Dividing by $t(y_1)\,dx$, substituting differential beam equilibrium $dM/dx = V$, defining $Q(y_1) = \int_{A^*} y\,dA$, and invoking Cauchy stress tensor symmetry ($\tau_{xy} = \tau_{yx}$) proves both shear flow and the Jourawski transverse shear formula:

$$q(y_1) = \tau_{yx}\,t(y_1) = \frac{V\,Q(y_1)}{I}, \qquad \tau_{xy}(y_1) = \frac{V\,Q(y_1)}{I\,t(y_1)}.$$

Because the entire cross section has zero total first moment ($\int_A y\,dA = 0$), isolating the area *below* $y_1$ yields $-Q(y_1)$ with the identical magnitude $|\tau(y_1)|$; analysts may always pick whichever side of the cut is geometrically simpler.

### B. Exact Parabolic Rectangular Shear Profile and Cross-Section Equilibrium Check

Apply the Jourawski formula to a solid rectangle of width $b$ and depth $h$ ($I = b h^3 / 12$, cut width $t = b$). The partial area above horizontal cut $y \in [-h/2, h/2]$ has height $(h/2 - y)$ and centroid elevation $\bar{y}^* = \frac{1}{2}(h/2 + y)$:

$$Q(y) = b\left(\frac{h}{2} - y\right)\frac{1}{2}\left(\frac{h}{2} + y\right) = \frac{b}{2}\left(\frac{h^2}{4} - y^2\right).$$

Substituting $Q(y)$ and $I = b h^3 / 12$ into $\tau = VQ/(Ib)$ proves the parabolic shear stress profile:

$$\tau(y) = \frac{V \cdot \frac{b}{2}\left(\frac{h^2}{4} - y^2\right)}{\frac{b h^3}{12} \cdot b} = \frac{6 V}{b h^3}\left(\frac{h^2}{4} - y^2\right) = \frac{3}{2}\,\frac{V}{b h}\left(1 - \frac{4 y^2}{h^2}\right).$$

At the free outer faces ($y = \pm h/2$), $\tau = 0$, satisfying traction-free boundary conditions identically. At the neutral axis ($y = 0$), $\tau_{\max} = \frac{3}{2}\frac{V}{A}$. As a self-consistency check, integrating $\tau(y)\,b\,dy$ across the full depth recovers the exact shear resultant:

$$\int_{-h/2}^{h/2} \frac{3 V}{2 h}\left(1 - \frac{4 y^2}{h^2}\right)dy = \frac{3 V}{2 h}\left[h - \frac{4}{h^2}\frac{h^3}{12}\right] = \frac{3 V}{2}\left(\frac{2}{3}\right) = V.$$

By an analogous integral around the circular chord width $t(y) = 2\sqrt{R^2 - y^2}$ for a solid circle ($I = \pi R^4/4$), $Q(0) = \frac{2}{3}R^3$ gives $\tau_{\max} = \frac{4}{3}\frac{V}{\pi R^2}$; for a thin-walled circular tube of mean radius $R$ and wall thickness $t \ll R$ (two cut walls of total width $2t$, $I = \pi R^3 t$, $Q(0) = 2 R^2 t$), $\tau_{\max} = \frac{V(2 R^2 t)}{(\pi R^3 t)(2t)} = 2\frac{V}{2\pi R t} = 2\frac{V}{A}$.

### C. Thin-Walled Open C-Channel Shear Center Proof

Consider a thin-walled symmetric C-channel of uniform wall thickness $t$, vertical web centerline height $h$, and horizontal top and bottom flanges of centerline width $b_f$, loaded vertically downward by shear force $V$. Measure arc coordinate $s \in [0, b_f]$ inward from the free tip of the top flange ($y = +h/2$). The first moment of the flange segment of length $s$ about the neutral axis is $Q(s) = (t\,s)(h/2)$, producing a linearly growing horizontal shear flow:

$$q_{\text{flange}}(s) = \frac{V\,Q(s)}{I_z} = \frac{V\,t\,h}{2 I_z}\,s.$$

Integrating $q_{\text{flange}}(s)$ across the entire top flange yields the horizontal flange resultant force $F_f$ (pointing inward toward the web on one flange and outward on the opposite flange):

$$F_f = \int_0^{b_f} \frac{V\,t\,h}{2 I_z}\,s\,ds = \frac{V\,t\,h\,b_f^2}{4 I_z}.$$

The equal-and-opposite top and bottom flange forces $F_f$ separated by vertical distance $h$ exert a net twisting couple $T_{\text{int}} = F_f h$ about any point on the web centerline (where the vertical web shear resultant $V_{\text{web}} = V$ has zero lever arm). To guarantee zero twist, the external downward shear force $V$ must act at horizontal offset $e$ behind the web centerline such that its moment about the web centerline balances $F_f h$:

$$V\,e = F_f\,h = \frac{V\,t\,h^2\,b_f^2}{4 I_z} \implies e = \frac{b_f^2\,h^2\,t}{4 I_z}.$$

Inserting the thin-wall centerline second moment $I_z = \frac{t h^3}{12} + 2(b_f t)\left(\frac{h}{2}\right)^2 = \frac{t h^2}{12}(h + 6 b_f)$ cancels $t$ and $h^2$ cleanly, revealing a purely geometric closed-form expression:

$$e = \frac{b_f^2\,h^2\,t}{4 \cdot \frac{t h^2}{12}(h + 6 b_f)} = \frac{3 b_f^2}{6 b_f + h}.$$

Notice $e$ increases monotonically with flange width $b_f$ and approaches $b_f / 2$ when $b_f \gg h$, whereas $e \to 0$ as $b_f \to 0$ (recovering a symmetric flat bar).

## 5. Quantitative Scaling & Regime Comparison

| Cross-Section Geometry | Peak Shear Factor $\tau_{\max} / (V/A)$ | Shear-Flow Topology | Primary Engineering Limit |
| --- | --- | --- | --- |
| Solid rectangle ($b \times h$) | $1.50$ (exact parabolic) | Unidirectional vertical shear | Valid for $b / h \lesssim 1$; wide plates deviate at corners |
| Solid circle (radius $R$) | $1.333$ ($\frac{4}{3} V/A$) | Slight inward cant near edges | Exact 3D elasticity increases edge shear by $\sim 5\%$ ($\nu = 0.3$) |
| Thin-walled circular tube ($R \gg t$) | $2.00$ ($2 V/A$) | Sinusoidal $q(\theta) = \frac{V}{\pi R}\sin\theta$ | Diagonal web buckling under high $R/t$ |
| Wide-flange I-beam ($b_f t_f \gg t_w h$) | $\approx \frac{A}{A_{\text{web}}}$ ($\tau_{\text{web}} \approx V / A_{\text{web}}$) | Opposing flange flows feed web | Web crippling / shear buckling near point supports |
| Open C-channel (uniform $t$) | $\approx \frac{A}{A_{\text{web}}}$ | Closed-C flow generates torque $V e$ | Coupled bending–torsion unless loaded through shear center $e$ |

## 6. Worked Example: Built-Up I-Beam Shear Flow and Fastener Pitch

Consider a synthetic built-up steel I-beam (top and bottom flanges $160\text{ mm} \times 16\text{ mm}$, central web $12\text{ mm} \times 200\text{ mm}$, total depth $232\text{ mm}$) carrying vertical shear $V = 120.0\text{ kN}$. Each flange is connected to the web via twin angle cleats with two parallel bolt rows ($n_r = 2$, allowable bolt shear $F_{\text{allow}} = 14.0\text{ kN}$ per bolt):

1. **Total second moment:**
   $$I = \frac{12(200)^3}{12} + 2\left[\frac{160(16)^3}{12} + (160 \times 16)(108)^2\right] = 8.000 \times 10^6 + 59.830 \times 10^6 = 6.7830 \times 10^7\text{ mm}^4.$$
2. **Shear flow at flange–web joint:**
   $$Q_{\text{flange}} = (160 \times 16)(108) = 276{,}480\text{ mm}^3, \qquad q = \frac{120{,}000 \times 276{,}480}{6.7830 \times 10^7} = 489.1\text{ N/mm}.$$
3. **Bolt pitch and peak web shear:** Maximum longitudinal spacing is $s_{\max} = \frac{2 \times 14{,}000}{489.1} = 57.2\text{ mm}$. At the neutral axis, $Q_{\max} = 276{,}480 + (12 \times 100)(50) = 336{,}480\text{ mm}^3$, yielding peak web shear stress $\tau_{\max} = \frac{120{,}000 \times 336{,}480}{6.7830 \times 10^7 \times 12} = 49.60\text{ MPa}$.

## 7. Model Breakdown & Experimental Confounders

1. **Width-averaging breakdown in wide beams ($b > h$):** Jourawski's formula averages $\tau_{xy}$ uniformly across width $t$, yet 3D elasticity shows that Poisson anticlastic deformation elevates transverse shear stress at the outer corners of wide rectangular beams ($b/h = 2$ raises corner shear by $\sim 13\%$ above the Jourawski centerline value, and $b/h = 4$ raises it by nearly $40\%$).
2. **Shear lag in wide thin flanges:** In wide-flange box girders or aircraft wings, longitudinal normal stress lags behind $-My/I$ near free flange tips due to finite in-plane shear stiffness of the flange sheet, concentrating stress above the webs.
3. **Web–flange fillet stress concentration:** The abrupt geometric jump from width $b_f$ to $t_w$ violates 1D stress uniformity; real I-beams carry re-entrant corner stress concentrations that cannot be resolved by elementary $VQ/(It)$.
4. **Support-zone bearing and Saint-Venant distortion:** Within roughly one beam depth ($x < h$) of a concentrated load or reaction pad, direct compressive vertical stresses $\sigma_y$ couple with $\tau_{xy}$ and invalidate pure Jourawski shear distributions.

All built-up section dimensions, fastener capacities, and shear-center offsets here are synthetic instructional models and imply no AISC connection certification or PE structural design approval.
