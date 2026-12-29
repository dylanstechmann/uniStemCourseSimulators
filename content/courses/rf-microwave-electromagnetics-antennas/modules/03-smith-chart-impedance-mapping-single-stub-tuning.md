# Smith Chart Impedance Mapping, Normalized Admittance & Single-Stub Tuning

## Learning aims

Algebraically evaluating $Z_{\mathrm{in}}(\ell) = Z_0(Z_L + j Z_0 \tan\beta\ell)/(Z_0 + j Z_L \tan\beta\ell)$ and inverting complex impedances into admittances quickly becomes tedious—and obscures the geometric intuition of how transmission lines, series reactances, and shunt stubs transform impedance across frequency. In 1939, Phillip Smith mapped the entire right half of the complex normalized impedance plane ($\operatorname{Re}(z) \ge 0$) conformally inside the unit circle of the complex reflection plane ($|\Gamma| \le 1$). Far from an obsolete slide-rule relic, the **Smith chart** remains the native live display of every modern vector network analyzer (VNA) and microwave CAD suite! This module derives the **Möbius conformal mapping** generating constant-resistance and constant-reactance circles, proves why **impedance-to-admittance inversion** ($y = 1/z$) is an exact $180^\circ$ rotation through the chart origin, derives the exact closed-form **unity-conductance intersection susceptance** $|b| = 2|\Gamma|/\sqrt{1 - |\Gamma|^2}$, and synthesizes lossless **short-circuited and open-circuited single-stub shunt tuners** with bandwidth-optimal minimum-length selection.

## Conformal geometry of the normalized Smith chart

Normalize every impedance $Z = R + jX$ by real system impedance $Z_0$ to form dimensionless $z = r + jx = Z / Z_0$, and define complex reflection coefficient $\Gamma = \Gamma_r + j\Gamma_i$:

$$
\Gamma = \frac{z - 1}{z + 1} \quad \iff \quad z = \frac{1 + \Gamma}{1 - \Gamma}.
$$

Because this is a **Möbius (bilinear) conformal transformation**, every straight line in the $z$-plane maps to a circle (or diameter) in the $\Gamma$-plane while preserving right angles between constant-$r$ and constant-$x$ curves! Substitute $z = r + jx$ and $\Gamma = \Gamma_r + j\Gamma_i$, rationalize the denominator of $(1 + \Gamma_r + j\Gamma_i)/(1 - \Gamma_r - j\Gamma_i)$, and equate real and imaginary parts:

$$
r = \frac{1 - \Gamma_r^2 - \Gamma_i^2}{(1 - \Gamma_r)^2 + \Gamma_i^2}, \qquad x = \frac{2\,\Gamma_i}{(1 - \Gamma_r)^2 + \Gamma_i^2}.
$$

Completing the square in each equation reveals the exact families of Smith-chart circles:

$$
\left(\Gamma_r - \frac{r}{1 + r}\right)^2 + \Gamma_i^2 = \left(\frac{1}{1 + r}\right)^2, \qquad (\Gamma_r - 1)^2 + \left(\Gamma_i - \frac{1}{x}\right)^2 = \left(\frac{1}{x}\right)^2.
$$

Verify four physical landmarks immediately:
1. **Chart origin ($\Gamma = 0$):** Matched load $z = 1 + j0$ ($Z = Z_0$).
2. **Left horizon ($\Gamma = -1$):** Ideal short circuit ($z = 0$).
3. **Right horizon ($\Gamma = +1$):** Ideal open circuit ($z \to \infty$), where every constant-$r$ and constant-$x$ circle meets tangentially.
4. **Upper vs. lower hemisphere:** Positive reactance $x > 0$ (inductive loads) occupies the **upper** semicircle ($\Gamma_i > 0$), while negative reactance $x < 0$ (capacitive loads) occupies the **lower** semicircle ($\Gamma_i < 0$). All passive loads ($r \ge 0$) lie strictly inside or on the outer unit circle $|\Gamma| = 1$ (active negative-resistance oscillators or unstable transistors can push $|\Gamma| > 1$ outside the unit disk!).

## Derivation: admittance inversion, lossless rotation, and single-stub shunt tuning

### 1. Exact $180^\circ$ impedance-to-admittance inversion

Whenever you connect a matching element in **shunt (parallel)**, admittances add directly ($Y_{\mathrm{tot}} = Y_{\mathrm{line}} + Y_{\mathrm{stub}}$), making normalized admittance $y = g + jb = Y / Y_0 = 1/z$ vastly simpler than impedances. Compute the reflection coefficient of the inverted value $y = 1/z$:

$$
\Gamma(y) = \frac{y - 1}{y + 1} = \frac{1/z - 1}{1/z + 1} = \frac{1 - z}{1 + z} = -\Gamma(z)!
$$

Negating $\Gamma \to -\Gamma$ rotates any point by exactly **$180^\circ$ through the Smith chart center**—which is geometrically identical to traveling a quarter wavelength ($\ell = \lambda_g / 4$, $2\beta\ell = \pi$) along a lossless line! On the **admittance Smith chart**, the real axis still runs horizontally, constant-$g$ circles mirror constant-$r$ circles, the **lower** hemisphere now represents inductive susceptance ($b < 0$), and the **upper** hemisphere represents capacitive susceptance ($b > 0$).

### 2. Moving along a lossless transmission line ("toward generator")

Moving distance $d$ from the load toward the generator multiplies the reflection coefficient by a pure phase delay:

$$
\Gamma(d) = \Gamma_L\,e^{-j 2\beta d} = |\Gamma_L|\,e^{j(\theta_\Gamma - 2\beta d)}.
$$

Because the phase angle *decreases* by $2\beta d$, moving **toward the generator** rotates the operating point **clockwise** around a circle of constant radius $|\Gamma| = |\Gamma_L|$ centered at the chart origin! One complete $360^\circ$ revolution corresponds to $2\beta d = 2\pi$, i.e., a physical line distance of exactly **half a guided wavelength**:

$$
d_{360^\circ} = \frac{\lambda_g}{2} = \frac{v_p}{2\,f}.
$$

(On a lossy line with $\alpha > 0$, $\Gamma(d) = \Gamma_L e^{-2\alpha d} e^{-j 2\beta d}$ spirals clockwise *inward* toward the origin—explaining why a long lossy cable makes even a badly mismatched antenna look deceptively well matched at the VNA input!)

### 3. Single-stub shunt tuning: exact $g = 1$ intersection and stub length

Any passive load with $|\Gamma_L| < 1$ can be matched to $y = 1 + j0$ using just two lengths of uniform $Z_0$ transmission line: a main-line spacing $d$ from the load and a shunt reactive stub of length $\ell$ attached at $d$.
- **Step 1 (Rotate to the $g = 1$ circle):** Starting from normalized load admittance $y_L = 1/z_L$ at radius $|\Gamma| = |\Gamma_L|$, move clockwise toward the generator along the constant-$|\Gamma|$ circle until intersecting the **unity-conductance circle ($g = 1$)** at $y(d) = 1 \pm jb$. Because the reflection coefficient of $y = 1 + jb$ satisfies $\Gamma_y = -\Gamma_z = \frac{1 - (1 + jb)}{1 + (1 + jb)} = \frac{-jb}{2 + jb}$, taking squared magnitudes relates $|b|$ directly to $|\Gamma|$:

$$
|\Gamma|^2 = \frac{b^2}{4 + b^2} \quad \implies \quad b^2\,(1 - |\Gamma|^2) = 4\,|\Gamma|^2 \quad \implies \quad |b| = \frac{2\,|\Gamma|}{\sqrt{1 - |\Gamma|^2}}.
$$

Notice there are ALWAYS **two** valid intersections ($1 + jb$ and $1 - jb$) within every $\lambda_g / 2$ span! RF designers ordinarily select the **shorter** distance $d$ (and shorter stub length $\ell$) because shorter electrical lengths accumulate less phase slope $d(\beta\ell)/df$ off center frequency, preserving wider matching bandwidth!
- **Step 2 (Cancel $\pm jb$ with a lossless shunt stub):** Attach a lossless stub of characteristic admittance $Y_0$ supplying pure susceptance $y_{\mathrm{stub}} = \mp jb$ so $y_{\mathrm{tot}} = (1 \pm jb) + (\mp jb) = 1 + j0$. Setting $Z_L = 0$ or $Z_L \to \infty$ in the lossless impedance formula yields the two canonical stub admittances:

$$
y_{\mathrm{sc}}(\ell) = -j\,\cot(\beta\ell) \quad (\text{short-circuited stub}), \qquad y_{\mathrm{oc}}(\ell) = +j\,\tan(\beta\ell) \quad (\text{open-circuited stub}).
$$

In coaxial/waveguide fixtures, short-circuited stubs are preferred because a metallic short has low radiation loss and provides mechanical DC grounding; on planar microstrip PCBs, open-circuited stubs avoid drilling inductive ground vias (requiring only a tiny fringing-capacitance end-length correction!).

## Fully worked example

Design and verify normalized admittance mapping, $g = 1$ stub susceptance, and short/open stub lengths on a $Z_0 = 50.0\ \Omega$ RF system.

1. **Normalized impedance-to-admittance inversion ($Z_L = 50.0 + j50.0\ \Omega$ vs. $100.0 + j100.0\ \Omega$):**
   - For $Z_L = 50.0 + j50.0\ \Omega$, normalized impedance is $z_L = 1.00 + j1.00$. Inverting gives:

$$
y_L = \frac{1}{1.00 + j1.00} = \frac{1.00 - j1.00}{1.00^2 + 1.00^2} = 0.500 - j0.500 \implies g_L = 0.500,\ b_L = -0.500.
$$

   - *(Compare $Z_L = 100.0 + j100.0\ \Omega$: $z_L = 2.00 + j2.00$, so $y_L = (2 - j2)/(4 + 4) = 0.250 - j0.250$, giving $g_L = 0.250$.)*

2. **Required shunt stub susceptance magnitude on the $g = 1$ circle ($|\Gamma| = 0.500$):**
   - Rotating a load with $|\Gamma| = 0.500$ ($\mathrm{VSWR} = 3.00$) clockwise to the $g = 1$ circle gives:

$$
|b| = \frac{2\,(0.500)}{\sqrt{1 - (0.500)^2}} = \frac{1.000}{\sqrt{0.750}} = \frac{1.000}{0.8660} = 1.155.
$$

   At the upper intersection $y = 1 + j1.155$, the shunt stub must supply inductive susceptance $b_{\mathrm{stub}} = -1.155$; at the lower intersection $y = 1 - j1.155$, it supplies capacitive $b_{\mathrm{stub}} = +1.155$.

3. **Short-circuited stub electrical length for $b_{\mathrm{stub}} = -1.00$:**
   - Setting $y_{\mathrm{sc}} = -j\cot(\beta\ell_{\mathrm{sc}}) = -j(1.00)$ gives $\cot(\beta\ell_{\mathrm{sc}}) = 1.00$, whose shortest positive solution is:

$$
\beta\ell_{\mathrm{sc}} = \frac{\pi}{4} = 0.7854\ \mathrm{rad} \qquad \left(\ell_{\mathrm{sc}} = \frac{\lambda_g}{8}\right).
$$

4. **Physical Smith-chart rotation distance and open-stub length ($v_p = 180{,}000\ \mathrm{km/s}$, $f = 1{,}500{,}000\ \mathrm{kHz}$):**
   - Guided wavelength $\lambda_g = v_p / f = (1.80 \times 10^8) / (1.50 \times 10^9) = 0.1200\ \mathrm{m} = 120.0\ \mathrm{mm}$.
   - One complete $360^\circ$ revolution around the Smith chart requires physical line length $\lambda_g / 2 = 60.0\ \mathrm{mm}$.
   - An open-circuited shunt stub realizing capacitive susceptance $b_{\mathrm{oc}} = +1.00$ satisfies $\tan(\beta\ell_{\mathrm{oc}}) = 1.00 \implies \beta\ell_{\mathrm{oc}} = \pi/4$, so physical length is:

$$
\ell_{\mathrm{oc}} = \frac{\lambda_g}{8} = \frac{120.0}{8} = 15.00\ \mathrm{mm}.
$$

## Regimes, assumptions, and non-regulatory scope boundaries

Single-stub tuning requires adjustable placement distance $d$ along the main feedline—which is easy on a printed PCB layout but mechanically awkward inside rigid coaxial or waveguide plumbing! When stub locations must stay fixed (e.g., laboratory slide-screw or micrometer tuners), a **double-stub tuner** separated by $\lambda_g / 8$ or $3\lambda_g / 8$ is used instead (at the cost of a small "forbidden region" of load conductances that cannot be matched without moving the load reference plane). Real planar T-junctions also introduce parasitic junction shunt capacitance and series inductance that slightly shift the physical stub lengths during full-wave verification. All Smith-chart mappings and stub designs in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF transmitter authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD regulatory EMC certification, PE design stamp, university academic credit, or HR credentialing**.
