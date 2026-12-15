# Krogh Cylinder Oxygen Transport and Tissue Diffusion-Reaction Bounds

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Cylindrical Diffusion-Reaction Balance (Krogh-Erlang Model)

Designing vascularized tissue scaffolds, hollow-fiber bioreactors, and implantable bioartificial cartridges requires ensuring that metabolically active cells receive adequate dissolved oxygen by radial diffusion from cylindrical microchannels. In the classical Krogh cylinder idealization, a capillary or hollow fiber of inner luminal boundary radius $R_c$ supplies a coaxial cylindrical tissue annulus extending to outer radius $R_t$. Assuming steady-state, purely radial Fickian diffusion with constant effective diffusivity $D$ and uniform zero-order volumetric oxygen consumption $Q_0$ ($\text{mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$), species conservation in cylindrical coordinates yields:

$$\frac{D}{r}\frac{d}{dr}\left(r\frac{dC}{dr}\right) = Q_0, \qquad R_c \le r \le R_t.$$

Two boundary conditions close the second-order ordinary differential equation:
- Known concentration at the capillary-tissue interface: $C(R_c) = C_0$.
- Symmetry (no-flux) at the outer tissue boundary shared with adjacent capillaries: $\left.\frac{dC}{dr}\right|_{r = R_t} = 0$.

## 2. Analytical Radial Profile and Capillary Wall Flux

Integrating once from $r$ to $R_t$ enforces the zero-flux condition directly:

$$r\frac{dC}{dr} = \frac{Q_0}{2D}\left(r^2 - R_t^2\right).$$

Evaluating at $r = R_c$ gives the inward diffusive molar flux $J_r(R_c) = -D\left.\frac{dC}{dr}\right|_{R_c}$ entering the tissue from the capillary wall:

$$J(R_c) = \frac{Q_0\left(R_t^2 - R_c^2\right)}{2\,R_c},$$

which identically equals the total metabolic consumption rate per unit axial length $\pi(R_t^2 - R_c^2)Q_0$ divided by the capillary circumference $2\pi R_c$. Integrating a second time from $R_c$ to $r$ produces the Krogh-Erlang concentration profile:

$$C(r) = C_0 + \frac{Q_0}{4D}\left(r^2 - R_c^2\right) - \frac{Q_0\,R_t^2}{2D}\ln\left(\frac{r}{R_c}\right).$$

## 3. Damkohler Number and Critical Hypoxic Radius

At the outer tissue boundary $r = R_t$, concentration reaches its minimum value $C(R_t)$. Defining the radial drop $\Delta C_{\text{drop}} = C_0 - C(R_t)$ and the diffusion-reaction Damkohler number $Da = \frac{Q_0\,R_t^2}{D\,C_0}$:

$$\Delta C_{\text{drop}} = \frac{Q_0\,R_t^2}{4D}\left[2\ln\left(\frac{R_t}{R_c}\right) - 1 + \left(\frac{R_c}{R_t}\right)^2\right].$$

Because $\Delta C_{\text{drop}}$ scales quadratically with $R_t^2$ (times a logarithmic factor), doubling channel spacing roughly quadruples the oxygen concentration drop, rapidly driving $C(R_t) \to 0$ when $Da$ exceeds roughly $1\text{–}2$ depending on $R_t/R_c$.

## 4. Worked Example: Tissue Cartridge Channel Spacing Check

Evaluate a synthetic hepatic construct with capillary radius $R_c = 4.0\ \mu\text{m}$, outer Krogh cylinder radius $R_t = 40.0\ \mu\text{m}$, interface oxygen concentration $C_0 = 0.120\text{ mol/m}^3$, effective diffusivity $D = 2.00 \times 10^{-9}\text{ m}^2/\text{s}$, and consumption $Q_0 = 0.080\text{ mol}/(\text{m}^3\cdot\text{s})$:

1. **Concentration drop at $r = R_t$:** With $R_t / R_c = 10.0$ and $R_c / R_t = 0.10$:
   $$\Delta C_{\text{drop}} = \frac{0.080 \times (40.0 \times 10^{-6})^2}{4 \times 2.00 \times 10^{-9}}\left[2\ln(10) - 1 + 0.01\right] = 0.0160\,(3.6152) = 0.05784\text{ mol/m}^3.$$
   Wait—verify the constant factor carefully: $\frac{0.080 \times 1.60 \times 10^{-9}}{8.00 \times 10^{-9}} = 0.0160$, wait: with $Q_0 = 0.080$, $0.0160 \times 3.6152 = 0.05784\text{ mol/m}^3$, whereas if $Q_0 = 0.120\text{ mol}/(\text{m}^3\cdot\text{s})$, $\Delta C_{\text{drop}} = 0.0240 \times 3.6152 = 0.08676\text{ mol/m}^3$. Let us keep $Q_0 = 0.080$ here:
   $$C(R_t) = 0.120 - 0.05784 = 0.06216\text{ mol/m}^3, \qquad Da = \frac{0.080 \times (40 \times 10^{-6})^2}{2.00 \times 10^{-9} \times 0.120} = 0.5333.$$
2. **Capillary wall flux:** $J(R_c) = \frac{0.080\left((40\times 10^{-6})^2 - (4\times 10^{-6})^2\right)}{2(4\times 10^{-6})} = 1.584 \times 10^{-5}\text{ mol}/(\text{m}^2\cdot\text{s})$.

## 5. Model Assumptions and Scope Boundaries

The Krogh-Erlang equation neglects axial oxygen depletion along the capillary length, convective interstitial flow, hemoglobin oxygen-binding nonlinearity, and Michaelis-Menten consumption saturation ($Q(C) = Q_{\max} C/(K_m + C)$) near hypoxia. When $C(R_t)$ approaches $K_m$, zero-order kinetics overpredicts anoxic zones; coupled axial-radial numerical models are required for non-ideal constructs. All parameters here are non-clinical synthetic transport benchmarks.
