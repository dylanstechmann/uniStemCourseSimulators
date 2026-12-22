# Joining mechanics, dilution and nondestructive flaw detectability

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All welds, adhesives, joints, flaws, and inspection probabilities are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No welding currents, voltages, travel speeds, feeds/speeds, joint procedures, standard-specific compliance, or production release is supplied.

## Learning objectives

1. Compute fusion-zone dilution ratios ($D = A_{\text{base}} / (A_{\text{base}} + A_{\text{filler}})$) and weld-chemistry mass balances while auditing heat-affected-zone (HAZ) degradation without operational welding parameters.
2. Derive Volkersen's one-dimensional elastic shear-lag differential equation, characteristic transfer length ($\ell_c = \sqrt{E t t_a / (2 G_a)}$), and edge shear-concentration saturation ratio in adhesive lap joints.
3. Derive LEFM critical flaw-size screening bounds ($a_c = \frac{1}{\pi}(K_{Ic} / (Y\sigma))^2$) and independent multi-modality NDE detection probabilities while rejecting correlated rescan fallacies.

## 1. Fusion-weld dilution and heat-affected-zone metallurgy

Fusion welding joins metals by melting a fraction of parent base metal (cross-sectional melted area $A_{\text{base}}$) together with added filler metal ($A_{\text{filler}}$). Under matched liquid/solid densities across a well-mixed molten pool, mass balance defines the **geometric dilution ratio** $D$ and the resulting fused weld-metal solute concentration $C_{\text{weld}}$:

$$D = \frac{A_{\text{base}}}{A_{\text{base}} + A_{\text{filler}}}, \qquad C_{\text{weld}} = D\,C_{\text{base}} + (1 - D)\,C_{\text{filler}}.$$

Dividing $A_{\text{base}} / A_{\text{filler}}$ omits base area from the total fused denominator and systematically overstates dilution. In dissimilar-metal joints or corrosion-resistant cladding, excessive dilution shifts $C_{\text{weld}}$ into brittle intermetallic, martensitic, or solidification-cracking composition regimes, whereas insufficient penetration leaves planar lack-of-fusion flaws right along the load path.

Adjacent to the fusion line, solid parent metal experiences peak temperatures spanning the melting point down to ambient, producing a **heat-affected zone (HAZ)**. Depending on alloy metallurgy, the HAZ can suffer grain coarsening, over-aging or precipitate dissolution in heat-treatable aluminum alloys, sensitization in austenitic stainless steels, or brittle untempered martensite in hardenable steels—even when the external weld bead looks visually smooth. Real joint qualification requires destructive macro-etching, mechanical coupons, and qualified welding procedures outside this course.

## 2. First-principles derivation: Volkersen adhesive shear-lag differential equation

Consider a symmetric adhesively bonded single-lap joint of width $b$ and overlap length $L$ spanning $x \in [-L/2, +L/2]$. Identical elastic adherends of modulus $E$ and thickness $t$ carry axial forces per unit width $T_1(x)$ and $T_2(x)$ (with total load $T_1 + T_2 = P/b$), coupled across a thin adhesive bondline of shear modulus $G_a$ and thickness $t_a$ transmitting shear stress $\tau_a(x)$.

Three governing equations close the one-dimensional **Volkersen shear-lag model** (neglecting eccentric bending peel, which Goland–Reissner later incorporates):

1. **Adherend axial equilibrium:** $\frac{dT_1}{dx} = -\tau_a(x)$ and $\frac{dT_2}{dx} = +\tau_a(x)$.
2. **Adherend elastic constitutive law:** $\frac{du_1}{dx} = \frac{T_1}{E t}$ and $\frac{du_2}{dx} = \frac{T_2}{E t}$.
3. **Adhesive shear kinematics:** $\tau_a(x) = \frac{G_a}{t_a}\left[u_2(x) - u_1(x)\right]$.

Differentiating the adhesive shear equation twice with respect to $x$ and substituting constitutive and equilibrium relations yields:

$$\frac{d^2 \tau_a}{dx^2} = \frac{G_a}{t_a}\left(\frac{d^2 u_2}{dx^2} - \frac{d^2 u_1}{dx^2}\right) = \frac{G_a}{t_a E t}\left(\frac{dT_2}{dx} - \frac{dT_1}{dx}\right) = \frac{2 G_a}{E t t_a}\,\tau_a(x).$$

Define the reciprocal decay constant $\omega = 1 / \ell_c$, yielding the **symmetric Volkersen characteristic shear-lag length**:

$$\frac{d^2 \tau_a}{dx^2} - \frac{1}{\ell_c^2}\,\tau_a = 0, \qquad \ell_c = \sqrt{\frac{E\,t\,t_a}{2\,G_a}}.$$

Because both identical adherends deform elastically in series ($1/(Et) + 1/(Et) = 2/(Et)$), the factor of $2$ sits cleanly in the denominator under the square root; dropping it inflates $\ell_c$ by $\sqrt{2}$. Solving with symmetric boundary loads $T_1(-L/2) = P/b$, $T_2(-L/2) = 0$ and average nominal shear $\bar{\tau} = P / (b L)$ gives the closed-form shear profile and **edge shear-concentration ratio** at $x = \pm L/2$:

$$\tau_a(x) = \bar{\tau}\,\frac{L}{2\ell_c}\,\frac{\cosh(x / \ell_c)}{\sinh(L / (2\ell_c))} \implies \frac{\tau_{\max}}{\bar{\tau}} = \frac{L}{2\ell_c}\,\coth\!\left(\frac{L}{2\ell_c}\right).$$

Inspect the two physical asymptotes:

- **Short overlap ($L \ll 2\ell_c$):** $\coth(u) \approx 1/u$, so $\tau_{\max} / \bar{\tau} \to 1$ (nearly uniform shear).
- **Long overlap ($L \gg 2\ell_c$, e.g., $L \ge 5\ell_c$):** $\coth(L / (2\ell_c)) \to 1$, so peak edge shear saturates at:
  $$\tau_{\max} \to \bar{\tau}\,\frac{L}{2\ell_c} = \frac{P}{2\,b\,\ell_c},$$
  *completely independent of overlap length $L$*! The middle of a long overlap carries virtually zero load while edge shear (and unmodeled peel tension) triggers debonding.

## 3. Critical flaw size ($a_c$) and independent NDE probability of detection

Hidden lack-of-fusion, slag, porosity, or adhesive disbonds turn joints into fracture-critical zones. From linear-elastic fracture mechanics, unstable fracture begins when Mode I stress intensity $K_I = Y \sigma \sqrt{\pi a}$ reaches fracture toughness $K_{Ic}$, defining the **critical flaw half-length** $a_c$:

$$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\,\sigma}\right)^2.$$

Credible nondestructive evaluation (NDE) must verify a validated detection threshold—such as $a_{90/95}$ (the flaw size detected with $90\%$ probability at $95\%$ confidence)—comfortably *below* $a_c$ with margin for cyclic growth between inspections.

When two genuinely **independent** physical NDE modalities (for instance, volumetric ultrasonic shear-wave inspection paired with radiographic imaging sensitive to orthogonal flaw orientations) examine the same joint with single-pass probabilities of detection $P_1$ and $P_2$, a flaw escapes inspection only if both miss independently:

$$P_{\text{comb}} = 1 - (1 - P_1)(1 - P_2).$$

Repeating the *exact same* probe, beam angle, and calibration twice is **physically correlated**, never independent: a planar crack oriented parallel to the ultrasonic beam missed on pass 1 will be missed again on pass 2, making $1 - (1 - P_1)^2$ dangerously non-conservative.

## 4. Quantitative joining and NDE regime comparison

| Joining / NDE Regime | Governing Analytical Criterion | Key Scaling Behavior | Primary Fabrication Failure Mode |
| --- | --- | --- | --- |
| Fusion-weld dilution | $D = A_{\text{base}}/(A_{\text{base}} + A_{\text{filler}})$ | $C_{\text{weld}} = D C_{\text{base}} + (1 - D) C_{\text{filler}}$ | Brittle intermetallics (high $D$) or lack of fusion (low $D$) |
| Short adhesive lap ($L \lesssim \ell_c$) | $\tau_{\max}/\bar{\tau} = \frac{L}{2\ell_c}\coth\!\left(\frac{L}{2\ell_c}\right) \approx 1$ | Nearly uniform shear across $L$ | Bulk cohesive shear overload |
| Long adhesive lap ($L \gtrsim 5\ell_c$) | $\tau_{\max} \to P / (2 b \ell_c)$ | Peak shear saturates; insensitive to $L$ | Edge peel & shear cracking regardless of added $L$ |
| Fracture-safe NDE margin | $a_{90/95} \ll a_c = \frac{1}{\pi}(K_{Ic}/(Y\sigma))^2$ | $a_c \propto (K_{Ic}/\sigma)^2$ drops steeply with $\sigma$ | Undetected sub-resolution crack triggers brittle fracture |
| Independent dual-modality NDE | $P_{\text{comb}} = 1 - (1 - P_1)(1 - P_2)$ | Miss risk multiplies only if physically orthogonal | False independence from identical repeat scans |

## 5. Worked synthetic examples

1. **Weld dilution, Volkersen transfer length, and combined POD:** Melted base area $A_{\text{base}} = 12\text{ mm}^2$ and filler area $A_{\text{filler}} = 28\text{ mm}^2$ give $D = 12 / (12 + 28) \times 100\% = 30.0\%$ (dividing $12/28$ errs at $42.9\%$). For symmetric adherends ($E = 72{,}000\text{ MPa}$, $t = 2.5\text{ mm}$) and adhesive ($t_a = 0.20\text{ mm}$, $G_a = 500\text{ MPa}$), $\ell_c = \sqrt{(72{,}000 \times 2.5 \times 0.20)/(2 \times 500)} = \sqrt{36} = 6.0\text{ mm}$. Two declared independent modalities ($P_1 = 0.80$, $P_2 = 0.85$) yield $P_{\text{comb}} = [1 - (0.20)(0.15)] \times 100\% = 97.0\%$.
2. **LEFM critical flaw-size screening ($a_c$):** A fictional weld is screened with $K_{Ic} = 44.0\text{ MPa}\cdot\text{m}^{1/2}$, $Y = 1.10$, and tensile stress $\sigma = 200\text{ MPa}$:
   $$a_c = \frac{1}{\pi}\left(\frac{44.0}{1.10 \times 200}\right)^2 = \frac{0.20^2}{\pi} = \frac{0.04}{\pi}\text{ m} \approx 0.012732\text{ m} = 12.73\text{ mm}.$$
   Omitting $1/\pi$ overstates tolerable flaw half-length at $40.0\text{ mm}$—more than three times the true elastic screening limit.

## 6. Fabrication failure modes and model-boundary limits

1. **Eccentric peel stress in single-lap joints:** Volkersen accounts for pure shear lag only; load-path eccentricity induces severe through-thickness peel tension at overlap ends that frequently breaks brittle adhesives before shear limits are reached unless adherends are tapered or double-lap balanced.
2. **Surface contamination and moisture ingress:** Adhesive strength depends exponentially on surface-energy preparation; oil, release agents, or hydrolytic interface degradation invalidate nominal $G_a$ and strength tests.
3. **Inspection blind zones and human-factor POD decay:** Complex weld toes, backing bars, and rough cast surfaces scatter ultrasonic beams and degrade field POD below idealized calibration-block curves.
4. **Non-operational boundary:** No weld amperage, preheat, adhesive cure schedule, NDE probe calibration, or named authorized human release is supplied.

## 7. Scope and sources

Comparator context is linked from [MIT OCW 3.37 Welding and Joining Processes](https://ocw.mit.edu/courses/3-37-welding-and-joining-processes-fall-2002/pages/syllabus/) without importing lectures, weld parameters, or joint qualification claims. This package remains partial, unreviewed, and formative-only.
