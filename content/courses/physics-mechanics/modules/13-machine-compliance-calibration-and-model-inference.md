# Machine compliance, calibration and model inference

## Learning objectives

1. Separate baseline displacement, machine compliance and specimen elongation in a stated series model.
2. Convert a corrected specimen stiffness to a geometry-defined modulus.
3. Compare orientation claims using independent calibration and explicit uncertainty limits.

## The observed displacement has a model

In a uniaxial mechanical test, an actuator or crosshead moves while both the testing frame (load cell, fixtures, grips) and the specimen deform. In a synthetic quasistatic linear **series** model, the testing machine and the specimen transmit the same axial force $F$ while their elongations add onto any additive reporting offset $d_0$:

$$
d_{\mathrm{rep}}(F) = d_0 + \Delta x_{\mathrm{machine}}(F) + \Delta x_{\mathrm{specimen}}(F) = d_0 + C_m F + \frac{F}{k_s} = d_0 + \left(C_m + \frac{1}{k_s}\right) F,
$$

where $C_m$ ($\mathrm{m/N}$) is the **machine compliance** and $k_s$ ($\mathrm{N/m}$) is the **specimen stiffness** (with specimen compliance $C_s = 1/k_s$). Because the elements act in series, **compliances add** ($C_{\mathrm{total}} = C_m + C_s$), whereas stiffnesses combine reciprocally ($k_{\mathrm{app}}^{-1} = k_m^{-1} + k_s^{-1}$); never add series stiffnesses as if they were parallel springs.

Take synthetic parameters $k_s = 1{,}000\,\mathrm{N/m}$ ($C_s = 0.0010\,\mathrm{m/N}$), $C_m = 0.0010\,\mathrm{m/N}$, and $d_0 = 0.0020\,\mathrm{m}$ ($2.00\,\mathrm{mm}$). At axial load $F = 0.30\,\mathrm{N}$:

$$
\begin{aligned}
\Delta x_{\mathrm{machine}} &= C_m F = (0.0010\,\mathrm{m/N})(0.30\,\mathrm{N}) = 0.00030\,\mathrm{m} = 0.30\,\mathrm{mm}, \\
\Delta x_{\mathrm{specimen}} &= \frac{F}{k_s} = \frac{0.30\,\mathrm{N}}{1{,}000\,\mathrm{N/m}} = 0.00030\,\mathrm{m} = 0.30\,\mathrm{mm}, \\
d_{\mathrm{rep}} &= 0.0020\,\mathrm{m} + 0.00030\,\mathrm{m} + 0.00030\,\mathrm{m} = 0.00260\,\mathrm{m} = 2.60\,\mathrm{mm}.
\end{aligned}
$$

Subtracting only the zero-load offset $d_0 = 2.00\,\mathrm{mm}$ leaves $0.60\,\mathrm{mm}$ — the sum of both physical deformations — rather than the $0.30\,\mathrm{mm}$ specimen elongation alone.

## Intercept and slope answer different questions

A zero-load observation constrains the intercept $d_0$ in this stipulated model. The slope of reported displacement versus force is the total series compliance $C_{\mathrm{total}}$, whose reciprocal is the **apparent stiffness** $k_{\mathrm{app}}$:

$$
C_{\mathrm{total}} = \frac{d(d_{\mathrm{rep}})}{dF} = C_m + \frac{1}{k_s} = 0.0010 + 0.0010 = 0.0020\,\mathrm{m/N}, \qquad k_{\mathrm{app}} = \frac{1}{C_{\mathrm{total}}} = 500\,\mathrm{N/m}.
$$

Zeroing (taring) the displacement channel shifts $d_0$ without changing the slope $C_{\mathrm{total}}$, so origin calibration alone never removes series-compliance bias.

To identify $C_m$, test an independently characterized reference specimen with known compliance $C_{\mathrm{ref}}$, yielding measured reference slope $C_{\mathrm{obs,ref}} = C_m + C_{\mathrm{ref}}$:

$$
C_m = C_{\mathrm{obs,ref}} - C_{\mathrm{ref}}, \qquad C_s = C_{\mathrm{total}} - C_m, \qquad k_s = \frac{1}{C_{\mathrm{total}} - C_m} \quad (C_{\mathrm{total}} > C_m).
$$

The virtual lab stipulates an ideal rigid reference ($C_{\mathrm{ref}} = 0$), so $C_{\mathrm{obs,ref}} = C_m$; any finite real reference requires subtracting its own known $C_{\mathrm{ref}}$. Calling a metal bar "stiff" does not justify setting $C_{\mathrm{ref}} = 0$ at arbitrary accuracy.

In the synthetic example, a reference slope $C_m = 0.0010\,\mathrm{m/N}$ gives $C_s = 0.0020 - 0.0010 = 0.0010\,\mathrm{m/N}$, $k_s = 1{,}000\,\mathrm{N/m}$, and gauge elongation $\Delta x_{\mathrm{specimen}} = d_{\mathrm{rep}} - d_0 - C_m F = 0.30\,\mathrm{mm}$ at $F = 0.30\,\mathrm{N}$. Crucially, passive linear elasticity requires $C_s = C_{\mathrm{total}} - C_m > 0$: obtaining $C_{\mathrm{total}} - C_m \le 0$ does not imply a negative specimen stiffness, but instead signals inconsistent calibration, nonlinear drift, or model breakdown.

## Geometry converts stiffness to modulus

For a uniform bar of stipulated initial gauge length $L_0 = 0.020\,\mathrm{m}$ and cross-sectional area $A_0 = 1.0 \times 10^{-6}\,\mathrm{m^2}$, converting corrected versus apparent stiffness into engineering Young's modulus ($E = k L_0 / A_0$) yields

$$
\begin{aligned}
E_{\mathrm{corr}} &= \frac{k_s L_0}{A_0} = \frac{(1{,}000\,\mathrm{N/m})(0.020\,\mathrm{m})}{1.0 \times 10^{-6}\,\mathrm{m^2}} = 20 \times 10^6\,\mathrm{Pa} = 20\,\mathrm{MPa}, \\
E_{\mathrm{app}} &= \frac{k_{\mathrm{app}} L_0}{A_0} = \frac{(500\,\mathrm{N/m})(0.020\,\mathrm{m})}{1.0 \times 10^{-6}\,\mathrm{m^2}} = 10 \times 10^6\,\mathrm{Pa} = 10\,\mathrm{MPa}, \\
\varepsilon_s &= \frac{\Delta x_{\mathrm{specimen}}}{L_0} = \frac{0.00030\,\mathrm{m}}{0.020\,\mathrm{m}} = 0.015 \quad (1.5\%).
\end{aligned}
$$

The factor-of-two gap between $10\,\mathrm{MPa}$ and $20\,\mathrm{MPa}$ arises solely from uncorrected machine compliance, not from a change in the specimen. Even after compliance correction, any error or convention mismatch in $A_0$ or $L_0$ propagates directly into $E$, and $E = k_s L_0 / A_0$ remains strictly a uniform uniaxial linear-interval summary rather than a full multiaxial constitutive characterization.

## Directional differences can survive correction

The synthetic virtual lab supplies two orientations ($A$ and $B$) of an invented linear specimen sharing $L_0 = 20\,\mathrm{mm} = 0.020\,\mathrm{m}$ and $A_0 = 1\,\mathrm{mm^2} = 1.0 \times 10^{-6}\,\mathrm{m^2}$, with true stiffnesses $k_A = 2{,}000\,\mathrm{N/m}$ ($E_A = 40\,\mathrm{MPa}$) and $k_B = 1{,}000\,\mathrm{N/m}$ ($E_B = 20\,\mathrm{MPa}$), tested on a frame with shared compliance $C_m = 0.00050\,\mathrm{m/N}$ ($0.50\,\mathrm{mm/N}$). Comparing raw total compliances and corrected compliances:

$$
\begin{aligned}
C_{\mathrm{tot},A} &= C_m + \frac{1}{k_A} = 0.50 + 0.50 = 1.00\,\mathrm{mm/N}, \qquad C_{\mathrm{tot},B} = C_m + \frac{1}{k_B} = 0.50 + 1.00 = 1.50\,\mathrm{mm/N}, \\
\frac{k_{\mathrm{app},A}}{k_{\mathrm{app},B}} &= \frac{C_{\mathrm{tot},B}}{C_{\mathrm{tot},A}} = \frac{1.50}{1.00} = 1.50, \qquad \frac{k_A}{k_B} = \frac{C_{\mathrm{tot},B} - C_m}{C_{\mathrm{tot},A} - C_m} = \frac{1.00}{0.50} = 2.00.
\end{aligned}
$$

The shared machine compliance compresses the apparent stiffness ratio from $2.0$ down to $1.5$, yet subtracting $C_m$ recovers the true $2:1$ directional contrast rather than erasing it. A genuine anisotropic difference and a systematic measurement bias can coexist; neither "all instrument error" nor "all material behavior" follows from raw slopes without independent calibration. In real tissues, fiber recruitment, nonlinearity, strain-rate sensitivity, and grip boundary conditions can further complicate orientation comparisons.

## Inference can be sensitive

Because $k_s = (C_{\mathrm{total}} - C_m)^{-1}$ inverts a difference of fitted slopes, uncertainty amplifies sharply whenever the specimen is much stiffer than the frame ($C_s \ll C_m$). Differentiating $k_s$ with respect to an error $\delta C_s = \delta(C_{\mathrm{total}} - C_m)$ gives the relative-sensitivity magnification factor:

$$
\frac{\delta k_s}{k_s} = -\frac{\delta C_s}{C_s} = -\left(1 + \frac{C_m}{C_s}\right)\frac{\delta C_s}{C_{\mathrm{total}}} = -(1 + k_s C_m)\,\frac{\delta C_s}{C_{\mathrm{total}}}.
$$

When $C_m \gg C_s$ ($k_s C_m \gg 1$), a small fractional error in total or reference slope produces a large fractional error in inferred $k_s$. A visually straight $d_{\mathrm{rep}}(F)$ plot does not guarantee precise specimen stiffness, because the same total slope $C_{\mathrm{total}}$ can be partitioned in many ways between $C_m$ and $C_s$.

Limiting cases check the series formula cleanly:

$$
\begin{aligned}
\lim_{k_s \to \infty} k_{\mathrm{app}} &= \lim_{k_s \to \infty} \frac{1}{C_m + 1/k_s} = \frac{1}{C_m}, \\
\lim_{C_m \to 0} k_{\mathrm{app}} &= \lim_{C_m \to 0} \frac{1}{C_m + 1/k_s} = k_s.
\end{aligned}
$$

Doubling $k_s$ at fixed $C_m$ halves only the specimen term $F/k_s$, not the total reported displacement. Furthermore, offsets $d_0$ can drift across runs, and a scalar linear calibration cannot eliminate grip slip, force-channel gain error, cross-sectional measurement bias, or nonlinear frame deformation.

## Evidence for the preserved case

The preserved tendon self-assessment case asks for specimen orientation, geometry, hydration, temperature, strain rate, and modulus definition. The synthetic lab addresses only a narrow subset: fixed geometry, assigned orientation, and a declared linear machine/reference series model. It does not validate an actual tendon measurement or prove that a directional apparent modulus has one universal cause.

Rigorous reporting separates what was stipulated independently (geometry, reference compliance) from what was fitted to observations (intercepts, slopes). Reporting extra decimal places cannot compensate for missing calibration or specimen metadata; these inference rules link the earlier force, energy, and constitutive models to experimental observation.

## Worked example

**Problem.** For $d_0 = 0.0020\,\mathrm{m}$, $C_m = 0.0010\,\mathrm{m/N}$, $k_s = 1{,}000\,\mathrm{N/m}$, $L_0 = 0.020\,\mathrm{m}$, and $A_0 = 1.0 \times 10^{-6}\,\mathrm{m^2}$ at $F = 0.30\,\mathrm{N}$, compute $d_{\mathrm{rep}}$, $C_{\mathrm{total}}$, $k_{\mathrm{app}}$, corrected $k_s$, $E_{\mathrm{corr}}$, and $E_{\mathrm{app}}$, and verify how the lab's $C_m = 0.00050\,\mathrm{m/N}$ affects the $2:1$ orientation pair.

**Step 1 (forward displacement ledger).** At $F = 0.30\,\mathrm{N}$, add offset $2.00\,\mathrm{mm}$, machine deformation $0.30\,\mathrm{mm}$, and specimen elongation $0.30\,\mathrm{mm}$ to obtain $d_{\mathrm{rep}} = 2.60\,\mathrm{mm}$.

**Step 2 (slope subtraction and modulus conversion).** Fit total compliance $C_{\mathrm{total}} = 0.0020\,\mathrm{m/N}$ ($k_{\mathrm{app}} = 500\,\mathrm{N/m}$) independently of $d_0$, subtract $C_m = 0.0010\,\mathrm{m/N}$ to recover $C_s = 0.0010\,\mathrm{m/N}$ and $k_s = 1{,}000\,\mathrm{N/m}$, and multiply by $L_0/A_0 = 2.0 \times 10^4\,\mathrm{m^{-1}}$ to obtain $E_{\mathrm{corr}} = 20\,\mathrm{MPa}$ versus $E_{\mathrm{app}} = 10\,\mathrm{MPa}$.

**Step 3 (orientation ratio recovery).** In the synthetic lab pair ($C_{\mathrm{tot},A} = 1.00\,\mathrm{mm/N}$, $C_{\mathrm{tot},B} = 1.50\,\mathrm{mm/N}$, $C_m = 0.50\,\mathrm{mm/N}$), subtracting $C_m$ recovers $k_A/k_B = (1.50 - 0.50)/(1.00 - 0.50) = 2.0$ from the compressed apparent ratio $1.5$.

## Common mistakes

Do not add series stiffnesses ($k_{\mathrm{app}} \neq k_m + k_s$), mistake zero-load offset subtraction for slope calibration, or assume a finite reference block has $C_{\mathrm{ref}} = 0$ without checking its compliance. Always verify positive corrected specimen compliance ($C_{\mathrm{total}} > C_m$), consistent geometry ($L_0, A_0$), and sensitivity magnification ($1 + k_s C_m$) before interpreting a modulus difference as a unique material mechanism.

## Limits of this lesson

All dimensions, compliances, orientations and reports are synthetic. Quasistatic, uniform axial and linear assumptions do not establish an actual testing frame, tendon property or validated measurement method. No apparatus or biological experiment procedure is supplied. Original instruction has substantial AI assistance. The course remains partial, unreviewed and formative-only.
