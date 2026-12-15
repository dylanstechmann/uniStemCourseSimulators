# Epimorphic Regeneration, Blastema Proliferation Kinetics, and Positional Memory Scaling

**Course:** Developmental Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, therapeutic, dosing, or wet-lab claims.

## 1. Epimorphic Blastema Formation vs. Morphallaxis

Metazoan regeneration spans two classic modes: **morphallaxis** (remodeling pre-existing tissue proportions without major proliferation, as in *Hydra* head/foot repatterning) and **epimorphic regeneration** (formation of a proliferative mesenchymal **blastema** beneath a specialized **wound epidermis / apical epithelial cap (AEC)**, as in salamander limb and zebrafish fin regeneration). Following amputation, epithelial migration closes the wound within hours without scar formation; Schwann-cell-derived and nerve-derived trophic factors (e.g., **nAG**, **FGF**, **BMP**) stimulate dedifferentiation or resident progenitor activation to build a lineage-restricted blastema that faithfully restores only structures **distal** to the amputation plane.

## 2. Logistic Blastema Growth and Nerve-Trophic Bifurcation

Modeling blastema volume $V(t)$ with intrinsic proliferation rate $r$ ($\text{d}^{-1}$), distal carrying capacity $K$ set by the missing limb segment volume, and nerve-derived trophic support factor $\eta \in [0, 1]$ (where $\eta < \eta_c$ represents denervation failure):

$$\frac{dV}{dt} = r_{\text{eff}}\,V\left(1 - \frac{V}{K}\right), \qquad r_{\text{eff}} = r\,\max(0, \eta - \eta_c) / (1 - \eta_c).$$

Integrating the logistic trajectory from initial blastema seed volume $V_0$ at $t = 0$ yields the exact time $t_f$ to reach target fraction $f = V(t_f)/K$:

$$V(t) = \frac{K}{1 + \left(\frac{K}{V_0} - 1\right)e^{-r_{\text{eff}} t}}, \qquad t_f = \frac{1}{r_{\text{eff}}}\ln\!\left(\frac{f\,(K - V_0)}{(1 - f)\,V_0}\right).$$

When $\eta \le \eta_c$ (complete denervation below the trophic threshold), $r_{\text{eff}} = 0$ and blastema expansion stalls completely—unless rescued by restoring a critical axonal cross-sectional density.

## 3. Positional Memory, Intercalary Averaging, and Planarian AP Scaling

How does a proximal blastema know to rebuild both zeugopod and autopod, whereas a distal wrist blastema builds only the autopod? **Positional memory** (encoded along PD gradients of **Prod1 / Meis / HoxA** and DV/AP identities) obeys a **shortest-route intercalation rule**: when cells carrying non-adjacent positional values $x_A$ and $x_B$ are juxtaposed (for example, by grafting a distal blastema onto a proximal stump), proliferation fills in every intermediate coordinate $(x_A + \dots + x_B) / 2$ until discontinuity vanishes.

In whole-body **planarian** regeneration, posterior **Wnt1 / $\beta$-catenin** and anterior **Notum** (a Wnt deacylase) establish an organism-scale gradient whose decay length $\lambda_{\text{plan}}$ must scale proportionally with fragment length $L_{\text{frag}}$ ($\lambda_{\text{plan}} / L_{\text{frag}} = \text{const}$) so tiny tissue fragments regenerate correctly proportioned miniature worms rather than headless tails.

## 4. Worked Example: Synthetic Salamander Blastema Regrowth and Trophic Margin

Consider synthetic epimorphic limb model `SynthRegen-11A` rebuilding a missing distal segment of carrying capacity $K = 40.0\text{ mm}^3$ from initial blastema seed $V_0 = 2.00\text{ mm}^3$, with maximal proliferation rate $r = 0.240\text{ d}^{-1}$, trophic threshold $\eta_c = 0.250$, and intact innervation $\eta = 1.00$:

1. **Effective growth rate at $\eta = 1.00$ vs. partial denervation $\eta = 0.625$:**
   At $\eta = 1.00$, $r_{\text{eff}} = 0.240\text{ d}^{-1}$. Under partial denervation $\eta = 0.625$, effective rate drops to:
   $$r_{\text{eff}}' = 0.240 \times \frac{0.625 - 0.250}{1.000 - 0.250} = 0.240 \times \frac{0.375}{0.750} = 0.120\text{ d}^{-1}.$$
2. **Time to reach $80\%$ of missing segment volume ($f = 0.80$, $V = 32.0\text{ mm}^3$) at full innervation:**
   $$t_{0.80} = \frac{1}{0.240}\ln\!\left(\frac{0.80\,(40.0 - 2.00)}{0.20\,(2.00)}\right) = \frac{1}{0.240}\ln\!\left(\frac{30.40}{0.400}\right) = \frac{\ln(76.0)}{0.240} = \frac{4.3307}{0.240} = 18.04\text{ d}.$$
   Under partial denervation ($r_{\text{eff}}' = 0.120\text{ d}^{-1}$), the same $80\%$ restoration milestone doubles to $36.09\text{ d}$.

## 5. Model Assumptions and Scope Boundaries

Scalar logistic volume models neglect spatial blastema patterning waves, sequential cartilage condensation differentiation, and immune macrophage clearance kinetics during wound-epidermis formation. All parameters are synthetic pedagogical models; clinical limb reconstruction, human regenerative therapies, and wet-lab animal surgeries are strictly excluded.
