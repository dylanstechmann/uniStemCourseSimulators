# Helical Compression and Extension Springs: Curvature Correction, Buckling, and Fatigue

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no spring-coiling heat-treatment recipe or valve-train dynamic certification.

## 1. Helical Wire Torsion and Curvature Correction ($K_B$ / $K_W$)

An axial compressive or tensile force $F$ along a helical spring of mean coil diameter $D$ and wire diameter $d$ twists the wire cross section with torque $T = F D / 2$ while simultaneously imposing direct transverse shear $F$. Defining the **spring index** $C = D / d$ (typically kept within $4 \le C \le 12$ to prevent coiling cracks or coil tangling), superposing direct shear $\tau_d = 4F/(\pi d^2)$ and torsional shear $\tau_t = 8FD/(\pi d^3)$ gives $(1 + 0.5/C)\frac{8FD}{\pi d^3}$.

However, curved beams shift the neutral torsional axis inward, concentrating stress further at the **inner coil diameter**. Incorporating both direct shear and curvature effects gives the **Bergsträsser factor** $K_B$ (or closely matching Wahl factor $K_W$):

$$K_B = \frac{4C + 2}{4C - 3}, \qquad \tau_{\max} = K_B\,\frac{8\,F\,D}{\pi\,d^3}.$$

Note that for static pre-set springs where local inner-coil yielding relieves curvature peaks without affecting bulk load capacity, designers often check static yielding using $K_s = 1 + 0.5/C$, whereas cyclic fatigue analysis *always* retains full $K_B$ (or $K_W$).

## 2. Spring Rate $k$, End Conditions, and Solid Height

Applying Castigliano's strain-energy theorem across $N_a$ active coils of shear modulus $G$ yields the axial force–deflection stiffness $k$ (neglecting minor direct-shear deflection):

$$k = \frac{F}{y} = \frac{d^4\,G}{8\,D^3\,N_a}.$$

End geometry determines how many total coils $N_t$ are inactive against seats: for **plain** ends $N_t = N_a$; for **plain and ground** $N_t = N_a + 1$; for **squared** or **squared-and-ground** ends $N_t = N_a + 2$, giving solid height $L_s = d\,N_t$ (or $d(N_t + 1)$ for unground plain ends). Designers normally preserve a clash allowance of at least $15\%$ of working deflection before reaching $L_s$ so shock loads do not bottom coils violently.

## 3. Lateral Buckling and Spring Fatigue (Zimmerli)

Slender helical compression springs buckle laterally when free length $L_0$ is too large relative to mean coil diameter $D$. For steel springs with Poisson ratio $\nu \approx 0.29$, stability is guaranteed across all deflections up to solid height when:

$$L_0 < \frac{\pi\,D}{\alpha}\sqrt{\frac{2(E - G)}{2G + E}} \approx 2.63\,\frac{D}{\alpha},$$

where end-condition constant $\alpha = 0.5$ for **fixed/squared-and-ground parallel plates** ($L_0 < 5.26\,D$), $0.707$ for one fixed and one pivoted end, and $1.0$ for both ends pivoted ($L_0 < 2.63\,D$). Under cyclic load $F_{\min}$ to $F_{\max}$, springs experience purely fluctuating shear ($\tau_a, \tau_m > 0$) evaluated via Goodman-style shear criteria using torsional ultimate strength $S_{su} \approx 0.67\,S_{ut}$ and Zimmerli's shot-peened or unpeened shear endurance data.

## 4. Worked Example: Helical Spring Stress, Stiffness, and Stability

Consider a squared-and-ground steel compression spring ($d = 3.50\text{ mm}$, $D = 28.0\text{ mm}$, $N_a = 12$, $G = 79.3 \times 10^3\text{ MPa}$) compressed by $F = 350\text{ N}$:

1. **Spring index and Bergsträsser factor:** $C = 28.0 / 3.50 = 8.00$, giving $K_B = \frac{32 + 2}{32 - 3} = \frac{34}{29} = 1.1724$.
2. **Peak shear stress:** $\tau_{\max} = 1.1724 \times \frac{8(350)(28.0)}{\pi (3.50)^3} = 683.4\text{ MPa}$.
3. **Spring rate and buckling bound:** $k = \frac{3.50^4 \times 79{,}300}{8(28.0)^3(12)} = 5.653\text{ N/mm}$, so deflection is $350 / 5.653 = 61.9\text{ mm}$; stability across all deflections requires $L_0 < 5.26 \times 28.0 = 147.3\text{ mm}$.

## 5. Model Assumptions and Scope Boundaries

Helical spring formulas assume small pitch angles ($< 12^\circ$), uniform coil spacing without progressive coil clash, and linear-elastic wire behavior below torsional yield $S_{sy}$. Extension springs additionally carry high bending-torsion concentrations at end hooks and built-in initial coil tension. All values are synthetic teaching examples and do not certify spring manufacturing lots.
