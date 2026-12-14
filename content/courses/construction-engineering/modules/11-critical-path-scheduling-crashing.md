# Critical-Path Scheduling (CPM), Total and Free Float, and Time–Cost Crashing

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no contractor schedule guarantee, liquidated-damages legal advice, or field dispatch order.

## 1. Activity-on-Node Networks: Forward and Backward Passes

Sequencing site grading, foundation curing, structural erection, and utility rough-in requires a directed acyclic graph (DAG) of activities $i$ with durations $d_i \ge 0$ and precedence edges $P(j) \to j$. Using **Activity-on-Node (AON)** conventions where Day 0 marks project start:

- **Forward pass (earliest possible timing):**
  $$\text{ES}_j = \max_{i \in P(j)} \text{EF}_i \quad (\text{with } \text{ES}_j = 0 \text{ if } P(j) = \varnothing), \qquad \text{EF}_j = \text{ES}_j + d_j.$$
  Total project completion duration is $T_{\text{proj}} = \max_j \text{EF}_j$.
- **Backward pass (latest allowable timing without delaying $T_{\text{proj}}$):**
  $$\text{LF}_i = \min_{k \in S(i)} \text{LS}_k \quad (\text{with } \text{LF}_i = T_{\text{proj}} \text{ if } S(i) = \varnothing), \qquad \text{LS}_i = \text{LF}_i - d_i.$$

## 2. Total Float, Free Float, and Critical-Chain Bottlenecks

Slack in a schedule network comes in two distinct forms with different coordination implications:
- **Total float ($\text{TF}_i$):** maximum delay to activity $i$ before delaying $T_{\text{proj}}$:
  $$\text{TF}_i = \text{LS}_i - \text{ES}_i = \text{LF}_i - \text{EF}_i.$$
- **Free float ($\text{FF}_i$):** maximum delay to activity $i$ before delaying the *earliest start* of any immediate successor $k \in S(i)$:
  $$\text{FF}_i = \min_{k \in S(i)} \text{ES}_k - \text{EF}_i \qquad (0 \le \text{FF}_i \le \text{TF}_i).$$

Activities with $\text{TF}_i = 0$ form the **critical path** (one or more parallel longest paths from start to finish). Notice why distinguishing $\text{TF}_i$ from $\text{FF}_i$ matters: if two sequential non-critical activities share $4\text{ days}$ of total float ($\text{TF}_A = \text{TF}_B = 4$), Activity $A$ typically has $\text{FF}_A = 0$; consuming $4\text{ days}$ on $A$ exhausts $B$'s float completely! Moreover, CPM ignores shared resource limits (e.g., one crane serving two parallel bays), which critical-chain scheduling exposes by linking resource-constrained tasks.

## 3. Linear Time–Cost Crashing and Parallel Critical Branches

Accelerating ("crashing") an activity from normal duration $d_{\text{norm},i}$ down to crash limit $d_{\text{crash},i}$ incurs additional direct cost $C_{\text{crash},i} - C_{\text{norm},i}$ at a linear **crash cost slope**:

$$s_i = \frac{C_{\text{crash},i} - C_{\text{norm},i}}{d_{\text{norm},i} - d_{\text{crash},i}} \quad [\text{\$/day or cost-unit/day}].$$

To shorten project duration $T_{\text{proj}}$ at minimum added cost:
1. Identify **all** active critical paths ($\text{TF}_i = 0$).
2. Crash the single critical activity (or *combination* of one activity per parallel critical branch) having the lowest combined crash slope $s$.
3. Stop each step as soon as either a crash limit $d_{\text{crash},i}$ is reached or a previously non-critical path becomes newly critical—never keep crashing only one branch after a parallel path ties it!

## 4. Worked Example: 6-Activity Network, Float Calculation, and Crashing

Consider a synthetic modular site sequence (`SynthCPM-11`) with 6 activities (durations in days, normal/crash costs in synthetic cost units):
- `A` (Site clearing): $d = 4$, no predecessors ($s_A = 120/\text{day}$, max crash $1\text{ day}$).
- `B` (Footing excavation): $d = 6$, pred `A` ($s_B = 90/\text{day}$, max crash $2\text{ days}$).
- `C` (Utility trench): $d = 4$, pred `A` ($s_C = 70/\text{day}$, max crash $1\text{ day}$).
- `D` (Concrete footing cure): $d = 5$, pred `B` ($s_D = 150/\text{day}$, max crash $1\text{ day}$).
- `E` (Precast crane set): $d = 3$, pred `C`, `D` ($s_E = 200/\text{day}$, max crash $1\text{ day}$).
- `F` (Envelope seal): $d = 2$, pred `E` ($s_F = 110/\text{day}$, max crash $0\text{ days}$).

1. **Forward pass:**
   - `A`: $[0, 4]$. `B`: $[4, 10]$. `C`: $[4, 8]$. `D`: $[10, 15]$.
   - `E`: $\text{ES}_E = \max(8, 15) = 15$, $\text{EF}_E = 18$. `F`: $[18, 20] \implies T_{\text{proj}} = 20\text{ days}$.
2. **Backward pass and floats:**
   - `F`: $[18, 20]$, $\text{TF} = 0$. `E`: $[15, 18]$, $\text{TF} = 0$.
   - `D`: $[10, 15]$, $\text{TF} = 0$. `B`: $[4, 10]$, $\text{TF} = 0$.
   - `C`: $\text{LF}_C = \text{LS}_E = 15$, $\text{LS}_C = 11 \implies \text{TF}_C = 11 - 4 = 7\text{ days}$, and $\text{FF}_C = \text{ES}_E - \text{EF}_C = 15 - 8 = 7\text{ days}$.
   - `A`: $\text{LF}_A = \min(4, 11) = 4$, $\text{TF}_A = 0$.
   - **Critical path:** `A -> B -> D -> E -> F` ($4 + 6 + 5 + 3 + 2 = 20\text{ days}$).
3. **Minimum-cost 2-day crash (to $18\text{ days}$):**
   - Path `A -> B -> D -> E -> F` is $20\text{ days}$; parallel path `A -> C -> E -> F` is $13\text{ days}$ (slack $7\text{ days}$).
   - Cheapest critical activity is `B` at $s_B = 90/\text{day}$ (up to $2\text{ days}$ available). Crashing `B` from $6 \to 4\text{ days}$ cuts $T_{\text{proj}}$ to $18\text{ days}$ for added cost $2 \times 90 = 180\text{ units}$, leaving `C` with $5\text{ days}$ float. Notice that crashing non-critical `C` ($s_C = 70/\text{day}$) would waste $70$ units without shortening the project by even a single day!

## 5. Model Assumptions and Non-Operational Boundaries

Deterministic CPM assumes fixed activity durations, unlimited crew/crane concurrency, and linear direct crash costs without quality or weather-delay coupling. Real scheduling requires stochastic duration modeling (PERT/Monte Carlo), resource leveling, and weather contingency buffers. All durations and cost units are synthetic educational numbers; no contract schedule, bid commitment, or procurement instruction is implied.
