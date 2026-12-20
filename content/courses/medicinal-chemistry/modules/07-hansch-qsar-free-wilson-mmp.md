# Hansch Parabolic QSAR, Free–Wilson Additivity, Matched Molecular Pairs, and Activity Cliffs

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Quantitative Structure–Activity Relationships (QSAR) and Matched Pairs

Corwin Hansch unified hydrophobic partitioning ($\log P$ or substituent constant $\pi$), Hammett electronic effects ($\sigma$), and Taft steric parameters ($E_s$) into multivariate **Quantitative Structure–Activity Relationships (QSAR)**. In cellular or multi-barrier assays, potency initially increases with lipophilicity as ligands partition into membranes and apolar binding pockets, then drops at excessive $\log P$ as compounds trap inside lipid bilayers or precipitate. This balance yields the **parabolic Hansch equation**:

$$\log_{10}\!\left(\frac{1}{C}\right) = -a(\log P)^2 + b\log P + \rho\,\sigma + c\,E_s + d \qquad (a > 0).$$

When substituents vary systematically across fixed attachment vectors around a conserved core without continuous physical descriptors, the **Free–Wilson model** decomposes affinity into a scaffold baseline plus additive substituent weights. Finally, **Matched Molecular Pairs (MMPs)**—pairs differing by a single localized chemical transform—expose **activity cliffs**, where tiny structural edits cause order-of-magnitude potency leaps that defeat smooth global QSAR interpolation while pinpointing critical local contacts.

## 2. First-Principles Derivations

### 2.1 Parabolic Hansch Hydrophobicity Derivation and Optimal $\log P_0$

Consider a ligand traversing a sequence of $n$ alternating aqueous and lipid-membrane compartments to reach an intracellular target (the Penniston–Hansch random-walk transport model), followed by hydrophobic pocket association scaling as $P^\gamma$. At each aqueous–lipid interface with equilibrium partition ratio $P = [L]_{\text{lipid}}/[L]_{\text{aq}}$ and phase-volume ratio $\beta$, the fraction of molecules residing in the lipid phase is $f_{\text{lip}} = \frac{\beta P}{1 + \beta P}$ and the fraction in water is $f_{\text{aq}} = \frac{1}{1 + \beta P}$. Reaching the target requires crossing lipid barriers (probability $\propto f_{\text{lip}}^m$) and exiting back into aqueous compartments (probability $\propto f_{\text{aq}}^k$), yielding the Kubinyi bilinear transport–binding probability:

$$P_{\text{reach}}(P) \propto \frac{P^m}{(1 + \beta P)^{m + k}} \implies \log_{10}\!\left(\frac{1}{C}\right) = m\log P - (m + k)\log_{10}(1 + \beta P) + \text{const}.$$

Defining $u \equiv \log P$ and expanding $g(u) = m u - (m + k)\log_{10}(1 + \beta\,10^u)$ in a second-order Taylor series around its stationary maximum $u_0 = \log P_0$—where $g'(u_0) = m - (m + k)\frac{\beta P_0}{1 + \beta P_0} = 0$, giving $\beta P_0 = m / k$—produces:

$$g''(u_0) = -\ln(10)\,(m + k)\,\frac{\beta P_0}{(1 + \beta P_0)^2} = -\ln(10)\,\frac{m k}{m + k} < 0.$$

Truncating at quadratic order yields the **parabolic Hansch model** $-a(\log P)^2 + b\log P + d$ with $a = -\frac{1}{2}g''(u_0) > 0$. Setting the first partial derivative with respect to $\log P$ at fixed $(\sigma, E_s)$ to zero recovers the exact **optimal lipophilicity** $\log P_0$ and maximal achievable potency:

$$\frac{\partial \log_{10}(1/C)}{\partial \log P} = -2 a \log P_0 + b = 0 \implies \log P_0 = \frac{b}{2a}, \qquad \frac{\partial^2 \log_{10}(1/C)}{\partial (\log P)^2} = -2a < 0.$$

Substituting $\log P_0 = b/(2a)$ back into the parabola gives the vertex value and quadratic penalty away from optimum:

$$\log_{10}\!\left(\frac{1}{C}\right) = \left(\frac{b^2}{4a} + \rho\,\sigma + c\,E_s + d\right) - a\left(\log P - \log P_0\right)^2.$$

Thus moving $\Delta\log P$ away from $\log P_0$ incurs a symmetric potency penalty $a(\Delta\log P)^2$; the curvature parameter $a$ directly measures how steeply the assay penalizes lipophilic mismatch.

### 2.2 Free–Wilson Additive Regression and Double-Mutant Non-Additivity

For a congeneric scaffold substituted at positions $j = 1, \dots, M$ with substituent choices $k \in \{1, \dots, K_j\}$ encoded by binary indicator variables $I_{j,k} \in \{0, 1\}$, the **Free–Wilson** (Fujita–Ban reference form) linear model reads:

$$\text{p}K_i = \mu_0 + \sum_{j=1}^{M}\sum_{k=1}^{K_j} \alpha_{j,k}\,I_{j,k} + \varepsilon,$$

where setting $\alpha_{j,\text{ref}} = 0$ for the unsubstituted reference group ($\text{H}$) at each position removes exact rank deficiency ($\sum_k I_{j,k} = 1$) so the design matrix $\mathbf{X}$ has full column rank $p = 1 + \sum_j (K_j - 1)$. In matrix notation $\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$, ordinary least squares estimates the group contributions via normal equations:

$$\hat{\boldsymbol{\beta}} = \left(\mathbf{X}^\top \mathbf{X}\right)^{-1}\mathbf{X}^\top \mathbf{y},$$

while the classical Free–Wilson formulation enforces sample-weighted zero-sum constraints $\sum_k n_{j,k}\alpha_{j,k} = 0$ so $\mu_0$ equals the dataset mean.

Physically, Free–Wilson additivity assumes that binding free energy separates into independent subsite contributions. For any four-compound matched cycle $\{(H, H), (R_1, H), (H, R_2), (R_1, R_2)\}$, testing additivity yields the exact **thermodynamic double-mutant coupling energy** $\Delta\Delta\Delta G^\circ_{\text{int}}$:

$$\Delta\Delta\text{p}K_i = \text{p}K_i(R_1, R_2) - \text{p}K_i(R_1, H) - \text{p}K_i(H, R_2) + \text{p}K_i(H, H),$$

$$\Delta\Delta\Delta G^\circ_{\text{int}} = -R T \ln(10)\,\Delta\Delta\text{p}K_i.$$

When $\Delta\Delta\Delta G^\circ_{\text{int}} \approx 0$ ($|\Delta\Delta\text{p}K_i| \lesssim 0.3$), subsites $R_1$ and $R_2$ act independently; $\Delta\Delta\Delta G^\circ_{\text{int}} < 0$ ($\Delta\Delta\text{p}K_i > 0$) diagnoses **positive cooperativity** (e.g., joint displacement of a high-energy water molecule or induced conformational alignment), whereas $\Delta\Delta\Delta G^\circ_{\text{int}} > 0$ ($\Delta\Delta\text{p}K_i < 0$) exposes **steric clash** or an antagonistic binding-mode flip.

### 2.3 Matched Molecular Pair (MMP) Transforms and SALI Activity-Cliff Detection

Representing molecules $A$ and $B$ as binary structural fingerprints with $a$ bits set in $A$, $b$ bits set in $B$, and $c = |A \cap B|$ shared bits defines the **Tanimoto similarity coefficient**:

$$T_c(A, B) = \frac{c}{a + b - c} \in [0, 1].$$

An **activity cliff** occurs when a pair with high chemical similarity ($1 - T_c \ll 1$) exhibits an extreme potency difference ($|\Delta\text{p}K_i| \ge 2.0$, i.e., $\ge 100$-fold $K_i$ jump). Guha and Van Drie quantified local landscape steepness via the **Structure–Activity Landscape Index (SALI)**—the discrete analog of the directional gradient magnitude $|\nabla \text{p}K_i|$ in chemical space:

$$\text{SALI}_{A,B} = \frac{|\text{p}K_{i,A} - \text{p}K_{i,B}|}{1 - T_c(A, B)} \qquad (T_c < 1).$$

Across a series containing $N_{\text{MMP}}$ matched pairs sharing a specific transformation $X \to Y$ (e.g., $\text{H} \to \text{CH}_3$, the "magic methyl" effect), the sample mean $\overline{\Delta\text{p}K_i}$ and standard deviation $s_{\Delta}$ flag anomalous cliffs via a standardized outlier score $z = (\Delta\text{p}K_i - \overline{\Delta\text{p}K_i}) / s_{\Delta}$: an isolated $|z| > 2.5$ points to a context-specific pocket interaction (such as twisting an adjacent biaryl dihedral into the bioactive angle or filling a sub-pocket water cavity) rather than a generic physicochemical shift.

## 3. Quantitative Scaling & Regime Comparison

| QSAR / SAR Modeling Regime | Mathematical Structure | Key Diagnostic Quantity | Applicability Limit & Failure Mode |
| --- | --- | --- | --- |
| Linear Hansch (low $\log P$) | $\text{p}K_i \approx b\log P + \rho\sigma + d$ | Slope $b \in [0.5, 1.0]$ for hydrophobic pockets | Fails above $\log P_0$ as bilayer trapping or solubility limits set in |
| Parabolic Hansch | $-a(\log P)^2 + b\log P + \rho\sigma + c E_s + d$ | Optimum $\log P_0 = b/(2a)$, curvature $a$ | Symmetric approximation; asymmetric tails need Kubinyi bilinear form |
| Additive Free–Wilson | $\mu_0 + \sum_{j,k} \alpha_{j,k} I_{j,k}$ | $|\Delta\Delta\text{p}K_i| \lesssim 0.3$ (independent subsites) | Cannot predict untested substituents or scaffold hops |
| Non-additive double mutant | $\Delta\Delta\Delta G^\circ_{\text{int}} = -5.708\,\Delta\Delta\text{p}K_i$ ($298\text{ K}$) | $|\Delta\Delta\Delta G^\circ_{\text{int}}| > 2\text{ kJ/mol}$ | Reveals steric clash ($>0$), cooperativity ($<0$), or pose flip |
| Smooth SAR region | Small $|\Delta\text{p}K_i|$ at high $T_c$ | Low $\text{SALI} < 5$ | Interpolatable by local linear QSAR models |
| Steep activity cliff | $|\Delta\text{p}K_i| \ge 2$ with $T_c \ge 0.85$ | $\text{SALI} \ge 15\text{–}30+$ | Breaks smooth regression; pinpoints essential pharmacophore contact |

## 4. Worked Example: Optimal $\log P_0$, Double-Mutant Coupling, and SALI

Suppose a synthetic series follows $\text{pIC}_{50} = -0.30(\log P)^2 + 1.68\log P + 0.45\sigma + 5.10$; a separate Free–Wilson core ($\mu_0 = 6.20$) gives $\alpha(R_1 = \text{OMe}) = +0.55$ and $\alpha(R_2 = \text{F}) = +0.40$ at $298.15\text{ K}$; and a methyl-to-ethyl MMP ($T_c = 0.90$) shifts $\text{p}K_i$ from $5.80$ to $8.50$:

1. **Hansch optimal lipophilicity:**
   $$\log P_0 = \frac{1.68}{2 \times 0.30} = 2.80.$$
   At $\sigma = 0$, peak potency is $\text{pIC}_{50,\max} = \frac{1.68^2}{4 \times 0.30} + 5.10 = 2.352 + 5.10 = 7.45$; drifting to $\log P = 4.80$ ($\Delta\log P = 2.0$) drops potency by $0.30 \times 2.0^2 = 1.20$ log units.
2. **Free–Wilson prediction and coupling energy for $(\text{OMe}, \text{F})$:**
   $$\text{p}K_{i,\text{pred}} = 6.20 + 0.55 + 0.40 = 7.15.$$
   If the experimental doubly substituted analog measures $\text{p}K_i = 6.30$, non-additivity is $\Delta\Delta\text{p}K_i = 6.30 - 7.15 = -0.85$ units, corresponding to an unfavorable coupling energy $\Delta\Delta\Delta G^\circ_{\text{int}} = -(5.708)(-0.85) = +4.85\text{ kJ/mol}$ indicative of steric interference or subsite realignment.
3. **SALI steepness:**
   $$\text{SALI} = \frac{|8.50 - 5.80|}{1 - 0.90} = \frac{2.70}{0.10} = 27.0.$$

## 5. Model Breakdown & Experimental Confounders

- **Descriptor collinearity and chance correlation (Topliss risk):** Lipophilicity ($\log P$), molar refractivity, and molecular weight are often strongly collinear ($r > 0.85$, variance inflation factor $\text{VIF} > 5$). Fitting $k$ descriptors to fewer than $N \approx 5 k$ compounds—or screening dozens of candidate descriptors for highest training $R^2$—produces high apparent $R^2$ from pure noise; rigorous validation demands **leave-series-out** or temporal external validation ($q^2_{\text{ext}}$) and $Y$-randomization checks.
- **Fingerprint sensitivity of Tanimoto and SALI:** Because $T_c$ depends strongly on fingerprint type (ECFP4 vs. MACCS keys), bit folding, and overall molecule size, absolute SALI values are comparable only within a single fixed fingerprint specification; furthermore, identical molecular graphs with distinct stereochemistry ($R$ vs. $S$) produce $T_c = 1.00$ under 2D achiral fingerprints, causing SALI to diverge for chiral cliffs unless 3D/chiral bit encodings are used.
- **Assay-floor censoring and mixed mechanisms:** Potency cliffs are systematically masked if weak analogs hit solubility or top-concentration assay ceilings ($> 10\ \mu\text{M}$ censored) or if tight binders hit the $[E]_T / 2$ Morrison floor, flattening apparent SAR slopes.
- **Extrapolation outside the applicability domain:** Neither Hansch parabolas nor Free–Wilson matrices extrapolate across scaffold hops that alter binding orientation or transition from competitive to allosteric sites.

All QSAR, Free–Wilson, and SALI datasets here are synthetic nonclinical teaching models excluding preparative synthesis, regulatory submissions, or clinical outcome predictions.
