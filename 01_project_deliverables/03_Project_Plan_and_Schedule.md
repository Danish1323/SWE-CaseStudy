# CaterPro — Project Plan, WBS & CPM Schedule

**Document ID:** `CATERPRO-PLAN-v1.0`  
**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study No. 130)  
**Version:** 1.0  
**Date:** 2026-12-04  
**Primary Sources:** `SWE PS 1.png`, `SWE PS 2.png`, `AGENTS.md` §4 & §5.C, College Notes Days 21–22 (WBS, Gantt, PERT/CPM)

---

## Table of Contents

1. [Project Overview & Constraints](#1-project-overview--constraints)
2. [Work Breakdown Structure (WBS — 100% Rule)](#2-work-breakdown-structure-wbs--100-rule)
3. [Fixed Activity List & Precedence Table](#3-fixed-activity-list--precedence-table)
4. [CPM Network Diagram & Step-by-Step Mathematical Calculations](#4-cpm-network-diagram--step-by-step-mathematical-calculations)
5. [Path Enumeration, Dual Critical Paths & Float Analysis](#5-path-enumeration-dual-critical-paths--float-analysis)
6. [Project Gantt Chart & Zero-Duration Milestones](#6-project-gantt-chart--zero-duration-milestones)
7. [Resource Allocation & Parallel Execution Plan](#7-resource-allocation--parallel-execution-plan)
8. [Schedule Control, Risks & Compression Trade-offs](#8-schedule-control-risks--compression-trade-offs)

---

## 1. Project Overview & Constraints

CaterPro Release 1 delivers the complete internal quotation, capacity-checked booking, payment tracking, and event checklist system within the fixed **32-working-day** baseline defined by Case Study 130. Per Decision `DEC-02`, the optional Customer Portal (`+25` additional development days) is explicitly excluded from this Release 1 baseline schedule.

- **Working-Day Convention (`ASM-01`, Day 22):** Time begins at $t = 0$ (start of Working Day 1). An activity starting at $ES = 0$ with duration $5$ finishes at $EF = 5$ (end of Working Day 5), allowing its immediate dependent to begin at $ES = 5$ (start of Working Day 6).
- **Duration Integrity (`AGENTS.md` §4):** Every activity duration (`5, 8, 10, 12, 6, 5, 6, 3`) and precedence dependency matches `SWE PS 1.png` verbatim.

---

## 2. Work Breakdown Structure (WBS — 100% Rule)

Following College Notes Day 21 §6 (pp. 2–3), the WBS decomposes 100% of Release 1 deliverables hierarchically into estimable work packages aligned with the 8 scheduled activities:

```text
1.0 CaterPro Release 1 (Internal System)
├── 1.1 Project Initiation & Requirements (Activity A — 5d)
│   ├── 1.1.1 Stakeholder Interviews & Form/Diary Analysis
│   ├── 1.1.2 IEEE 830 SRS, 11 FRs, 6 Measurable NFRs & MoSCoW Baseline
│   └── 1.1.3 Architecture, UML Design & Portal Scope Decision (DEC-02)
├── 1.2 Master Data Preparation (Activity B — 8d)
│   ├── 1.2.1 Menu Items & Package Structure Extraction
│   ├── 1.2.2 Authoritative Price Schedule Consolidation & Verification
│   └── 1.2.3 Master Data Import & Owner Sign-Off [M1: Master Data Ready @ Day 13]
├── 1.3 Core Software Modules Construction
│   ├── 1.3.1 Quotation Module (Activity C — 10d) [IPriceLookup, ICapacityQuery, PDF Export]
│   ├── 1.3.2 Booking & Capacity Module (Activity D — 12d) [ACID Lock, State Lifecycle]
│   ├── 1.3.3 Payment Tracking Module (Activity E — 6d) [>=25% Advance, Receipts]
│   └── 1.3.4 Event Checklist Module (Activity F — 5d) [Auto-Template, Kitchen Tasks]
├── 1.4 Verification, QA & UAT (Activity G — 6d)
│   ├── 1.4.1 Unit, Integration & Concurrency Stress Testing (NFR-05)
│   ├── 1.4.2 System Testing (BVA, EP, Decision Table) & Regression Suite
│   └── 1.4.3 Stakeholder UAT (Usability NFR-03) & Release Sign-Off [M3 @ Day 29]
└── 1.5 Deployment, Training & Handover (Activity H — 3d)
    ├── 1.5.1 Production Deployment & Smoke Checks
    ├── 1.5.2 Role-Based Staff Training (Owner, Sales, Kitchen Lead)
    └── 1.5.3 Project Closure & Go-Live [M4: System Live @ Day 32]
```

---

## 3. Fixed Activity List & Precedence Table

*Table 3.1 — Case Study 130 Fixed Project Activities & Dependencies*

| ID | Activity Name | Duration ($D$) | Immediate Predecessor(s) | Immediate Successor(s) |
|---|---|---:|---|---|
| **A** | Requirements | **5 days** | None (`—`) | B, D |
| **B** | Price and menu master data | **8 days** | A (`Requirements`) | C |
| **C** | Quotation module | **10 days** | B (`Price and menu master data`) | G |
| **D** | Booking and capacity module | **12 days** | A (`Requirements`) | E, F |
| **E** | Payment tracking | **6 days** | D (`Booking module`) | G |
| **F** | Event checklist | **5 days** | D (`Booking module`) | G |
| **G** | Testing | **6 days** | C, E, F (`Quotation, Payment tracking, Event checklist`) | H |
| **H** | Staff training | **3 days** | G (`Testing`) | None (Project Finish) |
| **Total** | **Sum of Activity Durations** | **55 effort-days** | — | *(Parallelism compresses to **32d** elapsed)* |

---

## 4. CPM Network Diagram & Step-by-Step Mathematical Calculations

![CaterPro CPM Activity-on-Node Network Diagram](diagrams/08_cpm_network_diagram.svg)

*Figure 1: CPM Activity-on-Node (AON) Network Diagram ([08_cpm_network_diagram.dot](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/08_cpm_network_diagram.dot) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/08_cpm_network_diagram.png))*

### 4.1 Scheduling Formulas (College Notes Day 22 §4–6, pp. 2–3)

1. **Forward Pass (Earliest Times):**
   $$ES_i = \begin{cases} 0 & \text{if activity } i \text{ has no predecessors} \\ \max_{p \in \text{Pred}(i)} (EF_p) & \text{otherwise} \end{cases}$$
   $$EF_i = ES_i + D_i$$

2. **Backward Pass (Latest Times):** Set $LF_{\text{end}} = \text{Project Duration} = \max(EF) = 32$.
   $$LF_i = \begin{cases} 32 & \text{if activity } i \text{ has no successors} \\ \min_{s \in \text{Succ}(i)} (LS_s) & \text{otherwise} \end{cases}$$
   $$LS_i = LF_i - D_i$$

3. **Float (Slack) Calculations:**
   $$\text{Total Float } (TF_i) = LS_i - ES_i = LF_i - EF_i$$
   $$\text{Free Float } (FF_i) = \min_{s \in \text{Succ}(i)} (ES_s) - EF_i$$

### 4.2 Forward Pass Intermediate Calculations
- **A (Requirements, $D=5$):** No predecessors $\Rightarrow ES_A = 0$; $EF_A = 0 + 5 = \mathbf{5}$.
- **B (Price & Menu Master Data, $D=8$):** Predecessor = A $\Rightarrow ES_B = EF_A = 5$; $EF_B = 5 + 8 = \mathbf{13}$. *(Milestone M1 reached at Day 13.)*
- **D (Booking & Capacity Module, $D=12$):** Predecessor = A $\Rightarrow ES_D = EF_A = 5$; $EF_D = 5 + 12 = \mathbf{17}$.
- **C (Quotation Module, $D=10$):** Predecessor = B $\Rightarrow ES_C = EF_B = 13$; $EF_C = 13 + 10 = \mathbf{23}$.
- **E (Payment Tracking, $D=6$):** Predecessor = D $\Rightarrow ES_E = EF_D = 17$; $EF_E = 17 + 6 = \mathbf{23}$.
- **F (Event Checklist, $D=5$):** Predecessor = D $\Rightarrow ES_F = EF_D = 17$; $EF_F = 17 + 5 = \mathbf{22}$.
- **G (Testing, $D=6$):** Predecessors = C, E, F $\Rightarrow ES_G = \max(EF_C, EF_E, EF_F) = \max(23, 23, 22) = \mathbf{23}$; $EF_G = 23 + 6 = \mathbf{29}$.
- **H (Staff Training, $D=3$):** Predecessor = G $\Rightarrow ES_H = EF_G = 29$; $EF_H = 29 + 3 = \mathbf{32}$. *(Total Project Duration = **32 working days**.)*

### 4.3 Backward Pass Intermediate Calculations
- **H ($D=3$):** Final activity $\Rightarrow LF_H = 32$; $LS_H = 32 - 3 = \mathbf{29}$; $TF_H = 29 - 29 = \mathbf{0}$.
- **G ($D=6$):** Successor = H $\Rightarrow LF_G = LS_H = 29$; $LS_G = 29 - 6 = \mathbf{23}$; $TF_G = 23 - 23 = \mathbf{0}$.
- **C ($D=10$):** Successor = G $\Rightarrow LF_C = LS_G = 23$; $LS_C = 23 - 10 = \mathbf{13}$; $TF_C = 13 - 13 = \mathbf{0}$.
- **E ($D=6$):** Successor = G $\Rightarrow LF_E = LS_G = 23$; $LS_E = 23 - 6 = \mathbf{17}$; $TF_E = 17 - 17 = \mathbf{0}$.
- **F ($D=5$):** Successor = G $\Rightarrow LF_F = LS_G = 23$; $LS_F = 23 - 5 = \mathbf{18}$; $TF_F = 18 - 17 = \mathbf{1\text{ day}}$; $FF_F = ES_G - EF_F = 23 - 22 = \mathbf{1\text{ day}}$.
- **B ($D=8$):** Successor = C $\Rightarrow LF_B = LS_C = 13$; $LS_B = 13 - 8 = \mathbf{5}$; $TF_B = 5 - 5 = \mathbf{0}$.
- **D ($D=12$):** Successors = E, F $\Rightarrow LF_D = \min(LS_E, LS_F) = \min(17, 18) = \mathbf{17}$; $LS_D = 17 - 12 = \mathbf{5}$; $TF_D = 5 - 5 = \mathbf{0}$.
- **A ($D=5$):** Successors = B, D $\Rightarrow LF_A = \min(LS_B, LS_D) = \min(5, 5) = \mathbf{5}$; $LS_A = 5 - 5 = \mathbf{0}$; $TF_A = 0 - 0 = \mathbf{0}$.

### 4.4 Consolidated Schedule Table

*Table 4.1 — Complete CPM Forward/Backward Pass & Float Table (Verified in [CPM_Schedule_and_WBS.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/CPM_Schedule_and_WBS.xlsx))*

| ID | Activity | Dur | ES | EF | LS | LF | Total Float | Free Float | Critical? |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **A** | Requirements | 5 | 0 | 5 | 0 | 5 | **0** | 0 | **YES** |
| **B** | Price & menu master data | 8 | 5 | 13 | 5 | 13 | **0** | 0 | **YES** |
| **C** | Quotation module | 10 | 13 | 23 | 13 | 23 | **0** | 0 | **YES** |
| **D** | Booking & capacity module | 12 | 5 | 17 | 5 | 17 | **0** | 0 | **YES** |
| **E** | Payment tracking | 6 | 17 | 23 | 17 | 23 | **0** | 0 | **YES** |
| **F** | Event checklist | 5 | 17 | 22 | 18 | 23 | **1 day** | **1 day** | **NO** |
| **G** | Testing | 6 | 23 | 29 | 23 | 29 | **0** | 0 | **YES** |
| **H** | Staff training | 3 | 29 | 32 | 29 | 32 | **0** | 0 | **YES** |

---

## 5. Path Enumeration, Dual Critical Paths & Float Analysis

Evaluating every dependency path from project start to finish reveals an extraordinary scheduling property (**tied dual critical paths**, directly paralleling College Notes Day 22 p. 4):

| Path ID | Activity Sequence | Duration Calculation | Total Duration | Classification |
|---|---|---|---:|---|
| **Path 1 (CP-1)** | `A → B → C → G → H` | $5 + 8 + 10 + 6 + 3$ | **32 days** | **CRITICAL PATH 1** *(Master-Data & Quotation Track)* |
| **Path 2 (CP-2)** | `A → D → E → G → H` | $5 + 12 + 6 + 6 + 3$ | **32 days** | **CRITICAL PATH 2** *(Booking & Payment Track)* |
| **Path 3** | `A → D → F → G → H` | $5 + 12 + 5 + 6 + 3$ | **31 days** | Non-Critical *(1 day slack on Activity F)* |

### Engineering Interpretation
1. **Master Data Is Strictly Critical:** `B (Price and menu master data)` sits directly on **CP-1** (`TF = 0`). Any delay by the catering staff in compiling clean menu prices delays `C (Quotation module)`, `G (Testing)`, and `H (System Live)` day-for-day.
2. **Parallel Booking Track Has Zero Buffer Either:** Because `D (12d) + E (6d) = 18d` equals `B (8d) + C (10d) = 18d`, **CP-2** also carries zero float! Seven out of eight activities (`A, B, C, D, E, G, H`) are critical.
3. **Only One Non-Critical Activity (`F`):** `Event checklist (F)` finishes at $EF = 22$, while `G (Testing)` cannot start until $ES_G = 23$ (governed by `C` and `E`). Thus `F` can slip by **1 working day** (`Total Float = 1 day`, `Free Float = 1 day`) without delaying `G` or the Day 32 launch.

---

## 6. Project Gantt Chart & Zero-Duration Milestones

![CaterPro Project Gantt Chart](diagrams/09_gantt_chart_caterpro.svg)

*Figure 2: CaterPro Gantt Chart with Zero-Duration Milestones & Float Window ([generate_gantt.py](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/generate_gantt.py) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/09_gantt_chart_caterpro.png))*

### Zero-Duration Milestones Checkpoints

*Table 6.1 — Project Milestones (`0` Days Duration)*

| Milestone ID | Milestone Name | Schedule Point | Mandatory Trigger | Gate / Acceptance Criteria |
|---|---|---:|---|---|
| **M0** | Project Kickoff & Scope Baseline | **Day 0** | Project Start | Project Charter & Release 1 Scope (`DEC-02`) signed by Owner. |
| **`M1`** | **Master Data Ready** *(Required by `SWE PS 1.png`)* | **End of Day 13** | Finish of **B** | 100% menu items, packages & active rates verified by Owner; zero unresolved rate conflicts; ready for `C`. |
| **M2** | Core Modules Build Complete | **End of Day 23** | Finish of **C, E, F** | All 5 domain modules unit-tested and integrated into staging build for `G`. |
| **M3** | Testing & UAT Sign-Off | **End of Day 29** | Finish of **G** | All BVA, Decision Table, Concurrency (`NFR-05`) & UAT (`NFR-03`) exit criteria passed. |
| **`M4`** | **System Live** *(Required by `SWE PS 1.png`)* | **End of Day 32** | Finish of **H** | All staff roles trained; legacy Word/diary cutover completed; internal CaterPro operational. |

---

## 7. Resource Allocation & Parallel Execution Plan

Achieving the **32-day** CPM schedule requires parallel execution of Branch 1 (`B → C`) and Branch 2 (`D → E/F`) during Days 6–23 (`ASM-09`). A single developer would serialize `C` (10d), `D` (12d), `E` (6d), and `F` (5d), extending the schedule unnecessarily.

*Table 7.1 — Role-Based Resource Allocation Matrix*

| Activity (Window) | PM / Business Analyst | Developer 1 (Pricing & UI) | Developer 2 (Capacity & DB) | QA Engineer | Owner / Sales / Kitchen SMEs |
|---|---|---|---|---|---|
| **A: Requirements** (D1–D5) | **Lead (100%)** | Design prep (50%) | Schema prep (50%) | Test plan prep (25%) | **Interviews & Sign-Off** |
| **B: Master Data** (D6–D13) | Track M1 (25%) | Data import script (50%) | Schema setup (25%) | Master data audit (25%) | **Owner & Sales (Lead Extraction)** |
| **D: Booking & Capacity** (D6–D17) | Clarify rules (20%) | — | **Lead Build (100%)** | BVA/DT test prep (50%) | Kitchen Lead (Verify Rules) |
| **C: Quotation Module** (D14–D23) | UAT script prep (25%) | **Lead Build (100%)** | Support `ICapacityQuery` (10%) | Unit/API test prep (50%) | Sales SME (Quote PDF review) |
| **E: Payment Tracking** (D18–D23) | Traceability (15%) | UI forms (25%) | **Lead Build (75%)** | Integration prep (25%) | Owner (Deposit rules check) |
| **F: Event Checklist** (D18–D22) | Checklist audit (10%) | **Lead Build (50% within float)** | API hook (25%) | Checklist cases (25%) | Kitchen Lead (Task templates) |
| **G: Testing** (D24–D29) | Defect triage (50%) | Bug fixes (75%) | Bug fixes (75%) | **Lead QA & NFR Tests (100%)** | **UAT Execution (Sales & Kitchen)** |
| **H: Staff Training** (D30–D32) | **Lead Trainer (100%)** | Staging support (25%) | Production cutover (50%) | Smoke verify (25%) | **All Staff Training Attendance** |

---

## 8. Schedule Control, Risks & Compression Trade-offs

- **Why Dual Critical Paths Require Tight Governance:** With 7 of 8 tasks having zero float, schedule risk is concentrated at `B` (Master-Data Delays, Risk `R-01`) and `G` (Testing Compression, Risk `R-06`).
- **Protecting `M1: Master Data Ready`:** Menu cleanup begins informally during Days 1–5 (`A`) so `B` hits Day 13 on time.
- **Why Activity `F` Should Still Finish by Day 22:** Although `F` has `1 day` of float, consuming that float leaves zero margin before integration testing (`G`).
- **Compression Rule (Day 22 §9, p. 4):** If a slip occurs on `B` or `D`, adding resources (**crashing**) only helps if applied to **both** critical paths simultaneously (or whichever path became strictly longer); crashing `F` produces zero project-duration reduction because `F` is non-critical.
