# Newton–Euler Particle Kinetics in Inertial, Path ($n$-$t$), and Polar ($r$-$\theta$) Frames

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Free-Body Diagrams, Kinetic Diagrams, and Equations of Motion

Newton's second law for a particle of constant mass $m$ observed from an inertial frame states that the vector sum of all real physical forces equals the mass–acceleration product:

$$\sum \mathbf{F} = m\,\mathbf{a}.$$

Separating the **free-body diagram (FBD)**—which isolates the particle and depicts only physical contact, gravitational, spring, and drag forces—from the **kinetic diagram (KD)**—which depicts the resultant inertial vector $m\mathbf{a}$—prevents the common error of double-counting centripetal acceleration $m v^2/\rho$ as an extra outward "centrifugal force" in an inertial frame.

## 2. Path ($n$-$t$) Kinetics and Banked-Curve Mechanics

Projecting $\sum \mathbf{F} = m\mathbf{a}$ onto the intrinsic path frame $(\hat{e}_t, \hat{e}_n, \hat{e}_b)$ yields three scalar equations:

$$\sum F_t = m\dot{v}, \qquad \sum F_n = m\frac{v^2}{\rho}, \qquad \sum F_b = 0.$$

The binormal axis $\hat{e}_b = \hat{e}_t \times \hat{e}_n$ is perpendicular to the osculating plane of motion. Consider a vehicle or test sled of mass $m$ rounding a circular turn of radius $\rho$ banked at angle $\theta$ above horizontal. Resolving normal force $N$ and static lateral friction $f$ along horizontal inward ($\hat{e}_n$) and vertical ($\hat{k}$) axes:
- At the **ideal frictionless design speed** ($f = 0$), $N\cos\theta = mg$ and $N\sin\theta = mv^2/\rho$, giving $v_{\text{ideal}} = \sqrt{\rho g \tan\theta}$ independent of mass.
- For vertical circular motion of radius $R$, at the lowest point ($\hat{e}_n$ upward) $N_{\text{bot}} - mg = mv_{\text{bot}}^2/R$, whereas at the highest point ($\hat{e}_n$ downward) $N_{\text{top}} + mg = mv_{\text{top}}^2/R$, requiring $v_{\text{top}} \ge \sqrt{gR}$ to maintain track contact ($N_{\text{top}} \ge 0$).

## 3. Polar ($r$-$\theta$) Kinetics in Rotating Slotted Guides

When a collar slides along a rotating slotted arm, projecting $\sum \mathbf{F} = m\mathbf{a}$ onto $(\hat{u}_r, \hat{u}_\theta)$ yields:

$$\sum F_r = m\left(\ddot{r} - r\dot{\theta}^2\right), \qquad \sum F_\theta = m\left(r\ddot{\theta} + 2\dot{r}\dot{\theta}\right).$$

Even if the arm rotates at constant angular speed ($\ddot{\theta} = 0$) in a horizontal plane, the smooth slot wall must push transversely on the collar with contact force $N_\theta = 2m\dot{r}\dot{\theta}$ whenever $\dot{r} \neq 0$, because Coriolis acceleration requires a real physical lateral force from the guide wall. Likewise, in a smooth curved slot $r = f(\theta)$, the slot normal $\mathbf{N}$ is perpendicular to the tangent vector $\mathbf{t}$ at slope angle $\psi$ ($\tan\psi = r / (dr/d\theta)$), coupling radial and transverse equations through $N\cos\psi$ and $N\sin\psi$.

## 4. Velocity-Dependent Drag and Terminal Speed

For a particle falling under gravity $mg$ and linear viscous drag $F_d = c v$ ($c > 0$), $m\frac{dv}{dt} = mg - c v$. Setting $dv/dt = 0$ identifies the terminal velocity $v_T = mg/c$, and integrating from $v(0) = 0$ gives the exponential approach $v(t) = v_T(1 - e^{-(c/m)t})$. Under quadratic aerodynamic drag $F_d = \frac{1}{2}\rho_{\text{air}} C_D A v^2$, $v_T = \sqrt{2mg / (\rho_{\text{air}} C_D A)}$.

## 5. Worked Example: Slotted Arm Contact Force and Vertical Loop Margin

A synthetic collar of mass $m = 1.20\text{ kg}$ moves outward along a horizontal smooth slotted bar turning at constant $\dot{\theta} = 5.00\text{ rad/s}$ ($\ddot{\theta} = 0$). At $r = 0.50\text{ m}$, $\dot{r} = 1.80\text{ m/s}$, and a radial spring pulls inward with $F_{\text{sp}} = 24.0\text{ N}$:
1. **Radial acceleration:** From $\sum F_r = -F_{\text{sp}} = m(\ddot{r} - r\dot{\theta}^2)$,
   $$\ddot{r} = r\dot{\theta}^2 - \frac{F_{\text{sp}}}{m} = 0.50(5.00)^2 - \frac{24.0}{1.20} = 12.50 - 20.00 = -7.50\text{ m/s}^2.$$
2. **Transverse slot contact force:**
   $$N_\theta = m(r\ddot{\theta} + 2\dot{r}\dot{\theta}) = 1.20\left[0 + 2(1.80)(5.00)\right] = 21.60\text{ N}.$$

In a separate vertical loop check of radius $R = 3.00\text{ m}$ ($g = 9.81\text{ m/s}^2$), minimum top speed to avoid separation is $v_{\min} = \sqrt{9.81 \times 3.00} = 5.425\text{ m/s}$.

## 6. Model Assumptions and Scope Boundaries

Equations above assume constant mass (excluding variable-mass rockets), point-mass modeling (negligible rotational inertia of the collar or vehicle wheels), and rigid frictionless guides unless Coulomb friction $\mu_k N$ is explicitly added. All figures and parameters are synthetic teaching models without vehicle safety or regulatory compliance claims.
