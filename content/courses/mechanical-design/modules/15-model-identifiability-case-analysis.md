# Case Analysis: Model Discrimination and Parameter Identifiability in Synthetic Mechanical Assemblies

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental testing protocol, PE licensure claim, or product certification.

## 1. Why Scalar Agreement Masks Degenerate Parameters

Matching a single scalar measurement does not validate the underlying physical parameters of a mechanical design model. Consider three pervasive degeneracies in machine design:

1. **Notch Factor vs. Endurance Limit ($K_f$ vs. $S_e$):** At one fixed fluctuating stress pair $(\sigma_{a,\text{nom}}, \sigma_{m,\text{nom}})$, Modified Goodman gives $1/n_f = K_f(\sigma_{a,\text{nom}}/S_e + \sigma_{m,\text{nom}}/S_{ut})$, a single scalar equation in two unknowns $(K_f, S_e)$. Infinitely many pairs $(K_f, S_e)$ fit that single test point identically—yet predict sharply different safety margins once the mean-to-alternating stress ratio changes!
2. **Bolt Preload vs. Joint Stiffness ($F_i$ vs. $C$):** Measuring bolt tension $F_b = F_i + C P$ at a single external load $P$ leaves $(F_i, C)$ completely unidentifiable along a straight line of intercept $F_i$ and slope $C$. Two assemblies matching $F_b = 56.0\text{ kN}$ at $P = 24.0\text{ kN}$ can separate at radically different overload levels.
3. **Rolling Bearing Load vs. Reliability ($C_{10}$ vs. $a_1$):** Observing one failed bearing life at one load cannot distinguish intrinsic capacity $C_{10}$ from Weibull scatter $a_1$ or hidden axial misalignment $F_a$.

## 2. Designing Orthogonal Perturbations to Break Degeneracy

Identifiability requires varying the independent excitation variables along orthogonal axes:
- **Varying stress ratio $R = \sigma_{\min}/\sigma_{\max}$** (comparing pure reversed bending $\sigma_m = 0$ against high mean tension) separates $K_f/S_e$ from $K_f/S_{ut}$, and testing an unnotched smooth bar ($K_t = 1$) isolates $S_e$ directly from $K_f$.
- **Sweeping external joint load $P$ across multiple steps** below separation measures slope $C = dF_b/dP$ directly, pinning down $F_i = F_b(0)$ by extrapolation.
- **Varying radial load $P$ across two levels** tests whether bearing life obeys $L \propto P^{-3}$ or reveals secondary misalignment/lubrication regimes.

## 3. Worked Example: Separating Degenerate Fatigue and Bolt Models

Compare two synthetic fatigue models ($S_{ut} = 600\text{ MPa}$): **M1** ($K_f = 1.60, S_e = 320\text{ MPa}$) and **M2** ($K_f = 1.20, S_e = 200\text{ MPa}$):

1. **Single-point degeneracy at $(\sigma_{a,\text{nom}} = 100, \sigma_{m,\text{nom}} = 150\text{ MPa})$:**
   - M1: $1/n_f = 160/320 + 240/600 = 0.50 + 0.40 = 0.90 \implies n_f = 1.111$.
   - M2: $1/n_f = 120/200 + 180/600 = 0.60 + 0.30 = 0.90 \implies n_f = 1.111$.
2. **Orthogonal probe at pure reversed bending $(\sigma_{a,\text{nom}} = 150, \sigma_{m,\text{nom}} = 0)$:**
   - M1 predicts $n_f = 320 / 240 = 1.333$, whereas M2 predicts $n_f = 200 / 180 = 1.111$—a clean $20\%$ separation!
3. **Bolt-stiffness degeneracy:** Joint **J1** ($F_i = 50.0\text{ kN}, C = 0.25$) and **J2** ($F_i = 46.4\text{ kN}, C = 0.40$) both read $F_b = 56.0\text{ kN}$ at $P = 24.0\text{ kN}$, yet diverge by $|65.6 - 62.0| = 3.6\text{ kN}$ at $P = 48.0\text{ kN}$.

## 4. Model Assumptions and Scope Boundaries

Mathematical identifiability demonstrates only that an equation set is uniquely invertible given noiseless multi-point sweeps; real experimental identification requires statistical uncertainty bounds and controlled calibration. This case analysis excludes PE licensure sign-off, product certification, and clinical/implant design claims.
