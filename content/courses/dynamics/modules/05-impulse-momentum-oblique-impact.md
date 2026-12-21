# Linear and Angular Impulse–Momentum, Central Impact, and Oblique Collisions

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Impulse–Momentum Framework for Collisions and Open Systems

Whenever forces are specified as functions of time $\mathbf{F}(t)$ or act as large, brief impulsive contact loads during collisions—where internal mechanical energy is partially converted into heat, acoustic waves, and plastic deformation—integrating Newton's second law directly over time $[t_1, t_2]$ replaces unknown contact force profiles with total **linear impulse** $\mathbf{J} = \int_{t_1}^{t_2} \mathbf{F}\,dt$ and **angular impulse** $\int_{t_1}^{t_2} \mathbf{M}_O\,dt$. Unlike work–energy balances, momentum conservation holds strictly across inelastic impacts whenever external impulses vanish along the axis of interest.

## 2. First-Principles Derivation: Multi-Particle Impulse–Momentum, Oblique Impact Energy Loss, and Variable-Mass Flow

### 2.1 Linear and Angular Impulse–Momentum Integration

For a system of $N$ interacting particles with constant masses $m_i$, Newton's second law for particle $i$ reads $\mathbf{F}_i^{\text{ext}} + \sum_{j \neq i} \mathbf{f}_{ij} = m_i \dot{\mathbf{v}}_i$, where $\mathbf{f}_{ij}$ is the internal force exerted by particle $j$ on particle $i$. Summing over all $i = 1, \dots, N$, Newton's third law ($\mathbf{f}_{ij} = -\mathbf{f}_{ji}$) cancels every internal pair identically:

$$\sum_{i=1}^N \mathbf{F}_i^{\text{ext}} = \frac{d}{dt}\left(\sum_{i=1}^N m_i \mathbf{v}_i\right) = \frac{d\mathbf{L}}{dt}, \qquad \mathbf{L}_1 + \sum \int_{t_1}^{t_2} \mathbf{F}^{\text{ext}}\,dt = \mathbf{L}_2,$$

where $\mathbf{L} = \sum m_i \mathbf{v}_i = M_{\text{tot}}\mathbf{v}_G$ is total system linear momentum. Similarly, taking the cross product of each particle's equation with its position vector $\mathbf{r}_i$ from a fixed inertial origin $O$ and summing gives:

$$\sum_{i=1}^N \mathbf{r}_i \times \mathbf{F}_i^{\text{ext}} + \sum_{i < j} (\mathbf{r}_i - \mathbf{r}_j) \times \mathbf{f}_{ij} = \sum_{i=1}^N \mathbf{r}_i \times m_i \dot{\mathbf{v}}_i = \frac{d}{dt}\left(\sum_{i=1}^N \mathbf{r}_i \times m_i \mathbf{v}_i\right),$$

because $\dot{\mathbf{r}}_i \times m_i \mathbf{v}_i = \mathbf{v}_i \times m_i \mathbf{v}_i = \mathbf{0}$. Under the strong form of Newton's third law (internal forces act along the line joining particles $i$ and $j$, so $(\mathbf{r}_i - \mathbf{r}_j)\times\mathbf{f}_{ij} = \mathbf{0}$), internal moments cancel pairwise, yielding the **angular impulse–momentum principle** for $\mathbf{H}_O = \sum \mathbf{r}_i \times m_i \mathbf{v}_i$:

$$(\mathbf{H}_O)_1 + \sum \int_{t_1}^{t_2} \mathbf{M}_O^{\text{ext}}\,dt = (\mathbf{H}_O)_2.$$

Under a single particle's purely central force ($\mathbf{M}_O = \mathbf{r}\times\mathbf{F} = \mathbf{0}$), $\mathbf{H}_O$ is strictly conserved ($r v_\theta = \text{const}$), so pulling a tethered mass inward radially amplifies $v_\theta \propto 1/r$ and raises kinetic energy $T \propto 1/r^2$ via positive inward work done by the tether.

### 2.2 Oblique Central Impact, Restitution $e$, and Fractional Kinetic-Energy Loss

Consider two smooth spheres $A$ and $B$ colliding along the normal **line of impact** ($\hat{\mathbf{e}}_n$, perpendicular to the tangent contact plane $\hat{\mathbf{e}}_t$). Because contact is frictionless, zero tangential impulse acts on either sphere, preserving each body's tangential velocity independently:

$$v'_{A,t} = v_{A,t}, \qquad v'_{B,t} = v_{B,t}.$$

Along the normal line of impact, split the brief collision interval $[t_1, t_2]$ at the instant of **maximum deformation** $t_m$, when both contact points share a common normal velocity $u_n$. Let $J_d = \int_{t_1}^{t_m} P\,dt$ be the deformation impulse and $J_r = \int_{t_m}^{t_2} R\,dt$ be the elastic restitution impulse. Applying linear impulse–momentum to $A$ and $B$ across each sub-interval gives:

$$m_A(v_{A,n} - u_n) = J_d, \quad m_A(u_n - v'_{A,n}) = J_r; \qquad m_B(u_n - v_{B,n}) = J_d, \quad m_B(v'_{B,n} - u_n) = J_r.$$

Defining Newton's **coefficient of restitution** $e \equiv J_r / J_d \in [0, 1]$ and eliminating $u_n$ from the ratios $(u_n - v'_{A,n})/(v_{A,n} - u_n) = e$ and $(v'_{B,n} - u_n)/(u_n - v_{B,n}) = e$ yields:

$$e = -\frac{v'_{B,n} - v'_{A,n}}{v_{B,n} - v_{A,n}} = \frac{v'_{B,n} - v'_{A,n}}{v_{A,n} - v_{B,n}}.$$

Pair this with normal linear momentum conservation $m_A v_{A,n} + m_B v_{B,n} = m_A v'_{A,n} + m_B v'_{B,n} = (m_A + m_B)v_{\text{cm},n}$. Introduce the **center-of-mass velocity** $v_{\text{cm},n}$ and **relative normal approach velocity** $v_{\text{rel},n} = v_{A,n} - v_{B,n}$ (so post-impact relative speed is $v'_{\text{rel},n} = -e\,v_{\text{rel},n}$). Expressing each sphere's normal velocity in the center-of-mass frame separates the total normal kinetic energy cleanly into an invariant center-of-mass term plus an internal relative-motion term weighted by the **reduced mass** $\mu = \frac{m_A m_B}{m_A + m_B}$:

$$T_n = \frac{1}{2}(m_A + m_B)v_{\text{cm},n}^2 + \frac{1}{2}\mu\,v_{\text{rel},n}^2, \qquad T'_n = \frac{1}{2}(m_A + m_B)v_{\text{cm},n}^2 + \frac{1}{2}\mu\,e^2 v_{\text{rel},n}^2.$$

Because tangential speeds and $v_{\text{cm},n}$ are strictly unchanged during smooth impact, subtracting $T'_n$ from $T_n$ gives the exact dissipated kinetic energy:

$$\Delta T = T_1 - T_2 = \frac{1}{2}\frac{m_A m_B}{m_A + m_B}\left(v_{A,n} - v_{B,n}\right)^2\left(1 - e^2\right).$$

Inspecting dimensionless normalizations exposes the mass-ratio scaling directly:
- Normalized by the total-mass relative kinetic scale $T_{\text{rel},M} = \frac{1}{2}(m_A + m_B)v_{\text{rel},n}^2$, the fractional energy loss equals $\frac{\Delta T}{T_{\text{rel},M}} = (1 - e^2)\frac{m_A m_B}{(m_A + m_B)^2}$, whose mass factor $\frac{m_A m_B}{(m_A + m_B)^2}$ peaks at $1/4$ when $m_A = m_B$.
- For a head-on strike onto a stationary target ($v_{B,n} = 0$, $v_{A,t} = 0$, $T_0 = \frac{1}{2}m_A v_{A,n}^2$), the fractional initial kinetic energy lost is $\frac{\Delta T}{T_0} = (1 - e^2)\frac{m_B}{m_A + m_B}$ (approaching $1 - e^2$ for a massive immovable wall $m_B \gg m_A$).
- For equal-and-opposite approach speeds ($v_{A,n} = +v_0$, $v_{B,n} = -v_0$, $T_0 = \frac{1}{2}(m_A + m_B)v_0^2$), $v_{\text{rel},n} = 2 v_0$ gives $\frac{\Delta T}{T_0} = 4(1 - e^2)\frac{m_A m_B}{(m_A + m_B)^2}$, reaching $100\%$ loss when $m_A = m_B$ and $e = 0$.

### 2.3 Variable-Mass Rocket and Conveyor Control-Volume Equation

Newton's law $\sum\mathbf{F}_{\text{ext}} = d\mathbf{L}/dt$ applies strictly to a *fixed collection of matter*, never directly as $\frac{d}{dt}(m\mathbf{v})$ on an open control volume whose mass changes in time. Track a closed collection of matter over infinitesimal interval $[t, t + dt]$ consisting of a main body of mass $m(t)$ moving at $\mathbf{v}(t)$ plus an infinitesimal mass element $\delta m$ entering (or leaving) with absolute velocity $\mathbf{v}_e$:
- **Case A — Mass accretion ($dm = +\delta m > 0$, e.g., sand dropping onto a moving conveyor):** At time $t$, total momentum is $m\mathbf{v} + dm\,\mathbf{v}_e$; at $t + dt$, the merged body has momentum $(m + dm)(\mathbf{v} + d\mathbf{v})$. Subtracting and dropping the second-order term $dm\,d\mathbf{v}$ gives $\sum\mathbf{F}_{\text{ext}}\,dt = m\,d\mathbf{v} + (\mathbf{v} - \mathbf{v}_e)\,dm$. Defining the incoming relative velocity $\mathbf{v}_{\text{rel}} = \mathbf{v}_e - \mathbf{v}$ yields:
  $$\sum\mathbf{F}_{\text{ext}} = m\frac{d\mathbf{v}}{dt} - \mathbf{v}_{\text{rel}}\frac{dm}{dt}.$$
  For sand falling vertically ($\mathbf{v}_e \cdot \hat{\mathbf{i}} = 0$) at mass rate $\dot{m}$ onto a horizontal conveyor moving at steady speed $v_b$ ($d\mathbf{v}/dt = \mathbf{0}$), the drive force is $F = \dot{m} v_b$ and input power is $P = F v_b = \dot{m} v_b^2$, whereas the rate of kinetic energy gained by the sand is only $\frac{1}{2}\dot{m} v_b^2$—exactly half the input power is irreversibly dissipated in slip friction as each grain accelerates up to belt speed.
- **Case B — Mass expulsion ($dm = -\delta m < 0$, rocket propulsion):** Exhaust leaves rearward at relative velocity $\mathbf{v}_{\text{rel}} = -v_e\,\hat{\mathbf{e}}_t$ ($v_e > 0$). Substituting into the identical momentum-flux equation yields thrust $+v_e\,|dm/dt|$:
  $$m\frac{dv}{dt} = \sum F_{\text{ext}} + v_e\left(-\frac{dm}{dt}\right).$$
  In gravity-free, drag-free flight ($\sum F_{\text{ext}} = 0$), separating $dv = -v_e\,dm/m$ and integrating from initial mass $m_0$ to burnout mass $m_f$ produces the **Tsiolkovsky ideal rocket equation**:
  $$\Delta v = v_f - v_0 = v_e \ln\left(\frac{m_0}{m_f}\right).$$

## 3. Quantitative Scaling and Regime Comparison

| Momentum / Flow Regime | Controlling Relation | Energy Conservation Status | Key Parameter Scaling | Physical Transition / Failure |
| --- | --- | --- | --- | --- |
| Elastic central impact ($e = 1$) | $\Delta\mathbf{L} = \mathbf{0}$, $v'_{\text{rel},n} = -v_{\text{rel},n}$ | Mechanical energy strictly conserved ($\Delta T = 0$) | Equal masses swap normal speeds | Plastic yield at high $v_{\text{rel}}$ forces $e < 1$ |
| Inelastic oblique impact ($0 < e < 1$) | $v'_t = v_t$, $v'_{\text{rel},n} = -e v_{\text{rel},n}$ | $\Delta T = \frac{1}{2}\mu v_{\text{rel},n}^2 (1 - e^2) > 0$ | Tangential rebound angle tilts toward tangent | Contact friction couples tangential impulse |
| Perfectly plastic stick ($e = 0$) | $v'_{A,n} = v'_{B,n} = v_{\text{cm},n}$ | Maximizes normal dissipation ($\Delta T = \frac{1}{2}\mu v_{\text{rel},n}^2$) | Loss peaks for $m_B \gg m_A$ (rigid wall) | Rebound stress waves can prevent perfect sticking |
| Steady mass accretion (conveyor) | $F = \dot{m}(v_b - v_{e,x})$ | Exactly $50\%$ of input power lost when $v_{e,x} = 0$ | $F \propto \dot{m} v_b$, $P \propto \dot{m} v_b^2$ | Belt slip limits maximum sustainable mass flux |
| Gravity-free rocket burn | $\Delta v = v_e \ln(m_0/m_f)$ | Chemical energy converts to vehicle + exhaust KE | Mass ratio $m_0/m_f = e^{\Delta v/v_e}$ grows exponentially | Gravity loss $-g t_b$ and drag reduce real $\Delta v$ |

## 4. Worked Example: Oblique Smooth Impact and Rocket Mass Ratio

First, suppose smooth sphere $A$ ($m_A = 2.00\text{ kg}$, $v_A = 5.00\text{ m/s}$ at $36.87^\circ$ above the $n$-axis so $v_{A,n} = 4.00\text{ m/s}$, $v_{A,t} = 3.00\text{ m/s}$) strikes stationary sphere $B$ ($m_B = 3.00\text{ kg}$) with $e = 0.700$:
1. **Normal restitution and momentum:** $2.00(4.00) = 2.00 v'_{A,n} + 3.00 v'_{B,n}$ and $v'_{B,n} - v'_{A,n} = 0.700(4.00) = 2.80\text{ m/s}$. Solving simultaneously yields $v'_{B,n} = 2.720\text{ m/s}$ and $v'_{A,n} = -0.080\text{ m/s}$.
2. **Tangential preservation:** $v'_{A,t} = 3.00\text{ m/s}$ and $v'_{B,t} = 0$.
3. **Post-impact speeds and energy loss:** $v'_A = \sqrt{(-0.080)^2 + 3.00^2} = 3.001\text{ m/s}$ and $v'_B = 2.720\text{ m/s}$. Using $\mu = (2.00 \times 3.00)/5.00 = 1.20\text{ kg}$, kinetic energy dissipated is $\Delta T = \frac{1}{2}(1.20)(4.00)^2(1 - 0.700^2) = 9.60(0.510) = 4.896\text{ J}$, matching $T_1 - T_2 = 25.00 - (9.006 + 11.098) = 4.896\text{ J}$.

Second, a synthetic single-stage mass-expulsion demonstrator with $m_0 = 500\text{ kg}$, $m_f = 200\text{ kg}$, and $v_e = 2500\text{ m/s}$ in gravity-free flight achieves $\Delta v = 2500\ln(500/200) = 2500\ln(2.50) = 2291\text{ m/s}$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Velocity-dependent restitution $e(v_{\text{rel}})$:** Treating $e$ as a material constant fails across wide impact-speed ranges; at higher impact velocities, local elastoplastic indentation grows and $e$ systematically decreases (typically scaling as $v_{\text{rel}}^{-1/4}$ above the onset of metal yield).
2. **Frictional oblique impact and spin coupling:** Real rough spheres transmit tangential impulse $J_t \le \mu J_n$, transferring linear momentum into spin angular momentum (violating $v'_{A,t} = v_{A,t}$) and occasionally triggering slip-reversal anomalies (Stronge's energetic restitution formulation becomes necessary).
3. **Non-impulsive external forces during soft impacts:** When contact duration $\Delta t$ is long (such as elastomer bumpers or airbag cushions), gravitational impulse $mg\,\Delta t$ and support reactions are no longer negligible relative to collision impulse.
4. **Finite burn time and exhaust pressure thrust:** Real propulsion systems suffer gravity losses $\int g\sin\gamma\,dt$, atmospheric pressure mismatch $(p_e - p_a)A_e$, and structural stage-mass limits that force multi-stage rockets rather than extreme single-stage $m_0/m_f$.

### 5.2 Scope Boundaries

Oblique impact and variable-mass equations above assume point-contact rigid-body collisions with negligible friction and idealized 1D exhaust flow. Multi-body structural crashworthiness homologation, pyrotechnic or flight-propulsion safety qualification, and deformable finite-element contact mechanics are explicitly excluded.
