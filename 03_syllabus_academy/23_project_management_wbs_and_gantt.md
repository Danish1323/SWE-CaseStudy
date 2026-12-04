# Chapter 23: Project Management Fundamentals, Planning, WBS, and Gantt Charts

**Syllabus Module:** Module V — Software Project Management (`5.1 Project Management Fundamentals`, `5.2 Project Planning`, `5.3 Work Breakdown Structure (WBS)`, `5.4 Project Scheduling`, `5.5 Gantt Chart`)  
**Primary College Source:** `Day_21_Project_Management_Fundamentals_Planning_WBS_and_Scheduling_Student_Book.pdf` (Pages 1–5)  
**Related CaterPro Deliverables:** [03_Project_Plan_and_Schedule.md](../01_project_deliverables/03_Project_Plan_and_Schedule.md) | [04_Business_Case_and_Scope_Decision.md](../01_project_deliverables/04_Business_Case_and_Scope_Decision.md) | [CPM_Schedule_and_WBS.xlsx](../01_project_deliverables/tables/CPM_Schedule_and_WBS.xlsx) | [09_gantt_chart_caterpro.svg](../01_project_deliverables/diagrams/09_gantt_chart_caterpro.svg)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:

1. Define a **software project** and explain why structured project management prevents scope drift, missed dependencies, and silent quality erosion.
2. Analyze trade-offs across the **six core project constraints**: Scope, Time/Schedule, Cost/Effort, Quality, Resources, and Risk.
3. Identify project **stakeholders** and draft a clear **Project Charter** specifying in-scope and out-of-scope boundaries.
4. Construct a deliverable-oriented **Work Breakdown Structure (WBS)** obeying the **100% Rule** and verify valid **work-package characteristics**.
5. Convert WBS deliverables into an **activity and dependency list**, and represent the timeline on a **Gantt chart** with **zero-duration milestones**.
6. Explain CaterPro's complete WBS, fixed 8-activity parallel schedule (`55 effort-days` compressed to `32 working days`), and why **Customer Portal (+25 dev days)** was excluded from Release 1 scope.

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **Software Development Life Cycle (SDLC)** ([Chapter 2](02_software_development_life_cycle.md)): What engineering phases (Planning, Requirements, Design, Build, Test, Deploy, Maintenance) must happen during a project.
- **Scope Prioritisation & Feasibility** ([Chapter 12](12_requirements_analysis_moscow_and_conflicts.md), [Chapter 14](14_requirements_validation_feasibility_management.md)): How MoSCoW prioritisation separates essential Release 1 scope from deferred features.
- **Stakeholder Analysis** ([Chapter 11](11_requirements_elicitation_and_stakeholder_analysis.md)): Identifying sponsors, end users, and technical builders.

---

## 3. Absolute Beginner Explanation & Real-World Analogy

*(Level 1: Absolute Beginner)*

Imagine you are asked to organize your college's annual three-day cultural festival. Unlike running the college library every day (an ongoing routine operation), organizing this year's festival has a **clear goal**, a **fixed start and end date**, a **limited budget**, and **a unique event to deliver**—it is a **project**.

If you simply tell ten volunteers *"Make the festival awesome!"*, chaos breaks out: two teams book the same auditorium, nobody remembers to hire sound engineers until the night before, and someone spends half the budget on fireworks before securing electricity permits.

Good project managers solve this using four simple tools in order:
1. **The Agreement (`Project Charter`):** A one-page summary stating *what is inside the festival* (music, food stalls, ticketing) and *what is explicitly excluded* (fireworks, overnight camping), who decides what, and what success looks like.
2. **The Shopping & Deliverable Tree (`Work Breakdown Structure — WBS`):** Breaking *"Annual Festival"* into tangible physical deliverables (`Stage & Sound`, `Food Stalls`, `Ticketing Booths`, `Safety Permits`) down to bite-sized chunks one team can actually finish and verify.
3. **The Order of Steps (`Activities & Dependencies`):** Recognizing you cannot test microphones (`Activity B`) until electricians wire the stage (`Activity A`), even though printing entry wristbands (`Activity C`) can happen in parallel.
4. **The Wall Calendar (`Gantt Chart`):** Drawing horizontal bars across calendar weeks showing when each activity runs, alongside diamond markers (**Milestones**) for big checkpoints like *"Stage Inspected & Ready."*

---

## 4. Technical Definitions & Core Problem Solved

*(Level 2: Foundational Definitions)*

- **Software Project (Day 21 §1, p. 1):** A temporary effort undertaken to create, improve, or maintain a defined software product or service, characterized by an objective, defined start and end, team, constraints, and deliverables.
- **Project Management (Day 21 §1, p. 1):** Application of knowledge, skills, tools, and techniques to plan and coordinate scope, schedule, work assignments, progress tracking, risks, and changes toward agreed goals.
- **Project Charter (Day 21 §5, p. 2):** A concise authorization document recording purpose, measurable objectives, explicit in-scope/out-of-scope boundaries, stakeholders, assumptions, constraints, and initial success criteria.
- **Work Breakdown Structure — WBS (Day 21 §6, p. 2):** A hierarchical, **deliverable-oriented** decomposition of the entire approved project scope into manageable work packages (*"What work must be delivered?"*). It is **not** a list of dates or org-chart job titles.
- **100% Rule (Day 21 §6, p. 3):** The WBS must capture **100% of all work** inside the approved scope—including project management, documentation, QA/testing, data preparation, deployment, and training—not just programming tasks.
- **Dependency (Day 21 §7, p. 3; §13, p. 5):** A logical relationship in which one activity relies on the completion or output of another activity or deliverable.
- **Gantt Chart (Day 21 §8, p. 3):** A timeline bar visualization displaying planned activities against calendar days/weeks, showing start/finish dates, overlaps, milestones, and progress.
- **Milestone (Day 21 §13, p. 5; `SWE PS 2.png`):** A significant checkpoint or gate in a project schedule carrying **zero duration** (`0 days`) because it marks completion of preceding work rather than effort itself.

### What Core Problem Does Planning Solve?
Without a Charter, WBS, and Gantt chart:
1. Teams suffer **scope creep** (uncontrolled feature additions without adjusting timeline or budget).
2. Critical non-coding work—data cleanup, testing, user guides, training—gets forgotten until the week of launch.
3. Managers assume `30 effort-days` means `30 calendar days` or forget parallel resource constraints.

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles

*(Level 3: Engineering Mechanics)*

### 5.1 The Six Interacting Project Constraints (Day 21 §3, pp. 1–2)
Classic project management (`[Supplementary SE Standard — PMI]`) begins with the **Triple Constraint / Iron Triangle** (Scope, Time, Cost, with Quality in the center). Day 21 expands this into **six tightly coupled project constraints/concerns**:

1. **Scope:** What features and deliverables are included vs. excluded.
2. **Time / Schedule:** When milestones and final delivery are required.
3. **Cost / Effort:** Available budget and person-effort capacity.
4. **Quality:** Required correctness, reliability, security, and usability attributes.
5. **Resources:** Available people, domain skills, tools, and test environments.
6. **Risk:** Uncertain future conditions capable of disrupting goals.

**Core Trade-Off Law:** You cannot arbitrarily change one constraint without affecting the others. Adding a major feature (+Scope) increases Cost, Time, or Risk; forcing an earlier deadline (-Time) demands cutting Scope, adding feasible Resources, or increasing Risk—**and Quality/Safety must never be silently sacrificed.**

### 5.2 Anatomy of a Work Package & the 100% Rule (Day 21 §6, pp. 2–3)
Every lowest-level leaf node of a WBS—called a **Work Package**—must satisfy four structural criteria (Day 21 p. 3):
1. Produces a **clear, tangible deliverable or outcome** (nouns/deliverable phrases like *"Verified Price Catalog"* rather than vague verbs like *"Work on data"*).
2. Can be **realistically estimated** (effort, duration, cost) and **assigned to a clear owner**.
3. Has **verifiable completion criteria** (how we prove it is done).
4. Is **properly sized**—small enough to manage accurately, yet not fragmented into absurd micro-tasks (e.g., *"Type line 14 of login function"*).

### 5.3 Moving from WBS to Activities, Effort vs. Duration, and Gantt Charts
A WBS tells you **WHAT** must be built; a schedule tells you **IN WHAT ORDER** and **WHEN**:
1. **WBS → Activities:** Each work package is translated into actionable scheduled activities with estimated durations.
2. **Effort vs. Duration (`Day 21 §9, p. 4`):** *Effort* is person-work (e.g., two developers working 10 days = `20 person-days`); *elapsed duration* is calendar time (`10 working days`). Overlapping bars on a Gantt chart are valid **only** when (a) logical dependencies permit parallel work AND (b) separate people/environments actually exist to execute them simultaneously!
3. **Dependencies (`[Supplementary SE Standard]` taxonomy extending Day 21 §7):** Most software WBS schedules default to **Finish-to-Start (FS)** dependencies (*Activity B starts only after Activity A finishes*). Advanced schedules also distinguish *Start-to-Start (SS)*, *Finish-to-Finish (FF)*, and *Start-to-Finish (SF)*.
4. **Zero-Duration Milestones (`SWE PS 2.png`):** Represented as diamonds (`◆`) on Gantt charts, marking formal approval gates (`Master Data Ready`, `System Live`) without inflating project duration.

### 5.4 Why a Plan Is a Living Baseline, Not a Crystal Ball (Day 21 §2 & §9–10)
An initial plan establishes a **baseline**—a reference checkpoint against which actual progress and change requests are evaluated. Treating the initial schedule as unchangeable while ignoring slippages, omitting testing/training buffers, or failing to state estimation assumptions are among the top project planning failures (Day 21 §10, p. 4).

---

## 6. Qualitative Planning Checklists & Quantitative Effort-to-Timeline Examples

*(Note: Project Charter and WBS structure are primarily **qualitative architectural decompositions**, while converting effort-days to parallel elapsed schedule duration is quantitative. Detailed CPM forward/backward pass mathematics and PERT probability equations appear in [Chapter 24](24_pert_cpm_and_critical_path_analysis.md).)*

### 6.1 Quantitative Illustration: Sum of Effort-Days vs. Elapsed Gantt Duration
Suppose two independent software modules follow an agreed Specification (`A`, 3 days) and feed into Integration Testing (`D`, 4 days):
- **Module 1 (`B`):** 6 days (Predecessor: `A`, assigned to Dev-1)
- **Module 2 (`C`):** 8 days (Predecessor: `A`, assigned to Dev-2)

**Calculation:**
- **Total Sequential Work (`Effort-Days`):** $3 + 6 + 8 + 4 = \mathbf{21\text{ person-days}}$.
- **Elapsed Duration with 1 Developer (Forced Serialization):** $3 + 6 + 8 + 4 = \mathbf{21\text{ working days}}$.
- **Elapsed Duration with 2 Developers (Parallel Execution of `B` and `C`):**
  $$\text{Duration} = D_A + \max(D_B, D_C) + D_D = 3 + \max(6, 8) + 4 = 3 + 8 + 4 = \mathbf{15\text{ working days}}$$
- **Key Lesson:** Adding the second developer compressed the Gantt timeline from 21 working days to 15 working days (saving 6 calendar days), **even though total work remained 21 effort-days**.

---

## 7. Practical Examples

### 7.1 General Non-CaterPro Example (Hospital Appointment Mobile App)
- **Charter Boundary:** *In Scope:* Patient registration, doctor slot search, appointment SMS reminder. *Out of Scope:* Video telemedicine streaming and insurance claims billing (Phase 2).
- **WBS (100% Rule):** `1.0 App` → `1.1 PM & Governance`, `1.2 SRS & UI Mockups`, `1.3 Booking & Doctor Slot Modules`, `1.4 Clinical QA & Privacy Testing`, `1.5 Clinic Rollout & Nurse Training`. Notice how `1.4` and `1.5` explicitly reserve schedule time for privacy testing and nurse onboarding.

### 7.2 College Note Running Example: CEMS (Day 21 pp. 1–4)
In Day 21, the **College Event Management System (CEMS)** team builds a platform before the annual college festival:
- **Charter (`p. 2`):** *In scope:* Authentication, event catalogue, registration, organizer dashboard, attendance list, basic notifications. *Out of scope:* Online ticket payments, external ticket marketplace, advanced analytics. *Constraint:* Must go live before festival registration opens; small student team and limited hosting budget.
- **WBS (`pp. 2–3`):** Decomposed cleanly from `1.0 CEMS` into `1.1 Project management` (`1.1.1 Charter`, `1.1.2 Schedule and risk register`), `1.2 Requirements and design`, `1.3 Implementation`, `1.4 Quality assurance`, and `1.5 Release and handover` (`1.5.1 Deployment`, `1.5.2 User guide and presentation`).
- **Activity List (`p. 3`):** 7 activities `A` (3d) → `B` (2d) → parallel `C` (4d) and `D` (5d) → `E` (3d) → `F` (2d) → `G` (1d), visualized across Weeks 1–4 on an ASCII block Gantt chart (`pp. 3–4`).

### 7.3 Direct CaterPro Case Study 130 Application
*(Strictly aligned with [03_Project_Plan_and_Schedule.md](../01_project_deliverables/03_Project_Plan_and_Schedule.md) and `SWE PS 1.png`)*

#### A. CaterPro Project Constraints & Scope Trade-Off (`DEC-02`)
| Constraint | CaterPro Release 1 Baseline |
|---|---|
| **Scope** | **In Scope:** 11 FRs covering Menu/Price Master Data, Quotation & PDF Snapshot, Kitchen-Capacity Booking, ≥25% Advance Payment, Checklists, RBAC/Audit (`01_SRS_CaterPro.md`). **Out of Scope (`DEC-02`):** Online Customer Portal (`+25` dev days) deferred to Release 2. |
| **Time / Schedule** | Fixed **32 working days** (`Day 0`–`Day 32`) derived directly from the 8 Case Study 130 tasks (`ASM-01`). |
| **Cost / Effort** | **55 task effort-days** across internal modules + non-technical master data (`B`) and training (`H`). *(No project rupee cost invented per `AGENTS.md` §5.D.)* |
| **Quality** | Zero stale prices (`NFR-01`), zero Large Team double-bookings (`NFR-05`), `p95 ≤ 2.0s` (`NFR-04`), UAT `≥ 90%` (`NFR-03`). |
| **Resources (`ASM-09`)** | 1 PM/BA, **2 Developers** (required to run Branch `B→C` and Branch `D→E/F` in parallel!), 1 QA Engineer, plus Owner/Sales/Kitchen SMEs. |
| **Risk** | Concentrated on Master Data (`R-01`, Exposure `20`), Staff Resistance (`R-02`, Exposure `16`), and Concurrency/Capacity (`R-03`, Exposure `15`). |

#### B. CaterPro WBS (100% Rule Applied)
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
│   ├── 1.3.1 Quotation Module (Activity C — 10d)
│   ├── 1.3.2 Booking & Capacity Module (Activity D — 12d)
│   ├── 1.3.3 Payment Tracking Module (Activity E — 6d)
│   └── 1.3.4 Event Checklist Module (Activity F — 5d)
├── 1.4 Verification, QA & UAT (Activity G — 6d)
│   ├── 1.4.1 Unit, Integration & Concurrency Stress Testing (NFR-05)
│   ├── 1.4.2 System Testing (BVA, EP, Decision Table) & Regression Suite
│   └── 1.4.3 Stakeholder UAT (Usability NFR-03) & Release Sign-Off [M3 @ Day 29]
└── 1.5 Deployment, Training & Handover (Activity H — 3d)
    ├── 1.5.1 Production Deployment & Smoke Checks
    ├── 1.5.2 Role-Based Staff Training (Owner, Sales, Kitchen Lead)
    └── 1.5.3 Project Closure & Go-Live [M4: System Live @ Day 32]
```

#### C. CaterPro Gantt Chart & Zero-Duration Milestones
Below is CaterPro's verified Gantt chart generated directly from the fixed 8-task dependency schedule (`03_Project_Plan_and_Schedule.md` §6):

![CaterPro Project Gantt Chart](../01_project_deliverables/diagrams/09_gantt_chart_caterpro.svg)

*Key Observations on CaterPro's Gantt Chart:*
- **Parallelism in Days 6–23:** Branch 1 (`B: Days 6–13` → `C: Days 14–23`) runs simultaneously with Branch 2 (`D: Days 6–17` → `E: Days 18–23` and `F: Days 18–22`), compressing `55` effort-days into **`32` working days**.
- **Required Zero-Duration Milestones (`SWE PS 1.png` & `2.png`):**
  - `M0` (Day 0): Project Kickoff & Scope Baseline (`DEC-02` signed).
  - **`M1: Master Data Ready` (End of Day 13):** Gate at completion of `B`, unblocking `Quotation Module (C)`.
  - `M2` (End of Day 23): Core Modules Build Complete (`C`, `E`, `F` done).
  - `M3` (End of Day 29): Testing & UAT Sign-Off (`G` done).
  - **`M4: System Live` (End of Day 32):** Final Go-Live after `Staff Training (H)`.
- **Visible Float Window:** Activity `F (Event Checklist)` finishes at Day 22 while `Testing (G)` waits until Day 23—leaving `1 working day` of visible slack before `M2`.

---

## 8. Comparisons, Advantages & Limitations

### 8.1 WBS vs. Activity List vs. Gantt Chart vs. Network Diagram
| Artefact | Core Question Answered | Primary Strength | Key Blind Spot |
|---|---|---|---|
| **Project Charter** | *Why & what boundary?* | Aligns sponsor/team on in-scope vs. out-of-scope (`DEC-02`) | Gives no granular work breakdown or daily schedule |
| **WBS** | *What must be delivered?* | Enforces 100% completeness (includes QA, data, training) | Shows **no sequence**, dependencies, or dates |
| **Gantt Chart** | *When does each task run?* | Intuitive timeline communication for executives & stakeholders | Visual bars can clutter/hide complex dependency chains and tied critical paths |
| **CPM Network** | *Which delays push the finish date?* | Exposes exact critical paths (`CP-1`, `CP-2`) and mathematical float | Harder for non-technical clients to scan at a glance than a calendar bar chart |

---

## 9. Common Misconceptions & Examination Mistakes

1. **Mistake 1: Creating a WBS organized by job titles or calendar weeks (`Week 1`, `Week 2`, `Developer Tasks`).**
   - *Correction:* A true WBS is **deliverable-oriented** (nouns/products like `1.2 Master Data Preparation`, `1.3.1 Quotation Module`), not a time schedule or org chart (Day 21 §6, p. 2).
2. **Mistake 2: Violating the 100% Rule by putting only software coding inside the WBS.**
   - *Correction:* In CaterPro, **19 of the 55 effort-days** (`34.5%`!) belong to non-coding activities: `A` Requirements (5d), `B` Master Data (8d), `G` Testing (6d), and `H` Training (3d)—actually `5 + 8 + 6 + 3 = 22` of 55 days (`40.0%`)! Omitting them guarantees an impossible schedule.
3. **Mistake 3: Assigning a duration (e.g., "1 day") to Milestones.**
   - *Correction:* Milestones like `M1: Master Data Ready` and `M4: System Live` are **zero-duration checkpoints** (`0 days`) representing a state transition at a specific point in time (`SWE PS 2.png`).
4. **Mistake 4: Drawing overlapping bars on a Gantt chart when only one person is available.**
   - *Correction:* Overlapping `B→C` and `D→E/F` in CaterPro works **only** because `ASM-09` staffs **2 Developers** plus Owner/Sales SMEs. With 1 developer, `C` and `D` cannot truly run concurrently (Day 21 §8–9, p. 4).

---

## 10. Engineering-Level Insights & Judgement

*(Level 5: Professional Engineering Judgement)*

1. **Non-Technical Deliverables Frequently Sit on the Project's Throat:** In CaterPro, Activity `B` (`Price and menu master data`, 8 days) is largely business data cleanup owned by the Catering Owner and Sales Staff—not software coding. Placing `M1: Master Data Ready` explicitly in the WBS and Gantt chart forces executive ownership of data readiness by Day 13.
2. **Why Explicit "Out-of-Scope" Lists Save Projects:** Vague scope statements like *"Build an event catering platform"* invite endless scope creep. Explicitly putting `Online Customer Portal (+25 dev days)` into the Charter's **Out-of-Scope** column (`DEC-02`) protects Release 1's 32-day timeline and stops scope arguments mid-build.
3. **Gantt Charts Are Communication Tools; CPM Is the Analytical Engine:** Show the Gantt chart to the Catering Owner during weekly status updates so they see `M1` and `M4` immediately; use the underlying CPM network ([Chapter 24](24_pert_cpm_and_critical_path_analysis.md)) internally to prove why `B` and `E` have zero float.

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Day 30 4-Part Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Limitation**)*

### Q1. "What is the 100% Rule in a WBS, and how would you prove your CaterPro WBS obeys it?"
1. **Define:** The **100% Rule** states that a Work Breakdown Structure must include 100% of the work defined by the approved project scope—including management, requirements, data preparation, QA, deployment, and training—and zero out-of-scope work.
2. **Explain How:** Each parent level decomposes completely into mutually exclusive child deliverables, leaving no hidden tasks unestimated and no unauthorized scope bolted on.
3. **Apply to CaterPro:** CaterPro's WBS (`1.0 Release 1`) captures Requirements (`1.1`, Activity `A`), Price & Menu Master Data (`1.2`, Activity `B`), all four software build modules (`1.3.1`–`1.3.4`, Activities `C–F`), Verification/UAT (`1.4`, Activity `G`), and Staff Training/Go-Live (`1.5`, Activity `H`)—totaling all `55 effort-days` across all `11 FRs` and `6 NFRs`, while excluding Release 2's Customer Portal (`DEC-02`).
4. **Justify / Limitation:** Excluding `B`, `G`, or `H` from the WBS would drastically underestimate effort (by 17–22 days!) and cause launch failure; however, a WBS alone still does not specify task sequencing—requiring a dependency table and Gantt/CPM schedule next.

### Q2. "Your Gantt chart runs Quotation (`C`) and Booking (`D`) simultaneously. What real-world resource mistake could destroy that Gantt chart overnight?"
1. **Define:** A **Gantt chart** visualizes activities along a calendar timeline, where overlapping bars indicate parallel execution.
2. **Explain How:** Parallel bars are mathematically feasible under finish-to-start dependencies *only if* independent staff and environments exist to run them simultaneously without resource contention (Day 21 §8–9, p. 4).
3. **Apply to CaterPro:** In CaterPro, Days 6–23 overlap Branch 1 (`B → C`) with Branch 2 (`D → E/F`). Our Resource Allocation Plan (`03_Project_Plan_and_Schedule.md` §7, `ASM-09`) explicitly assigns **Developer 1** to `Quotation (C)`/`Checklist (F)` and **Developer 2** to `Booking & Capacity (D)`/`Payment (E)`, while **Owner/Sales SMEs** lead `Master Data (B)`.
4. **Justify / Limitation:** If the company hired only **one** developer, `C` (10d) and `D` (12d) would serialize (`22d` instead of `12d`), blowing past the 32-day baseline—proving why resource allocation must always accompany a Gantt chart.

### Q3. "Why are milestones like `M1: Master Data Ready` given zero duration on the Gantt chart, and why didn't you include the Customer Portal (+25 days) as a parallel bar in Release 1?"
1. **Define:** A **milestone** is a zero-duration schedule checkpoint (`0 days`) marking completion of an agreed deliverable gate; **Scope management** defines what enters vs. remains outside the baseline charter.
2. **Explain How:** Milestones consume zero work hours themselves—they mark the instant preceding tasks meet exit criteria (`M1` when `B` finishes at Day 13; `M4` when `H` finishes at Day 32). Adding new deliverables requires evaluating all six constraints (Scope, Time, Cost, Quality, Resources, Risk).
3. **Apply to CaterPro:** Including the `+25 dev days` Customer Portal inside Release 1 violates `AGENTS.md` §3's baseline rule, pushes launch by ~78% (`57+` working days), delays stopping the `₹81,000/month` Word pricing loss, and overloads our 2-developer team (`R-05`). Deferring it via `DEC-02` keeps Release 1 clean and achievable in 32 working days.
4. **Justify / Limitation:** The trade-off is that external customers receive emailed/WhatsApped PDF quotes from Sales Staff during Release 1 rather than logging into a web portal—a compromise explicitly endorsed by both staff and the Owner.

---

## 12. Chapter Summary & Quick Revision Notes

- **Project** = temporary effort with clear start/end, objective, constraints, deliverables.
- **6 Constraints (Day 21):** Scope, Time/Schedule, Cost/Effort, Quality, Resources, Risk.
- **Project Charter:** Defines purpose, objectives, **explicit In-Scope & Out-of-Scope**, stakeholders, assumptions, constraints, success criteria.
- **WBS & 100% Rule:** Deliverable-oriented hierarchy; must cover **all** work (PM, Master Data, QA, Docs, Training), not just code.
- **Work Package Rules:** Clear deliverable, estimable & assignable, verifiable completion criteria, manageable size.
- **Gantt Chart:** Bar chart over calendar time; overlaps require independent resources; **Milestones = 0 duration** (`M1 @ Day 13`, `M4 @ Day 32` in CaterPro).

---

## 13. Practice Questions with Full Solutions

### Question 1 (WBS & 100% Rule Audit)
A student team preparing a Library Management System writes a 4-item WBS: `1.1 Login Code`, `1.2 Book Search Code`, `1.3 Issue/Return Code`, `1.4 Fine Calculation Code`. Identify **three** serious planning flaws using Day 21 principles.

**Solution:**
1. **Violates the 100% Rule (Day 21 §6, p. 3):** Completely omits Requirements/SRS, Design/UML, Testing/QA, Database/Catalog Data setup, Deployment, User Documentation, and Project Management.
2. **Weak Level-1 Grouping:** Lists flat modules without logical deliverable hierarchy (`1.0 System` → management, design, build, test, handover).
3. **Missing Completion Criteria & Milestones:** Without verified test or deployment work packages, nobody knows when a feature is truly "done."

### Question 2 (Effort vs. Elapsed Duration)
A project requires: `A (Requirements, 4d)` → `B (UI, 6d)` and `C (Backend API, 8d)` in parallel → `D (Integration & Testing, 5d)`.
- **(a)** Compute total effort-days and minimum elapsed duration with 2 developers.
- **(b)** What happens to elapsed duration if Developer 2 falls sick for the entire project and Developer 1 works alone?

**Solution:**
- **(a)** Total Effort-Days $= 4 + 6 + 8 + 5 = \mathbf{23\text{ person-days}}$. With 2 developers running `B` and `C` simultaneously: $\text{Elapsed Duration} = 4 + \max(6, 8) + 5 = \mathbf{17\text{ working days}}$.
- **(b)** With only 1 developer, `B` and `C` serialize completely: $\text{Elapsed Duration} = 4 + 6 + 8 + 5 = \mathbf{23\text{ working days}}$ (+6 days slip!).

---

## 14. Source Traceability Log

| Concept / Data Point | Source Type | Exact Reference (File, Section, Page) |
|---|---|---|
| Software project & PM definitions; why PM matters | `[College-Sourced]` | `Day_21_Project_Management_Fundamentals_Planning_WBS_and_Scheduling_Student_Book.pdf`, §1–2, p. 1 |
| 6 Project constraints & trade-offs; 7 Stakeholder roles | `[College-Sourced]` | `Day_21_..._Student_Book.pdf`, §3–4, pp. 1–2 |
| Project Charter 7-field template (CEMS example) | `[College-Sourced]` | `Day_21_..._Student_Book.pdf`, §5, p. 2 |
| Deliverable-oriented WBS, 4 work-package rules, **100% Rule** | `[College-Sourced]` | `Day_21_..._Student_Book.pdf`, §6, pp. 2–3 |
| Activities/dependencies table, Gantt chart, effort vs. duration, common PM mistakes | `[College-Sourced]` | `Day_21_..._Student_Book.pdf`, §7–10, pp. 3–4 |
| Iron Triangle & FS/SS/FF/SF dependency taxonomy | `[Supplementary SE Standard]` | Standard PMI/PMBOK scheduling nomenclature extending Day 21 §3 & §7 |
| CaterPro 8 activities, dependencies, M1 (`Master Data Ready`) & M4 (`System Live`) milestones | `[Case Study 130 Fixed Fact]` | `SWE PS 1.png` & `SWE PS 2.png`; `03_Project_Plan_and_Schedule.md` |
| 5-day workweek convention & 4-role parallel staffing | `[Project Assumption / Decision]` | `ASSUMPTIONS_REGISTER.md` (`ASM-01`, `ASM-09`), `DECISION_LOG.md` (`DEC-02`) |
