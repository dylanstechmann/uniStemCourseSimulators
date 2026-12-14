# Ion Channels & Electrochemical Transport: Nernst, Goldman–Hodgkin–Katz & Poisson–Nernst–Planck Scaling

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Electrochemical Potential and the Nernst Equilibrium

Transmembrane ion gradients power electrical signaling and secondary active transport. For ion species $X$ of valence $z$, the molar electrochemical potential in phase $\alpha$ is $\tilde{\mu}_X^\alpha = \mu_X^\circ + RT \ln [X]_\alpha + z F \phi_\alpha$, where $F = N_A e = 96485\text{ C/mol}$ is Faraday's constant and $\phi_\alpha$ is the electric potential. At thermodynamic equilibrium across a membrane permeable *exclusively* to species $X$, $\tilde{\mu}_X^{\text{in}} = \tilde{\mu}_X^{\text{out}}$, giving the **Nernst reversal potential** ($\Delta V_{\text{in}-\text{out}} = \phi_{\text{in}} - \phi_{\text{out}}$):

$$E_X = \frac{RT}{z F} \ln\!\left(\frac{[X]_{\text{out}}}{[X]_{\text{in}}}\right).$$

At $T = 298.15\text{ K}$, $RT/F = 25.693\text{ mV}$ ($\ln(10) RT/F = 59.16\text{ mV}$ per tenfold concentration ratio for $z=+1$); at $T = 310.15\text{ K}$ ($37\,^\circ\text{C}$), $RT/F = 26.727\text{ mV}$ ($\approx 61.54\text{ mV}$ per decade). Note the sign flip for anions ($z = -1$, e.g., $\text{Cl}^-$): if $[\text{Cl}^-]_{\text{out}} > [\text{Cl}^-]_{\text{in}}$, then $E_{\text{Cl}} < 0$.

## 2. Multi-Ion Steady State: Goldman–Hodgkin–Katz (GHK) Equation

When multiple ions ($K^+$, $Na^+$, $Cl^-$) permeate simultaneously, no single ion reaches Nernst equilibrium. Instead, zero net electric current ($I_K + I_{Na} + I_{Cl} = 0$) defines a nonequilibrium steady-state resting potential. Assuming a constant electric field across a homogeneous membrane of thickness $L$ and independent electrodiffusion, integrating the Nernst–Planck equation yields the **Goldman–Hodgkin–Katz (GHK) voltage equation** with permeabilities $P_X = D_X \beta_X / L$:

$$V_m = \frac{RT}{F} \ln\!\left(\frac{P_K [K^+]_o + P_{Na} [Na^+]_o + P_{Cl} [Cl^-]_i}{P_K [K^+]_i + P_{Na} [Na^+]_i + P_{Cl} [Cl^-]_o}\right).$$

Notice how $Cl^-$ concentrations swap numerator and denominator because $z_{Cl} = -1$. Dividing numerator and denominator by $P_K$ shows that $V_m$ depends only on *relative* permeability ratios ($P_{Na}/P_K$ and $P_{Cl}/P_K$), not on the absolute magnitude of $P_K$. When $P_{Na}/P_K \ll 1$ and $P_{Cl}/P_K \ll 1$, $V_m \to E_K$; opening voltage-gated $\text{Na}^+$ channels flips $P_{Na}/P_K \gg 1$, driving $V_m$ toward $E_{Na}$.

## 3. Single-Channel Conductance and Poisson–Nernst–Planck Scaling

For an open pore with linear Ohmic current–voltage behavior near its reversal potential $E_{\text{rev}}$, the unitary current is $i = \gamma (V_m - E_{\text{rev}})$. A channel with conductance $\gamma = 25\text{ pS}$ at $V_m - E_{\text{rev}} = -80\text{ mV}$ passes $i = -2.0\text{ pA}$, corresponding to $2.0 \times 10^{-12} / (1.602 \times 10^{-19}) \approx 1.25 \times 10^{7}\text{ monovalent ions/s}$!

At the continuum pore scale, transport couples ion drift-diffusion with electrostatics through the **Poisson–Nernst–Planck (PNP)** system:

$$\mathbf{J}_i = -D_i \left(\nabla c_i + \frac{z_i F}{RT} c_i \nabla \phi\right), \qquad \nabla^2 \phi = -\frac{F}{\varepsilon_0 \varepsilon_r} \sum_i z_i c_i.$$

Two dimensionless groups govern PNP regimes:
- **Normalized transmembrane bias:** $\tilde{V} = \frac{z_i F \Delta V}{RT} = \frac{z_i e \Delta V}{k_B T}$. For $|\tilde{V}| \ll 1$ ($|\Delta V| \ll 26\text{ mV}$), transport is near-linear Ohmic; for $|\tilde{V}| \gg 1$, concentration polarization and current rectification emerge.
- **Pore-to-Debye ratio:** $a_{\text{pore}} / \lambda_D$. When $a_{\text{pore}} \ll \lambda_D$, fixed wall charges overlap across the entire pore lumen, producing strong charge selectivity (exclusion of co-ions); when $a_{\text{pore}} \gg \lambda_D$, bulk electroneutrality holds along the pore axis.

## 4. Worked Example: Synthetic GHK Voltage & Single-Channel Flux

Consider a synthetic membrane model at $T = 298.15\text{ K}$ ($RT/F = 25.693\text{ mV}$) with fixed concentrations: $[K^+]_o = 5.0\text{ mM}$, $[K^+]_i = 140\text{ mM}$, $[Na^+]_o = 145\text{ mM}$, $[Na^+]_i = 15\text{ mM}$, $[Cl^-]_o = 110\text{ mM}$, $[Cl^-]_i = 10\text{ mM}$.

1. **Nernst potentials:**
   $$E_K = 25.693 \ln(5.0 / 140) = -85.6\text{ mV}, \quad E_{Na} = 25.693 \ln(145 / 15) = +58.3\text{ mV}.$$
2. **GHK resting potential with relative permeabilities $P_K : P_{Na} : P_{Cl} = 1.0 : 0.04 : 0.45$:**
   - Numerator: $1.0(5.0) + 0.04(145) + 0.45(10) = 5.0 + 5.8 + 4.5 = 15.30\text{ mM}$.
   - Denominator: $1.0(140) + 0.04(15) + 0.45(110) = 140 + 0.6 + 49.5 = 190.10\text{ mM}$.
   $$V_m = 25.693 \ln\!\left(\frac{15.30}{190.10}\right) = 25.693 \times (-2.5197) = -64.7\text{ mV}.$$
3. **Unitary channel flux:** A channel with $\gamma = 40.0\text{ pS}$ and $E_{\text{rev}} = -10.0\text{ mV}$ clamped at $V_m = -64.7\text{ mV}$ conducts $i = 40.0 \times 10^{-12} \times (-0.0547) = -2.19\text{ pA}$, or $1.37 \times 10^7\text{ monovalent charges/s}$.

## 5. Model Assumptions and Scope Boundaries

The GHK equation assumes constant electric field, non-interacting ions, zero surface charge potentials, and steady zero net current (neglecting electrogenic $\text{Na}^+/\text{K}^+$ pump currents). Continuum PNP breaks down inside narrow single-file selectivity filters ($a_{\text{pore}} \lesssim 0.3\text{ nm}$) where discrete ion hydration and knock-on correlations dominate. All scenarios are synthetic models for education only; no clinical electrophysiology or drug-safety assessment is implied.
