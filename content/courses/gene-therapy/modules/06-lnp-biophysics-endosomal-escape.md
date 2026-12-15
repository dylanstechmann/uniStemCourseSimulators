# Non-Viral Lipid Nanoparticle (LNP) Biophysical Transport and Endosomal Escape Bottlenecks

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Ionizable Lipid $\text{p}K_a$, N/P Charge Ratio, and Endosomal Protonation

Lipid nanoparticles (LNPs) encapsulate nucleic acids (mRNA or CRISPR ribonucleoprotein templates) using four canonical lipid classes: an ionizable cationic lipid, cholesterol, a structural phospholipid, and a PEG-lipid. The ionizable lipid carries a tertiary amine with apparent $\text{p}K_a$ typically tuned near $6.2\text{–}6.6$ so particles remain nearly uncharged at neutral buffer $\text{pH} = 7.4$ yet become strongly cationic inside acidifying endosomes ($\text{pH} = 5.0\text{–}5.5$). By the Henderson–Hasselbalch relation for a conjugate acid $\text{BH}^+$, the protonated cationic fraction $f_+$ is:

$$f_+(\text{pH}) = \frac{1}{1 + 10^{\text{pH} - \text{p}K_a}}.$$

During formulation, the **N/P ratio** specifies the molar ratio of ionizable amine nitrogen groups ($n_{\text{N}}$) to nucleic acid backbone phosphate groups ($n_{\text{P}}$):

$$\frac{\text{N}}{\text{P}} = \frac{n_{\text{amine}}}{n_{\text{phosphate}}}.$$

Because each nucleotide contributes one negative phosphate charge ($M_{\text{nt}} \approx 330\text{ g/mol}$ for ssRNA), a synthetic mRNA of mass $m_{\text{RNA}}$ contains $n_{\text{P}} = m_{\text{RNA}} / 330\text{ mol}$ of phosphate charges. Maintaining $\text{N/P} \approx 4\text{–}8$ provides sufficient electrostatic condensation at low formulation pH while leaving excess ionizable headgroups available to interact with anionic endosomal membrane phospholipids upon acidification.

## 2. Poisson Cargo Loading and Endosomal Escape Partitioning

Inside a monodisperse suspension of $N_{\text{LNP}}$ nanoparticles encapsulating $N_{\text{mRNA}}$ total transcripts, the mean mRNA copy number per particle is $\mu_{\text{cargo}} = N_{\text{mRNA}} / N_{\text{LNP}}$. Under independent random packaging, the fraction of empty particles carrying zero mRNA molecules is $P(0) = e^{-\mu_{\text{cargo}}}$, and the fraction carrying at least one transcript is $1 - e^{-\mu_{\text{cargo}}}$.

Once internalized into an endosome, an intact LNP faces two competing first-order kinetic fates: productive cytosolic escape at rate $k_{\text{esc}}$ versus trafficking into degradative lysosomes at rate $k_{\text{lys}}$. Integrating the competing linear fluxes yields the fractional endosomal escape efficiency $\eta_{\text{esc}}$ and effective endosomal residence time $\tau_{\text{end}}$:

$$\eta_{\text{esc}} = \frac{k_{\text{esc}}}{k_{\text{esc}} + k_{\text{lys}}}, \qquad \tau_{\text{end}} = \frac{1}{k_{\text{esc}} + k_{\text{lys}}}.$$

Empirically, endosomal escape is the primary quantitative bottleneck of non-viral delivery: even when $> 90\%$ of surface-bound LNPs are endocytosed, $\eta_{\text{esc}}$ is often only $0.01\text{–}0.05$ ($1\%\text{–}5\%$), meaning $95\%\text{–}99\%$ of internalized nucleic acid is degraded without reaching cytoplasmic ribosomes.

## 3. Worked Example: Synthetic LNP Protonation, N/P Budget, and Escape Yield

Consider an ionizable lipid with $\text{p}K_a = 6.40$ formulated at $\text{N/P} = 6.0$ with $1.65\text{ mg}$ of synthetic mRNA ($M_{\text{nt}} = 330\text{ g/mol}$, length $2000\text{ nt}$), and an endosomal compartment with $k_{\text{esc}} = 0.030\text{ min}^{-1}$ and $k_{\text{lys}} = 0.970\text{ min}^{-1}$.

1. **Ionizable protonation shift from $\text{pH } 7.4$ to $\text{pH } 5.4$:**
   $$f_+(7.4) = \frac{1}{1 + 10^{7.4 - 6.4}} = \frac{1}{11} = 0.0909\quad (9.09\%),$$
   $$f_+(5.4) = \frac{1}{1 + 10^{5.4 - 6.4}} = \frac{1}{1.1} = 0.9091\quad (90.91\%).$$
   A two-unit pH drop produces a $10.0$-fold jump in positively charged lipid headgroups.
2. **Phosphate and amine stoichiometry:**
   $$n_{\text{P}} = \frac{1.65 \times 10^{-3}\text{ g}}{330\text{ g/mol}} = 5.00 \times 10^{-6}\text{ mol} = 5.00\text{ }\mu\text{mol}, \qquad n_{\text{N}} = 6.0 \times 5.00 = 30.0\text{ }\mu\text{mol}.$$
3. **Endosomal escape efficiency and residence time:**
   $$\eta_{\text{esc}} = \frac{0.030}{0.030 + 0.970} = 0.0300\quad (3.00\%), \qquad \tau_{\text{end}} = \frac{1}{1.000\text{ min}^{-1}} = 1.00\text{ min}.$$
   If a cell internalizes $500$ LNPs each carrying $\mu_{\text{cargo}} = 3.0\text{ mRNA/LNP}$, total delivered mRNA copies equal $500 \times 3.0 = 1500$, of which $1500 \times 0.0300 = 45.0$ copies reach the cytosol.

## 4. Model Assumptions and Scope Boundaries

The Henderson–Hasselbalch relation treats apparent $\text{p}K_a$ as constant across lipid packing densities and ignores local surface-potential shifts described by Gouy–Chapman theory. First-order endosomal partitioning averages across heterogeneous early, recycling, and late endosomal populations. All calculations represent conceptual biophysical modeling; microfluidic formulation recipes, GMP lipid manufacturing, human biodistribution, and clinical LNP dosing are strictly excluded.
