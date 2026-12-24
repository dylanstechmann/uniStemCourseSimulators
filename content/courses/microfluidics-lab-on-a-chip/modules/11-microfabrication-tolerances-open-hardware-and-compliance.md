# Microfabrication Tolerances (Soft Lithography, CNC, Resin 3D Printing) & Hydraulic Compliance

## Learning aims

Textbook equations treat channel height $h$ as an exact number and syringe pumps as instantaneous flow sources. Real microfluidic hardware violates both assumptions. Open-hardware microfabrication routes—SU-8/PDMS soft lithography, desktop micro-CNC milling in PMMA or COC, and SLA/LCD resin 3D printing—introduce distinct dimensional tolerances $\delta h$ that amplify threefold into hydraulic resistance and twofold into wall shear stress. Simultaneously, compliant silicone tubing, PDMS walls, and microscopic trapped air bubbles store fluid volume under pressure, creating hydraulic RC time constants $\tau_h = R_h C_h$ that delay flow stabilization by seconds to tens of minutes! This module quantifies dimensional tolerance propagation across fabrication technologies and derives lumped hydraulic compliance and transient startup dynamics.

## Open-hardware fabrication tolerances compared

Three fabrication workflows span typical academic and open-hardware microfluidics:

| Process | Typical min feature width | Height tolerance $\delta h$ | Surface roughness $R_a$ | Typical trade-off |
|---|---|---|---|---|
| SU-8 / PDMS soft lithography | $5\text{–}20\ \mu\mathrm{m}$ | $\pm 1\text{–}3\ \mu\mathrm{m}$ | $< 0.05\ \mu\mathrm{m}$ | High precision, gas-permeable, elastic bulging & sorption |
| Micro-CNC milling (PMMA / COC) | $100\text{–}200\ \mu\mathrm{m}$ | $\pm 10\text{–}25\ \mu\mathrm{m}$ | $0.2\text{–}1.0\ \mu\mathrm{m}$ | Rigid thermoplastic, low sorption, coarse minimum depth |
| SLA / LCD resin 3D printing | $150\text{–}300\ \mu\mathrm{m}$ | $\pm 15\text{–}30\ \mu\mathrm{m}$ | $0.5\text{–}2.0\ \mu\mathrm{m}$ | True 3D routing, rapid open-hardware iteration, optical/resin-leaching limits |

Notice how height uncertainty $\delta h / h$ depends strongly on feature size: a $\pm 20\ \mu\mathrm{m}$ 3D-printer Z-axis tolerance is benign ($4\%$) inside a $500\ \mu\mathrm{m}$ fluidic manifold, yet catastrophic ($40\%$) if attempted on a $50\ \mu\mathrm{m}$ microchannel!

## Derivation: dimensional error propagation and hydraulic RC transient dynamics

### 1. First-order sensitivity to fabrication tolerances

For a wide rectangular slit ($R_h = 12\mu L / (w h^3)$) driven at fixed flow rate $Q$, propagating independent small fractional errors $\delta h/h$, $\delta w/w$, $\delta L/L$, and $\delta\mu/\mu$ in quadrature gives

$$
\left(\frac{\sigma_{R_h}}{R_h}\right)^2 = \left(\frac{\sigma_\mu}{\mu}\right)^2 + \left(\frac{\sigma_L}{L}\right)^2 + \left(\frac{\sigma_w}{w}\right)^2 + 9\left(\frac{\sigma_h}{h}\right)^2.
$$

Because the height derivative carries a factor of $-3$, its variance contribution is amplified by $3^2 = 9$! For wall shear stress $\tau_w = 6\mu Q / (w h^2)$ at fixed $Q$, the height factor is $-2$, amplifying height variance by $2^2 = 4$:

$$
\left(\frac{\sigma_{\tau_w}}{\tau_w}\right)^2 = \left(\frac{\sigma_\mu}{\mu}\right)^2 + \left(\frac{\sigma_Q}{Q}\right)^2 + \left(\frac{\sigma_w}{w}\right)^2 + 4\left(\frac{\sigma_h}{h}\right)^2.
$$

If $\sigma_h / h = 5\%$ while $\sigma_w / w = 2\%$ and $\sigma_\mu / \mu = 2\%$, hydraulic resistance uncertainty is $\sqrt{2^2 + 2^2 + 9(5^2)} = \sqrt{233} = 15.3\%$—over $96\%$ of the total variance comes solely from height error!

### 2. Hydraulic compliance and RC step response

Hydraulic compliance $C_h$ ($\mathrm{m^3/Pa}$ or $\mu\mathrm{L/MPa}$) measures how much extra fluid volume a fluidic element stores per unit rise in internal pressure:

$$
C_h = \frac{dV}{dP}.
$$

Three physical sources dominate $C_h$ in benchtop setups:
1. **Trapped air bubble of volume $V_{\mathrm{air}}$ at absolute pressure $P_0 \approx 1.013 \times 10^{5}\ \mathrm{Pa}$:** Under isothermal ideal-gas compression ($P V_{\mathrm{air}} = \text{const}$),
   $$
   C_{\mathrm{air}} = -\frac{dV_{\mathrm{air}}}{dP} = \frac{V_{\mathrm{air}}}{P_0}.
   $$
   Even a tiny $1.0\ \mu\mathrm{L}$ trapped air bubble ($1.0 \times 10^{-9}\ \mathrm{m^3}$) creates $C_{\mathrm{air}} \approx 1.0 \times 10^{-14}\ \mathrm{m^3/Pa} = 10\ \mu\mathrm{L/MPa}$—comparable to an entire meter of soft tubing!
2. **Fluid compressibility in a rigid glass syringe of volume $V_{\mathrm{syr}}$:** With water bulk modulus $K_w \approx 2.2 \times 10^{9}\ \mathrm{Pa}$, $C_{\mathrm{fluid}} = V_{\mathrm{syr}} / K_w$. A $10\ \mathrm{mL}$ syringe has $C_{\mathrm{fluid}} \approx 4.5 \times 10^{-15}\ \mathrm{m^3/Pa}$.
3. **Elastomeric tubing or PDMS channel expansion:** A flexible tube of internal volume $V_t$, inner radius $r_t$, wall thickness $t_w$, and Young's modulus $E_{\mathrm{wall}}$ adds $C_{\mathrm{tube}} \approx \frac{2 r_t V_t}{E_{\mathrm{wall}} t_w}$.

Now couple a syringe pump injecting constant flow $Q_{\mathrm{in}}$ into a compliant upstream volume $C_h$ discharging through a microchannel of resistance $R_h$ to atmospheric outlet pressure ($P_{\mathrm{out}} = 0$). Mass conservation requires the pump flow to split between compressing the compliant volume ($C_h \frac{dP}{dt}$) and flowing out through the chip ($Q_{\mathrm{out}} = P / R_h$):

$$
Q_{\mathrm{in}} = C_h \frac{dP}{dt} + \frac{P}{R_h} \implies \tau_h \frac{dQ_{\mathrm{out}}}{dt} + Q_{\mathrm{out}} = Q_{\mathrm{in}}, \qquad \tau_h = R_h C_h.
$$

For a step startup from rest ($Q_{\mathrm{out}}(0) = 0$), solving this linear first-order ODE gives the exponential approach to steady state:

$$
Q_{\mathrm{out}}(t) = Q_{\mathrm{in}}\left(1 - e^{-t / \tau_h}\right), \qquad P(t) = R_h Q_{\mathrm{in}}\left(1 - e^{-t / \tau_h}\right).
$$

Reaching $95\%$ of target flow requires $t_{95\%} = -\ln(0.05)\,\tau_h \approx 3.00\,\tau_h$; reaching $99\%$ requires $t_{99\%} \approx 4.61\,\tau_h$. By contrast, a **pressure-driven controller** sets $P(t)$ directly at the chip inlet, bypassing syringe compliance and stabilizing chip flow orders of magnitude faster (limited only by the pneumatic regulator and on-chip PDMS compliance).

## Fully worked example

Compare dimensional uncertainty and startup settling time for two synthetic open-hardware setups driving baseline microchannel **M1** ($w = 200\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$, $L = 20\ \mathrm{mm}$, $R_h = 1.1395 \times 10^{13}\ \mathrm{Pa\cdot s/m^3}$):

1. **Tolerance audit (soft lithography vs. desktop CNC on a $200\ \mu\mathrm{m}$ channel):**
   - Soft lithography on $h = 50\ \mu\mathrm{m}$ with $\sigma_h = 1.5\ \mu\mathrm{m}$ ($\sigma_h/h = 3.0\%$), $\sigma_w/w = 1.0\%$, $\sigma_\mu/\mu = 2.0\%$:
     $$
     \frac{\sigma_{R_h}}{R_h} = \sqrt{2.0^2 + 1.0^2 + 9(3.0^2)} = \sqrt{86.0} = 9.27\%.
     $$
   - Micro-CNC milling on a deeper $h = 200\ \mu\mathrm{m}$ channel with $\sigma_h = 15\ \mu\mathrm{m}$ ($\sigma_h/h = 7.5\%$), $\sigma_w/w = 2.5\%$, $\sigma_\mu/\mu = 2.0\%$:
     $$
     \frac{\sigma_{R_h}}{R_h} = \sqrt{2.0^2 + 2.5^2 + 9(7.5^2)} = \sqrt{516.5} = 22.7\%.
     $$
   Calibrating each milled chip individually with a known-viscosity reference fluid removes the systematic chip-to-chip geometry error.

2. **Hydraulic RC settling time with a $5.0\ \mu\mathrm{L}$ trapped air bubble in syringe tubing:**
   - Bubble compliance at $P_0 = 1.00 \times 10^{5}\ \mathrm{Pa}$:
     $$
     C_{\mathrm{air}} = \frac{5.0 \times 10^{-9}\ \mathrm{m^3}}{1.00 \times 10^{5}\ \mathrm{Pa}} = 5.0 \times 10^{-14}\ \mathrm{m^3/Pa}.
     $$
   - Hydraulic RC time constant with baseline $R_h = 1.1395 \times 10^{13}\ \mathrm{Pa\cdot s/m^3}$:
     $$
     \tau_h = R_h C_{\mathrm{air}} = (1.1395 \times 10^{13})(5.0 \times 10^{-14}) = 0.570\ \mathrm{s}, \qquad t_{95\%} = 3.00\,\tau_h = 1.71\ \mathrm{s}.
     $$
     Now compare a shallower, higher-resistance channel ($h = 20\ \mu\mathrm{m}$, increasing $R_h$ by $(50/20)^3 = 15.625\times$ to $1.78 \times 10^{14}\ \mathrm{Pa\cdot s/m^3}$) fed by a plastic syringe and soft silicone tubing with total compliance $C_h = 2.0 \times 10^{-12}\ \mathrm{m^3/Pa}$ ($2000\ \mu\mathrm{L/MPa}$):
     $$
     \tau_h = (1.78 \times 10^{14})(2.0 \times 10^{-12}) = 356\ \mathrm{s} = 5.93\ \mathrm{min}, \qquad t_{95\%} = 3.00 \times 5.93 = 17.8\ \mathrm{min}!
     $$
     A user switching syringe pump speed and recording microscopy data after $2\ \mathrm{min}$ would capture only $1 - e^{-120/356} = 28.6\%$ of the commanded flow rate!

## Regimes and model breakdown

Linearized error propagation ($\delta R_h / R_h \approx -3\,\delta h/h$) loses accuracy when fractional tolerance exceeds $\sim 15\%$; for large errors, evaluate the exact ratio $(h_0 / (h_0 + \delta h))^3 - 1$ directly. Similarly, the single-time-constant RC ODE assumes constant resistance $R_h$ and linear constant compliance $C_h$. At elevated pressures ($\Delta P \sim P_0$), gas-bubble compliance becomes nonlinear ($C_{\mathrm{air}}(P) \propto P^{-2}$), and PDMS roof bulging couples $R_h(P)$ with $C_h(P)$ into a nonlinear distributed diffusion equation along the channel length. Furthermore, stepper-motor syringe pumps introduce periodic flow-rate ripple at the lead-screw microstepping frequency unless damped by a small hydraulic RC low-pass filter! All fabrication parameters and compliance figures here are synthetic educational models and do not constitute cleanroom SOPs, GMP device specifications, or medical-manufacturing tolerances.
