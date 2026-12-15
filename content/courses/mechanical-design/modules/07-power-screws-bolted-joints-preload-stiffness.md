# Power Screws, Threaded Fasteners, Joint Stiffness, and Preload Separation

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no torque-wrench calibration procedure, gasket qualification, or structural bolting code sign-off.

## 1. Power Screw Mechanics and Self-Locking

Power screws convert rotary torque into linear force along a helical thread of mean diameter $d_m$, pitch $p$, and lead $l = n_{\text{starts}} \, p$ (helix angle $\tan\lambda = l / (\pi d_m)$). Unwrapping one turn of a square thread into an inclined plane and resolving normal and Coulomb friction forces ($f$) plus thrust-collar friction ($f_c$ at mean collar diameter $d_c$) yields the raising torque $T_R$ and lowering torque $T_L$:

$$T_R = \frac{F\,d_m}{2}\left(\frac{l + \pi f d_m}{\pi d_m - f l}\right) + \frac{F\,f_c\,d_c}{2}, \qquad T_L = \frac{F\,d_m}{2}\left(\frac{\pi f d_m - l}{\pi d_m + f l}\right) + \frac{F\,f_c\,d_c}{2}.$$

For Acme threads with thread angle $2\alpha = 29^\circ$, normal pressure increases friction by $\sec\alpha$, replacing $f$ with $f\sec\alpha$ in the thread term. A screw is **self-locking** (cannot back-drive under axial load $F$ when torque is removed) whenever the thread term of $T_L$ remains positive, i.e., $\pi f d_m > l$, or equivalently $f > \tan\lambda$. Thread efficiency neglecting the collar is $e = \frac{F\,l}{2\pi\,T_{\text{thread}}} = \frac{\tan\lambda\,(1 - f\tan\lambda)}{\tan\lambda + f}$; note that self-locking screws ($f > \tan\lambda$) always have thread efficiency strictly below $50\%$.

## 2. Preloaded Bolted Joints: Stiffness Partitioning $C$

Tightening a structural bolt to initial preload $F_i$ puts the bolt shank into tension ($+F_i$) and compresses the clamped plates ($-F_i$). When an external separating force $P$ pulls across the joint, both bolt and compressed members act as parallel elastic springs of stiffnesses $k_b$ and $k_m$ until separation occurs. Defining the dimensionless **joint stiffness constant**:

$$C = \frac{k_b}{k_b + k_m},$$

the bolt absorbs only fraction $C\,P$ while the clamped members unload by $(1 - C)\,P$:

$$F_b = F_i + C\,P, \qquad F_m = (1 - C)\,P - F_i \;\;(\text{compression magnitude } F_{m,\text{comp}} = F_i - (1 - C)\,P).$$

Good joint design makes the bolt slender/compliant ($k_b$ small) and the clamped plates stiff ($k_m$ large, typically $k_m \approx 3\text{–}5\,k_b$, giving $C \approx 0.15\text{–}0.25$). Under fluctuating external tension $P(t) \in [0, P]$, the bolt's alternating load amplitude is only $\Delta F_b / 2 = C P / 2$, dramatically shielding the threaded root from fatigue!

## 3. Proof-Load Margin and Separation Safety Factor

Two distinct failure bounds govern static tensile bolted joints (with tensile stress area $A_t$ and bolt proof strength $S_p$):

1. **Bolt overload (proof) factor:** $n_p = \frac{S_p A_t - F_i}{C\,P}$ (comparing external load capacity beyond preload against $C P$).
2. **Joint separation factor:** Clamping vanishes when $F_{m,\text{comp}} = 0$, giving $P_0 = F_i / (1 - C)$ and separation factor:
   $$n_0 = \frac{F_i}{(1 - C)\,P}.$$

Notice that once a joint separates ($P > P_0$), $C$ jumps abruptly to $1.0$ and the bolt alone must carry the full $P$, accelerating fatigue failure.

## 4. Worked Example: Power Screw and Joint Load Partitioning

For a square-thread screw lifting $F = 10.0\text{ kN}$ ($d_m = 25.0\text{ mm}$, $l = 5.0\text{ mm}$, $f = 0.15$, collar $d_c = 36.0\text{ mm}$, $f_c = 0.12$):

1. **Thread and collar raising torque:**
   $$T_R = 10{,}000\times 12.5\left(\frac{5.0 + \pi(0.15)(25)}{\pi(25) - 0.15(5.0)}\right) + 10{,}000(0.12)(18.0) = 27{,}142 + 21{,}600\text{ N}\cdot\text{mm} = 48.74\text{ N}\cdot\text{m}.$$
   Because $\pi f d_m = 11.78 > l = 5.0$, the screw is self-locking.

2. **Bolted flange ($k_b = 400\text{ kN/mm}, k_m = 1200\text{ kN/mm}, F_i = 40.0\text{ kN}, P = 20.0\text{ kN}$):**
   $C = 400 / 1600 = 0.250$, bolt force $F_b = 40.0 + 0.250(20.0) = 45.0\text{ kN}$, and separation factor $n_0 = 40.0 / (0.750 \times 20.0) = 2.667$.

## 5. Model Assumptions and Scope Boundaries

Joint partitioning assumes uniform axial load application at the bolt-head/nut planes (no eccentric prying), linear frustum member stiffness without soft gasket creep, and Coulomb friction unaffected by vibration loosening. All examples are synthetic educational calculations, not certified flange or lifting-jack designs.
