# Chapter 24: Network Scheduling with PERT, CPM, Critical Path Analysis, and Float

**Syllabus Module:** Module V — Software Project Management (`5.6 PERT and CPM`, `5.4 Project Scheduling`)  
**Primary College Source:** `Day_22_PERT_CPM_Critical_Path_and_Schedule_Estimation_Student_Book.pdf` (Pages 1–5)  
**Related CaterPro Deliverables:** [03_Project_Plan_and_Schedule.md](../01_project_deliverables/03_Project_Plan_and_Schedule.md) | [CPM_Schedule_and_WBS.xlsx](../01_project_deliverables/tables/CPM_Schedule_and_WBS.xlsx) | [08_cpm_network_diagram.dot](../01_project_deliverables/diagrams/08_cpm_network_diagram.dot) | [08_cpm_network_diagram.svg](../01_project_deliverables/diagrams/08_cpm_network_diagram.svg)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:

1. Explain why **dependency network scheduling** is necessary alongside Gantt charts and distinguish **CPM** from **PERT**.
2. Construct an **Activity-on-Node (AON)** dependency network from a predecessor table.
3. Perform exact **Forward Pass** (`ES`, `EF`) and **Backward Pass** (`LS`, `LF`) calculations using the $t = 0$ convention.
4. Compute **Total Float** (`LS − ES = LF − EF`) and **Free Float**, identify **critical activities**, enumerate **all critical paths** (including tied dual critical paths), and determine the **minimum project duration**.
5. Calculate **PERT three-point expected duration ($T_E$)**, **variance ($\sigma^2$)**, and **standard deviation ($\sigma$)** when activity durations are uncertain.
6. Evaluate schedule compression options (**Crashing** vs. **Fast-Tracking**) and prove mathematically why non-critical compression or single-branch crashing fails on CaterPro's dual-critical-path network.

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **WBS, Activities, Dependencies & Gantt Charts** ([Chapter 23](23_project_management_wbs_and_gantt.md)): How deliverables decompose into scheduled tasks with predecessors and milestone gates.
- **Effort vs. Elapsed Duration** ([Chapter 23](23_project_management_wbs_and_gantt.md)): Why parallel activities run concurrently only when distinct resources exist.

---

## 3. Absolute Beginner Explanation & Real-World Analogy

*(Level 1: Absolute Beginner)*

Imagine cooking a special dinner for guests with three dishes that must all reach the dining table hot at the exact same moment:

- **Path 1 — Slow-Simmered Curry:** Chopping veggies (`10 min`) → Simmering curry (`40 min`) = **50 minutes**.
- **Path 2 — Steamed Rice:** Washing rice (`5 min`) → Steaming rice (`20 min`) = **25 minutes**.
- **Path 3 — Cucumber Salad:** Slicing salad (`10 min`) = **10 minutes**.

Now ask three common-sense questions:
1. **What is the absolute fastest you can serve dinner?** Not `50 + 25 + 10 = 85 minutes` (because the stove and cutting board work in parallel!), and NOT `10 minutes` (salad finishes early, yet nobody eats raw curry!). The **minimum dinner time is 50 minutes**—determined by the **longest dependency chain** (Path 1).
2. **Which task has ZERO margin for error?** If you burn 5 extra minutes while chopping curry veggies, dinner goes out 5 minutes late (**Critical Path**).
3. **Which task has spare waiting time (`Float`)?** You have **25 minutes of slack** on rice and **40 minutes of slack** on salad—as long as you slice salad before Minute 40, dinner still hits the table at Minute 50! And notice something vital: **hiring a super-fast sous-chef to chop salad in 2 minutes instead of 10 will NOT serve dinner any faster**, because everyone is still waiting on the 50-minute curry!

That intuitive dinner rule is the entire secret of **CPM (Critical Path Method)**! And when you don't know *exactly* how long the curry takes (maybe 30 minutes if onions brown fast, 40 minutes normally, 62 minutes if the stove gas runs low), combining three estimates to measure uncertainty is **PERT**.

---

## 4. Technical Definitions & Core Problem Solved

*(Level 2: Foundational Definitions)*

- **CPM — Critical Path Method (Day 22 §1, p. 1):** Network scheduling technique using single, reasonably known activity durations and dependencies to compute earliest/latest times, float, and the critical path.
- **PERT — Program Evaluation and Review Technique (Day 22 §1, p. 1):** Network scheduling technique using three estimates (**Optimistic $O$, Most Likely $M$, Pessimistic $P$**) to handle duration uncertainty.
- **Activity / Predecessor / Successor (Day 22 §2, p. 1):** A defined piece of work with a duration (`Activity`), a task that must finish before it begins (`Predecessor`), and a task that follows it (`Successor`).
- **Earliest Start (`ES`) & Earliest Finish (`EF`):** The earliest time an activity can start given its predecessors (`ES`), and `ES + Duration` (`EF`).
- **Latest Start (`LS`) & Latest Finish (`LF`):** The latest time an activity can start (`LS`) or finish (`LF`) *without delaying the overall project finish date*.
- **Total Float / Slack (`TF`):** The amount of time an activity can be delayed from its earliest start without delaying the **final project finish date** ($TF = LS - ES = LF - EF$).
- **Free Float (`FF`) (`[Supplementary SE Standard]`):** The amount of time an activity can slip *without delaying the Earliest Start (`ES`) of any immediate successor* ($FF_i = \min_{s \in \text{Succ}(i)}(ES_s) - EF_i$).
- **Critical Path (Day 22 §2, p. 1):** The **longest-duration dependency path** through the project network; it determines the shortest possible project duration under the network's assumptions. Every activity on a critical path has `Total Float = 0`.
- **Crashing (Day 22 §9, p. 4):** Attempting to shorten project duration by adding resources or spending extra money on selected activities.
- **Fast-Tracking (Day 22 §9, p. 4):** Overlapping activities that were originally planned sequentially, accepting higher coordination and rework risk.

### What Core Problem Do PERT & CPM Solve?
Without network analysis:
1. Managers naively add all task durations (`55 days` in CaterPro!) or guess timelines without spotting which parallel branch dictates the finish date.
2. Teams spend overtime speeding up non-critical tasks (zero effect on launch!) while ignoring a seemingly minor non-technical task (like `Master Data B`) sitting directly on the critical path.

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles

*(Level 3: Engineering Mechanics)*

### 5.1 Why the Longest Path Determines the *Minimum* Project Duration
Students often get confused here: *"Wait—if we want to finish ASAP, why is the critical path the LONGEST path instead of the shortest path?"*
Think carefully:
- A project is **only finished when ALL parallel branches finish and converge**.
- Suppose Branch 1 takes `18 days` and parallel Branch 2 takes `17 days`. After `17 days`, Branch 2 is done—yet Integration Testing **cannot start** because Branch 1 still needs Day 18!
- Therefore, the **longest dependency-constrained chain** sets the earliest time every branch has finished. You can never finish sooner than your slowest required path unless you alter durations or dependencies.

### 5.2 The Two-Pass Algorithm (`t = 0` Convention, Day 22 §4–5, pp. 2–3)

Using Day 22's **0-indexed working-day convention** (time `0` = start of Working Day 1; an activity starting at `0` for `5 days` finishes at `5` = end of Day 5, so its dependent starts at `5` = start of Day 6):

1. **Forward Pass (Left → Right, finds Minimum Project Duration & `ES`/`EF`):**
   - If an activity has no predecessors: $ES_i = 0$.
   - If an activity has predecessors: wait for the **SLOWEST** immediate predecessor (**`MAX`** rule!):
     $$ES_i = \max_{p \in \text{Pred}(i)} (EF_p)$$
   - Finish time:
     $$EF_i = ES_i + D_i$$
   - Project Duration $T_{\text{project}} = \max_{\text{all } i}(EF_i)$.

2. **Backward Pass (Right → Left, finds `LS`/`LF` without delaying $T_{\text{project}}$):**
   - For terminal activities (no successors): set $LF_i = T_{\text{project}}$.
   - For activities with successors: you must finish early enough for the **MOST URGENT** successor (**`MIN`** rule!):
     $$LF_i = \min_{s \in \text{Succ}(i)} (LS_s)$$
   - Latest Start:
     $$LS_i = LF_i - D_i$$

3. **Why Forward Uses `MAX` and Backward Uses `MIN`:**
   - Going forward, a downstream activity (`Testing G`) needs **all** inputs (`C`, `E`, `F`), so it is blocked until the **latest (`max`)** input arrives.
   - Going backward, an upstream activity (`A`) feeds multiple downstream branches (`B` and `D`); if `B` must start by `LS = 5` and `D` must start by `LS = 5` (or say `7`), `A` must finish by the **earliest (`min`)** deadline so *no* successor gets delayed!

### 5.3 Tied (Multiple) Critical Paths & Near-Critical Risk
Just as Day 22's Classroom Activity (p. 4) produces two tied 14-day critical paths (`A-B-D-F-G` and `A-C-E-F-G`), real projects can have **multiple simultaneous critical paths**. When two parallel paths tie for maximum length:
- **Zero float spreads across both branches**—double the schedule risk!
- Compressing one critical branch **does not shorten the project by even 1 day** unless the tied parallel critical branch is compressed too.

---

## 6. Mathematical Formulas & Step-by-Step Worked Examples

### 6.1 Summary of All CPM & PERT Formulas

| Formula | Equation | Source |
|---|---|---|
| **Forward Pass** | $ES_i = \max_{p \in \text{Pred}(i)}(EF_p)$ (or $0$); $\quad EF_i = ES_i + D_i$ | `[College-Sourced — Day 22 §4, p. 2]` |
| **Backward Pass** | $LF_i = \min_{s \in \text{Succ}(i)}(LS_s)$ (or $T_{\text{project}}$); $\quad LS_i = LF_i - D_i$ | `[College-Sourced — Day 22 §5, p. 2]` |
| **Total Float** | $TF_i = LS_i - ES_i = LF_i - EF_i$ | `[College-Sourced — Day 22 §6, p. 3]` |
| **Free Float** | $FF_i = \min_{s \in \text{Succ}(i)}(ES_s) - EF_i$ | `[Supplementary SE Standard]` |
| **PERT Expected Duration** | $T_E = \dfrac{O + 4M + P}{6}$ *(Beta-weighted mean)* | `[College-Sourced — Day 22 §7, p. 3]` |
| **PERT Standard Deviation & Variance** | $\sigma = \dfrac{P - O}{6}; \qquad \text{Variance } (\sigma^2) = \left(\dfrac{P - O}{6}\right)^2$ | `[College-Sourced — Day 22 §7, p. 3]` |
| **PERT Path Variance** | $\sigma_{\text{path}}^2 = \sum_{i \in \text{CP}} \sigma_i^2; \qquad Z = \dfrac{T_{\text{target}} - \sum T_{E,\text{CP}}}{\sqrt{\sigma_{\text{path}}^2}}$ | `[Supplementary SE Standard]` |

### 6.2 Worked PERT Three-Point Example (Day 22 §7, p. 3)
A UML design task has: Optimistic $O = 2\text{ days}$, Most Likely $M = 4\text{ days}$, Pessimistic $P = 8\text{ days}$.
- **Expected Duration:**
  $$T_E = \frac{O + 4M + P}{6} = \frac{2 + (4 \times 4) + 8}{6} = \frac{2 + 16 + 8}{6} = \frac{26}{6} \approx \mathbf{4.33\text{ days}}$$
- **Variance & Standard Deviation:**
  $$\sigma^2 = \left(\frac{P - O}{6}\right)^2 = \left(\frac{8 - 2}{6}\right)^2 = (1)^2 = \mathbf{1\text{ day}^2}, \qquad \sigma = \mathbf{1\text{ day}}$$
*(Notice how $T_E = 4.33 > M = 4.0$ because the pessimistic tail $8$ pulls the weighted average right—capturing asymmetric schedule risk!)*

### 6.3 Complete Step-by-Step CPM Solution for CaterPro (Case Study 130 Fixed Data)

#### Given Fixed Table (`SWE PS 1.png`)
| ID | Activity | Duration ($D$) | Immediate Predecessor(s) |
|---|---|---:|---|
| **A** | Requirements | 5 days | None |
| **B** | Price and menu master data | 8 days | A |
| **C** | Quotation module | 10 days | B |
| **D** | Booking and capacity module | 12 days | A |
| **E** | Payment tracking | 6 days | D |
| **F** | Event checklist | 5 days | D |
| **G** | Testing | 6 days | C, E, F |
| **H** | Staff training | 3 days | G |

#### Step 1: Forward Pass (`ES` and `EF`)
- **A ($D=5$):** No predecessors $\Rightarrow ES_A = 0$, $EF_A = 0 + 5 = \mathbf{5}$.
- **B ($D=8$):** Predecessor A ($EF_A = 5$) $\Rightarrow ES_B = 5$, $EF_B = 5 + 8 = \mathbf{13}$.
- **D ($D=12$):** Predecessor A ($EF_A = 5$) $\Rightarrow ES_D = 5$, $EF_D = 5 + 12 = \mathbf{17}$.
- **C ($D=10$):** Predecessor B ($EF_B = 13$) $\Rightarrow ES_C = 13$, $EF_C = 13 + 10 = \mathbf{23}$.
- **E ($D=6$):** Predecessor D ($EF_D = 17$) $\Rightarrow ES_E = 17$, $EF_E = 17 + 6 = \mathbf{23}$.
- **F ($D=5$):** Predecessor D ($EF_D = 17$) $\Rightarrow ES_F = 17$, $EF_F = 17 + 5 = \mathbf{22}$.
- **G ($D=6$):** Predecessors C ($23$), E ($23$), F ($22$) $\Rightarrow ES_G = \max(23, 23, 22) = \mathbf{23}$, $EF_G = 23 + 6 = \mathbf{29}$.
- **H ($D=3$):** Predecessor G ($EF_G = 29$) $\Rightarrow ES_H = 29$, $EF_H = 29 + 3 = \mathbf{32}$.
- **Minimum Total Project Duration = `32 working days`.**

#### Step 2: Backward Pass (`LF` and `LS`)
- **H ($D=3$):** Terminal node $\Rightarrow LF_H = 32$, $LS_H = 32 - 3 = \mathbf{29}$.
- **G ($D=6$):** Successor H ($LS_H = 29$) $\Rightarrow LF_G = 29$, $LS_G = 29 - 6 = \mathbf{23}$.
- **C ($D=10$):** Successor G ($LS_G = 23$) $\Rightarrow LF_C = 23$, $LS_C = 23 - 10 = \mathbf{13}$.
- **E ($D=6$):** Successor G ($LS_G = 23$) $\Rightarrow LF_E = 23$, $LS_E = 23 - 6 = \mathbf{17}$.
- **F ($D=5$):** Successor G ($LS_G = 23$) $\Rightarrow LF_F = 23$, $LS_F = 23 - 5 = \mathbf{18}$.
- **B ($D=8$):** Successor C ($LS_C = 13$) $\Rightarrow LF_B = 13$, $LS_B = 13 - 8 = \mathbf{5}$.
- **D ($D=12$):** Successors E ($LS_E = 17$), F ($LS_F = 18$) $\Rightarrow LF_D = \min(17, 18) = \mathbf{17}$, $LS_D = 17 - 12 = \mathbf{5}$.
- **A ($D=5$):** Successors B ($LS_B = 5$), D ($LS_D = 5$) $\Rightarrow LF_A = \min(5, 5) = \mathbf{5}$, $LS_A = 5 - 5 = \mathbf{0}$.

#### Step 3: Total Float, Free Float & Complete CPM Table
| ID | Activity | Dur | ES | EF | LS | LF | Total Float ($LS - ES$) | Free Float ($\min ES_{\text{succ}} - EF$) | Critical? |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **A** | Requirements | 5 | 0 | 5 | 0 | 5 | **0** | 0 | **YES** |
| **B** | Price & menu master data | 8 | 5 | 13 | 5 | 13 | **0** | 0 | **YES** |
| **C** | Quotation module | 10 | 13 | 23 | 13 | 23 | **0** | 0 | **YES** |
| **D** | Booking & capacity module | 12 | 5 | 17 | 5 | 17 | **0** | 0 | **YES** |
| **E** | Payment tracking | 6 | 17 | 23 | 17 | 23 | **0** | 0 | **YES** |
| **F** | Event checklist | 5 | 17 | 22 | 18 | 23 | **1 day** | **1 day** | **NO** |
| **G** | Testing | 6 | 23 | 29 | 23 | 29 | **0** | 0 | **YES** |
| **H** | Staff training | 3 | 29 | 32 | 29 | 32 | **0** | 0 | **YES** |

#### Step 4: Enumerate All Paths & Identify Dual Critical Paths
1. **Path 1 (`CP-1` — Master-Data & Quotation Track):** `A → B → C → G → H` $= 5 + 8 + 10 + 6 + 3 = \mathbf{32\text{ days}}$ → **CRITICAL PATH 1**.
2. **Path 2 (`CP-2` — Booking & Payment Track):** `A → D → E → G → H` $= 5 + 12 + 6 + 6 + 3 = \mathbf{32\text{ days}}$ → **CRITICAL PATH 2**.
3. **Path 3 (`Non-Critical` — Checklist Track):** `A → D → F → G → H` $= 5 + 12 + 5 + 6 + 3 = \mathbf{31\text{ days}}$ → **Non-Critical** (`Total Float = 1 day`, `Free Float = 1 day` on Activity `F`).

![CaterPro CPM Activity-on-Node Network Diagram](../01_project_deliverables/diagrams/08_cpm_network_diagram.svg)

---

## 7. Practical Examples

### 7.1 General Non-CaterPro Example (Home Renovation)
Suppose Foundation (`4d`) leads in parallel to Electrical Wiring (`6d`) and Plumbing (`3d`), both feeding Plaster & Painting (`5d`).
- Electrical track: $4 + 6 + 5 = \mathbf{15\text{ days}}$ (Critical).
- Plumbing track: $4 + 3 + 5 = \mathbf{12\text{ days}}$ (Plumbing has `3 days` of float).
- Crashing Plumbing from `3d` to `1d` wastes money because Plastering still waits for Electrical at Day 10!

### 7.2 College Note Running Example: CEMS (Day 22 pp. 2–4)
Day 22 works through **two** CEMS examples that teach critical lessons:
1. **Main CEMS Example (pp. 2–3):** 8 activities (`A=3, B=2, C=4, D=5, E=2, F=3, G=2, H=1`). Both `C` (Event catalogue, 4d) and `D` (Registration, 5d) run in parallel after `B`. Because `E` waits on `max(9, 10) = 10`, the critical path is **`A → B → D → E → F → G → H` = 18 working days**, leaving `Activity C` with **1 working day of Total Float**.
2. **Classroom Activity (p. 4):** `A=2`, parallel `B(3)→D(4)` (=7) and `C(2)→E(5)` (=7), then `F(2)→G(3)`. Both `A–B–D–F–G` (`14 days`) and `A–C–E–F–G` (`14 days`) tie as **dual critical paths**—exact structural cousin of CaterPro!

### 7.3 Direct CaterPro Case Study 130 Application
*(From [03_Project_Plan_and_Schedule.md](../01_project_deliverables/03_Project_Plan_and_Schedule.md) §5 & §8)*
1. **Why Master Data (`B`) Appears Directly on a Critical Path (`SWE PS 2.png` Outcome):** `B` (`8d`) feeds `C` (`10d`), creating an `18-day` branch (`B→C`) that equals `D (12d) + E (6d) = 18d`. Thus **7 out of 8 activities (`A, B, C, D, E, G, H`) have zero float**! If the Catering Owner takes 10 days instead of 8 days to finalize menu prices, `M1` slips from Day 13 to Day 15, pushing `C`, `G`, and `System Live (H)` to Day 34!
2. **Illustrative PERT Sensitivity Check on CaterPro Activity `B` *(Pedagogical illustration — CPM baseline stays 8d)*:** Suppose the PM worries scattered spreadsheets could turn `B` into `O = 6d, M = 8d, P = 16d`. Then $T_E = \frac{6 + 32 + 16}{6} = \mathbf{9.0\text{ days}}$ and $\sigma = \frac{16 - 6}{6} = \mathbf{1.67\text{ days}}$ ($\sigma^2 = 2.78\text{ days}^2$)—warning the team mathematically that `B` leans risky (`Risk R-01`), motivating early menu collection during Activity `A`!
3. **Crashing & Fast-Tracking Analysis on CaterPro (`Day 22 §9, p. 4`):**
   - *Crashing `F (Event checklist)`* from 5d to 2d saves **0 days** (non-critical).
   - *Crashing `C (Quotation)`* alone from 10d to 8d saves **0 days** because `CP-2` (`A→D→E→G→H`) stays **32 days**! To shorten CaterPro from 32d to 30d by crashing middle branches, you must compress *both* `CP-1` (`B` or `C`) **and** `CP-2` (`D` or `E`) by 2 days each—or compress shared trunk activities (`A`, `G`, or `H`).
   - *Fast-tracking `C (Quotation)`* to start on Day 6 alongside `B (Master Data)` risks building the quote calculator against conflicting unverified spreadsheets (`ISS-04`), creating heavy rework.

---

## 8. Comparisons, Advantages & Limitations

### 8.1 CPM vs. PERT (Day 22 §1 & §8, pp. 1, 3–4)
| Dimension | CPM (Critical Path Method) | PERT (Program Evaluation & Review Technique) |
|---|---|---|
| **Duration Input** | Single deterministic estimate per activity | Three probabilistic estimates: Optimistic ($O$), Most Likely ($M$), Pessimistic ($P$) |
| **Primary Emphasis** | Critical path, float/slack, schedule control, cost-time crashing | Expected duration ($T_E$), variance ($\sigma^2$), uncertainty analysis |
| **Best Suited To** | Projects with stable, repeatable tasks (e.g., CaterPro fixed baseline) | Novel/R&D tasks with significant estimation uncertainty |
| **Shared Core** | Both build dependency networks and compute critical paths | Both build dependency networks and compute critical paths |

### 8.2 Total Float vs. Free Float (`[Supplementary SE Standard]`)
- **Total Float ($TF$):** Slippage allowed without delaying the **entire project finish date** ($LS - ES$). Note: if two sequential non-critical activities share `3 days` of Total Float along one sub-path, consuming `3 days` on the first task steals all `3 days` from the second!
- **Free Float ($FF$):** Slippage allowed without delaying **the `ES` of any immediate successor** ($\min ES_{\text{succ}} - EF$). In CaterPro, Activity `F` sits alone between `D` (`EF=17`) and `G` (`ES=23`), so $TF_F = 1\text{ day}$ and $FF_F = 23 - 22 = 1\text{ day}$.

### 8.3 Limitations of PERT/CPM (Day 22 §1 & §7)
- Assumes unlimited or pre-assigned resources—if Developer 1 is assigned to both `C` and `D`, pure CPM won't catch the conflict unless resource-leveled (`ASM-09`).
- PERT's single-critical-path variance ignores **merge bias** (when two near-critical paths converge at `G`, the chance that *at least one* slips is higher than either path alone!).
- Critical paths are **dynamic**—once durations slip or change, the critical path can jump to a different branch.

---

## 9. Common Misconceptions & Examination Mistakes

1. **Mistake 1: Using `MIN` on the Forward Pass or `MAX` on the Backward Pass.**
   - *Correction:* Always memorize: **Forward = `MAX`** (wait for all inputs to finish) and **Backward = `MIN`** (meet the earliest deadline required by any successor).
2. **Mistake 2: Reporting ONLY ONE critical path when two paths tie for the maximum duration.**
   - *Correction:* In CaterPro, `A→B→C→G→H` (32d) **and** `A→D→E→G→H` (32d) are **both** critical paths! Naming only one loses marks in `SWE PS 1.png` and Day 22 §10 exams.
3. **Mistake 3: Forgetting that the Critical Path is the *longest* path, NOT the shortest path.**
   - *Correction:* Total duration (`32d`) equals the longest path because all parallel branches must complete before `Testing (G)` can integrate them.
4. **Mistake 4: Calculating PERT Variance as $(P - O) / 6$ without squaring it.**
   - *Correction:* $\frac{P - O}{6}$ is **Standard Deviation ($\sigma$)** (`days`); **Variance ($\sigma^2$)** is $\left(\frac{P - O}{6}\right)^2$ (`days²`)! Always write units clearly (Day 22 p. 3).
5. **Mistake 5: Mixing up 1-based and 0-based start/end indices mid-table.**
   - *Correction:* Day 22 strictly uses `ES = 0`, `EF = ES + D`. Never start at `ES = 1` and compute `EF = 1 + 5 = 6` unless explicitly following a 1-indexed inclusive convention (`EF = ES + D - 1`).

---

## 10. Engineering-Level Insights & Judgement

*(Level 5: Professional Engineering Judgement)*

1. **Why Dual Critical Paths Are Dangerous at Convergent Gates (`M2`):** In CaterPro, 7 of 8 tasks have `TF = 0`, and **two** independent 18-day chains (`B→C` and `D→E`) converge simultaneously at `Testing (G)` on Day 23. Even if each branch independently has an 80% chance of finishing by Day 23, the probability that *both* hit Day 23 on time is roughly $0.8 \times 0.8 = 64\%$! That is why Risk `R-01` (Master Data) and `R-06` (Testing Compression) demand proactive monitoring (`Day 8` red-flag check).
2. **Protect Activity `F`'s 1-Day Float as Contingency, Not Relaxation:** Even though `Event Checklist (F)` has `1 day` of Total and Free Float, letting `F` slip to Day 23 creates a **third tied critical path**, leaving zero breathing room before `G`.
3. **Why Crashing Usually Costs More Than Expected (Brooks' Law Context):** Adding an extra developer to `Booking & Capacity (D)` at Day 12 forces onboarding overhead onto Developer 2, potentially slowing `D` down instead of accelerating it.

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Day 30 4-Part Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Limitation**)*

### Q1. "Suppose I allocate two overtime programmers to Activity F (`Event Checklist`) and finish it in 2 days instead of 5. Does CaterPro go live in 29 days?"
1. **Define:** **Total Float** is the slack an activity has without delaying the project finish date; **Critical Path** is the longest dependency chain with zero float.
2. **Explain How:** Shortening a non-critical activity only increases its own float—the downstream convergence node remains blocked by whichever parallel critical path arrives latest (`ES = max(EF of predecessors)`).
3. **Apply to CaterPro:** In CaterPro, `F` (`D=5`, `EF=22`) already finishes 1 day *before* `Testing (G)` can start (`ES_G = 23`), because both `C (Quotation)` and `E (Payment)` finish at Day 23. Reducing `F` from 5d to 2d changes `EF_F` from 22 to 19, giving `F` 4 days of float, while `ES_G = max(23, 23, 19)` stays **23** and `EF_H` stays **32 working days**.
4. **Justify / Limitation:** Even crashing `C` alone wouldn't shorten CaterPro unless `E` (or `D`) is simultaneously crashed, because `CP-1` (`A→B→C→G→H`) and `CP-2` (`A→D→E→G→H`) tie at 32 days.

### Q2. "Why is `Price and menu master data (B)` on your Critical Path even though no code is written in Activity B?"
1. **Define:** A **dependency network** models *all* required project work (WBS 100% rule), regardless of whether an activity is coding, data compilation, or training.
2. **Explain How:** When an upstream non-coding deliverable is a strict Finish-to-Start predecessor of downstream software build modules, its duration flows directly through the Forward Pass.
3. **Apply to CaterPro:** Per `SWE PS 1.png`, `Quotation module (C = 10d)` depends on `Price and menu master data (B = 8d)`. Adding `A(5) + B(8) + C(10) + G(6) + H(3)` yields **32 working days** (`CP-1`), with `Total Float = 0` on `B`. Any delay by the Catering Owner in consolidating scattered rate sheets (`ISS-04`) pushes Milestone `M1 (Day 13)` and delays Go-Live day-for-day.
4. **Justify / Limitation:** Recognizing `B` as critical justifies starting menu extraction early during Activity `A` and assigning `Risk R-01` (Exposure = `20`, Rank 1) to the Owner.

### Q3. "When would you switch from CaterPro's CPM model to PERT three-point estimation?"
1. **Define:** **CPM** uses single deterministic duration estimates, whereas **PERT** computes expected duration $T_E = \frac{O + 4M + P}{6}$ and variance $\sigma^2 = \left(\frac{P - O}{6}\right)^2$ across Optimistic, Most Likely, and Pessimistic bounds.
2. **Explain How:** PERT shines when tasks involve unfamiliar technologies, unverified third-party vendors, or volatile data cleanup where a single point estimate hides downside tail risk.
3. **Apply to CaterPro:** Case Study 130 fixes deterministic task durations (`5, 8, 10, 12, 6, 5, 6, 3`), making **CPM** mandatory for CaterPro's 32-day baseline schedule. However, if we moved to Release 2's unfamiliar external Customer Portal (`+25` dev days) with third-party UPI payment gateways, PERT would reveal pessimistic integration tails and variance before quoting a commitment date.
4. **Justify / Limitation:** A limitation of PERT is subjectivity in picking $O$, $M$, and $P$—and assuming tasks have independent uncertainties without merge bias at convergence nodes like `G`.

---

## 12. Chapter Summary & Quick Revision Notes

- **Forward Pass (`t=0`):** $ES = \max(EF_{\text{pred}})$ (start = $0$); $EF = ES + D$. Gives **Minimum Project Duration**.
- **Backward Pass:** $LF = \min(LS_{\text{succ}})$ (end = Project Duration); $LS = LF - D$.
- **Float:** $\text{Total Float} = LS - ES = LF - EF$. $\text{Free Float} = \min(ES_{\text{succ}}) - EF$.
- **Critical Path:** Longest dependency path(s); all tasks on it have `Total Float = 0`.
- **CaterPro Schedule Summary:**
  - Effort sum = `55 days`; Elapsed duration = **`32 working days`**.
  - **Dual Critical Paths:** `A→B→C→G→H` (`32d`) AND `A→D→E→G→H` (`32d`).
  - Only non-critical task: **`F (Event checklist)`** with `Total Float = 1 day`, `Free Float = 1 day` (`A→D→F→G→H = 31d`).
- **PERT:** $T_E = \frac{O+4M+P}{6}$, $\sigma = \frac{P-O}{6}$, $\text{Variance} = \left(\frac{P-O}{6}\right)^2$.
- **Compression:** **Crashing** adds cost/resources to critical tasks; **Fast-tracking** overlaps sequential tasks (adds rework risk).

---

## 13. Practice Questions with Full Solutions

### Question 1 (CPM Network with Tied Critical Paths — Day 22 p. 4 Practice)
Given activities: `A(2d, —)`, `B(3d, A)`, `C(2d, A)`, `D(4d, B)`, `E(5d, C)`, `F(2d, D & E)`, `G(3d, F)`. Calculate `ES`, `EF`, `LS`, `LF`, `Total Float`, `Free Float`, and all critical paths.

**Solution:**
- **Forward Pass:** `A(0→2)`, `B(2→5)`, `C(2→4)`, `D(5→9)`, `E(4→9)`, `F(max(9,9)=9→11)`, `G(11→14)`. **Duration = `14 days`.**
- **Backward Pass:** `G(11←14)`, `F(9←11)`, `D(5←9)`, `E(4←9)`, `B(2←5)`, `C(2←4)`, `A(min(2,2)=0←2)`.
- **Float & Critical Paths:** Every single activity has $LS - ES = 0$! There are **two tied critical paths**: `A→B→D→F→G = 14d` and `A→C→E→F→G = 14d`. Zero float anywhere!

### Question 2 (PERT Expected Duration & Variance)
In Release 2, integrating an external SMS/WhatsApp gateway has $O = 3\text{ days}$, $M = 6\text{ days}$, $P = 15\text{ days}$. Compute $T_E$, $\sigma$, and $\sigma^2$.

**Solution:**
- $T_E = \frac{3 + 4(6) + 15}{6} = \frac{3 + 24 + 15}{6} = \frac{42}{6} = \mathbf{7.0\text{ days}}$.
- $\sigma = \frac{15 - 3}{6} = \frac{12}{6} = \mathbf{2.0\text{ days}}$.
- $\sigma^2 = (2.0)^2 = \mathbf{4.0\text{ days}^2}$.

---

## 14. Source Traceability Log

| Concept / Data Point | Source Type | Exact Reference (File, Section, Page) |
|---|---|---|
| CPM vs. PERT comparison & network terms (`ES, EF, LS, LF, Float, Critical Path`) | `[College-Sourced]` | `Day_22_PERT_CPM_Critical_Path_and_Schedule_Estimation_Student_Book.pdf`, §1–2, §8, pp. 1, 3–4 |
| Forward pass (`t=0`, max), Backward pass (min), Total Float (`LS−ES`) | `[College-Sourced]` | `Day_22_..._Student_Book.pdf`, §4–6, pp. 2–3 |
| PERT formulas ($T_E$, Variance) & worked example (`2, 4, 8 → 4.33d, Var=1`) | `[College-Sourced]` | `Day_22_..._Student_Book.pdf`, §7, p. 3 |
| Crashing, Fast-tracking, and tied-critical-path Classroom Activity | `[College-Sourced]` | `Day_22_..._Student_Book.pdf`, §9–10, p. 4 |
| Free Float formula & PERT path Z-score probability extension | `[Supplementary SE Standard]` | Standard PMI/CPM scheduling definition extending Day 22 §6–7 |
| CaterPro 8 fixed tasks (`5, 8, 10, 12, 6, 5, 6, 3`), dual 32-day paths, `F=1d` float | `[Case Study 130 Fixed Fact]` | `SWE PS 1.png`; `03_Project_Plan_and_Schedule.md` §3–5 |
| Working-day & parallel-team assumptions (`ASM-01`, `ASM-09`) | `[Project Assumption]` | `ASSUMPTIONS_REGISTER.md` (`ASM-01`, `ASM-09`) |
