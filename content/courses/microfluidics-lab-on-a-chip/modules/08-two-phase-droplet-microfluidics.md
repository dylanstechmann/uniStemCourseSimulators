# Two-Phase Droplet Microfluidics: Capillary Number, T-Junctions & Flow-Focusing

## Learning aims

Instead of running one continuous single-phase assay per channel, **droplet microfluidics** partitions an aqueous dispersed phase into thousands of monodisperse picoliter-to-nanoliter microreactors carried inside an immiscible continuous oil phase. Each droplet isolates cells, DNA templates, or enzymes without Taylor-Aris cross-contamination between reactors. This lesson introduces the Capillary number $Ca$ governing breakup physics, classifies squeezing, dripping, and jetting regimes, derives Garstecki's T-junction plug-length scaling law and generation frequency, analyzes flow-focusing junctions, and examines surfactant stabilization and Bretherton lubrication drag.

## Dimensionless governance: Capillary number and breakup regimes

When an aqueous dispersed phase (viscosity $\mu_d$, flow rate $Q_d$) meets an immiscible continuous carrier oil (viscosity $\mu_c$, flow rate $Q_c$, mean velocity $U_c$) across an interface with interfacial tension $\gamma$, droplet formation reflects the competition between viscous shear stress $\sim \mu_c U_c / w$ stretching the emerging thread and capillary Laplace pressure $\sim \gamma / w$ resisting deformation. Their ratio is the **Capillary number**:

$$
Ca = \frac{\mu_c U_c}{\gamma}.
$$

Together with the dispersed-to-continuous flow-rate ratio $\phi_Q = Q_d / Q_c$ and viscosity ratio $\lambda_\mu = \mu_d / \mu_c$, the Capillary number divides droplet generation into three canonical regimes:

1. **Squeezing regime ($Ca \lesssim 0.01$):** Interfacial tension dominates viscous shear. The emerging aqueous finger expands until it nearly blocks the entire main channel cross-section. The continuous oil phase cannot bypass the obstruction easily, so upstream oil pressure builds up across the plug until it physically squeezes the aqueous neck to pinch-off. Droplet size depends almost entirely on channel geometry and flow-rate ratio $Q_d / Q_c$, and is nearly insensitive to $Ca$ or viscosity!
2. **Dripping regime ($0.01 \lesssim Ca \lesssim 0.1$):** Viscous drag exerted by oil flowing past the emerging droplet rivals interfacial tension, shearing droplets off before they completely obstruct the channel. Droplet diameter shrinks with increasing $Ca$ (roughly $d_d / w \propto Ca^{-1/3}$ to $Ca^{-1}$ depending on confinement).
3. **Jetting regime ($Ca \gtrsim 0.1$ or high Weber number $We_d = \rho_d U_d^2 w / \gamma \gtrsim 1$):** Viscous drag or dispersed-phase inertia stretches a long liquid jet downstream of the junction; breakup occurs far downstream via Rayleigh-Plateau capillary instability, producing smaller but less monodisperse droplets.

## Derivation: Garstecki T-junction squeezing model and droplet frequency

Consider a confined T-junction where a side inlet of width $w_{\mathrm{in}}$ injects aqueous dispersed phase at $Q_d$ perpendicularly into a rectangular main channel of width $w$ and height $h$ carrying continuous oil at $Q_c$ ($Ca \ll 0.01$).

**Stage 1 (Filling):** The aqueous tip grows across the main channel until it nearly fills width $w$, forming an initial plug length approximately equal to the main channel width ($L_0 \approx w$).

**Stage 2 (Squeezing / neck thinning):** Once the tip blocks the main channel, the continuous oil pushes the aqueous neck of thickness $d_{\mathrm{neck}} \approx w_{\mathrm{in}}$ downstream at an average squeezing rate $u_{\mathrm{squeeze}} \approx Q_c / (wh)$. The time required to pinch through the neck is therefore

$$
t_{\mathrm{squeeze}} \approx \frac{d_{\mathrm{neck}}}{u_{\mathrm{squeeze}}} \propto \frac{w_{\mathrm{in}} w h}{Q_c}.
$$

During this squeezing interval $t_{\mathrm{squeeze}}$, the dispersed phase continues entering the growing plug at rate $Q_d$, adding extra volume $\Delta V = Q_d t_{\mathrm{squeeze}}$ and elongating the plug along the channel axis by $\Delta L = \Delta V / (wh)$:

$$
\Delta L = \frac{Q_d t_{\mathrm{squeeze}}}{wh} = \alpha\, w\,\frac{Q_d}{Q_c},
$$

where $\alpha \sim O(1)$ is a dimensionless geometric constant set by the junction ratio $w_{\mathrm{in}}/w$ and corner rounding. Adding the initial filling length $w$ gives **Garstecki's squeezing-regime scaling law**:

$$
\frac{L_d}{w} = 1 + \alpha\,\frac{Q_d}{Q_c} \qquad (Ca \lesssim 0.01).
$$

For a pancake-confined plug filling cross-section $wh$ (neglecting small rounded end-cap corrections in the first-order bookkeeping model), the droplet volume and generation frequency follow directly from volume conservation:

$$
V_d \approx L_d w h, \qquad f_d = \frac{Q_d}{V_d} = \frac{Q_d}{w^2 h \left(1 + \alpha\,Q_d / Q_c\right)}.
$$

Check the two asymptotic limits of generation frequency $f_d$:
- When $Q_d \ll Q_c$, $L_d \approx w$ is constant and $f_d \approx Q_d / (w^2 h)$ rises linearly with $Q_d$.
- When $Q_d \gg Q_c$, droplets elongate proportionally to $Q_d / Q_c$ and frequency saturates toward $f_{\max} \approx Q_c / (\alpha w^2 h)$.

In **planar flow-focusing junctions**, two symmetric side oil streams squeeze a central aqueous stream through a narrow orifice of width $w_{\mathrm{or}}$. Because the dispersed stream does not contact the hydrophobic outer channel walls, flow-focusing tolerates higher throughput and generates droplets smaller than the main channel width, with confined squeezing volumes scaling similarly as $V_d / (w_{\mathrm{or}}^2 h) \approx \beta_0 + \beta_1 (Q_d / Q_c)$.

## Surfactants and Bretherton lubrication resistance

Clean oil-water droplets coalesce instantly upon contact in collection chambers. Fluorinated or hydrocarbon surfactants lower $\gamma$ and form steric barriers that prevent coalescence during incubation. Moreover, each moving droplet rides on a thin continuous-phase lubricating film of thickness $b_{\mathrm{film}}$ given by **Bretherton's scaling**:

$$
\frac{b_{\mathrm{film}}}{h/2} \propto Ca^{2/3} \qquad (Ca \ll 1).
$$

This thin film keeps the aqueous phase from wetting hydrophobic channel walls, but adds an extra hydrodynamic pressure drop per droplet $\Delta P_{\mathrm{drop}} \propto (\gamma / h)\,Ca^{2/3}$. A long train of $N_{\mathrm{drop}}$ plugs therefore increases the downstream hydraulic resistance—a nonlinear feedback loop that can couple parallel droplet generators unless isolated by high-resistance inlet ballast channels!

## Fully worked example

Analyze **run D3** from Lab Table 2 (`labs/droplet-tjunction-scaling-synthetic.csv`): a synthetic T-junction with main channel width $w = 100\ \mu\mathrm{m}$, height $h = 50\ \mu\mathrm{m}$, continuous mineral oil viscosity $\mu_c = 5.0 \times 10^{-3}\ \mathrm{Pa\cdot s}$, surfactant-stabilized interfacial tension $\gamma = 0.025\ \mathrm{N/m}$, geometric squeezing coefficient $\alpha = 1.20$, continuous flow rate $Q_c = 4.0\ \mu\mathrm{L/min}$, and dispersed aqueous flow rate $Q_d = 4.0\ \mu\mathrm{L/min}$.

1. **Continuous velocity and Capillary number:**
   $$
   Q_c = \frac{4.0 \times 10^{-9}\ \mathrm{m^3}}{60\ \mathrm{s}} = 6.667 \times 10^{-11}\ \mathrm{m^3/s}, \qquad U_c = \frac{Q_c}{wh} = \frac{6.667 \times 10^{-11}}{(1.0 \times 10^{-4})(5.0 \times 10^{-5})} = 0.01333\ \mathrm{m/s}.
   $$
   $$
   Ca = \frac{\mu_c U_c}{\gamma} = \frac{(5.0 \times 10^{-3})(0.01333)}{0.025} = 2.667 \times 10^{-3} \ll 0.01.
   $$
   The junction operates cleanly in the squeezing regime!

2. **Plug length, droplet volume, and generation frequency:** With $Q_d / Q_c = 1.0$:
   $$
   L_d = w\left(1 + \alpha \frac{Q_d}{Q_c}\right) = 100\ \mu\mathrm{m} \times (1 + 1.20 \times 1.0) = 220.0\ \mu\mathrm{m}.
   $$
   Using the rectangular plug volume approximation:
   $$
   V_d = L_d w h = (2.20 \times 10^{-4})(1.0 \times 10^{-4})(5.0 \times 10^{-5}) = 1.10 \times 10^{-12}\ \mathrm{m^3} = 1.10 \times 10^{-3}\ \mu\mathrm{L}.
   $$
   The generation frequency is
   $$
   f_d = \frac{Q_d}{V_d} = \frac{6.667 \times 10^{-11}\ \mathrm{m^3/s}}{1.10 \times 10^{-12}\ \mathrm{m^3}} = 60.61\ \mathrm{Hz}.
   $$

3. **Contrast with high-$Ca$ breakdown (run D6):** Increasing $Q_c$ to $180\ \mu\mathrm{L/min}$ ($Q_d = 36\ \mu\mathrm{L/min}$, $Q_d / Q_c = 0.20$) raises $U_c = 0.600\ \mathrm{m/s}$ and $Ca = 0.120 > 0.10$. The squeezing formula would falsely predict $L_d = 100(1 + 1.20 \times 0.20) = 124\ \mu\mathrm{m}$, whereas the dripping/jetting observation drops to $68.0\ \mu\mathrm{m}$ because viscous shear pinches droplets off long before channel blockage occurs.

## Regimes and model breakdown

Garstecki's linear scaling $L_d / w = 1 + \alpha(Q_d / Q_c)$ fails whenever: (i) $Ca \gtrsim 0.01\text{–}0.02$ (viscous shear enters dripping/jetting and shrinks droplets below the squeezing prediction); (ii) the channel walls are imperfectly hydrophobic (aqueous wetting onto the wall destroys droplet pinch-off and creates stratified co-flow); (iii) dynamic surfactant depletion at high generation frequencies ($f_d > 1\ \mathrm{kHz}$) raises dynamic interfacial tension above equilibrium $\gamma$; or (iv) high dispersed viscosity ($\lambda_\mu \gg 1$) delays neck breakup. Additionally, $V_d \approx L_d w h$ slightly overestimates true volume because real plugs have rounded end caps and corner gutters. All droplet examples are original synthetic educational models and do not constitute clinical single-cell or diagnostic emulsion specifications.
