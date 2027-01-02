# Control-Rod Worth, Shutdown Margin & Defense-in-Depth Evidence Mapping

A shutdown-margin claim combines rod-worth arithmetic with an evidence argument. The arithmetic can be checked; the evidence argument must state which inputs are declared, which are calculated from assumed curves, and which effects are unidentified or omitted. This reading develops a synthetic sinusoidal differential-worth profile, its integral-worth arithmetic, an equal-worth stuck-rod N-1 shutdown margin, and a defense-in-depth evidence-class table. All values are synthetic teaching models. The reading does not provide an operational rod-movement procedure, a licensed limit, a safety-case conclusion or a release claim.

## Differential and integral worth

Differential rod worth $D(z)$ is the local reactivity change per unit insertion at position $z$, usually in pcm per centimetre. Integral worth $W(z)$ is the cumulative reactivity change from the reference insertion to $z$:

$$W(z)=\int_0^z D(\xi)\,d\xi.$$

A declared synthetic profile uses a sine shape that vanishes at both ends and peaks mid-insertion:

$$D(z)=D_{\max}\sin\left(\frac{\pi z}{H}\right),\qquad 0\le z\le H.$$

Integrating the sine profile gives the S-shaped integral worth

$$W(z)=\frac{D_{\max}H}{\pi}\left[1-\cos\left(\frac{\pi z}{H}\right)\right].$$

At full insertion $z=H$, $\cos\pi=-1$ and the full-bank worth is

$$W(H)=\frac{2D_{\max}H}{\pi}.$$

The average differential worth over full insertion is $W(H)/H=2D_{\max}/\pi$. For the sine profile the peak-to-average ratio is $\pi/2$, about 1.5708. Confusing the local differential worth with the average or full-bank integral is a common ledger error: at mid-insertion the differential worth is largest even though the integral worth is only half of its full value. Units must stay consistent: pcm/cm for differential worth and pcm for integral worth.

## Stuck-rod N-1 shutdown margin

Shutdown margin compares available negative reactivity with core excess reactivity. For a synthetic bank of $N$ equal-worth rods with total worth $W$ and core excess reactivity $\rho_{\text{ex}}$, the worst single stuck-rod case removes one full rod worth $W/N$ from the available total. The N-1 available worth is $W(N-1)/N$, so the equal-worth stuck-rod shutdown margin is

$$\mathrm{SM}=\frac{N-1}{N}W-\rho_{\text{ex}}.$$

A more general ledger sums the worth of all rods except the stuck rod, but the equal-worth form is transparent and shows the N-1 sensitivity explicitly. The calculation assumes the stuck rod is fully withdrawn, uses a declared total bank worth, and ignores rod shadowing, flux redistribution, burnup-dependent worth and interactions between rods. It therefore produces a screening margin, not a licensing or operational determination. Comparing the synthetic margin with a declared teaching screen is an arithmetic exercise; the screen is not a regulatory limit and passing it does not authorize operation.

## Defense-in-depth evidence mapping

Defense-in-depth reasoning expects more than one independent layer of protection and evidence. In this capstone, the evidence table maps each input or derived quantity to one of four classes: `calculated`, `declared`, `assumed` or `unidentified`. The table also records what each entry can and cannot support. The aim is to make hidden assumptions visible before a reviewer mistakes a model-consistent number for measured or licensed evidence.

| Ledger entry | Synthetic value | Evidence class | Defense-in-depth role and boundary |
|---|---:|---|---|
| Core excess reactivity | 2500 pcm | declared | Scenario state supplied to the study; not measured in-core data. |
| Sinusoidal differential-worth shape | Dmax = 6.0 pcm/cm, H = 200 cm | assumed | Screening profile not measured in the core geometry; drives all integral worth. |
| Full-bank integral worth | 763.94 pcm | calculated | Follows from the assumed profile; inherits the shape assumption. |
| Equal-rod count and total worth | N = 12, W = 4800 pcm | declared | Idealized equal-worth bank; does not resolve individual rod locations. |
| Stuck-rod N-1 available worth | 4400 pcm | calculated | Removes one equal rod worth; omits shadowing and flux redistribution. |
| Stuck-rod shutdown margin | 1900 pcm | calculated | Synthetic arithmetic screen compared with a 1200 pcm teaching threshold. |
| Rod interaction and shadowing | not modeled | unidentified | Omitted effect that could change local and integral worth. |
| Independent shutdown systems and procedures | outside model | excluded | No operational procedure, system independence or licensing claim is evaluated. |

The table separates arithmetic from provenance. A calculated quantity can still rest on an assumed profile, and a declared quantity is not a measurement. Defense-in-depth evidence requires independent channels; a single calculated margin is one bounded layer and cannot certify that other layers are independent or adequate. The capstone asks learners to state this boundary explicitly rather than turning a synthetic table into a safety argument.

## Derivation

The integral-worth relation follows directly from the definition of differential worth as the derivative of reactivity with respect to insertion: $dW/dz=D(z)$. Integrating $D_{\max}\sin(\pi z/H)$ from zero to $z$ gives $(D_{\max}H/\pi)[1-\cos(\pi z/H)]$, and evaluating at $z=H$ gives $2D_{\max}H/\pi$. Dividing the full-bank worth by $H$ gives the average differential worth $2D_{\max}/\pi$, so the peak-to-average ratio is $D_{\max}/(2D_{\max}/\pi)=\pi/2$. For the N-1 margin, total bank worth is allocated equally among $N$ rods; if one rod is unavailable, the remaining worth is $W-W/N$. Subtracting the declared excess reactivity gives the shutdown margin. Each derivation is algebraic; the evidence classification comes from provenance, not from the arithmetic.

## Fully worked example

Take synthetic constants $D_{\max}=6.0$ pcm/cm and $H=200$ cm. At insertion $z=50$ cm the differential worth is

$$D(50)=6.0\sin\left(\frac{\pi}{4}\right)=4.24264\ \text{pcm/cm}.$$

The integral worth at the same insertion is

$$W(50)=\frac{6.0\times200}{\pi}\left(1-\cos\frac{\pi}{4}\right)=111.87697\ \text{pcm}.$$

At half insertion $z=100$ cm, $W(100)=(6.0\times200)/\pi=381.97186$ pcm. At full insertion the bank worth is

$$W(H)=\frac{2\times6.0\times200}{\pi}=763.94373\ \text{pcm}.$$

The average differential worth over full insertion is $763.94373/200=3.81972$ pcm/cm, and the peak-to-average ratio is $6.0/3.81972=1.5708$, consistent with $\pi/2$.

For the shutdown margin, use a synthetic bank with $N=12$ equal rods, total worth $W=4800$ pcm and excess reactivity $\rho_{\text{ex}}=2500$ pcm. One stuck rod removes $4800/12=400$ pcm, leaving $4800\times11/12=4400$ pcm. The N-1 shutdown margin is

$$\mathrm{SM}=\frac{11}{12}\times4800-2500=1900\ \text{pcm}.$$

Against a declared teaching screen of at least 1200 pcm, the synthetic margin is 700 pcm. In the evidence table the 1900 pcm margin is calculated, the 2500 pcm excess is declared, the sinusoidal profile is assumed, and rod shadowing is unidentified or omitted. The table records these classes instead of presenting the margin as a licensed or operational result.

## Limits and review questions

The sinusoidal differential-worth profile is a declared screening shape. It does not resolve local flux, burnup, xenon, control-rod grouping, strong absorber interactions or rod-shadowing effects. The equal-worth N-1 calculation removes one full rod worth and assumes the worst rod is stuck fully withdrawn without modeling spatial redistribution. The 1200 pcm teaching screen is arbitrary and is not a regulatory or licensed limit.

A reviewer should ask whether the differential curve is measured or assumed, whether integral and differential units are kept distinct, whether the N-1 loss is subtracted before excess reactivity, and whether every table row has an evidence class and explicit boundary. The report must not turn the arithmetic into an operational procedure, a safety determination or a release claim. The capstone uses this reading to practice bounded shutdown-margin accounting and transparent defense-in-depth evidence mapping only.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-nrc-reactor-concepts` — NRC Students — Nuclear Reactor Concepts, U.S. Nuclear Regulatory Commission. https://www.nrc.gov/reading-rm/basic-ref/students.html
- `nsic-doe-reactor-theory-v2` — DOE Fundamentals Handbook — Nuclear Physics and Reactor Theory, Volume 2, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL2.pdf
- `nsic-iaea-nuclear-energy` — IAEA — What is Nuclear Energy? The Fundamentals of Nuclear Power, International Atomic Energy Agency. https://www.iaea.org/newscenter/news/what-is-nuclear-energy-the-fundamentals-of-nuclear-power
