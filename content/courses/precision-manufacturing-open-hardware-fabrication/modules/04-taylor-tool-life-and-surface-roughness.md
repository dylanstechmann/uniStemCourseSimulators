# Taylor Tool-Life Scaling, Kinematic Surface Roughness & Cutting Economics

## Learning aims

Increasing cutting speed $V$ boosts material removal rate linearly, yet tool edge temperature rises steeply with speed and accelerates thermally activated diffusion, oxidation, and flank wear exponentially. Simultaneously, pushing feed per revolution $f$ upward saves machining seconds at the price of quadratically taller feed-mark scallops on the finished surface. Balancing tool-replacement cost, cycle time, and surface finish is therefore a coupled optimization problem rather than a single-variable guess. This lesson derives Frederick Taylor's empirical power-law tool-life scaling from log-log wear data, develops exact geometric expressions for ideal turning arithmetic roughness $R_a$ and ball-end mill scallop height, and solves Gilbert's classic minimum-cost and maximum-production cutting speeds.

## Tool wear mechanisms and Taylor's tool-life scaling law

A cutting insert degrades simultaneously by **abrasive flank wear** (land width $VB$ on the clearance face, which degrades dimensional accuracy and increases rubbing forces), **diffusive crater wear** on the hot rake face, **notch wear** at the depth-of-cut line, and sudden brittle **edge chipping** under interrupted cuts. In standardized tool-life testing, end of useful life $T$ (in minutes of active cutting time) is defined when uniform flank wear reaches a threshold such as $VB = 0.30\ \mathrm{mm}$.

Across the steady thermally controlled flank-wear regime, Taylor observed that cutting speed $V$ ($\mathrm{m/min}$) and tool life $T$ ($\mathrm{min}$) follow a clean power law:

$$
V\, T^n = C,
$$

where $n$ is the dimensionless **Taylor wear exponent** and $C$ is the cutting speed giving a one-minute tool life (units $\mathrm{m/min}\cdot\mathrm{min}^n$). Taking natural logarithms converts the relation into a straight line for experimental regression:

$$
\ln V = \ln C - n \ln T, \qquad T = \left(\frac{C}{V}\right)^{1/n}.
$$

Typical teaching exponents reflect thermal hardness of the tool substrate: $n \approx 0.10\text{ to }0.15$ for high-speed steel (very sensitive to speed increases), $n \approx 0.20\text{ to }0.30$ for uncoated and coated tungsten carbide, and $n \approx 0.40\text{ to }0.70$ for ceramics and polycrystalline cubic boron nitride. Comparing two cutting speeds $V_1$ and $V_2$ cancels $C$ directly:

$$
\frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{1/n}.
$$

When $n = 0.25$ ($1/n = 4$), raising cutting speed by a seemingly modest $+20\%$ ($V_2/V_1 = 1.20$) cuts tool life by a factor of $1.20^{-4} = 0.482$—more than half the tool's life disappears for a $20\%$ speedup! Extended Taylor equations incorporate feed $f$ and depth of cut $d$ via $V T^n f^a d^b = C'$, where typically $n > a > b$, confirming that cutting speed dominates thermal wear far more strongly than depth of cut.

## Derivation: ideal kinematic turning roughness and ball-end mill cusp height

### 1. Ideal turning roughness $R_{\mathrm{max}}$ and $R_a$

Consider single-point turning with a rigid tool having circular nose radius $r$ advancing axially by feed $f$ per revolution ($f \ll r$). Each pass carves a circular arc of radius $r$ centered at axial positions $x = 0, \pm f, \pm 2f, \dots$. Within one symmetric feed pitch $x \in [-f/2, +f/2]$, the exact circular arc profile measured upward from its trough is

$$
y(x) = r - \sqrt{r^2 - x^2}.
$$

Expanding the square root by the binomial series for $|x| \le f/2 \ll r$ yields the parabolic approximation:

$$
y(x) \approx r - r\left(1 - \frac{x^2}{2 r^2}\right) = \frac{x^2}{2 r}.
$$

The ideal **peak-to-valley roughness** $R_{\mathrm{max}}$ (or theoretical $R_t$) occurs at the cusp intersection $x = \pm f/2$:

$$
R_{\mathrm{max}} = y\left(\frac{f}{2}\right) = \frac{(f/2)^2}{2 r} = \frac{f^2}{8 r}.
$$

To compute the **arithmetic average roughness** $R_a$, first locate the profile mean line $\bar{y}$ across the half-period $[0, f/2]$:

$$
\bar{y} = \frac{2}{f}\int_0^{f/2} \frac{x^2}{2 r}\,dx = \frac{2}{f}\left[\frac{x^3}{6 r}\right]_0^{f/2} = \frac{f^2}{24 r} = \frac{1}{3} R_{\mathrm{max}}.
$$

The curve $y(x)$ crosses the mean line $\bar{y}$ at $x_0 = \sqrt{2 r \bar{y}} = \frac{f}{2\sqrt{3}}$. Because area below the mean line equals area above it, $R_a$ equals twice the integral of $(\bar{y} - y(x))$ over $[0, x_0]$ divided by the half-period $f/2$:

$$
R_a = \frac{2}{f/2}\int_0^{x_0} \left(\frac{f^2}{24 r} - \frac{x^2}{2 r}\right) dx = \frac{4}{f}\left(\frac{f^2 x_0}{24 r} - \frac{x_0^3}{6 r}\right) = \frac{4}{f}\cdot \frac{f^2}{24 r}\cdot \frac{2}{3} x_0 = \frac{f^2}{18\sqrt{3}\, r}.
$$

Evaluating $18\sqrt{3} \approx 31.177$, manufacturing engineering universally adopts the standard clean design form

$$
R_a \approx \frac{f^2}{32\, r} \qquad (f \ll r).
$$

Because $R_a$ scales with the **square of feed** and inversely with nose radius, halving the finishing feed quarters ideal surface roughness ($4\times$ smoother) while doubling pass duration! Identical circular-cusp geometry governs 3-axis CNC surface sculpting with a ball-end mill of radius $R_b$ stepped over laterally by distance $s \ll R_b$, giving **scallop (cusp) height**

$$
h_{\mathrm{sc}} \approx \frac{s^2}{8 R_b}.
$$

### 2. Gilbert minimum-cost and maximum-production cutting speeds

For a single turning pass of length $L_c$ on a shaft of diameter $D$ at fixed feed $f$, the active cutting time per part is $t_m = \frac{\pi D L_c}{1000 f V} = \frac{K}{V}$. Let $C_o$ be the shop operating rate ($\mathrm{CU/min}$), $t_h$ fixed load/unload time per part, $t_c$ tool-change time, and $C_e$ the cost of one fresh cutting edge ($\mathrm{CU}$). Since $t_m / T$ edges are consumed per part, total variable cost per part is

$$
C_{\mathrm{part}}(V) = C_o t_h + C_o t_m + \frac{t_m}{T}\left(C_o t_c + C_e\right) = C_o t_h + \frac{C_o K}{V} + \frac{K V^{\frac{1}{n} - 1}}{C^{1/n}}\left(C_o t_c + C_e\right).
$$

Differentiating with respect to $V$ and setting $\frac{d C_{\mathrm{part}}}{dV} = 0$ cancels $K$ cleanly and isolates the **minimum-cost tool life** $T_{\mathrm{opt}}$ and corresponding **minimum-cost cutting speed** $V_{\mathrm{opt}}$:

$$
T_{\mathrm{opt}} = \left(\frac{1 - n}{n}\right)\left(t_c + \frac{C_e}{C_o}\right), \qquad V_{\mathrm{opt}} = \frac{C}{T_{\mathrm{opt}}^n}.
$$

Setting $C_e = 0$ minimizes total cycle time per part instead of cost, yielding the **maximum-production-rate tool life** $T_{\mathrm{max}}$ and speed $V_{\mathrm{max}}$:

$$
T_{\mathrm{max}} = \left(\frac{1 - n}{n}\right) t_c, \qquad V_{\mathrm{max}} = \frac{C}{T_{\mathrm{max}}^n}.
$$

Every rational shop operating point lies inside the **high-efficiency machining range** $V_{\mathrm{opt}} \le V \le V_{\mathrm{max}}$: running slower than $V_{\mathrm{opt}}$ wastes both time and money, while running faster than $V_{\mathrm{max}}$ burns edges so quickly that tool-change downtime slows net output!

## Fully worked example

An open-hardware lathe shaft is finish-turned in alloy steel using an uncoated carbide insert obeying Taylor constants $n = 0.25$ and $C = 300.0\ \mathrm{m/min}\cdot\mathrm{min}^{0.25}$ with nose radius $r = 0.80\ \mathrm{mm}$. Shop operating rate is $C_o = 1.50\ \mathrm{CU/min}$, insert indexing takes $t_c = 2.00\ \mathrm{min}$, and each cutting edge costs $C_e = 6.00\ \mathrm{CU}$.

1. **Taylor speed-life sensitivity:** At baseline cutting speed $V_1 = 150.0\ \mathrm{m/min}$,
   $$
   T_1 = \left(\frac{300.0}{150.0}\right)^{1/0.25} = 2.00^4 = 16.00\ \mathrm{min}.
   $$
   Raising speed $+20\%$ to $V_2 = 180.0\ \mathrm{m/min}$ reduces life to
   $$
   T_2 = \left(\frac{300.0}{180.0}\right)^4 = (1.6667)^4 = 7.72\ \mathrm{min} \quad (-51.8\%\ \text{tool life}).
   $$

2. **Ideal turning roughness and ball-end mill cusp comparison:** At finishing feed $f = 0.160\ \mathrm{mm/rev}$ with $r = 0.80\ \mathrm{mm}$,
   $$
   R_{\mathrm{max}} = \frac{0.160^2}{8(0.80)} = 0.00400\ \mathrm{mm} = 4.00\ \mu\mathrm{m}, \qquad R_a = \frac{0.160^2}{32(0.80)} = 0.00100\ \mathrm{mm} = 1.00\ \mu\mathrm{m}.
   $$
   Cutting the feed in half to $f = 0.080\ \mathrm{mm/rev}$ quarters ideal roughness to $R_a = 0.250\ \mu\mathrm{m}$. For a parallel comparison on a sculpted 3-axis fixture surface cut by a ball-end mill of radius $R_b = 4.00\ \mathrm{mm}$ at lateral stepover $s = 0.40\ \mathrm{mm}$, the scallop height is $h_{\mathrm{sc}} = 0.40^2 / (8 \times 4.00) = 0.0050\ \mathrm{mm} = 5.00\ \mu\mathrm{m}$.

3. **Gilbert high-efficiency machining window ($V_{\mathrm{opt}}$ to $V_{\mathrm{max}}$):**
   With $(1 - n)/n = 0.75/0.25 = 3.00$:
   $$
   T_{\mathrm{opt}} = 3.00\left(2.00 + \frac{6.00}{1.50}\right) = 18.00\ \mathrm{min} \implies V_{\mathrm{opt}} = \frac{300.0}{18.00^{0.25}} = 145.6\ \mathrm{m/min},
   $$
   $$
   T_{\mathrm{max}} = 3.00(2.00) = 6.00\ \mathrm{min} \implies V_{\mathrm{max}} = \frac{300.0}{6.00^{0.25}} = 191.7\ \mathrm{m/min}.
   $$
   Operating at $V_1 = 150.0\ \mathrm{m/min}$ sits right inside the economic band near minimum cost, whereas jumping above $192\ \mathrm{m/min}$ loses both cost efficiency and net parts per hour.

## Regimes and model breakdown

Ideal Taylor and kinematic roughness formulas fail sharply at extreme low feeds and extreme low speeds. Below a material-dependent low-speed threshold (for example, $V \lesssim 30\text{ to }50\ \mathrm{m/min}$ in mild steel with carbide), **built-up edge (BUE)** adhesion causes tool life to *drop* as speed decreases—violating Taylor's monotonic power law—and deposits rough smeared fragments that inflate actual $R_a$ three- to five-fold above $f^2/(32 r)$. Similarly, reducing feed below the cutting edge hone radius ($f \lesssim 0.03\text{ to }0.05\ \mathrm{mm/rev}$) triggers **ploughing and side flow**, imposing a roughness floor where shrinking $f$ no longer smooths the part. Finally, in multi-flute milling, spindle **runout** (even $5\text{ to }10\ \mu\mathrm{m}$) causes one dominant tooth to leave marks spaced at $z f_z$ rather than $f_z$, degrading finish unless runout is controlled via precision shrink-fit or hydraulic chucks. All Taylor and economic numbers here are synthetic educational models and carry no shop-floor safety authorization or production release approval.
