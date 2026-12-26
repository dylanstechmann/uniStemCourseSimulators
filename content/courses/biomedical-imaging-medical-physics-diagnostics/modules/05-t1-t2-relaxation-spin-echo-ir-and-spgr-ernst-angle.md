# $T_1$/$T_2$/$T_2^*$ Relaxation, Spin-Echo, Inversion Recovery & Spoiled Gradient-Echo (SPGR) Ernst Angle

## Learning aims

If all water compartments inside a multi-vial MRI phantom differed only in proton density $\rho_H$, MRI would produce low-contrast grayscale images barely distinguishing agar concentrations or paramagnetic salt solutions. What transforms MRI into an extraordinarily versatile quantitative imaging modality is **programmable relaxation contrast**: by tuning just three sequence timing knobs—repetition time $\mathrm{TR}$, echo time $\mathrm{TE}$, and inversion time $\mathrm{TI}$ or excitation flip angle $\alpha$—the operator weights image brightness selectively by longitudinal spin-lattice relaxation $T_1$, irreversible transverse spin-spin decay $T_2$, or magnetic-susceptibility-sensitive $T_2^*$. This lesson solves the free-precession Bloch equations analytically, distinguishes irreversible $T_2$ from static-inhomogeneity $T_2'$ and composite $T_2^*$, derives the exact signal equations for spin-echo ($90^\circ\text{–}180^\circ$), inversion-recovery compartment nulling ($\mathrm{TI}_{\mathrm{null}} = T_1\ln 2$), and steady-state spoiled gradient-echo (SPGR) sequences, and optimizes SPGR flip angle through the **Ernst angle** $\alpha_E = \arccos(e^{-\mathrm{TR}/T_1})$.

All relaxation times, $\mathrm{CuSO_4}$-doped water vials, agar compartments, and multi-echo replicates in this module are strictly `synthetic-original` phantom models from an AI-assisted personal hobby and learning STEM project. The content is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic, making zero human imaging, patient care, or FDA 510(k) device claims.

## Microscopic origins of $T_1$, $T_2$, and $T_2^*$ relaxation in synthetic phantoms

In synthetic MRI calibration phantoms, operators tailor relaxation rates precisely by mixing distilled water with **agarose gel** (which restricts water mobility and shortens $T_2$ strongly) and dilute paramagnetic ions such as **copper sulfate ($\mathrm{CuSO_4}$) or nickel chloride ($\mathrm{NiCl_2}$)** (whose unpaired electron magnetic moments fluctuate thermally and shorten $T_1$ and $T_2$ predictably):

- **Longitudinal spin-lattice relaxation ($T_1$):** Describes how fast excited spins exchange thermal energy with their surrounding molecular lattice to restore $M_z \to M_0$. Only local fluctuating magnetic fields containing spectral power right at the Larmor frequency $\omega_0$ drive energy-exchanging spin flips.
- **Transverse spin-spin relaxation ($T_2$):** Describes how fast spins in the $x'$–$y'$ plane lose mutual phase coherence via irreversible random molecular collisions and zero-frequency local field fluctuations. Because every energy-exchanging $T_1$ event also disrupts transverse phase—while additional slow local-field fluctuations dephase spins without exchanging energy—condensed liquid and agar phantoms universally obey $T_2 \le T_1$ (with the fundamental quantum bound $T_2 \le 2 T_1$).
- **Reversible inhomogeneity dephasing ($T_2'$) and composite $T_2^*$:** Real magnets and phantom air-wall susceptibility interfaces produce static, time-invariant local field offsets $\Delta B_0(\mathbf{r})$ within each voxel. Isochromats in slightly stronger fields precess faster than neighbors in weaker fields, fanning out transverse phase rapidly across the voxel. Adding the static inhomogeneity rate $1 / T_2'$ to intrinsic irreversible rate $1 / T_2$ yields the **effective gradient-echo decay constant** $T_2^*$:

$$
\frac{1}{T_2^*} = \frac{1}{T_2} + \frac{1}{T_2'} \implies T_2^* \le T_2 \le T_1.
$$

Crucially, because static $\Delta B_0(\mathbf{r})$ stays constant over a few tens of milliseconds, the phase fan caused by $T_2'$ is **coherent and reversible**—a $180^\circ$ RF pulse applied at $t = \mathrm{TE}/2$ flips the phase fan over like runners reversing on a track, refocusing static inhomogeneity cleanly at $t = \mathrm{TE}$ into a **Hahn spin echo** whose amplitude depends solely on irreversible $T_2$!

## Derivation: spin-echo, inversion recovery, and SPGR Ernst-angle equations

Between short RF pulses ($B_1 = 0$), the on-resonance rotating-frame Bloch equations decouple completely into two independent first-order linear ordinary differential equations for longitudinal magnetization $M_z(t)$ and complex transverse magnetization $M_\perp(t) = M_{x'}(t) + i M_{y'}(t)$:

$$
\frac{dM_z}{dt} = -\frac{M_z - M_0}{T_1}, \qquad \frac{dM_\perp}{dt} = -\frac{M_\perp}{T_2} \quad (\text{or } T_2^* \text{ for unrefocused FID}).
$$

Integrating from initial post-pulse state $(M_z(0^+), M_\perp(0^+))$ yields exact exponential relaxation:

$$
M_z(t) = M_0\bigl(1 - e^{-t/T_1}\bigr) + M_z(0^+)\,e^{-t/T_1}, \qquad M_\perp(t) = M_\perp(0^+)\,e^{-t/T_2}.
$$

Now apply these two exact solutions to the three workhorse quantitative phantom pulse sequences:

1. **Spin-Echo ($90^\circ$–$\mathrm{TE}/2$–$180^\circ$–$\mathrm{TE}/2$ repeated every $\mathrm{TR}$):**
   Immediately after the $90^\circ$ excitation pulse, $M_z(0^+) = 0$ and all longitudinal magnetization from the end of the previous repetition transfers into the transverse plane. Assuming $\mathrm{TR} \gg \mathrm{TE}$, longitudinal magnetization recovers from zero over duration $\mathrm{TR}$ to $M_z(\mathrm{TR}^-) = M_0(1 - e^{-\mathrm{TR}/T_1})$. At the echo time $\mathrm{TE}$, the $180^\circ$ pulse has refocused static $T_2'$ dephasing, leaving pure irreversible $T_2$ attenuation:
   $$
   S_{\mathrm{SE}}(\mathrm{TR}, \mathrm{TE}) = S_0\left(1 - e^{-\mathrm{TR}/T_1}\right)e^{-\mathrm{TE}/T_2}.
   $$
   Inspect the contrast limits directly: choosing **short $\mathrm{TR}$ and short $\mathrm{TE}$** produces **$T_1$-weighted** contrast (short-$T_1$ vials recover fast and appear bright); choosing **long $\mathrm{TR}$ and long $\mathrm{TE}$** lets $1 - e^{-\mathrm{TR}/T_1} \to 1$ and produces **$T_2$-weighted** contrast (long-$T_2$ liquid water stays bright while short-$T_2$ dense agar fades); choosing **long $\mathrm{TR}$ and very short $\mathrm{TE}$** isolates pure **proton-density ($\rho_H$) weighting**.

2. **Inversion Recovery ($180^\circ$–$\mathrm{TI}$–$90^\circ$ readout):**
   Starting from full equilibrium $M_z(0^-) = M_0$ ($\mathrm{TR} \gg T_1$), an initial $180^\circ$ inversion pulse sets $M_z(0^+) = -M_0$. Substituting $M_z(0^+) = -M_0$ into the $T_1$ solution tracks recovery across zero toward $+M_0$:
   $$
   M_z(\mathrm{TI}) = M_0\left(1 - 2\,e^{-\mathrm{TI}/T_1}\right).
   $$
   Setting $M_z(\mathrm{TI}_{\mathrm{null}}) = 0$ determines the exact **compartment nulling inversion time**:
   $$
   1 - 2\,e^{-\mathrm{TI}_{\mathrm{null}}/T_1} = 0 \implies \mathrm{TI}_{\mathrm{null}} = T_1\ln 2 \approx 0.69315\,T_1.
   $$
   By choosing $\mathrm{TI} = T_{1,\mathrm{bg}}\ln 2$, an operator can completely suppress a background phantom gel (for example, mineral-oil or pure-water background) so embedded target vials stand out starkly!

3. **Spoiled Gradient-Echo (SPGR / FLASH) steady state and Ernst angle:**
   Fast 3D phantom acquisitions repeat a small flip-angle RF pulse $\alpha$ every short $\mathrm{TR} \ll T_1$ while applying gradient and RF phase spoiling before each pulse so residual transverse coherence vanishes ($M_\perp(\mathrm{TR}^-) = 0$). In dynamic steady state, longitudinal magnetization just before every pulse equals the same constant $M_{z,\mathrm{ss}}$. Each $\alpha$-pulse leaves $M_z(0^+) = M_{z,\mathrm{ss}}\cos\alpha$ along $\hat{\mathbf{z}}'$ and creates transverse signal $M_\perp(0^+) = M_{z,\mathrm{ss}}\sin\alpha$. Enforcing periodic steady state $M_z(\mathrm{TR}^-) = M_{z,\mathrm{ss}}$ with $E_1 \equiv e^{-\mathrm{TR}/T_1}$ gives:
   $$
   M_{z,\mathrm{ss}} = M_0(1 - E_1) + M_{z,\mathrm{ss}}\,E_1\cos\alpha \implies M_{z,\mathrm{ss}} = \frac{M_0(1 - E_1)}{1 - E_1\cos\alpha}.
   $$
   Multiplying by $\sin\alpha$ (and $e^{-\mathrm{TE}/T_2^*}$ for finite $\mathrm{TE}$) gives the celebrated **SPGR steady-state signal equation**:
   $$
   S_{\mathrm{SPGR}}(\alpha) = S_0\,\frac{(1 - E_1)\sin\alpha}{1 - E_1\cos\alpha}\,e^{-\mathrm{TE}/T_2^*}, \qquad E_1 = e^{-\mathrm{TR}/T_1}.
   $$
   When $\mathrm{TR} \ll T_1$, driving $\alpha = 90^\circ$ wipes out $M_z$ every pulse and crushes steady-state signal! Differentiating $S_{\mathrm{SPGR}}(\alpha)$ with respect to $\alpha$ and setting $dS/d\alpha = 0$ gives:
   $$
   \cos\alpha\,(1 - E_1\cos\alpha) - E_1\sin^2\alpha = 0 \implies \cos\alpha_E = E_1 = e^{-\mathrm{TR}/T_1} \implies \alpha_E = \arccos\!\bigl(e^{-\mathrm{TR}/T_1}\bigr).
   $$
   At this **Ernst optimal flip angle** $\alpha_E$, since $\sin\alpha_E = \sqrt{1 - E_1^2}$, the maximum achievable SPGR signal simplifies elegantly (at $\mathrm{TE} \ll T_2^*$) to:
   $$
   S_{\mathrm{SPGR}}(\alpha_E) = S_0\,\sqrt{\frac{1 - E_1}{1 + E_1}}.
   $$
   Notice also the linear algebraic rearrangement we will deploy in the Module 13 virtual lab: dividing $S(\alpha)(1 - E_1\cos\alpha) = S_0(1 - E_1)\sin\alpha$ by $\sin\alpha$ isolates a straight line $S/\sin\alpha = E_1(S/\tan\alpha) + S_0(1 - E_1)$ for fast variable-flip-angle (VFA) $T_1$ mapping!

## Fully worked example

Evaluate five synthetic relaxation and pulse-sequence calibration exercises across doped agar and water phantom vials:

1. **Spin-echo contrast ($\mathrm{CuSO_4}$-agar vial: $T_1 = 800.0\ \mathrm{ms}$, $T_2 = 80.0\ \mathrm{ms}$, $S_0 = 100.0$):**
   With $\mathrm{TR} = 800.0\ \mathrm{ms}$ ($\mathrm{TR}/T_1 = 1.0$) and $\mathrm{TE} = 40.0\ \mathrm{ms}$ ($\mathrm{TE}/T_2 = 0.50$):
   $$
   S_{\mathrm{SE}} = 100.0\,(1 - e^{-1.0})\,e^{-0.50} = 100.0(0.63212)(0.60653) = 38.34\ \text{a.u.}
   $$
   Doubling both timings to $\mathrm{TR} = 1600.0\ \mathrm{ms}$ and $\mathrm{TE} = 80.0\ \mathrm{ms}$ gives $100.0(1 - e^{-2.0})e^{-1.0} = 31.81\ \text{a.u.}$—longer $\mathrm{TE}$ loses more $T_2$ signal than longer $\mathrm{TR}$ recovers.

2. **Inversion-recovery nulling time ($T_1 = 600.0\ \mathrm{ms}$, $\mathrm{TR} \gg T_1$):**
   $$
   \mathrm{TI}_{\mathrm{null}} = 600.0\ln(2) = 600.0(0.69315) = 415.9\ \mathrm{ms}.
   $$

3. **Composite gradient-echo $T_2^*$ ($T_2 = 100.0\ \mathrm{ms}$, $T_2' = 25.0\ \mathrm{ms}$):**
   $$
   \frac{1}{T_2^*} = \frac{1}{100.0} + \frac{1}{25.0} = 0.0500\ \mathrm{ms}^{-1} \implies T_2^* = 20.0\ \mathrm{ms}.
   $$
   Static field inhomogeneity accelerates transverse decay fivefold in a gradient echo unless refocused by a $180^\circ$ pulse!

4. **Multi-echo spin-echo $T_2$ decay curve ($S_0 = 100.0$, $T_2 = 50.0\ \mathrm{ms}$):**
   Sampling at $\mathrm{TE} = 0.0$, $50.0$, and $100.0\ \mathrm{ms}$ yields exact exponential means $100.0$, $100.0 e^{-1} = 36.79$, and $100.0 e^{-2} = 13.53\ \text{a.u.}$, dropping by $1/e$ every $50.0\ \mathrm{ms}$.

5. **SPGR Ernst angle and peak signal ($\mathrm{CuSO_4}$ water vial: $T_1 = 250.0\ \mathrm{ms}$, $\mathrm{TR} = 50.0\ \mathrm{ms}$, $S_0 = 100.0$, $\mathrm{TE} \ll T_2^*$):**
   Here $E_1 = e^{-50.0 / 250.0} = e^{-0.20} = 0.818731$, giving Ernst flip angle and peak steady-state signal:
   $$
   \alpha_E = \arccos(0.818731) = 0.6114\ \mathrm{rad} \quad (35.03^\circ),
   $$
   $$
   S_{\mathrm{SPGR}}(\alpha_E) = 100.0\sqrt{\frac{1 - 0.818731}{1 + 0.818731}} = 100.0\sqrt{\frac{0.181269}{1.818731}} = 31.57\ \text{a.u.}
   $$
   By contrast, pushing flip angle up to $80^\circ$ drops ideal SPGR signal by a third down to $20.81\ \text{a.u.}$!

## Regimes and model breakdown

Three realistic effects cause phantom scans to deviate from these single-compartment algebraic signal laws:

- **Imperfect RF phase spoiling at large flip angles:** If spoiler gradients and quadratic RF phase cycling fail to eliminate residual transverse magnetization before the next $\mathrm{TR}$, coherent stimulated echoes contaminate SPGR at large flip angles, elevating measured signal above the ideal curve (observed directly in Module 13 virtual-lab row `R6`).
- **Imperfect slice-profile flip angle and $B_1^+$ shading:** In 2D slice-selective SPGR, slice edges experience smaller flip angles than slice center, distorting variable-flip-angle $T_1$ fits unless corrected with an independent $B_1^+$ map.
- **Diffusion through internal gradients:** In porous glass-bead phantoms with strong local susceptibility gradients, molecular diffusion moves spins between differing $\Delta B_0$ sites during $\mathrm{TE}$, making part of the dephasing irreversible even to a $180^\circ$ spin-echo pulse.

All phantom relaxation curves and signal budgets in this lesson are `synthetic-original` doped-water and agar models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging or FDA 510(k) device claims.
