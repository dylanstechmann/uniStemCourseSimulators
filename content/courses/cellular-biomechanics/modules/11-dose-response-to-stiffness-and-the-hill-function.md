# Dose–response to stiffness: the Hill function, the half-maximal stiffness and how to choose the levels

A claim that "stiffer gels increase a differentiation marker" is a statement about a relation between two numbers, and the shape of that relation matters as much as its sign. If the marker rises steeply over a narrow range of stiffness, two gels on either side of the range will show a large difference and two gels both below it will show none; if the response saturates, a still stiffer gel adds nothing. The standard summary of a graded response is the Hill function, which gives a maximal response, a half-maximal stiffness and a steepness, and it also suggests how to choose the stiffness values of an experiment. This lesson uses the Hill function to compute responses and to invert it, and to show why stiffness values should be spaced on a logarithmic scale. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the response at a given stiffness, and the stiffness for a given response, with a Hill function.
2. Interpret the maximal response, the half-maximal stiffness and the steepness, and the slope at the midpoint.
3. Evaluate how the choice of stiffness levels determines what an experiment can show.

## The Hill function

A saturating graded response $y$ to a mechanical stimulus $E > 0$ (here substrate stiffness in $\mathrm{kPa}$) is parameterized by the three-parameter **Hill function** and its exact algebraic inverse:

$$
y(E) = y_{\max}\,\frac{E^n}{\mathrm{EC}_{50}^n + E^n} = \frac{y_{\max}}{1 + (\mathrm{EC}_{50}/E)^n}, \qquad E(y) = \mathrm{EC}_{50}\left(\frac{y}{y_{\max} - y}\right)^{1/n},
$$

where $y_{\max}$ is the asymptotic maximal response ($E \to \infty$), $\mathrm{EC}_{50}$ is the half-maximal stiffness ($y(\mathrm{EC}_{50}) = y_{\max}/2$), and $n > 0$ is the Hill coefficient controlling transition steepness. Differentiating $y(E)$ with respect to $E$ gives the local sensitivity and the exact **midpoint slope**:

$$
\frac{dy}{dE} = y_{\max}\,\frac{n\,\mathrm{EC}_{50}^n\,E^{n-1}}{\left(\mathrm{EC}_{50}^n + E^n\right)^2}, \qquad \left.\frac{dy}{dE}\right|_{E = \mathrm{EC}_{50}} = \frac{n\,y_{\max}}{4\,\mathrm{EC}_{50}}.
$$

**Synthetic values:** $y_{\max} = 80\%$ marker-positive cells, $\mathrm{EC}_{50} = 10\;\mathrm{kPa}$, and $n = 2$.

| Stiffness $E$ ($\mathrm{kPa}$) | Marker-positive cells $y$ ($\%$) |
|---:|---:|
| 1 | 0.8 |
| 3 | 6.6 |
| 10 | 40.0 |
| 30 | 72.0 |
| 100 | 79.2 |

At $E = 5\;\mathrm{kPa}$ the response is $y(5) = 80 \times 25 / (100 + 25) = 16\%$ and at $E = 20\;\mathrm{kPa}$ it is $y(20) = 80 \times 400 / (100 + 400) = 64\%$, so a fourfold increase in stiffness raises the marker by $48$ percentage points. At $E = \mathrm{EC}_{50} = 10\;\mathrm{kPa}$ the response is $\mathbf{40\%}$, half of $y_{\max}$; at $E = 40\;\mathrm{kPa}$ it reaches $75.3\%$, approaching saturation. Inverting for $y = 64\%$ and computing the midpoint slope:

$$
E(64\%) = (10\;\mathrm{kPa})\left(\frac{64}{80 - 64}\right)^{1/2} = 20\;\mathrm{kPa}, \qquad \left.\frac{dy}{dE}\right|_{10\;\mathrm{kPa}} = \frac{2 \times 80\%}{4 \times 10\;\mathrm{kPa}} = 4\;\text{percentage points per kPa}.
$$

Near the midpoint, sensitivity is largest; in the baseline ($E \ll \mathrm{EC}_{50}$) and saturated ($E \gg \mathrm{EC}_{50}$) plateaus, the slope flattens toward zero.

## Choosing the stiffness levels

Writing stiffness in logarithmic coordinates $u = \ln(E / \mathrm{EC}_{50})$ converts the Hill curve into a symmetric logistic sigmoid centered at $u = 0$:

$$
y(u) = \frac{y_{\max}}{1 + e^{-n u}}, \qquad \left.\frac{dy}{d(\ln E)}\right|_{E = \mathrm{EC}_{50}} = \frac{n\,y_{\max}}{4}.
$$

In multiplicative coordinates, the dynamic range spanning $10\%$ to $90\%$ of maximal response ($y = 0.1\,y_{\max}$ to $y = 0.9\,y_{\max}$) has exact stiffness ratio

$$
\frac{E_{90}}{E_{10}} = \frac{\mathrm{EC}_{50}\,(0.9/0.1)^{1/n}}{\mathrm{EC}_{50}\,(0.1/0.9)^{1/n}} = 81^{1/n}.
$$

For $n = 2$, $80\%$ of the entire transition spans a $9$-fold stiffness ratio (from $E_{10} = \mathrm{EC}_{50}/3 \approx 3.3\;\mathrm{kPa}$ to $E_{90} = 3\,\mathrm{EC}_{50} = 30\;\mathrm{kPa}$). Because a doubling carries the same meaning at $2\;\mathrm{kPa}$ and at $20\;\mathrm{kPa}$, stiffness levels should be spaced **logarithmically**—for example $1, 3, 10, 30, 100\;\mathrm{kPa}$, which brackets $\mathrm{EC}_{50} = 10\;\mathrm{kPa}$ with two points below and two above (responses $1, 7, 40, 72, 79\%$). Linearly spaced levels such as $20, 40, 60, 80, 100\;\mathrm{kPa}$ place every point inside the saturated upper tail (responses $64, 75, 78, 79, 79\%$), falsely suggesting that stiffness has little effect even though the marker changed by $48$ points below $20\;\mathrm{kPa}$. Three levels indicate direction but poorly constrain shape; five or more logarithmically spaced levels are needed to estimate both $\mathrm{EC}_{50}$ and $n$, fitted to independent gel-level summaries rather than individual cells.

## What the curve does not show

A fitted $\mathrm{EC}_{50}$ is a property of a particular material–assay system, not an intrinsic constant of a cell type: it shifts with ligand density, gel viscoelasticity (see the rheology lesson), assay timing, and the choice of marker. If stiffness was tuned by crosslinker concentration alone, other hydrogel properties co-varied along the curve, so the Hill fit summarizes association across formulations rather than isolating stiffness causally. Separating the cause requires independently crossing stiffness against ligand density and relaxation.

## Common mistakes

- Spacing stiffness values linearly over a range spanning a decade or more.
- Reading $\mathrm{EC}_{50}$ as a sharp binary threshold where cells switch fate.
- Fitting a nonlinear curve to individual cells and reporting precision as if cells within a gel were independent.
- Extrapolating a Hill fit far beyond the tested stiffness interval.
- Assuming the curve isolates stiffness when ligand density, porosity, or viscoelasticity co-varied.
- Using too few stiffness levels to resolve $y_{\max}$, $\mathrm{EC}_{50}$, and $n$ simultaneously.

## Worked example

**Problem.** A synthetic marker follows a Hill function with $y_{\max} = 60\%$, $\mathrm{EC}_{50} = 4\;\mathrm{kPa}$, and $n = 3$. Find the response at $E = 2\;\mathrm{kPa}$ and $E = 8\;\mathrm{kPa}$, the stiffness for a response of $45\%$, and the half-maximal response.

**Step 1: responses.**

$$
y(2\;\mathrm{kPa}) = 60\%\,\frac{2^3}{4^3 + 2^3} = 60\%\,\frac{8}{72} = 6.7\%, \qquad y(8\;\mathrm{kPa}) = 60\%\,\frac{8^3}{4^3 + 8^3} = 60\%\,\frac{512}{576} = 53.3\%.
$$

**Step 2: half-maximal response.** At $E = \mathrm{EC}_{50} = 4\;\mathrm{kPa}$, $y(4) = y_{\max}/2 = 30\%$.

**Step 3: stiffness for $45\%$.**

$$
E(45\%) = (4\;\mathrm{kPa})\left(\frac{45}{60 - 45}\right)^{1/3} = 4 \times 3^{1/3}\;\mathrm{kPa} = 5.77\;\mathrm{kPa}.
$$

**Step 4: reading the result.** A fourfold stiffness increase ($2$ to $8\;\mathrm{kPa}$) drives the response from $7\%$ to $53\%$; levels placed only above $16\;\mathrm{kPa}$ would sit in the saturated plateau and miss almost the entire response.

## Limits of this lesson

All numbers are synthetic. The Hill function is an empirical description with three parameters, not a mechanism; real responses can be biphasic, time dependent and different for each marker. Nothing here is a statement about any real cell, gel or marker.
