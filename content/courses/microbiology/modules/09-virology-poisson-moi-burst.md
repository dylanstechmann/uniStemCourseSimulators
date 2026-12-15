# Viral and Bacteriophage Replication, Poisson MOI, and One-Step Growth

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Baltimore Classification and Icosahedral Capsid Geometry

Viruses are obligate intracellular genetic parasites classified by Baltimore scheme according to genome polarity and mRNA synthesis route: dsDNA (Group I), ssDNA (Group II), dsRNA (Group III), positive-sense $(+)$ssRNA directly translatable by host ribosomes (Group IV), negative-sense $(-)$ssRNA requiring virion-packaged RNA-dependent RNA polymerase (Group V), retroviral $(+)$ssRNA with reverse transcription (Group VI), and gapped dsDNA with an RNA intermediate (Group VII).

Spherical icosahedral capsids conserve genetic coding space by repeating identical protein subunits in quasi-equivalent hexamers and pentamers. Under Caspar-Klug geometry, the triangulation number $T = h^2 + h k + k^2$ (for non-negative integers $h, k$) sets total capsid protein subunits:

$$N_{\text{subunits}} = 60\,T = 60\,(h^2 + h k + k^2),$$

arranged as $12$ pentamers (contributing $60$ subunits) plus $10(T - 1)$ hexamers (contributing $60(T - 1)$ subunits).

## 2. Poisson Multiplicity of Infection (MOI) Statistics

When $V_p$ infectious virions adsorb randomly and independently onto $C$ susceptible host cells, define the multiplicity of infection $m = V_p / C$ ($\text{PFU/cell}$). The fraction of cells receiving exactly $k$ phages follows the Poisson distribution:

$$P(k; m) = \frac{e^{-m}\,m^k}{k!}.$$

Three summary probabilities govern experimental design:
- **Uninfected fraction:** $P(k = 0) = e^{-m}$. Even at $\text{MOI } m = 1.0$, $e^{-1} = 36.8\%$ of cells escape infection completely!
- **Total infected fraction ($\ge 1$ phage):** $P(k \ge 1) = 1 - e^{-m}$.
- **Multiply infected fraction ($\ge 2$ phages):** $P(k \ge 2) = 1 - e^{-m}(1 + m)$. Co-infection is critical in temperate phage $\lambda$, where higher MOI shifts the CI/Cro bistable switch toward lysogeny rather than lysis.

## 3. One-Step Growth Kinetics and Burst Size

In Delbrück and Ellis's one-step growth experiment, phage adsorption is synchronized and free unadsorbed phages are diluted out before reinfection occurs. Early plaque assays on lysed vs. intact cells separate the **eclipse period** (no intracellular infectious virions exist while genome replication proceeds) from the **latent period** (time from adsorption until host lysis releases progeny). After lysis completes, plaque-forming units jump from initial infective centers $I_0$ to a plateau $P_{\text{final}}$, yielding the average **burst size** $B$:

$$B = \frac{P_{\text{final}}}{I_0} \quad [\text{PFU/infected cell}].$$

## 4. Worked Example: Poisson MOI, Burst Size, and Capsid Geometry

Suppose a synthetic phage lysate is added at $\text{MOI } m = 1.20$ to a bacterial suspension, while a separate icosahedral virus displays triangulation integers $(h, k) = (1, 1)$:

1. **Poisson infection fractions:**
   $$P(0) = e^{-1.20} = 0.3012, \qquad P(k \ge 1) = 1 - 0.3012 = 0.6988, \qquad P(k \ge 2) = 1 - 0.3012(2.20) = 0.3374.$$
2. **One-step burst size:** If initial infective centers measure $I_0 = 4.00 \times 10^5\text{ mL}^{-1}$ and the post-lysis plateau reaches $P_{\text{final}} = 3.60 \times 10^7\text{ PFU/mL}$, then $B = 3.60 \times 10^7 / 4.00 \times 10^5 = 90.0\text{ PFU/cell}$.
3. **Capsid subunits:** With $(h, k) = (1, 1)$, $T = 1^2 + 1(1) + 1^2 = 3$, giving $60 \times 3 = 180$ protein subunits ($12$ pentamers and $20$ hexamers).

## 5. Model Assumptions and Scope Boundaries

Poisson adsorption assumes uniform cell size, irreversible random collisions, and identical receptor density across the population; one-step growth assumes synchronous adsorption and absence of lysis-inhibition superinfection. All scenarios are synthetic models; viral propagation recipes, clinical virology, vaccine efficacy claims, and dual-use pathogen enhancement are strictly excluded.
