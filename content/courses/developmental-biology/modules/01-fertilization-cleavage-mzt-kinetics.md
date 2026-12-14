# Fertilization Ionic Blocks, Cortical Calcium Waves, Cleavage Scaling, and MZT Titration

**Course:** Developmental Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, reproductive-medicine, dosing, or wet-lab embryo-handling claims.

## 1. Fast Membrane Depolarization and Slow Cortical Polyspermy Blocks

Fertilization initiates development while safeguarding diploid genome stoichiometry against polyspermy. In external-fertilizing deuterostomes such as sea urchins and *Xenopus*, sperm-egg plasma membrane fusion triggers an immediate **fast block** via transient $\text{Na}^+$ influx that shifts membrane potential $V_m$ from a negative resting state (near $-70\text{ mV}$) above roughly $+10\text{ to }+20\text{ mV}$, electrostatically preventing secondary sperm fusion within milliseconds. Using the single-ion Nernst equilibrium potential at temperature $T$:

$$E_{\text{ion}} = \frac{RT}{zF}\ln\!\left(\frac{[\text{ion}]_{\text{out}}}{[\text{ion}]_{\text{in}}}\right),$$

where $RT/F \approx 25.69\text{ mV}$ at $25\,^\circ\text{C}$, and the multi-ion Goldman–Hodgkin–Katz (GHK) voltage equation for monovalent permeabilities $(P_{\text{K}}, P_{\text{Na}}, P_{\text{Cl}})$, a large transient rise in $P_{\text{Na}}/P_{\text{K}}$ drives $V_m$ toward $E_{\text{Na}} > 0\text{ mV}$. Because electrical depolarization decays within seconds to minutes as $\text{K}^+$ channels repolarize the membrane, a permanent **slow block** follows via phospholipase C ($\text{PLC}\gamma$ / $\text{PLC}\zeta$) production of $\text{IP}_3$, releasing endoplasmic-reticulum $\text{Ca}^{2+}$ stores and driving cortical granule exocytosis that cross-links and elevates the vitelline/fertilization envelope.

## 2. Reaction–Diffusion Cortical Calcium Wave Kinematics

Once initiated at the sperm entry point, cytosolic $\text{Ca}^{2+}$ propagates across the oocyte cortex as an excitable **calcium-induced calcium release (CICR)** wave. Balancing cytosolic $\text{Ca}^{2+}$ diffusion ($D_{\text{Ca}}$, buffered by cytosolic proteins to an effective diffusivity $D_{\text{eff}}$) against autocatalytic channel release rate $k_{\text{rel}}$ yields a characteristic Fisher–Kolmogorov traveling-wave speed:

$$v_{\text{wave}} = 2\sqrt{D_{\text{eff}}\,k_{\text{rel}}} \quad [\mu\text{m/s}],$$

or in simplified dimensional scaling $v_{\text{wave}} \sim \sqrt{D_{\text{eff}}\,k_{\text{rel}}}$, so transit time across an oocyte of diameter $d$ along a semicircular cortical arc $\pi d / 2$ scales as $t_{\text{transit}} = \frac{\pi d}{2\,v_{\text{wave}}}$. Lowering buffered $D_{\text{eff}}$ or inhibiting $\text{IP}_3\text{R}$ release slows the cortical wave and leaves distal cortex regions transiently vulnerable to secondary fusion before envelope elevation completes.

## 3. Holoblastic Cleavage Geometry and Nucleocytoplasmic MZT Titration

Early embryonic cleavage cycles alternate rapidly between S and M phases without net embryo growth, subdividing a single zygote of cytoplasmic volume $V_0$ into $N(n) = 2^n$ blastomeres after $n$ synchronous rounds, each of average volume $V_n = V_0 / 2^n$ (under idealized equal holoblastic cleavage). Total embryonic DNA and nuclear volume double exponentially ($V_{\text{nuc,tot}}(n) = 2^n V_{\text{nuc},0}$), whereas total cytoplasmic volume $V_{\text{cyto}}$ stays essentially constant.

As a result, the **nucleocytoplasmic (N/C) volume ratio** grows exponentially:

$$R_{\text{N/C}}(n) = \frac{2^n\,V_{\text{nuc},0}}{V_{\text{cyto}}}.$$

In *Xenopus* and *Drosophila* embryos, the **mid-blastula transition (MBT)** and **maternal-to-zygotic transition (MZT)** occur when $R_{\text{N/C}}$ reaches a critical **titration threshold** $R^*$ at which newly replicated DNA saturates maternally deposited replication factors or histone pools. Solving $R_{\text{N/C}}(n^*) = R^*$ gives the critical cycle number:

$$n^* = \log_2\!\left(\frac{R^*\,V_{\text{cyto}}}{V_{\text{nuc},0}}\right).$$

Haploid embryos carry half the DNA per nucleus ($V_{\text{nuc},0}/2$), shifting the MBT titration threshold by exactly **one additional cleavage cycle** ($n^*_{\text{haploid}} = n^*_{\text{diploid}} + 1$), whereas tetraploid embryos enter MBT one cycle earlier.

## 4. Worked Example: Synthetic Oocyte Wave Transit and MZT Shift

Consider a synthetic spherical zygote `SynthZyg-1A` of diameter $d = 400\ \mu\text{m}$, effective buffered calcium diffusivity $D_{\text{eff}} = 25.0\ \mu\text{m}^2/\text{s}$, autocatalytic release rate $k_{\text{rel}} = 0.640\text{ s}^{-1}$, total cytoplasmic volume $V_{\text{cyto}} = 3.20 \times 10^7\ \mu\text{m}^3$, initial diploid nuclear volume $V_{\text{nuc},0} = 5.00 \times 10^2\ \mu\text{m}^3$, and MZT titration threshold $R^* = 0.0640$:

1. **Cortical $\text{Ca}^{2+}$ wave speed and semicircular transit time:** Using the Fisher scaling $v_{\text{wave}} = 2\sqrt{D_{\text{eff}}\,k_{\text{rel}}}$:
   $$v_{\text{wave}} = 2\sqrt{25.0 \times 0.640} = 2\sqrt{16.0} = 8.00\ \mu\text{m/s}.$$
   Across the semicircular cortical path $s = \pi d / 2 = \pi(400)/2 = 628.3\ \mu\text{m}$, transit requires $t_{\text{transit}} = 628.3 / 8.00 = 78.54\text{ s}$.
2. **Cleavage subdivision at cycle $n = 10$:** Cell count is $N(10) = 2^{10} = 1024$ blastomeres, each with volume $V_{10} = 3.20 \times 10^7 / 1024 = 3.125 \times 10^4\ \mu\text{m}^3$.
3. **Diploid MZT cycle $n^*$:**
   $$n^* = \log_2\!\left(\frac{0.0640 \times 3.20 \times 10^7}{5.00 \times 10^2}\right) = \log_2(4096) = 12.0\text{ cycles}.$$
   If cell-cycle duration is $\tau_c = 25.0\text{ min}$, MZT initiates at $t_{\text{MZT}} = 12 \times 25.0 = 300\text{ min}$.

## 5. Model Assumptions and Scope Boundaries

Synchronous geometric cleavage neglects vegetal yolk-platelet asymmetries, meridional vs. equatorial cleavage delays, and cell-to-cell desynchronization after MBT. Real MZT timing also integrates maternal mRNA clearance (e.g., Smaug/miR-430) alongside N/C histone titration. All parameters above are synthetic mathematical teaching inputs; human reproductive procedures, clinical IVF protocols, and patient interventions are strictly out of scope.
