# Process dynamics, surge buffering and inherent-safety synthesis

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$, $B$, and $S$ with no controller tuning, relief-valve area sizing, or plant operating approval claims.

## 1. Closing the Loop: Transient Holdup, Attenuation, and Inherent Safety

Steady-state flowsheets check conservation at a single operating snapshot, yet real feeds fluctuate, tanks store material and thermal energy, and hazard magnitude scales with stored inventory and phase-flashing behavior. Process dynamics links holdup volume to disturbance attenuation via linear transfer functions, while inherent-safety analysis exposes the core architectural tension of chemical engineering: **larger holdup smooths upstream disturbances while increasing stored hazard inventory**.

## 2. First-Principles Derivation

### A. Unsteady Surge Balance, Nonlinear Linearization, and First-Order Step Response

Consider an incompressible liquid surge vessel of uniform cross-sectional area $A_c$, liquid height $h(t)$, holdup volume $V_{\text{liq}}(t) = A_c h(t)$, inlet flow $F_{\text{in}}(t)$, and outlet flow $F_{\text{out}}(t)$. Dynamic volume conservation gives

$$\frac{\mathrm{d}V_{\text{liq}}}{\mathrm{d}t} = A_c\,\frac{\mathrm{d}h}{\mathrm{d}t} = F_{\text{in}}(t) - F_{\text{out}}(t).$$

Around a nominal steady state $(F_0, h_0, V_0 = A_c h_0)$, introduce deviation variables $f_{\text{in}} = F_{\text{in}} - F_0$, $f_{\text{out}} = F_{\text{out}} - F_0$, and $\delta h = h - h_0$. Expanding a general head-driven outflow law $F_{\text{out}}(h)$ to first order in Taylor series defines local hydraulic resistance $R_h = \left(\left.\mathrm{d}F_{\text{out}}/\mathrm{d}h\right|_{h_0}\right)^{-1}$:
- For **linear proportional outflow** ($F_{\text{out}} = h / R_h$, such as a laminar discharge or proportional level-control loop with effective volume $V_{\text{eff}}$), $R_h = h_0 / F_0$, giving residence time constant $\tau = A_c R_h = V_{\text{eff}} / F_0$.
- For **turbulent gravity-driven Torricelli outflow** ($F_{\text{out}} = c_v \sqrt{h}$), $\left.\frac{\mathrm{d}F_{\text{out}}}{\mathrm{d}h}\right|_{h_0} = \frac{c_v}{2\sqrt{h_0}} = \frac{F_0}{2 h_0}$, so $R_h = \frac{2 h_0}{F_0}$ and the linearized time constant doubles to $\tau_{\text{Torr}} = \frac{2 V_0}{F_0}$.

Substituting $\delta V_{\text{liq}} = A_c R_h\,f_{\text{out}} = \tau\,f_{\text{out}}$ into the unsteady balance yields the canonical **first-order linear process ODE** and Laplace transfer function $G(s) = F_{\text{out}}(s)/F_{\text{in}}(s)$:

$$\tau\,\frac{\mathrm{d}f_{\text{out}}}{\mathrm{d}t} + f_{\text{out}}(t) = f_{\text{in}}(t), \qquad G(s) = \frac{1}{\tau s + 1}.$$

For a step disturbance $f_{\text{in}}(t) = \Delta F\,u(t)$ ($F_{\text{in}}(s) = \Delta F / s$) starting from $f_{\text{out}}(0) = 0$, partial-fraction inversion gives

$$f_{\text{out}}(t) = \mathcal{L}^{-1}\!\left\{\frac{\Delta F}{s(\tau s + 1)}\right\} = \Delta F\left(1 - e^{-t/\tau}\right), \qquad F_{\text{out}}(t) = F_0 + \Delta F\left(1 - e^{-t/\tau}\right).$$

At $t = \tau$, the outlet completes $1 - e^{-1} \approx 63.2121\%$ of the total step shift; at $t = 3\tau$, it reaches $95.02\%$.

### B. Sinusoidal Frequency Response, Attenuation Inversion, and Multi-Tank Cascades

Applying periodic inlet oscillation $f_{\text{in}}(t) = A_{\text{in}}\sin(\omega t)$ at angular frequency $\omega$ ($\text{rad/time}$) evaluates the transfer function along the imaginary axis $s = j\omega$:

$$G(j\omega) = \frac{1}{1 + j\omega\tau} = \frac{1 - j\omega\tau}{1 + (\omega\tau)^2}.$$

Taking modulus and argument proves the exact **amplitude attenuation ratio ($\mathrm{AR}$)** and **phase lag ($\phi$)**:

$$\mathrm{AR}(\omega) = |G(j\omega)| = \frac{A_{\text{out}}}{A_{\text{in}}} = \frac{1}{\sqrt{1 + (\omega\tau)^2}}, \qquad \phi(\omega) = -\arctan(\omega\tau).$$

Slow drifts ($\omega\tau \ll 1$) pass unattenuated ($\mathrm{AR} \to 1$), whereas rapid oscillations ($\omega\tau \gg 1$) roll off as $(\omega\tau)^{-1}$ ($-20\text{ dB/decade}$). Crucially, inverting $\mathrm{AR} \le \mathrm{AR}_{\max}$ for a linear surge vessel ($\tau = V_{\text{eff}}/F_0$) exposes the exact **minimum holdup volume required for cyclic buffering**:

$$\omega\tau \ge \sqrt{\frac{1}{\mathrm{AR}_{\max}^2} - 1} \implies V_{\text{eff},\min} = \frac{F_0}{\omega}\sqrt{\frac{1}{\mathrm{AR}_{\max}^2} - 1}.$$

Splitting the same total holdup $V_{\text{tot}}$ across $n$ equal non-interacting vessels in series ($\tau_i = \tau_{\text{tot}}/n$) gives $\mathrm{AR}_n(\omega) = \left[1 + (\omega\tau_{\text{tot}}/n)^2\right]^{-n/2}$, which steepens high-frequency roll-off to $-20n\text{ dB/decade}$ at the cost of extra piping and weaker low-frequency damping.

### C. Inherent-Safety Hierarchy and Two-Phase Flashing Flux Scaling

Process safety organizes risk reduction into four ordered layers—**inherently safer design**, **passive safeguards**, **active controls/interlocks**, and **procedural mitigation**—prioritizing source-level hazard elimination via four principles:
1. **Minimization (intensification):** shrinking holdup $V_{\text{eff}}$ of reactive or volatile species $A$ and $B$—directly conflicting with the $V_{\text{eff},\min} = \frac{F_0}{\omega}\sqrt{\mathrm{AR}_{\max}^{-2} - 1}$ surge-buffering relation above!
2. **Substitution:** replacing unstable or high-hazard synthetic pathways with benign alternatives.
3. **Moderation (attenuation):** shifting conceptual process models toward milder thermal or phase states.
4. **Simplification:** removing unnecessary loops, dead-legs, and coupled failure modes.

When pressurized saturated liquid flashes during emergency depressurization, vapor generation expands specific volume $v_{\text{mix}} = v_f + x v_{fg}$ steeply while fluid velocity stays limited by a depressed two-phase acoustic speed. Under a conceptual homogeneous-equilibrium scaling ratio $\chi_{2\text{ph}} = G_{2\text{ph}} / G_{\text{ref}} < 1$ relative to a single-phase vapor benchmark flux $G_{\text{ref}}$:

$$G_{2\text{ph}} = \chi_{2\text{ph}}\,G_{\text{ref}}.$$

Because $\chi_{2\text{ph}}$ can fall below $0.5$ in flashing mixtures, substituting a single-phase vapor formula into a flashing two-phase regime severely overestimates mass discharge per unit area—highlighting why multiphase thermodynamics must be audited conceptually even though no relief area or valve sizing is performed in this package.

## 3. Quantitative Scaling and Regime Comparison

| Dynamic / Safety Regime | Dimensionless Group | Governing Scaling Law | Architectural Trade-Off | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Slow drift / quasi-steady | $\omega\tau \ll 1$ | $\mathrm{AR} \approx 1 - \frac{1}{2}(\omega\tau)^2 \approx 1$ | Tank transmits drift downstream without overflow | Assuming surge vessel filters slow feed shifts |
| Corner / cutoff frequency | $\omega\tau = 1$ | $\mathrm{AR} = 1/\sqrt{2} \approx 0.7071$, $\phi = -45^\circ$ | Transition from pass-band to attenuation-band | Using high-frequency asymptote $1/(\omega\tau)$ near $\omega\tau \sim 1$ |
| High-frequency damping | $\omega\tau \gg 1$ | $\mathrm{AR} \approx (\omega\tau)^{-1}$; $V_{\text{eff}} \propto \frac{F_0}{\omega\,\mathrm{AR}}$ | Strong cyclic smoothing vs large hazardous holdup | Dropping square root ($1/(1 + (\omega\tau)^2)$) or $-1$ in inversion |
| Gravity-drained nonlinear tank | $\delta h / h_0$ small, $F_{\text{out}} \propto \sqrt{h}$ | $\tau_{\text{Torr}} = 2 V_0 / F_0$ | Linearization valid only for small deviations | Applying linear ODE across overflow or empty-tank limits |
| Two-phase flashing benchmark | Flashing ratio $\chi_{2\text{ph}} = G_{2\text{ph}}/G_{\text{ref}}$ | $G_{2\text{ph}} = \chi_{2\text{ph}} G_{\text{ref}}$ ($\chi_{2\text{ph}} < 1$) | Flashing cuts critical mass flux sharply vs vapor-only | Applying single-phase ideal-gas choke flux to flashing liquid |

## 4. Worked Examples

### Example A: Surge Step Response, Cyclic Attenuation, and Two-Phase Flux Ratio

1. **Step and sinusoidal response:** A synthetic linear surge vessel with $V_{\text{eff}} = 12\text{ m}^3$ and nominal $F_0 = 4.0\text{ m}^3/\text{h}$ has $\tau = 12/4.0 = 3.0\text{ h}$. After a step $\Delta F = 2.0\text{ m}^3/\text{h}$, at $t = 3.0\text{ h}$:
   $$F_{\text{out}}(3.0) = 4.0 + 2.0\left(1 - e^{-1}\right) \approx 5.264241\text{ m}^3/\text{h}.$$
   At cyclic frequency $\omega = 4/3\text{ rad/h}$ ($\omega\tau = 4.0$), amplitude attenuation is $\mathrm{AR} = 1/\sqrt{1 + 4.0^2} = 1/\sqrt{17} \approx 0.242536$ (whereas omitting the square root falsely reports $1/17 = 0.058824$).
2. **Flowsheet dynamics & flashing ratio:** A separate benchmark vessel with $V_{\text{liq}} = 10\text{ m}^3$ and $F_0 = 5.0\text{ m}^3/\text{h}$ gives $\tau = 2.0\text{ h}$, while scaling vapor benchmark $G_{\text{ref}} = 400\text{ kg/(m}^2\cdot\text{s)}$ by flashing ratio $0.45$ yields $G_{2\text{ph}} = 180\text{ kg/(m}^2\cdot\text{s)}$.

### Example B: Inverting Attenuation Target to Minimum Holdup Volume

Suppose a synthetic flowsheet with nominal flow $F_0 = 6.0\text{ m}^3/\text{h}$ experiences cyclic upstream oscillation at $\omega = 1.5\text{ rad/h}$, and a conceptual buffering study caps sinusoidal amplitude ratio at $\mathrm{AR}_{\max} = 0.50$. Inverting the exact attenuation relation:

$$\tau_{\min} = \frac{1}{1.5}\sqrt{\frac{1}{(0.50)^2} - 1} = \frac{\sqrt{4 - 1}}{1.5} = \frac{\sqrt{3}}{1.5} \approx 1.154701\text{ h},$$

$$V_{\text{eff},\min} = F_0\,\tau_{\min} = 6.0 \times \frac{\sqrt{3}}{1.5} = 4\sqrt{3} \approx 6.928203\text{ m}^3.$$

Using the high-frequency asymptote $V_{\text{eff}} \approx F_0 / (\omega\,\mathrm{AR}_{\max}) = 8.0\text{ m}^3$ omits the $-1$ inside the square root and inflates holdup inventory by $15.5\%$—working directly against inherent-safety minimization.

## 5. Integrated Multi-Unit Flowsheet Synthesis and Non-Operational Scope

Synthesizing all twelve modules into a disciplined conceptual flowsheet audit links every layer end to end: rank-checked stream tables and recycle–purge balances establish material closure; modified Raoult, Margules, and azeotropic spinodal limits bound phase splits; shell momentum, Ergun packed-bed crossover, and Biot–Fourier–Higbie–Sherwood scaling check transport regimes; series/parallel selectivity, equilibrium ceilings, and thermal multiplicity tangency constrain reactors; McCabe–Thiele, Fenske, and Kremser limits quantify cascade energy–stage trade-offs; and surge-attenuation holdup inversion against inherent-safety minimization frames dynamic risk.

Five failure modes invalidate linear dynamic and conceptual safety bounds:
1. **Saturation and hard tank boundaries:** Real vessels overflow, run dry, or hit valve saturation, breaking linear superposition.
2. **Interacting tanks and recycle dynamic lag:** Coupling downstream head back upstream or closing a material/thermal recycle loop creates positive feedback, dead time, and oscillatory instability absent in single-tank models.
3. **Thermal–kinetic runaway faster than surge buffering:** Exothermic adiabatic temperature rise can accelerate reaction rates orders of magnitude faster than hydraulic residence time $\tau$.
4. **Non-equilibrium flashing slip and foaming:** Real two-phase venting depends on vapor–liquid slip, non-equilibrium nucleation delay, and viscosity/foaming behavior far beyond a single scaling ratio.
5. **Treating arithmetic closure as safety certification:** Balanced stream tables, favorable attenuation ratios, and conceptual inherent-safety checklists never replace qualified hazard analysis, standards-based relief design, or human safety review.

This final original reading closes an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, holdup, flux ratio and scenario is synthetic and fictional; generic labels A, B and S do not identify real chemicals. Worked precision supports reproducible calculations, not plant performance. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied.
