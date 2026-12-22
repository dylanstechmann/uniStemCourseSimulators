# Crystallography, Miller indices, cubic spacing and Bragg XRD

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. Every crystal, diffraction peak, lattice parameter and numerical value below is synthetic and fictional. This route analyzes supplied records and provides no instrument operating procedure, acquisition settings or specimen-preparation protocol.

## 1. Bravais lattices, basis motifs, and crystallographic notation

An idealized crystal combines two distinct concepts: a **Bravais lattice** of periodic translation vectors $\mathbf{R} = u\mathbf{a}_1 + v\mathbf{a}_2 + w\mathbf{a}_3$ ($u, v, w \in \mathbb{Z}$) and a **basis** (motif) of one or more atoms attached identically to every lattice point. Specifying a unit-cell volume alone never determines atomic coordination or chemistry because distinct motifs can share identical lattice geometry.

In the cubic crystal system ($|\mathbf{a}_1| = |\mathbf{a}_2| = |\mathbf{a}_3| = a$, orthogonal axes), three Bravais lattices exist: simple cubic (SC, $n_{\text{cell}} = 1$), body-centered cubic (BCC, $n_{\text{cell}} = 2$), and face-centered cubic (FCC, $n_{\text{cell}} = 4$). Assuming identical hard spheres of radius $R$ touching along the closest-packed direction yields exact atomic packing factors ($\text{APF} = n_{\text{cell}}\cdot\frac{4}{3}\pi R^3 / a^3$):
- **SC** (touching along $\langle 100 \rangle$, $a = 2R$): $\text{APF}_{\text{SC}} = \frac{\frac{4}{3}\pi R^3}{(2R)^3} = \frac{\pi}{6} \approx 0.5236$.
- **BCC** (touching along $\langle 111 \rangle$, $\sqrt{3}\,a = 4R$): $\text{APF}_{\text{BCC}} = \frac{2\cdot\frac{4}{3}\pi R^3}{(4R/\sqrt{3})^3} = \frac{\sqrt{3}\,\pi}{8} \approx 0.6802$.
- **FCC** (touching along $\langle 110 \rangle$, $\sqrt{2}\,a = 4R$): $\text{APF}_{\text{FCC}} = \frac{4\cdot\frac{4}{3}\pi R^3}{(2\sqrt{2}\,R)^3} = \frac{\pi}{3\sqrt{2}} \approx 0.7405$.

Consistent bracket notation eliminates geometric ambiguity:
- **Direction** $[u\,v\,w]$ and **family** $\langle u\,v\,w \rangle$: reduced integer lattice-vector components with negative signs written as overbars ($\bar{1}$).
- **Plane** $(h\,k\,l)$ and **family** $\{h\,k\,l\}$: cleared, reduced reciprocals of fractional axis intercepts ($x_0/a, y_0/b, z_0/c$); parallel planes share indices, and parallel axes give intercept $\infty$ (index $0$).

For example, a plane intersecting $x$ at $+a$, $y$ at $-a$, and parallel to $z$ ($\infty$) has reciprocals $(1, -1, 0)$ and is written $(1\,\bar{1}\,0)$—never the direction $[1\,\bar{1}\,0]$. In every crystal system, $[u\,v\,w]$ lies in $(h\,k\,l)$ whenever the **Weiss zone law** holds:

$$h u + k v + l w = 0$$

Only in cubic crystals is $[h\,k\,l]$ strictly perpendicular to $(h\,k\,l)$; assuming perpendicularity in noncubic lattices introduces metric errors.

## 2. First-principles derivations: cubic spacing, Bragg's law, and structure factors

### A. Vector derivation of cubic interplanar spacing $d_{hkl}$

Consider the plane closest to the origin in a parallel $(hkl)$ set in a cubic crystal of edge $a$. Its Cartesian axis intercepts are $(a/h, 0, 0)$, $(0, a/k, 0)$, and $(0, 0, a/l)$ (when $h, k, l \ne 0$). The Cartesian plane equation is therefore:

$$\frac{x}{a/h} + \frac{y}{a/k} + \frac{z}{a/l} = 1 \implies h x + k y + l z = a$$

Define the reciprocal-lattice vector $\mathbf{g}_{hkl} = \frac{2\pi}{a}(h\hat{\mathbf{x}} + k\hat{\mathbf{y}} + l\hat{\mathbf{z}})$, which is normal to the $(hkl)$ plane because any displacement $\Delta\mathbf{r}$ within the plane satisfies $h\Delta x + k\Delta y + l\Delta z = 0$. The unit normal vector is $\hat{\mathbf{n}} = (h\hat{\mathbf{x}} + k\hat{\mathbf{y}} + l\hat{\mathbf{z}})/\sqrt{h^2 + k^2 + l^2}$. Projecting the intercept position vector $\mathbf{r}_1 = (a/h)\hat{\mathbf{x}}$ onto $\hat{\mathbf{n}}$ gives the perpendicular interplanar spacing $d_{hkl}$ between adjacent parallel planes:

$$d_{hkl} = \mathbf{r}_1 \cdot \hat{\mathbf{n}} = \frac{a}{h}\cdot\frac{h}{\sqrt{h^2 + k^2 + l^2}} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}, \qquad |\mathbf{g}_{hkl}| = \frac{2\pi}{d_{hkl}}$$

Check the limiting cases cleanly: if $k = l = 0$, the plane is $h x = a$, giving $d_{h00} = a/|h|$. For a fictional cubic crystal with $a = 0.400\text{ nm}$:
- For $(100)$, $h^2 + k^2 + l^2 = 1$, so $d_{100} = \mathbf{0.400\text{ nm}}$.
- For $(210)$, $h^2 + k^2 + l^2 = 2^2 + 1^2 + 0^2 = 5$, so $d_{210} = 0.400 / \sqrt{5} = \mathbf{0.178885\dots\text{ nm}}$.
- For $(111)$, $h^2 + k^2 + l^2 = 3$, so $d_{111} = 0.400 / \sqrt{3} = 0.230940\dots\text{ nm}$.

### B. Constructive interference and Bragg's law ($2\theta$ convention)

Model a monochromatic X-ray beam of wavelength $\lambda$ striking a stack of parallel atomic planes separated by $d_{hkl}$ at glancing angle $\theta$ (measured from the plane surface, not the surface normal). A ray reflecting specularly from the second plane travels an extra path length $\Delta \ell = d_{hkl}\sin\theta$ on entry and another $d_{hkl}\sin\theta$ on exit, yielding total optical path difference $2 d_{hkl}\sin\theta$. Constructive interference requires an integer multiple $n$ of wavelengths:

$$n\lambda = 2 d_{hkl}\sin\theta$$

In powder diffractometry, the detector measures the total scattering deflection angle $2\theta$ between the transmitted incident beam and the diffracted beam, and higher orders ($n > 1$) are conventionally absorbed into plane indices via $d_{nh,nk,nl} = d_{hkl}/n$, reducing the working equation to first order ($n = 1$). Combining Bragg's law with the cubic spacing formula produces the quadratic **cubic indexing relation**:

$$\sin^2\theta_{hkl} = \frac{\lambda^2}{4 a^2}\left(h^2 + k^2 + l^2\right) \implies \frac{\sin^2\theta_{h_2 k_2 l_2}}{\sin^2\theta_{h_1 k_1 l_1}} = \frac{h_2^2 + k_2^2 + l_2^2}{h_1^2 + k_1^2 + l_1^2}$$

Notice two vital consequences. First, a first-order reflection exists only when $\lambda / (2 d_{hkl}) \le 1$; wavelengths exceeding $2 d_{hkl}$ cannot satisfy Bragg's condition. Second, taking ratios of $\sin^2\theta$ values eliminates $\lambda^2 / (4a^2)$ completely, enabling structural ratio checks directly from angles! For instance, in a fictional synthetic record with $\lambda = 0.154\text{ nm}$ and $d = 0.200\text{ nm}$, $\sin\theta = 0.154 / (2 \times 0.200) = 0.385$, giving $\theta = \arcsin(0.385) = 22.64374\dots^\circ$ and **$2\theta = 45.28748\dots^\circ$**. In a separate synthetic FCC indexing calculation, if the allowed $(111)$ reflection ($s_1 = 3$) appears at $2\theta_{111} = 40.0^\circ$ ($\theta_{111} = 20.0^\circ$), then the allowed $(220)$ reflection ($s_2 = 8$) satisfies $\sin\theta_{220} = \sin(20.0^\circ)\sqrt{8/3} = 0.558517\dots$, predicting $2\theta_{220} = 2\arcsin(0.558517\dots) = \mathbf{67.9045\dots^\circ}$.

When analyzing a supplied peak position $2\theta$, reverse the sequence carefully: first halve $2\theta$ to obtain $\theta$, next compute $d = \lambda / (2\sin\theta)$, and only then—provided a cubic $(hkl)$ assignment is stipulated or independently confirmed—compute $a = d\sqrt{h^2 + k^2 + l^2}$.

### C. Structure factor $F_{hkl}$ and systematic extinction rules

Geometric satisfaction of Bragg's law does not guarantee an observable peak. Waves scattered by individual atoms at fractional cell coordinates $(x_j, y_j, z_j)$ interfere with phase shifts $2\pi(h x_j + k y_j + l z_j)$, summing into the complex **structure factor** (with atomic scattering factor $f_j$):

$$F_{hkl} = \sum_{j=1}^{n_{\text{cell}}} f_j \exp\!\left[2\pi i (h x_j + k y_j + l z_j)\right], \qquad I_{hkl} \propto |F_{hkl}|^2$$

Evaluating $F_{hkl}$ for monatomic cubic lattices ($f_j = f$) derives the exact **systematic extinction rules**:
- **BCC** (atoms at $(0,0,0)$ and $(\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$):
  $$F_{hkl}^{\text{BCC}} = f\left[1 + e^{i\pi(h+k+l)}\right] = \begin{cases} 2f & h+k+l\text{ even (allowed)} \\ 0 & h+k+l\text{ odd (forbidden)} \end{cases}$$
- **FCC** (atoms at $(0,0,0)$, $(\frac{1}{2},\frac{1}{2},0)$, $(\frac{1}{2},0,\frac{1}{2})$, $(0,\frac{1}{2},\frac{1}{2})$):
  $$F_{hkl}^{\text{FCC}} = f\left[1 + e^{i\pi(h+k)} + e^{i\pi(h+l)} + e^{i\pi(k+l)}\right] = \begin{cases} 4f & h, k, l\text{ all even or all odd (allowed)} \\ 0 & \text{mixed parity (forbidden)} \end{cases}$$

Peak broadening carries a separate scale bound: for strain-free crystallites of coherent domain size $D_c$, the Scherrer approximation relates full-width at half-maximum $\beta$ (in radians) to $D_c$ via $\beta \approx K\lambda / (D_c \cos\theta)$ (with shape factor $K \approx 0.9$), although microstrain $\varepsilon_{\text{rms}}$ adds a competing $\tan\theta$ broadening channel that requires multi-peak separation (Williamson–Hall analysis) rather than single-peak inversion.

## 3. Quantitative crystal-diffraction and extinction regime comparison

| Cubic Bravais lattice | Atoms / cell ($n_{\text{cell}}$) | Hard-sphere $a(R)$ | APF | Allowed reflection rule | First five allowed $s = h^2+k^2+l^2$ | Characteristic $\sin^2\theta$ ratio sequence |
| --- | :---: | :---: | :---: | --- | --- | --- |
| Simple cubic (SC) | $1$ | $2R$ | $0.5236$ | All $(hkl)$ | $1, 2, 3, 4, 5$ | $1 : 2 : 3 : 4 : 5$ |
| Body-centered cubic (BCC) | $2$ | $4R/\sqrt{3}$ | $0.6802$ | $h+k+l$ even | $2, 4, 6, 8, 10$ | $1 : 2 : 3 : 4 : 5$ (step $= 2$) |
| Face-centered cubic (FCC) | $4$ | $2\sqrt{2}\,R$ | $0.7405$ | $h,k,l$ unmixed parity | $3, 4, 8, 11, 12$ | $3 : 4 : 8 : 11 : 12$ |
| Diamond cubic (FCC + 2-atom basis) | $8$ | $8R/\sqrt{3}$ | $0.3401$ | Unmixed, and if all even then $h+k+l = 4m$ | $3, 8, 11, 16, 19$ | $3 : 8 : 11 : 16 : 19$ (no $(200)$) |

Notice an immediate diagnostic trap visible in the table: the first five $\sin^2\theta$ ratios for SC ($1:2:3:4:5$) and BCC ($2:4:6:8:10$) are identical! Separating SC from BCC requires examining higher reflections (such as $s = 7$, which cannot exist as a sum of three integer squares, causing SC to miss the seventh step while BCC continues smoothly at $s = 14$) together with independent density and chemical evidence.

## 4. Failure modes, confounders, and bounded interpretation limits

1. **Conflating $\theta$ with $2\theta$ and unit mismatches:** Substituting $2\theta$ directly into $\sin\theta$ or mixing angstroms (Å) with nanometers corrupts both $d_{hkl}$ and $a$.
2. **Noncubic metric misuse:** Applying $d_{hkl} = a/\sqrt{h^2+k^2+l^2}$ to tetragonal ($1/d^2 = (h^2+k^2)/a^2 + l^2/c^2$) or hexagonal lattices systematically biases cell parameters.
3. **Non-uniqueness of single-peak matching:** One peak constrains only $d$ under an assumed order and wavelength. Overlapping phases or strained solid solutions can match the same $2\theta$, so one cubic-consistent spacing never proves phase purity, stoichiometry, or residual stress.
4. **Confounded missing peaks and widths:** Preferred orientation (texture), weak structure factors, or coarse grain statistics can suppress allowed reflections. "Peak absent" never equals "phase absent," and a single broadened peak cannot separate crystallite size from microstrain.
5. **Strict non-operational evidence boundary:** Separate **supplied** ($2\theta$, $\lambda$, stipulated $hkl$), **derived** ($\theta$, $d$, conditional $a$), **interpreted** (model consistency), and **unknown** (composition, texture, residual stress, minor phases). Missing evidence remains unknown; no specimen preparation, alignment, voltage, current, scan rate, or instrument operating procedure is supplied.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) remain link-only comparators; Ewald constructions, tensor crystallography, and Rietveld refinement remain deferred.
