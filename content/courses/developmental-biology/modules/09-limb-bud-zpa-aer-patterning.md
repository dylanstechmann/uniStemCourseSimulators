# Tetrapod Limb-Bud Patterning: ZPA Shh Gradients, AER FGF Feedback, and Digit Spacing

**Course:** Developmental Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, or wet-lab claims.

## 1. Coupled Three-Axis Signaling Centers in the Limb Bud

Vertebrate limb morphogenesis coordinates three orthogonal axes via reciprocal epithelial–mesenchymal signaling centers:
1. **Proximodistal (PD) axis (stylopod $\to$ zeugopod $\to$ autopod):** Driven by the **apical ectodermal ridge (AER)** secreting FGF8 and FGF4 into the underlying undifferentiated progress zone (PZ) / distal mesenchyme.
2. **Anteroposterior (AP) axis (thumb/digit I $\to$ pinky/digit V):** Specified by the posterior **zone of polarizing activity (ZPA)** secreting **Sonic hedgehog (Shh)** across the limb bud width.
3. **Dorsoventral (DV) axis:** Maintained by dorsal ectodermal Wnt7a (inducing *Lmx1b*) and ventral ectodermal BMP/En1 repression of Wnt7a.

Crucially, the ZPA and AER sustain each other through a **positive feedback loop**: posterior Shh induces **Gremlin1** in the mesenchyme, which antagonizes mesenchymal BMP4 and thereby maintains **AER FGF4/FGF8** expression; conversely, AER FGFs maintain *Shh* transcription in the ZPA. Excising the AER truncates distal elements (with earlier removal eliminating more proximal segments), whereas grafting a second ZPA anteriorly generates mirror-image digit duplications (IV–III–II–II–III–IV).

## 2. Temporal-Spatial Shh Dosage Integration and Turing Digit Periodicity

How do Shh-exposed posterior digits (digits III–V) distinguish their identities? Experimental fate-mapping shows that posterior digit specification combines **spatial concentration** $C_{\text{Shh}}(x) = C_0 e^{-x/\lambda_{\text{Shh}}}$ with **duration of exposure** $t_{\text{exp}}$ inside the growing ZPA/adjacent zone. Modeling cumulative signaling dosage $I_{\text{Shh}}(x)$ over exposure window $[0, t_{\text{exp}}]$:

$$I_{\text{Shh}}(x, t_{\text{exp}}) = \int_0^{t_{\text{exp}}} C_0\,e^{-x/\lambda_{\text{Shh}}}\,d\tau = C_0\,t_{\text{exp}}\,e^{-x/\lambda_{\text{Shh}}},$$

shows why transient ZPA ablation or early cyclopamine pulse shifts digit V toward digit III identity even at unchanged peak concentration $C_0$.

Separately, the periodic spacing of skeletal condensations vs. interdigital apoptosis across the distal autopod is governed by a **BMP–Sox9–Wnt Turing reaction–diffusion network** (Raspopovic et al., 2014): Sox9/BMP forms short-range chondrogenic nodules while Wnt establishes long-range interdigital inhibition. On an autopod arc of width $W_{\text{auto}}$, the predicted number of digit rays scales as:

$$N_{\text{digits}} \approx \left\lfloor \frac{W_{\text{auto}}}{\Lambda_{\text{digit}}} \right\rfloor \quad \text{or} \quad N_{\text{digits}} \approx \frac{W_{\text{auto}}}{\Lambda_{\text{digit}}}.$$

Widening the distal handplate via excessive FGF/AER expansion adds extra digits (**polydactyly**) without changing intrinsic Turing wavelength $\Lambda_{\text{digit}}$.

## 3. Worked Example: Synthetic ZPA Shh Integration and Digit Count Scaling

Consider synthetic limb-bud model `SynthLimb-9A` with ZPA source amplitude $C_0 = 80.0\text{ nM}$, Shh decay length $\lambda_{\text{Shh}} = 120.0\ \mu\text{m}$, and digit IV commitment requiring cumulative dosage $I_{\text{IV}} = 300.0\text{ nM}\cdot\text{h}$:

1. **Spatial reach of digit IV at $t_{\text{exp}} = 12.0\text{ h}$:**
   At boundary $x_{\text{IV}}$, $80.0 \times 12.0\,e^{-x_{\text{IV}}/120.0} = 300.0 \implies e^{-x_{\text{IV}}/120.0} = \frac{300.0}{960.0} = 0.3125$:
   $$x_{\text{IV}} = 120.0\,\ln(3.20) = 120.0 \times 1.16315 = 139.58\ \mu\text{m}.$$
   Halving exposure time to $t_{\text{exp}}' = 6.0\text{ h}$ shrinks the reach by $120.0 \ln(2) = 83.18\ \mu\text{m}$ down to $x_{\text{IV}}' = 56.40\ \mu\text{m}$.
2. **Autopod digit-ray spacing:** For distal autopod arc width $W_{\text{auto}} = 900.0\ \mu\text{m}$ and BMP–Sox9–Wnt wavelength $\Lambda_{\text{digit}} = 180.0\ \mu\text{m}$, the nominal array accommodates $W_{\text{auto}} / \Lambda_{\text{digit}} = 5.00$ digits. Increasing distal width by $20\%$ ($W_{\text{auto}}' = 1080.0\ \mu\text{m}$) at fixed $\Lambda_{\text{digit}}$ yields $6.00$ digit rays.

## 4. Model Assumptions and Scope Boundaries

Static exponential Shh integration ignores convective dilution as mesenchymal cells proliferate away from the ZPA and assumes constant receptor sensitivity across the progress zone. Turing autopod predictions approximate curved fan-shaped handplates in 1D arc coordinates. All parameters are synthetic pedagogical models with no clinical congenital-limb or dosing intent.
