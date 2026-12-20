# Complement Cascade Kinetics, C3 Amplification, and MAC Lysis Thresholds

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Convergence of Classical, Lectin, and Alternative Pathways on C3

The complement cascade is an extracellular proteolytic network amplifying surface triggers into opsonization, anaphylatoxin release (C3a, C5a), and membrane attack complex (MAC, C5b-9) assembly. Three initiation routes converge on C3 cleavage into C3a and covalently reactive C3b:
- **Classical pathway:** C1q binds clustered IgG Fc hexamers or surface-bound IgM to activate C1r/C1s, generating classical C3 convertase C4b2a.
- **Lectin pathway:** MBL or ficolins bind microbial carbohydrate arrays via MASP-1/2 to likewise form C4b2a.
- **Alternative pathway:** Spontaneous C3 thioester tick-over seeds surface C3b that binds Factor B; Factor D cleaves Factor B into alternative convertase C3bBb.

Because each deposited C3b can nucleate another C3bBb, the alternative pathway acts as an autocatalytic amplifier. Host sialic-acid surfaces recruit Factor H (accelerating C3bBb decay and serving as Factor I cofactor) alongside membrane regulators DAF (CD55), MCP (CD46), and CD59.

## 2. Michaelis-Menten Cleavage Flux and Exponential Amplification Thresholds

Active convertase $[E_{\text{conv}}]$ cleaves abundant plasma C3 with turnover $k_{\text{cat}}$ and Michaelis constant $K_M$:

$$v = \frac{k_{\text{cat}}[E_{\text{conv}}][\text{C3}]}{K_M + [\text{C3}]}.$$

Coupling covalent C3b deposition rate $k_{\text{amp}}$ against regulator decay $k_{\text{decay}}$ gives pre-saturation exponential growth:

$$\frac{dB}{dt} = (k_{\text{amp}} - k_{\text{decay}}) B(t) \implies B(t) = B_0 \exp\!\left[(k_{\text{amp}} - k_{\text{decay}}) t\right].$$

On host cells ($k_{\text{decay}} > k_{\text{amp}}$), tick-over C3b decays away; on foreign microbes ($k_{\text{amp}} > k_{\text{decay}}$), C3b doubles every $t_{\text{double}} = \ln(2)/(k_{\text{amp}} - k_{\text{decay}})$ and converts C3 convertases into C5 convertases.

## 3. Poisson Statistics of MAC Pore Formation and Lysis

C5 cleavage initiates C5b-9 transmembrane pore insertion. For rare independent pore insertions with mean functional pores per target cell $\lambda_{\text{MAC}}$, pore count follows a Poisson distribution $P(j) = \lambda_{\text{MAC}}^j e^{-\lambda_{\text{MAC}}}/j!$. Single-hit ($k = 1$) and multi-hit ($k \ge 2$, e.g., under CD59 or membrane repair) lysis probabilities are:

$$P_{\text{lysis},1} = 1 - e^{-\lambda_{\text{MAC}}}, \qquad P_{\text{lysis},k} = 1 - \sum_{j=0}^{k-1} \frac{\lambda_{\text{MAC}}^j e^{-\lambda_{\text{MAC}}}}{j!}.$$

## 4. First-Principles Derivation: Autocatalytic C3b Amplification, Factor H Criticality, and Multi-Hit MAC Survival

### 4.1 Coupled C3b–C3bBb Autocatalytic Loop and Surface-Acceptor Saturation

Let $B(t)$ and $E(t)$ denote surface densities of active C3b and alternative convertase C3bBb on a target carrying maximum covalent acceptor density $B_{\max}$. Factor B/D recruitment assembles convertase at rate $k_B B$, while convertase dissociates spontaneously at rate $k_{\text{diss}}$ and via Factor H decay acceleration at rate $k_{\text{FH}}[H]$:

$$\frac{dE}{dt} = k_B B - \left(k_{\text{diss}} + k_{\text{FH}}[H]\right) E, \qquad \frac{dB}{dt} = f_{\text{dep}} k_{\text{cat,eff}} E \left(1 - \frac{B}{B_{\max}}\right) - k_{\text{deg}} B,$$

where $k_{\text{cat,eff}} = k_{\text{cat}}[\text{C3}]/(K_M + [\text{C3}])$, $f_{\text{dep}} \in (0, 1)$ is covalent thioester attachment efficiency against microsecond water hydrolysis, and $k_{\text{deg}}$ is C3b inactivation rate. Applying the quasi-steady convertase approximation ($dE/dt \approx 0 \implies E = \frac{k_B}{k_{\text{diss}} + k_{\text{FH}}[H]} B$) yields the logistic autocatalytic ODE:

$$\frac{dB}{dt} = k_{\text{amp}}([H])\,B\left(1 - \frac{B}{B_{\max}}\right) - k_{\text{deg}} B, \qquad k_{\text{amp}}([H]) = \frac{\alpha_0}{k_{\text{diss}} + k_{\text{FH}}[H]},$$

with $\alpha_0 = f_{\text{dep}} k_{\text{cat,eff}} k_B$. Early growth ($B \ll B_{\max}$) recovers $\dot{B} = (k_{\text{amp}} - k_{\text{deg}})B$. To integrate the full nonlinear equation for $k_{\text{amp}} > k_{\text{deg}}$, define the carrying capacity $B_\infty = B_{\max}(1 - k_{\text{deg}}/k_{\text{amp}})$ and net rate $r = k_{\text{amp}} - k_{\text{deg}}$, so $\dot{B} = r B (1 - B/B_\infty)$. Applying the Bernoulli substitution $u = 1/B$ transforms the ODE into the linear equation $\dot{u} + r u = r/B_\infty$, whose exact solution gives:

$$B(t) = \frac{B_\infty}{1 + \left(\frac{B_\infty}{B_0} - 1\right)\exp\![\,-(k_{\text{amp}} - k_{\text{deg}}) t]}.$$

Differentiating twice shows that surface deposition velocity $\dot{B}$ peaks at the inflection density $B_{\text{inf}} = B_\infty / 2$, marking the transition from autocatalytic runaway to steric acceptor saturation.

### 4.2 Factor H Decay-Acceleration Criticality Threshold

The linear eigenvalue around clean surface $B = 0$ is $\lambda([H]) = k_{\text{amp}}([H]) - k_{\text{deg}}$. Setting $\lambda([H]_{\text{crit}}) = 0$ defines the exact **Factor H self-protection criticality threshold**:

$$\frac{\alpha_0}{k_{\text{diss}} + k_{\text{FH}}[H]_{\text{crit}}} = k_{\text{deg}} \implies [H]_{\text{crit}} = \frac{\alpha_0 / k_{\text{deg}} - k_{\text{diss}}}{k_{\text{FH}}}.$$

At $[H] = [H]_{\text{crit}}$ the surface undergoes a transcritical bifurcation: host membranes ($[H] > [H]_{\text{crit}}$) extinguish tick-over perturbations ($\lambda < 0$), whereas foreign membranes ($[H] < [H]_{\text{crit}}$) amplify to $B_\infty > 0$. Properdin binding stabilizes C3bBb by cutting $k_{\text{diss}}$ 5–10-fold, expanding the amplification margin on microbial surfaces.

### 4.3 Derivation of Multi-Hit Poisson MAC Survival and Threshold Steepness

Model a target cell membrane as comprising $N_{\text{site}}$ independent lipid domains, each receiving a functional C5b-9 pore with small probability $p = \lambda_{\text{MAC}}/N_{\text{site}}$ during complement exposure. The binomial probability of inserting exactly $j$ pores is $\binom{N_{\text{site}}}{j} p^j (1 - p)^{N_{\text{site}} - j}$. Taking $N_{\text{site}} \to \infty$ at fixed mean pore count $\lambda_{\text{MAC}} = N_{\text{site}} p$ yields the exact Poisson distribution:

$$\lim_{N_{\text{site}} \to \infty} \frac{N_{\text{site}}(N_{\text{site}}-1)\cdots(N_{\text{site}}-j+1)}{j!} \left(\frac{\lambda_{\text{MAC}}}{N_{\text{site}}}\right)^j \left(1 - \frac{\lambda_{\text{MAC}}}{N_{\text{site}}}\right)^{N_{\text{site}}-j} = \frac{\lambda_{\text{MAC}}^j e^{-\lambda_{\text{MAC}}}}{j!}.$$

Summing surviving microstates $j = 0, 1, \dots, k - 1$ gives the multi-hit survival function $S_k(\lambda_{\text{MAC}}) = e^{-\lambda_{\text{MAC}}} \sum_{j=0}^{k-1} \lambda_{\text{MAC}}^j/j!$. Differentiating $P_{\text{lysis},k} = 1 - S_k$ with respect to $\lambda_{\text{MAC}}$ causes interior terms to telescope identically:

$$\frac{d P_{\text{lysis},k}}{d \lambda_{\text{MAC}}} = e^{-\lambda_{\text{MAC}}} \sum_{j=0}^{k-1} \frac{\lambda_{\text{MAC}}^j}{j!} - e^{-\lambda_{\text{MAC}}} \sum_{j=1}^{k-1} \frac{\lambda_{\text{MAC}}^{j-1}}{(j-1)!} = \frac{\lambda_{\text{MAC}}^{k-1} e^{-\lambda_{\text{MAC}}}}{(k-1)!}.$$

Thus $P_{\text{lysis},k}$ is the cumulative Erlang-$k$ distribution, whose steepest slope in $\lambda_{\text{MAC}}$ occurs at $\lambda = k - 1$ and whose logarithmic steepness at $\lambda = k$ scales as $\frac{k^k e^{-k}}{(k-1)!} \approx \sqrt{k/(2\pi)}$ by Stirling's formula. Raising the pore requirement $k$ via host CD59 or active membrane repair therefore both elevates the median lytic dose ($\lambda_{50,1} = \ln 2 \approx 0.693$, $\lambda_{50,2} \approx 1.678$, $\lambda_{50,3} \approx 2.674$) and sharpens the sigmoidal threshold protecting nucleated cells from sporadic sublytic insertions.

## 5. Worked Example: Synthetic Complement Surface `SynthComp-2`

On unprotected synthetic target `SynthComp-2` ($B_0 = 200\text{ sites/cell}$, $k_{\text{amp}} = 0.180\text{ min}^{-1}$, $k_{\text{decay}} = 0.060\text{ min}^{-1}$, $\lambda_{\text{MAC}} = 2.40\text{ pores/cell}$):

1. **Amplification rate and density:** $k_{\text{net}} = 0.120\text{ min}^{-1}$, $t_{\text{double}} = \ln(2)/0.120 = 5.776\text{ min}$, and $B(20) = 200 e^{2.40} = 2205\text{ sites/cell}$.
2. **Single-hit vs. two-hit MAC lysis:** For $k = 1$, $P_{\text{lysis},1} = 1 - e^{-2.40} = 0.9093$; for $k = 2$, $P_{\text{lysis},2} = 1 - (1 + 2.40)e^{-2.40} = 0.6916$.
3. **Convertase flux:** At $[E_{\text{conv}}] = 10.0\text{ nM}$, $k_{\text{cat}} = 2.0\text{ s}^{-1}$, $K_M = 4.0\ \mu\text{M}$, $[\text{C3}] = 6.0\ \mu\text{M}$, $v = 2.0(10.0)(6.0)/10.0 = 12.0\text{ nM/s}$.
4. **Factor H criticality:** With $\alpha_0 = 0.080\text{ min}^{-2}$, $k_{\text{diss}} = 0.20\text{ min}^{-1}$, $k_{\text{deg}} = 0.10\text{ min}^{-1}$, and $k_{\text{FH}} = 0.0050\text{ (nM}\cdot\text{min)}^{-1}$, $[H]_{\text{crit}} = (0.80 - 0.20)/0.0050 = 120.0\text{ nM}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Complement Regime | Dimensionless / Critical Ratio | Governing Rate or Survival Law | Physical Outcome |
| --- | --- | --- | --- |
| Host self-protection | $[H] > [H]_{\text{crit}}$ ($\lambda < 0$) | $B(t) \sim B_0 e^{-|\lambda| t} \to 0$ | Tick-over C3bBb decays before amplification |
| Pre-saturation microbial growth | $[H] < [H]_{\text{crit}}$, $B \ll B_{\max}$ | $t_{\text{double}} = \frac{\ln 2}{k_{\text{amp}} - k_{\text{deg}}}$ | Exponential opsonization within minutes |
| Acceptor-saturated plateau | $B \to B_\infty$ | Logistic ceiling $B_{\max}(1 - k_{\text{deg}}/k_{\text{amp}})$ | Dense C3b favors C5 convertase stoichiometry |
| Substrate-limited C3 | $[\text{C3}] \ll K_M$ | $v \approx (k_{\text{cat}}/K_M)[E_{\text{conv}}][\text{C3}]$ | Local C3 consumption limits biofilm killing |
| Single-hit MAC lysis | $k = 1$, $\lambda_{50,1} = 0.693$ | $P_{\text{lysis},1} = 1 - e^{-\lambda_{\text{MAC}}}$ | Graded lysis sensitive to single pore insertion |
| Multi-hit CD59 repair | $k \ge 2$, $\lambda_{50,k} \approx k - 1/3$ | $P_{\text{lysis},k} = 1 - e^{-\lambda}\sum_{j=0}^{k-1}\lambda^j/j!$ | Sharp sigmoidal protection against sublytic hits |

## 7. Model Breakdown & Experimental Confounders

Reduced C3b-amplification and Poisson-MAC models fail under four practical confounders:
1. **Bulk C3 and Factor B depletion:** In finite-volume serum assays, abundant targets consume fluid-phase C3 and Factor B, lowering $k_{\text{cat,eff}}$ mid-run and mimicking elevated Factor H decay.
2. **Nanoscale C3b clustering and C5 switch:** Because nascent C3b diffuses only tens of nanometers before thioester hydrolysis, opsonization forms microdomains where extra C3b flips C3bBb into C5 convertase nonlinearly.
3. **Sublytic pore shedding and population heterogeneity:** Nucleated cells shed MAC pores via endocytosis/blebbing and vary in regulator density, producing overdispersed pore distributions that flatten apparent lysis curves.
4. **Non-operational scope boundaries:** All numbers (`SynthComp-2`) are synthetic models; no clinical complement-inhibition dosing, diagnostic hemolytic assay calibration, or wet-lab serum handling protocol is included.
