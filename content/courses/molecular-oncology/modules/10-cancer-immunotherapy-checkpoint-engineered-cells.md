# Cancer Immunotherapy: Checkpoint Blockade & Engineered Cells

## Learning aims

Cancer immunotherapy harnesses or redirects the immune system. Two prominent strategies are checkpoint blockade, which releases inhibitory brakes on T cells, and engineered-cell therapy, which gives T cells a new specificity. This module quantifies receptor occupancy, expansion of an engineered population, and log-kill, then states the evidence boundaries that separate a pharmacodynamic calculation from a clinical claim.

## Checkpoints, engineered receptors, and response

Checkpoint receptors such as CTLA-4 and PD-1 limit T-cell activation. Blocking antibodies prevent inhibitory ligand-receptor interactions and can restore effector function in tumors that are already recognized. The effect depends on antigen presentation, pre-existing T-cell infiltration, and the local suppressive environment. A tumor with no recognizable antigen will not respond merely because a checkpoint is blocked.

Engineered-cell therapies such as CAR-T cells combine an extracellular binding domain with intracellular signaling domains. They recognize surface antigens in an HLA-independent manner and can kill through direct contact. Expansion after infusion is part of the therapy: the infused dose is small compared with the peak population, and persistence is associated with durable responses in some settings. Toxicity, including cytokine release and neurologic effects, is a separate clinical domain and is outside the arithmetic here.

Response is not the same as benefit. A tumor-volume response can occur without an overall survival benefit, and a survival benefit can occur with modest shrinkage. Single-arm response rates cannot establish comparative efficacy. These distinctions are not arithmetic, but they determine which arithmetic is worth doing.

## Derivation: occupancy, expansion, and log-kill

For a ligand $L$ binding a receptor with dissociation constant $K_d$, fractional occupancy at equilibrium is

$$
\theta = \frac{L}{K_d + L}.
$$

With $L = 10$ nanomolar and $K_d = 2.5$ nanomolar, occupancy is $10/(2.5+10) = 0.80$, or 80.0 percent. The relation assumes a single binding site and no cooperative interactions.

Expansion fold is the ratio of peak to infused cell number:

$$
\text{fold} = \frac{N_{\mathrm{peak}}}{N_{\mathrm{infused}}}.
$$

Infusing 0.01 billion cells and observing 1.0 billion at peak gives a 100-fold expansion. The fold is a summary of a dynamic process; it does not by itself indicate persistence, function, or safety.

Log-kill describes the fraction surviving a treatment that reduces the population by a stated number of logs. A $k$-log reduction leaves

$$
S = 10^{-k}.
$$

A 2.5-log reduction leaves $S = 10^{-2.5} = 0.003162$, or 0.3162 percent. The log scale is useful because successive logs correspond to equal fractional reductions: each log kills 90 percent of the remaining population.

## Fully worked example

A synthetic receptor binds its ligand at 10 nanomolar with a dissociation constant of 2.5 nanomolar, giving 80.0 percent occupancy. If the ligand concentration falls to 2.5 nanomolar, occupancy falls to 50.0 percent; if it rises to 40 nanomolar, occupancy rises to 94.12 percent. The curve saturates, so further increases above 40 nanomolar produce diminishing gains.

An engineered population expands from 0.01 billion to 1.0 billion cells, a 100-fold expansion. If the peak is only 0.2 billion, the fold is 20. If the peak is 2.0 billion, the fold is 200. The fold is sensitive to the timing of the peak measurement, which is why protocols specify a sampling schedule.

A 2.5-log kill leaves 0.003162 of the population. A 1-log kill leaves 0.10, a 2-log kill leaves 0.010, and a 3-log kill leaves 0.001. The difference between a 2-log and a 3-log effect is a tenfold change in the surviving fraction, which is large in absolute terms when the starting population is a billion cells.

## Model limits and scope

Occupancy assumes equilibrium and a single binding site. Expansion fold depends on sampling time and on the relationship between the measured compartment and the tumor. Log-kill assumes a homogeneous population and a constant fractional kill, which fails when resistance or antigen loss is present. None of these calculations establishes clinical benefit, and none predicts toxicity.

All values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No cellular therapy protocol, infusion schedule, or toxicity management plan is included.
