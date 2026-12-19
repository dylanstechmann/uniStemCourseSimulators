# Ion Channels & Electrochemical Transport: Nernst, Goldman–Hodgkin–Katz & Poisson–Nernst–Planck Scaling

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Electrochemical Potential and the Nernst Equilibrium

Transmembrane ion gradients power electrical signaling and secondary active transport. For ion species $X$ of valence $z$, the molar electrochemical potential in phase $\alpha$ is $\tilde{\mu}_X^\alpha = \mu_X^\circ + RT \ln [X]_\alpha + z F \phi_\alpha$, where $F = N_A e = 96485\text{ C/mol}$ is Faraday's constant and $\phi_\alpha$ is the electric potential. At thermodynamic equilibrium across a membrane permeable *exclusively* to $X$, $\tilde{\mu}_X^{\text{in}} = \tilde{\mu}_X^{\text{out}}$, yielding the **Nernst reversal potential** ($\Delta V_{\text{in}-\text{out}} = \phi_{\text{in}} - \phi_{\text{out}}$):

$$E_X = \frac{RT}{z F} \ln\!\left(\frac{[X]_{\text{out}}}{[X]_{\text{in}}}\right).$$

At $T = 298.15\text{ K}$, $RT/F = 25.693\text{ mV}$ ($59.16\text{ mV}$ per tenfold ratio for $z = +1$); at $310.15\text{ K}$ ($37\,^\circ\text{C}$), $RT/F = 26.727\text{ mV}$ ($61.54\text{ mV}$ per decade). For anions ($z = -1$), the valence sign reverses polarity: $[\text{Cl}^-]_{\text{out}} > [\text{Cl}^-]_{\text{in}}$ yields $E_{\text{Cl}} < 0$.

## 2. First-Principles Derivation: Nernst–Planck Integration to GHK Current & Resting Voltage

### 2.1 One-Dimensional Nernst–Planck Equation Under the Constant-Field Approximation
Consider a homogeneous planar membrane spanning $x \in [0, L]$, with the intracellular face at $x = 0$ ($\phi(0) = V_m$) and the extracellular bath at $x = L$ ($\phi(L) = 0$). Within the membrane phase, ion $X$ of valence $z_X$ and diffusivity $D_X$ moves by combined Fickian diffusion and electrophoretic drift according to the 1D **Nernst–Planck electrodiffusion equation**:

$$J_X = -D_X \left(\frac{dc_X}{dx} + \frac{z_X F}{RT} c_X \frac{d\phi}{dx}\right),$$

where $J_X$ is the outward molar flux ($\text{mol}/(\text{m}^2\cdot\text{s})$) and $c_X(x)$ is the local intramembrane concentration. Invoking **Goldman's constant-field approximation**—zero net space charge inside the membrane so $\frac{d^2\phi}{dx^2} = 0$ and $\frac{d\phi}{dx} = -\frac{V_m}{L}$ is constant—and imposing steady-state flux conservation ($\frac{dJ_X}{dx} = 0$), introduce the dimensionless transmembrane bias $u_X \equiv \frac{z_X F V_m}{RT}$:

$$\frac{dc_X}{dx} - \frac{u_X}{L} c_X = -\frac{J_X}{D_X}.$$

Multiply both sides by the integrating factor $e^{-u_X x / L}$ to collapse the left-hand side into an exact derivative:

$$\frac{d}{dx}\!\left(c_X(x)\, e^{-u_X x / L}\right) = -\frac{J_X}{D_X} e^{-u_X x / L}.$$

Integrate from $x = 0$ to $x = L$ with boundary partition equilibrium $c_X(0) = \beta_X [X]_i$ and $c_X(L) = \beta_X [X]_o$ (partition coefficient $\beta_X$):

$$\beta_X [X]_o e^{-u_X} - \beta_X [X]_i = -\frac{J_X}{D_X} \left[-\frac{L}{u_X} e^{-u_X x / L}\right]_0^L = -\frac{J_X L}{D_X u_X}\left(1 - e^{-u_X}\right).$$

Define membrane permeability $P_X \equiv D_X \beta_X / L$ ($\text{m/s}$) and solve for outward electric current density $I_X = z_X F J_X$ ($\text{A/m}^2$), obtaining the **Goldman–Hodgkin–Katz (GHK) current equation**:

$$I_X = P_X z_X^2 \frac{F^2 V_m}{RT} \frac{[X]_i - [X]_o e^{-z_X F V_m / (RT)}}{1 - e^{-z_X F V_m / (RT)}}.$$

Inspect two exact limits of this result:
- **Reversal ($I_X = 0$):** Setting the numerator to zero immediately recovers $e^{z_X F V_m / (RT)} = [X]_o / [X]_i$, i.e., $V_m = E_X$.
- **Zero-voltage limit ($V_m \to 0$):** Since $u_X / (1 - e^{-u_X}) \to 1$, $I_X \to z_X F P_X ([X]_i - [X]_o)$ (pure Fickian diffusion). When $[X]_i \neq [X]_o$, the GHK current–voltage curve exhibits **Goldman rectification**—conducting more strongly in the direction favored by the higher source-side concentration.

### 2.2 Zero-Current Steady State: The GHK Voltage Equation
When monovalent $K^+$, $Na^+$, and $Cl^-$ permeate simultaneously without net steady charge transfer, $I_K + I_{Na} + I_{Cl} = 0$. Define $\xi \equiv e^{-F V_m / (RT)}$. For $z = +1$ cations, each current carries the factor $\frac{[X]_i - [X]_o \xi}{1 - \xi}$. For $Cl^-$ ($z = -1$, so $z^2 = 1$ and $e^{-z_{Cl} F V_m / RT} = \xi^{-1}$), multiply numerator and denominator by $-\xi$:

$$\frac{[Cl^-]_i - [Cl^-]_o \xi^{-1}}{1 - \xi^{-1}} = \frac{[Cl^-]_o - [Cl^-]_i \xi}{1 - \xi}.$$

Substituting all three species into $I_K + I_{Na} + I_{Cl} = 0$ and canceling the common nonzero factor $\frac{F^2 V_m}{RT(1 - \xi)}$ isolates $\xi$ linearly:

$$\left(P_K [K^+]_i + P_{Na}[Na^+]_i + P_{Cl}[Cl^-]_o\right) - \xi\left(P_K [K^+]_o + P_{Na}[Na^+]_o + P_{Cl}[Cl^-]_i\right) = 0.$$

Solving for $V_m = -\frac{RT}{F}\ln\xi$ yields the **GHK voltage equation**:

$$V_m = \frac{RT}{F} \ln\!\left(\frac{P_K [K^+]_o + P_{Na}[Na^+]_o + P_{Cl}[Cl^-]_i}{P_K [K^+]_i + P_{Na}[Na^+]_i + P_{Cl}[Cl^-]_o}\right).$$

Notice that $V_m$ depends solely on *relative* permeability ratios ($P_{Na}/P_K$ and $P_{Cl}/P_K$) and swaps $[Cl^-]_i$ and $[Cl^-]_o$ automatically from the $z = -1$ sign flip.

## 3. Single-Channel Conductance and Poisson–Nernst–Planck (PNP) Scaling

Near reversal, open pores often follow linear Ohmic conductance $i = \gamma (V_m - E_{\text{rev}})$: a $25\text{ pS}$ pore at $-80\text{ mV}$ driving force carries $-2.0\text{ pA}$, or $1.25 \times 10^7\text{ monovalent ions/s}$. Beyond constant-field GHK, the full continuum **Poisson–Nernst–Planck (PNP)** system couples Nernst–Planck flux self-consistently to Poisson's equation $\nabla^2 \phi = -\frac{F}{\varepsilon_0 \varepsilon_r}\sum_i z_i c_i$. Two dimensionless ratios classify PNP transport: normalized bias $\tilde{V} = z_i F \Delta V / (RT)$ and pore-to-Debye ratio $a_{\text{pore}} / \lambda_D$.

## 4. Quantitative Scaling & Regime Comparison

| Transport Regime | Governing Parameter | Dominant Physics / I–V Signature | Biological / Synthetic Example |
| --- | --- | --- | --- |
| Single-ion Nernst equilibrium | $P_X \gg P_{\text{other}}$ | Zero net flux; $V_m = E_X = \frac{RT}{zF}\ln([X]_o/[X]_i)$ | Resting $K^+$-dominated patch ($E_K \approx -85\text{ mV}$) |
| Linear Ohmic electrodiffusion | $|\tilde{V}| = |z F \Delta V / RT| \ll 1$ | Symmetric conductance; $i = \gamma (V_m - E_{\text{rev}})$ | Small bias ($|\Delta V| \ll 26\text{ mV}$) |
| Goldman rectification | $|\tilde{V}| \gtrsim 1$, $[X]_i \neq [X]_o$ | Asymmetric $I$–$V$ curve favoring high-concentration side | Asymmetric $K^+$ gradient ($140\text{ vs. } 5\text{ mM}$) |
| Wall-charge selective PNP | $a_{\text{pore}} / \lambda_D \ll 1$ | Overlapping double layers exclude co-ions | Narrow charged nanopores ($a \sim 0.5\text{ nm}$) |
| Bulk-neutral wide pore PNP | $a_{\text{pore}} / \lambda_D \gg 1$ | Electroneutral lumen; access resistance contributes | Wide porins ($a \gtrsim 3\text{ nm}$ at $0.15\text{ M}$) |
| Single-file knock-on pore | $a_{\text{pore}} \lesssim 0.3\text{ nm}$ | Discrete hydration and multi-ion correlations | $K^+$ selectivity filter (continuum PNP fails) |

## 5. Worked Example: Synthetic GHK Voltage, GHK Flux & Single-Channel Current

Consider a synthetic membrane at $T = 298.15\text{ K}$ ($RT/F = 25.693\text{ mV}$) with $[K^+]_o = 5.0\text{ mM}$, $[K^+]_i = 140\text{ mM}$, $[Na^+]_o = 145\text{ mM}$, $[Na^+]_i = 15\text{ mM}$, $[Cl^-]_o = 110\text{ mM}$, and $[Cl^-]_i = 10\text{ mM}$.

1. **Nernst potentials:** $E_K = 25.693\ln(5.0/140) = -85.6\text{ mV}$; $E_{Na} = 25.693\ln(145/15) = +58.3\text{ mV}$.
2. **GHK resting potential ($P_K : P_{Na} : P_{Cl} = 1.0 : 0.04 : 0.45$):**
   Numerator $= 5.0 + 5.8 + 4.5 = 15.30\text{ mM}$; denominator $= 140 + 0.6 + 49.5 = 190.10\text{ mM}$, yielding $V_m = 25.693\ln(15.30/190.10) = -64.7\text{ mV}$.
3. **GHK $K^+$ current density at $V_m = -64.7\text{ mV}$ ($u = -2.518$, $P_K = 1.0 \times 10^{-6}\text{ m/s}$):**
   $$I_K = (10^{-6})(96485)(-2.518)\frac{140 - 5.0\,e^{+2.518}}{1 - e^{+2.518}} = +1.66\text{ A/m}^2 = +0.166\text{ mA/cm}^2$$
   (outward $K^+$ leak balanced by inward $Na^+$ and $Cl^-$ fluxes in NESS).
4. **Unitary Ohmic flux:** A channel with $\gamma = 40.0\text{ pS}$ and $E_{\text{rev}} = -10.0\text{ mV}$ at $V_m = -64.7\text{ mV}$ passes $i = 40.0\text{ pS} \times (-54.7\text{ mV}) = -2.19\text{ pA}$ ($1.37 \times 10^7\text{ monovalent ions/s}$).

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Single-file multi-ion correlations and saturation:** Real $\text{K}^+$ and $\text{Ca}^{2+}$ selectivity filters house discrete binding sites where ions knock one another through in single file; conductance saturates with concentration (Michaelis–Menten flux saturation) and displays anomalous mole-fraction effects that violate GHK independence.
- **Surface-charge double-layer shifts:** Fixed negative phospholipid headgroups create a local Gouy–Chapman surface potential $\psi_0 < 0$ that concentrates cations near the pore mouth, shifting apparent reversal and voltage-activation curves when divalent $\text{Ca}^{2+}$ or $\text{Mg}^{2+}$ screens surface charge.
- **Electrogenic pumps and divalent coupling:** The $\text{Na}^+/\text{K}^+$-ATPase exports $3\text{ Na}^+$ per $2\text{ K}^+$, contributing a nonzero net pump current ($-2$ to $-10\text{ mV}$ hyperpolarization) omitted from passive zero-current GHK; adding divalent $\text{Ca}^{2+}$ breaks linear factorization of $\xi$.
- **Series access resistance and liquid-junction potentials:** Uncompensated pipette series resistance and bath/pipette junction potentials distort experimental $I$–$V$ slopes and shift measured $E_{\text{rev}}$ if uncorrected.

All scenarios are synthetic models for education only; no clinical electrophysiology or drug-safety assessment is implied.
