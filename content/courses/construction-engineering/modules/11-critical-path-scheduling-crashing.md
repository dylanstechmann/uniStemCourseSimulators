# Critical-Path Scheduling (CPM), Total and Free Float, and Time–Cost Crashing

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no contractor schedule guarantee, liquidated-damages legal advice, or field dispatch order.

## 1. Activity-on-Node (AON) Passes and Float Definitions

Construction sequencing models activities $i$ with durations $d_i \ge 0$ and precedence edges $P(j) \to j$ on a directed acyclic graph (DAG) starting at Day 0. The **forward pass** computes earliest start/finish ($\text{ES}, \text{EF}$) and project duration $T_{\text{proj}} = \max_j \text{EF}_j$, while the **backward pass** computes latest finish/start ($\text{LF}, \text{LS}$) preserving $T_{\text{proj}}$:

$$\text{ES}_j = \max_{i \in P(j)} \text{EF}_i, \qquad \text{EF}_j = \text{ES}_j + d_j, \qquad \text{LF}_i = \min_{k \in S(i)} \text{LS}_k, \qquad \text{LS}_i = \text{LF}_i - d_i.$$

Schedule slack divides into **total float** (delay allowable without extending $T_{\text{proj}}$) and **free float** (delay allowable without pushing any immediate successor's earliest start):

$$\text{TF}_i = \text{LS}_i - \text{ES}_i = \text{LF}_i - \text{EF}_i, \qquad \text{FF}_i = \min_{k \in S(i)} \text{ES}_k - \text{EF}_i \qquad (0 \le \text{FF}_i \le \text{TF}_i).$$

Activities with $\text{TF}_i = 0$ compose the **critical path** (one or more parallel longest paths). Two sequential non-critical tasks can share total float while the upstream task has $\text{FF} = 0$, so delaying it consumes the downstream task's buffer entirely.

## 2. Linear Time–Cost Crashing

Compressing activity $i$ from normal duration $d_{\text{norm},i}$ toward crash limit $d_{\text{crash},i}$ adds direct cost at linear **crash slope**:

$$s_i = \frac{C_{\text{crash},i} - C_{\text{norm},i}}{d_{\text{norm},i} - d_{\text{crash},i}} \quad [\text{cost-unit/day}].$$

Minimum-cost acceleration shortens all active critical paths simultaneously using the cheapest single shared activity or cheapest parallel combination, halting each step whenever a crash bound hits or a non-critical branch ties into criticality.

## 3. First-Principles Derivation: DAG Longest-Path Recursion, Float Inequality Algebra, and Linear-Program Crashing Optimality

### 3.1 Topological Dynamic Programming and Linear-Program Duality of AON Passes

Because a valid project network contains no directed cycles, its vertices admit a topological ordering $1, 2, \dots, N$ such that every precedence edge $(i, j) \in E$ satisfies $i < j$. Define a super-source $0$ ($d_0 = 0$) and super-sink $N+1$ ($d_{N+1} = 0$). Formulate minimum project completion time as a linear program over activity start times $x_j$:

$$\min x_{N+1} \quad \text{subject to} \quad x_0 = 0, \qquad x_j - x_i \ge d_i \quad \forall (i, j) \in E.$$

Proof by induction on topological rank shows that $\text{ES}_j = \max_{i \in P(j)}(\text{ES}_i + d_i)$ is both feasible ($x_j \ge x_i + d_i$) and minimal (any feasible start time must exceed the sum of durations along every start-to-$j$ path, so $x_j \ge \max_{\mathcal{P}: 0 \to j}\sum_{u \in \mathcal{P}} d_u = \text{ES}_j$). Thus $T_{\text{proj}} = \text{ES}_{N+1}$ equals the exact longest-path length through the DAG. Symmetrically, fixing $x_{N+1} = T_{\text{proj}}$ and maximizing every start time $x_i$ subject to $x_k - x_i \ge d_i$ gives the backward-pass recursion $\text{LS}_i = \min_{k \in S(i)} \text{LS}_k - d_i$. Every critical path $\mathcal{P}^*$ achieves equality $x_j - x_i = d_i$ on every edge, corresponding to binding dual shadow prices $\lambda_{ij} > 0$ summing to unity across every critical cut.

### 3.2 Exact Total, Free, and Interfering Float Algebra

From the forward/backward bounds, any activity $i$ with $\text{EF}_i = \text{ES}_i + d_i$ and $\text{LF}_i = \text{LS}_i + d_i$ automatically satisfies $\text{LF}_i - \text{EF}_i = (\text{LS}_i + d_i) - (\text{ES}_i + d_i) = \text{LS}_i - \text{ES}_i = \text{TF}_i$. Furthermore, because every successor $k \in S(i)$ obeys $\text{ES}_k \le \text{LS}_k$ (earliest start cannot exceed latest start on a feasible schedule) and $\text{ES}_k \ge \text{EF}_i$ (forward-pass definition), taking the minimum over $k \in S(i)$ directly proves the fundamental float chain inequality:

$$0 \le \min_{k \in S(i)} \text{ES}_k - \text{EF}_i \le \min_{k \in S(i)} \text{LS}_k - \text{EF}_i \implies 0 \le \text{FF}_i \le \text{TF}_i.$$

Their difference defines **interfering float** $\text{INTF}_i = \text{TF}_i - \text{FF}_i = \text{LF}_i - \min_{k \in S(i)} \text{ES}_k \ge 0$: the exact portion of activity $i$'s total float that, if consumed, steals float from downstream successors without yet slipping $T_{\text{proj}}$. On a serial non-critical chain $X \to Y$ feeding a critical merge $Z$, $\text{TF}_X = \text{TF}_Y > 0$, $\text{FF}_X = 0$, $\text{INTF}_X = \text{TF}_X$, and $\text{FF}_Y = \text{TF}_Y$.

### 3.3 Time–Cost Linear Crashing Optimization and Convex Total-Cost Optimum

Let $y_i \in [0, u_i]$ denote days crashed on activity $i$ ($u_i = d_{\text{norm},i} - d_{\text{crash},i}$) at marginal slope $s_i > 0$. Compressing the network to target duration $T \le T_{\text{norm}}$ solves the exact linear program:

$$\min_{\mathbf{y}} \sum_{i} s_i y_i \quad \text{subject to} \quad 0 \le y_i \le u_i, \qquad \sum_{i \in \mathcal{P}_m} (d_{\text{norm},i} - y_i) \le T \quad \forall \text{ path } \mathcal{P}_m.$$

Let $\mathcal{C}(T)$ be the active critical sub-network (all paths currently achieving length $T$). Reducing $T$ by $\Delta T$ requires shortening every path in $\mathcal{C}(T)$ by $\Delta T$—mathematically equivalent to selecting a **minimum-weight vertex cut** of $\mathcal{C}(T)$ with respect to remaining crash capacities!
- When a single critical path is active, the minimum cut is simply the cheapest uncrashed critical activity $\min_{i \in \mathcal{P}^*} s_i$.
- As soon as crashing brings a parallel branch $\mathcal{P}_2$ to the same length $T$, both branches enter $\mathcal{C}(T)$, and the marginal cost slope jumps upward to the cheaper of a shared bottleneck activity or a simultaneous parallel pair:
  $$s_{\text{eff}} = \min\!\left(s_{\text{shared}},\; s_{\text{branch 1}} + s_{\text{branch 2}}\right).$$

Because each successive cut requires at least as large a slope as the previous step, minimum direct crash cost $C_{\text{dir}}(T)$ is a **convex, non-increasing, piecewise-linear** function of project duration $T$. Adding linear indirect site overhead $C_{\text{ind}}(T) = c_{\text{ind}} T$ yields total project cost $C_{\text{tot}}(T) = C_{\text{dir}}(T) + c_{\text{ind}} T$, which attains its unique global minimum at the duration $T^*$ where marginal direct crash slope $s_{\text{eff}}(T)$ crosses above daily indirect overhead $c_{\text{ind}}$!

## 4. Worked Example: 6-Activity Network, Float Audit, and Two-Stage Crashing

Evaluate synthetic sequence `SynthCPM-11` (durations in days, crash slopes in cost-units/day):
- `A` ($d = 4$, no pred, $s_A = 120$, max crash $1$); `B` ($d = 6$, pred `A`, $s_B = 90$, max crash $2$); `C` ($d = 4$, pred `A`, $s_C = 70$, max crash $1$); `D` ($d = 5$, pred `B`, $s_D = 150$, max crash $1$); `E` ($d = 3$, pred `C, D`, $s_E = 200$, max crash $1$); `F` ($d = 2$, pred `E`, $s_F = 110$, max crash $0$).

1. **Forward and backward passes:** `A` $[0,4]$, `B` $[4,10]$, `C` $[4,8]$, `D` $[10,15]$, `E` $[15,18]$, `F` $[18,20]$ give $T_{\text{proj}} = 20\text{ days}$ along critical path `A -> B -> D -> E -> F`. Non-critical `C` has $\text{LF}_C = \text{LS}_E = 15$, $\text{LS}_C = 11 \implies \text{TF}_C = \text{FF}_C = 7\text{ days}$ ($\text{INTF}_C = 0$).
2. **Minimum-cost 2-day crash ($20 \to 18\text{ days}$):** Path `A-B-D-E-F` ($20$) exceeds `A-C-E-F` ($13$) by $7\text{ days}$. Crashing cheapest critical activity `B` ($s_B = 90/\text{day}$) by $2\text{ days}$ reduces $T_{\text{proj}}$ to $18\text{ days}$ for $2 \times 90 = 180$ units while keeping `C` non-critical ($\text{TF}_C = 5$). Crashing cheaper non-critical `C` ($70/\text{day}$) would waste cost with zero duration reduction.
3. **Parallel-cut illustration:** If indirect site overhead were $c_{\text{ind}} = 135\text{ units/day}$, crashing `B` ($90 < 135$) and `A` ($120 < 135$) reduces total cost, whereas crashing `D` ($150 > 135$) raises total cost, pinning optimal duration at $T^* = 17\text{ days}$.

## 5. Quantitative Scaling & Regime Comparison Table

| CPM / Crashing Regime | Controlling Criterion | Mathematical Property | Scheduling Impact |
| --- | --- | --- | --- |
| Critical activity | $\text{TF}_i = 0$ | $\text{ES}_i = \text{LS}_i$, $\text{FF}_i = 0$ | Every day of delay slips $T_{\text{proj}}$ day-for-day |
| Independent slack | $\text{FF}_i = \text{TF}_i > 0$ | $\text{INTF}_i = 0$ | Can slip up to $\text{FF}_i$ without disturbing any successor |
| Shared chain slack | $0 = \text{FF}_i < \text{TF}_i$ | $\text{INTF}_i = \text{TF}_i$ | Slipping upstream task steals downstream crew float |
| Single critical branch | $|\mathcal{C}(T)| = 1$ | $s_{\text{eff}} = \min_{i \in \mathcal{P}^*} s_i$ | Linear direct-cost climb at cheapest active slope |
| Tied parallel critical branches | $|\mathcal{C}(T)| \ge 2$ | $s_{\text{eff}} = \min(s_{\text{shared}}, \sum s_{\text{branch}})$ | Marginal crash cost jumps discontinuously upward; $C_{\text{dir}}(T)$ is convex |

## 6. Model Breakdown & Field Confounders

Deterministic CPM and linear time–cost crashing break down under four field confounders:
1. **Merge bias in stochastic networks (PERT vs. Monte Carlo):** Where multiple near-critical random paths converge at a merge node, $\mathbb{E}[\max(X_1, X_2)] > \max(\mathbb{E}[X_1], \mathbb{E}[X_2])$, making deterministic mean-duration CPM systematically optimistic.
2. **Resource-constrained critical chains:** Classic CPM assumes infinite cranes, concrete crews, and laydown space; sharing a single crane across two "parallel" tasks serializes them and destroys nominal float.
3. **Overtime fatigue, trade stacking, and weather coupling:** Aggressive crashing crowds crews into tight work zones, causing nonlinear productivity loss, rework defects, and convex acceleration slopes rather than constant $s_i$.
4. **Non-operational boundaries:** All durations and cost units (`SynthCPM-11`) are synthetic educational numbers conferring no contract schedule, bid commitment, or liquidated-damages legal advice.
