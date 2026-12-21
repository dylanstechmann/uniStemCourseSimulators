# Power Screws, Threaded Fasteners, Joint Stiffness, and Preload Separation

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no torque-wrench calibration procedure, gasket qualification, or structural bolting code sign-off.

## 1. Power Screw Mechanics and Self-Locking

Power screws convert rotary input torque into high-force linear actuation along a helical thread characterized by mean diameter $d_m$, pitch $p$, and axial lead $l = n_{\text{starts}}\,p$. Unwrapping one complete revolution of the helix forms an inclined plane of base circumference $\pi d_m$, rise $l$, and helix (lead) angle $\lambda$ satisfying $\tan\lambda = l / (\pi d_m)$. Resolving Coulomb thread friction $f$ (or $\mu$) alongside thrust-collar friction $f_c$ at mean collar diameter $d_c$ determines both raising torque $T_R$ and lowering torque $T_L$:

$$T_R = \frac{F\,d_m}{2}\left(\frac{l + \pi f d_m}{\pi d_m - f l}\right) + \frac{F\,f_c\,d_c}{2}, \qquad T_L = \frac{F\,d_m}{2}\left(\frac{\pi f d_m - l}{\pi d_m + f l}\right) + \frac{F\,f_c\,d_c}{2}.$$

For standard Acme threads with included angle $2\alpha = 29^\circ$ ($\alpha = 14.5^\circ$), inclined thread flanks raise the normal reaction by $\sec\alpha$, replacing $f$ with $f\sec\alpha$ in the thread term (increasing friction torque slightly while easing machining and wear compensation).

## 2. Preloaded Bolted Joints: Stiffness Partitioning $C$

Tightening a structural fastener to initial tensile preload $F_i$ stretches the bolt shank into tension ($+F_i$) while clamping the joined plates in compression ($-F_i$). When an external separating tensile load $P$ acts across the joint, the bolt and compressed members behave as two parallel elastic springs of axial stiffnesses $k_b$ and $k_m$ as long as the interface remains closed. Defining the dimensionless **joint stiffness constant**:

$$C = \frac{k_b}{k_b + k_m},$$

the bolt carries only fraction $C\,P$ of the external load while the clamped plates shed compression by $(1 - C)\,P$:

$$F_b = F_i + C\,P, \qquad F_{m,\text{comp}} = F_i - (1 - C)\,P.$$

Making the bolt slender and compliant ($k_b$ small) and the clamped flange thick and rigid ($k_m$ large, typically $k_m \approx 3\text{–}5\,k_b$ so $C \approx 0.15\text{–}0.25$) shields the threaded bolt root from cyclic fatigue because fluctuating load $P \in [0, P_{\max}]$ creates an alternating bolt tension amplitude of only $C\,P_{\max}/2$.

## 3. First-Principles Derivation

### A. Thread-Helix Equilibrium Proof and the Self-Locking Efficiency Ceiling

Isolate a nut block carrying downward axial load $F$ sliding *up* an unwrapped square-thread incline of angle $\lambda$ driven by a horizontal tangential force $P_R = 2 T_{\text{thread}} / d_m$. Let $N$ be the normal force perpendicular to the thread flank and $f N$ be the friction force opposing upward motion down the incline. Static equilibrium parallel and perpendicular to the screw axis yields:

$$\sum F_{\text{vert}} = N\cos\lambda - f N\sin\lambda - F = 0 \implies N = \frac{F}{\cos\lambda - f\sin\lambda},$$

$$\sum F_{\text{horiz}} = P_R - N\sin\lambda - f N\cos\lambda = 0 \implies P_R = N(\sin\lambda + f\cos\lambda).$$

Eliminating $N$ and dividing numerator and denominator by $\cos\lambda$ (substituting $\tan\lambda = l / (\pi d_m)$) yields the raising thread torque directly:

$$P_R = F\,\frac{\sin\lambda + f\cos\lambda}{\cos\lambda - f\sin\lambda} = F\,\frac{\tan\lambda + f}{1 - f\tan\lambda} = F\,\frac{l + \pi f d_m}{\pi d_m - f l} \implies T_{R,\text{thread}} = \frac{F\,d_m}{2}\left(\frac{l + \pi f d_m}{\pi d_m - f l}\right).$$

For an **Acme** thread inclined radially by half-angle $\alpha$, projecting vertical equilibrium onto the tilted normal replaces $N\cos\lambda$ with $N\cos\alpha\cos\lambda$, scaling $f$ cleanly to $f\sec\alpha$. To **lower** the load against friction, reversing the friction arrow ($+f \to -f$) and tangential driving sense ($P_R \to -P_L$) gives:

$$P_L = F\,\frac{f - \tan\lambda}{1 + f\tan\lambda} = F\,\frac{\pi f d_m - l}{\pi d_m + f l}.$$

A screw is **self-locking**—meaning positive external lowering torque ($P_L > 0$) is required to initiate downward motion and the load cannot back-drive when unpowered—if and only if:

$$f > \tan\lambda \quad \Longleftrightarrow \quad \pi f d_m > l \qquad (\text{or } f\sec\alpha > \tan\lambda \text{ for Acme}).$$

Now compute the ideal-to-actual **thread mechanical efficiency** $e_{\text{thread}} = \frac{T_{0}}{T_{R,\text{thread}}}$, where frictionless torque ($f = 0$) is $T_0 = \frac{F l}{2\pi} = \frac{F d_m}{2}\tan\lambda$:

$$e_{\text{thread}} = \frac{F\,l}{2\pi\,T_{R,\text{thread}}} = \frac{\tan\lambda\,(1 - f\tan\lambda)}{\tan\lambda + f}.$$

Imposing the self-locking inequality $f > \tan\lambda$ immediately bounds the denominator strictly above $2\tan\lambda$ while keeping the numerator strictly below $\tan\lambda$:

$$e_{\text{thread}} < \frac{\tan\lambda\,(1 - \tan^2\lambda)}{2\tan\lambda} = \frac{1 - \tan^2\lambda}{2} < \frac{1}{2} = 50\%.$$

This proves a fundamental machine-element theorem: **no self-locking sliding power screw can ever exceed $50\%$ efficiency** (and collar friction lowers overall efficiency $e = \frac{F l}{2\pi T_R}$ even further, typically to $15\text{–}30\%$). High-efficiency actuators ($85\text{–}95\%$) therefore replace sliding threads with recirculating ball screws ($f_{\text{eff}} \approx 0.005$), which require an external holding brake because they freely back-drive.

### B. Bolted-Joint Stiffness-Fraction Derivation ($C = k_b / (k_b + k_m)$)

Before external load $P$ is applied, preloading stretches the bolt by $\delta_{b,i} = F_i / k_b$ and compresses the clamped plates by $\delta_{m,i} = F_i / k_m$. Applying an external tensile force $P$ across the member planes induces an incremental joint extension $\Delta\delta$ shared identically by both bolt and compressed plates (geometric **compatibility** prior to separation):

$$\Delta\delta = \frac{\Delta F_b}{k_b} = \frac{\Delta F_m}{k_m},$$

where $\Delta F_b > 0$ is the tension added to the bolt and $\Delta F_m > 0$ is the compression relieved from the clamped plates. Static **equilibrium** across the joint cut requires the sum of the bolt's tension gain and the member's compression loss to balance $P$:

$$\Delta F_b + \Delta F_m = P.$$

Substituting $\Delta F_m = (k_m / k_b)\Delta F_b$ from compatibility into equilibrium solves directly for both load increments:

$$\Delta F_b\left(1 + \frac{k_m}{k_b}\right) = P \implies \Delta F_b = \frac{k_b}{k_b + k_m}\,P = C\,P, \qquad \Delta F_m = \frac{k_m}{k_b + k_m}\,P = (1 - C)\,P.$$

Adding these increments to the initial preload state yields $F_b = F_i + C\,P$ and $F_{m,\text{comp}} = F_i - (1 - C)\,P$. Two explicit static failure margins follow directly:

1. **Bolt proof-load overload margin** (with tensile stress area $A_t$ and proof strength $S_p$):
   $$F_i + n_p\,C\,P = S_p\,A_t \implies n_p = \frac{S_p\,A_t - F_i}{C\,P}.$$
2. **Joint separation safety factor:** Interface clamping vanishes ($F_{m,\text{comp}} = 0$) at separation load $P_0 = F_i / (1 - C)$, giving:
   $$n_0 = \frac{F_i}{(1 - C)\,P}.$$

For $P > P_0$, the clamped plates lose contact ($k_m \to 0$, $C$ jumps discontinuously to $1$), forcing the bolt to carry $100\%$ of $P$ and causing rapid fatigue failure. In practice, bolt stiffness combines unthreaded shank ($l_d, A_d$) and threaded grip ($l_t, A_t$) springs in series, $k_b = \left(\frac{l_d}{A_d E_b} + \frac{l_t}{A_t E_b}\right)^{-1}$, while member stiffness $k_m$ is evaluated by integrating symmetric $30^\circ$ Rotscher pressure-cone frusta through the grip thickness $L$: $k_{\text{frustum}} = \frac{\pi E_m d \tan 30^\circ}{\ln\!\left[\frac{(2 t \tan 30^\circ + D - d)(D + d)}{(2 t \tan 30^\circ + D + d)(D - d)}\right]}$.

## 4. Quantitative Scaling & Regime Comparison

| Fastener / Screw Regime | Governing Dimensionless Criterion | Key Formula / Behavior | Practical Design Implication |
| --- | --- | --- | --- |
| Self-locking power screw | $f > \tan\lambda$ ($f\sec\alpha > \tan\lambda$ Acme) | $T_L > 0$; $e_{\text{thread}} < 50\%$ strictly | Holds load passively; high heat generation |
| Back-driving / ball screw | $f \ll \tan\lambda$ ($f_{\text{eff}} \approx 0.005$) | $T_L < 0$; $e \approx 85\text{–}95\%$ | Needs external brake to hold static loads |
| Stiff-flange preloaded joint | $k_m \gg k_b \implies C \approx 0.15\text{–}0.25$ | $\Delta F_b = C P$; $n_0 = \frac{F_i}{(1-C)P}$ | Minimizes bolt alternating stress $\sigma_a = \frac{CP}{2A_t}$ |
| Soft-gasket joint | $k_m \ll k_b \implies C \to 0.8\text{–}0.95$ | Bolt absorbs almost entire cyclic load $P$ | Poor fatigue shielding unless gasket is metal-to-metal |
| Post-separation overload | $P > P_0 = F_i / (1 - C)$ | $C$ jumps to $1.0$; $F_b = P$ directly | Flange leaks and bolt fatigue life collapses |

## 5. Worked Example: Power Screw Efficiency and Joint Load Partitioning

Consider a square-thread jack lifting $F = 10.0\text{ kN}$ ($d_m = 25.0\text{ mm}$, $l = 5.0\text{ mm}$, $f = 0.15$, collar $d_c = 36.0\text{ mm}$, $f_c = 0.12$):

1. **Thread and collar raising torque:**
   $$T_{R,\text{thread}} = 10{,}000(12.5)\left(\frac{5.0 + \pi(0.15)(25)}{\pi(25) - 0.15(5.0)}\right) = 26{,}965\text{ N}\cdot\text{mm} = 26.97\text{ N}\cdot\text{m},$$
   $$T_c = 10{,}000(0.12)(18.0) = 21.60\text{ N}\cdot\text{m}, \qquad T_R = 26.97 + 21.60 = 48.57\text{ N}\cdot\text{m}.$$
   Because $\tan\lambda = 5.0 / (25\pi) = 0.0637 < f = 0.15$, the screw is self-locking; thread efficiency is $e_{\text{thread}} = \frac{10{,}000(0.005)}{2\pi(26.97)} = 29.51\%$ ($< 50\%$) and overall efficiency including collar friction is $e = \frac{50}{2\pi(48.57)} = 16.39\%$.
2. **Preloaded flange ($k_b = 400\text{ kN/mm}, k_m = 1200\text{ kN/mm}, F_i = 40.0\text{ kN}, P = 20.0\text{ kN}$):**
   $C = 400 / (400 + 1200) = 0.250$, $F_b = 40.0 + 0.250(20.0) = 45.0\text{ kN}$, residual clamping $F_{m,\text{comp}} = 40.0 - 0.750(20.0) = 25.0\text{ kN}$, and separation factor $n_0 = \frac{40.0}{0.750 \times 20.0} = 2.667$.

## 6. Model Breakdown & Field/Tribology Confounders

1. **Torque–preload scatter ($T = K F_i d$):** Thread and under-head friction vary wildly with lubrication, zinc plating, and galling ($K \approx 0.12\text{–}0.28$), creating $\pm 25\text{–}35\%$ preload uncertainty under torque-only tightening; direct turn-of-nut or ultrasonic stretch monitoring reduces scatter substantially.
2. **Embedment relaxation and thermal mismatch:** Asperity flattening under bearing faces, soft-gasket creep, and differential thermal expansion (e.g., steel bolts clamping aluminum housings at elevated temperature) erode preload $F_i$ over service life, slashing separation margin $n_0$.
3. **Eccentric loading and flange prying:** When external tension $P$ acts offset from the bolt centerline, flexible flange toes lever against the outer edge, adding bending stress and amplifying actual bolt tension well above $F_i + C P$.
4. **Transverse vibration self-loosening (Junker effect):** Even a statically self-locking fastener ($f > \tan\lambda$) backs off rapidly when cyclic transverse slip overcomes under-head friction, momentarily dropping tangential thread resistance to zero.

All thread geometries, stiffness ratios, and bolt preloads are synthetic educational calculations, not certified flange, pressure-vessel, or lifting-jack designs.
