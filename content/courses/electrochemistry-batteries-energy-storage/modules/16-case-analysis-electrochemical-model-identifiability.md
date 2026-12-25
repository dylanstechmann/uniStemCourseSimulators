# Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Battery Diagnostics

## Learning aims

A battery management engineer observes a steady DC terminal voltage drop of $0.11418\ \mathrm{V}$ during a $2.00\ \mathrm{A}$ discharge pulse on an aged synthetic cell at $298.15\ \mathrm{K}$, alongside a single capacity check reading $90.0\ \mathrm{A\cdot h}$ at cycle $1600$. Tempted to declare "internal resistance is $0.0571\ \Omega$ and SEI consumed $10\%$ lithium," the engineer risks a major diagnostic blunder: two fundamentally different physical models reproduce both scalar readings to six significant figures while predicting wildly different peak heat generation at $6.00\ \mathrm{A}$ and opposite repair strategies! This capstone case study formalizes structural parameter non-identifiability via sensitivity Jacobian rank deficiency, computes quantitative model-discrimination signal-to-noise ratios across probe currents, designs minimal orthogonal experimental probes (multi-current sweeps, EIS, and incremental capacity $\mathrm{d}Q/\mathrm{d}V$), and computes conservative peak thermal bounds under unresolved model ambiguity.

## The diagnostic dilemma: two indistinguishable models at a single setpoint

Consider an aged synthetic cell tested at a single calibration discharge current $I_{\mathrm{cal}} = 2.00\ \mathrm{A}$ and isothermal temperature $T = 298.15\ \mathrm{K}$ (where the symmetric Butler-Volmer voltage scale is $2 R T / F = 0.051385\ \mathrm{V}$). The measured steady DC voltage drop below open-circuit potential is $\Delta V_{\mathrm{cal}} = E_{\mathrm{oc}} - V = 0.11418\ \mathrm{V}$. Two competing mechanistic degradation hypotheses fit this exact single datum with zero residual:

- **Model M1 (Purely Ohmic Contact / Electrolyte Degradation):** Interfacial kinetics remain infinitely fast, and the entire drop comes from linear ohmic resistance $R_{s,1} = 0.057091\ \Omega$:
  $$
  \Delta V_1(I) = I \, R_{s,1}.
  $$
- **Model M2 (Moderate Ohmic + Nonlinear Symmetric Butler-Volmer Kinetic Loss):** Ohmic resistance stayed healthy at $R_{s,2} = 0.0200\ \Omega$, while degraded electrode kinetics (small exchange current $I_0 = 0.500\ \mathrm{A}$, $\alpha_a = \alpha_c = 0.50$) contribute a nonlinear inverse-hyperbolic-sine activation overpotential:
  $$
  \Delta V_2(I) = I \, R_{s,2} + \frac{2 R T}{F} \operatorname{arsinh}\!\left(\frac{I}{2 I_0}\right).
  $$

Check both predictions at $I_{\mathrm{cal}} = 2.00\ \mathrm{A}$:
- $\Delta V_1(2.00) = 2.00(0.057091) = 0.11418\ \mathrm{V}$.
- $\Delta V_2(2.00) = 2.00(0.0200) + 0.051385\,\operatorname{arsinh}(2.00 / 1.00) = 0.04000 + 0.051385(1.44364) = 0.11418\ \mathrm{V}$.

At $2.00\ \mathrm{A}$, M1 and M2 are **mathematically identical**! Repeating the $2.00\ \mathrm{A}$ pulse ten thousand times shrinks random voltmeter noise yet leaves the two models completely indistinguishable—a textbook failure of **structural identifiability**, not measurement precision.

## Derivation: sensitivity Jacobian rank deficiency and discrimination SNR

To diagnose structural non-identifiability rigorously, form the parameter sensitivity Jacobian $\mathbf{J}$ mapping unknown parameter vector $\boldsymbol{\theta} = [R_s,\; I_0]^T$ (dimension $p = 2$) to the observation vector $\mathbf{y} = [\Delta V(I_1), \dots, \Delta V(I_m)]^T$ (dimension $m$). For Model M2, the partial derivatives at any current $I_k$ are

$$
\frac{\partial \Delta V_2}{\partial R_s} = I_k, \qquad \frac{\partial \Delta V_2}{\partial I_0} = -\frac{2 R T}{F} \frac{I_k}{I_0 \sqrt{4 I_0^2 + I_k^2}}.
$$

When measurements occur at only **one** current setpoint ($I_1 = I_2 = \dots = I_m = I_{\mathrm{cal}}$), every row of $\mathbf{J}$ is identical, so $\operatorname{rank}(\mathbf{J}) = 1 < p = 2$! The Fisher information matrix $\mathbf{F} = \sigma_V^{-2} \mathbf{J}^T \mathbf{J}$ is singular ($\det \mathbf{F} = 0$), leaving a one-dimensional curved ridge in $(R_s, I_0)$ space along which raising $R_s$ and raising $I_0$ cancel identically at $I_{\mathrm{cal}}$.

The exact same rank deficiency afflicts scalar capacity measurements: at cycle $1600$, a single full-cell capacity check reading $90.0\ \mathrm{A\cdot h}$ ($10.0\%$ loss) yields one scalar equation ($\Delta Q_{\mathrm{cell}} = 10.0\ \mathrm{A\cdot h}$) for three distinct physical degradation unknowns ($\mathrm{LLI}$, cathode $\mathrm{LAM_{PE}}$, and anode $\mathrm{LAM_{NE}}$), giving $\operatorname{rank}(\mathbf{J}) = 1 < 3$!

To break rank deficiency and discriminate competing models M1 and M2 against a voltmeter standard noise floor $\sigma_V$, probe at a second distinct current $I_{\mathrm{probe}} \ne I_{\mathrm{cal}}$ where the linear ohmic slope and sub-linear logarithmic $\operatorname{arsinh}$ curve diverge! Define the **model-discrimination signal-to-noise ratio (SNR)** and relative separation:

$$
\mathrm{SNR}(I_{\mathrm{probe}}) = \frac{\left|\Delta V_2(I_{\mathrm{probe}}) - \Delta V_1(I_{\mathrm{probe}})\right|}{\sigma_V}, \qquad \delta_{\mathrm{rel}} = 100 \times \frac{\left|\Delta V_2(I_{\mathrm{probe}}) - \Delta V_1(I_{\mathrm{probe}})\right|}{\Delta V_1(I_{\mathrm{probe}})}.
$$

Reliable single-shot discrimination demands $\mathrm{SNR} \ge 5\text{–}10$; an experiment with high relative percentage separation ($\delta_{\mathrm{rel}} > 20\%$) can still fail completely if the absolute millivolt gap sits near the instrument noise floor $\sigma_V$!

## Minimal orthogonal diagnostic probes

Three orthogonal physical probes break electrochemical degeneracy with minimal experimental cost:

1. **Multi-current DC pulse sweep (spanning $I_{\mathrm{lo}} \ll I_{\mathrm{cal}} \ll I_{\mathrm{hi}}$):** Because ohmic loss grows linearly ($I^1$) while Butler-Volmer activation grows sub-linearly ($\sim \ln I$ above $I_0$), probing at high current ($6.00\ \mathrm{A}$) yields a massive voltage divergence that cleanly separates M1 from M2! (Caution: pulses must be brief, $< 1\text{–}2\ \mathrm{s}$, to prevent self-heating or solid-state diffusion drift from confounding the kinetic curve.)
2. **High-to-mid-frequency EIS sweep ($10\ \mathrm{kHz} \to 1\ \mathrm{Hz}$):** Exploits frequency-domain orthogonality at zero net DC heating! Model M1 shows only a single real-axis point at $Z' = 0.05709\ \Omega$ ($R_{\mathrm{ct}} = 0$), whereas Model M2 displays a high-frequency intercept at $R_{s,2} = 0.0200\ \Omega$ followed by a large kinetic semicircle of diameter $R_{\mathrm{ct},2} = R T / (F I_0) = 0.051385\ \Omega$! Notice that M2's small-signal low-frequency resistance ($R_{s,2} + R_{\mathrm{ct},2} = 0.071385\ \Omega$) actually *exceeds* M1's $0.057091\ \Omega$ at $I \to 0$, even though M2 has *lower* voltage drop than M1 at $6.00\ \mathrm{A}$!
3. **Slow incremental capacity ($\mathrm{d}Q/\mathrm{d}V$) or three-electrode reference cell:** Resolves the LLI-versus-LAM capacity degeneracy! Pure LLI shifts electrode alignment horizontally without shrinking peak widths of intact host stages, whereas LAM shrinks specific host phase-transition peak areas proportionally.

## Fully worked example

Quantify M1-versus-M2 discrimination at low ($0.40\ \mathrm{A}$) and high ($6.00\ \mathrm{A}$) probe currents against a voltmeter noise floor $\sigma_V = 2.00\ \mathrm{mV}$ ($0.00200\ \mathrm{V}$), and compute conservative irreversible thermal bounds at $6.00\ \mathrm{A}$.

1. **High-current probe at $I_{\mathrm{hi}} = 6.00\ \mathrm{A}$:**
   - Model M1 (ohmic): $\Delta V_1(6.00) = 6.00(0.057091) = 0.34254\ \mathrm{V}$.
   - Model M2 (ohmic + BV): $\Delta V_2(6.00) = 6.00(0.0200) + 0.051385\,\operatorname{arsinh}(6.00 / 1.00) = 0.12000 + 0.051385(2.49178) = 0.24804\ \mathrm{V}$.
   - Separation and SNR:
     $$
     \Delta V_2 - \Delta V_1 = -0.09450\ \mathrm{V} = -94.50\ \mathrm{mV}, \qquad \delta_{\mathrm{rel}} = 100 \times \frac{0.09450}{0.34254} = 27.59\%,
     $$
     $$
     \mathrm{SNR}(6.00\ \mathrm{A}) = \frac{94.50\ \mathrm{mV}}{2.00\ \mathrm{mV}} = 47.25\,\sigma.
     $$
     A single brief $6.00\ \mathrm{A}$ pulse separates the two models by nearly fifty standard deviations!

2. **Low-current probe at $I_{\mathrm{lo}} = 0.40\ \mathrm{A}$:**
   - Model M1: $\Delta V_1(0.40) = 0.40(0.057091) = 0.02284\ \mathrm{V}$.
   - Model M2: $\Delta V_2(0.40) = 0.40(0.0200) + 0.051385\,\operatorname{arsinh}(0.40) = 0.00800 + 0.051385(0.39004) = 0.02804\ \mathrm{V}$.
   - Separation and SNR: $\Delta V_2 - \Delta V_1 = +5.21\ \mathrm{mV}$ ($+22.80\%$ relative, notice the **sign flip** relative to $6.00\ \mathrm{A}$!), yet $\mathrm{SNR}(0.40\ \mathrm{A}) = 5.21 / 2.00 = 2.60\,\sigma$—marginal against random noise! Even though both probes produce $> 22\%$ relative separation, the noise model makes the high-current pulse (or EIS) $18\times$ more decisive than the low-current DC reading!

3. **Conservative peak thermal dissipation bound under unresolved ambiguity at $6.00\ \mathrm{A}$:**
   - Under M1: $\dot{Q}_{\mathrm{irr},1} = I_{\mathrm{hi}} \Delta V_1 = 6.00 \times 0.34254 = 2.055\ \mathrm{W}$.
   - Under M2: $\dot{Q}_{\mathrm{irr},2} = I_{\mathrm{hi}} \Delta V_2 = 6.00 \times 0.24804 = 1.488\ \mathrm{W}$.
   Before running the discriminating probe, a thermal screening memo must carry the **conservative upper envelope** ($2.055\ \mathrm{W}$, $+38.1\%$ above M2) rather than optimistically assuming kinetic sub-linearity!

## Discrimination versus physical validation and scope boundaries

Discriminating M2 over M1 with $47\,\sigma$ statistical significance proves only that M2 outperforms M1 within the candidate model pair—it never proves M2 is the complete physical truth! A third unmodeled phenomenon (for example, solid-state concentration polarization or rapid pulse self-heating lowering $R_s(T)$ during a $6\ \mathrm{A}$ draw) could mimic Butler-Volmer curvature and fool a two-model test unless checked via orthogonal frequency-domain EIS and thermal logging. Above all, statistical model discrimination in synthetic battery diagnostics never establishes UL 9540 / UL 9540A thermal-runaway safety, battery-pack certification, NFPA 855 fire clearance, or IEEE 1547 grid-interconnection compliance. All diagnostic datasets, models, and case calculations in this course are strictly original synthetic educational tools.
