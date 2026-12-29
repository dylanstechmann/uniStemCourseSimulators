# Brain Aging Biophysics: Proteostasis, Amyloid/Tau Nucleation-Aggregation Kinetics & Mitochondrial Bioenergetics

## Learning aims

Why does a modest, gradual $35\text{–}45\%$ decline in cerebral clearance rate over decades of brain aging often transition suddenly from stable soluble homeostasis into rapid, self-amplifying protein fibrillization and synaptic energy stress? The answer lies in **nonlinear biophysical tipping points** coupling three systems we have studied across this course: (1) interstitial clearance (Module 11) maintaining monomer concentration $C_{\mathrm{ss}}$ safely below a critical supersaturation threshold $C_{\mathrm{crit}}$, (2) **nucleation-dependent protein aggregation kinetics** (Knowles–Oosawa primary nucleation, fibril elongation, and autocatalytic **secondary nucleation** on existing fibril surfaces!), and (3) **neuronal mitochondrial bioenergetics**, where $\mathrm{Na}^+/\mathrm{K}^+$-ATPase ion-pumping following action potentials and synaptic transmission (Modules 1, 3, and 5) imposes an enormous ATP demand fueled by the inner mitochondrial membrane **proton-motive force** $\Delta p$!

This module formulates the quantitative biophysics of brain aging strictly as computational teaching models: monomer clearance-versus-aggregation kinetic partitioning $k_{\mathrm{cl}} / (k_{\mathrm{cl}} + k_{\mathrm{agg}})$, critical supersaturation tipping ($C_{\mathrm{ss}} = S_{\mathrm{prod}} / k_{\mathrm{cl}} > C_{\mathrm{crit}}$), power-law **nucleation lag-time scaling** $t_{\mathrm{lag}} \propto C_0^{-\gamma}$ driven by primary and secondary nucleation, stoichiometric **action-potential ATP hydrolysis** ($1\ \mathrm{ATP}$ per $3\ \mathrm{Na}^+$ extruded), and **Mitchell chemiosmotic proton-motive force** $\Delta p = |\Delta\psi_m| + (2.303 R T / F)\Delta\mathrm{pH}$.

Every aggregation rate, concentration threshold, and mitochondrial potential in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides **zero** clinical Alzheimer's, Parkinson's, or dementia diagnosis, zero anti-aging or therapeutic protocols, zero biomarker cutoffs for patients, and zero FDA regulatory claims.

## Proteostasis balance and the supersaturation tipping point

In young neural tissue, amyloidogenic peptides (such as $\mathrm{A}\beta_{42}$ and intrinsically disordered tau) remain in dynamic **proteostasis**: continuous cellular production ($S_{\mathrm{prod}}$) is offset by enzymatic degradation, ubiquitin–proteasome / autophagy clearance, and BBB/glymphatic washout (combined rate $k_{\mathrm{cl}}$), competing against rare off-pathway oligomerization/sequestration ($k_{\mathrm{agg}}$). The probability that a newly produced monomer is safely cleared before entering an aggregation-prone oligomeric state equals the kinetic branching fraction:

$$
f_{\mathrm{clear}} = \frac{k_{\mathrm{cl}}}{k_{\mathrm{cl}} + k_{\mathrm{agg}}}.
$$

Simultaneously, steady-state free monomer concentration scales inversely with total clearance rate:

$$
C_{\mathrm{ss}} = \frac{S_{\mathrm{prod}}}{k_{\mathrm{cl}}}.
$$

As long as $C_{\mathrm{ss}}$ remains below the thermodynamic **critical aggregation / supersaturation concentration** $C_{\mathrm{crit}}$, small random oligomers dissolve faster than they grow and fibril mass stays near zero. Yet because $C_{\mathrm{ss}} \propto k_{\mathrm{cl}}^{-1}$ grows hyperbolically as $k_{\mathrm{cl}}$ drops, a gradual $40\%$ age-related reduction in glymphatic + BBB clearance multiplies $C_{\mathrm{ss}}$ by $1 / 0.60 = 1.67\times$—pushing a previously stable brain right across the tipping boundary $C_{\mathrm{ss}} > C_{\mathrm{crit}}$ into a metastable supersaturated state primed for nucleation!

## Derivation: nucleation-dependent lag-time scaling, spike ATP stoichiometry & mitochondrial $\Delta p$

### 1. Primary nucleation, elongation, and autocatalytic secondary nucleation

Classic Oosawa linear polymerization couples slow spontaneous **primary nucleation** (rate constant $k_n$, critical nucleus reaction order $n_c$, forming new seed fibrils at rate $k_n C^{n_c}$) with fast **fibril elongation** (rate constant $k_+$, extending fibril ends at rate $k_+ C P$, where $P(t)$ is fibril number concentration and $M(t)$ is polymerized fibril mass). In amyloid-beta and alpha-synuclein biophysics, however, an even faster **autocatalytic secondary nucleation** pathway dominates once initial fibrils appear: monomers adsorb onto the lateral surfaces of existing fibrils and nucleate new toxic oligomers at rate $k_2 M(t)\,C^{n_2}$! Solving the coupled moment equations ($dP/dt = k_n C^{n_c} + k_2 M C^{n_2}$, $dM/dt = 2 k_+ C P$) in the early-time lag regime yields exponential fibril-mass proliferation $M(t) \sim e^{\kappa t}$ with characteristic growth rate $\kappa \propto \sqrt{k_+ k_2}\,C^{(n_2 + 1)/2}$ and **nucleation lag time scaling**:

$$
t_{\mathrm{lag}}(C_0) \propto C_0^{-\gamma} \implies \frac{t_{\mathrm{lag}}(C_2)}{t_{\mathrm{lag}}(C_1)} = \left(\frac{C_1}{C_2}\right)^{\gamma},
$$

where the effective scaling exponent $\gamma \approx (n_2 + 1)/2 \approx 1.3\text{–}1.8$ (for secondary-nucleation dominated kinetics, e.g., $\gamma = 1.50$ when $n_2 = 2$!). Observe the dramatic consequence of secondary-nucleation autocatalysis: **seeding** a supersaturated solution with even a trace preformed fibril bypasses the slow primary nucleation barrier completely, collapsing $t_{\mathrm{lag}}$ immediately, while doubling monomer concentration $C_0$ at $\gamma = 1.50$ shrinks lag time by $2^{1.5} = 2.83$-fold!

### 2. Metabolic ATP stoichiometry of neural signaling

Every action potential admits inward $\mathrm{Na}^+$ ions (Module 3), and every excitatory AMPA/NMDA postsynaptic current admits still larger dendritic $\mathrm{Na}^+$ loads (roughly $50\text{–}70\%$ of gray-matter ATP goes directly to reversing synaptic and spiking $\mathrm{Na}^+$ influx!). Because the $\mathrm{Na}^+/\mathrm{K}^+$-ATPase hydrolyzes **exactly $1\ \mathrm{mol}$ of ATP to extrude $3\ \mathrm{mol}$ of $\mathrm{Na}^+$** (while importing $2\ \mathrm{mol}$ of $\mathrm{K}^+$), the stoichiometric ATP demand for a cumulative sodium influx $n_{Na}$ is:

$$
n_{\mathrm{ATP}} = \frac{n_{Na}}{3}.
$$

Notice how myelination (Module 4) and warm channel-gating speedup (Module 3) are ultimately bioenergetic survival adaptations: by restricting $\mathrm{Na}^+$ entry to tiny Nodes of Ranvier and minimizing $\mathrm{Na}^+/\mathrm{K}^+$ current overlap during spikes, cortical circuits cut $n_{\mathrm{ATP}}$ orders of magnitude below unmyelinated baseline!

### 3. Mitchell chemiosmotic proton-motive force ($\Delta p$)

Oxidative phosphorylation inside neuronal synaptic mitochondria powers ATP synthase ($\mathrm{F}_1\mathrm{F}_0$-ATPase) using the electrochemical gradient of protons ($\mathrm{H}^+$) pumped across the inner mitochondrial membrane by Complexes I, III, and IV. Expressing the proton electrochemical potential difference $\Delta\tilde{\mu}_{H^+} / F$ in millivolts yields Mitchell's **proton-motive force** $\Delta p$:

$$
\Delta p = |\Delta\psi_m| + \frac{2.303\,R\,T}{F}\,\Delta\mathrm{pH},
$$

where $|\Delta\psi_m|$ is the electrical membrane potential magnitude (matrix negative relative to intermembrane space, typically $140\text{–}160\ \mathrm{mV}$ in healthy synaptic mitochondria), $\Delta\mathrm{pH} = \mathrm{pH}_{\mathrm{matrix}} - \mathrm{pH}_{\mathrm{IMS}} > 0$ (typically $0.5\text{–}0.8\ \mathrm{pH}$ units, matrix alkaline), and $2.303 R T / F = 61.539\ \mathrm{mV}$ at $T = 310.15\ \mathrm{K}$! Notice that the electrical potential $|\Delta\psi_m|$ contributes roughly $75\text{–}85\%$ of total $\Delta p$, while $\Delta\mathrm{pH}$ supplies the remaining $15\text{–}25\%$. During aging, cumulative mitochondrial DNA mutations, proton leak across damaged inner membranes, and Complex I/IV electron-transport slowing erode both $|\Delta\psi_m|$ and **spare respiratory capacity**—reducing ATP headroom precisely when neurons need sustained chaperone folding and $\mathrm{Na}^+/\mathrm{K}^+$-ATPase pumping most!

## Fully worked example

Evaluate five synthetic brain-aging proteostasis and bioenergetics benchmarks at $T = 310.15\ \mathrm{K}$:

1. **Nucleation lag-time shortening ($\gamma = 1.50$, $t_{\mathrm{lag},1} = 40.0\ \mathrm{h}$ at $C_1 = 10.0\ \mathrm{nM}$) when $C_2 = 20.0\ \mathrm{nM}$ vs. $40.0\ \mathrm{nM}$:**
   Doubling concentration to $20.0\ \mathrm{nM}$ yields:
   $$
   t_{\mathrm{lag}}(20.0\ \mathrm{nM}) = (40.0\ \mathrm{h})\left(\frac{10.0}{20.0}\right)^{1.50} = (40.0)(0.35355) = 14.14\ \mathrm{h}.
   $$
   Quadrupling concentration to $40.0\ \mathrm{nM}$ slashes lag time eightfold ($4^{1.5} = 8$) to $5.000\ \mathrm{h}$!

2. **Stoichiometric $\mathrm{Na}^+/\mathrm{K}^+$-ATPase hydrolysis cost ($n_{Na} = 18.0\ \mathrm{nmol}$ cumulative burst $\mathrm{Na}^+$ entry):**
   $$
   n_{\mathrm{ATP}} = \frac{18.0\ \mathrm{nmol}}{3} = 6.000\ \mathrm{nmol\ ATP}.
   $$

3. **Mitochondrial proton-motive force ($|\Delta\psi_m| = 150.0\ \mathrm{mV}$, $\Delta\mathrm{pH} = 0.600$, $T = 310.15\ \mathrm{K}$):**
   Using $(R T / F)\ln 10 = 61.5385\ \mathrm{mV}$:
   $$
   \Delta p = 150.0 + (61.5385)(0.600) = 150.0 + 36.92 = 186.92\ \mathrm{mV}.
   $$

4. **Kinetic proteostasis monomer clearance fraction ($k_{\mathrm{cl}} = 0.285\ \mathrm{h}^{-1}$, $k_{\mathrm{agg}} = 0.015\ \mathrm{h}^{-1}$):**
   $$
   f_{\mathrm{clear}} = 100\,\frac{0.285}{0.285 + 0.015} = 100\,\frac{0.285}{0.300} = 95.00\%.
   $$

5. **Age-related clearance tipping-point audit ($S_{\mathrm{prod}} = 3.60\ \mathrm{nM/h}$, $C_{\mathrm{crit}} = 18.0\ \mathrm{nM}$, young $k_{\mathrm{cl},0} = 0.300\ \mathrm{h}^{-1} \to$ aged $k_{\mathrm{cl}} = 0.180\ \mathrm{h}^{-1}$):**
   Young steady-state monomer sits safely below threshold at $C_{\mathrm{ss},0} = 3.60 / 0.300 = 12.0\ \mathrm{nM} < 18.0\ \mathrm{nM}$; a $40\%$ clearance loss lifts steady concentration to:
   $$
   C_{\mathrm{ss,aged}} = \frac{3.60\ \mathrm{nM/h}}{0.180\ \mathrm{h}^{-1}} = 20.00\ \mathrm{nM} \quad (> 18.0\ \mathrm{nM}\ \text{critical threshold!}),
   $$
   crossing from cleared homeostasis straight into self-amplifying secondary nucleation!

## Regimes and model breakdown

Four biological realities extend simple single-species aggregation and steady mitochondrial models:

- **Saturating secondary nucleation ($\gamma \to 0.5$ at high $C_0$):** At very high monomer concentrations, fibril surface binding sites saturate (Michaelis–Menten adsorption), flattening the log-log slope of $t_{\mathrm{lag}}$ versus $C_0$ relative to unsaturated power-law scaling.
- **Toxic soluble oligomers vs. mature insoluble plaques:** Mature amyloid plaques are relatively inert sinks, whereas transient diffusible intermediate oligomers generated via secondary nucleation disrupt dendritic spines and membranes far more potently—meaning total fibril mass alone is an incomplete proxy for synaptic dysfunction.
- **Reactive oxygen species (ROS) vs. mild uncoupling trade-off:** Hyperpolarized mitochondria ($|\Delta\psi_m| > 170\ \mathrm{mV}$) at low ATP demand back up Complex I/III electron carriers and spike superoxide production; modest physiological proton uncoupling lowers ROS steeply at a small expense in $\Delta p$.
- **Strict non-clinical disclaimer:** All proteostasis, nucleation, and bioenergetic equations in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero diagnostic, prognostic, or clinical neurology validity.
