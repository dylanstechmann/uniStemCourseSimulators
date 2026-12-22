# Cumulative quantitative process–microstructure–property synthesis

**Status:** Original integrative coursework assignment in partial Materials Science 0.3.0; unreviewed, ungraded and formative-only. All candidate lots, diffraction peaks, diffusion parameters, corrosion budgets and Weibull parameters are original synthetic fictional teaching constructions. No heat-treatment recipe, instrument operating procedure, fabrication settings, standard-specific compliance or material approval is provided.

## Learning objectives

1. Recompute coupled XRD lattice, nonsteady diffusion depth, functional/corrosion budget and Weibull brittle-failure relationships across synthetic candidate lots.
2. Screen candidate lots against explicit hard constraints while preserving blank/missing fields as unknown rather than zero.
3. Synthesize process–microstructure–property trade-offs and unresolved evidence gates in a bounded engineering dossier.

## Assignment brief and synthetic lot ledger

This cumulative synthesis assignment integrates Modules 1–11 across crystallography, transient diffusion, solution thermodynamics, functional electronic/optical/magnetic limits, electrochemical corrosion budgets and brittle fracture statistics. No physical experiment, external CSV upload or software execution is required; every input is supplied in the original synthetic table below. All values are `synthetic-original` teaching models, and **missing evidence remains unknown**.

For this fictional synthesis exercise, four candidate lots (`Lot S1` through `Lot S4`) are evaluated against stipulated teaching gates:
- **Diffusion depth gate:** characteristic nonsteady diffusion depth $2\sqrt{Dt} \ge 0.35\text{ mm}$.
- **Corrosion budget gate:** uniform model anodic current density $i_{\text{corr}} \le 0.25\text{ A/m}^2$ under the stipulated aqueous test model.
- **Brittle survival gate:** Weibull failure probability $P_f(\sigma) = 1 - \exp\!\left[-\left(\frac{\sigma}{\sigma_0}\right)^m\right]$ at reference tensile stress $\sigma = 125\text{ MPa}$ must satisfy $P_f \le 10\%$, where $\sigma_0$ is the Weibull characteristic strength and $m$ is the Weibull modulus.
- **Evidence completeness gate:** every channel required for screening must have a recorded non-blank value; a blank entry cannot be imputed as zero or copied from another lot.

| Lot ID | Fictional class | XRD peak (cubic $(hkl)$, $2\theta$ at $\lambda = 0.154\text{ nm}$) | Diffusion model ($D$ in $\text{m}^2/\text{s}$, $t$ in s) | Corrosion current density $i_{\text{corr}}$ ($\text{A/m}^2$) | Weibull parameters ($\sigma_0$, $m$) | Record status |
| --- | --- | --- | --- | --- | --- | --- |
| `Lot S1` | Fictional fcc alloy | $(200)$, $2\theta = 50.0^\circ$ | $D = 2.5 \times 10^{-11}$, $t = 3600$ | $0.18$ | $\sigma_0 = 280\text{ MPa}$, $m = 6$ | Complete synthetic inputs |
| `Lot S2` | Fictional surface-treated steel | $(110)$, $2\theta = 44.5^\circ$ | $D = 1.6 \times 10^{-11}$, $t = 2500$ | $0.42$ | $\sigma_0 = 320\text{ MPa}$, $m = 8$ | Complete synthetic inputs |
| `Lot S3` | Fictional technical ceramic | $(111)$, $2\theta = 38.0^\circ$ | $D = 1.2 \times 10^{-11}$, $t = 4900$ | $0.05$ | $\sigma_0 = 250\text{ MPa}$, $m = 4$ | Complete synthetic inputs |
| `Lot S4` | Fictional doped oxide | $(200)$, $2\theta = 48.0^\circ$ | $D = 2.0 \times 10^{-11}$, $t = 3200$ | *(blank)* | $\sigma_0 = 240\text{ MPa}$, $m = 5$ | `corrosion-evidence-unknown` |

## Required quantitative audit tasks

**1. Recompute cubic XRD lattice parameters.** For each lot, halve $2\theta$ to obtain $\theta$, compute first-order interplanar spacing $d = \lambda / [2\sin(\theta)]$, and then—only because the cubic $(hkl)$ index is stipulated—compute $a = d\sqrt{h^2 + k^2 + l^2}$. For `Lot S1`, the $(200)$ reflection at $2\theta = 50.0^\circ$ ($\theta = 25.0^\circ$) gives $d = 0.154 / [2\sin(25.0^\circ)] = 0.1821975\dots\text{ nm}$ and $a = d\sqrt{2^2 + 0^2 + 0^2} = 2d = \mathbf{0.364395\dots\text{ nm}}$. Remember that a single diffraction peak never uniquely identifies chemical composition, phase purity or residual stress.

**2. Recompute nonsteady diffusion length scales.** Compute $2\sqrt{Dt}$ in millimeters for every lot and check the $0.35\text{ mm}$ gate. For `Lot S2`, $Dt = 1.6 \times 10^{-11} \times 2500 = 4.0 \times 10^{-8}\text{ m}^2$, so $\sqrt{Dt} = 2.0 \times 10^{-4}\text{ m} = 0.20\text{ mm}$ and $2\sqrt{Dt} = \mathbf{0.40\text{ mm}}$, passing the $0.35\text{ mm}$ synthetic threshold. Verify `Lot S1` ($0.60\text{ mm}$), `Lot S3` ($\approx 0.485\text{ mm}$) and `Lot S4` ($\approx 0.506\text{ mm}$), while documenting that $2\sqrt{Dt}$ assumes constant $D$, semi-infinite geometry and absence of moving phase boundaries or grain-boundary short circuits.

**3. Evaluate Weibull failure probability and corrosion budgets.** Under the weakest-link Weibull model at reference stress $\sigma = 125\text{ MPa}$, failure probability is $P_f = 1 - \exp[-(\sigma / \sigma_0)^m]$. For `Lot S3` ($\sigma_0 = 250\text{ MPa}$, $m = 4$), the stress ratio is $125 / 250 = 0.50$, so $(0.50)^4 = 0.0625$ and:

$$P_f = 1 - \exp(-0.0625) = 0.0605869\dots \implies \mathbf{6.05869\dots\%}$$

This meets the $10\%$ synthetic threshold, whereas a lower Weibull modulus $m$ or higher applied stress rapidly inflates scatter and failure risk. Notice also that `Lot S2` fails the $0.25\text{ A/m}^2$ corrosion budget ($0.42 > 0.25$), so its high Weibull modulus ($m = 8$) cannot rescue it from failing the hard corrosion constraint. Meanwhile, `Lot S4` has a blank `corrosion-evidence-unknown` cell; it cannot pass the corrosion gate, nor may its blank entry be entered as zero.

**4. Reconcile functional trade-offs, Ashby selection indices, and unresolved evidence.** In your written synthesis, compare eligible lots (`Lot S1` and `Lot S3`) without collapsing different physical channels into a single weighted score. Where lightweight bending stiffness is evaluated alongside hard gates, recall from Module 1 that minimizing mass for a stiffness-limited square-section beam maximizes the Ashby performance index $M_{\text{beam}} = E^{1/2}/\rho$ rather than linear specific stiffness $E/\rho$; an attractive performance index never waives a failed corrosion, diffusion, or Weibull gate. Explain why `Lot S3` (lower $i_{\text{corr}}$, higher $P_f$) and `Lot S1` (higher $i_{\text{corr}}$, much lower $P_f$ at $\sigma = 125\text{ MPa}$) represent distinct failure modes: uniform anodic mass loss versus flaw-sensitive brittle scatter. Also note what remains unmeasured for every lot: cyclic fatigue ($S$–$N$ or crack growth), localized pitting/crevice thresholds ($E_{\text{pit}}$), dielectric/optical/magnetic spectra, spinodal stability under long-term thermal exposure, and joining behavior.

## Submission checklist and honest boundaries

A complete self-checked dossier includes all four recomputed $d$ and $a$ values, all four $2\sqrt{Dt}$ values, all Weibull probabilities, explicit disqualification of `Lot S2`, retention of `Lot S4` as `corrosion-evidence-unknown`, and explicit non-operational disclaimers. This synthesis assignment awards zero summative points and confers no standard-specific compliance, component certification or material approval.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/), [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) and [MIT 3.024 Spring 2013 syllabus](https://ocw.mit.edu/courses/3-024-electronic-optical-and-magnetic-properties-of-materials-spring-2013/pages/syllabus/) remain link-only scope comparators. No third-party problem, dataset, instrument procedure or thermal processing recipe is imported.
