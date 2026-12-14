# Reactor Criticality II: Reflected Cores, Reflector Savings, and Two-Group Neutron Balance

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Reflector Physics and Albedo

Surrounding a multiplying core with a low-absorption, high-scattering non-multiplying **reflector** (such as heavy water, graphite, or beryllium) reduces neutron boundary leakage and lowers the critical fuel mass required for $k_{\text{eff}} = 1$. Instead of escaping immediately across a vacuum boundary, a fraction of neutrons entering the reflector undergoes elastic collisions and scatters back into the core.

The reflective efficiency of a boundary medium is quantified by its **albedo** $\alpha_R$, defined as the ratio of returning partial neutron current $J_-$ to outgoing partial current $J_+$ at the core–reflector interface:

$$\alpha_R = \frac{J_-}{J_+}.$$

For a planar semi-infinite non-multiplying reflector of diffusion coefficient $D_r$ and diffusion length $L_r$, Fick's-law partial currents ($J_\pm = \frac{\phi}{4} \mp \frac{D_r}{2}\frac{d\phi}{dx}$) acting on the decaying reflector solution $\phi_r(x) = C e^{-x/L_r}$ give:

$$\alpha_R = \frac{1 - 2 D_r / L_r}{1 + 2 D_r / L_r}.$$

Good moderators with large $L_r \gg 2 D_r$ (e.g., $\text{D}_2\text{O}$ or graphite) achieve albedos exceeding $0.90$, whereas strong absorbers or very thin reflectors ($\alpha_R \to 0$) behave almost like vacuum boundaries.

## 2. One-Group Reflected Slab and Reflector Savings $\delta$

Consider a symmetric multiplying core slab ($|x| \le a$, diffusion coefficient $D_c$, material buckling $B_m^2 > 0$) bounded by symmetric reflector slabs of thickness $b$ (diffusion coefficient $D_r$, diffusion length $L_r$, extrapolated outer thickness $\tilde{b} = b + d$). Inside the core, $\phi_c(x) = A\cos(B_m x)$; inside the reflector ($x \ge a$), $\phi_r(x) = C\sinh\!\left(\frac{a + \tilde{b} - x}{L_r}\right)$.

Enforcing continuity of scalar flux ($\phi_c(a) = \phi_r(a)$) and net current ($-D_c \phi_c'(a) = -D_r \phi_r'(a)$) eliminates $A$ and $C$, yielding the **reflected slab criticality condition**:

$$D_c B_m \tan(B_m a) = \frac{D_r}{L_r} \coth\!\left(\frac{\tilde{b}}{L_r}\right).$$

For a thick reflector ($\tilde{b} \gg L_r$), $\coth(\tilde{b}/L_r) \to 1$, simplifying to $D_c B_m \tan(B_m a) = D_r / L_r$. Comparing the reflected critical half-thickness $a_{\text{refl}}$ against the bare critical half-thickness $\tilde{a}_{\text{bare}} = \frac{\pi}{2 B_m}$ defines the **reflector savings** $\delta$:

$$\delta = \tilde{a}_{\text{bare}} - a_{\text{refl}} = \frac{1}{B_m} \arctan\!\left(\frac{D_r}{D_c B_m L_r \tanh(\tilde{b}/L_r)}\right) \quad \text{(exact 1D slab)},$$

and in the thin-savings limit ($B_m \delta \ll 1$ with $D_c \approx D_r$), $\delta \approx \frac{D_c}{D_r} L_r \tanh(\tilde{b}/L_r) \to \frac{D_c}{D_r} L_r$ for an infinite reflector. Thus, reflector savings saturates once reflector thickness exceeds roughly $2\text{–}3$ diffusion lengths $L_r$: adding reflector beyond $3 L_r$ yields negligible further reactivity gain.

## 3. Two-Group Neutron Balance (Fast and Thermal Groups)

One-speed diffusion collapses fast fission birth and thermal absorption into a single energy group, missing an essential feature of reflected thermal reactors: fast neutrons leaking into a good moderator thermalize *inside the reflector* and diffuse back into the core as thermal neutrons, producing a characteristic **thermal flux peak** near the core–reflector interface.

To resolve spectral coupling while retaining analytical clarity, divide neutrons into two energy groups: a **fast group** (group $1$, subscript $1$, encompassing fission birth and slowing down) and a **thermal group** (group $2$, subscript $2$, encompassing thermal diffusion and fission/absorption). Assuming all fission neutrons are born in group $1$ and downscattering flows strictly from group $1$ to group $2$ with removal cross section $\Sigma_{R1} = \Sigma_{a1} + \Sigma_{1\to 2}$, steady-state two-group conservation in a homogeneous core reads:

$$-D_1 \nabla^2 \phi_1 + \Sigma_{R1} \phi_1 = \frac{1}{k_{\text{eff}}}\left(\nu\Sigma_{f1}\phi_1 + \nu\Sigma_{f2}\phi_2\right),$$
$$-D_2 \nabla^2 \phi_2 + \Sigma_{a2} \phi_2 = \Sigma_{1\to 2} \phi_1.$$

For a bare uniform core where both fluxes share the fundamental Helmholtz mode $\nabla^2 \phi_g = -B_g^2 \phi_g$, solving the $2 \times 2$ linear algebraic system yields the **two-group criticality equation**:

$$k_{\text{eff}} = \frac{\nu\Sigma_{f1}/\Sigma_{R1}}{1 + L_1^2 B_g^2} + \frac{(\Sigma_{1\to 2}/\Sigma_{R1})(\nu\Sigma_{f2}/\Sigma_{a2})}{\left(1 + L_1^2 B_g^2\right)\left(1 + L_2^2 B_g^2\right)},$$

where $L_1^2 = D_1 / \Sigma_{R1}$ is the fast slowing-down area (analogous to Fermi age $\tau_{\text{th}}$) and $L_2^2 = D_2 / \Sigma_{a2}$ is the thermal diffusion area. Notice the physical interpretation:
- The first term accounts for direct fast fissions before slowing down, scaled by fast non-leakage probability $P_{\text{FNL}} = (1 + L_1^2 B_g^2)^{-1}$.
- The second term multiplies the resonance-escape proxy $p \approx \Sigma_{1\to 2}/\Sigma_{R1}$, thermal reproduction $\eta f = \nu\Sigma_{f2}/\Sigma_{a2}$, fast non-leakage $P_{\text{FNL}}$, and thermal non-leakage $P_{\text{TNL}} = (1 + L_2^2 B_g^2)^{-1}$.
- When $\Sigma_{f1} = 0$, the fast-to-thermal flux ratio in the bare critical core is fixed by group-2 balance: $\phi_1 / \phi_2 = (\Sigma_{a2} + D_2 B_g^2) / \Sigma_{1\to 2}$.

## 4. Worked Example: Reflected Slab Savings and Two-Group $k_{\text{eff}}$

First, consider a synthetic one-group core slab ($D_c = 1.20\text{ cm}$, $B_m = 0.0400\text{ cm}^{-1}$) surrounded by a semi-infinite reflector ($D_r = 0.900\text{ cm}$, $L_r = 45.0\text{ cm}$):

1. **Reflector albedo:**
   $$\alpha_R = \frac{1 - 2(0.900)/45.0}{1 + 2(0.900)/45.0} = \frac{1 - 0.0400}{1 + 0.0400} = 0.9231.$$
2. **Bare critical extrapolated half-thickness:** $\tilde{a}_{\text{bare}} = \frac{\pi}{2(0.0400)} = 39.27\text{ cm}$.
3. **Reflected critical core half-thickness:**
   $$\tan(B_m a_{\text{refl}}) = \frac{D_r}{D_c B_m L_r} = \frac{0.900}{1.20 \times 0.0400 \times 45.0} = \frac{0.900}{2.160} = 0.4167.$$
   Hence $B_m a_{\text{refl}} = \arctan(0.4167) = 0.3948\text{ rad}$, giving $a_{\text{refl}} = 0.3948 / 0.0400 = 9.870\text{ cm}$ and reflector savings $\delta = 39.27 - 9.87 = 29.40\text{ cm}$.

Second, evaluate a synthetic bare two-group lattice with $B_g^2 = 2.50 \times 10^{-3}\text{ cm}^{-2}$, $D_1 = 1.40\text{ cm}$, $\Sigma_{R1} = 0.0300\text{ cm}^{-1}$, $\Sigma_{1\to 2} = 0.0250\text{ cm}^{-1}$, $\nu\Sigma_{f1} = 0.00600\text{ cm}^{-1}$, $D_2 = 0.360\text{ cm}$, $\Sigma_{a2} = 0.0900\text{ cm}^{-1}$, and $\nu\Sigma_{f2} = 0.1350\text{ cm}^{-1}$:
- Group diffusion areas: $L_1^2 = 1.40 / 0.0300 = 46.67\text{ cm}^2$, $L_2^2 = 0.360 / 0.0900 = 4.00\text{ cm}^2$.
- Non-leakage probabilities: $P_{\text{FNL}} = 1 / (1 + 46.67 \times 2.50 \times 10^{-3}) = 0.8955$, $P_{\text{TNL}} = 1 / (1 + 4.00 \times 2.50 \times 10^{-3}) = 0.9901$.
- Fast contribution: $(0.00600 / 0.0300) \times 0.8955 = 0.1791$.
- Thermal contribution: $(0.0250 / 0.0300) \times (0.1350 / 0.0900) \times 0.8955 \times 0.9901 = 0.8333 \times 1.500 \times 0.8866 = 1.1083$.
- Total $k_{\text{eff}} = 0.1791 + 1.1083 = 1.2874$.

## 5. Model Assumptions and Scope Boundaries

Two-group diffusion assumes no upscattering from thermal to fast energies, spatially uniform cross sections within each region, and diffusion validity across interfaces (ignoring local $P_N$ boundary layers). Real reflector designs require multi-group transport to capture gamma heating and local power peaking at the core periphery. All parameters above are synthetic models; core loading and licensing calculations are outside scope.
