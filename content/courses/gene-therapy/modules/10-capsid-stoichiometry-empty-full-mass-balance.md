# Capsid Stoichiometry, Empty/Full Mass Balances, and UV $A_{260}/A_{280}$ Deconvolution

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Capsid Subunit Stoichiometry and Empty vs. Full Molecular Mass

Icosahedral AAV capsids consist of $N_{\text{sub}} = 60$ viral protein (VP) monomers arranged in an approximate canonical molar ratio of $\text{VP1}:\text{VP2}:\text{VP3} = 1:1:10$ (roughly $5$ copies of VP1, $5$ of VP2, and $50$ of VP3 per capsid). Given monomer molecular masses $M_{\text{VP1}}$, $M_{\text{VP2}}$, and $M_{\text{VP3}}$, the empty capsid protein shell mass is:

$$M_{\text{empty}} = n_1 M_{\text{VP1}} + n_2 M_{\text{VP2}} + n_3 M_{\text{VP3}}.$$

A full capsid carries an additional single-stranded DNA genome of $L_{\text{nt}}$ nucleotides (mean nucleotide residue mass $\approx 330\text{ Da/nt}$), giving $M_{\text{DNA}} = 330\,L_{\text{nt}}$ and full-capsid mass $M_{\text{full}} = M_{\text{empty}} + M_{\text{DNA}}$. Because empty capsids share identical exterior surface chemistry with full capsids but differ slightly in buoyant density and sedimentation coefficient, purification trains often produce mixtures characterized by full-capsid fraction $f_{\text{full}} = N_{\text{full}} / (N_{\text{full}} + N_{\text{empty}})$.

## 2. Dual-Wavelength UV $A_{260}/A_{280}$ Deconvolution and Chromatography Mass Balances

Under Beer–Lambert additivity in a clean buffer free of host-cell DNA or free protein contaminants, total absorbance at $260\text{ nm}$ and $280\text{ nm}$ is the linear sum of empty and full capsid contributions. Let empty capsids have extinction ratio $R_E = \varepsilon_{260,E}/\varepsilon_{280,E}$ and full capsids have extinction ratio $R_F = \varepsilon_{260,F}/\varepsilon_{280,F}$, with per-capsid $280\text{ nm}$ absorbance enhancement factor $\alpha = \varepsilon_{280,F}/\varepsilon_{280,E} > 1$ due to ssDNA tail absorbance at $280\text{ nm}$. For a mixture with full fraction $f_{\text{full}}$:

$$R_{\text{obs}} = \frac{A_{260}}{A_{280}} = \frac{(1 - f_{\text{full}}) R_E + f_{\text{full}}\,\alpha\,R_F}{(1 - f_{\text{full}}) + f_{\text{full}}\,\alpha}.$$

Inverting this rational function uniquely recovers $f_{\text{full}}$ whenever $R_{\text{obs}} \in [R_E, R_F]$:

$$f_{\text{full}} = \frac{R_{\text{obs}} - R_E}{(R_{\text{obs}} - R_E) + \alpha\,(R_F - R_{\text{obs}})}.$$

Note the critical distinction from naive linear interpolation ($\frac{R_{\text{obs}} - R_E}{R_F - R_E}$): because $\alpha > 1$, full capsids weight the denominator more heavily at $280\text{ nm}$, so naive linear interpolation **overestimates** $f_{\text{full}}$!

Across a multi-step downstream purification train (clarification, affinity capture, anion-exchange polishing, ultrafiltration), total vector genome recovery is the product of step yields $Y_{\text{tot}} = \prod_i Y_i$. If polishing removes empty capsids with retention factor $r_{\text{empty}} < r_{\text{full}}$, the empty-to-full ratio $E/F = (1 - f_{\text{full}})/f_{\text{full}}$ improves by $(E/F)_{\text{out}} = (E/F)_{\text{in}}\,(r_{\text{empty}}/r_{\text{full}})$.

## 3. Worked Example: Capsid Mass, UV Deconvolution, and Polishing Balance

Consider a synthetic AAV capsid with $5$ VP1 ($82.0\text{ kDa}$), $5$ VP2 ($66.0\text{ kDa}$), and $50$ VP3 ($60.0\text{ kDa}$) subunits packaging a $4.40\text{ kb}$ ($4400\text{ nt}$) ssDNA genome ($330\text{ Da/nt}$). Optical parameters are $R_E = 0.600$, $R_F = 1.350$, and $\alpha = 1.250$, and an observed sample yields $A_{260}/A_{280} = 1.150$.

1. **Empty and full capsid masses:**
   $$M_{\text{empty}} = 5(82.0) + 5(66.0) + 50(60.0) = 410 + 330 + 3000 = 3740\text{ kDa} = 3.740\text{ MDa}.$$
   $$M_{\text{DNA}} = 4400 \times 0.330\text{ kDa} = 1452\text{ kDa}, \qquad M_{\text{full}} = 3740 + 1452 = 5192\text{ kDa}.$$
2. **Exact vs. naive UV full-capsid fraction:**
   $$f_{\text{full}} = \frac{1.150 - 0.600}{(1.150 - 0.600) + 1.250\,(1.350 - 1.150)} = \frac{0.550}{0.550 + 0.250} = 0.6875\quad (68.75\%).$$
   Naive linear interpolation would falsely give $(1.150 - 0.600)/(1.350 - 0.600) = 0.7333$, overestimating purity by $4.58$ percentage points.
3. **Polishing enrichment:** Passing this feed ($E/F_{\text{in}} = 0.3125/0.6875 = 0.4545$) through an enrichment step with $r_{\text{full}} = 0.80$ and $r_{\text{empty}} = 0.16$ yields $(E/F)_{\text{out}} = 0.4545 \times (0.16/0.80) = 0.0909$, raising purity to $f_{\text{full,out}} = 1/(1 + 0.0909) = 91.67\%$.

## 4. Model Assumptions and Scope Boundaries

Beer–Lambert $A_{260}/A_{280}$ deconvolution fails if residual host-cell DNA, partially packaged intermediate genomes, or aggregated scattering ($\propto \lambda^{-4}$) bias $260\text{ nm}$ or $280\text{ nm}$ readings. All parameters are synthetic teaching numbers; bioprocess chromatography buffer recipes, GMP batch release specifications, and human product safety assessments are excluded.
