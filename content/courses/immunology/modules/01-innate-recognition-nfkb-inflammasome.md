# Innate Immune Recognition, Epithelial Barriers, and NF-κB / Inflammasome Kinetics

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Quantitative Anatomy of Innate Barriers and Pattern Recognition

The innate immune system provides rapid, germ-line-encoded defense before antigen-specific lymphocytes expand. Physically and chemically, epithelial surfaces act as reactive barriers: tight junctions restrict paracellular transit, mucociliary advection clears particulates on minutes-to-hours timescales, and secreted antimicrobial peptides (AMPs) impose first-order surface killing. When a microbe with intrinsic division rate $r$ encounters a barrier AMP killing rate $k_{\text{kill}}$, the viable surface population $N(t)$ evolves under linear birth-death balance:

$$\frac{dN}{dt} = (r - k_{\text{kill}}) N(t) \implies N(t) = N_0 \exp\!\left[(r - k_{\text{kill}}) t\right].$$

Barrier containment requires $k_{\text{kill}} > r$. Once microorganisms or tissue-injury products cross the epithelium, host cells detect conserved microbe-associated molecular patterns (PAMPs, such as lipopolysaccharide lipid A, flagellin, or double-stranded RNA) and host-derived damage-associated molecular patterns (DAMPs, such as extracellular ATP or HMGB1) via pattern-recognition receptors (PRRs), including Toll-like receptors (TLRs), RIG-I-like receptors (RLRs), cGAS-STING sensors, and cytosolic NOD-like receptors (NLRs).

Unlike adaptive antigen receptors that undergo somatic rearrangement, PRRs operate with fixed specificity over conserved molecular motifs. Consequently, innate discrimination depends heavily on receptor binding thermodynamics, spatial compartmentalization (plasma membrane vs. endosomal lumen vs. cytosol), and nonlinear intracellular signal integration that prevents false alarms from sub-threshold background ligand fluctuations.

## 2. Receptor Occupancy, Residence Time, and Hill Signal Switching

For a monomeric PRR binding a soluble PAMP ligand $L$ at concentration $[L]$ with association rate $k_{\text{on}}$ and dissociation rate $k_{\text{off}}$, the equilibrium dissociation constant is $K_d = k_{\text{off}} / k_{\text{on}}$ and the fractional receptor occupancy $\theta$ follows the Langmuir isotherm:

$$\theta = \frac{[L]}{[L] + K_d}, \qquad \tau_{\text{res}} = \frac{1}{k_{\text{off}}},$$

where $\tau_{\text{res}}$ is the mean complex residence time. When downstream signaling requires receptor dimerization (as in TLR4-MD-2 complexes) and cooperative adaptor assembly (MyD88 myddosome helical oligomers or ASC specks), transcriptional or proteolytic output $R(S)$ exhibits ultrasensitive Hill switching with effective cooperativity $n > 1$ and half-maximal stimulus $K_{0.5}$:

$$R(S) = R_{\max} \frac{S^n}{S^n + K_{0.5}^n}.$$

The logarithmic sensitivity of a Hill switch narrows the transition window exponentially as $n$ rises. Specifically, the stimulus ratio required to drive response from 10% ($R/R_{\max} = 0.1$) to 90% ($R/R_{\max} = 0.9$) is:

$$\frac{S_{90}}{S_{10}} = 81^{1/n}.$$

For a non-cooperative Michaelis-Menten curve ($n = 1$), $S_{90}/S_{10} = 81$, meaning nearly two orders of magnitude in ligand concentration separate weak and strong activation. For a cooperative myddosome or inflammasome assembly with $n = 4$, $S_{90}/S_{10} = 81^{1/4} = 3.00$, converting graded PAMP exposure into a sharp digital commitment.

## 3. NF-κB Negative Feedback and Two-Signal Inflammasome Logic

PRR engagement bifurcates into two major kinetic motifs:
1. **Transcriptional NF-κB and IRF pulses:** MyD88/TRIF recruitment activates the IKK complex, which phosphorylates the cytoplasmic inhibitor $\text{I}\kappa\text{B}\alpha$, targeting it for proteasomal degradation with rate $\gamma_{\text{deg}}$ (mean lifetime $\tau_{\text{I}\kappa\text{B}} = 1/\gamma_{\text{deg}}$ and half-life $t_{1/2} = \ln(2)/\gamma_{\text{deg}}$). Free NF-κB translocates to the nucleus and induces cytokine transcription—and simultaneously drives resynthesis of its own inhibitor $\text{I}\kappa\text{B}\alpha$, creating a delayed negative-feedback loop capable of damped or sustained oscillations.
2. **Two-signal NLRP3 inflammasome AND-gate:** Cytosolic IL-1$\beta$ maturation requires two sequential inputs. Signal 1 (PRR-NF-κB priming) induces transcriptional accumulation of pro-IL-1$\beta$ and NLRP3 above a minimum priming threshold. Signal 2 (potassium efflux, lysosomal rupture, or mitochondrial ROS) triggers cooperative oligomerization of NLRP3, ASC, and pro-caspase-1 into a supramolecular speck, driving autocatalytic caspase-1 activation and gasdermin-D pore formation. Without Signal 1, Signal 2 finds negligible substrate; without Signal 2, pro-IL-1$\beta$ remains un-cleaved.

## 4. Worked Example: Synthetic PRR-NF-κB Switch `SynthTLR-1`

Consider a synthetic innate sensor `SynthTLR-1` responding to PAMP concentration $[L] = 12.0\text{ nM}$ with $k_{\text{on}} = 2.5 \times 10^5\text{ M}^{-1}\text{s}^{-1}$ and $k_{\text{off}} = 1.5 \times 10^{-3}\text{ s}^{-1}$. Downstream NF-κB reporter activity obeys a Hill function with $R_{\max} = 100\text{ AU}$, $K_{0.5} = 0.40$, and cooperativity $n = 3$ evaluated on fractional occupancy $S = \theta$.

1. **Equilibrium dissociation constant and residence time:**
   $$K_d = \frac{1.5 \times 10^{-3}\text{ s}^{-1}}{2.5 \times 10^5\text{ M}^{-1}\text{s}^{-1}} = 6.0 \times 10^{-9}\text{ M} = 6.00\text{ nM}, \qquad \tau_{\text{res}} = \frac{1}{1.5 \times 10^{-3}} = 666.7\text{ s}.$$
2. **Fractional occupancy:** At $[L] = 12.0\text{ nM}$,
   $$\theta = \frac{12.0}{12.0 + 6.00} = \frac{12.0}{18.0} = 0.6667.$$
3. **Hill signaling output:**
   $$R(\theta) = 100 \frac{0.6667^3}{0.6667^3 + 0.40^3} = 100 \frac{0.2963}{0.2963 + 0.0640} = 82.24\text{ AU}.$$
4. **Transition sharpness:** With $n = 3$, $S_{90}/S_{10} = 81^{1/3} = 4.327$.
5. **Inhibitor decay check:** If activated IKK degrades $\text{I}\kappa\text{B}\alpha$ at $\gamma_{\text{deg}} = 0.0462\text{ min}^{-1}$, its half-life is $t_{1/2} = \ln(2)/0.0462 = 15.0\text{ min}$, setting the delay timescale for nuclear NF-κB release.

## 5. Model Assumptions and Non-Operational Boundaries

Langmuir-Hill PRR models assume well-mixed ligand access, equilibrium receptor binding faster than transcriptional accumulation, and single-species cooperativity without receptor internalization or endotoxin-tolerance chromatin remodeling. All parameters and constructs above (`SynthTLR-1`) are synthetic mathematical teaching examples; this reading contains no clinical immunotherapy guidance, human dosing protocols, diagnostic cutoffs, or wet-lab stimulation recipes.
