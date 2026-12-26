# Open-Hardware Quasi-Direct-Drive (QDD) Desktop Manipulator BOM, Torque-Transparency & Lab Automation Economics

## Learning aims

Implementing Hogan impedance control (Lesson 10) and whole-body torque-level QPs (Lesson 12) on physical hardware exposes a decisive electro-mechanical bottleneck hidden inside traditional industrial arms: **100:1 harmonic or cycloidal gearboxes**. Although high gear ratios let tiny high-speed motors hold heavy static payloads, they multiply rotor inertia by $N^2$ ($10{,}000\times$!) and inject large nonlinear stiction—making the arm mechanically stiff, opaque to external bumps, and completely dependent on fragile, costly 6-axis wrist force–torque sensors.

Over the past decade, open-hardware robotics platforms (inspired by MIT Cheetah and open desktop manipulator architectures) have transformed research lab economics through **Quasi-Direct-Drive (QDD)** actuation: pairing high-torque-density wide-radius "pancake" outrunner BLDC motors with low-ratio ($N \approx 6\text{–}10$) single-stage planetary reducers, high-resolution magnetic/optical encoders, and deterministic $1\ \mathrm{kHz}$ CAN-FD FOC drives. This module quantifies **quadratic reflected-inertia scaling** $N^2 J_m$, **motor-constant thermal copper-loss trade-offs** $(K_m = K_t / \sqrt{R})$, **amortized open-hardware BOM unit economics**, **custom-versus-COTS break-even batch sizing**, and the sharp **non-operational boundary** separating synthetic desktop BOM costs from commercial ISO 10218 / ISO/TS 15066 cobot certification budgets.

## Electromechanical physics of QDD torque transparency

Consider a BLDC motor with rotor inertia $J_m$, torque constant $K_t$, and phase resistance $R_{\mathrm{ph}}$, coupled to a manipulator joint through a single-stage planetary gearhead of ratio $N > 1$ and mechanical efficiency $\eta_g \approx 0.94$. Referring rotor kinetic energy $\frac{1}{2} J_m (N \dot{q})^2$ directly to the joint output shaft yields the **output-reflected rotor inertia**:

$$
J_{\mathrm{refl}} = N^2\,J_m.
$$

Because $J_{\mathrm{refl}}$ scales **quadratically** with gear ratio $N$, replacing a $100:1$ harmonic reducer with an $8:1$ planetary QDD reducer on an identical motor cuts reflected inertia by $(100 / 8)^2 = 156.25\times$! Low reflected inertia and low single-stage tooth friction create **backdrivable mechanical transparency**: during an unexpected tabletop collision, the actuator gives way smoothly before software even finishes one $1\ \mathrm{ms}$ control tick, and output torque tracks motor quadrature current closely ($\tau_{\mathrm{joint}} \approx \eta_g N K_t I_q$), allowing **proprioceptive force estimation** without a multi-thousand-dollar wrist strain-gauge F/T sensor!

What is the physical catch? To hold static joint torque $\tau$, the motor must supply $\tau_m = \tau / N$, dissipating steady-state copper Joule heat governed by the **motor constant** $K_m \equiv K_t / \sqrt{R_{\mathrm{ph}}}$:

$$
P_{\mathrm{Cu}} = I_q^2 R_{\mathrm{ph}} = \left(\frac{\tau}{N\,K_m}\right)^2.
$$

Cutting gear ratio $N$ lowers static torque amplification, forcing $P_{\mathrm{Cu}}$ upward unless engineers maximize **motor constant $K_m$** by widening the electromagnetic air-gap radius (flat "pancake" outrunner geometry, where $K_m$ grows rapidly with air-gap radius at modest rotor mass!).

## Derivation: amortized open-hardware BOM cost and custom-vs.-COTS break-even volume

For an academic or hobby robotics lab evaluating whether to fabricate an open-hardware 6-DOF desktop QDD manipulator in-house versus purchasing a commercial COTS desktop research arm, partition total project cost into **non-recurring engineering (NRE)** $C_{\mathrm{NRE}}$ (CNC fixtures, PCB spin/assembly setup, firmware bring-up, and calibration tooling) and **recurring per-arm BOM + assembly cost** $C_{\mathrm{bom}}$ (BLDC+planetary QDD modules, encoders/sensors, embedded SBC/MCU + CAN-FD electronics, and machined/3D-printed structural links), expressed here in arbitrary synthetic unitless currency (`CU`). Across a batch of $N_{\mathrm{arms}}$ identical arms, **amortized unit cost** declines hyperbolically toward its recurring BOM floor:

$$
C_{\mathrm{unit}}(N_{\mathrm{arms}}) = C_{\mathrm{bom}} + \frac{C_{\mathrm{NRE}}}{N_{\mathrm{arms}}}.
$$

Comparing against a commercial COTS research arm priced at $C_{\mathrm{COTS}}$ per unit ($C_{\mathrm{COTS}} > C_{\mathrm{bom}}$), total custom cost equals total COTS expenditure at the **break-even batch volume** $N_{\mathrm{BE}}$:

$$
N_{\mathrm{BE}}\,C_{\mathrm{bom}} + C_{\mathrm{NRE}} = N_{\mathrm{BE}}\,C_{\mathrm{COTS}} \implies N_{\mathrm{BE}} = \frac{C_{\mathrm{NRE}}}{C_{\mathrm{COTS}} - C_{\mathrm{bom}}}.
$$

Below $N_{\mathrm{BE}}$ (e.g., building a single one-off arm), buying COTS or reusing verified open-hardware modules saves substantial engineering time; across a multi-station teaching lab or consortium ($N_{\mathrm{arms}} \gg N_{\mathrm{BE}}$), amortized open-hardware builds deliver dramatic cost reductions alongside full firmware access to raw $1\ \mathrm{kHz}$ torque commands!

Crucially, synthetic `CU` BOM totals capture **hardware parts and prototyping setup only**. Commercial collaborative robots (cobots) certified for unguarded human–robot collaboration carry vast additional engineering and regulatory costs omitted entirely from hobby BOM spreadsheets: dual-channel safety-rated torque/speed monitoring (ISO 13849 PL d/e Safe Torque Off and Safely Limited Speed), formal ISO 10218-1/2 and ISO/TS 15066 biomechanical impact qualification, redundant safety encoders, EMC/safety laboratory testing, and multi-year product liability insurance.

## Fully worked example

Verify four open-hardware QDD mechanics and economics calculations matching our Module 14 practice bank:

1. **Amortized unit cost across lab batch sizes ($C_{\mathrm{bom}} = 820.0\ \mathrm{CU}$, $C_{\mathrm{NRE}} = 3600.0\ \mathrm{CU}$):**
   For a $20$-arm teaching laboratory:
   $$
   C_{\mathrm{unit}}(20) = 820.0 + \frac{3600.0}{20} = 820.0 + 180.0 = 1000.0\ \mathrm{CU/arm}.
   $$
   Scaling to a $60$-arm university consortium drops amortized cost to:
   $$
   C_{\mathrm{unit}}(60) = 820.0 + \frac{3600.0}{60} = 820.0 + 60.0 = 880.0\ \mathrm{CU/arm}.
   $$

2. **Output-reflected rotor inertia ($N = 8.00$, $J_m = 0.000250\ \mathrm{kg\cdot m^2}$):**
   $$
   J_{\mathrm{refl}} = (8.00)^2(0.000250) = 64.0(0.000250) = 0.0160\ \mathrm{kg\cdot m^2}.
   $$
   Compare directly with a $100:1$ harmonic drive on the same rotor: $J_{\mathrm{refl,HD}} = 100^2(0.000250) = 2.50\ \mathrm{kg\cdot m^2}$—a **$156.25\times$ higher** impact inertia!

3. **Custom open-hardware vs. COTS break-even volume ($C_{\mathrm{bom}} = 820.0\ \mathrm{CU}$, $C_{\mathrm{NRE}} = 6400.0\ \mathrm{CU}$, $C_{\mathrm{COTS}} = 2420.0\ \mathrm{CU}$):**
   Per-unit recurring savings equal $2420.0 - 820.0 = 1600.0\ \mathrm{CU}$, giving break-even batch size:
   $$
   N_{\mathrm{BE}} = \frac{6400.0}{2420.0 - 820.0} = 4.00\ \text{arms}.
   $$

4. **Proprioceptive sensing trade-off:**
   Removing a $200\text{–}350\ \mathrm{CU}$ wrist F/T sensor trims BOM significantly and eliminates strain-gauge overload fragility during impacts, while accepting a $\sim 0.3\text{–}1.0\ \mathrm{N}$ gearbox-friction force resolution floor suitable for moderate assembly tasks (whereas sub-$0.1\ \mathrm{N}$ precision polishing still requires a wrist F/T cell).

## Regimes and model breakdown

Three boundaries frame QDD hardware economics honestly:
- **Thermal saturation under heavy static payloads:** Because QDD holding heat scales as $(\tau / (N K_m))^2$, prolonged horizontal holding of heavy tools without gravity-balancing springs or active cooling rapidly overheats windings.
- **Single-stage planetary backlash:** Low-cost spur planetary gears exhibit $0.1^\circ\text{–}0.4^\circ$ backlash; dual-encoder (motor + output) sensing or precision ground helical stages are needed for sub-millimeter repeatability.
- **Strict non-operational safety exclusion:** Synthetic `CU` BOM totals NEVER represent commercial ISO 10218 / ISO/TS 15066 cobot certification budgets or authorize physical actuation near human operators.

All compliant-manipulation models, datasets, QDD BOM figures, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
