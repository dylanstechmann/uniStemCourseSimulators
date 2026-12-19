# Coulomb Dry Friction, Tipping vs. Slipping, Self-Locking Wedges, and Capstan Belt Friction

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Dry Coulomb Friction and Impending Slip vs. Tipping

Between dry unlubricated contacting surfaces, tangential static friction $f$ opposes impending relative motion up to a limiting threshold proportional to the normal reaction $N$:

$$|f| \le f_{\max} = \mu_s N,$$

where $\mu_s$ is the dimensionless coefficient of static friction ($\phi_s = \arctan\mu_s$ is the static friction angle). A critical rule in statics is **never** to set $f = \mu_s N$ automatically: when a body sits stationary below impending motion, $f$ is an unknown solved strictly from equilibrium and checked against $\mu_s N$. Once sliding begins, kinetic friction opposes motion with magnitude $f_k = \mu_k N$ ($\mu_k < \mu_s$).

For a block of weight $W$ and base width $b$ pushed horizontally at height $h$ above a flat floor, two distinct failure modes compete:
- **Impending slip:** $P_{\text{slip}} = \mu_s W$, with normal resultant $N$ acting inside the base.
- **Impending tipping about the leading corner:** $P_{\text{tip}}\,h = W\,(b/2) \implies P_{\text{tip}} = \frac{W b}{2h}$, where $N$ concentrates at the pivot corner while friction $f = P_{\text{tip}}$ stays strictly below $\mu_s N$. Whichever threshold ($P_{\text{slip}}$ or $P_{\text{tip}}$) is smaller governs initial motion.

## 2. Wedges and Self-Locking Criteria

Wedges transform moderate horizontal driving forces into large vertical lifting forces using inclined mechanical advantage paired with Coulomb friction. Combining normal $N$ and impending friction $f = \mu_s N$ into a resultant contact force $\mathbf{R}$ tilted by friction angle $\phi_s = \arctan\mu_s$ from the surface normal simplifies equilibrium. For a massless wedge of angle $\theta$ lifting a block of weight $W$ against a smooth vertical guide wall (with friction $\mu_s$ on both wedge faces):

$$P_{\text{drive}} = W\left[\tan(\theta + \phi_s) + \mu_s\right].$$

When $P_{\text{drive}}$ is removed, friction reverses direction and $P_{\text{retract}} = W[\tan(\phi_s - \theta) + \mu_s]$. Since $\tan(\phi_s - \theta) + \tan\phi_s \ge 0$ whenever $\theta \le 2\phi_s$, a positive pull force is required to retract the wedge, so the wedge is **self-locking**.

## 3. Flat-Belt and Capstan Friction

When a flexible flat belt wraps around a stationary cylindrical drum or capstan over contact angle $\beta$ (measured strictly in **radians**), integrating differential tension equilibrium $dT/T = \mu_s\,d\theta$ across the arc yields the Euler–Eytelwein belt friction law:

$$T_2 = T_1\,e^{\mu_s \beta},$$

where $T_2 > T_1$ is the tight-side tension at impending slip. Notably, $T_2 / T_1$ depends exponentially on $\mu_s \beta$ and is completely independent of drum radius $R$.

## 4. Worked Example: Competing Slip-Tip Block and Capstan Drum

Consider a uniform $400\text{ N}$ block (width $0.60\text{ m}$, half-width $0.30\text{ m}$, $\mu_s = 0.40$) pushed horizontally at height $h = 0.90\text{ m}$:
1. **Slipping threshold:** $P_{\text{slip}} = 0.40(400) = 160.0\text{ N}$.
2. **Tipping threshold:** $P_{\text{tip}} = 400(0.30 / 0.90) = 133.3\text{ N}$. Since $133.3\text{ N} < 160.0\text{ N}$, tipping occurs first (with corner friction $133.3\text{ N} < 160.0\text{ N}$).
3. **Capstan wrap:** A flat rope wrapping $\beta = \pi\text{ rad}$ ($180^\circ$) around a bollard with $\mu_s = 0.30$ and slack tension $T_1 = 100\text{ N}$ sustains tight-side tension $T_2 = 100\,e^{0.30 \pi} = 256.6\text{ N}$ at impending slip.

## 5. Model Assumptions and Scope Boundaries

Dry Coulomb friction assumes uniform $\mu_s$, zero adhesion, rigid block corners, and negligible centrifugal belt inertia. Friction calculations here are educational rigid-body models and provide no brake-safety certification, hoist rating, or PE structural approval.
