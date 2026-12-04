# Chapter 09: The Requirements Engineering Process

**Chapter Metadata**
- **Chapter Number:** 09 of 32
- **Official Syllabus Module & Topic:** Module II — Requirements Engineering (`Requirement Engineering Process`)
- **Primary College Source PDF:** `Day_9_Requirements_Engineering_Process_Student_Book.pdf` (Pages 1–10; Sections 1–16)
- **Cross-Referenced College Sources:** `Day_10`–`Day_14` (Module II Deep Dives), `Day_30` §4 (4-Part Viva Pattern, p. 2)
- **Related CaterPro Deliverables:** [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) | [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md) | [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md) (`DEC-02`, `DEC-03`)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Define **what a requirement is** (capability, behavior, service, or constraint) and separate *what* stakeholders need from *how* developers code it.
2. Explain **why Requirements Engineering (RE) matters** and why projects with brilliant programmers still fail without disciplined RE.
3. Trace all **6 iterative stages of the Requirements Engineering Process** (`Inception/Feasibility`, `Elicitation`, `Analysis & Negotiation`, `Specification`, `Validation`, `Requirements Management`) along with each stage's main question and concrete output.
4. Distinguish **Verification** from **Validation** in a requirements context.
5. Describe how **Requirements Traceability Matrices (RTM)** and **Change Control Workflows** manage evolving requirements safely.
6. Apply the 6-stage RE process step-by-step to both the College Event Management System (**CEMS**) and **CaterPro (Case Study 130, Activity A — 5 days)**.

---

## 2. Prerequisite Knowledge

Before starting Module II, you should understand:
- **SDLC Phase 2 (Chapter 02 / Day 2):** Why requirements sit before design and implementation.
- **Software Characteristics & Principles (Chapter 08 / Day 8):** Why software changes ripple into downstream rework (`§5.4`) and why traceability (`§3.6`) & early verification (`§3.8`) reduce defects.

---

## 3. Absolute Beginner Explanation & Real-World Analogy (Level 1)

Imagine hiring the finest construction engineers in the country and saying simply: **"Build me a nice house."** (`Day 9` §3, pp. 2–3).

They start pouring concrete immediately. Three months later, you visit the site and shout:
- *"Wait—where is the third bedroom for my parents?"*
- *"Why is the kitchen upstairs? My grandmother cannot climb stairs!"*
- *"This marble floor already blew past my entire budget!"*

Breaking concrete walls after construction costs **ten times more** than erasing a pencil line on a blueprint before digging the foundation.

Software suffers the exact same fate—only worse because software is invisible. A team can write clean, modern code using brilliant frameworks and still **fail completely** if they build the wrong system (`Day 9` §3, p. 2). **Requirements Engineering (RE)** is the disciplined process of talking to everyone affected, separating true needs from vague wishes, checking what is actually feasible within budget and time, writing a clear shared agreement, testing whether the agreement reflects reality, and controlling changes calmly once building begins.

---

## 4. Technical Definitions & Core Problem Solved (Level 2)

### 4.1 Core Definitions (`Day 9` §1–2 & §15, pp. 2, 9)
- **Requirement:** A statement of a **capability, service, behavior, or constraint** that a software system must satisfy. Good requirements describe *what stakeholders need*—not prematurely locking *how* programmers implement it (`Day 9` §2, p. 2).
- **Requirements Engineering (RE):** The disciplined, iterative process of **discovering, analyzing, documenting, validating, and managing** what a software system must do and the constraints under which it must operate (`Day 9` §1 Key Idea, p. 2).
- **Stakeholder:** Any person, role, or organization that affects the system, is affected by it, or has a legitimate interest in its outcome (`Day 9` §15, p. 9).
- **Feasibility Study:** An assessment of whether a proposed solution is practical and worthwhile across technical, economic, operational, schedule, and legal dimensions (`Day 9` §5, §15, pp. 3–4, 9).
- **SRS (Software Requirements Specification):** A structured, formal document recording agreed requirements, interfaces, constraints, and acceptance criteria (`Day 9` §8, §15, pp. 5–6, 9).
- **Requirements Validation:** Checking whether documented requirements accurately represent genuine stakeholder needs and can be tested (`Day 9` §9, p. 6).
- **Traceability / RTM:** Connecting each requirement backward to its stakeholder origin and forward to design, code, and test cases inside a **Requirements Traceability Matrix** (`Day 9` §10, p. 7).

### 4.2 Six Problems RE Solves (`Day 9` §3, p. 2)
1. **Shared Understanding:** Sponsors, end users, admins, and developers agree on the exact problem before coding.
2. **Reduced Rework:** Ambiguities and contradictions surface on paper while cheap to fix.
3. **Better Planning:** Scope, effort, skills, dependencies, and CPM timelines become estimable.
4. **Testability:** Every essential expectation translates into observable pass/fail verification.
5. **Scope Control:** New feature ideas ("scope creep") pass through structured impact evaluation rather than sneaking in silently.
6. **Traceability:** Every feature links cleanly to business value and test evidence.

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles (Level 3)

### 5.1 Why RE Is Iterative—Not a One-Way Conveyor Belt (`Day 9` §4, p. 3)

A dangerous beginner assumption is thinking RE runs strictly in one straight line (`Stage 1 → 2 → 3 → 4 → 5 → 6` and never looking back). In reality, **RE stages interact continuously**:
- **Validation (`Stage 5`)** often uncovers a missing stakeholder or edge rule, looping the analyst back to **Elicitation (`Stage 2`)**.
- A **Change Request (`Stage 6`)** triggers fresh **Analysis (`Stage 3`)**, updated **Specification (`Stage 4`)**, and **Re-Validation (`Stage 5`)**.

```mermaid
flowchart LR
    S1["1. Inception and Feasibility"] --> S2["2. Requirements Elicitation"]
    S2 --> S3["3. Analysis and Negotiation"]
    S3 --> S4["4. Requirements Specification (SRS)"]
    S4 --> S5["5. Requirements Validation"]
    S5 --> S6["6. Requirements Management"]
    S5 -. "Omissions / Conflicts Found" .-> S2
    S6 -. "Approved Change Request" .-> S3
```

*Figure 9.1: Iterative 6-Stage Requirements Engineering Process (`Day 9` §4, p. 3).*

### 5.2 Stage-by-Stage Breakdown (`Day 9` §4–10, pp. 3–7)

| Stage | Core Question Answered | Key Activities | Primary Concrete Outputs |
|---|---|---|---|
| **1. Inception & Feasibility** | *Why is the system needed, and is it realistic to build?* | Define problem, business objective, boundaries, assumptions, initial success metrics; check **5 feasibility dimensions**: Technical, Economic, Operational, Schedule, Legal/Policy. | Problem statement, initial scope boundary, Feasibility findings |
| **2. Requirements Elicitation** | *Who are the stakeholders and what do they need?* | Identify all stakeholder groups (not just the buyer!); combine **Interviews, Surveys, Observation, Document Analysis, Workshops, Prototypes**; ask neutral open-ended questions (never leading questions!). | Stakeholder list, interview notes, observations, raw candidate needs |
| **3. Analysis & Negotiation** | *Are needs clear, consistent, prioritized, and achievable?* | Classify (`FR`, `NFR`, Interface, Data, Constraint); resolve contradictions; uncover edge cases; model workflows; prioritize via **MoSCoW** (`Must`, `Should`, `Could`, `Won't`). | Analysed requirements, resolved conflicts, MoSCoW priorities, models |
| **4. Requirements Specification** | *How do we document agreed rules precisely?* | Assign unique IDs (`FR-01`, `NFR-01`); write clear singular statements avoiding untestable buzzwords (`"fast"`, `"user-friendly"`); compile **SRS** with acceptance criteria. | Versioned **SRS**, use cases, unique Requirement IDs |
| **5. Requirements Validation** | *Are these the RIGHT requirements, and can we test them?* | Conduct **Reviews/Walkthroughs, Prototyping, Test-Case Derivation, Model Validation, Acceptance Criteria Reviews** against the 7-point quality checklist. | Review findings log, corrections, **Approved Baseline SRS** |
| **6. Requirements Management** | *How are changes & links controlled over time?* | Run formal **Change-Control Workflow** (`Request → Impact Analysis → Cost/Schedule Check → Authorized Decision → Update SRS/Design/Tests → Communicate`) and maintain **RTM**. | Version history, Change Log, **RTM**, updated statuses |

### 5.3 Seven Qualities of a Good Requirement (`Day 9` §8, p. 6)
Every requirement inside an SRS must be:
1. **Clear** (unambiguous—two engineers interpret it identically),
2. **Necessary** (supports an actual stakeholder goal, rule, or constraint),
3. **Feasible** (achievable within budget, schedule, and tech),
4. **Consistent** (never contradicts another requirement),
5. **Verifiable** (testable via observable pass/fail evidence),
6. **Traceable** (uniquely ID'd and linked upstream/downstream),
7. **Appropriately Prioritized** (e.g., MoSCoW tag).

### 5.4 Verification vs. Validation (`Day 9` §9, pp. 6–7)
- **Verification** checks *"Are we building/specifying the work product **correctly**?"* (e.g., checking SRS formatting, unique IDs, zero contradictory rules).
- **Validation** checks *"Are we specifying the **right system** that solves real stakeholder needs?"* (e.g., Sales Staff confirming a draft workflow actually eliminates Word price errors).

---

## 6. Quantitative Context: Early Defect Cost & Feasibility Math

> [!NOTE]
> **Topic Nature:** The RE Process (`Day 9`) is **primarily procedural and analytical**. While `Day 9` itself presents no algebraic equations, standard Software Engineering economics `[Supplementary SE Standard]` explains mathematically *why* `Day 9` §3 stresses *"Reduced rework: misunderstandings are discovered earlier, when they are cheaper to correct."*

### Relative Cost of Defect Correction Across SDLC Phases `[Supplementary SE Standard — Boehm]`
Empirical industry studies (e.g., Boehm's Cost-of-Change curve) consistently show that correcting a requirements misunderstanding multiplies dramatically by phase:
- Caught in **Requirements / Validation (`Stage 5`)**: **1× baseline effort** (editing 1 sentence in SRS `FR-04`).
- Caught in **Design / Coding**: **5×–10× effort** (redesigning classes, database tables, and UI).
- Caught in **System Testing**: **10×–20× effort** (re-coding, re-integrating, re-running test suites).
- Caught **Post-Release in Production**: **50×–100×+ effort** (emergency patches, corrupted booking cleanup, angry wedding clients, contract penalties).

In CaterPro, catching the missing `149 vs. 150` guest threshold or the `+25`-day Customer Portal conflict during **Activity `A` (Requirements, 5 days)** takes **hours** of discussion—whereas discovering it after coding `Booking & Capacity (D, 12d)` would shatter the 32-day schedule!

---

## 7. Practical Examples

### 7.1 General Example (Non-CaterPro): University Library Seat-Reservation App
- **Stage 1 (Inception):** Students fight over quiet exam seats; goal = fair digital seat booking; constraint = campus SSO login.
- **Stage 2 (Elicitation):** Observe library desks—discover students leave backpacks for 3 hours without sitting (*hidden workaround!*).
- **Stage 3 (Analysis):** Conflict between students wanting unlimited holds and librarians wanting maximum capacity. Negotiate 15-minute QR check-in expiry!
- **Stage 4 (Specification):** `FR-03: System shall release seat reservation automatically if QR check-in does not occur within 15 minutes of slot start.`
- **Stage 5 (Validation):** Walk through rules with 5 students & 2 librarians; derive pass/fail check-in boundary test (`14 min` vs. `16 min`).
- **Stage 6 (Management):** Mid-semester, Dean requests *"faculty priority desks"* → Change Request logs impact on DB rules, UI filters, and test suite before approval.

### 7.2 College Note Running Example: CEMS From Idea to Requirements (`Day 9` §11, pp. 7–8)
`Day 9` walks CEMS cleanly across Steps A–F:
- **Step A (Problem & Success):** Events scattered across chat groups and spreadsheets → Goal: one reliable portal; Initial out-of-scope: online payments excluded unless approved.
- **Step B (Discover Needs):** Interview student, faculty coordinator, admin; observe actual registration; review existing approval forms.
- **Step C (Analyse & Prioritise):** Resolve Student (*register anytime*) vs. Coordinator (*close at capacity*) conflict → `FR-03` rejects full events clearly. Apply MoSCoW (`Must`: view/register/capacity; `Should`: email confirm; `Could`: recommendations; `Won't now`: online payments).
- **Step D (Specify):** Write SRS with IDs (`FR-01`, `FR-02`, `FR-03`, `NFR-01` load `≤ 2s` for `95%` requests, `SEC-01` coordinator role check).
- **Step E (Validate):** Walkthrough with students/coordinators/IT; derive tests (`TC-REG-02`, `TC-CAP-01`, `TC-PERF-01`).
- **Step F (Manage Changes):** When coordinator asks *"Allow students to cancel registrations?"* post-approval (`Day 9` §10, p. 7), analyst first checks: *deadline? auto-reopen capacity? notify coordinator? affected screens/tests?* before accepting!

### 7.3 Direct CaterPro Case Study 130 Application
Look how **CaterPro's 5-day Activity `A` (Requirements)** executed all 6 `Day 9` RE stages cleanly inside [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md):

| `Day 9` RE Stage | Concrete Execution in CaterPro (Case Study 130) | Evidence Artefact |
|---|---|---|
| **1. Inception & Feasibility** | Diagnosed `18%` stale Word prices across `600` events (`₹9,72,000/yr` loss) & `2` Large Kitchen Team diary double-bookings; evaluated **5 feasibility dimensions** on the `+25`-day Customer Portal (`DEC-02`)—concluding Schedule & Operational feasibility require Release 1 internal focus (`32` working days). | `04_Business_Case_and_Scope_Decision.md`; `DECISION_LOG.md` |
| **2. Elicitation** | Consulted **Owner**, **Sales Staff**, **Kitchen Team Lead**, and **Customers** (via inquiry/complaint records) using structured/semi-structured interviews and inspection of Word templates, 3 conflicting Excel rate sheets (`ISS-04`), and the physical booking diary. | `01_SRS_CaterPro.md` §5.1 |
| **3. Analysis & Negotiation** | Resolved **Owner vs. Staff scope conflict (`ISS-03`)** (`Portal vs. Internal First`) via `DEC-02`; documented explicit boundary assumptions (`ASM-02`: `20–149`/`150–1,000` guests; `ASM-03`: `3–365d`; `ASM-04`: `≥ 25%` advance); categorized priority via **MoSCoW** (`13 Must`, `3 Should`, `1 Could`, `1 Won't Have`). | `01_SRS_CaterPro.md` §3.4 & §4; `ASSUMPTIONS_REGISTER.md` |
| **4. Specification** | Authored **IEEE 830 + Day 13 dual-compliant SRS (`CATERPRO-SRS-v1.0`)** containing **exact 11 FRs (`FR-01`–`FR-11`)** and **exact 6 measurable NFRs (`NFR-01`–`NFR-06`)** with zero vague buzzwords. | `01_SRS_CaterPro.md` §3.2–§3.3 & Appendix A |
| **5. Validation** | Checked every requirement against Day 9's 7-point checklist; derived concrete BVA (`19,20,21`, `149,150,151`, `999,1000,1001`), EP, 8-rule Decision Table (`DT-R1`–`DT-R8`), and 100-thread race tests to prove every FR/NFR is verifiable. | `05_Test_Plan_and_Evidence.md` |
| **6. Management** | Established bidirectional **RTM** (`REQUIREMENTS_TRACEABILITY.md`, `RTM_CaterPro.xlsx`), versioned baseline (`v1.0`), and change-control workflow protecting CPM float (`7/8` tasks critical!). | `REQUIREMENTS_TRACEABILITY.md`; `01_SRS_CaterPro.md` §5.2 |

---

## 8. Comparisons, Advantages & Limitations (Level 4)

### 8.1 Requirements Specification vs. Design vs. Validation (`Day 9` §4, §8–9)

| Activity | Primary Focus | Typical Trap When Confused |
|---|---|---|
| **Elicitation** | Discovering real needs & hidden workarounds from humans/artefacts | Copying user feature wishes blindly without asking *why* |
| **Analysis** | Resolving conflicts, exposing edge rules, prioritizing (`MoSCoW`) | Leaving contradictions (e.g., Portal vs. 32d deadline) unresolved |
| **Specification** | Recording clear, verifiable statements (`SRS`) | Writing design/SQL choices instead of behavior, or vague words (`"fast"`) |
| **Validation** | Proving the SRS describes the *right* testable system | Treating validation as simple spelling/grammar proofreading! (`Day 9` §9) |

### 8.2 Benefits & Limitations of Formal 6-Stage RE
- **Advantages:** Dramatically cuts expensive mid-coding rework; establishes objective acceptance criteria for QA; prevents silent scope creep.
- **Limitations:** Heavy upfront RE documents cannot anticipate *every* future user preference in unfamiliar UI domains (hence pairing formal RE with prototypes in `Stage 5` and iterative Release 2 scoping). Over-documenting trivial internal admin screens wastes schedule days.

---

## 9. Common Misconceptions & Examination Mistakes (`Day 9` §12, p. 8)

All six deadly mistakes explicitly highlighted in `Day 9` §12 (p. 8):
1. **Assuming the user's proposed solution is the real need:** If a salesperson says *"Give us a Customer Portal,"* asking *why* reveals the real root problems are stale Word prices and diary clashes—which a portal alone won't cure!
2. **Writing vague, untestable requirements:** Words like `"fast"`, `"simple"`, `"secure"`, or `"user-friendly"` invite disputes between developers and testers (`Day 9` §8, p. 6).
3. **Talking only to the sponsor:** Interviewing only the Owner misses daily quotation shortcuts used by Sales Staff and capacity bottlenecks lived by the Kitchen Team Lead.
4. **Ignoring exceptions & edge cases:** Failing to ask what happens on *cancellations, expired holds, duplicate payments, or simultaneous large-team clicks*.
5. **Treating the SRS as unchangeable:** Refusing all legitimate change requests creates "shadow workarounds"; changes must be *controlled* via impact analysis (`Stage 6`), not forbidden.
6. **Validating only at the end:** Discovering misunderstood rules after coding `Booking (D, 12d)` wastes weeks; validate iteratively during Activity `A`.

---

## 10. Engineering-Level Insights & Judgement (Level 5)

A subtle master-level insight connects **Module II (RE Process)** directly to **Module V (CPM Scheduling)**:
In CaterPro, `Requirements (Activity A)` lasts **only 5 working days**, yet it feeds **both** critical branches (`B: Master Data` and `D: Booking & Capacity`). If an amateur analyst cuts corners during those 5 days—say, failing to verify the `150`-guest threshold (`ASM-02`), failing to reconcile the `Customer Portal (+25d)` scope conflict (`DEC-02`), or writing vague NFRs—then `Booking & Capacity (D, 12d)` builds flawed logic, **CP-2 slips**, and **Activity `G (Testing)` explodes**. Tight, high-signal 5-day RE is the single highest-leverage schedule protector in CaterPro!

---

## 11. Difficult Viva Questions & Detailed Model Answers (Day 30 4-Part Pattern)

### Q1. Why is the Requirements Engineering Process called "iterative" instead of strictly sequential?
- **(1) Define:** The **RE Process** comprises 6 core stages: Inception/Feasibility, Elicitation, Analysis & Negotiation, Specification, Validation, and Management (`Day 9` §4, p. 3).
- **(2) Explain How:** Although stages follow a logical baseline flow, real discovery uncovers surprises: **Validation (`Stage 5`)** frequently reveals omitted exceptions or forgotten stakeholders, looping back to **Elicitation (`Stage 2`)**, while **Management (`Stage 6`)** change requests loop back into **Analysis (`Stage 3`)** and **Specification (`Stage 4`)** (`Day 9` §4, p. 3).
- **(3) Apply to CaterPro:** During CaterPro SRS review/validation (`Stage 5`), checking testability for guest capacity (`FR-04`) revealed that `SWE PS 1.png` mentioned *"only large kitchen team"* without numeric guest cutoffs—forcing an iterative loop back to stakeholder domain clarification and formalizing `ASM-02` (`20–149` / `150–1,000`) and `ASM-03` (`3–365` days) in `ASSUMPTIONS_REGISTER.md`.
- **(4) Justify / Trade-off:** Embracing iteration inside Activity `A` catches missing assumptions while edits take minutes, whereas pretending RE is a rigid one-way conveyor belt freezes flaws into `Booking (D)` and `Quotation (C)`.

### Q2. Distinguish between "Requirements Verification" and "Requirements Validation". How did you perform both in CaterPro?
- **(1) Define:** **Verification** checks whether the SRS and requirement artefacts were written *correctly* against structural quality rules; **Validation** checks whether the requirements describe the *right system* that genuinely satisfies stakeholder needs (`Day 9` §9, pp. 6–7).
- **(2) Explain How:** Verification uses checklists (unique IDs, zero ambiguous adjectives, non-contradictory statements, RTM links); Validation engages real stakeholders through walkthroughs, prototypes, model checks, and test-case derivation to confirm real-world operational fit.
- **(3) Apply to CaterPro:** In CaterPro, we **verified** `01_SRS_CaterPro.md` by confirming all 11 FRs and 6 NFRs have unique IDs, MoSCoW priorities, zero vague phrases (no *"shall be fast"*), and 100% RTM links in `REQUIREMENTS_TRACEABILITY.md`. We **validated** the requirements by tracing Sales Staff, Kitchen Lead, and Owner workflows against Activity/State models (`05_activity`, `06_state`) and deriving BVA/Decision Table tests (`05_Test_Plan_and_Evidence.md`).
- **(4) Justify / Trade-off:** Passing only verification yields a grammatically spotless SRS for the wrong system; combining both ensures technical precision *and* business fitness.

### Q3. Why is "leading a stakeholder" during elicitation dangerous, and how does Stage 3 (Analysis) fix raw elicitation conflicts?
- **(1) Define:** A **leading question** suggests a preconceived answer rather than uncovering genuine user workflow needs (`Day 9` §6, p. 5); **Analysis & Negotiation (`Stage 3`)** converts messy, contradictory raw findings into consistent, prioritized requirements (`Day 9` §7, p. 5).
- **(2) Explain How:** Asking *"You want a Customer Portal right away, right?"* pressures stakeholders into agreeing with a costly technical choice before root problems are analyzed. Open neutral questions expose actual pain points, and Stage 3 resolves competing stakeholder wants via feasibility trade-offs and MoSCoW negotiation.
- **(3) Apply to CaterPro:** When the Owner floated the online Customer Portal (`+25d`) while Sales/Kitchen wanted internal workflows stabilized (`ISS-03`), Stage 3 Analysis separated the business goal (accurate fast quotes) from the premature UI channel, recording formal deferral `DEC-02` (`Won't Have This Time` in Release 1) while satisfying customer needs via clean PDF exports (`FR-03`).
- **(4) Justify / Trade-off:** Honest negotiation protects the 32-day schedule and avoids exposing broken master prices online, though it requires clear communication to keep the Sponsor aligned (`04_Business_Case`).

### Q4. If the Catering Owner asks for a new feature *after* SRS v1.0 approval, what exact Requirements Management (`Stage 6`) steps must occur?
- **(1) Define:** **Requirements Management (`Stage 6`)** controls post-baseline requirement changes so scope, schedule, design, and tests remain synchronized (`Day 9` §10, p. 7).
- **(2) Explain How:** Following `Day 9`'s Change-Control Workflow: (1) log Change Request, (2) run Impact Analysis (technical, CPM schedule, cost, risk), (3) obtain authorized decision (approve/defer/reject), (4) update SRS version & linked design/code/test artefacts via RTM, and (5) communicate & re-verify (`Day 9` §10, p. 7).
- **(3) Apply to CaterPro:** Because `7 of 8` CaterPro tasks lie on dual 32-day critical paths (`A→B→C→G→H` and `A→D→E→G→H`), adding any new capability to `C`, `D`, or `E` directly delays Day 32 Go-Live (`M4`). Using `REQUIREMENTS_TRACEABILITY.md`, we immediately trace which UML diagrams, database locks, and test cases (`TC-*`) would break before the Owner signs off—likely routing non-critical enhancements to the Release 2 backlog.
- **(4) Justify / Trade-off:** Formal change control prevents silent scope creep (`R-05`) while still accommodating urgent business changes transparently.

---

## 12. Chapter Summary & Quick Revision Notes

- **Requirement =** capability, service, behavior, or constraint (*what*, not *how*).
- **6 RE Stages (`Day 9` §4):** (1) Inception & Feasibility → (2) Elicitation → (3) Analysis & Negotiation → (4) Specification (SRS) → (5) Validation → (6) Management (Change Control + RTM).
- **5 Feasibility Dimensions (`Day 9` §5):** Technical, Economic, Operational, Schedule, Legal/Policy.
- **7 Good Requirement Criteria (`Day 9` §8):** Clear, Necessary, Feasible, Consistent, Verifiable, Traceable, Prioritised.
- **Verification vs. Validation:** *Specified right* vs. *Right system for users*.
- **Change Control (`Day 9` §10):** `CR → Impact Analysis → Cost/Schedule Check → Authorized Decision → Update SRS/RTM/Design/Tests → Verify`.

---

## 13. Practice Questions with Full Solutions

1. **Q1 (`Day 9` Knowledge Check Style):** A stakeholder says: *"The CaterPro quote screen must be super fast and easy so nobody makes mistakes."* Identify what is wrong with this requirement and rewrite it into verifiable SRS-grade requirements.
   - **Solution:** It bundles two vague, subjective adjectives (`"super fast"` and `"easy"`) plus an absolute claim (`"nobody makes mistakes"`) into one statement without workload or measurement rules (`Day 9` §8, §12). Rewritten cleanly as separate measurable NFRs (matching CaterPro `NFR-04` and `NFR-03`):
     - `NFR-04 (Performance)`: *The 95th percentile (`p95`) server response time for quotation total calculation shall be `≤ 2.0 seconds` under `20` concurrent internal staff sessions.*
     - `NFR-03 (Usability)`: *`≥ 90%` of trained staff shall complete a standard 5-item quote-to-booking confirmation in `≤ 3 minutes` with `≤ 1` recoverable error during UAT.*

2. **Q2 (Stage Classification):** Map each CaterPro activity to the correct `Day 9` RE Stage (`1`–`6`):
   - *(a)* Inspecting the catering company's old Word quotation templates and physical diary.
   - *(b)* Assessing whether adding `+25` dev days for Customer Portal ruins the 32-day schedule.
   - *(c)* Deriving `TC-BVA-G01` (`19` guests) and `TC-DT-08` (Double-book reject) to confirm `FR-04` is testable.
   - *(d)* Logging a post-baseline request to add GST invoice breakdown and tracing impacted classes/tests via RTM.
   - **Solution:** (a) Stage 2 — **Elicitation**; (b) Stage 1 — **Inception & Feasibility** (Schedule/Operational) / Stage 3 Negotiation; (c) Stage 5 — **Validation** (Test-case derivation); (d) Stage 6 — **Requirements Management**.

3. **Q3 (CEMS Change-Control Scenario — `Day 9` §10, p. 7):** After CEMS SRS approval, a faculty coordinator asks: *"Allow students to cancel event registrations."* List **four** impact-analysis questions the RE team must answer before accepting this change.
   - **Solution (per `Day 9` §10, p. 7):**
     1. *Business Rule:* Is cancellation allowed right up until event start, or only before a fixed deadline (e.g., 24 hours prior)?
     2. *Capacity Side-Effect:* When a student cancels, does the freed seat reopen automatically (`RELEASED`) or go to a waitlist?
     3. *Notifications & Reporting:* Must the coordinator receive an alert, and do attendance/capacity reports need a `"Cancelled"` status?
     4. *Downstream Artefact Impact:* Which SRS IDs, UI screens, database constraints, and test cases (`RTM`) must be updated and re-tested?

---

## 14. Source Traceability Log

| Concept / Fact Covered in Chapter 09 | Exact Source Document | Section / Page | Classification |
|---|---|---|---|
| Requirement definition, weak vs. improved examples, why RE matters, house analogy | `Day_9_Requirements_Engineering_Process_Student_Book.pdf` | §1–§3, pp. 2–3 | `[College-Sourced]` |
| Iterative 6-stage RE process, 5 feasibility dimensions, elicitation & good questions | `Day_9_Requirements_Engineering_Process_Student_Book.pdf` | §4–§6, pp. 3–5 | `[College-Sourced]` |
| Analysis/negotiation, MoSCoW, SRS qualities, validation vs. verification, change workflow, RTM | `Day_9_Requirements_Engineering_Process_Student_Book.pdf` | §7–§10, pp. 5–7 | `[College-Sourced]` |
| CEMS Steps A–F walkthrough & 6 Common RE Mistakes | `Day_9_Requirements_Engineering_Process_Student_Book.pdf` | §11–§12, pp. 7–8 | `[College-Sourced]` |
| Relative defect-correction cost curve (`1× → 10× → 100×` downstream rework) | Boehm's Cost-of-Change SE Principle | §6 | `[Supplementary SE Standard]` |
| CaterPro 5-day Activity `A`, `11 FRs + 6 NFRs`, `DEC-02`, `ISS-03`, `ISS-04`, RTM | `01_SRS_CaterPro.md`; `REQUIREMENTS_TRACEABILITY.md`; `06_Risk_Register` | §1–§7 | `[Case Study / Project Deliverable]` |
