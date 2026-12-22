# Perfusing a culture through tubing: control-volume balances, Reynolds number and pressure drop

A perfusion system pumps medium from a reservoir, through tubing and a heater, into a culture chamber. Designing it means answering a few concrete questions: is the flow laminar, how much pressure does the pump need, how much power warms the medium to 37 °C, and how much shear do cells or walls feel? Each is a control-volume balance or a standard correlation. This lesson works through them for a synthetic perfusion line.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write steady control-volume balances for mass and energy across a heated flow line and compute the heating power required.
2. Calculate mean velocity and Reynolds number to determine the flow regime in a tube.
3. Estimate pressure drop and wall shear stress for laminar flow with the Hagen–Poiseuille relation, and evaluate how they scale with diameter.

## Control volumes

Draw a boundary around the part of the system you care about. At steady state, for each conserved quantity, **rate in = rate out** (plus any generation or consumption inside). For mass in a rigid line of incompressible fluid, mass flow in equals mass flow out: ṁ = ρQ is the same at every cross-section. That is why velocity rises where the tube narrows.

For energy in a heater with negligible changes in kinetic and potential energy and no work other than the heating, the steady balance is

**Q̇_heat = ṁ c_p (T_out − T_in).**

**Synthetic line:** medium (ρ = 1000 kg/m³, c_p = 4180 J/(kg·K), viscosity μ = 7.80×10⁻⁴ Pa·s) flows at 2.0 mL/min = 3.333×10⁻⁸ m³/s. Mass flow is ṁ = 3.333×10⁻⁵ kg/s, and heating from 22 to 37 °C needs Q̇ = 3.333×10⁻⁵ × 4180 × 15 = 2.09 W, plus whatever the tubing loses to the room downstream. If the heater is placed far from the chamber, those losses can cool the medium before it arrives; the energy balance drawn around the tubing segment shows how much.

## Flow regime: Reynolds number

The **Reynolds number** compares inertial to viscous forces: **Re = ρ v D / μ**, with v the mean velocity Q/A. In a 1.0 mm tube, A = 7.854×10⁻⁷ m² and v = 42.4 mm/s, so Re = 54.4. Flow in straight tubes stays laminar below roughly 2,000; perfusion systems, microfluidic chips and most small blood vessels are deep in the laminar regime. Laminar flow is predictable and smooth, but it also mixes poorly: two streams flowing side by side in a channel mix only by diffusion.

## Pressure drop: Hagen–Poiseuille

For fully developed laminar flow in a circular tube of length L,

**ΔP = 128 μ L Q / (π D⁴).**

For a 0.5 m length: ΔP = 128 × 7.80×10⁻⁴ × 0.5 × 3.333×10⁻⁸ / (π × (10⁻³)⁴) = 529.7 Pa. The fourth-power dependence on diameter dominates design: halving the diameter to 0.5 mm raises the pressure drop sixteenfold, to 8475 Pa, at the same flow. Long, narrow tubing can demand more pressure than a small pump or a chip's bonding can tolerate, and pressure also drives gas out of solution as bubbles at low-pressure points.

## Wall shear stress

For the same flow, the shear stress at the wall is **τ_w = 32 μ Q / (π D³)** = 0.2648 Pa. Cells cultured on channel walls respond to shear: endothelial cells, for example, align and change gene expression under sustained flow. In a perfused construct, shear on cells depends on local channel or pore size, not just tube size, so the tube calculation is a bound on the delivery path, not on the cells.

## First-principles derivation: tubing continuity, laminar momentum balance, and diameter scaling

Drawing a cylindrical control volume around a rigid perfusion tube of inner diameter $D$ (radius $R = D/2$, area $A = \pi D^2/4$) and length $L$ connects all four design equations directly from conservation laws:

1. **Steady incompressible mass and thermal balances:**

$$\dot{m} = \rho Q = \rho v A = \rho v \frac{\pi D^2}{4}, \qquad \dot{Q}_{\text{heat}} = \dot{m} c_p \left(T_{\text{out}} - T_{\text{in}}\right)$$

2. **Axial force balance and parabolic shear profile:** On a concentric fluid cylinder of radius $r \le R$ in steady, fully developed horizontal flow, the pressure force $\pi r^2 \Delta P$ balances the cylindrical viscous shear force $2\pi r L \tau_{rz}(r)$:

$$\tau_{rz}(r) = -\mu \frac{du_z}{dr} = \frac{r\,\Delta P}{2L} \quad \Longrightarrow \quad \tau_w = \tau_{rz}(R) = \frac{D\,\Delta P}{4L}$$

Integrating $u_z(r)$ with $u_z(R) = 0$ and computing $Q = \int_0^R u_z(r)\,2\pi r\,dr$ yields the diameter forms of the **Hagen–Poiseuille pressure drop**, **wall shear stress**, **Reynolds number**, **Darcy friction factor**, and **hydraulic pumping power**:

$$\mathrm{Re}_D = \frac{\rho v D}{\mu} = \frac{4\rho Q}{\pi \mu D}, \qquad \Delta P = \frac{128\,\mu L Q}{\pi D^4} = f\frac{L}{D}\frac{\rho v^2}{2} \quad \left(f = \frac{64}{\mathrm{Re}_D}\right)$$

$$\tau_w = \frac{32\,\mu Q}{\pi D^3}, \qquad \dot{W}_{\text{hyd}} = Q\,\Delta P = \frac{128\,\mu L Q^2}{\pi D^4}$$

| Tubing quantity (at fixed $Q$, $\mu$, $L$) | Formula in terms of $D$ | Diameter exponent | Factor when $D \to D/2$ |
| --- | --- | ---: | ---: |
| Mean velocity $v$ | $\dfrac{4Q}{\pi D^2}$ | $D^{-2}$ | $4\times$ |
| Reynolds number $\mathrm{Re}_D$ | $\dfrac{4\rho Q}{\pi\mu D}$ | $D^{-1}$ | $2\times$ |
| Wall shear stress $\tau_w$ | $\dfrac{32\mu Q}{\pi D^3}$ | $D^{-3}$ | $8\times$ |
| Pressure drop $\Delta P$ | $\dfrac{128\mu L Q}{\pi D^4}$ | $D^{-4}$ | $16\times$ |
| Hydraulic power $\dot{W}_{\text{hyd}}$ | $\dfrac{128\mu L Q^2}{\pi D^4}$ | $D^{-4}$ | $16\times$ |

## Common mistakes

- Using radius in place of diameter (or vice versa) in Re or Hagen–Poiseuille; the D⁴ term makes this a sixteenfold error.
- Forgetting to convert mL/min to m³/s.
- Assuming the medium arrives at the heater's outlet temperature regardless of tubing length.
- Applying Hagen–Poiseuille in short tubes where the flow is still developing, or in non-circular channels without the appropriate shape factor.

## Worked example

**Problem.** The same flow (2.0 mL/min) is sent through a microfluidic channel modeled as a 0.2 mm diameter tube, 20 mm long. Find Re and ΔP.

**Step 1.** v = Q/A = 1.061 m/s; Re = 1000 × 1.061 × 0.0002 / 7.80×10⁻⁴ = 272, still laminar.

**Step 2.** ΔP = 128 × 7.80×10⁻⁴ × 0.020 × 3.333×10⁻⁸ / (π × (2×10⁻⁴)⁴) = 13242 Pa.

**Step 3.** A channel 25 times shorter than the tubing still needs about 25 times its pressure drop, because diameter enters to the fourth power. Flow rates suitable for tubing can be impractical in microchannels.

## Limits of this lesson

All properties and dimensions are synthetic; culture medium viscosity depends on temperature and serum content. The formulas assume steady, fully developed, Newtonian, laminar flow in rigid circular tubes.
