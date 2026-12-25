# Wafer Defect Density, Poisson & Murphy Yield Models, and Open-Hardware Sensor Make-vs.-Buy Economics

## Learning aims

A silicon photodiode, readout amplifier, or MEMS pressure sensor can satisfy every quantum-mechanical and circuit equation on paper and still fail completely as a practical scientific instrument if random cleanroom dust particles kill $90\%$ of the dies on each wafer or if custom photolithography mask costs swamp a small laboratory's budget. Connecting microdevice physics to **wafer manufacturing yield** and **open-hardware engineering economics** is essential for deciding when to buy commercial off-the-shelf (COTS) components, when to share a multi-project wafer (MPW) shuttle, and when a dedicated custom silicon mask set pays off. This lesson derives circular-wafer gross die count with edge loss, contrasts **Poisson uniform-defect yield** against **Murphy clustered-defect yield**, demonstrates why shrinking die area cuts unit good-die cost faster than linearly, and formulates the make-versus-buy break-even volume $N_{\mathrm{BE}}$ incorporating fixed non-recurring engineering (NRE) mask costs.

## Wafer geometry, diameter scaling, and defect clustering

Silicon wafers are circular discs of standardized diameter $d_w$ ($100\ \mathrm{mm}$, $150\ \mathrm{mm}$, $200\ \mathrm{mm}$, or $300\ \mathrm{mm}$ in commercial CMOS fabs, with $100\text{–}200\ \mathrm{mm}$ common in MEMS and photonic foundries). Because rectangular dies of area $A_d$ cannot tile curved wafer edges (and an outer edge-exclusion ring of $2\text{–}5\ \mathrm{mm}$ suffers resist bead buildup and handling damage), gross dies per wafer $N_{\mathrm{gross}}$ always fall below the naive area ratio $\pi d_w^2 / (4 A_d)$. A widely used geometric approximation incorporating perimeter edge loss is:

$$
N_{\mathrm{gross}} \approx \frac{\pi d_w^2}{4 A_d} - \frac{\pi d_w}{\sqrt{2 A_d}}.
$$

Inspecting the two terms clarifies why the industry invested tens of billions of dollars transitioning from $150\ \mathrm{mm}$ to $200\ \mathrm{mm}$ and $300\ \mathrm{mm}$ wafers: wafer area grows quadratically as $d_w^2$ ($2.25\times$ more silicon area going from $200\ \mathrm{mm}$ to $300\ \mathrm{mm}$), while the fractional edge-waste term shrinks inversely as $1 / d_w$, spreading per-wafer handling, oxidation, and deposition tool costs across far more dies.

Every lithography, etch, and deposition step introduces microscopic particulate, pinhole, or pattern-bridge defects. Only a subset—**killer defects** (mean density $D_0$ in defects per $\mathrm{cm}^2$)—land on critical structures large enough to short metal lines, rupture gate oxides, or jam MEMS gaps, rendering a die non-functional.

## Derivation: Poisson yield, Murphy clustered yield, and make-vs.-buy break-even

First assume killer defects scatter independently and uniformly across every wafer with constant spatial density $D_0$ ($\mathrm{cm}^{-2}$). For a die of active area $A_d$ ($\mathrm{cm}^2$), the expected number of killer defects landing on a single die is $\lambda_d = A_d D_0$. Under a Poisson counting distribution, the probability of observing exactly $k$ defects on a die is $P(k) = (\lambda_d^k / k!)\,e^{-\lambda_d}$. Setting $k = 0$ (zero killer defects) gives the **Poisson wafer yield model**:

$$
Y_P = P(k = 0) = \exp(-A_d D_0), \qquad Y_{P,\%} = 100\,\exp(-A_d D_0).
$$

Real cleanroom wafer maps rarely exhibit perfectly uniform random defects! Instead, scratches, gas-showerhead particles, and edge-ring contamination **cluster spatially**, meaning wafer-to-wafer and region-to-region defect density $D$ fluctuates around mean $D_0$ according to a probability density function $f(D)$. Averaging the local Poisson survival probability over $f(D)$ defines the **yield integral**:

$$
Y = \int_0^\infty e^{-A_d D}\,f(D)\,\mathrm{d}D.
$$

Because $e^{-A_d D}$ is strictly convex in $D$, Jensen's inequality guarantees mathematically that **spatial defect clustering always increases average yield** relative to uniform Poisson placement at the same mean $D_0$! Physically, clustering piles multiple killer defects onto the same already-dead dies, leaving more surviving defect-free dies elsewhere on the wafer.

Murphy (1964) replaced the unknown empirical distribution $f(D)$ with a clean symmetric **triangular distribution** peaking at $D_0$ over $[0, 2 D_0]$: $f(D) = D / D_0^2$ for $0 \le D \le D_0$ and $(2 D_0 - D) / D_0^2$ for $D_0 < D \le 2 D_0$. Integrating $e^{-A_d D} f(D)$ analytically in closed form yields the **Murphy yield formula**:

$$
Y_M = \left(\frac{1 - e^{-A_d D_0}}{A_d D_0}\right)^2, \qquad Y_{M,\%} = 100\left(\frac{1 - e^{-A_d D_0}}{A_d D_0}\right)^2.
$$

(Other clustering models use exponential $f(D)$—Seeds' model $Y_S = 1 / (1 + A_d D_0)$—or gamma $f(D)$—the negative-binomial model $Y_{NB} = (1 + A_d D_0 / \alpha_c)^{-\alpha_c}$ where smaller clustering parameter $\alpha_c$ means stronger clustering.) Check both limiting regimes:
- **Small-defect limit ($A_d D_0 \ll 1$):** Expanding $e^{-u} \approx 1 - u + u^2 / 2$ shows that Poisson, Murphy, and Seeds all converge identically to $Y \approx 1 - A_d D_0$.
- **Large-die / high-defect limit ($A_d D_0 \gtrsim 1$):** Poisson decays exponentially ($e^{-u}$), whereas Murphy decays algebraically ($\sim 1 / u^2$), predicting higher realistic yields for large imaging chips and reticles.

Now tie yield directly to manufacturing cost. Let $C_{\mathrm{wafer}}$ be the total wafer fabrication cost in synthetic unitless currency ($\mathrm{CU}$). The expected number of functional dies per wafer is $N_{\mathrm{good}} = N_{\mathrm{gross}}\,Y$, giving bare variable manufacturing cost per good die $C_{\mathrm{var}}$:

$$
C_{\mathrm{var}} = \frac{C_{\mathrm{wafer}}}{N_{\mathrm{gross}}\,Y}.
$$

Notice the remarkable **die-area compounding law**: shrinking die area $A_d$ reduces $C_{\mathrm{var}}$ **faster than linearly** because smaller $A_d$ simultaneously (1) increases gross dies $N_{\mathrm{gross}}$ roughly as $1 / A_d$ (even faster once circular edge waste shrinks) AND (2) boosts defect-free yield $Y(A_d D_0)$!

However, bare variable wafer cost $C_{\mathrm{var}}$ is only half the economic picture for university and open-hardware teams. Launching a custom silicon or MEMS process incurs substantial fixed **non-recurring engineering (NRE)** overhead $C_{\mathrm{NRE}}$ (CAD layout, mask reticle set, foundry setup, fixture tooling). Comparing total custom cost $C_{\mathrm{NRE}} + N\,C_{\mathrm{var}}$ across total production volume $N$ dies against purchasing commercial off-the-shelf (COTS) sensor dies at unit price $C_{\mathrm{buy}}$ (assuming $C_{\mathrm{var}} < C_{\mathrm{buy}}$) defines the **make-versus-buy break-even volume** $N_{\mathrm{BE}}$:

$$
C_{\mathrm{NRE}} + N_{\mathrm{BE}}\,C_{\mathrm{var}} = N_{\mathrm{BE}}\,C_{\mathrm{buy}} \implies N_{\mathrm{BE}} = \frac{C_{\mathrm{NRE}}}{C_{\mathrm{buy}} - C_{\mathrm{var}}}.
$$

Whenever a research lab's needed quantity satisfies $N \ll N_{\mathrm{BE}}$, paying dedicated custom mask NRE is economically prohibitive; the rational engineering routes are either purchasing COTS sensors or joining a **multi-project wafer (MPW) shuttle**, which splits one reticle and wafer run across dozens of independent designs to slash per-team NRE by an order of magnitude at the trade-off of receiving only $20\text{–}100$ prototype dies per shuttle.

## Fully worked example

Evaluate four wafer yield and open-hardware sensor economics scenarios using synthetic unitless currency ($\mathrm{CU}$):

1. **Poisson yield across two die sizes:** A compact sensor die ($A_d = 0.400\ \mathrm{cm}^2$) fabricated on a line with $D_0 = 0.500\ \mathrm{cm}^{-2}$ has defect product $A_d D_0 = 0.200$ and Poisson yield:
   $$
   Y_P = 100\,\exp(-0.200) = 81.87\%.
   $$
   Shrinking the die to $A_d = 0.250\ \mathrm{cm}^2$ on a cleaner $D_0 = 0.200\ \mathrm{cm}^{-2}$ line ($A_d D_0 = 0.050$) lifts Poisson yield to $100\,\exp(-0.050) = 95.12\%$.

2. **Murphy versus Poisson yield on a large imaging die:** For a large $1.00\ \mathrm{cm}^2$ scientific sensor die at $D_0 = 1.00\ \mathrm{cm}^{-2}$ ($A_d D_0 = 1.00$):
   $$
   Y_P = 100\,e^{-1} = 36.79\%, \qquad Y_M = 100\left(\frac{1 - e^{-1}}{1.00}\right)^2 = 100\,(0.63212)^2 = 39.96\%.
   $$
   Defect clustering lifts Murphy yield $+3.17$ percentage points ($+8.6\%$ relative) above uniform Poisson expectations.

3. **Variable die cost and make-vs.-buy break-even:** A synthetic open-hardware sensor line quotes $C_{\mathrm{wafer}} = 2400\ \mathrm{CU}$, $N_{\mathrm{gross}} = 200$ dies/wafer, Murphy yield $Y_M = 60.0\%$, and dedicated mask/NRE setup $C_{\mathrm{NRE}} = 60{,}000\ \mathrm{CU}$, competing against a COTS sensor priced at $C_{\mathrm{buy}} = 50.0\ \mathrm{CU/die}$:
   - Expected good dies per wafer: $N_{\mathrm{good}} = 200 \times 0.600 = 120$ dies.
   - Bare variable good-die cost: $C_{\mathrm{var}} = 2400 / 120 = 20.0\ \mathrm{CU/die}$.
   - Break-even volume:
     $$
     N_{\mathrm{BE}} = \frac{60{,}000\ \mathrm{CU}}{(50.0 - 20.0)\ \mathrm{CU/die}} = 2000\ \text{dies}.
     $$
   If a small academic microscopy lab needs only $150$ sensor modules, dedicated custom masks would cost $60{,}000 / 150 + 20 = 420\ \mathrm{CU/die}$—more than $8\times$ the COTS price—clearly favoring COTS components or a shared MPW shuttle run.

## Regimes and model breakdown

Four real-world manufacturing realities extend beyond bare front-end defect yield:
- **Back-end packaging, optical windows, and calibration costs:** Bare good-die cost $C_{\mathrm{var}}$ excludes wafer dicing, wire-bonding/flip-chip packaging, hermetic glass microscopy lids or microfluidic pressure ports, final functional test yield ($Y_{\mathrm{test}} < 1$), and per-unit optical/pressure calibration—which frequently exceed bare silicon cost on low-volume MEMS and imaging dies!
- **Parametric vs. catastrophic yield:** Random particles cause catastrophic opens/shorts, whereas systematic across-wafer variations in oxide thickness, CD, or etch depth cause **parametric yield loss** (dies that function electrically yet miss $V_{th}$, dark-current, or $f_0$ specs).
- **Redundancy and binning:** Large memory arrays and multi-core processors recover high effective yield via spare rows/columns and speed/core binning—options rarely available on single-diaphragm MEMS sensors.
- **Synthetic unitless currency:** All `CU` costs, wafer counts, and defect rates here are `synthetic-original` teaching quantities from an AI-assisted personal hobby and learning project; they are unreviewed, formative-only, and strictly non-operational, conferring zero commercial foundry procurement guidance, tape-out sign-off, or financial advice.
