# Cortical tension and micropipette aspiration: a surface-tension model of a whole cell

When a cell is slowly sucked into a glass pipette, its resistance over the first part of the aspiration is dominated by a thin layer under the membrane, the actin cortex, which behaves as a surface under tension. The force balance is that of a liquid drop: the suction pressure must overcome the pressure that surface tension builds up across a curved interface. The method turns a pressure and two radii into a tension, and it is a good example of a mechanical model with a very small number of parameters whose assumptions can be listed. This lesson derives the pressure balance, computes the cortical tension from a measured threshold, shows how the pressure depends on the pipette and cell sizes, and states what the model leaves out. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute a cortical tension from the threshold aspiration pressure and the pipette and cell radii.
2. Predict how the threshold pressure changes with the tension, the pipette radius and the cell radius.
3. Evaluate the assumptions of the liquid-drop model and what it cannot distinguish.

## The pressure balance

Consider a curved fluid interface carrying uniform surface tension $T$ (force per unit length, $\mathrm{N/m}$) with principal radii of curvature $R_1$ and $R_2$. By virtual work ($\delta W = \Delta P\,\delta V - T\,\delta A = 0$), mechanical equilibrium across the interface obeys the **Young–Laplace law**:

$$
\Delta P_{\mathrm{int}} = T\left(\frac{1}{R_1} + \frac{1}{R_2}\right) = 2 H T, \qquad H = \frac{1}{2}\left(\frac{1}{R_1} + \frac{1}{R_2}\right).
$$

For a sphere of radius $R$ ($R_1 = R_2 = R$), balancing the pressure force $\pi R^2 \Delta P$ across an equatorial plane against the rim tension force $2\pi R T$ directly yields $\Delta P = 2T / R$.

Now apply this balance to a suspended spherical cell of radius $R_c$ aspirated into a cylindrical micropipette of inner radius $R_p < R_c$ under uniform cortical tension $T$. Let $P_{\mathrm{out}}$ be the bath pressure, $P_{\mathrm{in}}$ the intracellular hydrostatic pressure, and $P_p = P_{\mathrm{out}} - \Delta P$ the suction pressure inside the pipette. At the critical threshold where the aspirated tongue forms a hemispherical cap of radius $R_p$ inside the pipette, two Young–Laplace jumps hold simultaneously:

$$
P_{\mathrm{in}} - P_{\mathrm{out}} = \frac{2T}{R_c}, \qquad P_{\mathrm{in}} - P_p = \frac{2T}{R_p}.
$$

Subtracting the first relation from the second eliminates the unknown intracellular pressure $P_{\mathrm{in}}$ and gives the critical aspiration pressure $\Delta P$ and its inverse for cortical tension $T$:

$$
\Delta P = P_{\mathrm{out}} - P_p = 2T\left(\frac{1}{R_p} - \frac{1}{R_c}\right), \qquad T = \frac{\Delta P}{2\left(\dfrac{1}{R_p} - \dfrac{1}{R_c}\right)}.
$$

When applied suction exceeds this threshold ($\Delta P > \Delta P_c$), the hemispherical cap becomes unstable and the cell flows continuously into the pipette; below threshold, the projection stays shorter than $R_p$.

**Synthetic measurement:** with $R_p = 4\;\mu\mathrm{m}$, $R_c = 8\;\mu\mathrm{m}$, and threshold suction $\Delta P = 100\;\mathrm{Pa}$:

$$
T = \frac{100\;\mathrm{Pa}}{2\left(\dfrac{1}{4 \times 10^{-6}\;\mathrm{m}} - \dfrac{1}{8 \times 10^{-6}\;\mathrm{m}}\right)} = \frac{100}{2(1.25 \times 10^5)}\;\mathrm{N/m} = 4.0 \times 10^{-4}\;\mathrm{N/m} = 0.40\;\mathrm{mN/m},
$$

a typical order of magnitude for cell cortical tension. Around the pipette mouth circumference $2\pi R_p$, this cortical tension supports an axial rim force of

$$
F_{\mathrm{rim}} = 2\pi R_p T = 2\pi (4 \times 10^{-6}\;\mathrm{m})(4.0 \times 10^{-4}\;\mathrm{N/m}) = 10.1\;\mathrm{nN}.
$$

## How the threshold depends on the sizes

Factoring $1/R_p$ from the pressure balance highlights its geometric sensitivity:

$$
\Delta P = \frac{2T}{R_p}\left(1 - \frac{R_p}{R_c}\right).
$$

- **Tension scaling:** $\Delta P \propto T$, so a cell with twice the tension ($0.80\;\mathrm{mN/m}$) requires $\Delta P = 200\;\mathrm{Pa}$ instead of $100\;\mathrm{Pa}$.
- **Pipette radius:** widening the pipette from $R_p = 4\;\mu\mathrm{m}$ to $R_p = 6\;\mu\mathrm{m}$ for the same $R_c = 8\;\mu\mathrm{m}$ cell drops the threshold sharply to $\Delta P = 2(4.0 \times 10^{-4})(1/6 - 1/8) \times 10^6 = 33.3\;\mathrm{Pa}$.
- **Cell radius:** keeping $R_p = 4\;\mu\mathrm{m}$ and shrinking the cell to $R_c = 6\;\mu\mathrm{m}$ reduces the curvature difference and lowers the threshold to $\Delta P = 2(4.0 \times 10^{-4})(1/4 - 1/6) \times 10^6 = 66.7\;\mathrm{Pa}$.

The method is best conditioned when $R_p / R_c \in [0.3, 0.7]$: as $R_p \to R_c$, the factor $1 - R_p/R_c \to 0$, so small radius-measurement errors cause huge relative errors in inferred $T$.

## What the model assumes

The liquid-drop model treats the cell as a viscous interior enclosed by a surface of constant isotropic tension $T$. That captures suspended cells with a dominant actomyosin cortex under slow aspiration, but omits bulk elasticity of the cytoskeleton and nucleus (dominant in adherent cells), cytoplasmic viscosity governing flow rate once $\Delta P > \Delta P_c$ (where projection speed scales roughly as $\dot{L}_p \propto (\Delta P - \Delta P_c) R_p / \eta_{\mathrm{eff}}$), friction along the glass wall, and spatial heterogeneity of the cortex.

Surface tension $T$ ($\mathrm{N/m}$) and bulk stress $\sigma$ ($\mathrm{N/m}^2 = \mathrm{Pa}$) have different dimensions and are not interchangeable. Dividing cortical tension by a nominal cortical thickness $h = 0.2\;\mu\mathrm{m}$ gives only an order-of-magnitude in-plane **stress scale**:

$$
\sigma_{\mathrm{scale}} = \frac{T}{h} = \frac{4.0 \times 10^{-4}\;\mathrm{N/m}}{0.2 \times 10^{-6}\;\mathrm{m}} = 2000\;\mathrm{Pa},
$$

which is an active prestress scale rather than a measured elastic modulus. In practice, apparent tension also depends on aspiration rate, cell-cycle state, and pipette surface passivation.

## Common mistakes

- Using diameter $2R_p$ or $2R_c$ instead of radius $R_p, R_c$ in the Young–Laplace balance.
- Forgetting that suction pressure is entered as a positive magnitude $\Delta P = P_{\mathrm{out}} - P_p > 0$.
- Confusing cortical surface tension $T$ ($\mathrm{N/m}$) with Young's modulus $E$ ($\mathrm{Pa}$).
- Applying the liquid-drop model to strongly adherent cells or to nuclei dominating the aspiration response.
- Comparing cortical tensions measured at different aspiration speeds without reporting the loading rate.
- Treating a rapid step overshoot as the quasi-static threshold pressure instead of detecting the slow onset of flow.

## Worked example

**Problem.** A synthetic cell of radius $R_c = 6\;\mu\mathrm{m}$ aspirated by a pipette of radius $R_p = 3\;\mu\mathrm{m}$ has a threshold pressure of $\Delta P = 60\;\mathrm{Pa}$. Find the cortical tension $T$ and the threshold pressure required for a cell of the same size with tension $T' = 0.15\;\mathrm{mN/m}$.

**Step 1: cortical tension.**

$$
T = \frac{60\;\mathrm{Pa}}{2\left(\dfrac{1}{3 \times 10^{-6}\;\mathrm{m}} - \dfrac{1}{6 \times 10^{-6}\;\mathrm{m}}\right)} = \frac{60}{2(1.667 \times 10^5)}\;\mathrm{N/m} = 1.8 \times 10^{-4}\;\mathrm{N/m} = 0.18\;\mathrm{mN/m}.
$$

**Step 2: new threshold pressure.**

$$
\Delta P' = 2(1.5 \times 10^{-4}\;\mathrm{N/m})\left(\frac{1}{3 \times 10^{-6}\;\mathrm{m}} - \frac{1}{6 \times 10^{-6}\;\mathrm{m}}\right) = 50\;\mathrm{Pa}.
$$

**Step 3: reading the result.** The tension of the first cell is $0.18\;\mathrm{mN/m}$, and a cell with $0.15\;\mathrm{mN/m}$ needs $\Delta P' = 50\;\mathrm{Pa}$, which is $0.15 / 0.18 \approx 0.83$ times the measured threshold.

## Limits of this lesson

All numbers are synthetic. The liquid-drop model is an idealization for cells in suspension with a dominant cortex; it does not describe adherent cells, the nucleus, or the viscous flow into the pipette, and the numbers are not measurements of any real cell.
