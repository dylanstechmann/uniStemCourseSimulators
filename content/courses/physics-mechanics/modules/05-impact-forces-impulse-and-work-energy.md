# Impact forces: impulse, work–energy and why stopping more slowly protects tissue

Whether a fall, a collision or a dropped instrument causes damage depends less on the speed than on how quickly that speed is removed. Two ideas from mechanics make this quantitative: **impulse**, which links force to the time interval over which momentum changes, and the **work–energy theorem**, which links force to the stopping distance over which kinetic energy is absorbed. This lesson applies both to an idealized vertical fall, compares hard and padded stops, derives the relationship between time-averaged, distance-averaged, and peak forces, and uses limiting cases and units to check the answers. It is a physics exercise with synthetic numbers, not an injury model.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate impact speed and momentum from a drop height using energy conservation.
2. Compute the average stopping force from impulse (momentum change over time) and from work–energy (kinetic energy over stopping distance).
3. Check predictions against units and limiting cases, and evaluate what an average force does and does not tell you about peak loads.

## Speed at impact

Consider a rigid point mass $m$ dropped from rest ($v_0 = 0$) through vertical height $h$ under constant gravitational acceleration $g$, with air resistance neglected. Equating the gravitational potential energy released to the translational kinetic energy gained just before contact gives

$$
\begin{aligned}
\Delta K &= -\Delta U_g \implies \frac{1}{2} m v^2 = m g h, \\
v &= \sqrt{2 g h}.
\end{aligned}
$$

The impact speed does not depend on mass $m$, which provides an immediate algebraic check: if a derived expression for free-fall speed contains $m$, an error has occurred. For a synthetic drop height $h = 0.50\,\mathrm{m}$ with $g = 9.81\,\mathrm{m/s^2}$,

$$
v = \sqrt{2\,(9.81\,\mathrm{m/s^2})(0.50\,\mathrm{m})} = \sqrt{9.81}\,\mathrm{m/s} \approx 3.13\,\mathrm{m/s}.
$$

For a synthetic $m = 70\,\mathrm{kg}$ body, the magnitude of linear momentum and translational kinetic energy at impact are

$$
\begin{aligned}
p &= m v = (70\,\mathrm{kg})\sqrt{9.81}\,\mathrm{m/s} \approx 219.2\,\mathrm{kg\cdot m/s}, \\
K &= \frac{1}{2} m v^2 = m g h = (70\,\mathrm{kg})(9.81\,\mathrm{m/s^2})(0.50\,\mathrm{m}) = 343.4\,\mathrm{J}.
\end{aligned}
$$

Note that retaining full precision in $v = \sqrt{9.81}\,\mathrm{m/s} \approx 3.1321\,\mathrm{m/s}$ gives $p \approx 219.25\,\mathrm{kg\cdot m/s}$ and $K = 343.35\,\mathrm{J}$ (rounded to $343.4\,\mathrm{J}$); both ways of computing $K$ ($\frac{1}{2}mv^2$ and $mgh$) must agree identically.

## Impulse: force times time

Taking upward as positive, the body enters contact with velocity $v_i = -v$ and reaches rest ($v_f = 0$) over stopping duration $\Delta t$. By the impulse–momentum theorem, the time-averaged net upward force $\bar{F}_{\mathrm{net},t}$ satisfies

$$
\begin{aligned}
J_{\mathrm{net}} &= \int_{0}^{\Delta t} F_{\mathrm{net}}(t)\,dt = \bar{F}_{\mathrm{net},t}\,\Delta t = \Delta p = 0 - (-m v) = m v, \\
\bar{F}_{\mathrm{net},t} &= \frac{\Delta p}{\Delta t} = \frac{m v}{\Delta t} = \frac{m\sqrt{2gh}}{\Delta t}.
\end{aligned}
$$

Applying this time-averaged net-force relation to stop the $70\,\mathrm{kg}$ synthetic body from $v \approx 3.13\,\mathrm{m/s}$ ($p \approx 219.25\,\mathrm{kg\cdot m/s}$, body weight $W = mg = 686.7\,\mathrm{N} \approx 687\,\mathrm{N}$):

$$
\begin{aligned}
\text{Hard surface } (\Delta t = 10\,\mathrm{ms} = 0.010\,\mathrm{s}): &\quad \bar{F}_{\mathrm{net},t} = \frac{219.25\,\mathrm{kg\cdot m/s}}{0.010\,\mathrm{s}} = 21{,}925\,\mathrm{N} \approx 31.9\,mg \;\; (\text{about } 32\text{ times body weight}), \\
\text{Compliant surface } (\Delta t = 50\,\mathrm{ms} = 0.050\,\mathrm{s}): &\quad \bar{F}_{\mathrm{net},t} = \frac{219.25\,\mathrm{kg\cdot m/s}}{0.050\,\mathrm{s}} = 4{,}385\,\mathrm{N} \approx 6.4\,mg \;\; (\text{about } 6.4\text{ times body weight}).
\end{aligned}
$$

The momentum change $\Delta p$ is identical in both stops; spreading the stop over five times the duration reduces the average net force fivefold. Strictly, the net upward force during contact is $F_{\mathrm{net}}(t) = F_{\mathrm{floor}}(t) - mg$, so the average upward contact force exerted by the floor is

$$
\bar{F}_{\mathrm{floor},t} = \bar{F}_{\mathrm{net},t} + mg = \frac{mv}{\Delta t} + mg.
$$

Adding $mg \approx 687\,\mathrm{N}$ is a small fractional correction during a $10\,\mathrm{ms}$ stop ($\approx 3\%$), becomes appreciable at $50\,\mathrm{ms}$ ($\approx 16\%$), and dominates during a slow controlled squat. The later system-boundaries lesson develops the separate net and contact force balances explicitly.

## Work–energy: force times distance

Alternatively, track the downward stopping displacement $d > 0$ over which the surface deforms while bringing the body to rest. By the work–energy theorem, the displacement-averaged net opposing force $\bar{F}_{\mathrm{net},d}$ does negative net work equal to the kinetic energy removed:

$$
\begin{aligned}
W_{\mathrm{net}} &= -\int_{0}^{d} F_{\mathrm{net}}(y)\,dy = -\bar{F}_{\mathrm{net},d}\,d = \Delta K = 0 - \frac{1}{2} m v^2, \\
\bar{F}_{\mathrm{net},d} &= \frac{\tfrac{1}{2} m v^2}{d} = \frac{m g h}{d}.
\end{aligned}
$$

Notice that if we track the floor contact force $F_{\mathrm{floor}}$ directly instead of $F_{\mathrm{net}}$, gravity continues doing positive work $+mgd$ through the compression distance $d$, so $\bar{F}_{\mathrm{floor},d}\,d = mg(h + d)$, i.e., $\bar{F}_{\mathrm{floor},d} = mg(h/d + 1) = \bar{F}_{\mathrm{net},d} + mg$. For the synthetic $K = 343.35\,\mathrm{J}$ (rounded to $343.4\,\mathrm{J}$) kinetic-energy stop:

$$
\begin{aligned}
\text{Thin pad } (d = 2\,\mathrm{cm} = 0.020\,\mathrm{m}): &\quad \bar{F}_{\mathrm{net},d} = \frac{343.35\,\mathrm{J}}{0.020\,\mathrm{m}} = 17{,}168\,\mathrm{N}, \\
\text{Thick pad } (d = 5\,\mathrm{cm} = 0.050\,\mathrm{m}): &\quad \bar{F}_{\mathrm{net},d} = \frac{343.35\,\mathrm{J}}{0.050\,\mathrm{m}} = 6{,}867\,\mathrm{N}.
\end{aligned}
$$

Both views express the same physical mechanism: for uniform deceleration from $v$ to $0$, $d = \tfrac{1}{2} v \Delta t$, so $\bar{F}_{\mathrm{net},d} = \frac{\tfrac{1}{2}mv^2}{\tfrac{1}{2}v\Delta t} = \frac{mv}{\Delta t} = \bar{F}_{\mathrm{net},t}$. Stopping over a longer time necessarily requires stopping over a longer distance, and vice versa.

## Average versus peak

The values above are **averages**, and time averages need not equal peak forces or even distance averages when deceleration is nonuniform. Consider two canonical ideal force profiles that deliver the same stopping momentum or absorb the same energy:

$$
\begin{aligned}
\text{Linear spring } \bigl(F(y) = k y,\; y \in [0, d]\bigr): &\quad W = \frac{1}{2} k d^2 = \frac{1}{2} F_{\max}\,d \implies \frac{F_{\max}}{\bar{F}_d} = 2, \\
\text{Half-sine pulse } \bigl(F(t) = F_{\max}\sin(\pi t / \Delta t)\bigr): &\quad J = \int_{0}^{\Delta t} F_{\max}\sin\!\left(\frac{\pi t}{\Delta t}\right) dt = \frac{2}{\pi} F_{\max}\,\Delta t \implies \frac{F_{\max}}{\bar{F}_t} = \frac{\pi}{2} \approx 1.57.
\end{aligned}
$$

For a spring-like surface the peak force is twice the distance-averaged force, and for a pad that "bottoms out" (exhausts its crushable thickness $d$ while velocity is still nonzero), the force can spike sharply well above $2\bar{F}_d$. Tissue damage often depends on the peak force $F_{\max}$, on the local contact stress $\sigma = F / A$ (force per contact area $A$), and on the loading rate $dF/dt$ or strain rate $\dot{\varepsilon}$, none of which an average captures. Spreading the same force over a larger contact area $A$ lowers the average stress $\sigma = F/A$ even when the force is unchanged.

## Checking with units and limits

- **Units:** from impulse, $[\Delta p / \Delta t] = (\mathrm{kg\cdot m/s}) / \mathrm{s} = \mathrm{kg\cdot m/s^2} = \mathrm{N}$; from work–energy, $[\Delta K / d] = \mathrm{J/m} = (\mathrm{N\cdot m})/\mathrm{m} = \mathrm{N}$.
- **Rigid-stop limit ($\Delta t \to 0$ or $d \to 0$):** $\bar{F}_{\mathrm{net}} \to \infty$, consistent with the physical impossibility of an instantaneous, perfectly rigid stop.
- **Zero-height limit ($h \to 0$):** $v = \sqrt{2gh} \to 0$, so the dynamic impact term vanishes and only the static weight support $F_{\mathrm{floor}} = mg$ remains.
- **Height scaling:** doubling the drop height ($h \to 2h$) multiplies $v = \sqrt{2gh}$ by $\sqrt{2}$ and therefore scales the impact force differently depending on what the surface fixes:

$$
\frac{\bar{F}_{\mathrm{net},t}(2h)}{\bar{F}_{\mathrm{net},t}(h)}\Big|_{\Delta t\,\text{fixed}} = \sqrt{2}, \qquad \frac{\bar{F}_{\mathrm{net},d}(2h)}{\bar{F}_{\mathrm{net},d}(h)}\Big|_{d\,\text{fixed}} = 2.
$$

Knowing whether a surface controls stopping duration $\Delta t$ (such as a linear spring of fixed period $T/4$) or stopping stroke $d$ (such as a crushable foam) is part of the mechanical model.

## Common mistakes

- Using $v = gh$ or forgetting the square root in $v = \sqrt{2gh}$ (which also fails dimensional analysis: $[gh] = \mathrm{m^2/s^2} \neq \mathrm{m/s}$).
- Mixing milliseconds ($\mathrm{ms}$) and seconds ($\mathrm{s}$), which shifts force estimates by a factor of $1{,}000$.
- Treating average force $\bar{F}$ as peak force $F_{\max}$.
- Including mass $m$ in the ideal free-fall impact-speed formula $v = \sqrt{2gh}$.

## Worked example

**Problem.** The same synthetic $m = 70\,\mathrm{kg}$ body falls from $h = 1.0\,\mathrm{m}$ instead of $0.50\,\mathrm{m}$ onto the compliant surface with a $\Delta t = 50\,\mathrm{ms} = 0.050\,\mathrm{s}$ stop. What are the new impact speed and time-averaged net stopping force?

**Step 1 (impact speed).** Using $v = \sqrt{2gh}$ with $g = 9.81\,\mathrm{m/s^2}$,

$$
v = \sqrt{2\,(9.81\,\mathrm{m/s^2})(1.0\,\mathrm{m})} = \sqrt{19.62}\,\mathrm{m/s} \approx 4.43\,\mathrm{m/s}.
$$

**Step 2 (impact momentum and average net force).** Multiplying by $m = 70\,\mathrm{kg}$ and dividing by $\Delta t = 0.050\,\mathrm{s}$,

$$
\begin{aligned}
p &= m v = (70\,\mathrm{kg})\sqrt{19.62}\,\mathrm{m/s} \approx 310.1\,\mathrm{kg\cdot m/s}, \\
\bar{F}_{\mathrm{net},t} &= \frac{\Delta p}{\Delta t} = \frac{310.06\,\mathrm{kg\cdot m/s}}{0.050\,\mathrm{s}} \approx 6{,}201\,\mathrm{N}.
\end{aligned}
$$

**Step 3 (scaling check).** Comparing with the $0.50\,\mathrm{m}$ drop ($\bar{F}_{\mathrm{net},t} = 4{,}385\,\mathrm{N}$),

$$
\frac{6{,}201\,\mathrm{N}}{4{,}385\,\mathrm{N}} \approx 1.414 = \sqrt{2}.
$$

Doubling height raised the average stopping force by $\sqrt{2} \approx 1.41$ at fixed stopping time $\Delta t$. If the padding instead set a fixed stopping distance $d$, the kinetic energy $mgh$ — and therefore $\bar{F}_{\mathrm{net},d} = mgh/d$ — would double. Knowing which constraint the surface enforces is part of the model.

## Limits of this lesson

All numbers are synthetic, the body is treated as a rigid point mass, and air resistance, limb compliance, and rotation are ignored. The lesson does not estimate injury risk for any person or situation.
