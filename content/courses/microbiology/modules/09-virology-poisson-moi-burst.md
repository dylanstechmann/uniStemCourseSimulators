# Viral and Bacteriophage Replication, Poisson MOI, and One-Step Growth

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Baltimore Classification and Icosahedral Capsid Geometry

Viruses are obligate intracellular genetic parasites lacking autonomous ribosomes and central energy metabolism; they hijack host macromolecular machinery to synthesize viral mRNA, replicate genomes, and assemble infectious virions. The **Baltimore classification** organizes all viral diversity into seven mechanistic classes according to nucleic-acid chemistry, strand polarity, and mRNA transcription pathway:

- **Group I (dsDNA):** Transcribes mRNA directly via host or viral DNA-dependent RNA polymerase (e.g., tailed bacteriophages T4 and $\lambda$).
- **Group II (ssDNA):** Synthesizes a complementary strand to form a double-stranded replicative intermediate before mRNA transcription (e.g., $\phi$X174).
- **Group III (dsRNA):** Packages a virion RNA-dependent RNA polymerase (RdRp) to transcribe mRNA from the negative strand inside intact core particles.
- **Group IV ($(+)$ssRNA):** Genomic RNA has identical polarity to mRNA and can be translated directly by host ribosomes immediately upon entry (e.g., bacteriophage MS2).
- **Group V ($(-)$ssRNA):** Antisense RNA genome cannot be translated directly and must package its own virion-associated RdRp to synthesize complementary $(+)$mRNA.
- **Group VI (ssRNA-RT):** Retroviruses reverse-transcribe $(+)$ssRNA into dsDNA prior to host transcription.
- **Group VII (dsDNA-RT):** Gapped dsDNA viruses replicating through an RNA intermediate via reverse transcriptase.

Because viral genomes have severely limited coding capacity, spherical **icosahedral capsids** minimize genetic cost by assembling many copies of one or a few identical coat proteins into symmetric lattices. Under Caspar–Klug quasi-equivalence theory, an icosahedron built from $20$ equilateral triangular faces tiled by hexagonal-sheet coordinates $(h, k)$ (non-negative integers, not both zero) has **triangulation number**:

$$T = h^2 + h\,k + k^2, \qquad N_{\text{subunits}} = 60\,T = 60\,(h^2 + h\,k + k^2).$$

Why does every closed icosahedral capsid contain *exactly* $12$ pentamers alongside $10(T - 1)$ hexamers? Euler's polyhedron formula $V - E + F = 2$ applied to a closed triangulated mesh where every face has $3$ edges ($3F = 2E$) forces $\sum_v (6 - d_v) = 12$, where $d_v$ is vertex degree. If every capsomere is either a $6$-fold hexamer ($6 - d_v = 0$) or a $5$-fold pentamer ($6 - d_v = +1$), geometry requires exactly $12$ pentamers ($12 \times 5 = 60$ subunits) to close the curvature regardless of capsid size, with all remaining $60(T - 1)$ subunits organized into $10(T - 1)$ flat-packing hexamers!

## 2. First-Principles Derivation: Phage Adsorption Kinetics, Poisson MOI, and Viral Burst Amplification

### 2.1 Diffusion-Limited Adsorption ODE and Free-Phage Decay

Before infection occurs, a freely diffusing bacteriophage (Brownian diffusivity $D_v$) must collide with a susceptible spherical host cell of radius $r_b$ and bind irreversibly to surface receptors with per-collision sticking probability $\alpha \in (0, 1]$. By the Smoluchowski steady-state diffusive capture rate derived in Module 1, the single-cell capture rate per unit bulk phage concentration is the second-order **adsorption rate constant**:

$$k_a = 4\pi\,\alpha\,D_v\,r_b \quad [\text{mL/min}].$$

For a typical tailed phage ($D_v \approx 5 \times 10^{-8}\text{ cm}^2/\text{s}$) colliding with a bacterium ($r_b \approx 0.7\ \mu\text{m}$), the theoretical Smoluchowski diffusion ceiling ($\alpha = 1$) is $k_{a,\max} \approx 2.6 \times 10^{-9}\text{ mL/min}$. In a well-mixed suspension of host cell concentration $C$ ($\text{cells/mL}$) that remains approximately constant over the short adsorption interval, the concentration of free unadsorbed phages $P_{\text{free}}(t)$ obeys first-order depletion:

$$\frac{dP_{\text{free}}}{dt} = -k_a\,C\,P_{\text{free}} \quad \Longrightarrow \quad P_{\text{free}}(t) = P_0\,e^{-k_a C t}.$$

Two immediate practical consequences follow from this exponential law:
1. The **adsorption half-time** is $t_{1/2,\text{ads}} = \frac{\ln 2}{k_a C}$, inversely proportional to host density $C$. At $C = 10^8\text{ mL}^{-1}$ and $k_a = 2 \times 10^{-9}\text{ mL/min}$, $t_{1/2,\text{ads}} = 3.47\text{ min}$, whereas diluting the culture $100$-fold to $C = 10^6\text{ mL}^{-1}$ stretches $t_{1/2,\text{ads}}$ to $347\text{ min}$, effectively halting secondary adsorption during a one-step growth assay!
2. If initial added multiplicity is $m_0 = P_0 / C$, the **effective adsorbed MOI** after finite contact time $t$ is $m_{\text{eff}}(t) = m_0\bigl(1 - e^{-k_a C t}\bigr) < m_0$.

### 2.2 Binomial-to-Poisson Derivation of Multiplicity of Infection (MOI)

Suppose $V_p$ infectious virions adsorb randomly, independently, and irreversibly onto $C$ identical susceptible cells, defining the mean **multiplicity of infection** $m = V_p / C$ ($\text{PFU/cell}$). Because each of the $V_p$ virions lands on a given focal cell with tiny independent probability $p = 1/C$, the number of phages $k$ adsorbing to that cell follows the binomial distribution:

$$P(k) = \binom{V_p}{k}\left(\frac{1}{C}\right)^k\left(1 - \frac{1}{C}\right)^{V_p - k}.$$

Taking the macroscopic suspension limit $V_p, C \to \infty$ at fixed ratio $m = V_p / C$, note that $\binom{V_p}{k}(1/C)^k = \frac{V_p(V_p - 1)\cdots(V_p - k + 1)}{k!\,C^k} \to \frac{m^k}{k!}$ and $(1 - 1/C)^{V_p - k} = (1 - m/V_p)^{V_p}(1 - 1/C)^{-k} \to e^{-m}$, yielding the exact **Poisson MOI distribution**:

$$P(k; m) = \frac{e^{-m}\,m^k}{k!} \qquad (k = 0, 1, 2, \dots).$$

Four summary quantities control quantitative virology and phage assay design:
- **Uninfected cell fraction:** $P(k = 0) = e^{-m}$. Even at $m = 1.0$, $e^{-1} = 36.8\%$ of host cells receive zero virions.
- **Total infected cell fraction ($\ge 1$ virion):** $P(k \ge 1) = 1 - e^{-m}$.
- **Multiply infected fraction ($\ge 2$ virions):** $P(k \ge 2) = 1 - P(0) - P(1) = 1 - e^{-m}(1 + m)$.
- **Conditional co-infection share among infected cells:**
  $$f_{\text{coinf}}(m) = \frac{P(k \ge 2)}{P(k \ge 1)} = \frac{1 - e^{-m}(1 + m)}{1 - e^{-m}}.$$
  Expanding $e^{-m} = 1 - m + \frac{m^2}{2} - \frac{m^3}{6} + \cdots$ for low MOI ($m \ll 1$) gives $P(k \ge 1) \approx m$, $P(k \ge 2) \approx m^2/2$, and therefore $f_{\text{coinf}}(m) \approx m / 2$. Ensuring that $> 95\%$ of infected cells represent clean **single-hit** infections requires $m / 2 < 0.05$, i.e., $m < 0.10$! Conversely, in temperate phage $\lambda$, raising $m \ge 2$ boosts CII protein gene dosage inside co-infected cells and flips the CI/Cro bistable genetic switch strongly toward lysogeny.

### 2.3 One-Step Growth Kinetics, Burst Size, and Population Amplification Rate

In Delbrück and Ellis's classic **one-step growth** experiment, phages adsorb briefly at low MOI ($m \ll 0.1$) to prevent co-infection, and the mixture is then diluted $10^3\text{–}10^4$-fold so $k_a C \to 0$ and released progeny cannot re-adsorb. Comparing plaque counts from intact cells against artificially lysed (chloroform-treated) samples cleanly resolves two intracellular timescales:

- **Eclipse period ($\tau_E$):** Interval from adsorption until the first mature, infectious intracellular virions assemble (zero plaques even after artificial lysis because uncoated genomes cannot infect new cells).
- **Latent period ($\tau_L > \tau_E$):** Interval from adsorption until holin–endolysin host lysis releases mature virions into the medium, causing extracellular plaque-forming units to surge from initial infective centers $I_0$ to a post-burst plateau $P_{\text{final}}$ and yielding the average **burst size** $B$:

$$B = \frac{P_{\text{final}}}{I_0} \quad [\text{PFU/infected cell}].$$

Across multi-round exponential phage propagation on abundant susceptible hosts, each replication cycle lasts approximately $\tau_{\text{cycle}} \approx \tau_L + \tau_{\text{ads}}$ (where mean adsorption delay $\tau_{\text{ads}} = (k_a C)^{-1}$) and multiplies phage titer by factor $B$, giving an effective exponential viral amplification rate:

$$r_v \approx \frac{\ln B}{\tau_L + (k_a C)^{-1}}.$$

Because intracellular virion maturation accumulates approximately linearly after the eclipse period ($B(\tau_L) \approx r_{\text{mat}}(\tau_L - \tau_E)$), phage evolution balances a sharp life-history trade-off: high host density $C$ makes $(k_a C)^{-1}$ short and favors shorter latent periods $\tau_L$ (rapid serial cycles), whereas scarce hosts make $(k_a C)^{-1}$ long and favor longer $\tau_L$ with larger burst size $B$.

## 3. Quantitative Scaling and Regime Comparison

The table compares Poisson MOI statistics across four experimental multiplicity regimes alongside Caspar–Klug capsid architectures:

| MOI Regime or Capsid Lattice | Parameter | $P(0)$ or Pentamers | $P(k = 1)$ or Hexamers | $P(k \ge 2)$ or Total Subunits | Mechanistic / Assay Significance |
| --- | --- | ---: | ---: | ---: | --- |
| Single-hit trace MOI | $m = 0.050$ | $0.9512$ | $0.0476$ | $0.0012$ ($2.5\%$ of infected) | Clean single-infection one-step kinetics |
| Low-MOI boundary | $m = 0.200$ | $0.8187$ | $0.1637$ | $0.0175$ ($9.7\%$ of infected) | Approaching $10\%$ co-infection threshold |
| Unity MOI | $m = 1.00$ | $0.3679$ | $0.3679$ | $0.2642$ ($41.8\%$ of infected) | Over one-third uninfected; heavy co-infection |
| High-MOI saturation | $m = 5.00$ | $0.0067$ | $0.0337$ | $0.9596$ ($96.6\%$ of infected) | Synchronous infection; strong $\lambda$ lysogeny bias |
| Minimal capsid ($h=1, k=0$) | $T = 1$ | $12$ pentamers | $0$ hexamers | $60$ subunits | Small ssDNA/ssRNA phages (e.g., $\phi$X174) |
| Medium capsid ($h=2, k=1$) | $T = 7$ | $12$ pentamers | $60$ hexamers | $420$ subunits | Skewed chiral lattice (e.g., phage $\lambda$, P22) |
| Large capsid ($h=3, k=1$) | $T = 13$ | $12$ pentamers | $120$ hexamers | $780$ subunits | Large dsDNA/dsRNA icosahedral shells |

## 4. Worked Example: Poisson MOI, Adsorption Decay, Burst Size, and Capsid Geometry

Suppose a synthetic phage suspension is added at adsorbed $\text{MOI } m = 1.20$ to a bacterial culture, while a separate icosahedral virus exhibits triangulation integers $(h, k) = (1, 1)$:

1. **Poisson infection fractions:**
   $$P(0) = e^{-1.20} = 0.3012, \qquad P(k \ge 1) = 1 - 0.3012 = 0.6988, \qquad P(k \ge 2) = 1 - 0.3012(2.20) = 0.3374.$$
   Among infected cells, $0.3374 / 0.6988 = 48.3\%$ are multiply infected.
2. **Adsorption kinetics check:** If host density is $C = 1.50 \times 10^8\text{ mL}^{-1}$ and $k_a = 2.00 \times 10^{-9}\text{ mL/min}$, then $k_a C = 0.300\text{ min}^{-1}$, giving adsorption half-time $t_{1/2,\text{ads}} = \ln(2)/0.300 = 2.31\text{ min}$; after $t = 5.00\text{ min}$, $P_{\text{free}}/P_0 = e^{-1.50} = 0.2231$ remain free and $77.69\%$ have adsorbed.
3. **One-step burst size:** If initial infective centers measure $I_0 = 4.00 \times 10^5\text{ mL}^{-1}$ and post-lysis plateau reaches $P_{\text{final}} = 3.60 \times 10^7\text{ PFU/mL}$, then $B = 3.60 \times 10^7 / 4.00 \times 10^5 = 90.0\text{ PFU/cell}$.
4. **Capsid subunits:** With $(h, k) = (1, 1)$, $T = 1^2 + 1(1) + 1^2 = 3$, giving $60 \times 3 = 180$ protein subunits ($12$ pentamers and $20$ hexamers).

## 5. Model Breakdown and Experimental Confounders

Simple Poisson MOI and deterministic one-step equations fail under five major biological and experimental confounders:

- **Cell-size heterogeneity and overdispersed adsorption:** In an asynchronous bacterial population, dividing cells have twice the surface area of newborn cells and therefore higher $k_a \propto r_b$. Averaging Poisson distributions over heterogeneous cell areas produces a negative-binomial (overdispersed) infection distribution with higher $P(0)$ and heavier high-$k$ tails than pure $e^{-m} m^k / k!$.
- **Reversible adsorption and receptor depletion:** Initial tail-fiber contact is often reversible before irreversible baseplate locking; at very high MOI ($m > 50$), finite surface receptor saturation and "lysis from without" (puncturing the cell envelope without replication) invalidate linear $k_a C$ decay.
- **Physical-to-infectious particle ratio ($> 1$) and defective interfering particles:** Many viral lysates contain broken capsids, empty heads, or deletion mutants that adsorb to receptors and trigger host defenses without producing plaques, creating discrepancies between physical particle MOI (electron microscopy/qPCR) and infectious PFU MOI.
- **Lysis inhibition and superinfection exclusion:** In phage T4, secondary adsorption by a late-arriving phage triggers a signaling cascade that delays lysis for hours (**lysis inhibition**), inflating burst size dramatically if dilution was insufficient; conversely, resident phages frequently block DNA injection by later phages (**superinfection exclusion**).
- **Host physiological coupling:** Starved or stationary-phase cells possess fewer ribosomes and slower ATP turnover, dramatically lengthening $\tau_L$, shrinking burst size $B$ (even down to pseudolysogeny), and shifting plaque efficiency of plating (EOP).

## 6. Scope Boundaries

All phage multiplicities, adsorption rates, burst sizes, and capsid lattices above are synthetic analytical models. Viral propagation or enrichment recipes, clinical virology diagnostics, antiviral/vaccine therapeutic claims, and dual-use or gain-of-function viral engineering are strictly excluded from this course.
