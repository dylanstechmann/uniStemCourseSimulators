# Variable-mass momentum and continuous mass transfer

The familiar relation between force and momentum still applies when material enters or leaves a body, but the system boundary must be drawn carefully. A cart that captures pellets gains mass and momentum; a rocket that ejects gas loses mass and gains momentum. In each case, the exchanged material carries momentum across the boundary at its velocity in a stated inertial frame. Ignoring that momentum flux produces the wrong acceleration, even when the arithmetic is flawless. This lesson derives a one-dimensional balance from a fixed-mass control system over an infinitesimal interval $dt$, applies it to an ideal rocket and to a cart that captures material, and makes the assumptions visible. All numbers are synthetic.

## Choose the system and the velocity frame

Let the changing-mass body have instantaneous mass $m(t)$ and velocity $v(t)$ along a chosen positive axis in an inertial reference frame. During an infinitesimal interval $dt > 0$, let positive mass $dm_{\mathrm{in}} = \dot{m}_{\mathrm{in}}\,dt \ge 0$ enter the body at inertial-frame velocity $w_{\mathrm{in}}$ and positive mass $dm_{\mathrm{out}} = \dot{m}_{\mathrm{out}}\,dt \ge 0$ leave the body at inertial-frame velocity $w_{\mathrm{out}}$, so the body's mass changes by $dm = (\dot{m}_{\mathrm{in}} - \dot{m}_{\mathrm{out}})\,dt$.

Apply Newton's second law to the **closed, fixed-mass collection** consisting of the body plus $dm_{\mathrm{in}}$ at time $t$ (which becomes the updated body of mass $m + dm$ plus the ejected element $dm_{\mathrm{out}}$ at time $t + dt$):

$$
\begin{aligned}
P_{\mathrm{closed}}(t) &= m v + dm_{\mathrm{in}}\,w_{\mathrm{in}}, \\
P_{\mathrm{closed}}(t + dt) &= (m + dm)(v + dv) + dm_{\mathrm{out}}\,w_{\mathrm{out}}, \\
F_{\mathrm{ext}}\,dt &= P_{\mathrm{closed}}(t + dt) - P_{\mathrm{closed}}(t) \\
&= m\,dv + v\,dm + dm_{\mathrm{out}}\,w_{\mathrm{out}} - dm_{\mathrm{in}}\,w_{\mathrm{in}} + O(dt^2).
\end{aligned}
$$

Dividing by $dt$ and letting $dt \to 0$ yields the one-dimensional **variable-mass momentum balance** in conservative (flux) form:

$$
\frac{d(mv)}{dt} = F_{\mathrm{ext}} + \dot{m}_{\mathrm{in}}\,w_{\mathrm{in}} - \dot{m}_{\mathrm{out}}\,w_{\mathrm{out}}.
$$

Expanding $\frac{d(mv)}{dt} = m\frac{dv}{dt} + v\dot{m}$ with $\dot{m} = \dot{m}_{\mathrm{in}} - \dot{m}_{\mathrm{out}}$ produces the manifestly Galilean-invariant acceleration equation:

$$
m\frac{dv}{dt} = F_{\mathrm{ext}} + \dot{m}_{\mathrm{in}}(w_{\mathrm{in}} - v) - \dot{m}_{\mathrm{out}}(w_{\mathrm{out}} - v).
$$

Notice why the relative velocities $(w_{\mathrm{in}} - v)$ and $(w_{\mathrm{out}} - v)$ must appear: under a constant-velocity inertial frame shift $v \to v - V$ and $w \to w - V$, every difference $(w - v)$ and $dv/dt$ stays invariant, whereas a naive formula $F_{\mathrm{ext}} = d(mv)/dt$ without flux terms would fail Galilean invariance whenever $\dot{m} \neq 0$. A mass flow rate alone is never enough; its velocity at the boundary and the chosen inertial frame are essential parts of the model. If both inflow and outflow occur simultaneously, retain both flux terms separately even when $\dot{m}_{\mathrm{in}} = \dot{m}_{\mathrm{out}}$ so that $\dot{m} = 0$.

## Derive the ideal rocket equation

For a rocket ejecting exhaust gas with zero inflow, set $\dot{m}_{\mathrm{in}} = 0$ and $\dot{m}_{\mathrm{out}} = q > 0$, so $\dot{m} = -q < 0$. Let the exhaust speed relative to the rocket be a positive constant $u > 0$ directed opposite to the positive axis, giving inertial-frame exhaust velocity $w_{\mathrm{out}} = v - u$. Substituting $w_{\mathrm{out}} - v = -u$ into the acceleration balance yields

$$
\begin{aligned}
m\frac{dv}{dt} &= F_{\mathrm{ext}} - q\bigl[(v - u) - v\bigr] = F_{\mathrm{ext}} + u q, \\
m\frac{dv}{dt} &= F_{\mathrm{ext}} - u\,\dot{m} \qquad (\dot{m} = -q < 0).
\end{aligned}
$$

The product $F_{\mathrm{thrust}} = u q = -u\dot{m} > 0$ is the ideal momentum-flux thrust in the positive direction.

When external forces are negligible ($F_{\mathrm{ext}} = 0$) and relative exhaust speed $u$ is constant, separate variables $dv = -u\,(dm/m)$ and integrate from initial mass $m_0$ and velocity $v_0$ to final mass $m_f < m_0$ and velocity $v_f$:

$$
\begin{aligned}
\int_{v_0}^{v_f} dv &= -u \int_{m_0}^{m_f} \frac{dm}{m} = -u\ln\!\left(\frac{m_f}{m_0}\right), \\
\Delta v &= v_f - v_0 = u\ln\!\left(\frac{m_0}{m_f}\right).
\end{aligned}
$$

This is the **Tsiolkovsky ideal rocket equation**. It gives a velocity increment $\Delta v$, not the exhaust speed $u$, and it depends logarithmically on the mass ratio $m_0 / m_f$ rather than linearly on propellant mass $m_0 - m_f$. Limiting checks confirm its structure:
- If no propellant is burned ($m_f = m_0$), $\Delta v = u\ln 1 = 0$.
- If $m_0 / m_f = e \approx 2.718$, then $\Delta v = u$.
- Doubling $u$ at fixed $m_0/m_f$ doubles $\Delta v$, whereas achieving $\Delta v \gg u$ demands an exponentially growing mass ratio $m_0 / m_f = e^{\Delta v / u}$.

**Worked rocket example.** A synthetic rocket has initial mass $m_0 = 600\,\mathrm{kg}$, final mass $m_f = 450\,\mathrm{kg}$, and constant exhaust speed relative to the rocket $u = 800\,\mathrm{m/s}$. Neglecting gravity, atmospheric drag, and other external forces ($F_{\mathrm{ext}} = 0$):

$$
\Delta v = (800\,\mathrm{m/s})\ln\!\left(\frac{600\,\mathrm{kg}}{450\,\mathrm{kg}}\right) = (800\,\mathrm{m/s})\ln\!\left(\frac{4}{3}\right) \approx (800\,\mathrm{m/s})(0.287682) \approx 230.1\,\mathrm{m/s}.
$$

Because $m_0 > m_f > 0$, the predicted increment $\Delta v > 0$ is positive. If the rocket starts from rest ($v_0 = 0$), this idealized increment equals its final speed in the chosen inertial frame; any nonzero initial velocity $v_0$ must be added with its sign ($v_f = v_0 + \Delta v$). Notice also that if a constant opposing external force $F_{\mathrm{ext}} = -mg$ acted over burn time $t_b$, the net velocity increment would be reduced by the gravity loss $-g t_b$.

## Compare with incoming material

For a body that continuously captures material moving at inertial velocity $w_{\mathrm{in}}$ with zero outflow ($\dot{m}_{\mathrm{out}} = 0$, $\dot{m} = \dot{m}_{\mathrm{in}} > 0$), the acceleration equation reduces to

$$
m\frac{dv}{dt} = F_{\mathrm{ext}} + \dot{m}_{\mathrm{in}}(w_{\mathrm{in}} - v).
$$

When stationary material ($w_{\mathrm{in}} = 0$) is captured by a forward-moving body ($v > 0$), the relative velocity $(w_{\mathrm{in}} - v) = -v$ is negative, producing a retarding momentum-flux drag $-\dot{m}_{\mathrm{in}} v$ that slows the body unless an external forward force $F_{\mathrm{ext}} = +\dot{m}_{\mathrm{in}} v$ maintains constant speed (requiring mechanical power $P_{\mathrm{ext}} = F_{\mathrm{ext}} v = \dot{m}_{\mathrm{in}} v^2$, half of which enters the kinetic energy rate $\frac{1}{2}\dot{m}_{\mathrm{in}} v^2$ while the other half is dissipated in inelastic capture).

**Worked capture example.** A synthetic $m_0 = 20\,\mathrm{kg}$ cart moves at $v_0 = 10\,\mathrm{m/s}$ on a low-friction horizontal track and captures $\Delta m = 5\,\mathrm{kg}$ of pellets initially at rest ($w_{\mathrm{in}} = 0$), retaining them with negligible horizontal external impulse ($F_{\mathrm{ext}} = 0$). Conserving horizontal momentum of the combined cart-plus-pellets system across the brief capture gives

$$
\begin{aligned}
P_i &= m_0 v_0 + (\Delta m)(0) = (20\,\mathrm{kg})(10\,\mathrm{m/s}) = 200\,\mathrm{kg\cdot m/s}, \\
v_f &= \frac{(20\,\mathrm{kg})(10\,\mathrm{m/s}) + (5\,\mathrm{kg})(0)}{20\,\mathrm{kg} + 5\,\mathrm{kg}} = \frac{200\,\mathrm{kg\cdot m/s}}{25\,\mathrm{kg}} = 8.0\,\mathrm{m/s}.
\end{aligned}
$$

Evaluating mechanical kinetic energy before and after capture confirms inelastic dissipation: $K_i = \frac{1}{2}(20)(10)^2 = 1{,}000\,\mathrm{J}$, whereas $K_f = \frac{1}{2}(25)(8.0)^2 = 800\,\mathrm{J}$, a $200\,\mathrm{J}$ decrease. The body and captured pellets form the final system, illustrating the opposite mass-flow direction from a rocket and demonstrating why gaining mass alone never implies acceleration: the incoming material's momentum determines the sign of $\dot{m}_{\mathrm{in}}(w_{\mathrm{in}} - v)$.

## Common mistakes

- Applying $F_{\mathrm{ext}} = m\,dv/dt$ or $F_{\mathrm{ext}} = d(mv)/dt$ to a changing-mass body while omitting boundary momentum flux.
- Using exhaust speed $u$ relative to the rocket as if it were the inertial-frame velocity $w_{\mathrm{out}} = v - u$.
- Stating an outflow rate $q = \dot{m}_{\mathrm{out}} > 0$ but confusing it with the negative mass derivative $\dot{m} = -q$.
- Collapsing simultaneous inflow and outflow into a single net rate $\dot{m}$ when $w_{\mathrm{in}} \neq w_{\mathrm{out}}$.
- Applying $\Delta v = u\ln(m_0/m_f)$ when gravity, drag, changing exhaust speed, or multidimensional flow is non-negligible.
- Interpreting $u\ln(m_0/m_f)$ as a guaranteed real-world final speed.

## Practice bounds and source comparison

The model is one-dimensional, nonrelativistic, and based on a stated inertial frame with uniform stream velocities. It does not cover nozzle thermodynamics, staging, pressure forces at an outlet, structural limits, vehicle control or real propulsion design. The incoming-mass example assumes a brief capture, negligible horizontal external impulse and retained pellets. These are paper calculations, not engineering advice.

MIT OpenCourseWare's undergraduate [8.01SC Classical Mechanics (Fall 2016) syllabus](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/syllabus/) includes continuous mass transfer in Week 6. The [Week 6 course materials](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-6-continuous-mass-transfer/) sequence relative velocity and recoil with rocket problems, and include rocket-sled and snowplow examples. This original lesson uses different values and examples; no MIT wording, assessment, figure or data is reproduced.
