# Feeder-Free Clump Sizing, Trituration Shear, and Post-Passage Attachment Kinetics

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no enzyme-dissociation recipe or wet-lab passaging protocol.

## 1. Poiseuille Pipette-Tip Shear Stress During Trituration

Gentle non-enzymatic clump passaging breaks detached hPSC sheets into multicellular aggregates by applying controlled hydrodynamic shear inside a pipette tip. Modeling steady laminar flow of viscosity $\mu$ at volumetric rate $Q$ through a cylindrical tip orifice of inner radius $r_{\text{tip}}$, the Hagen–Poiseuille wall shear stress is

$$\tau_{\text{tip}} = \frac{4\,\mu\,Q}{\pi\,r_{\text{tip}}^3}.$$

Because shear scales inversely with $r_{\text{tip}}^3$, switching from a wide-bore $1\text{ mL}$ tip ($r_{\text{tip}} = 0.50\text{ mm}$) to a narrow $200\text{ }\mu\text{L}$ tip ($r_{\text{tip}} = 0.25\text{ mm}$) at identical flow rate multiplies wall shear stress by $2^3 = 8$-fold, rapidly fracturing clumps toward single cells.

## 2. Volumetric Clump Cell-Number Scaling and Allocation

Approximating an idealized spherical clump of diameter $d_{\text{clump}}$ composed of spherical cells of diameter $d_{\text{cell}}$ at random close-packing volume fraction $\phi_{\text{pack}} \approx 0.64$, the cell count per clump scales cubically:

$$N_{\text{cells/clump}} \approx \phi_{\text{pack}}\left(\frac{d_{\text{clump}}}{d_{\text{cell}}}\right)^3.$$

In turn, a well-mixed clump suspension of volume $V_{\text{susp}}$ and concentration $C_{\text{clump}}$ ($	ext{clumps/mL}$) allocates $n_{\text{wells}} = V_{\text{susp}}\,C_{\text{clump}} / K_{\text{target}}$ destination wells at target $K_{\text{target}}$ clumps per well. Note that clump counting tracks aggregate objects rather than exact total cell number unless $d_{\text{clump}}$ distribution width is bounded.

## 3. First-Order Attachment Kinetics and Size Window

Following seeding onto a coated matrix, viable clumps adhere with first-order kinetic approach toward asymptotic plating efficiency $f_\infty$:

$$f_{\text{att}}(t) = f_\infty\left(1 - e^{-k_{\text{att}} t}\right).$$

Early disturbance before $t \gg 1/k_{\text{att}}$ washes away unattached clumps, while optimal target clump diameter sits inside a bounded physical window $[d_{\min,\text{survival}}, 2R_{\max}]$ above single-cell dissociation apoptosis yet below the oxygen diffusion threshold $2R_{\max}$ derived in Week 5.

## 4. Worked Example: Tip Shear, Packing, and Attachment

1. **Tip wall shear:** For $\mu = 8.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $Q = 1.50 \times 10^{-6}\text{ m}^3/\text{s}$ ($1.50\text{ mL/s}$), and $r_{\text{tip}} = 4.00 \times 10^{-4}\text{ m}$, $\tau_{\text{tip}} = \frac{4(8.00 \times 10^{-4})(1.50 \times 10^{-6})}{\pi(4.00 \times 10^{-4})^3} = 23.87\text{ Pa}$.
2. **Clump occupancy:** With $d_{\text{clump}} = 120\text{ }\mu\text{m}$, $d_{\text{cell}} = 15.0\text{ }\mu\text{m}$, and $\phi_{\text{pack}} = 0.64$, $N_{\text{cells}} = 0.64(8)^3 = 327.7$ cells/clump.
3. **Attachment:** With $f_\infty = 0.90$ and $k_{\text{att}} = 0.25\text{ h}^{-1}$, after $t = 4.0\text{ h}$, $f_{\text{att}} = 0.90(1 - e^{-1.0}) = 56.89\%$.

## 5. Model Assumptions and Scope Boundaries

Tapered pipette tips introduce entrance-region acceleration and extensional stresses beyond fully developed cylindrical Poiseuille flow. Non-spherical flat sheets experience torque and folding rather than uniform spherical packing. Values are synthetic teaching parameters.
