# Transverse Shear Stress (Jourawski Formula), Shear Flow in Built-Up Beams, and Shear Center

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Derivation of the Jourawski Transverse Shear Formula

In non-uniform bending ($V = dM/dx \neq 0$), longitudinal normal stress $\sigma_x = -My/I$ varies along the beam axis $x$. Isolating a differential slice of length $\Delta x$ above an arbitrary horizontal cut located at height $y_1$ (defining partial area $A^*$ between $y_1$ and the free top surface), the unbalanced axial force from $\Delta M$ must be resisted by horizontal shear stress $\tau_{xy}$ across the cut width $t(y_1)$:

$$\Delta H = \int_{A^*} \frac{\Delta M\,y}{I}\,dA = \tau\,t\,\Delta x \implies \tau(y_1) = \frac{V\,Q(y_1)}{I\,t(y_1)}, \qquad Q(y_1) = \int_{A^*} y\,dA = \bar{y}^*\,A^*.$$

Here $Q(y_1)$ is the first moment of area of the isolated portion $A^*$ taken about the **entire section's neutral axis**, $I$ is the total section second moment, and $t$ is the cut width. By symmetry of the Cauchy stress tensor ($\tau_{yx} = \tau_{xy}$), this horizontal shear equals the vertical transverse shear stress at level $y_1$.

For a solid rectangle of width $b$ and depth $h$, $Q(y) = \frac{b}{2}\left(\frac{h^2}{4} - y^2\right)$ yields a parabolic profile vanishing at the top/bottom free surfaces ($y = \pm h/2$) and peaking at the neutral axis ($y = 0$) at $\tau_{\max} = \frac{3}{2}\frac{V}{bh}$, fifty percent higher than the average shear $V/A$. For a solid circle of radius $R$, $\tau_{\max} = \frac{4}{3}\frac{V}{\pi R^2}$. In wide-flange I-beams, the abrupt decrease in width from flange $b_f$ to web $t_w$ concentrates over $90\%$ of vertical shear resistance in the web, where $\tau_{\text{web}}$ varies mildly from web-flange junction to neutral axis.

## 2. Shear Flow in Built-Up Beams and Fastener Spacing

When timber, aluminum, or steel plates are joined longitudinally with nails, bolts, or welds to form a composite I- or box section, the longitudinal shear force per unit beam length crossing a glue line or fastener row is the **shear flow** $q$:

$$q = \frac{V\,Q_{\text{attached}}}{I} \quad [\text{N/m}].$$

If $n_r$ parallel rows of fasteners spaced longitudinally at pitch $s$ connect the attached flange to the web(s), and each fastener carries allowable shear capacity $F_{\text{allow}}$, equilibrium over one pitch interval requires $n_r F_{\text{allow}} \ge q s$, giving maximum spacing $s_{\max} = n_r F_{\text{allow}} / q$. Notice that $Q_{\text{attached}}$ is strictly the first moment of the piece(s) *isolated by the fastener planes*, not the entire section above the neutral axis.

## 3. Thin-Walled Open Sections and the Shear Center

In an open thin-walled section lacking vertical symmetry—such as a C-channel loaded vertically—horizontal shear flow runs along the top and bottom flanges in opposite directions, creating a horizontal force couple $F_f$ in addition to the vertical web resultant $V$. Unless the external transverse load acts through a specific point called the **shear center** ($e$ measured behind the web centerline), the internal shear-flow resultant induces an unintended twisting torque $T = V e$. For a symmetric C-channel with flange centerline width $b_f$, centerline web height $h$, uniform wall thickness $t$, and neutral-axis second moment $I_z$, integrating linear flange shear flow gives:

$$e = \frac{b_f^2\,h^2\,t}{4\,I_z} \approx \frac{b_f^2}{2 b_f + h / 3}.$$

Applying vertical load through the shear center produces pure bending without twist even though the shear center lies entirely outside the material of the channel.

## 4. Worked Example: I-Beam Shear Flow and Fastener Pitch

Consider a synthetic built-up steel I-beam (top and bottom flanges $160\text{ mm} \times 16\text{ mm}$, central web $12\text{ mm} \times 200\text{ mm}$, total depth $232\text{ mm}$) carrying $V = 120.0\text{ kN}$. Each flange is attached to the web by twin angle cleats with two parallel rows of bolts ($n_r = 2$, $F_{\text{allow}} = 14.0\text{ kN}$ per bolt):

1. **Total second moment:**
   $$I = \frac{12(200)^3}{12} + 2\left[\frac{160(16)^3}{12} + (160 \times 16)(108)^2\right] = 8.000 \times 10^6 + 59.830 \times 10^6 = 6.7830 \times 10^7\text{ mm}^4.$$
2. **Shear flow at flange-web joint:**
   $$Q_{\text{flange}} = (160 \times 16)(108) = 276{,}480\text{ mm}^3, \qquad q = \frac{120{,}000 \times 276{,}480}{6.7830 \times 10^7} = 489.1\text{ N/mm}.$$
3. **Bolt pitch and peak web shear:** Maximum spacing is $s_{\max} = \frac{2 \times 14{,}000}{489.1} = 57.2\text{ mm}$. At the neutral axis, $Q_{\max} = 276{,}480 + (12 \times 100)(50) = 336{,}480\text{ mm}^3$, yielding $\tau_{\max} = \frac{120{,}000 \times 336{,}480}{6.7830 \times 10^7 \times 12} = 49.60\text{ MPa}$.

## 5. Model Boundaries

Jourawski's formula averages shear stress across width $t$; in wide thin flanges or near concentrated supports ($x < h$), 2D shear-lag and local bearing effects distort $\tau(y)$ significantly. Shear center locations assume linear elasticity and neglect cross-sectional distortion.
