# Episomal Dilution Kinetics vs. Integrative Persistence in Dividing Cells

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Episomal Dilution in Proliferating Cell Populations

Non-integrating gene-delivery platforms—including plasmid DNA, linear double-stranded amplicons, and recombinant AAV circular concatemers—persist extrachromosomally without replicating in synchrony with host S-phase chromosomes. When a synthetic cell population divides exponentially with specific growth rate $\mu = \ln(2) / t_{\text{div}}$ (where $t_{\text{div}}$ is cell doubling time) and episomes also suffer intrinsic intracellular nuclease degradation at first-order rate $k_{\text{deg}}$, the mean episome copy number per cell $E(t)$ decays according to:

$$\frac{dE}{dt} = -(k_{\text{deg}} + \mu)\,E(t) \implies E(t) = E_0\,e^{-(k_{\text{deg}} + \mu)t}.$$

Consequently, the effective intracellular persistence half-life of an episomal genome is the harmonic combination of degradation and mitotic dilution:

$$t_{1/2,\text{eff}} = \frac{\ln(2)}{k_{\text{deg}} + \mu} = \frac{1}{\frac{1}{t_{1/2,\text{deg}}} + \frac{1}{t_{\text{div}}}}.$$

In post-mitotic cells ($t_{\text{div}} \to \infty$, $\mu \to 0$), persistence is governed solely by $k_{\text{deg}}$ and can remain stable for long intervals. In rapidly dividing cells ($t_{\text{div}} = 24\text{ h}$), mitotic dilution alone halves episomal copy number every $24\text{ h}$ even if $k_{\text{deg}} = 0$: after $10$ doublings ($240\text{ h}$), $E(t)/E_0 = 2^{-10} \approx 9.77 \times 10^{-4}$, a $> 1000$-fold drop in template concentration per cell.

## 2. Integrative Persistence and Central-Dogma Expression Coupling

By contrast, integrated proviral or transposon cassettes replicate once per host S-phase alongside genomic DNA, eliminating the $\mu$ dilution term ($\mu_{\text{net}} = 0$ for neutral integration) so $E_{\text{int}}(t) = E_0$ up to epigenetic silencing rate $k_{\text{sil}}$:

$$E_{\text{int}}(t) = E_0\,e^{-k_{\text{sil}} t}.$$

To link template persistence $E(t)$ to observable transgene mRNA $M(t)$ and protein $P(t)$, consider the coupled linear central-dogma cascade:

$$\frac{dM}{dt} = \alpha_m\,E(t) - \gamma_m\,M(t), \qquad \frac{dP}{dt} = k_p\,M(t) - \gamma_p\,P(t),$$

where $\alpha_m$ is transcription rate per DNA template, $\gamma_m$ is mRNA decay rate, $k_p$ is translation rate per mRNA, and $\gamma_p$ is protein turnover rate (which includes mitotic dilution $\mu$ in dividing cells: $\gamma_p = k_{\text{prot,deg}} + \mu$). When $E(t)$ decays far more slowly than mRNA and protein turnover ($\gamma_m, \gamma_p \gg k_{\text{deg}} + \mu$), a quasi-steady-state approximation tracks template loss instantaneously:

$$M(t) \approx \frac{\alpha_m}{\gamma_m}\,E(t), \qquad P(t) \approx \frac{\alpha_m\,k_p}{\gamma_m\,\gamma_p}\,E(t).$$

Under fast episomal dilution where $k_{\text{deg}} + \mu$ is comparable to $\gamma_p$, protein levels peak transiently and then track the slower of the two exponential decay rates, creating a transient expression pulse whose integrated area-under-the-curve (AUC) is $\int_0^\infty P(t)\,dt = \frac{\alpha_m k_p E_0}{\gamma_m \gamma_p (k_{\text{deg}} + \mu)}$.

## 3. Worked Example: Quiescent vs. Proliferating Episomal Persistence

Consider a synthetic episomal construct with intrinsic degradation rate $k_{\text{deg}} = 0.0040\text{ h}^{-1}$ ($t_{1/2,\text{deg}} = 173.3\text{ h}$), transcription rate $\alpha_m = 12.0\text{ mRNA}\cdot\text{copy}^{-1}\cdot\text{h}^{-1}$, mRNA decay $\gamma_m = 0.20\text{ h}^{-1}$, translation rate $k_p = 40.0\text{ protein}\cdot\text{mRNA}^{-1}\cdot\text{h}^{-1}$, and intrinsic protein degradation $k_{\text{prot,deg}} = 0.050\text{ h}^{-1}$, starting at $E_0 = 20.0\text{ copies/cell}$.

1. **Quiescent population ($\mu = 0$):**
   $$t_{1/2,\text{eff}} = \frac{\ln(2)}{0.0040} = 173.3\text{ h}, \qquad P_{\text{qss}}(0) = \frac{12.0 \times 40.0}{0.20 \times 0.050} \times 20.0 = 9.60 \times 10^5\text{ molecules/cell}.$$
   After $t = 120\text{ h}$, $E(120) = 20.0\,e^{-0.48} = 12.38\text{ copies/cell}$ ($61.9\%$ remaining).
2. **Proliferating population ($t_{\text{div}} = 24.0\text{ h}$, so $\mu = \ln(2)/24.0 = 0.02888\text{ h}^{-1}$):**
   $$k_{\text{eff}} = 0.0040 + 0.02888 = 0.03288\text{ h}^{-1}, \qquad t_{1/2,\text{eff}} = \frac{\ln(2)}{0.03288} = 21.08\text{ h}.$$
   At $t = 120\text{ h}$, $E(120) = 20.0\,e^{-0.03288 \times 120} = 0.386\text{ copies/cell}$ ($1.93\%$ remaining), and effective protein decay rate rises to $\gamma_p = 0.050 + 0.02888 = 0.07888\text{ h}^{-1}$.

## 4. Model Assumptions and Scope Boundaries

The exponential dilution model treats episomes as symmetrically partitioned without plasmid loss by micronucleation or active S-phase episomal tethering, and assumes linear unsaturated transcription and translation machinery. Epigenetic chromatin silencing is approximated as a constant first-order rate $k_{\text{sil}}$ rather than a stochastic bistable switch. All examples are synthetic analytical models; in vivo tissue pharmacokinetics, human organ clearance, and clinical redosing protocols are out of scope.
