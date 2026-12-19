# Gastrulation Mechanics, Convergent Extension, Differential Adhesion, and EMT Bistability

**Course:** Developmental Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, oncology, dosing, or wet-lab claims.

## 1. Area-Conserving Convergent Extension Kinematics

During vertebrate and chordate gastrulation, axial and paraxial mesoderm dramatically narrow along the mediolateral (ML) axis while elongating along the anteroposterior (AP) axis via **convergent extension**—driven by polarized mediolateral cell intercalation and planar cell polarity (Wnt/PCP) signaling. Treating an idealized planar mesodermal sheet of initial AP length $L_0$, ML width $W_0$, and uniform thickness $h$ as incompressible and area-conserving ($L_0 W_0 = L_f W_f$), an elongation stretch ratio $\lambda_{\text{AP}} = L_f / L_0 > 1$ enforces a reciprocal mediolateral narrowing:

$$W_f = \frac{W_0}{\lambda_{\text{AP}}}, \qquad \varepsilon_{\text{AP}} = \ln\!\left(\frac{L_f}{L_0}\right), \qquad \varepsilon_{\text{ML}} = -\varepsilon_{\text{AP}}.$$

More generally, if tissue thickness changes from $h_0$ to $h_f$ under 3D volume conservation ($L_0 W_0 h_0 = L_f W_f h_f$), then $\lambda_{\text{AP}} \lambda_{\text{ML}} \lambda_h = 1$, separating genuine convergent intercalation ($\lambda_{\text{ML}} < 1$ at constant $h$) from passive sheet thinning (epiboly, where $\lambda_h < 1$ drives isotropic expansion $\lambda_{\text{AP}} = \lambda_{\text{ML}} > 1$).

## 2. Differential Adhesion, Cortical Tension, and Apical Constriction Curvature

Embryonic germ layers (ectoderm, mesoderm, endoderm) sort spontaneously into concentric layers according to Malcolm Steinberg's **Differential Adhesion Hypothesis (DAH)** and refined **Differential Interfacial Tension Hypothesis (DITH)**. At a cell–cell junction, effective interfacial tension $\gamma_{\text{eff}} = 2\beta_{\text{cortex}} - J_{\text{adh}}$ balances actomyosin cortical tension $\beta_{\text{cortex}}$ against cadherin adhesion energy $J_{\text{adh}}$. A tissue $A$ completely engulfs tissue $B$ when $A$ has **lower surface tension** ($\sigma_A < \sigma_B$) and adhesive coupling $\gamma_{AB} < \sigma_B - \sigma_A$, minimizing total free energy $\sum \sigma_i A_i$.

Invagination (as in sea urchin primary invagination, *Drosophila* ventral furrow formation, or vertebrate neural tube closure) relies on **apical constriction**: Shroom/RhoGEF-activated actomyosin reduces apical cell width $w_a$ relative to basal width $w_b$ across cell height $h$. Modeling a wedge-shaped epithelium as a circular arc gives the local radius of curvature $R_{\text{curve}}$:

$$R_{\text{curve}} = \frac{h\,(w_a + w_b)}{2\,(w_b - w_a)} \quad \text{(for } w_b > w_a\text{)}.$$

Sharper apical constriction ($w_a \to 0$) reduces $R_{\text{curve}}$ toward $h/2$, driving tight cylindrical folding.

## 3. Snail–ZEB–E-Cadherin Epithelial-to-Mesenchymal Transition (EMT) Switching

Ingression through the primitive streak or neural crest delamination requires an **epithelial-to-mesenchymal transition (EMT)**, in which cells repress E-cadherin (*CDH1*) junctions and adopt motile mesenchymal phenotypes. Core transcriptional circuits couple **Snail** ($S$) and **ZEB** ($Z$) repressors with **miR-34 / miR-200** microRNA feedback loops. Modeling E-cadherin expression $E$ under Hill repression by Snail:

$$\frac{dE}{dt} = \frac{k_E}{1 + (S / K_S)^n} - \gamma_E E,$$

with bistable Snail/ZEB auto-activation produces a **hysteretic EMT switch**: once external FGF/TGF-$\beta$ induction drives $S$ past the upper saddle-node threshold $S_{\text{on}}$, $E$ collapses and cells delaminate irreversibly even if the transient inductive signal later drops slightly below $S_{\text{on}}$.

## 4. Worked Example: Synthetic Convergent Extension and Apical Wedge Folding

Consider a synthetic dorsal mesodermal explants model `SynthGast-5A` initially measuring $L_0 = 200.0\ \mu\text{m}$ (AP) by $W_0 = 450.0\ \mu\text{m}$ (ML) at constant thickness $h = 30.0\ \mu\text{m}$:

1. **Area-conserving convergent extension:** Mediated intercalation elongates the tissue to $L_f = 500.0\ \mu\text{m}$ ($\lambda_{\text{AP}} = 2.50$). Under constant thickness, final width is:
   $$W_f = \frac{450.0}{2.50} = 180.0\ \mu\text{m}, \qquad \varepsilon_{\text{AP}} = \ln(2.50) = +0.9163.$$
2. **Apical constriction radius of curvature:** Adjacent neural-plate cells of height $h = 24.0\ \mu\text{m}$ constrict their apical surface from $w_b = 8.00\ \mu\text{m}$ to $w_a = 2.00\ \mu\text{m}$. The induced midline bending radius is:
   $$R_{\text{curve}} = \frac{24.0\,(2.00 + 8.00)}{2\,(8.00 - 2.00)} = \frac{240.0}{12.0} = 20.0\ \mu\text{m}.$$
3. **E-cadherin repression fold-drop:** If $k_E/\gamma_E = 100.0\text{ units}$, $K_S = 20.0\text{ nM}$, and $n = 4$, raising Snail from $S = 10.0\text{ nM}$ ($E = 100 / (1 + 0.5^4) = 94.12$) to $S = 40.0\text{ nM}$ ($E = 100 / (1 + 2^4) = 5.882$) induces a $16.0$-fold loss of E-cadherin.

## 5. Model Assumptions and Scope Boundaries

Idealized incompressible kinematics and circular wedge geometry ignore extracellular matrix viscoelasticity, mitotic rounding forces, and traction stresses against adjacent blastocoel roofs. EMT bistability models represent developmental delamination rather than pathological metastasis or clinical oncology protocols. All numbers are synthetic teaching values.
