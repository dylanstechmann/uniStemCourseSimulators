# Membrane Permeability: PAMPA $P_e$, Caco-2 Efflux Ratio ($ER$), and Unbound Brain Partition ($K_{p,uu}$)

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Passive Permeability via PAMPA

**Parallel Artificial Membrane Permeability Assay (PAMPA)** isolates passive transcellular diffusion across an artificial lipid-infused filter separating donor compartment ($V_D$, initial concentration $C_{D,0}$) and acceptor compartment ($V_A$, measured concentration $C_A(t)$) of cross-sectional area $A$ over time $t$. Assuming $100\%$ mass recovery (negligible membrane retention) and equal equilibrium concentration $C_{\text{eq}} = \frac{V_D C_{D,0}}{V_D + V_A}$, integrating Fickian diffusion across the barrier yields the effective permeability $P_e$ ($\text{cm/s}$):

$$P_e = -\frac{V_D\,V_A}{(V_D + V_A)\,A\,t}\ln\!\left(1 - \frac{C_A(t)}{C_{\text{eq}}}\right).$$

When donor and acceptor volumes differ or mass retention $R = 1 - \frac{V_D C_D(t) + V_A C_A(t)}{V_D C_{D,0}}$ is nonzero, membrane-retained mass must be accounted for separately; blank acceptor channels ($C_A(t)$ unrecorded) must never be imputed as zero, which would falsely imply $P_e = 0$.

## 2. Polarized Cell Monolayers, Active Efflux Ratio ($ER$), and $K_{p,uu}$

Living epithelial or brain endothelial monolayers (such as Caco-2 or MDR1-MDCK) express apical ATP-binding cassette efflux transporters—chiefly **P-glycoprotein (P-gp / MDR1)** and **BCRP**—that pump substrates back toward the apical/luminal compartment. Measuring bidirectional apparent permeability gives the **Efflux Ratio ($ER$)**:

$$ER = \frac{P_{\text{app},B\to A}}{P_{\text{app},A\to B}}.$$

An $ER \le 2.0\text{–}2.5$ alongside high $P_{\text{app},A\to B}$ indicates negligible net active efflux, whereas $ER > 2.5$ points to transporter liability. At the blood–brain barrier, total brain-to-plasma ratio $K_p$ is confounded by unequal nonspecific tissue binding ($f_{u,\text{brain}} \neq f_{u,\text{plasma}}$). The mechanistically relevant **unbound brain-to-plasma partition coefficient $K_{p,uu}$** balances passive diffusion clearance ($CL_{\text{pass}}$) against active efflux ($CL_{\text{efflux}}$) and uptake ($CL_{\text{influx}}$):

$$K_{p,uu} = \frac{C_{u,\text{brain}}}{C_{u,\text{plasma}}} = \frac{CL_{\text{pass}} + CL_{\text{influx}}}{CL_{\text{pass}} + CL_{\text{efflux}}}.$$

Without active influx ($CL_{\text{influx}} = 0$), strong P-gp efflux ($ER \gg 1$) drives $K_{p,uu} \ll 1$, severely restricting unbound target engagement in brain compartments.

## 3. Structural Levers and Solubility–Permeability Coupling

Reducing **hydrogen-bond donor count** ($\text{HBD} \le 1\text{–}2$), keeping $\text{TPSA} \le 90\text{ \AA}^2$, masking exposed NH/OH groups via intramolecular hydrogen bonds, or moderately lowering basic $\text{p}K_a$ weakens P-gp recognition while elevating passive $P_{\text{app}}$. Under the Biopharmaceutics Classification System (BCS) framework, Class II compounds (high permeability, low solubility) respond to solubility-enabling salt or prodrug designs, whereas Class III compounds (high solubility, low permeability) require polarity/HBD reduction.

## 4. Worked Example: PAMPA $P_e$, Caco-2 $ER$, and $K_{p,uu}$

Evaluate a synthetic scaffold in PAMPA ($V_D = 0.250\text{ mL}$, $V_A = 0.250\text{ mL}$, $A = 0.300\text{ cm}^2$, $t = 14{,}400\text{ s}$, $C_{D,0} = 100\ \mu\text{M}$, $C_A(t) = 15.0\ \mu\text{M}$) and in an MDCK-MDR1 assay ($CL_{\text{pass}} = 16.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{g}^{-1}$, $CL_{\text{efflux}} = 24.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{g}^{-1}$):

1. **PAMPA equilibrium concentration and $P_e$:**
   $$C_{\text{eq}} = \frac{0.250 \times 100}{0.500} = 50.0\ \mu\text{M}, \qquad \frac{V_D V_A}{(V_D + V_A) A t} = \frac{0.0625}{0.500 \times 0.300 \times 14{,}400} = 2.8935 \times 10^{-5}\text{ cm/s},$$
   $$P_e = -2.8935 \times 10^{-5}\,\ln\!\left(1 - \frac{15.0}{50.0}\right) = 1.032 \times 10^{-5}\text{ cm/s} = 10.32 \times 10^{-6}\text{ cm/s}.$$
2. **Unbound partition $K_{p,uu}$:** $K_{p,uu} = \frac{16.0}{16.0 + 24.0} = 0.400$.

## 5. Model Assumptions and Scope Boundaries

The logarithmic PAMPA equation assumes well-mixed donor/acceptor chambers, constant membrane integrity, and zero unstirred-water-layer resistance; high-lipophilicity ligands can violate the zero-retention assumption. All permeability metrics are nonclinical in vitro assay models excluding human pharmacokinetic scaling or formulation dosing.
