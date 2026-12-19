# Degradation and release from hydrogels: half-lives, diffusion times and matching a repair timeline

A scaffold meant to help tissue regenerate should support cells while new tissue forms and then get out of the way, and if it carries a signal it should release it over a useful period. Both behaviors are set by rates: how fast the material loses mass and how fast a cargo diffuses out. This lesson estimates both from simple models, compares their time scales, and frames design as matching them to the biological process the scaffold serves.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate degradation half-life and remaining mass for a first-order degradation model.
2. Estimate a diffusion release time from gel dimension and diffusion coefficient and predict how size and cargo change it.
3. Compare degradation and release time scales with a tissue repair timeline and distinguish bulk from surface erosion.

## First-order degradation

Many hydrolytically degrading hydrogels lose mass approximately in proportion to how much remains, $dM/dt = -kM$. Separating variables and integrating from $M(0) = M_0$ yields the first-order decay law and its concentration-independent half-life:

$$M(t) = M_0 e^{-k t}, \qquad t_{1/2} = \frac{\ln 2}{k}$$

With a synthetic rate constant $k = 0.05\text{ day}^{-1}$, $t_{1/2} = 13.9\text{ days}$ and after $30\text{ days}$ $22.3\%$ of the mass remains. Reaching $10\%$ remaining takes $\ln 10 / k = 46\text{ days}$.

Mass loss and mechanical loss are not the same curve. A crosslinked network can lose much of its stiffness through scission of a small fraction of crosslinks before much mass has dissolved, and in some polyesters acidic degradation products accelerate degradation from the inside, so a single exponential describes some systems poorly. The rate constant also depends on the environment: pH, enzymes, temperature and the local cell population can all change it, so a rate measured in buffer on a bench is a starting estimate for an implant, not a prediction.

## Bulk versus surface erosion and the erosion Damköhler number

To predict whether hydrolysis proceeds uniformly throughout a construct or retreats from its outer face, compare the **Fickian diffusion timescale** $\tau_D$ required for water (or soluble oligomers) to traverse half-thickness $L$ with the **hydrolytic reaction timescale** $\tau_R = 1/k$. Nondimensionalizing the 1D Fickian diffusion PDE $\partial C / \partial t = D\,\partial^2 C / \partial x^2$ with $\hat{x} = x/L$ and $\hat{t} = t/\tau_D$ sets the characteristic diffusion time:

$$\tau_D = \frac{L^2}{D}$$

(The leading Fourier eigenmode of a symmetric two-sided slab decays with time constant $\tau_1 = 4L^2 / (\pi^2 D) \approx 0.405\,\tau_D$, confirming that $\tau_D = L^2/D$ captures the exact diffusive scaling envelope.) Taking the ratio of diffusion time to reaction time defines the dimensionless **erosion Damköhler number** $\text{Da}_e$ (also written as the erosion number $\varepsilon$):

$$\text{Da}_e = \frac{\tau_D}{\tau_R} = \frac{k L^2}{D} = \left(\frac{L}{L_{\text{crit}}}\right)^2, \qquad L_{\text{crit}} = \sqrt{\frac{D}{k}}$$

- **Bulk erosion ($\text{Da}_e \ll 1$, or $L \ll L_{\text{crit}}$):** water penetrates far faster than ester or crosslink bonds cleave. Degradation occurs throughout the volume; the device keeps its exterior dimensions while molar mass and modulus fall, followed by late fragmentation. Hydrophilic hydrogels and thin aliphatic polyesters typically sit in this regime.
- **Surface erosion ($\text{Da}_e \gg 1$, or $L \gg L_{\text{crit}}$):** bonds cleave faster than water diffuses inward. Hydrolysis stays confined to a thin outer reaction front of thickness $\sim L_{\text{crit}}$, so the device shrinks steadily from outside in and mass loss stays closer to zero-order. Hydrophobic polyanhydrides and thick, low-diffusivity matrices approach this regime.

## Diffusion-controlled release

A cargo that does not bind the gel leaves by Fickian diffusion over the same characteristic timescale:

$$\tau_D \approx \frac{L^2}{D}$$

For a slab of half-thickness $L = 1\text{ mm}$ and a protein with $D = 10^{-10}\text{ m}^2/\text{s}$ inside the gel, $\tau_D \approx (10^{-3})^2 / 10^{-10} = 10^4\text{ s} \approx 2.8\text{ h}$. Two consequences follow from the quadratic length dependence:

- halving the dimension to $0.5\text{ mm}$ cuts the time fourfold, to $0.7\text{ h}$;
- a smaller molecule with $D = 5 \times 10^{-10}\text{ m}^2/\text{s}$ leaves in $0.56\text{ h}$ from the $1\text{ mm}$ slab.

Diffusion within the gel is slower than in water because the polymer network obstructs it, especially when the network's **mesh size** approaches the size of the cargo. Tightening the network (more crosslinks, more polymer) slows release, but it also stiffens the gel and can slow cell infiltration.

## Matching time scales

Define the release-to-degradation timescale ratio $\Pi = \tau_D / t_{1/2} = k L^2 / (D \ln 2) = \text{Da}_e / \ln 2$ to identify which process controls cargo delivery:

- If $\tau_D \ll t_{1/2}$ ($\Pi \ll 1$), release is diffusion-controlled and finishes long before the gel degrades. A protein released within hours cannot support a process that takes weeks.
- To slow release to the degradation timescale ($\Pi \gtrsim 1$), the cargo can be covalently tethered to the network or bound by affinity ligands, so that it is freed only as crosslinks cleave.
- The scaffold's own life should match the time new tissue needs to take load; too fast leaves a gap in support, too slow can impede remodeling or prolong a foreign-body response.

### Quantitative degradation and transport timescale trade-off table

All values below are synthetic teaching constructs illustrating how $L$, $D$, and $k$ shift $\tau_D$, $t_{1/2}$, and $\text{Da}_e$:

| Synthetic construct regime | Half-thickness $L$ (mm) | Diffusivity $D$ ($\text{m}^2/\text{s}$) | Rate constant $k$ ($\text{s}^{-1}$) | Diffusion time $\tau_D$ (h) | Half-life $t_{1/2}$ (days) | $\text{Da}_e = kL^2/D$ | Controlling mechanism |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Small molecule in hydrogel | $1.0$ | $5.0 \times 10^{-10}$ | $5.79 \times 10^{-7}$ | $0.56$ | $13.9$ | $1.16 \times 10^{-3}$ | Fast diffusion release; bulk gel erosion |
| Untethered protein in hydrogel | $1.0$ | $1.0 \times 10^{-10}$ | $5.79 \times 10^{-7}$ | $2.78$ | $13.9$ | $5.79 \times 10^{-3}$ | Diffusion release hours vs. weeks degradation |
| Thin polyester slab (water ingress) | $1.0$ | $1.6 \times 10^{-11}$ | $1.0 \times 10^{-6}$ | $17.4$ | $8.02$ | $0.0625$ | Bulk erosion ($\text{Da}_e \ll 1$) |
| Transitional degrading plate | $2.4$ | $1.6 \times 10^{-11}$ | $3.5 \times 10^{-6}$ | $100$ | $2.29$ | $1.26$ | Mixed bulk/surface transition ($\text{Da}_e \sim 1$) |
| Thick hydrophobic polyanhydride | $5.0$ | $1.0 \times 10^{-11}$ | $5.0 \times 10^{-6}$ | $694$ | $1.60$ | $12.5$ | Surface erosion ($\text{Da}_e \gg 1$) |

Regenerating tissues proceed through phases (inflammation, proliferation, remodeling) over days to months, so a single release profile is rarely ideal, and the right target depends on the tissue and the model. Numbers from a bench model are hypotheses for that matching, not evidence that it has been achieved in an animal or a person.

## Common mistakes

- Assuming that mass loss and loss of stiffness follow the same curve.
- Taking a degradation rate measured in buffer as a prediction for an implant.
- Using the whole thickness for L in τ ≈ L²/D when the cargo only has to travel half of it.
- Using the diffusion coefficient in water for cargo inside a gel, whose network slows it, especially when the mesh size approaches the cargo size.
- Expecting release to follow degradation, when untethered cargo that diffuses quickly leaves long before the gel breaks down.
- Treating a bench release profile as evidence that the timing fits tissue repair in an animal or a person.

## Worked example

**Problem.** A synthetic design must keep at least half its mass for 21 days and release a protein (D = 10⁻¹⁰ m²/s) over at least one day. What constraints follow?

**Step 1: degradation.** t½ ≥ 21 days requires k ≤ ln 2 / 21 = 0.033 per day. The gel described above (k = 0.05) degrades too fast and would need slower-hydrolyzing crosslinks.

**Step 2: diffusion.** τ = L²/D ≥ 1 day needs L ≥ √(D × τ) = √(10⁻¹⁰ × 86400) = 2.94 mm of half-thickness.

**Step 3: judge.** A gel nearly 6 mm thick may itself starve embedded cells of oxygen, which is the subject of the transport course. Thickening the gel to slow release therefore conflicts with keeping cells alive, and binding the protein to the network is the more coherent option. The arithmetic does not decide the design; it shows which constraints collide.

## Limits of this lesson

All rate constants and diffusion coefficients are synthetic and illustrative. τ = L²/D gives an order of magnitude; exact release profiles depend on geometry, partitioning, swelling and binding.
