# Capsid Stoichiometry, Empty/Full Mass Balances, and UV $A_{260}/A_{280}$ Deconvolution

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Capsid Subunit Stoichiometry and Empty vs. Full Molecular Mass

Icosahedral AAV capsids assemble from $N_{\text{sub}} = 60$ viral protein (VP) monomers arranged in a canonical approximate molar ratio of $\text{VP1}:\text{VP2}:\text{VP3} = 1:1:10$ (nominally $5$ copies of VP1, $5$ of VP2, and $50$ of VP3 per $T = 1$ capsid). Given monomer molecular masses $M_{\text{VP1}}$, $M_{\text{VP2}}$, and $M_{\text{VP3}}$, the empty capsid protein shell mass is:

$$M_{\text{empty}} = n_1 M_{\text{VP1}} + n_2 M_{\text{VP2}} + n_3 M_{\text{VP3}}.$$

A full capsid encapsidates an additional single-stranded DNA genome of length $L_{\text{nt}}$ nucleotides (mean nucleotide residue mass $\approx 330\text{ Da/nt}$), adding genome mass $M_{\text{DNA}} = 330\,L_{\text{nt}}$ to give total particle mass $M_{\text{full}} = M_{\text{empty}} + M_{\text{DNA}}$. Because empty and full capsids share identical exterior amino-acid surfaces yet differ substantially in mass, net internal charge, and buoyant density, purification trains yield mixtures characterized by the molar **full-capsid fraction**:

$$f_{\text{full}} = \frac{N_{\text{full}}}{N_{\text{full}} + N_{\text{empty}}}, \qquad \frac{E}{F} = \frac{N_{\text{empty}}}{N_{\text{full}}} = \frac{1 - f_{\text{full}}}{f_{\text{full}}}.$$

## 2. Dual-Wavelength UV $A_{260}/A_{280}$ Deconvolution and Chromatography Mass Balances

Under Beer–Lambert additivity in contaminant-free buffer, empty capsids (extinction ratio $R_E = \varepsilon_{260,E}/\varepsilon_{280,E} \approx 0.60$) and full capsids ($R_F = \varepsilon_{260,F}/\varepsilon_{280,F} \approx 1.35$, with $280\text{ nm}$ ssDNA enhancement $\alpha = \varepsilon_{280,F}/\varepsilon_{280,E} > 1$) mix nonlinearly into observed ratio $R_{\text{obs}} = A_{260}/A_{280}$:

$$R_{\text{obs}} = \frac{(1 - f_{\text{full}})\,R_E + f_{\text{full}}\,\alpha\,R_F}{(1 - f_{\text{full}}) + f_{\text{full}}\,\alpha} \iff f_{\text{full}} = \frac{R_{\text{obs}} - R_E}{(R_{\text{obs}} - R_E) + \alpha\,(R_F - R_{\text{obs}})}.$$

Because $\alpha > 1$, naive linear interpolation $(R_{\text{obs}} - R_E)/(R_F - R_E)$ systematically **overestimates** $f_{\text{full}}$. Across a multi-step polishing train, cumulative yield is $Y_{\text{tot}} = \prod_i Y_i$ while differential retention ($r_{\text{empty}} < r_{\text{full}}$) updates the empty-to-full ratio as $(E/F)_{\text{out}} = (E/F)_{\text{in}}\,(r_{\text{empty}}/r_{\text{full}})$.

## 3. First-Principles Derivation: Spectral Matrix Deconvolution, Svedberg AUC Separation, and Beer–Lambert Error Propagation

### 3.1 Two-Component Beer–Lambert Matrix System and Exact Naive-Interpolation Bias

Write the Beer–Lambert law for molar concentrations $c_E$ (empty capsids) and $c_F$ (full capsids) at optical path length $\ell$ as a $2 \times 2$ linear spectral mixing system:

$$\begin{pmatrix} A_{260} \\ A_{280} \end{pmatrix} = \ell \begin{pmatrix} \varepsilon_{260,E} & \varepsilon_{260,F} \\ \varepsilon_{280,E} & \varepsilon_{280,F} \end{pmatrix} \begin{pmatrix} c_E \\ c_F \end{pmatrix} = \ell\,\varepsilon_{280,E} \begin{pmatrix} R_E & \alpha R_F \\ 1 & \alpha \end{pmatrix} \begin{pmatrix} c_E \\ c_F \end{pmatrix}.$$

Inverting the $2 \times 2$ extinction matrix (whose determinant is $\det = \alpha(R_E - R_F) \neq 0$ whenever $R_F \neq R_E$) resolves absolute molar concentrations directly:

$$c_E = \frac{\alpha R_F A_{280} - \alpha A_{260}}{\ell\,\varepsilon_{280,E}\,\alpha\,(R_F - R_E)} = \frac{R_F A_{280} - A_{260}}{\ell\,\varepsilon_{280,E}\,(R_F - R_E)}, \qquad c_F = \frac{A_{260} - R_E A_{280}}{\ell\,\varepsilon_{280,E}\,\alpha\,(R_F - R_E)}.$$

Forming the molar ratio $f_{\text{full}} = \frac{c_F}{c_E + c_F}$ cancels both path length $\ell$ and absolute protein extinction $\varepsilon_{280,E}$, leaving only the dimensionless absorbance ratio $R_{\text{obs}} = A_{260}/A_{280}$:

$$f_{\text{full}} = \frac{\frac{1}{\alpha}(R_{\text{obs}} - R_E)}{(R_F - R_{\text{obs}}) + \frac{1}{\alpha}(R_{\text{obs}} - R_E)} = \frac{R_{\text{obs}} - R_E}{(R_{\text{obs}} - R_E) + \alpha\,(R_F - R_{\text{obs}})}.$$

To quantify the exact analytical error of naive linear interpolation $f_{\text{naive}} = \frac{R_{\text{obs}} - R_E}{R_F - R_E}$, substitute $R_{\text{obs}} - R_E = \frac{\alpha f_{\text{full}}(R_F - R_E)}{1 + (\alpha - 1)f_{\text{full}}}$ into $f_{\text{naive}}$:

$$f_{\text{naive}} = \frac{\alpha\,f_{\text{full}}}{1 + (\alpha - 1)\,f_{\text{full}}} \implies \Delta f_{\text{naive}} = f_{\text{naive}} - f_{\text{full}} = \frac{(\alpha - 1)\,f_{\text{full}}\,(1 - f_{\text{full}})}{1 + (\alpha - 1)\,f_{\text{full}}}.$$

Since $\alpha > 1$, $\Delta f_{\text{naive}} > 0$ strictly for every $f_{\text{full}} \in (0, 1)$, peaking at $f_{\text{full}}^* = \frac{1}{1 + \sqrt{\alpha}}$ with maximum absolute overestimation $\Delta f_{\text{naive,max}} = \frac{\sqrt{\alpha} - 1}{\sqrt{\alpha} + 1}$ (for $\alpha = 1.25$, $+5.57$ percentage points at $f_{\text{full}}^* = 0.472$!).

### 3.2 Analytical Ultracentrifugation (AUC) Svedberg Sedimentation Contrast

Because two-wavelength UV measures only two scalar absorbances ($A_{260}, A_{280}$), it can resolve at most two species ($c_E, c_F$) and cannot distinguish a $50:50$ mixture of empty and full capsids from $100\%$ half-filled intermediate capsids! Analytical ultracentrifugation (AUC) breaks this degeneracy by separating particles along their sedimentation coefficient $s$ governed by the **Svedberg equation**:

$$s = \frac{M\,(1 - \bar{v}\,\rho)}{N_A\,f_{\text{drag}}},$$

where $M$ is particle molar mass, $\bar{v}$ is particle partial specific volume, $\rho$ is solvent density ($\approx 1.00\text{ g/mL}$), $N_A$ is Avogadro's number, and $f_{\text{drag}} = 6\pi\eta R_h$ is Stokes hydrodynamic drag. Because the ssDNA genome resides *inside* the rigid icosahedral shell, empty and full capsids share almost identical outer hydrodynamic radius $R_h$ (so $f_{\text{drag},F} \approx f_{\text{drag},E}$). Meanwhile, DNA is far denser than protein ($\bar{v}_{\text{DNA}} \approx 0.55\text{ mL/g}$ vs. $\bar{v}_{\text{prot}} \approx 0.73\text{ mL/g}$), giving a mass-weighted partial specific volume $\bar{v}_F = (M_E \bar{v}_{\text{prot}} + M_{\text{DNA}} \bar{v}_{\text{DNA}}) / M_F$ and boosting buoyant mass $(1 - \bar{v}_F \rho) M_F = M_E(1 - \bar{v}_{\text{prot}}\rho) + M_{\text{DNA}}(1 - \bar{v}_{\text{DNA}}\rho)$! Dividing full by empty sedimentation coefficients proves the large physical resolution ratio:

$$\frac{s_F}{s_E} \approx \frac{M_E(1 - \bar{v}_{\text{prot}}\rho) + M_{\text{DNA}}(1 - \bar{v}_{\text{DNA}}\rho)}{M_E(1 - \bar{v}_{\text{prot}}\rho)} = 1 + \frac{M_{\text{DNA}}}{M_E}\,\frac{1 - \bar{v}_{\text{DNA}}\rho}{1 - \bar{v}_{\text{prot}}\rho}.$$

For $M_{\text{DNA}}/M_E \approx 0.39$ and $(1 - 0.55)/(1 - 0.73) = 1.67$, $s_F/s_E \approx 1.65$ (e.g., $\sim 62\text{ S}$ empty vs. $\sim 102\text{ S}$ full), cleanly separating empty, partial ($\sim 75\text{–}88\text{ S}$), and full capsids in $c(s)$ boundary distributions.

### 3.3 Beer–Lambert Differential Error Propagation

Because $f_{\text{full}}(R_{\text{obs}})$ is a nonlinear rational function, small spectrophotometric noise $\sigma_{R}$ in $R_{\text{obs}} = A_{260}/A_{280}$ does not propagate uniformly across purity levels. Differentiating $f_{\text{full}} = \frac{u}{u + \alpha v}$ where $u = R_{\text{obs}} - R_E$ ($du/dR_{\text{obs}} = 1$) and $v = R_F - R_{\text{obs}}$ ($dv/dR_{\text{obs}} = -1$) by the quotient rule gives:

$$\frac{\partial f_{\text{full}}}{\partial R_{\text{obs}}} = \frac{(u + \alpha v)(1) - u(1 - \alpha)}{(u + \alpha v)^2} = \frac{\alpha\,(u + v)}{(u + \alpha v)^2} = \frac{\alpha\,(R_F - R_E)}{\left[(R_{\text{obs}} - R_E) + \alpha\,(R_F - R_{\text{obs}})\right]^2}.$$

First-order uncertainty propagation gives:

$$\sigma_{f_{\text{full}}} = \left|\frac{\partial f_{\text{full}}}{\partial R_{\text{obs}}}\right|\,\sigma_{R_{\text{obs}}}.$$

Evaluate the endpoints to see the asymmetric error magnification: at pure empty capsids ($R_{\text{obs}} = R_E$), $\frac{\partial f_{\text{full}}}{\partial R_{\text{obs}}} = \frac{1}{\alpha(R_F - R_E)}$, whereas at pure full capsids ($R_{\text{obs}} = R_F$), $\frac{\partial f_{\text{full}}}{\partial R_{\text{obs}}} = \frac{\alpha}{R_F - R_E}$—a factor of $\alpha^2$ higher noise amplification precisely in the high-purity ($f_{\text{full}} \to 1$) regime where quality-control thresholds sit!

## 4. Worked Example: Capsid Mass, UV Deconvolution, Error Propagation, and Polishing Balance

Consider a synthetic AAV capsid with $5$ VP1 ($82.0\text{ kDa}$), $5$ VP2 ($66.0\text{ kDa}$), and $50$ VP3 ($60.0\text{ kDa}$) monomers carrying a $4400\text{ nt}$ ssDNA genome ($330\text{ Da/nt}$), optical constants $R_E = 0.600$, $R_F = 1.350$, $\alpha = 1.250$, and observed ratio $R_{\text{obs}} = 1.150$.

1. **Empty mass, full mass, and AUC Svedberg ratio:**
   $$M_{\text{empty}} = 5(82.0) + 5(66.0) + 50(60.0) = 3740\text{ kDa}, \qquad M_{\text{DNA}} = 4400 \times 0.330 = 1452\text{ kDa}, \qquad M_{\text{full}} = 5192\text{ kDa}.$$
   With $\bar{v}_{\text{prot}} = 0.73\text{ mL/g}$, $\bar{v}_{\text{DNA}} = 0.55\text{ mL/g}$, and $\rho = 1.00\text{ g/mL}$:
   $$\frac{s_F}{s_E} = 1 + \frac{1452}{3740}\cdot\frac{0.45}{0.27} = 1 + 0.3882 \times 1.6667 = 1.647.$$
2. **Exact vs. naive UV full-capsid fraction:**
   $$f_{\text{full}} = \frac{1.150 - 0.600}{(1.150 - 0.600) + 1.250\,(1.350 - 1.150)} = \frac{0.550}{0.550 + 0.250} = 0.6875\quad (68.75\%).$$
   Naive linear interpolation gives $(1.150 - 0.600)/(1.350 - 0.600) = 0.7333$, overestimating purity by $+4.58$ percentage points (matching $\frac{0.25 \times 0.6875 \times 0.3125}{1 + 0.25 \times 0.6875} = 0.04583$).
3. **Differential UV error propagation at $R_{\text{obs}} = 1.200$ ($\sigma_R = 0.015$):**
   $$\frac{\partial f_{\text{full}}}{\partial R_{\text{obs}}} = \frac{1.250\,(1.350 - 0.600)}{\left[(1.200 - 0.600) + 1.250\,(1.350 - 1.200)\right]^2} = \frac{0.9375}{0.7875^2} = 1.5117,$$
   $$\sigma_{f_{\text{full}}} = 1.5117 \times 0.015 = 0.02268\quad (\pm 2.27\text{ percentage points}).$$
4. **Polishing enrichment:** Passing the $f_{\text{full,in}} = 0.6875$ feed ($E/F_{\text{in}} = 0.4545$) through a step with $r_{\text{full}} = 0.80$ and $r_{\text{empty}} = 0.16$ yields $(E/F)_{\text{out}} = 0.4545 \times (0.16/0.80) = 0.0909$, enriching purity to $f_{\text{full,out}} = 1/(1 + 0.0909) = 91.67\%$.

## 5. Quantitative Scaling & Regime Comparison Table

| Analytical & Bioprocess Regime | Controlling Parameter | Governing Scaling Law | Physical & Measurement Impact |
| --- | --- | --- | --- |
| Exact UV two-component inversion | $\alpha = \varepsilon_{280,F}/\varepsilon_{280,E} > 1$ | $f_{\text{full}} = \frac{R_{\text{obs}} - R_E}{(R_{\text{obs}}-R_E)+\alpha(R_F-R_{\text{obs}})}$ | Exact only for pure binary empty/full mixtures in clean buffer |
| Naive linear UV approximation | $\alpha > 1$, $f_{\text{full}} \in (0, 1)$ | $\Delta f_{\text{naive}} = \frac{(\alpha-1)f(1-f)}{1+(\alpha-1)f} > 0$ | Always overestimates purity; peaks at $f^* = 1/(1+\sqrt{\alpha})$ |
| High-purity UV noise sensitivity | $R_{\text{obs}} \to R_F$, $\alpha > 1$ | $\partial f_{\text{full}}/\partial R_{\text{obs}} \to \alpha/(R_F - R_E)$ | $\alpha^2\times$ steeper error amplification than at low purity |
| Svedberg AUC separation | $\bar{v}_{\text{DNA}} < \bar{v}_{\text{prot}}$, $f_{\text{drag},F} \approx f_{\text{drag},E}$ | $s_F/s_E = 1 + \frac{M_{\text{DNA}}}{M_E}\frac{1-\bar{v}_{\text{DNA}}\rho}{1-\bar{v}_{\text{prot}}\rho}$ | Resolves empty, partial, and full capsids independently of UV ratio |
| Multi-step yield cascade | $K$ unit operations with yield $Y_i$ | $Y_{\text{tot}} = \prod_{i=1}^K Y_i$ | Moderate per-step losses compound into large overall mass loss |
| Polishing selectivity | $r_{\text{empty}} / r_{\text{full}} < 1$ | $(E/F)_{\text{out}} = (E/F)_{\text{in}}(r_{\text{empty}}/r_{\text{full}})$ | Sharp purity gain trades off against full-capsid recovery $r_{\text{full}}$ |

## 6. Model Breakdown & Experimental Confounders

Two-wavelength Beer–Lambert deconvolution and binary mass balances break down under four experimental confounders:

1. **Unencapsidated host-cell or plasmid DNA contamination:** Free nucleic acid ($A_{260}/A_{280} \approx 1.8\text{–}2.0$) adds strong $260\text{ nm}$ absorbance without adding capsid protein, driving $R_{\text{obs}}$ upward and fabricating artificially high $f_{\text{full}}$ unless removed by pre-measurement nuclease digestion or orthogonal sedimentation separation.
2. **Partially packaged truncated genomes:** Oversized or hairpin-stalled constructs (Module 1) generate intermediate-length packaged fragments ($0 < L < L_{\max}$); UV $A_{260}/A_{280}$ reports only genome-mass-averaged absorbance and cannot distinguish $50\%$ full $+ 50\%$ empty from $100\%$ half-filled capsids, whereas AUC or charge-detection mass spectrometry resolves discrete peaks.
3. **Rayleigh turbidity scattering from capsid aggregates:** Protein aggregates scatter light strongly as $\lambda^{-4}$, inflating apparent $A_{260}$ faster than $A_{280}$ (by $(280/260)^4 = 1.345\times$) and biasing $R_{\text{obs}}$ unless corrected by baseline subtraction at $320\text{–}340\text{ nm}$.
4. **Strict non-operational scope boundaries:** All capsid masses, extinction ratios, Svedberg ratios, and polishing yields are synthetic instructional abstractions; chromatography buffer recipes, purification protocols, GMP batch release testing, and human product safety assessments are strictly excluded.
