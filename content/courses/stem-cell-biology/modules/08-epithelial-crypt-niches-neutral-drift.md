# Epithelial and Intestinal Crypt Niches: Wnt/Notch Signaling and Neutral Clonal Drift

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Spatial Organization of the Intestinal Crypt Niche

The mammalian intestinal crypt base is a spatially confined, high-turnover stem-cell niche where **Lgr5+ crypt base columnar (CBC) stem cells** intercalate among secretory **Paneth cells** supplying short-range **Wnt3** and EGF, reinforced by stromal **R-spondin** (Lgr4/5–Rnf43/Znrf3 axis). As cells migrate upward out of the Wnt-high crypt base into the transit-amplifying zone, declining Wnt permits commitment. Two coupled mechanisms enforce confinement and cell-type alternation:
1. **Wnt/R-spondin reaction–diffusion boundary:** With base concentration $W_0$ at $x = 0$, diffusivity $D_W$, and clearance $k_W$, steady-state Wnt decays over **niche decay length** $\lambda_W = \sqrt{D_W / k_W}$, setting niche depth where $W(x_{\text{niche}}) = W_{\text{crit}}$:
   $$W(x) = W_0 e^{-x / \lambda_W}, \qquad x_{\text{niche}} = \lambda_W \ln\!\left(\frac{W_0}{W_{\text{crit}}}\right).$$
2. **Notch–Delta lateral inhibition:** High Delta ligand ($D_i$) activates Notch on immediate neighbors, repressing *ATOH1* via Hes1 to block secretory fate while sustaining absorptive/stem competence:
   $$\frac{dD_1}{dt} = \frac{\alpha}{1 + (\beta D_2)^n} - \gamma D_1, \qquad \frac{dD_2}{dt} = \frac{\alpha}{1 + (\beta D_1)^n} - \gamma D_2.$$
   As in Module 3, exceeding pitchfork threshold $s > (n - 1)^{-1/n}$ produces an alternating checkerboard of secretory Paneth/goblet cells surrounded by Notch-high neighbors.

## 2. First-Principles Derivation: 1D Circular Crypt Neutral-Drift Markov Chain, Fixation Probability, and $N^2/\lambda$ Scaling

Lineage tracing in intestinal crypts established that homeostatic renewal does not depend on rigid deterministic asymmetric divisions ($r = 1$). Instead, $N = N_{\text{eff}}$ equipotent stem cells arranged in a closed 1D ring around the crypt base compete neutrally via **stochastic symmetric replacement**: whenever one stem cell divides symmetrically ($S \to S + S$), one daughter displaces an immediate left or right neighbor out of the niche into the transit-amplifying zone.

### 2.1 Boundary-Driven Continuous-Time Voter Ring

Label a contiguous arc of $k \in \{0, 1, \dots, N\}$ genetically marked stem cells on the periodic ring, where every stem cell initiates symmetric replacement events at total per-cell rate $\lambda_{\text{rep}}$ ($\text{d}^{-1}$), pushing left or right with equal probability $1/2$. Crucially, **interior replacements** (a labeled cell replacing a labeled neighbor, or an unlabeled cell replacing an unlabeled neighbor) leave clone size $k$ unchanged! Only events crossing the **two clone boundaries** alter $k$:
- At each of the two boundaries, the labeled edge cell replaces its unlabeled neighbor at rate $\lambda_{\text{rep}} / 2$, giving total upward rate $w_k^+ = 2(\lambda_{\text{rep}}/2) = \lambda_{\text{rep}}$ ($k \to k + 1$).
- Conversely, at each boundary, the unlabeled edge cell replaces the labeled edge cell at rate $\lambda_{\text{rep}} / 2$, giving total downward rate $w_k^- = 2(\lambda_{\text{rep}}/2) = \lambda_{\text{rep}}$ ($k \to k - 1$).

Thus, for every interior clone size $1 \le k \le N - 1$, clone size executes a **continuous-time symmetric random walk** with constant jump rates $w_k^+ = w_k^- = \lambda_{\text{rep}}$ (independent of $k$) and absorbing boundaries at $k = 0$ (clonal extinction) and $k = N$ (monoclonal crypt fixation).

### 2.2 Exact Fixation Probability $P_{\text{fix}}(k) = k / N$

Let $u_k = \mathbb{P}(\text{fixation at } N \mid k_0 = k)$ with boundary conditions $u_0 = 0$ and $u_N = 1$. Conditioning on the first jump out of state $k$ (equally likely to step to $k + 1$ or $k - 1$) yields the discrete Laplace difference equation:

$$u_k = \frac{1}{2} u_{k+1} + \frac{1}{2} u_{k-1} \implies u_{k+1} - u_k = u_k - u_{k-1} = \Delta u \quad (\text{constant}).$$

Summing the $N$ equal increments from $k = 0$ to $N$ enforces $N \Delta u = u_N - u_0 = 1$, giving $\Delta u = 1 / N$ and:

$$P_{\text{fix}}(k) = u_k = \frac{k}{N}, \qquad P_{\text{fix}}(1) = \frac{1}{N_{\text{eff}}}.$$

### 2.3 Unconditional Absorption Time and Conditional Mean Time to Monoclonality

Let $\theta_k = \mathbb{E}_k[T_{\text{abs}}]$ be the **unconditional mean time to absorption** (either extinction at $0$ or fixation at $N$) starting from $k$ cells. Because total jump rate out of state $k$ is $2\lambda_{\text{rep}}$ (mean dwell time $1/(2\lambda_{\text{rep}})$ before stepping to $k \pm 1$ with probability $1/2$), the backward Kolmogorov equation is:

$$\theta_k = \frac{1}{2\lambda_{\text{rep}}} + \frac{1}{2}\theta_{k+1} + \frac{1}{2}\theta_{k-1} \implies \lambda_{\text{rep}}\left(\theta_{k+1} - 2\theta_k + \theta_{k-1}\right) = -1, \qquad \theta_0 = \theta_N = 0.$$

Testing the symmetric quadratic ansatz $\theta_k = A\,k(N - k)$ gives second difference $\theta_{k+1} - 2\theta_k + \theta_{k-1} = -2A$. Matching $-2 A \lambda_{\text{rep}} = -1$ yields $A = 1/(2\lambda_{\text{rep}})$ and the exact unconditional absorption time:

$$\theta_k = \frac{k(N - k)}{2\,\lambda_{\text{rep}}}.$$

To obtain the **conditional mean time to monoclonal fixation** $\tau_k = \mathbb{E}_k[T_{\text{fix}} \mid k \to N]$ (the timescale measured in surviving monoclonal crypts!), define the weighted variable $\phi_k = u_k \tau_k$. Conditioning on the first jump gives $u_k \tau_k = u_k\frac{1}{2\lambda_{\text{rep}}} + \frac{1}{2}u_{k+1}\tau_{k+1} + \frac{1}{2}u_{k-1}\tau_{k-1}$, or:

$$\lambda_{\text{rep}}\left(\phi_{k+1} - 2\phi_k + \phi_{k-1}\right) = -u_k = -\frac{k}{N}, \qquad \phi_0 = \phi_N = 0.$$

Because the right-hand side is linear in $k$, try the cubic polynomial $\phi_k = B\,k(N^2 - k^2)$ (which vanishes automatically at $k = 0$ and $k = N$). Evaluating its discrete second difference using $(k+1)^3 - 2k^3 + (k-1)^3 = 6k$:

$$\phi_{k+1} - 2\phi_k + \phi_{k-1} = -B\left[(k+1)^3 - 2k^3 + (k-1)^3\right] = -6 B k.$$

Equating $-6 B \lambda_{\text{rep}} k = -k / N$ determines $B = \frac{1}{6 N \lambda_{\text{rep}}}$ uniquely. Dividing $\phi_k = \frac{k(N^2 - k^2)}{6 N \lambda_{\text{rep}}}$ by $u_k = k/N$ proves the exact conditional fixation time for any initial clone arc $k$ and for a single founder ($k = 1$):

$$\tau_k = \frac{N^2 - k^2}{6\,\lambda_{\text{rep}}}, \qquad \tau_{\text{fix}} = \tau_1 = \frac{N_{\text{eff}}^2 - 1}{6\,\lambda_{\text{rep}}} \propto \frac{N_{\text{eff}}^2}{\lambda_{\text{rep}}}.$$

In the intermediate scaling regime ($1 \ll \lambda_{\text{rep}} t \ll N^2$), diffusive spread of the two boundaries makes mean surviving clone size grow as $\langle k(t) \mid k > 0 \rangle \propto \sqrt{\lambda_{\text{rep}} t}$ while surviving clone number decays as $S(t) \propto 1/\sqrt{\pi \lambda_{\text{rep}} t}$, keeping total labeled cell count conserved.

### 2.4 Non-Neutral Biased Competition on the Crypt Ring

If a mutant stem cell gains a local boundary displacement advantage with push bias $b = w^+/w^- > 1$, the difference equation becomes $u_k = \frac{b}{1+b} u_{k+1} + \frac{1}{1+b} u_{k-1}$, whose geometric solution $u_k = \frac{1 - b^{-k}}{1 - b^{-N}}$ lifts single-cell fixation probability far above the neutral $1/N$ baseline (directly bridging to Module 12's Moran selective sweep).

## 3. Quantitative Scaling & Regime Comparison Table

| Niche Competition Topology | Boundary Jump Rates $w_k^\pm$ | Fixation Prob $P_{\text{fix}}(1)$ | Conditional $\tau_{\text{fix}}$ Scaling | Intermediate Surviving Size $\langle k(t) \mid k>0 \rangle$ | Biological Meaning |
| --- | :---: | :---: | :---: | :---: | --- |
| 1D neutral voter ring (crypt base) | Constant $w_k^+ = w_k^- = \lambda_{\text{rep}}$ | $1 / N_{\text{eff}}$ | $(N_{\text{eff}}^2 - 1) / (6\lambda_{\text{rep}}) \propto N^2$ | Diffusive $\propto \sqrt{\lambda_{\text{rep}} t}$ | Slow $N^2$ geometric drift; protects niche diversity |
| Well-mixed neutral Moran pool | $w_k^\pm = \lambda_{\text{rep}} k(N-k)/(N-1)$ | $1 / N_{\text{eff}}$ | $\approx (N_{\text{eff}} - 1) / \lambda_{\text{rep}} \propto N$ | Faster linear drift | Lacks 1D spatial shielding |
| Small-crypt perturbation ($N \to N/2$) | Constant $\lambda_{\text{rep}}$ | Doubles ($2 / N_{\text{eff}}$) | Drops $4\times$ ($\propto N^2$) | Hits monoclonality $4\times$ faster | Niche shrinking accelerates clonal fixation |
| Biased mutant on 1D ring ($b = w^+/w^- > 1$) | $w^+ = b\,w^-$ | $(1 - b^{-1}) / (1 - b^{-N})$ | Ballistic $\propto N / (w^+ - w^-)$ | Linear expansion $\propto (w^+ - w^-)t$ | Somatic driver (e.g., *Apc*) sweeps crypt |
| Strictly asymmetric niche ($r = 1$) | $w_k^\pm = 0$ | $0$ (polyclonal forever) | $\infty$ | Constant $k = 1$ | Ruled out by crypt monoclonality data |

## 4. Worked Example: Wnt Niche Extent, Unconditional Absorption, and 1D Fixation

Consider synthetic intestinal crypt model `SynthCrypt-8A` with Wnt diffusivity $D_W = 12.0\ \mu\text{m}^2/\text{h}$, clearance $k_W = 0.030\text{ h}^{-1}$, base amplitude $W_0 = 100.0\text{ nM}$, commitment threshold $W_{\text{crit}} = 20.0\text{ nM}$, effective niche ring size $N_{\text{eff}} = 14$, and symmetric replacement rate $\lambda_{\text{rep}} = 0.25\text{ d}^{-1}$:

1. **Wnt decay length and niche depth:**
   $$\lambda_W = \sqrt{\frac{12.0}{0.030}} = 20.0\ \mu\text{m}, \qquad x_{\text{niche}} = 20.0\ln\!\left(\frac{100.0}{20.0}\right) = 20.0\ln(5) = 32.19\ \mu\text{m}.$$
2. **Fixation probability and conditional fixation time:** Starting from $k_0 = 1$ stem cell, $P_{\text{fix}}(1) = 1/14 = 0.07143$ ($7.14\%$), and conditional mean fixation time is:
   $$\tau_{\text{fix}} = \frac{14^2 - 1}{6 \times 0.25} = \frac{195}{1.50} = 130.0\text{ d}.$$
   By contrast, unconditional mean absorption time from $k = 1$ is only $\theta_1 = \frac{1 \times 13}{2 \times 0.25} = 26.0\text{ d}$ because $13/14$ of single-cell clones extinguish rapidly rather than fixing!
3. **Niche-shrinking scaling check:** Reducing $N_{\text{eff}}$ from $14$ to $8$ at fixed $\lambda_{\text{rep}}$ elevates $P_{\text{fix}}$ to $1/8 = 0.125$ while slashing $\tau_{\text{fix}}$ to $(64 - 1)/1.50 = 42.0\text{ d}$ ($3.10\times$ faster monoclonal conversion).

## 5. Model Breakdown & Experimental Confounders

1. **Center-vs-border positional bias in 3D crypts:** Stem cells located at the very crypt base adjacent to Paneth cells experience lower upward convective extrusion than cells at the upper niche rim; as a result, functional $N_{\text{eff}}$ inferred from drift kinetics is systematically smaller than total anatomical Lgr5+ cell counts.
2. **Injury-induced progenitor dedifferentiation:** Following epithelial damage, committed secretory or absorptive precursors can re-enter the crypt base and restore stemness, violating closed-ring conservation and resetting monoclonal conversion clocks.
3. **Crypt fission and multi-crypt patches:** Monoclonal crypts occasionally bifurcate via crypt fission to produce clonal patches spanning multiple adjacent crypts, which can mimic rapid selection if crypt-level boundaries are not resolved.
4. **Hidden non-neutral mutations:** Weakly advantageous variants ($b = 1.1\text{–}1.5$) shift fixation probability sharply above $1/N_{\text{eff}}$ while still permitting frequent stochastic loss, requiring large crypt cohorts to separate weak selection from neutral drift.
5. **Non-clinical and non-operational boundary:** All diffusivities, niche sizes, and drift times are synthetic mathematical abstractions with no clinical pathology grading, oncology guidance, or tissue-culture procedure implied.
