# Tissue repair: the phases of wound healing, scar versus regeneration and the kinetics of closure

When tissue is injured, the body does not simply refill the gap. It stops bleeding, clears debris and microbes, covers the surface, rebuilds support, and reorganizes what it has made, in overlapping phases whose timing and cell types are well described. Adult mammals often finish with a scar that restores the barrier but not the original architecture, whereas some animals and some tissues regenerate. For engineers working on tissue repair, healing is both a physiological process to understand and a measurable kinetic process: closure of a cell layer can be timed, and the results depend on a few quantities that can be estimated. This lesson summarizes the phases, contrasts repair with regeneration, and quantifies closure kinetics with synthetic numbers.

## Learning objectives

By the end of this lesson, you should be able to:

1. Order the phases of skin wound healing, name their main cell types and compare their time scales.
2. Compute closure time, percent closed and migration speed from a front-migration model, and a half-time from an exponential model.
3. Evaluate what a closure assay in culture can and cannot show about healing in a tissue.

## Phases of healing

In skin, the textbook sequence comprises four overlapping phases.

- **Hemostasis (minutes).** Platelets and a fibrin clot stop bleeding and form a temporary matrix that releases signaling factors.
- **Inflammation (hours to days).** Neutrophils and then macrophages clear microbes and debris. Macrophages transition from pro-inflammatory clearing toward supporting repair; unresolved inflammation delays every subsequent stage.
- **Proliferation (days to weeks).** Keratinocytes at the wound edge migrate and divide to cover the surface (re-epithelialization). Fibroblasts deposit new extracellular matrix, and endothelial cells form new microvessels, generating vascular granulation tissue. Some fibroblasts differentiate into contractile myofibroblasts that draw wound edges together.
- **Remodeling (weeks to months or longer).** Collagen is reorganized and cross-linked, excess vessels regress, and the scar matures, gaining tensile strength while remaining structurally and functionally distinct from uninjured skin.

Because these phases overlap, a delay in one propagates into the next, and many studies of "slow healing" examine an unresolved inflammatory or proliferative stage.

## What limits healing

Cells at the repair front require oxygen and nutrients supplied by perfusion, linking repair directly to oxygen-transport limits: an underperfused wound behaves like a thick, poorly supplied tissue construct. Infection, persistent mechanical stress, poor nutrition, and chronic systemic conditions are associated with slower or incomplete healing, and healing is on average slower in older adults. This lesson makes no statement about any person's wound.

## Repair versus regeneration

**Regeneration** restores original tissue architecture and function. **Repair** restores barrier continuity, typically via a scar of disorganized collagen. Adult skin repairs by scarring, whereas certain systems regenerate—such as liver after partial resection and neonatal mouse myocardium during a brief developmental window (see the regeneration lesson in the geroscience course). Demonstrating true regeneration requires structural, functional, and lineage-tracing evidence with proper controls, not merely increased cell proliferation.

## Closure as a front moving at a speed

To quantify re-epithelialization, a simplified linear front-migration model considers a straight wound of initial width $W$ whose two opposing edges each advance inward at constant speed $v$. Because both fronts move toward each other, the gap width $w(t)$ narrows at total rate $2v$:

$$
\begin{aligned}
w(t) &= \max(0,\; W - 2vt), \qquad t_c = \frac{W}{2v}, \\
f_{\mathrm{closed}}(t) &= \frac{W - w(t)}{W} = \min\!\left(1,\; \frac{2vt}{W}\right), \qquad \frac{d(\%\,\text{open})}{dt} = -\frac{200v}{W}.
\end{aligned}
$$

**Synthetic front-migration calculation.** For $W = 500\;\mu\mathrm{m}$ and edge speed $v = 25\;\mu\mathrm{m/h}$—compared with a $40\%$ slowdown to $v' = 15\;\mu\mathrm{m/h}$:

$$
\begin{aligned}
t_c &= \frac{500\;\mu\mathrm{m}}{2(25\;\mu\mathrm{m/h})} = 10\;\mathrm{h}, \qquad f_{\mathrm{closed}}(6\;\mathrm{h}) = \frac{2(25)(6)}{500} = 0.60 \quad (60\%), \\
t_c' &= \frac{500\;\mu\mathrm{m}}{2(15\;\mu\mathrm{m/h})} = 16.7\;\mathrm{h}.
\end{aligned}
$$

For a straight scratch of fixed field height $H$, open area $A(t) = H\,w(t)$ is proportional to remaining width, so percent open area declines linearly with time at constant slope $-200v/W$ until $t = t_c$.

Conversely, when closure rate is proportional to remaining open area (as in some circular wounds or first-order contraction models), open area decays exponentially with rate constant $k$ and **half-time** $t_{1/2}$:

$$
\begin{aligned}
\frac{dA}{dt} &= -kA \implies A(t) = A_0\,e^{-kt}, \\
A(t_{1/2}) &= \frac{A_0}{2} \implies t_{1/2} = \frac{\ln 2}{k} = \frac{0.693}{0.1\;\mathrm{h}^{-1}} \approx 6.9\;\mathrm{h}.
\end{aligned}
$$

Discriminating linear front migration from first-order exponential decay requires multiple time points across the trajectory:

$$
\begin{aligned}
\text{Linear front model:}&\quad \frac{A(t)}{A_0} = 1 - \frac{2v}{W}\,t \quad \text{(straight line in }t\text{)}, \\
\text{Exponential model:}&\quad \ln\!\left(\frac{A(t)}{A_0}\right) = -kt \quad \text{(straight line on a semilog plot)}.
\end{aligned}
$$

Two time points can always be joined by a line and can never distinguish the two kinetic laws.

## From images to numbers

In a standard scratch assay, a confluent cell monolayer is scraped to create a cell-free gap, and open area is imaged across several time points as a percentage of initial area $A_0$. Rigorous practice includes:

- imaging the **same fields** at every time point, using a pre-specified segmentation rule for the gap boundary;
- including a **proliferation control**, because cell division also fills the gap: either a short assay window or a division-blocking group to separate migration from proliferation;
- using **independent replicates**—separate wells from independent experiments (different plates or days)—rather than treating multiple microscope fields from one well as independent samples;
- extracting the **closure rate** (percentage points of area per hour) from a multi-point fit rather than only start and end images;
- stating what the monolayer omits: flat geometry, no immune infiltrate, no vascular perfusion, and no native tissue tension.

## What culture closure shows

Faster or slower gap closure in a dish demonstrates an effect on combined migration and proliferation of that cell type under those specific culture conditions. It does not by itself predict healing in intact tissue, where inflammation, angiogenesis, matrix remodeling, and mechanical loading all act together. Monolayer closure assays are effective for mechanistic screening and weak as direct predictors of whole-tissue outcomes.

## Common mistakes

- Reporting total gap-narrowing speed $2v$ as the speed $v$ of a single migrating edge (off by a factor of $2$).
- Extrapolating linear closure fraction $2vt/W$ past complete closure ($t > t_c$).
- Computing a rate from only two time points instead of verifying kinetic linearity across several.
- Treating multiple imaged fields inside one well as independent biological replicates.
- Neglecting cell division when attributing faster gap closure solely to migration.
- Concluding from faster monolayer closure in culture that tissue healing in a person would be faster.

## Worked example

**Problem.** In a synthetic scratch of initial width $W = 300\;\mu\mathrm{m}$, $75\%$ of the gap has closed after $t = 12\;\mathrm{h}$. Assuming constant symmetric edge speed $v$, find the speed per edge and the total closure time $t_c$.

**Step 1–4: closed width, edge speed, closure time, and model check.**

$$
\begin{aligned}
\Delta W &= 0.75 \times 300\;\mu\mathrm{m} = 225\;\mu\mathrm{m} \implies \Delta x_{\mathrm{edge}} = \frac{\Delta W}{2} = 112.5\;\mu\mathrm{m}, \\
v &= \frac{\Delta x_{\mathrm{edge}}}{t} = \frac{112.5\;\mu\mathrm{m}}{12\;\mathrm{h}} = 9.38\;\mu\mathrm{m/h}\;\text{per edge}, \\
t_c &= \frac{W}{2v} = \frac{300\;\mu\mathrm{m}}{2(9.375\;\mu\mathrm{m/h})} = 16\;\mathrm{h}.
\end{aligned}
$$

This checks directly against the proportion closed: $12\;\mathrm{h} / 16\;\mathrm{h} = 0.75$ ($75\%$). Linear extrapolation holds only if edge speed remains constant without accelerating proliferation or contact-inhibition edge effects; additional intermediate time points are required to test that assumption.

## Limits of this lesson

All values are synthetic. The front-migration model assumes straight parallel edges advancing symmetrically at constant speed; real wound fronts speed up and slow down, and leader cells at the margin behave differently from follower cells behind them. The four healing phases are summarized at textbook level; real wounds vary by tissue, size, depth, age, and health. The lesson gives no clinical advice and makes no claim about any person.
