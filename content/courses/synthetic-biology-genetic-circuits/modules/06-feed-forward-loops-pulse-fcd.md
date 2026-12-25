# Coherent & Incoherent Feed-Forward Loops: Sign-Sensitive Delays, Pulses & Fold-Change Detection

## Learning aims

Feed-forward loops (FFLs)—three-node directed acyclic motifs in which an upstream regulator $X$ controls an output gene $Z$ both directly and indirectly through an intermediate regulator $Y$—are among the most statistically enriched motifs in natural transcriptional networks and the most versatile signal-processing building blocks in synthetic biology. Because an FFL contains no feedback cycle, it cannot exhibit bistability or autonomous oscillations; instead, it performs precision **temporal filtering, pulse generation, exact steady-state adaptation, and Weber-law fold-change detection (FCD)**. In this module we classify the eight coherent and incoherent FFL architectures, derive exact sign-sensitive delay times for coherent persistence filters (C1-FFL), solve analytical pulse trajectories and peak timing for incoherent feed-forward loops (I1-FFL), and prove exact scale-invariant fold-change detection in the strong-repression I1-FFL limit.

## Classification of coherent and incoherent feed-forward loops

An FFL consists of three transcriptional edges: $X \to Y$, $X \to Z$, and $Y \to Z$, where each edge may be activating ($+$) or repressing ($-$), yielding $2^3 = 8$ topological types:
- **Coherent FFLs (4 types: C1–C4):** The sign of the indirect path ($X \to Y \to Z$, equal to the product of the two edge signs) **agrees** with the sign of the direct edge ($X \to Z$). The canonical **Type-1 coherent FFL (C1-FFL)** has all three edges activating ($+, +, +$).
- **Incoherent FFLs (4 types: I1–I4):** The indirect path sign **opposes** the direct edge sign. The canonical **Type-1 incoherent FFL (I1-FFL)** has $X$ activating both $Y$ and $Z$ ($+, +$) while intermediate $Y$ represses $Z$ ($-$).

When two regulators ($X$ and $Y$) converge on promoter $Z$, their cis-regulatory integration logic further shapes signal processing—typically approximated by **AND logic** (both $X$ and $Y$ required for $Z$ transcription) or **OR logic** (either $X$ or $Y$ sufficient for $Z$ transcription).

## Derivation: Sign-sensitive persistence delays, I1-FFL pulses, and fold-change detection

### 1. Coherent C1-FFL sign-sensitive delay (AND vs. OR logic)

Consider a C1-FFL with **AND logic** at promoter $Z$: transcription of $Z$ turns ON only when $X$ is active AND intermediate concentration $Y(t)$ exceeds an activation threshold $K_{yz}$. Suppose $X$ steps from $0$ to a saturating ON level at $t = 0$, driving $Y(t)$ from $Y(0) = 0$ toward steady state $Y_{\mathrm{ss}} = \beta_y / \gamma_y > K_{yz}$:

$$\begin{aligned}
\frac{dY}{dt} &= \beta_y - \gamma_y Y \implies Y(t) = Y_{\mathrm{ss}}\big(1 - \exp(-\gamma_y t)\big).
\end{aligned}$$

Setting $Y(T_{\mathrm{on}}) = K_{yz}$ gives the exact **ON-step turn-on delay**:

$$T_{\mathrm{on}} = \frac{1}{\gamma_y}\ln\!\left(\frac{1}{1 - K_{yz} / Y_{\mathrm{ss}}}\right).$$

Now turn $X$ OFF abruptly after $Y$ has reached $Y_{\mathrm{ss}}$. Because promoter $Z$ obeys AND logic, removing $X$ shuts off $Z$ synthesis **immediately** ($T_{\mathrm{off}} = 0$), even though $Y(t)$ decays slowly! This asymmetry defines a **sign-sensitive delay element**:
- **C1-FFL with AND logic** rejects brief spurious ON spikes shorter than $T_{\mathrm{on}}$ (**ON-persistence detector**), yet shuts off instantaneously when input disappears.
- **C1-FFL with OR logic** turns ON immediately ($T_{\mathrm{on}} = 0$, via the direct $X \to Z$ arm), yet sustains output during brief OFF dropouts for duration $T_{\mathrm{off}} = \frac{1}{\gamma_y}\ln(Y_{\mathrm{ss}} / K_{yz})$ until $Y(t)$ decays below $K_{yz}$ (**OFF-persistence buffer**)!

### 2. Incoherent I1-FFL analytical pulse trajectory and peak timing

In an **I1-FFL**, stepping input $X$ ON immediately stimulates $Z$ via the fast direct arm ($X \to Z$), while intermediate repressor $Y$ accumulates more slowly and eventually shuts down $Z$ via the delayed inhibitory arm ($Y \dashv Z$), producing a transient **pulse**!

Consider two instructive analytical models of the I1-FFL pulse:

**Model A (Exponentially gated pulse — exact peak timing):**
Suppose a saturating input step at $t = 0$ initiates synthesis of $Z$ that decays exponentially at rate $\gamma_y$ as repressor $Y$ accumulates ($\beta_z e^{-\gamma_y t}$), while $Z$ clears at first-order rate $\gamma_z \neq \gamma_y$ starting from $Z(0) = 0$:

$$\begin{aligned}
\frac{dZ}{dt} &= \beta_z \exp(-\gamma_y t) - \gamma_z Z, \qquad Z(0) = 0, \\
Z(t) &= \frac{\beta_z}{\gamma_z - \gamma_y}\Big(\exp(-\gamma_y t) - \exp(-\gamma_z t)\Big).
\end{aligned}$$

Setting $\frac{dZ}{dt} = 0$ (i.e., $-\gamma_y e^{-\gamma_y t_{\mathrm{peak}}} + \gamma_z e^{-\gamma_z t_{\mathrm{peak}}} = 0$) yields the exact **pulse peak time** and **peak height**:

$$\begin{aligned}
t_{\mathrm{peak}} &= \frac{\ln(\gamma_z / \gamma_y)}{\gamma_z - \gamma_y}, \\
Z_{\mathrm{peak}} &= \frac{\beta_z}{\gamma_z}\exp(-\gamma_y t_{\mathrm{peak}}) = \frac{\beta_z}{\gamma_z}\left(\frac{\gamma_y}{\gamma_z}\right)^{\gamma_y / (\gamma_z - \gamma_y)}.
\end{aligned}$$

Notice that when $\gamma_z > \gamma_y$, the formula remains strictly positive and symmetric in $(\gamma_y, \gamma_z)$—and in the degenerate limit $\gamma_z \to \gamma_y = \gamma$, L'Hôpital's rule gives $Z(t) = \beta_z t e^{-\gamma t}$, peaking at $t_{\mathrm{peak}} = 1 / \gamma$ with height $\beta_z / (e \gamma)$!

### 3. Exact adaptation and Weber-law Fold-Change Detection (FCD)

Now examine the full nonlinear I1-FFL with linear activation by $X$ and strong Hill repression ($n = 1$, $Y \gg K_{yz}$) by $Y$:

$$\begin{aligned}
\frac{dY}{dt} &= \beta_y X - \gamma_y Y, \\
\frac{dZ}{dt} &= \beta_z \frac{X}{Y} - \gamma_z Z.
\end{aligned}$$

At any constant nonzero input $X = X_0 > 0$, solving $\frac{dY}{dt} = 0$ and $\frac{dZ}{dt} = 0$ yields:

$$\begin{aligned}
Y^*(X_0) &= \frac{\beta_y}{\gamma_y}\,X_0, \\
Z^*(X_0) &= \frac{\beta_z}{\gamma_z}\frac{X_0}{Y^*(X_0)} = \frac{\beta_z \gamma_y}{\beta_y \gamma_z}.
\end{aligned}$$

First, observe **exact adaptation**: $Z^*$ is completely independent of the absolute input level $X_0$! Whether the cell sits at $X_0 = 1\ \mathrm{nM}$ or $X_0 = 100\ \mathrm{nM}$, steady-state output adapts back to the exact same set-point $Z^*$.

Second, test **Fold-Change Detection (FCD)**: suppose the system sits adapted at input $X_0 > 0$ ($Y(0) = Y^*(X_0)$, $Z(0) = Z^*$) and at $t = 0$ the input steps by fold-change $F > 0$ to $X_1 = F \cdot X_0$. Define the normalized intermediate variable $\tilde{Y}(t) = Y(t) / Y^*(X_0)$ (so $\tilde{Y}(0) = 1$). Dividing both ODEs by $Y^*(X_0)$ transforms the dynamics into:

$$\begin{aligned}
\frac{d\tilde{Y}}{dt} &= \gamma_y\big(F - \tilde{Y}\big) \implies \tilde{Y}(t) = F - (F - 1)\exp(-\gamma_y t), \\
\frac{dZ}{dt} &= \gamma_z Z^*\,\frac{F}{\tilde{Y}(t)} - \gamma_z Z = \gamma_z Z^*\,\frac{F}{F - (F - 1)\exp(-\gamma_y t)} - \gamma_z Z, \qquad Z(0) = Z^*.
\end{aligned}$$

Every occurrence of the absolute background level $X_0$ has **cancelled identically**! Stepping input from $2$ to $10\ \mathrm{nM}$ ($F = 5$) produces the exact same transient trajectory $Z(t)$—identical height, duration, and area—as stepping from $20$ to $100\ \mathrm{nM}$ ($F = 5$)! In the fast-output quasi-steady limit ($\gamma_z \gg \gamma_y$), $Z(t) \approx Z^* \frac{F}{F - (F - 1)e^{-\gamma_y t}}$, jumping immediately to exact peak $Z_{\max} = F \cdot Z^*$ before relaxing back to $Z^*$.

## Fully worked example

1. **C1-FFL AND persistence delay:**
   A synthetic C1-FFL AND gate has intermediate decay rate $\gamma_y = 0.040\ \mathrm{min}^{-1}$ and activation threshold ratio $K_{yz} / Y_{\mathrm{ss}} = 0.500$. Its ON-step persistence delay is:

$$T_{\mathrm{on}} = \frac{1}{0.040}\ln\!\left(\frac{1}{1 - 0.500}\right) = 25.0 \times \ln 2 = 17.33\ \mathrm{min}.$$

   An input pulse lasting $10\ \mathrm{min}$ drives $Y(10) / Y_{\mathrm{ss}} = 1 - e^{-0.40} = 0.3297 < 0.500$ and is cleanly rejected, whereas raising $K_{yz} / Y_{\mathrm{ss}}$ to $0.750$ doubles the filter window to $T_{\mathrm{on}} = 25.0 \ln 4 = 34.66\ \mathrm{min}$.

2. **I1-FFL pulse peak timing and height (Model A):**
   With $\beta_z = 12.0\ \mathrm{nM/min}$, repressor turn-on rate $\gamma_y = 0.050\ \mathrm{min}^{-1}$, and output removal rate $\gamma_z = 0.150\ \mathrm{min}^{-1}$:

$$\begin{aligned}
t_{\mathrm{peak}} &= \frac{\ln(0.150 / 0.050)}{0.150 - 0.050} = \frac{\ln 3}{0.100} = 10.99\ \mathrm{min}, \\
Z_{\mathrm{peak}} &= \frac{12.0}{0.150}\exp(-0.050 \times 10.986) = 80.0 \times 3^{-1/2} = 46.19\ \mathrm{nM}.
\end{aligned}$$

   Check directly using the full trajectory at $t = 10.986\ \mathrm{min}$: $\frac{12.0}{0.100}(e^{-0.5493} - e^{-1.6479}) = 120.0(0.5774 - 0.1925) = 46.19\ \mathrm{nM}$—exact match!

3. **I1-FFL Fold-Change Detection verification:**
   Consider the exact-adaptation I1-FFL with $\beta_y = 2.0\ \mathrm{min}^{-1}$, $\gamma_y = 0.050\ \mathrm{min}^{-1}$, $\beta_z = 200.0\ \mathrm{nM/min}$, and $\gamma_z = 0.250\ \mathrm{min}^{-1}$. Its adapted baseline steady state is:

$$Z^* = \frac{200.0 \times 0.050}{2.0 \times 0.250} = 20.0\ \mathrm{nM}.$$

   Whether input jumps from $X_0 = 5\ \mathrm{nM} \to 20\ \mathrm{nM}$ or from $X_0 = 25\ \mathrm{nM} \to 100\ \mathrm{nM}$ ($F = 4.0$ in both cases), at $t = 13.86\ \mathrm{min}$ ($e^{-\gamma_y t} = 0.50$) the normalized intermediate is $\tilde{Y} = 4 - 3(0.50) = 2.50$, driving identical quasi-steady output $Z \approx 20.0 \times (4.0 / 2.50) = 32.0\ \mathrm{nM}$ in both regimes!

## Regimes, model breakdown and biosafety/non-clinical scope

Exact adaptation and Fold-Change Detection in an I1-FFL are asymptotic properties that hold strictly across the finite dynamic window where:
1. $X$ remains below promoter saturation ($X \ll K_{xy}, K_{xz}$, so direct activation scales linearly with $X$), AND
2. Intermediate repressor $Y$ stays well above its repression threshold ($Y \gg K_{yz}$, so $K_{yz} / (K_{yz} + Y) \approx K_{yz} / Y$), AND
3. Basal transcriptional leakage $y_{\min}$ of promoter $Z$ is negligible relative to $Z^*$.

Outside this **FCD operating regime**—for example, if $X_0$ is too low ($Y \lesssim K_{yz}$) or too high ($X$ saturates promoter $Y$ or $Z$)—exact adaptation degrades into partial adaptation and pulse amplitude begins to depend on absolute baseline $X_0$. Furthermore, shared ribosomal burden (Module 7) can introduce hidden global repression across $Y$ and $Z$, mimicking an unintended incoherent arm even in circuits designed as simple cascades.

All feed-forward kinetic parameters, pulse curves, and FCD equations in this module are strictly benign `synthetic-original` teaching models. This content is unreviewed, formative-only, non-clinical, and non-GMP, with zero wet-lab protocols or biosafety authorization.
