# Parenchymal Organ-Module Models II: Excitable Cardiac & Neural Tissue Constructs

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Excitable Tissue Function: Syncytial Conduction & Force Generation

For cardiac and neural constructs, cell survival alone is insufficient—electrical propagation and electromechanical coupling determine whether the tissue operates as a functional syncytium or an arrhythmogenic collection of isolated islands. Quantitatively, we track (i) **gap-junctional cable conduction velocity** $v_c$, (ii) **Hill-type active twitch stress** and passive scaffold load sharing, and (iii) **myelinated internodal cable length scaling** in engineered peripheral or central neural tracts.

## 2. Cable Conduction Velocity and Gap-Junctional Coupling

Consider a 1D continuous syncytial fiber of effective cell/fiber diameter $d$, effective intracellular axial resistivity $R_i$ (combining cytoplasmic resistance and Connexin-43 gap-junctional resistance $R_{\text{gj}}$), membrane specific capacitance $C_m$, and active depolarizing timescale $\tau_{\text{foot}}$ (governed by fast sodium-channel conductance $g_{\text{Na}}$). Dimensional analysis and cable theory yield the classic proportionality:

$$v_c = \sqrt{\frac{d}{4 R_i C_m \tau_{\text{act}}}} \propto \sqrt{\frac{d}{R_i C_m}}.$$

Look closely at the **scaling trap** when stem-cell-derived cardiomyocytes remain immature:
1. Immature cells often exhibit smaller cross-sectional diameter $d$ and dramatically reduced Connexin-43 plaque density, elevating effective axial resistivity $R_i$ by $4\text{–}10\times$.
2. If $R_i$ increases $9$-fold and $d$ shrinks by half, conduction velocity drops by $\sqrt{0.5 / 9} = 0.236$ ($>4\times$ slower!), increasing re-entrant wavelength mismatch ($\lambda_{\text{reentry}} = v_c \cdot ERP$, where $ERP$ is effective refractory period). If construct path length exceeds $\lambda_{\text{reentry}}$, self-sustaining spiral-wave arrhythmias become geometrically feasible.

## 3. Cardiac Active Twitch Stress and Scaffold Stiffness Penalty

In a myocardial construct co-cultured on a synthetic elastic scaffold of modulus $E_{\text{scaf}}$, myocytes generate peak active stress $\sigma_{\text{act}}$ along aligned sarcomeres (with alignment order parameter $S_{\text{align}} \in [0, 1]$ and Frank–Starling preload stretch sensitivity). If the construct works against an internal parallel scaffold of area fraction $\phi_s$ and modulus $E_{\text{scaf}}$, shortening strain $\varepsilon_{\text{short}}$ during a beat follows linear elastic load-sharing:

$$\varepsilon_{\text{short}} = \frac{\phi_m \sigma_{\text{act}} S_{\text{align}}}{\phi_m E_{\text{myo}} + \phi_s E_{\text{scaf}}},$$

where $\phi_m = 1 - \phi_s$ is myocyte area fraction and $E_{\text{myo}}$ is passive myocyte stiffness. Notice the **stiff-scaffold clamping effect**: if an unremodeled polymer scaffold has $E_{\text{scaf}} = 500\text{ kPa}$ while healthy myocardium is $E_{\text{myo}} = 15\text{ kPa}$, even fully aligned myocytes cannot shorten against the rigid frame, suppressing mechanical work output ($W \propto \sigma_{\text{act}} \varepsilon_{\text{short}}$).

## 4. Neural Cable Space Constant and Myelinated Saltatory Scaling

For an unmyelinated axon of radius $a$, axoplasmic resistivity $R_a$, and specific membrane resistance $R_m$, the passive **electrotonic space constant** $\lambda_m$ and **membrane time constant** $\tau_m$ are:

$$\lambda_m = \sqrt{\frac{a R_m}{2 R_a}}, \qquad \tau_m = R_m C_m.$$

Because unmyelinated conduction velocity scales only as $v_{\text{unmyel}} \propto \sqrt{a}$, achieving rapid conduction across centimeter-scale neural bridges without prohibitive axon diameters requires **Schwann-cell or oligodendrocyte myelination**. Adding $N_L$ compact myelin wraps increases effective membrane resistance roughly as $N_L R_m$ and cuts internodal capacitance to $C_m / N_L$, preserving $\tau_m$ while expanding $\lambda_m \propto \sqrt{N_L}$ and shifting conduction velocity from $\sqrt{a}$ to **linear scaling with outer fiber diameter** ($v_{\text{myel}} \propto D_{\text{fiber}}$ when optimal $g$-ratio $d_{\text{axon}} / D_{\text{fiber}} \approx 0.60\text{–}0.75$ holds).

## 5. Worked Example: Syncytial Wavelength, Stiffness Clamping, and Axon Space Constant

1. **Conduction and re-entry wavelength:** A mature synthetic cardiac fiber has $v_{c,0} = 40.0\text{ cm/s}$ ($0.400\text{ m/s}$) and $ERP = 0.200\text{ s}$, giving $\lambda_{\text{reentry},0} = 8.00\text{ cm}$. An immature construct with identical $d$ and $C_m$ but $4.00\times$ higher axial resistivity $R_i$ slows to $v_c = 40.0 / \sqrt{4.00} = 20.0\text{ cm/s}$, halving the re-entry wavelength to $4.00\text{ cm}$.
2. **Twitch shortening strain:** Suppose $\phi_m = 0.80$, $E_{\text{myo}} = 15.0\text{ kPa}$, $\sigma_{\text{act}} = 24.0\text{ kPa}$, and $S_{\text{align}} = 0.75$. On a matched soft matrix ($\phi_s = 0.20, E_{\text{scaf}} = 20.0\text{ kPa}$):
   $$\varepsilon_{\text{short}} = \frac{0.80 \times 24.0 \times 0.75}{0.80(15.0) + 0.20(20.0)} = \frac{14.40}{12.00 + 4.00} = 0.900\text{ (normalized linear estimate; clamped only by large-strain limits)}.$$
   On a rigid scaffold ($E_{\text{scaf}} = 500\text{ kPa}$), denominator rises to $12.00 + 100.0 = 112.0\text{ kPa}$, collapsing shortening to $14.40 / 112.0 = 0.1286$ ($7\times$ reduction!).
3. **Unmyelinated neural space constant:** For an axon with $a = 2.00\ \mu\text{m}$ ($2.00 \times 10^{-4}\text{ cm}$), $R_m = 2000\ \Omega\cdot\text{cm}^2$, and $R_a = 100\ \Omega\cdot\text{cm}$:
   $$\lambda_m = \sqrt{\frac{2.00 \times 10^{-4} \times 2000}{2 \times 100}} = \sqrt{0.0020} = 0.04472\text{ cm} = 447.2\ \mu\text{m}.$$

## 6. Model Boundaries

1D cable scaling omits 2D/3D anisotropic fiber curvature, source–sink current mismatch at tissue–scaffold boundaries, Hill force–velocity dependence during active contraction, and discrete nodal ion-channel densities in saltatory conduction. No clinical pacing, arrhythmia therapy, or nerve-repair protocol is implied.
