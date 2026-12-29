# Two-Port S-Parameters, Power Waves, Reciprocity, Passivity & VNA SOLT Calibration

## Learning aims

In low-frequency circuits (`circuits-2`), two-port networks are neatly characterized by impedance ($Z$) or admittance ($Y$) matrices measured by placing an ideal open circuit ($I_2 = 0$) or ideal short circuit ($V_2 = 0$) across each terminal pair. Try applying that recipe to a $3\ \mathrm{GHz}$ GaAs low-noise amplifier or microwave bandpass filter: even a $2\ \mathrm{mm}$ connector lead presents $+j38\ \Omega$ of inductive reactance instead of a short, an open pin radiates fringing capacitance, and terminating a high-gain microwave transistor in an open or short routinely triggers violent self-oscillation! Above roughly $100\ \mathrm{MHz}$, RF engineers abandon terminal open/short measurements in favor of **Scattering Parameters ($S$-parameters)** defined in terms of incident and reflected traveling **power waves** terminated in stable matched $50\ \Omega$ ports. This module derives normalized power waves ($a_i, b_i$) and the two-port $S$-matrix, proves exact matrix tests for **Lorentz reciprocity** ($S_{12} = S_{21}$), **passivity** ($|S_{11}|^2 + |S_{21}|^2 \le 1$), and **losslessness** (unitarity $S^\dagger S = I$), evaluates terminated input reflection $\Gamma_{\mathrm{in}}$ through cascaded blocks (such as matched attenuator pads), and derives and inverts the **one-port vector network analyzer (VNA) SOLT three-term error box** ($e_{00}, e_{11}, e_{10}e_{01}$).

## Power waves and physical meaning of two-port scattering parameters

At port $i \in \{1, 2\}$ referenced to real characteristic impedance $Z_0$ (typically $50.0\ \Omega$), decompose total terminal voltage $V_i = V_i^+ + V_i^-$ and inward current $I_i = (V_i^+ - V_i^-)/Z_0$ into Kurokawa **normalized incident ($a_i$) and reflected ($b_i$) power waves** (having units of $\sqrt{\mathrm{W}}$):

$$
a_i = \frac{V_i + Z_0\,I_i}{2\sqrt{Z_0}} = \frac{V_i^+}{\sqrt{Z_0}}, \qquad b_i = \frac{V_i - Z_0\,I_i}{2\sqrt{Z_0}} = \frac{V_i^-}{\sqrt{Z_0}}.
$$

Check the time-averaged net real power entering port $i$:

$$
P_i = \frac{1}{2}\operatorname{Re}\!\left\{V_i\,I_i^*\right\} = \frac{1}{2}|a_i|^2 - \frac{1}{2}|b_i|^2 = P_{\mathrm{inc},i} - P_{\mathrm{ref},i}.
$$

Incident power is simply $\frac{1}{2}|a_i|^2$ and reflected power is $\frac{1}{2}|b_i|^2$ (for peak phasors; or $|a_i|^2$ and $|b_i|^2$ for RMS phasors). A linear two-port network relates outgoing waves $\mathbf{b}$ linearly to incoming waves $\mathbf{a}$ via the $2 \times 2$ **scattering matrix $\mathbf{S}$**:

$$
\begin{bmatrix} b_1 \\ b_2 \end{bmatrix} = \begin{bmatrix} S_{11} & S_{12} \\ S_{21} & S_{22} \end{bmatrix} \begin{bmatrix} a_1 \\ a_2 \end{bmatrix}.
$$

Each entry has an immediate benchtop measurement definition when the opposite port connects to a matched $Z_0$ termination ($a_2 = 0$ or $a_1 = 0$):
- **$S_{11} = b_1 / a_1\big|_{a_2=0}$:** Input port reflection coefficient with Port 2 matched.
- **$S_{21} = b_2 / a_1\big|_{a_2=0}$:** Forward transmission gain (or loss) from Port 1 to matched Port 2; delivered load power is $P_L = |S_{21}|^2 P_{\mathrm{inc}}$.
- **$S_{12} = b_1 / a_2\big|_{a_1=0}$:** Reverse isolation/transmission from Port 2 back to Port 1.
- **$S_{22} = b_2 / a_2\big|_{a_1=0}$:** Output port reflection coefficient with Port 1 matched.

## Derivation: reciprocity, passivity, terminated input reflection, and 1-port VNA SOLT error-box de-embedding

### 1. Reciprocity, passivity, and losslessness

Three independent fundamental properties constrain $\mathbf{S}$—never confuse them!
1. **Lorentz Reciprocity ($\mathbf{S}^T = \mathbf{S} \implies S_{21} = S_{12}$):** Any linear network built solely from isotropic passive dielectrics, conductors, resistors, capacitors, and inductors—even if geometrically asymmetric and heavily lossy—obeys $S_{21} = S_{12}$ strictly (note $S_{11} \neq S_{22}$ in general for asymmetric structures!). Breaking reciprocity requires an externally biased gyrotropic medium (magnetized ferrite isolators/circulators, where $|S_{21}| \approx 1$ while $|S_{12}| \approx 0$) or an active transistor amplifier.
2. **Passivity ($\mathbf{I} - \mathbf{S}^\dagger \mathbf{S} \succeq 0$):** A passive network cannot create net RF energy. Driving Port 1 alone with matched Port 2 ($a_2 = 0$) requires total outgoing power to be at most incident power, yielding the dissipated heat fraction:

$$
|S_{11}|^2 + |S_{21}|^2 \le 1, \qquad f_{\mathrm{diss}}\ (\%) = 100\left(1 - |S_{11}|^2 - |S_{21}|^2\right) \ge 0.
$$

3. **Losslessness (Unitarity $\mathbf{S}^\dagger \mathbf{S} = \mathbf{I}$):** When zero ohmic or dielectric dissipation occurs inside a passive two-port, equality holds strictly on every column and columns are orthogonal:

$$
|S_{11}|^2 + |S_{21}|^2 = 1, \qquad |S_{12}|^2 + |S_{22}|^2 = 1, \qquad S_{11}^* S_{12} + S_{21}^* S_{22} = 0.
$$

Thus measuring $|S_{11}|$ on a lossless filter fixes $|S_{21}| = \sqrt{1 - |S_{11}|^2}$ immediately!

### 2. Input reflection coefficient with an arbitrary load $\Gamma_L$ at Port 2

Connect an arbitrary mismatched load $\Gamma_L = a_2 / b_2$ to Port 2. Substituting $a_2 = \Gamma_L b_2$ into $b_2 = S_{21} a_1 + S_{22} a_2$ gives $b_2 = \frac{S_{21}}{1 - S_{22}\Gamma_L} a_1$. Inserting $a_2 = \Gamma_L b_2$ into $b_1 = S_{11} a_1 + S_{12} a_2$ produces the universal **loaded two-port input reflection equation**:

$$
\Gamma_{\mathrm{in}} \equiv \frac{b_1}{a_1} = S_{11} + \frac{S_{12}\,S_{21}\,\Gamma_L}{1 - S_{22}\,\Gamma_L}.
$$

Inspect the special case of a well-matched reciprocal resistive attenuator pad ($S_{11} = S_{22} = 0$, $S_{21} = S_{12} = 10^{-A_{\mathrm{dB}}/20}$): terminating Port 2 in ANY load $\Gamma_L$ yields $|\Gamma_{\mathrm{in}}| = |S_{21}|^2 |\Gamma_L|$! Because the wave suffers attenuation going forward to the load AND again coming back, **inserting an $A\ \mathrm{dB}$ matched pad improves return loss by $2A\ \mathrm{dB}$**! That is why RF engineers place $6\ \mathrm{dB}$ or $10\ \mathrm{dB}$ matched pads at the inputs of sensitive mixers and NanoVNA ports to tame bad VSWR reflections.

### 3. One-port VNA SOLT error-box model and exact de-embedding

A real vector network analyzer (VNA) never measures a device under test (DUT) $\Gamma_a$ directly—its internal directional bridge leaks forward signal straight into the reflected receiver (**directivity error $e_{00}$**), its test port re-reflects returning waves (**source match error $e_{11}$**), and its cables/receivers imprint frequency-dependent gain and phase (**reflection tracking error $e_{10} e_{01}$**). Representing the entire fixture between VNA receiver and calibrated reference plane as a linear error two-port yields the **1-port 3-term VNA error equation**:

$$
\Gamma_m = e_{00} + \frac{e_{10}\,e_{01}\,\Gamma_a}{1 - e_{11}\,\Gamma_a}.
$$

During **SOLT (Short–Open–Load–Thru)** 1-port calibration, attaching three precision standards with known reflections ($\Gamma_{\mathrm{load}} = 0$, $\Gamma_{\mathrm{short}} = -1$, $\Gamma_{\mathrm{open}} = +1$) provides three linear equations solving uniquely for $(e_{00}, e_{11}, e_{10}e_{01})$ at every frequency bin! (Immediately note that measuring the precision $50\ \Omega$ load gives $\Gamma_m(\text{load}) = e_{00}$ directly—the exact physical foundation of the Case Analysis verification check in Module 17!) Inverting the Möbius error equation recovers the true de-embedded DUT reflection $\Gamma_a$ from any raw measurement $\Gamma_m$:

$$
\Gamma_a = \frac{\Gamma_m - e_{00}}{e_{10}\,e_{01} + e_{11}\,(\Gamma_m - e_{00})}.
$$

Notice what happens if you calibrate at the end of a test cable and then attach an *uncalibrated* $10\ \mathrm{cm}$ adapter outside that reference plane: the uncalibrated adapter sits between the error box and the DUT, rotating measured phase by $-2\beta\ell_{\mathrm{adapter}}$ and attenuating reflection magnitude by $\exp(-2\alpha\ell_{\mathrm{adapter}})$ while adding its own connector mismatch!

## Fully worked example

Apply S-matrix unitarity, power transfer, attenuator termination, passive dissipation, and 1-port SOLT de-embedding across five bench calculations.

1. **Lossless reciprocal two-port unitarity ($|S_{11}| = 0.600$ vs. $0.280$):**
   - At $|S_{11}| = 0.600$:

$$
|S_{21}| = \sqrt{1 - |S_{11}|^2} = \sqrt{1 - (0.600)^2} = \sqrt{0.640} = 0.800.
$$

   - *(Compare tighter match $|S_{11}| = 0.280$: $|S_{21}| = \sqrt{1 - 0.0784} = \sqrt{0.9216} = 0.960$.)*

2. **Delivered load power from $|S_{21}| = 0.700$ ($P_{\mathrm{inc}} = 20.0\ \mathrm{W}$, matched Port 2):**

$$
P_L = |S_{21}|^2\,P_{\mathrm{inc}} = (0.700)^2 \times 20.0 = 0.490 \times 20.0 = 9.80\ \mathrm{W}.
$$

3. **Short-circuited $6.02\ \mathrm{dB}$ matched attenuator pad ($S_{11} = S_{22} = 0$, $|S_{21}| = |S_{12}| = 0.500$, $\Gamma_L = -1$):**

$$
|\Gamma_{\mathrm{in}}| = |S_{12}\,S_{21}\,\Gamma_L| = 0.500 \times 0.500 \times 1.00 = 0.250 \qquad (\mathrm{RL} = 12.04\ \mathrm{dB}).
$$

   Even with a dead short circuit on its output, the $6\ \mathrm{dB}$ pad presents a manageable $\mathrm{VSWR} = 1.667$ to the upstream source!

4. **Internal heat dissipation in a lossy passive filter ($|S_{11}| = 0.300$, $|S_{21}| = 0.800$):**

$$
f_{\mathrm{diss}} = 100\left(1 - 0.300^2 - 0.800^2\right) = 100(1 - 0.090 - 0.640) = 27.0\%.
$$

   While $9.0\%$ reflects and $64.0\%$ reaches Port 2, $27.0\%$ heats the filter cavity or substrate.

5. **One-port VNA SOLT de-embedding ($e_{00} = 0.040$, $e_{10}e_{01} = 0.900$, $e_{11} = 0.250$, raw $\Gamma_m = 0.440$):**

$$
\Gamma_a = \frac{0.440 - 0.040}{0.900 + 0.250\,(0.440 - 0.040)} = \frac{0.400}{0.900 + 0.100} = 0.400.
$$

   Removing the systematic error box corrects a $+10\%$ raw reflection error back to exact $\Gamma_a = 0.400$.

## Regimes, assumptions, and non-regulatory scope boundaries

Two-port VNA measurements generalize the 3-term 1-port model into the full **12-term SOLT error model** (6 forward terms + 6 reverse terms, adding load match $e_{22}$, transmission tracking $e_{10}e_{32}$, and crosstalk isolation $e_{30}$ via the Thru standard) or **TRL (Thru–Reflect–Line)** calibration for custom planar microstrip/waveguide fixtures where precision coaxial loads cannot attach directly. Remember that linear $S$-parameters assume small-signal operation: driving an amplifier or mixer into compression makes $S_{21}$ amplitude-dependent (requiring large-signal X-parameters or two-tone linearity tests, Module 10). All S-parameter and SOLT examples in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no NIST metrology traceability, FCC/ITU RF authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD regulatory EMC certification, PE design stamp, university academic credit, or HR credentialing**.
