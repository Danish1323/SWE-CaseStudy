# Chapter 29 — Project Documentation Standards, Project Presentation, and Jira Workflows

| Field | Detail |
|---|---|
| **Chapter** | 29 of 32 |
| **Syllabus Module & Topics** | **Module V: Software Project Management** — `5.14 Project Documentation`, `5.15 Project Presentation` (`Syllabus/Module 5.png`) + **Extra Lecture Topic `E3`**: *Jira Issue Tracking & Agile Board Workflows* (`SYLLABUS_COVERAGE_MATRIX.md` §3) |
| **Primary College Source PDF** | `Day_26_Project_Documentation_Presentation_and_Jira_Workflows_Student_Book.pdf` (pp. 1–6, §1–§12) |
| **Supporting College PDFs** | `Day_13_Software_Requirements_Specification_SRS_Student_Book.pdf` (pp. 2–6), `Day_24_Configuration_Management_Git_Version_Control_and_Change_Management_Student_Book.pdf` (pp. 1–4), `Day_25_Agile_Project_Management_Scrum_and_Sprint_Planning_Student_Book.pdf` (pp. 3–4) |
| **Related CaterPro Deliverables** | All 6 `01_project_deliverables/*.md/.pdf`, [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md), [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md), [MASTER_COMPLIANCE_MATRIX.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/MASTER_COMPLIANCE_MATRIX.md), [04_viva_and_revision/01_Project_Viva_Preparation.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/04_viva_and_revision/01_Project_Viva_Preparation.md) |

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Explain why software project documentation exists and apply the **5 Governance Questions** to keep any artefact concise, current, and useful.
2. Distinguish the 7 core project documents (Charter, SRS, Design/Architecture Note, Project Plan, Test Plan, Operations Guide, Release Notes) and write crisp **Decision Records**.
3. Structure a coherent, evidence-driven **10-Slide Project Presentation** that tells the engineering story honestly without faking unbuilt work.
4. Decompose a high-level requirement cleanly into a **Jira Hierarchy (`Epic → Story → Task → Bug`)** without creating micro-ticket board noise.
5. Author a complete, unambiguous **Jira Work Item** across all 9 anatomy fields while maintaining strict **Workflow & Board Hygiene**.
6. Apply all documentation, presentation, and Jira traceability standards directly to **CaterPro (Case Study 130)**.

---

## 2. Prerequisite Knowledge

Before reading this chapter, review:
- **SRS & Traceability** ([Chapter 13](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/13_software_requirements_specification_srs.md)): understanding formal specifications and RTMs.
- **SCM & Change Control** ([Chapter 27](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/27_configuration_management_git_and_change_control.md)): versioning baselines and commits.
- **Scrum Backlog & DoD** ([Chapter 28](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/28_agile_pm_scrum_and_sprint_planning.md)): User Stories, Acceptance Criteria, Sprint Boards, and Definition of Done.

---

## 3. Absolute Beginner Explanation & Real-World Analogy *(Level 1: Absolute Beginner)*

### 3.1 The Intuition: Why Memory Fails and Paperwork Can Still Be Bad
Suppose four engineers build an application together without writing down why decisions were made or tracking who is fixing what. Six weeks later, two things happen simultaneously:
1. A new developer joins and accidentally deletes a database lock because nobody wrote down *why* that lock existed.
2. When the project manager asks *"Is booking done?"*, the coder says *"Yes!"*—meaning they wrote code on their laptop—while the tester says *"No, we haven't tested double-booking yet!"*

On the other hand, writing a 200-page binder filled with vague filler text nobody ever reads or updates is equally useless. Good **Project Documentation** and **Work Tracking (Jira)** give every team member a single, honest, searchable map of **what we agreed to build, why we designed it that way, what work is happening right now, and what evidence proves it actually works**.

### 3.2 Real-World Analogy: A Commercial Aviation Cockpit & Flight Log
Think of running a software project like flying a commercial aircraft:
- **Project Documentation (`Day 26 §1–2`)** is the aircraft's **Flight Manual, Maintenance Log, and Decision Log**: every checklist has a designated owner, an explicit version number (`v1.0`), and a review date—nobody guesses fuel limits from last year's sticky note!
- **Jira Work Management (`Day 26 §4–7`)** is the **Air Traffic Control (ATC) Radar Board**: flights (Epics/Stories/Tasks/Bugs) move cleanly across runways (`To Do → In Progress → In Review/Test → Done`), blockers flash red immediately, and no pilot marks `"Landed"` while still circling in mid-air.
- **Project Presentation (`Day 26 §3`)** is the **Post-Flight Executive Briefing**: ten crisp slides explaining the mission, route choices, safety tests passed, turbulence encountered, and honest aircraft status.

---

## 4. Technical Definitions & Core Problem Solved *(Level 2: Foundational Definitions)*

### 4.1 Core Problem Solved
Without structured documentation governance, presentation storytelling, and issue tracking:
- **Tribal Knowledge Loss:** Key architectural decisions evaporate when a team member leaves or forgets context before an exam viva.
- **Status Illusion:** Teams conflate *"coding finished"* with *"verified and ready"* because no objective workflow states or evidence links exist.
- **Traceability Breakdown:** Bugs, code commits, and tests float around unconnected to user requirements, leaving teams unable to answer *which requirement is actually verified*.

### 4.2 Essential Technical Definitions (`Day 26 §1, §4, §11, pp. 1–5`)

| Term | Precise Engineering Definition |
|---|---|
| **Traceability** | The ability to connect related requirements, design decisions, implementation tasks, tests, defects, and releases bidirectionally. |
| **Decision Record** | A short, permanent record capturing *the decision made, the reason behind it, the date, and its engineering consequences*—not merely the final choice. |
| **Jira Project / Space** | The container holding related work items, configurations, boards, and workflows for one product or initiative. |
| **Issue / Work Item** | Any tracked unit of work inside a work-management system (such as an Epic, Story, Task, or Bug). |
| **Epic** | A larger body of related work representing a broad capability delivered through multiple Stories and Tasks. |
| **Story** | A user-oriented capability or outcome expressed with clear Acceptance Criteria. |
| **Task** | A defined unit of technical, UI, QA, or operational implementation work supporting a Story or objective. |
| **Bug** | A defect record where observed software behaviour differs from expected behaviour, carrying reproduction steps and impact context. |
| **Workflow** | The ordered sequence of statuses and permitted transitions (e.g., `To Do → In Progress → In Review/Test → Done`) representing how work progresses. |
| **Release Notes** | A concise summary of delivered changes, verified capabilities, upgrade/usage instructions, and relevant known issues in a release. |

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles *(Level 3: Engineering Mechanics)*

### 5.1 Project Documentation Portfolio & The 5 Governance Questions (`Day 26 §1–2, pp. 1–2`)

Day 26 emphasizes a vital principle: ***"Documentation is not valuable merely because it is long."*** Every engineering team maintains seven core document types, each serving a distinct purpose:

| Document / Artefact | Primary Purpose (`Day 26 §1`) | CaterPro Equivalent |
|---|---|---|
| **1. Project Charter / Overview** | States problem, objective, scope, stakeholders, constraints, success measures | `04_Business_Case_and_Scope_Decision.md` + `PROJECT_BLUEPRINT.md` |
| **2. SRS / Requirements Spec** | Defines functional & non-functional requirements, rules, constraints | `01_SRS_CaterPro.md` (`11 FRs`, `6 NFRs`) |
| **3. Design / Architecture Note** | Explains major components, interfaces, data model, design decisions | `02_UML_and_Design_Package.md` (`DEC-06` Layered Client–Server) |
| **4. Project Plan** | Records milestones, responsibilities, dependencies, estimates, risks | `03_Project_Plan_and_Schedule.md` + `06_Risk_Register_...` |
| **5. Test Plan & Test Cases** | Defines test scope, approach, BVA/EP/DT scenarios, data, expected results | `05_Test_Plan_and_Evidence.md` |
| **6. User / Operations Guide** | Explains how staff operate, configure, or support the system | Training Package in Activity `H` + Handover Checklist |
| **7. Release Notes** | Summarizes delivered scope, known issues/limitations, future roadmap | `06_Risk_Register_and_Closure_Note.md` §6 (`Release 1 vs Release 2`) |

#### The 5 Mandatory Governance Questions (`Day 26 §2, p. 1`)
Before publishing *any* document or wiki page, verify it answers all five questions:
1. **Who is it for?** (Audience — e.g., Owner, QA Engineer, or Maintenance Developer)
2. **Why does it exist?** (Purpose — e.g., freeze `11 FRs` as a test baseline)
3. **Who owns it?** (Accountable Owner — prevents stale orphan files)
4. **Where is the current version?** (Single authoritative path/ID, e.g., `CATERPRO-SRS-v1.0`)
5. **When should it be reviewed?** (Trigger or schedule — e.g., at every Change Request or Milestone `M1–M4`)

Alongside the 5 questions, enforce Day 26's **6 Documentation Hygiene Rules (`pp. 1–2`)**:
- **Use stable names:** `CEMS-SRS-v1.2` or `CATERPRO-SRS-v1.0`—never `final_v2_NEW_FIXED.docx`.
- **Record decisions completely:** Capture *Decision + Reason + Date + Consequences* (`Day 26 p. 2`).
- **Link related items:** Connect requirements $\leftrightarrow$ design decisions $\leftrightarrow$ tests $\leftrightarrow$ defects $\leftrightarrow$ releases.
- **Control sensitive data:** **Never** commit passwords, API keys, or real student/customer PII into ordinary documents or Jira comments.
- **Keep status honest:** Explicitly separate *proposed*, *approved*, *implemented*, *tested*, and *released*.
- **Review changes:** Update affected documents whenever scope or architecture shifts materially.

### 5.2 The 10-Slide Project Presentation Structure (`Day 26 §3, p. 2`)
A project presentation is **not** a random tour of screenshots or a list of programming libraries. It must tell a coherent cause-and-effect engineering story across 10 focused slides:

| Slide | Section Title | Core Engineering Question Answered |
|---:|---|---|
| **1** | **Title and Team** | What is the project name, team/author, course, and date? |
| **2** | **Problem** | What concrete pain points exist today, and *who* suffers them? |
| **3** | **Objectives and Scope** | What defines measurable success, and what was *explicitly excluded*? |
| **4** | **Stakeholders and Requirements** | Who are the users/actors, and what key FRs & NFRs govern the system? |
| **5** | **Design** | What architecture, data model, and UML decisions solve the problem and *why*? |
| **6** | **Implementation** | What core modules/features were built or engineered, and what stack/patterns apply? |
| **7** | **Demonstration** | Can we trace one realistic end-to-end user journey (or design/test walkthrough)? |
| **8** | **Testing and Evidence** | What test designs, boundary/concurrency checks, results, limitations, and defects exist? |
| **9** | **Project Management** | How were timeline (WBS/CPM/Gantt), workload, risks, and scope changes controlled? |
| **10** | **Conclusion** | What was achieved, what honest limitations remain, and what comes next (Release 2)? |

**Five Golden Presentation Practices (`Day 26 §3, p. 2`):** (1) Clean readable visuals and consistent naming across slides; (2) Explain *why* design choices were made instead of reading bullets aloud; (3) Rehearse demos with synthetic data and offline screenshot/video backups; (4) Show evidence **honestly**—never present mock-ups or unexecuted plans as finished production code; (5) Reserve time for viva Q&A.

### 5.3 Jira Work Decomposition & Issue Anatomy (`Day 26 §4–7, pp. 2–4`)

```mermaid
flowchart TD
    REQ["SRS Requirement (e.g., FR-05 & NFR-05)"] --> EP["Epic: Broad Business Capability"]
    EP --> ST1["Story 1: User Outcome + Acceptance Criteria"]
    EP --> ST2["Story 2: User Outcome + Acceptance Criteria"]
    ST2 --> T1["Task: API Contract & DB Schema"]
    ST2 --> T2["Task: Server-Side Lock Logic"]
    ST2 --> T3["Task: UI Confirmation Screen"]
    ST2 --> T4["Task: Automated & BVA/Concurrency Tests"]
    T4 -. "Fails verification" .-> BUG["Bug: Observed Defect + Repro Steps"]
```
*Figure 29.1 — Requirement-to-Jira Work Item Traceability Hierarchy (`Day 26 §5, p. 3`).*

#### Why Decompose—Without Over-Splitting (`Day 26 §5, p. 3`)?
Splitting one requirement into `Epic → Stories → Tasks` makes ownership, estimation, and progress visible. However, breaking a button change into 12 tiny tickets creates **board noise** where developers spend more time dragging cards than engineering. Aim for Tasks representing meaningful half-day to 2-day units of technical/QA value.

#### Anatomy of a Good Jira Issue — All 9 Fields (`Day 26 §6, pp. 3–4`)
1. **Summary:** Short, specific action/outcome title (e.g., *"Prevent booking confirmation when Large Kitchen Team is already locked"*).
2. **Description:** Business context, user need, constraints (such as server-side enforcement), and background links.
3. **Acceptance Criteria:** Observable, verifiable conditions for closing the item.
4. **Priority:** Relative urgency using the team's agreed scale (`Highest / High / Medium / Low`).
5. **Assignee:** Single accountable owner driving the ticket currently.
6. **Status:** Current workflow state (`To Do`, `In Progress`, `In Review/Test`, `Blocked`, `Done`).
7. **Estimate:** Team-agreed size (Story Points for Stories; hours/days if used on Tasks).
8. **Links:** Parent Epic, blocking dependencies (`is blocked by`), related SRS ID, test case IDs, or Bug links.
9. **Evidence:** PR/review links, test execution screenshots/logs—**never secrets or customer PII**.

#### Workflow & Board Hygiene (`Day 26 §7, p. 4`)
- Move cards **when actual state changes**, not five minutes before a faculty presentation.
- Agree upfront on **entry/exit criteria** for every column (e.g., entering `In Review/Test` requires unit tests + PR opened; entering `Done` requires full DoD).
- Surface **Blocked** items immediately with an owner.
- **Golden Warning (`Day 26 p. 4`):** *"Jira status alone does not prove that a feature works."* A green `Done` badge without peer review, passing tests, and DoD evidence is meaningless.

---

## 6. Quantitative & Governance Hygiene Checks *(Level 3 Continued)*

*(Note: Documentation standards, presentation storytelling, and Jira board management are primarily **qualitative governance frameworks** rather than mathematical algorithms. However, teams use simple quantitative **Board & Traceability Hygiene Metrics** `[Supplementary SE Standard]` alongside Day 26's qualitative checks.)*

1. **Traceability Completeness Ratio:**
   $$\text{Traceability Coverage \%} = \frac{\text{Requirements with Linked Epic/Story AND Test Evidence}}{\text{Total Agreed Requirements}} \times 100\%$$
   - In CaterPro Release 1: $11\text{ FRs} + 6\text{ NFRs} = 17$ baseline items, and **17/17 (100%)** trace directly to UML modules and Test Cases in [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md).
2. **Work-in-Progress (WIP) Sanity Indicator (`[Supplementary SE Standard]`):**
   If a 2-developer CaterPro build team has **8 Tasks simultaneously in `In Progress`**, context-switching stalls everything—limiting WIP to `1–2` active items per developer forces finishing & reviewing (`In Review/Test → Done`) before starting new tickets!
3. **Decision-Record Completeness Check (`Day 26 §2`):**
   A valid Decision Record must score `4/4` on `(Decision, Reason, Date, Consequences)`. Writing only *"Chosen: Defer Portal"* scores `1/4` and fails viva scrutiny.

---

## 7. Practical Examples *(Level 4: Real-World Application)*

### 7.1 General Non-CaterPro Example — Library Management System Documentation & Jira
A university team building a Library System creates one Epic `LIB-E1: Book Borrowing & Fines`:
- **Story:** *"As a student, I want to borrow an available book so that I can use it for 14 days."*
- **Tasks:** Implement `/api/loans` endpoint; enforce max 5 active loans check; add overdue fine calculation test.
- **Bug:** *"Student with 5 active loans can borrow a 6th book if two browser tabs submit simultaneously."*
- **Documentation Decision Record:** *"Decision: Enforce 5-book cap inside a serialized DB transaction per student ID. Reason: Two concurrent tabs bypass a simple UI check. Date: 2026-10-12. Consequence: API returns HTTP 409 on lock clash."*

### 7.2 College Lecture Example — CEMS (`Day 26 §1–9, pp. 1–5`)
In Day 26's CEMS case study:
- **Decision Record Example (`p. 2`):** *"Decision: prevent overbooking using a server-side capacity check. Reason: a client-side check alone can be bypassed or become stale when two students register simultaneously. Consequence: registration must handle concurrent requests safely."*
- **Jira Decomposition (`p. 3–5`):** Requirement *"Students must be able to register for an event only when seats are available"* breaks cleanly into Epic (`Student Event Registration`) → 2 Stories (`View capacity`, `Register`) → 3 Tasks (`API`, `Confirmation screen`, `Automated capacity tests`) → 1 Highest-Priority Bug (`Full event accepts another registration` requiring reproduction, fix, retest, and regression pass before closing).

### 7.3 Direct CaterPro Application (Case Study 130)

#### A. Applying Day 26's 5 Documentation Governance Questions to CaterPro
| CaterPro Artefact | 1. Who is it for? | 2. Why does it exist? | 3. Who owns it? | 4. Where is current version? | 5. Review Trigger |
|---|---|---|---|---|---|
| `CATERPRO-SRS-v1.0` | Owner, Sales, Kitchen, Devs, QA | Freeze 11 FRs, 6 measurable NFRs, MoSCoW baseline | PM / BA | `01_project_deliverables/01_SRS_CaterPro.md` | Day 5 (`A` finish) & any CCB change |
| `CATERPRO-DESIGN-v1.0` | Architects, Devs, Faculty Examiner | Align 7 UML diagrams & loose coupling (`DEC-06`) | Dev Lead / Architect | `01_project_deliverables/02_UML_and_Design_Package.md` | Prior to `C/D` coding & `M2` |
| `CATERPRO-PLAN-v1.0` | PM, Sponsor, Team | Track 32d CPM dual critical paths, `M1` & `M4` | Project Manager | `01_project_deliverables/03_Project_Plan_and_Schedule.md` | Daily / Milestone gates `M1`–`M4` |
| `DECISION_LOG.md` | All Stakeholders & Viva Panel | Preserve *Decision + Reason + Alternatives + Trade-offs* (`DEC-01`–`DEC-08`) | PM / Engineering Lead | Workspace root `DECISION_LOG.md` | Every scope/design change |

#### B. CaterPro 10-Slide Presentation Outline (Aligned with Day 26 §3 & `DEC-01` Honesty)
1. **Slide 1 — Title & Context:** *CaterPro: Quotation & Booking System (Case Study 130)* — Documentation-First SE & PM Engineering Package.
2. **Slide 2 — Problem:** 600 events/yr; 18% outdated Word quotes (`₹9,72,000/yr` estimated loss); paper diary caused 2 double-bookings of the single Large Kitchen Team.
3. **Slide 3 — Objectives & Scope (`DEC-02`):** Cure internal pricing & double-booking in **32 working days**; explicitly defer Customer Portal (`+25` dev days) to Release 2 (`Owner` decision).
4. **Slide 4 — Stakeholders & Requirements:** 4 groups (`Owner`, `Sales`, `Kitchen Lead`, indirect `Customers`); `11 FRs` (`FR-01`–`FR-11`) & `6` measurable `NFRs` (`NFR-01`–`NFR-06`) prioritized by MoSCoW.
5. **Slide 5 — Architecture & UML Design:** Modular Layered Client–Server (`DEC-06`), 7 internally consistent diagrams, loose coupling via `ICapacityQuery` & `IPriceLookup`.
6. **Slide 6 — Proposed Implementation Architecture:** 5 functionally cohesive domain modules (`MasterData`, `Quotation`, `BookingCapacity`, `Payment`, `Checklist`) + ACID lock on `(teamId, eventDate)` *(explicitly marked as Proposed Design per `DEC-01`!)*.
7. **Slide 7 — End-to-End Walkthrough:** Walk through Sequence `Create Quotation` (`FR-02/03`) → Sequence `Confirm Booking` (`FR-05/07`) → State transitions (`Quoted → Provisional → Confirmed`).
8. **Slide 8 — Testing & QA Evidence:** Guest (`20–149`/`150–1,000`) & Date (`3–365d`) BVA, 8-rule Kitchen-Capacity Decision Table (`DT-R1`–`DT-R8`), `TC-NFR05-01` 100-thread test design + clearly labeled **illustrative** `2.25 defects/KLOC` & `90.0% DRE` (`ASM-08`).
9. **Slide 9 — Project Management & Risks:** 32-day CPM dual critical paths (`A→B→C→G→H` & `A→D→E→G→H`), `F = 1d` float, `M1` Day 13 / `M4` Day 32, Top-3 RMMM (`R-01=20, R-02=16, R-03=15`) & separate Issue Log (`ISS-01`–`ISS-04`).
10. **Slide 10 — Conclusion & Release 2 Roadmap:** All 6 objectives met; honest limitations (`ASM-02..08`, no live execution); next step = Release 2 Portal via 2-week Scrum Sprints.

#### C. CaterPro Jira Backlog Sample (`FR-04` / `FR-05` Atomic Booking Control)
| Jira Key | Type | Summary | Priority | Links / Acceptance Evidence |
|---|---|---|---|---|
| `CAT-1` | **Epic** | Kitchen-Capacity Booking & Double-Booking Control | Highest | Covers `FR-04`, `FR-05`, `FR-06`, `NFR-05` |
| `CAT-12` | **Story** | As Sales Staff, I want booking confirmation blocked if the sole Large Kitchen Team is booked on that date so double-bookings never happen. | Highest | Parent: `CAT-1`; AC: `DT-R7`/`DT-R8`, `409 Conflict` message |
| `CAT-13` | **Task** | Implement `CapacityService.validateRulesAndAllocate()` with ACID row lock on `(teamId, eventDate)` | Highest | Relates `CAT-12`; Evidence: PR review + SQL lock check |
| `CAT-14` | **Task** | Build 100-thread concurrency test `TC-NFR05-01` and Guest BVA suite (`149/150/151`) | High | Relates `CAT-12`; Evidence: Test logs (`1` pass, `99` `409` reject) |
| `CAT-19` | **Bug** *(Illust.)* | `DEF-06`: Simultaneous confirms bypass pre-check before DB lock acquired | Highest | Blocks `CAT-12`; Repro steps + `TC-NFR05-01` retest required |

---

## 8. Comparisons, Advantages & Limitations *(Level 4: Critical Analysis)*

### 8.1 Jira Issue Types Compared (`Day 26 §5, p. 3`)

| Work Item | Primary Perspective | Typical Duration / Scope | Closure Condition |
|---|---|---|---|
| **Epic** | Business Capability / Goal | Spans multiple Sprints or weeks | All child Stories delivered & verified |
| **Story** | End-User Value / Outcome | Fits comfortably within 1 Sprint | Acceptance Criteria + DoD satisfied |
| **Task** | Technical / UI / QA Implementation | Hours to 1–2 days | Technical output peer-reviewed & verified |
| **Bug** | Deviation (Actual ≠ Expected) | Varies by severity | Root cause fixed, retested, regression passed |

### 8.2 Documentation & Jira Tracking: Advantages vs. Limitations

| Advantages | Limitations & Failure Modes |
|---|---|
| Preserves engineering rationale (`DECISION_LOG.md`) long after meetings end. | Unowned docs go stale rapidly, misleading new engineers worse than having no doc at all. |
| Visual Jira boards expose hidden blockers and dependencies early (`Day 26 §7`). | Treating Jira ticket count as developer productivity incentives micro-ticket bloat (`Day 26 §5`). |
| Stable naming + traceability links connect SRS → Design → Code → Tests cleanly. | A green `Done` status in Jira creates dangerous false confidence if DoD verification is skipped (`Day 26 p. 4`). |

---

## 9. Common Misconceptions & Examination Mistakes

1. **Mistake: *"Longer documentation earns higher marks—copy-paste boilerplate everywhere."***
   - *Correction (`Day 26 §1, p. 1`):* Boilerplate hides critical rules. Examiners and engineers value concise, unambiguous specs tied directly to diagrams and tests.
2. **Mistake: *"A Decision Record only needs to state what we chose (e.g., 'Defer Customer Portal')."***
   - *Correction (`Day 26 §2, p. 2`):* Without the **reason**, **date**, and **consequences/trade-offs**, future readers (and viva examiners!) cannot verify whether the decision was sound.
3. **Mistake: *"Put sample test credentials, API tokens, or real client phone numbers inside Jira Bug tickets so developers can test faster."***
   - *Correction (`Day 26 §2, §6, pp. 2–3`):* **Security violation!** Never expose passwords, API keys, or real personal data in docs or tickets; always use synthetic test accounts (`Day 29 p. 4`).
4. **Mistake: *"Show mocked/planned slides as if they were running production software during the presentation."***
   - *Correction (`Day 26 §3, p. 2`):* Dishonest presentation destroys credibility immediately. Always distinguish proposed design/illustrative metrics from live executed features.
5. **Mistake: *"Once code is pushed, drag the Jira card to `Done` right before the presentation."***
   - *Correction (`Day 26 §7, p. 4`):* Never update the board cosmetically before presentations, and never mark `Done` without DoD evidence (review + test results).

---

## 10. Engineering-Level Insights & Judgement *(Level 5: Professional Engineering Judgement)*

1. **Why Decision Records Are High-Leverage Engineering Artefacts:**
   Code tells you *what* a system currently does; **Decision Records (`DEC-01`–`DEC-08`)** tell you *why alternatives were rejected*. Without `DEC-02`, a future developer might blindly add a customer portal onto Release 1's unfinished pricing tables. Without `DEC-06`'s architectural note, someone might merge `Quotation` and `CapacityAllocation` into one tight God-class. Recording *Decision + Reason + Date + Consequences* protects architectural integrity over time.
2. **The Trap of "Ticket Theater" in Jira:**
   Bad teams optimize Jira boards to look tidy—hiding blockers, splitting one 2-hour fix into 5 subtasks, or marking Stories `Done` while Bugs remain open in another hidden list. Disciplined teams link Bugs directly as blockers to their parent Stories (`CAT-19 blocks CAT-12`), enforce DoD strictly, and treat Jira as an **honest mirror of engineering reality**.

---

## 11. Difficult Viva Questions & Detailed Model Answers *(Level 5: Day 30 4-Part Pattern)*

### VQ-29.1: *"How do you prevent CaterPro's documentation and Jira board from going out of sync with the actual software?"*
1. **Define:** Documentation governance aligns artefacts with product state through clear ownership, stable versioning, and review triggers (`Day 26 §1–2`), while **Board Hygiene** requires updating work items only on real state transitions backed by evidence (`Day 26 §7`).
2. **Explain How:** Answering the **5 Governance Questions** assigns a specific owner and review event to every document; making *"Documentation updated where necessary"* an explicit **Definition of Done** criterion prevents any Jira Story from reaching `Done` while specs or release notes lag behind.
3. **Apply to CaterPro:** In CaterPro, whenever a threshold like `≥ 25%` advance (`ASM-04`) or a Decision like Customer Portal deferral (`DEC-02`) changes, our Change Control step requires updating `01_SRS_CaterPro.md`, `REQUIREMENTS_TRACEABILITY.md`, and `05_Test_Plan_and_Evidence.md` together under updated document version numbers.
4. **Justify / Limitation:** Keeping docs concise and linked rather than overly bloated lowers update friction; *limitation:* manual traceability requires discipline unless paired with automated CI links between Git commit IDs and Jira keys.

### VQ-29.2: *"In Jira, when should you create a Story versus a Task versus a Bug for CaterPro?"*
1. **Define:** A **Story** captures a user-visible capability with business value; a **Task** captures supporting technical, UI, or quality work; a **Bug** records an unexpected defect where actual behaviour violates expected behaviour (`Day 26 §4–5, p. 3`).
2. **Explain How:** Stories answer *"What value does a user gain?"* and sit in the Product Backlog for Product Owner ordering. Tasks break down *how* engineers build/test that Story. Bugs capture regression or failure evidence with reproduction steps.
3. **Apply to CaterPro:** *"Sales Staff can issue a locked price-snapshot PDF quote (`FR-03`)"* is a **Story**; *"Implement `exportPDF()` template engine"* and *"Write `TC-FR03-01` master-price-isolation test"* are **Tasks**; *"Issued quote rate jumped from ₹650 to ₹720 after Owner edited `PriceSchedule` (`DEF-08`)"* is a **Bug**.
4. **Justify / Limitation:** Separating user outcomes from technical work lets stakeholders prioritize value without deciphering database jargon, while keeping Bugs distinct makes defect leakage measurable; *trade-off:* over-creating tiny Tasks for trivial edits creates board noise (`Day 26 §5`).

### VQ-29.3: *"How do you structure Slide 7 (Demonstration) and Slide 8 (Testing & Evidence) for a documentation-first project like CaterPro without misleading the examiner?"*
1. **Define:** Day 26 §3 requires a presentation to tell an honest story backed by verified evidence, explicitly distinguishing completed artefacts from mocked or planned work (`p. 2`).
2. **Explain How:** Instead of pretending screenshots of HTML mockups are a live database, the presenter frames the demo as a **design & verification walkthrough** and separates **designed test artefacts** from **illustrative simulation metrics**.
3. **Apply to CaterPro:** On Slide 7, we trace one concrete scenario (*300-guest wedding confirmation*) step-by-step across `Use Case` → `Sequence 04` → `State Machine`. On Slide 8, we show real completed **BVA (15 cases)** and **Decision Table (`DT-R1`–`DT-R8`)** logic, then clearly label our `2.25 defects/KLOC` and `90.0% DRE` figures as an **Illustrative Pre-Implementation Simulation (`ASM-08`, `DEC-01`)**.
4. **Justify / Limitation:** Transparent disclosure earns maximum academic trust (`AGENTS.md` §5.E); *limitation:* real concurrency timing (`NFR-04`, `NFR-05`) can only be proved post-implementation during Activity `G`.

---

## 12. Chapter Summary & Quick Revision Notes

- **5 Documentation Questions:** *Who is it for? Why does it exist? Who owns it? Where is the current version? When should it be reviewed?* (`Day 26 §2`).
- **Decision Record Formula:** `Decision + Reason + Date + Consequences` (never just the final answer).
- **10-Slide Storyline:** Title → Problem → Objectives/Scope → Stakeholders/Reqs → Design → Implementation → Demo → Testing/Evidence → Project Management → Conclusion (`Day 26 §3`).
- **Jira Hierarchy:** `Requirement → Epic → Story (User Value + AC) → Task (Technical/QA Work) → Bug (Repro + Expected vs Actual)` (`Day 26 §5–6`).
- **9-Field Jira Issue:** Summary, Description, AC, Priority, Assignee, Status, Estimate, Links, Evidence (**zero secrets/PII!**).
- **Board Integrity:** `Jira Done ≠ Proven Quality` without code review, tests, and Definition of Done (`Day 26 §7`).

---

## 13. Practice Questions with Full Solutions

### PQ-29.1 *(Governance & Decision Record Writing)*
**Question:** Rewrite this poor engineering note into a proper Day 26 Decision Record: *"We will use ACID locks in CaterPro instead of disabling the Confirm button in React."*  
**Solution:**  
- **Decision:** Enforce Large/Standard Kitchen Team double-booking protection (`FR-05`, `NFR-05`) using server-side ACID database row locks on `(teamId, eventDate)` inside `CapacityService`, rather than relying solely on UI button disabling.  
- **Reason:** Browser UI checks can be stale or bypassed when two Sales Staff click "Confirm Booking" at the same millisecond for the single Large Kitchen Team (`Day 28 p. 2`).  
- **Date:** 2026-12-04 (`DEC-06` / `NFR-05`).  
- **Consequences:** `BookingService` and `CapacityService` must handle transactional rollbacks (`CapacityConflictException` → HTTP `409 Conflict`), and Activity `G` Testing must execute a 100-thread race test (`TC-NFR05-01`).

### PQ-29.2 *(Jira Decomposition — Hospital / CaterPro Pattern)*
**Question:** Break CaterPro Requirement `FR-07` (*"Advance Deposit ≥ 25% required before Booking Confirmation"*) into 1 Epic, 2 Stories, 3 Tasks, and 1 illustrative Bug.  
**Solution:**  
- **Epic:** `Advance & Balance Payment Governance` (`FR-07`).  
- **Story 1:** *As Sales Staff, I want to record advance/balance payment receipts against a booking so remaining balance updates automatically.*  
- **Story 2:** *As Sales Staff, I want CaterPro to block booking confirmation if verified advance is `< 25%` so unpaid speculative events never lock the Large Kitchen Team.*  
- **Task 1:** Implement `PaymentRecord.verifyMinimumAdvance(totalAmount)` and unique `referenceNo` DB index.  
- **Task 2:** Integrate advance verification guard into `BookingService.confirmBooking()` (`Sequence 04`).  
- **Task 3:** Write EP & boundary test cases (`24.99%` blocked vs `25.00%` allowed, duplicate receipt blocked).  
- **Bug (Illustrative):** `DEF-05` — Rounding bug converts `24.96%` advance (`₹24,960` of `₹1,00,000`) to `25%` and improperly triggers `CONFIRMED`. *(Includes repro inputs, expected vs actual, and retest link.)*

---

## 14. Source Traceability Log

| Section / Concept | Primary Source File & Exact Heading / Page | Attribution Classification |
|---|---|---|
| Documentation purpose & 7 core project artefact types | `Day_26_Project_Documentation_Presentation_and_Jira_Workflows_Student_Book.pdf` — `§1` (p. 1) | `[College-Sourced]` |
| 5 Governance Questions & 6 Documentation Standards (incl. Decision Record format) | `Day_26_..._Student_Book.pdf` — `§2` (pp. 1–2) | `[College-Sourced]` |
| 10-Slide Project Presentation guide & 5 presentation practices | `Day_26_..._Student_Book.pdf` — `§3` (p. 2) | `[College-Sourced]` |
| Jira concepts, Epic/Story/Task/Bug decomposition & 9-field Issue Anatomy | `Day_26_..._Student_Book.pdf` — `§4`–`§6`, `§9` (pp. 2–5) | `[College-Sourced]` |
| Workflow statuses, Board Hygiene & *"Jira status alone does not prove quality"* warning | `Day_26_..._Student_Book.pdf` — `§7` (p. 4) | `[College-Sourced]` |
| Traceability Coverage % and WIP Sanity indicators | Standard Agile Kanban/Traceability metrics | `[Supplementary SE Standard]` |
| CaterPro governance docs, `DEC-01`..`DEC-08`, 10-slide honesty & Jira mapping | `01_SRS_CaterPro.md`, `DECISION_LOG.md`, `REQUIREMENTS_TRACEABILITY.md`, `05_Test_Plan_and_Evidence.md` | `[Case Study Fact & Project Deliverable]` |
