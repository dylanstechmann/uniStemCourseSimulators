# Eccentric Bolted Shear Groups and Welded Joint Throat Sizing

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no welding procedure specification (WPS), AWS/AISC structural code certification, or non-destructive weld inspection authorization.

## 1. Elastic Center-of-Gravity Method for Eccentric Bolted Shear

When a bracket transfers a shear force $V$ whose line of action misses the fastener group's centroid by eccentricity $e$, the fasteners carry both direct translational shear and an in-plane twisting moment $M = V\,e$. Assuming rigid connected plates and equal-stiffness bolts of shear areas $A_i$ at coordinates $(x_i, y_i)$ from the group centroid $(\bar{x}, \bar{y}) = (\sum A_i x_i / \sum A_i, \sum A_i y_i / \sum A_i)$:

$$\mathbf{F}_i' = \frac{A_i}{\sum A_j}\,\mathbf{V}, \qquad F_{i}'' = \frac{M\,r_i}{\sum_{j} r_j^2} \;\;(\text{equal bolt areas}),$$

where $r_i = \sqrt{x_i^2 + y_i^2}$ and $\mathbf{F}_i''$ acts perpendicular to radius vector $\mathbf{r}_i$ in the direction of moment $M$:

$$F_{x,i}'' = \mp \frac{M\,y_i}{\sum r_j^2}, \qquad F_{y,i}'' = \pm \frac{M\,x_i}{\sum r_j^2},$$

with signs chosen directly from the rotation sense of $M$ (sketch the arrow at each bolt rather than memorizing signs!). Superposing vector components $\mathbf{F}_i = \mathbf{F}_i' + \mathbf{F}_i''$ reveals the highest-loaded critical fastener—always the one farthest from the centroid on the side where direct and secondary shears add constructively.

## 2. Treating Welds as Lines: Throat Dimension and Unit Second Moments

Standard equal-leg fillet welds of leg size $h$ fail along their $45^\circ$ minimum throat thickness $t = h\cos 45^\circ \approx 0.707\,h$. By factoring out uniform throat thickness $t$, any fillet weld group reduces to a **unit-thickness line** whose area is total weld length $L = \sum l_k$, second moment of area under out-of-plane bending is $I = 0.707\,h\,I_u$, and polar moment under in-plane torsion is $J = 0.707\,h\,J_u$.

- For two parallel vertical welds of length $d$ spaced horizontally by $b$: $L = 2d$, $I_u = \frac{d^3}{6}$, and $J_u = \frac{d(3b^2 + d^2)}{6}$.
- For an all-around rectangular weld $b \times d$: $L = 2(b + d)$, $I_u = \frac{d^2(3b + d)}{6}$, and $J_u = \frac{(b + d)^3}{6}$.

Computing force per unit weld length ($\text{N/mm}$) for primary shear $f' = V / L$ and secondary bending/torsion $f'' = M c / I_u$ (or $M r / J_u$), taking the vector resultant $f = \sqrt{(f_x' + f_x'')^2 + (f_y' + f_y'')^2}$, and dividing by allowable throat shear stress $\tau_{\text{allow}}$ immediately sizes the required leg $h$:

$$t_{\min} = \frac{f}{\tau_{\text{allow}}}, \qquad h_{\min} = \frac{t_{\min}}{0.707}.$$

## 3. Worked Example: 4-Bolt Square Bracket

Consider four identical bolts arranged on a $100 \times 100\text{ mm}$ square ($x_i = \pm 50\text{ mm}, y_i = \pm 50\text{ mm}$) supporting a downward load $V = 20.0\text{ kN}$ at eccentricity $e = 150\text{ mm}$ right of the centroid ($M = 20.0 \times 150 = 3000\text{ kN}\cdot\text{mm}$ clockwise):

1. **Direct shear:** $F_y' = 20.0 / 4 = 5.00\text{ kN}$ downward on every bolt.
2. **Polar sum:** Each bolt has $r_i^2 = 50^2 + 50^2 = 5000\text{ mm}^2$, so $\sum r_j^2 = 20{,}000\text{ mm}^2$.
3. **Secondary shear magnitudes:** $F_x'' = \frac{3000 \times 50}{20{,}000} = 7.50\text{ kN}$, $F_y'' = \frac{3000 \times 50}{20{,}000} = 7.50\text{ kN}$.
4. **Critical right-side bolts:** Clockwise $M$ pushes right-side bolts downward, adding $F_y''$ to $F_y'$: $F_{\max} = \sqrt{7.50^2 + (5.00 + 7.50)^2} = 14.58\text{ kN}$.

## 4. Model Assumptions and Scope Boundaries

The elastic rivet/bolt group model assumes rigid gusset plates, uniform bearing clearances, and linear load-displacement without friction-slip load sharing (slip-critical joints distribute load via clamping friction until slip). Welded line analysis assumes uniform $45^\circ$ weld throats free of slag inclusions or root cracks. All synthetic examples exclude AWS/ASME weld procedure qualifications and structural engineering sign-off.
