# Innate Immune Recognition, Epithelial Barriers, and NF-κB / Inflammasome Kinetics

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Quantitative Anatomy of Innate Barriers and Pattern Recognition

The innate immune system provides rapid, germline-encoded defense before adaptive lymphocytes expand. Epithelial barriers combine tight junctions, mucociliary advection, and secreted antimicrobial peptides (AMPs). When a microbe with intrinsic division rate $r$ encounters barrier AMP killing rate $k_{\text{kill}}$, the viable surface population $N(t)$ obeys linear birth-death balance:

$$\frac{dN}{dt} = (r - k_{\text{kill}}) N(t) \implies N(t) = N_0 \exp\!\left[(r - k_{\text{kill}}) t\right].$$

Containment requires $k_{\text{kill}} > r$. Microbes or injury products crossing the barrier trigger pattern-recognition receptors (PRRs)—Toll-like receptors (TLRs), RIG-I-like receptors (RLRs), cGAS-STING, and cytosolic NOD-like receptors (NLRs)—which detect conserved PAMPs (LPS lipid A, flagellin, dsRNA) and DAMPs (ATP, HMGB1). Because PRRs have fixed specificity, innate discrimination relies on binding kinetics, spatial compartmentalization, and nonlinear signal thresholding.

## 2. Receptor Occupancy, Residence Time, and Hill Signal Switching

For a monomeric PRR binding soluble ligand $L$ at concentration $[L]$ with rates $k_{\text{on}}$ and $k_{\text{off}}$, the dissociation constant is $K_d = k_{\text{off}}/k_{\text{on}}$ and Langmuir occupancy and mean residence time satisfy:

$$\theta = \frac{[L]}{[L] + K_d}, \qquad \tau_{\text{res}} = \frac{1}{k_{\text{off}}}.$$

Downstream receptor dimerization and cooperative adaptor assembly (MyD88 myddosome helices or ASC specks) generate ultrasensitive Hill switching with cooperativity $n > 1$ and half-maximal stimulus $K_{0.5}$:

$$R(S) = R_{\max} \frac{S^n}{S^n + K_{0.5}^n}, \qquad \frac{S_{90}}{S_{10}} = 81^{1/n}.$$

Raising cooperativity from $n = 1$ ($S_{90}/S_{10} = 81$) to $n = 4$ ($S_{90}/S_{10} = 3.00$) converts graded PAMP exposure into a sharp digital commitment.

## 3. NF-κB Negative Feedback and Two-Signal Inflammasome Logic

PRR engagement drives two core kinetic motifs:
1. **NF-κB / IRF pulses:** IKK phosphorylates cytoplasmic $\text{I}\kappa\text{B}\alpha$, targeting it for proteasomal degradation at rate $\gamma_{\text{deg}}$ ($t_{1/2} = \ln(2)/\gamma_{\text{deg}}$). Free NF-κB enters the nucleus to drive cytokine transcription and resynthesis of $\text{I}\kappa\text{B}\alpha$, creating delayed negative feedback.
2. **Two-signal NLRP3 inflammasome AND-gate:** Signal 1 (PRR–NF-κB priming) transcribes pro-IL-1$\beta$ and NLRP3; Signal 2 ($\text{K}^+$ efflux, lysosomal rupture, or mitochondrial ROS) triggers cooperative NLRP3–ASC–caspase-1 speck assembly and gasdermin-D pore formation.

## 4. First-Principles Derivation: PRR Hill Switching, NF-κB Jacobian Oscillations, and Inflammasome Nucleation

### 4.1 Mass-Action PRR Binding and Cooperative Hill Logarithmic Sensitivity

For conserved receptor pool $R_T = [R] + [RL]$ facing excess ligand $[L] \gg R_T$, mass action obeys:

$$\frac{d[RL]}{dt} = k_{\text{on}}(R_T - [RL])[L] - k_{\text{off}}[RL] = k_{\text{on}} R_T [L] - \left(k_{\text{on}}[L] + k_{\text{off}}\right)[RL].$$

Steady state yields $\theta = [L]/([L] + K_d)$ with relaxation rate $k_{\text{obs}} = k_{\text{on}}[L] + k_{\text{off}}$, and unimolecular complex survival $e^{-k_{\text{off}} t}$ integrates to mean dwell time $\tau_{\text{res}} = \int_0^\infty t\,k_{\text{off}} e^{-k_{\text{off}} t}\,dt = 1/k_{\text{off}}$.

For concerted $n$-subunit adaptor assembly $A_0 + n S \rightleftharpoons A_n$ with $K_{0.5}^n = [A_0] S^n/[A_n]$, conservation $[A_0] + [A_n] = A_T$ yields $f(S) = R(S)/R_{\max} = S^n/(S^n + K_{0.5}^n)$. Inverting for $S = K_{0.5}\left[f/(1 - f)\right]^{1/n}$ and evaluating at $f = 0.9$ and $f = 0.1$ directly proves:

$$\frac{S_{90}}{S_{10}} = \left(\frac{0.9/0.1}{0.1/0.9}\right)^{1/n} = 81^{1/n}, \qquad \frac{d \ln\!\left[f/(1 - f)\right]}{d \ln S} = n.$$

Thus local logarithmic sensitivity $\mathcal{S} = d\ln R / d\ln S = n(1 - f)$ equals $n/2$ at the midpoint $S = K_{0.5}$.

### 4.2 NF-κB–IκBα Damped Negative-Feedback Oscillator Jacobian

Normalize nuclear NF-κB fraction $N \in [0, 1]$ and free $\text{I}\kappa\text{B}\alpha$ concentration $I(t)$ under sustained IKK signaling:

$$\frac{dN}{dt} = k_{\text{rel}}(1 - N) - k_{\text{seq}} I N, \qquad \frac{dI}{dt} = k_{\text{syn}} N - \gamma_{\text{deg}} I,$$

where $k_{\text{rel}}$ is nuclear release rate, $k_{\text{seq}}$ is $\text{I}\kappa\text{B}\alpha$ nuclear export/sequestration rate, $k_{\text{syn}}$ is NF-κB-driven $\text{I}\kappa\text{B}\alpha$ synthesis rate, and $\gamma_{\text{deg}}$ is IKK-driven proteasomal turnover. At steady state ($dN/dt = dI/dt = 0$), $\text{I}\kappa\text{B}\alpha$ scales linearly with nuclear NF-κB as $I^* = (k_{\text{syn}}/\gamma_{\text{deg}}) N^*$, reducing the nuclear balance to the quadratic equation:

$$\frac{k_{\text{seq}} k_{\text{syn}}}{\gamma_{\text{deg}}} (N^*)^2 + k_{\text{rel}} N^* - k_{\text{rel}} = 0,$$

which possesses a unique physically admissible root $N^* \in (0, 1)$ because the product of roots is strictly negative ($-\gamma_{\text{deg}} k_{\text{rel}} / (k_{\text{seq}} k_{\text{syn}}) < 0$). Linearizing perturbations $(\delta N, \delta I)^T$ around $(N^*, I^*)$ yields the $2 \times 2$ Jacobian:

$$\mathbf{J} = \begin{pmatrix} -(k_{\text{rel}} + k_{\text{seq}} I^*) & -k_{\text{seq}} N^* \\ k_{\text{syn}} & -\gamma_{\text{deg}} \end{pmatrix} = \begin{pmatrix} -a & -b \\ c & -\gamma_{\text{deg}} \end{pmatrix},$$

with $a = k_{\text{rel}} + k_{\text{seq}} I^* > 0$, $b = k_{\text{seq}} N^* > 0$, and $c = k_{\text{syn}} > 0$. Its trace and determinant are:

$$\text{Tr}(\mathbf{J}) = -(a + \gamma_{\text{deg}}) < 0, \qquad \det(\mathbf{J}) = a\gamma_{\text{deg}} + b c > 0.$$

Both real parts stay negative (guaranteed local stability without an explicit mRNA delay state), but whenever feedback gain $bc$ exceeds critical damping $(a - \gamma_{\text{deg}})^2/4$, the discriminant $\Delta = \text{Tr}(\mathbf{J})^2 - 4\det(\mathbf{J})$ turns negative, producing complex-conjugate damped oscillations:

$$\lambda_{\pm} = -\frac{a + \gamma_{\text{deg}}}{2} \pm i\,\omega_d, \qquad \omega_d = \frac{1}{2}\sqrt{4\det(\mathbf{J}) - \text{Tr}(\mathbf{J})^2}, \qquad T_d = \frac{2\pi}{\omega_d}.$$

Strong transcriptional feedback $bc$ therefore sets the classic $\sim 90\text{–}120\text{ min}$ damped NF-κB nuclear pulse period while $\gamma_{\text{deg}}$ controls damping and release speed.

### 4.3 Cooperative NLRP3 Inflammasome Nucleation Threshold

NLRP3–ASC speck formation operates as nucleation-limited polymerization. When $m$ primed NLRP3 monomers (cytosolic density $c$) reversibly form an $m$-subunit pre-nucleus (equilibrium constant $K_{\text{nuc}} \propto \exp\![\,-\Delta G^\ddagger/(k_B T)]$) before irreversible ASC filament elongation at rate $k_{\text{elong}}$, steady nucleation rate obeys:

$$J_{\text{nuc}} = k_{\text{elong}} K_{\text{nuc}} c^m = J_0 \left(\frac{c}{c_{\text{crit}}}\right)^m, \qquad c_{\text{crit}} = \left(\frac{J_0}{k_{\text{elong}} K_{\text{nuc}}}\right)^{1/m}.$$

Signal 1 priming elevates monomer density $c$ and pro-IL-1$\beta$ substrate; Signal 2 lowers activation barrier $\Delta G^\ddagger$, dropping $c_{\text{crit}}$ exponentially. Specifically, if Signal 2 reduces the nucleation barrier by $\Delta\Delta G^\ddagger > 0$, the critical priming concentration falls by the Boltzmann factor $\exp\![\,-\Delta\Delta G^\ddagger/(m k_B T)]$, while overall caspase-1 IL-1$\beta$ maturation velocity obeys the multiplicative two-signal AND-gate product $v_{\text{IL-1}\beta} \propto [\text{pro-IL-1}\beta] \cdot J_{\text{nuc}}/(J_{\text{nuc}} + k_{\text{clear,speck}})$. Because $m \approx 6\text{–}10$, speck nucleation switches digitally from quiescent ($c < c_{\text{crit}}$) to irreversible pyroptotic commitment ($c > c_{\text{crit}}$).

## 5. Worked Example: Synthetic PRR-NF-κB Switch `SynthTLR-1`

Consider synthetic sensor `SynthTLR-1` at $[L] = 12.0\text{ nM}$ with $k_{\text{on}} = 2.5 \times 10^5\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 1.5 \times 10^{-3}\text{ s}^{-1}$, and Hill reporter ($R_{\max} = 100\text{ AU}$, $K_{0.5} = 0.40$, $n = 3$) driven by $S = \theta$.

1. **Affinity and dwell time:** $K_d = (1.5 \times 10^{-3})/(2.5 \times 10^5) = 6.00\text{ nM}$, $\tau_{\text{res}} = 666.7\text{ s}$.
2. **Occupancy and Hill output:** $\theta = 12.0/(12.0 + 6.00) = 0.6667$; $R(\theta) = 100 \times 0.6667^3/(0.6667^3 + 0.40^3) = 82.24\text{ AU}$; $S_{90}/S_{10} = 81^{1/3} = 4.327$.
3. **$\text{I}\kappa\text{B}\alpha$ decay and damped period:** At $\gamma_{\text{deg}} = 0.0462\text{ min}^{-1}$, $t_{1/2} = \ln(2)/0.0462 = 15.0\text{ min}$. Pairing with $a = 0.0338\text{ min}^{-1}$ and $bc = 0.0036\text{ min}^{-2}$ gives $\text{Tr}(\mathbf{J}) = -0.0800\text{ min}^{-1}$, $\det(\mathbf{J}) = 0.00516\text{ min}^{-2}$, $\omega_d = 0.0597\text{ rad/min}$, and $T_d = 105.3\text{ min}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Innate Kinetic Regime | Controlling Parameter / Criterion | Scaling Law | Dynamical Behavior |
| --- | --- | --- | --- |
| Barrier AMP containment | $k_{\text{kill}}/r > 1$ | $N(t) = N_0 e^{(r - k_{\text{kill}})t}$ | Exponential microbial clearance prior to epithelial breach |
| Non-cooperative PRR | $n = 1$, $[L] \sim K_d$ | $S_{90}/S_{10} = 81$ | Graded linear-like response; weak background filtering |
| Cooperative myddosome | $n \approx 3\text{–}4$ | $S_{90}/S_{10} = 81^{1/n} \approx 3.0\text{–}4.3$ | Ultrasensitive rejection of sub-threshold commensal PAMPs |
| Overdamped NF-κB loop | $4bc \le (a - \gamma_{\text{deg}})^2$ | Real $\lambda_{\pm} < 0$ | Monotonic nuclear adaptation without secondary pulses |
| Underdamped NF-κB loop | $4bc > (a - \gamma_{\text{deg}})^2$ | $T_d = \frac{4\pi}{\sqrt{4bc - (a - \gamma_{\text{deg}})^2}}$ | Damped ~100 min pulses encoding stimulus persistence |
| NLRP3 nucleation gate | $c/c_{\text{crit}} > 1$, $m \ge 6$ | $J_{\text{nuc}} \propto (c/c_{\text{crit}})^m$ | Digital two-signal AND-gate guarding pyroptotic commitment |

## 7. Model Breakdown & Experimental Confounders

Well-mixed Langmuir-Hill and two-variable NF-κB models break down under four confounders:
1. **Ligand depletion and endosomal routing:** When receptor density exceeds $K_d$, free $[L]$ depletes below added ligand, shifting apparent $K_d$ upward; endosomal TLR4 internalization also separates early MyD88 and delayed TRIF waves.
2. **mRNA transcriptional delay and A20 feedback:** Explicit $\text{I}\kappa\text{B}\alpha$ mRNA synthesis delays enable sustained Hopf oscillations, while inducible A20 deubiquitinase attenuates IKK and chromatin remodeling enforces endotoxin tolerance.
3. **Population averaging of asynchronous single cells:** Bulk luciferase or blot readouts average over out-of-phase NF-κB pulses and binary single-cell ASC specks, artificially lowering apparent cooperativity ($n_{\text{pop}} \ll n_{\text{cell}}$).
4. **Non-operational scope boundaries:** All parameters (`SynthTLR-1`) are synthetic teaching examples; no clinical immunotherapy guidance, human dosing protocols, diagnostic cutoffs, or wet-lab stimulation recipes are included.
