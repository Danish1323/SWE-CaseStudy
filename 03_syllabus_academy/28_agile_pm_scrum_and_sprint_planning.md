# Chapter 28 — Agile Project Management, Scrum Framework, and Sprint Planning

| Field | Detail |
|---|---|
| **Chapter** | 28 of 32 |
| **Syllabus Module & Topics** | **Module V: Software Project Management** — `5.11 Agile Project Management`, `5.12 Scrum Framework`, `5.13 Sprint Planning` (`Syllabus/Module 5.png`) |
| **Primary College Source PDF** | `Day_25_Agile_Project_Management_Scrum_and_Sprint_Planning_Student_Book.pdf` (pp. 1–6, §1–§17) |
| **Supporting College PDFs** | `Day_4_Incremental_Model_Student_Book.pdf` (pp. 2–6), `Day_7_Agile_Model_Student_Book.pdf` (pp. 2–5), `Day_12_Requirements_Analysis_Prioritisation_and_Conflict_Resolution_Student_Book.pdf` (p. 4, MoSCoW) |
| **Related CaterPro Deliverables** | [04_Business_Case_and_Scope_Decision.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/04_Business_Case_and_Scope_Decision.md) (§5 `DEC-02`), [03_Project_Plan_and_Schedule.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/03_Project_Plan_and_Schedule.md), [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) (§4 MoSCoW & `FR-EXT-01`), [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md) |

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Explain what **Agile Project Management** is—and debunk the myth that Agile means "no planning or documentation."
2. Compare **Plan-Driven** and **Agile** approaches across six engineering dimensions and identify when hybrid delivery is justified.
3. Describe the **Scrum Framework** completely: its **3 Accountabilities**, **5 Events**, and **3 Artefacts with their 3 Commitments**.
4. Author clear **User Stories** with testable **Acceptance Criteria**, distinguishing Acceptance Criteria from full test cases.
5. Prioritize a **Product Backlog** using business value, risk, urgency, dependencies, and learning rather than stakeholder volume.
6. Calculate **Team Capacity**, **Story Point commitments**, and **Velocity** to plan a realistic **Sprint** anchored by a **Sprint Goal** and a strict **Definition of Done (DoD)**.
7. Apply Scrum directly to **CaterPro's deferred Release 2 Online Customer Portal (`+25` dev days, `DEC-02`)** while explaining why Release 1 (`32` working days) uses plan-driven CPM scheduling.

---

## 2. Prerequisite Knowledge

To get the most from this chapter, ensure you understand:
- **Incremental & Agile Models** ([Chapter 04](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/04_incremental_model.md), [Chapter 07](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/07_agile_model.md)): delivering working slices iteratively rather than one big-bang launch.
- **MoSCoW Prioritisation** ([Chapter 12](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/12_requirements_analysis_moscow_and_conflicts.md)): distinguishing *Must Have* vs. *Won't Have This Time*.
- **Plan-Driven Scheduling (WBS, Gantt & CPM)** ([Chapter 23](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/23_project_management_wbs_and_gantt.md), [Chapter 24](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/24_pert_cpm_and_critical_path_analysis.md)): understanding fixed sequential critical paths vs. adaptive backlog ordering.

---

## 3. Absolute Beginner Explanation & Real-World Analogy *(Level 1: Absolute Beginner)*

### 3.1 The Intuition: Why Big Upfront Plans Sometimes Fail
Imagine you are planning a massive three-day wedding feast for 500 guests, and you lock in the exact menu, spice levels, and seating layout six months before tasting a single dish or checking whether seasonal mangoes will even be in stock. If guests dislike the starter or an ingredient doubles in price, changing a locked master plan becomes painful and expensive.

Now imagine instead that you prepare a **small tasting course every two weeks**, invite the bride and groom (**stakeholders**) to sample it, record what worked and what tasted too salty (**feedback**), adjust the remaining dishes (**backlog reprioritization**), and make sure every dish leaving the kitchen actually meets hygiene and taste standards (**Definition of Done**).

That second approach is **Agile Project Management**. You still plan, budget, check kitchen capacity, and maintain quality standards—you simply **stop pretending you can predict every tiny detail months in advance** when real users haven't even touched the software yet.

### 3.2 Real-World Analogy: Running a Restaurant Test Kitchen with Scrum
Think of **Scrum** as running a disciplined weekly meal-prep kitchen:
- **Product Owner (Head Menu Planner):** Decides *which* dishes matter most to customers and in what order to create them (the **Product Backlog**).
- **Developers (Chefs & Prep Cooks):** Decide *how* to cook, plate, and taste-test the chosen dishes cleanly.
- **Scrum Master (Kitchen Coach):** Keeps workflow bottlenecks out of the way—fixing a broken oven or stopping managers from screaming random mid-shift dish swaps.
- **Sprint (A Fixed 2-Week Cooking Cycle):** Every two weeks, the team commits to one coherent dinner theme (**Sprint Goal**), holds a quick 15-minute morning prep huddle (**Daily Scrum**), lets customers taste the finished plates (**Sprint Review**), and holds a short post-service debrief to fix kitchen bottlenecks (**Sprint Retrospective**).

---

## 4. Technical Definitions & Core Problem Solved *(Level 2: Foundational Definitions)*

### 4.1 Core Problem Solved
Traditional plan-driven management assumes scope can be specified exhaustively before design and coding begin. In software projects where user interfaces, customer behavior, or market rules evolve, locking every feature upfront creates three costly failures:
1. **Delayed Feedback:** Users see the working product only months later, when changing a misunderstood screen requires reworking finished code.
2. **Low-Value Bloat:** Teams spend effort building low-priority features simply because they were written into an early checklist.
3. **Hidden Integration Risk:** Unintegrated code accumulates until final testing, causing last-minute schedule shock.

**Agile Project Management** (`Day 25 §1, p. 1`) solves these problems by delivering usable increments in short timeboxes, inspecting working software frequently with real stakeholders, and adapting priorities as evidence emerges—**without abandoning scope control, quality, risk tracking, or documentation**.

### 4.2 Essential Technical Definitions (`Day 25 §1–9, §16, pp. 1–6`)

| Term | Precise Engineering Definition |
|---|---|
| **Agile Project Management** | An adaptive approach delivering software in small usable increments, using frequent feedback and reprioritization while actively managing scope, quality, risks, and dependencies. |
| **Scrum** | A lightweight framework for solving complex problems through iterative and incremental delivery using defined accountabilities, events, artefacts, and commitments. *(Note: Agile is the broader umbrella; Scrum, Kanban, and XP are specific methods inside it.)* |
| **Product Backlog** | An ordered, evolving single list of all work needed to improve the product, governed by the Product Goal. |
| **Sprint** | A fixed-length iteration of **one month or less** (commonly 1–2 weeks) that serves as the container for all other Scrum events and produces a usable Increment. |
| **Sprint Goal** | A single coherent objective agreed during Sprint Planning that explains *why* the Sprint is valuable and guides trade-offs during execution. |
| **User Story** | A concise description of a capability written from the user's perspective (`As a [user], I want [capability], so that [benefit]`). |
| **Acceptance Criteria (AC)** | Specific, observable conditions that a backlog item must satisfy to be accepted by the Product Owner. |
| **Story Points** | A **relative** team estimate of complexity, uncertainty, and effort for a backlog item—**not** a measure of clock hours. |
| **Capacity** | The actual working time and capability available to the team during a specific Sprint (accounting for leave, holidays, support duties, etc.). |
| **Velocity** | The historical amount of work (typically measured in completed Story Points meeting DoD) delivered per Sprint—used strictly as a **planning aid**, never as a developer ranking metric. |
| **Definition of Done (DoD)** | A formal, shared quality checklist defining the exact state work must reach to count as part of a usable Increment. |

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles *(Level 3: Engineering Mechanics)*

### 5.1 Agile Values & Principles in Engineering Practice (`Day 25 §3, pp. 1–2`)
The **Agile Manifesto** states four comparative value pairs:
- **Individuals and interactions** over *processes and tools*
- **Working software** over *comprehensive documentation*
- **Customer collaboration** over *contract negotiation*
- **Responding to change** over *following a plan*

> [!IMPORTANT]
> **Critical Reading Rule (`Day 25 §3, p. 1`):** The Manifesto explicitly adds that *while there is value in the items on the right, we value the items on the left more.* Agile NEVER means zero documentation, zero processes, or zero planning. It means documentation and plans exist to serve working outcomes—not as bureaucratic substitutes for working software.

Day 25 highlights five practical operating principles (`pp. 1–2`):
1. **Deliver value early:** Release the smallest useful slice that solves a real problem first.
2. **Welcome useful feedback:** Inspect working increments to reorder future priorities objectively.
3. **Collaborate frequently:** Keep developers, testers, users, and business sponsors aligned continuously.
4. **Maintain quality:** Automated testing, readable code, and sustainable pace keep delivery velocity reliable across Sprints.
5. **Inspect and adapt:** Regularly examine *both* the evolving product and the team's internal engineering workflow.

### 5.2 The Scrum Architecture: 3 Accountabilities, 5 Events, 3 Artefacts & 3 Commitments

```mermaid
flowchart LR
    PB["Product Backlog (Commitment: Product Goal)"] --> SP["1. Sprint Planning"]
    SP --> SB["Sprint Backlog (Commitment: Sprint Goal)"]
    SB --> SPRINT["2. Sprint Execution (1 to 4 Weeks)"]
    SPRINT --> DS["3. Daily Scrum (Inspect and Adapt Plan)"]
    DS --> SPRINT
    SPRINT --> INC["Usable Increment (Commitment: Definition of Done)"]
    INC --> SR["4. Sprint Review (Inspect Product with Stakeholders)"]
    SR --> PB
    INC --> RET["5. Sprint Retrospective (Improve Team Process)"]
    RET --> SP
```
*Figure 28.1 — End-to-End Scrum Feedback Loop (`Day 25 §4–6, pp. 2–3`).*

#### A. The 3 Scrum Accountabilities (`Day 25 §4, p. 2`)
A Scrum Team is **cross-functional** (possessing all design, coding, testing, and integration skills needed) and **self-managing** (deciding internally how to accomplish work). Its three accountabilities are:
1. **Product Owner (PO):** Accountable for maximizing product value and ordering the Product Backlog cleanly. *Does NOT* dictate low-level technical architecture or micro-manage developer tasks.
2. **Scrum Master (SM):** Accountable for establishing Scrum as understood, improving team effectiveness, facilitating events cleanly, and removing organizational/technical impediments (e.g., broken test servers). *Is NOT* a traditional task-assigning boss.
3. **Developers:** Accountable for creating a usable, Done Increment every Sprint—including creating the Sprint Backlog plan, designing, coding, reviewing, testing, and integrating features. *(Remember: QA engineers, UI designers, and coders all fall under the Scrum accountability "Developers".)*

#### B. The 5 Scrum Events (`Day 25 §5, p. 2`)
1. **Sprint:** The fixed-length container (≤ 1 month) inside which all other events happen. Keeping cadence fixed creates a predictable planning rhythm.
2. **Sprint Planning:** Answers three questions: **Why** is this Sprint valuable (Sprint Goal)? **What** can be Done this Sprint (selected backlog items matching capacity)? **How** will the chosen work get done (task breakdown)?
3. **Daily Scrum:** A short (typically 15-minute) event **for the Developers** to inspect progress toward the Sprint Goal and adapt their daily plan. *Crucial distinction:* It is **not** a status meeting delivered to a manager (`Day 25 §5, p. 2`).
4. **Sprint Review:** Held at Sprint end to **inspect the Increment with stakeholders** and gather feedback to update the Product Backlog.
5. **Sprint Retrospective:** Held after Sprint Review for the Scrum Team to **inspect how it worked** (tools, reviews, testing, handoffs) and agree on concrete process improvements for the next Sprint.

#### C. The 3 Artefacts and Their 3 Commitments (`Day 25 §6, pp. 2–3`)
Each Scrum artefact carries an explicit transparency **commitment** so everyone inspects progress against an objective anchor:
1. **Product Backlog** → **Product Goal:** Describes the long-term future state of the product against which backlog work is prioritized.
2. **Sprint Backlog** → **Sprint Goal:** Combines the Sprint Goal (*why*), selected backlog items (*what*), and actionable technical plan (*how*).
3. **Increment** → **Definition of Done (DoD):** Every piece of work counts as part of the usable Increment **only** when it satisfies every quality check in the DoD.

### 5.3 Writing User Stories, Acceptance Criteria & Prioritizing Backlogs (`Day 25 §7–8, p. 3`)
A **User Story** captures user intent without prescribing internal code:
> **As a** `[type of user]`, **I want** `[capability]`, **so that** `[business/user benefit]`.

Why include all three clauses?
- `[type of user]` identifies permissions and context (e.g., *Sales Staff* vs. *Owner* vs. *Customer*).
- `[capability]` defines the observable action.
- `[benefit]` exposes the real business goal—helping engineers suggest simpler solutions if a costly UI fails to advance the benefit.

**Acceptance Criteria (AC)** specify the observable conditions required to accept the story (happy path, error/edge path, persistence). **Product Backlog Ordering** combines user value, risk reduction, urgency, technical dependencies, effort, and learning—meaning an invisible security or anti-overbooking item often outranks a flashy animation (`Day 25 §8, p. 3`).

### 5.4 Scrum Board & Definition of Done Enforcement (`Day 25 §11–12, p. 4`)
A typical board shows columns such as `To Do → In Progress → Review / Test → Done`. Notice why **Definition of Done** sits at the boundary of `Done`:
- Coding finished ≠ Done!
- Per Day 25 §12 (`p. 4`), an item moves to **Done** only when: (1) all Acceptance Criteria pass, (2) code is peer-reviewed, (3) automated/manual tests pass and are recorded, (4) code is merged into the agreed branch, (5) no known critical defect stays open, and (6) documentation is updated.

---

## 6. Mathematical Formulas & Worked Numerical Examples *(Level 3 Continued)*

*(Note: Scrum's core roles, events, and artefacts are qualitative governance principles; however, **Sprint Capacity**, **Velocity**, and **Release Backlog Forecasting** are quantitative planning calculations `[Supplementary SE Standard grounded in Day 25 §9–10]`.)*

### 6.1 Core Sprint Planning Formulas

1. **Effective Sprint Capacity (in Available Person-Days):**
   $$C_{\text{eff}} = \sum_{i=1}^{m} \left( D_{\text{avail}, i} \times F_{\text{focus}} \right)$$
   where $m$ is team members, $D_{\text{avail}, i}$ is member $i$'s net working days (excluding holidays, exams, leave), and $F_{\text{focus}} \in (0, 1]$ accounts for non-project meetings/support overhead.

2. **Rolling Average Velocity (in Story Points per Sprint):**
   $$\bar{V} = \frac{1}{n} \sum_{k=1}^{n} V_k$$
   where $V_k$ is the sum of Story Points **strictly meeting DoD** in completed Sprint $k$ (partially finished stories contribute **$0$** to $V_k$!).

3. **Capacity-Adjusted Sprint Commitment:**
   $$SP_{\text{target}} = \bar{V} \times \frac{C_{\text{eff, current}}}{C_{\text{eff, baseline}}}$$

4. **Estimated Sprints Required for a Future Release Backlog:**
   $$N_{\text{sprints}} = \left\lceil \frac{\sum SP_{\text{backlog}}}{\bar{V}} \right\rceil$$

### 6.2 Worked Example 1 — CEMS Exam-Week Capacity Adjustment (`Day 25 §9–10, pp. 3–4`)
Suppose a 4-student team normally works a 2-week (10 working days) Sprint with historical baseline capacity $C_{\text{baseline}} = 4 \times 10 \times 0.75 = 30\text{ focus person-days}$ and a historical Velocity of $\bar{V} = 24\text{ story points/sprint}$.
- During **mid-semester exam week**, each student loses 3.33 days to exams, leaving $6.67$ available days each:
  $$C_{\text{current}} = 4 \times 6.67 \times 0.75 \approx 20\text{ focus person-days}$$
- Adjusted capacity target:
  $$SP_{\text{target}} = 24 \times \frac{20}{30} = \mathbf{16\text{ story points}}$$
- **Result (`Day 25 §10, p. 4`):** Instead of stubbornly overcommitting to 24 points, the team realistically selects **5 items totaling 16 story points** (*View published events: 3, View event details: 2, Register for event: 5, Prevent duplicate registration: 3, Test registration limits: 3*) around one coherent Sprint Goal.

### 6.3 Worked Example 2 — Forecasting CaterPro Release 2 Customer Portal (`DEC-02`, `+25 Dev Days`)
Per `SWE PS 1.png` and `DEC-02`, the deferred **Customer Portal (`FR-EXT-01`)** carries an estimate of **`+25` additional development days** (kept strictly outside Release 1's fixed `32`-day CPM baseline).
- Suppose in **Release 2** (after Release 1 runs reliably in production for 30–60 days), the 2-developer team adopts **2-week Sprints (10 working days/sprint)**.
- **Step 1 — Net Development Capacity per Sprint:** With 2 developers working 10 days each at a realistic $75\%$ focus factor (allowing for Scrum events, code reviews, security hardening, and testing):
  $$C_{\text{sprint}} = 2 \times 10 \times 0.75 = \mathbf{15\text{ net dev-days per 2-week Sprint}}$$
- **Step 2 — Number of Sprints Needed for 25 Dev-Days:**
  $$N_{\text{sprints}} = \left\lceil \frac{25\text{ dev-days}}{15\text{ dev-days/sprint}} \right\rceil = \lceil 1.67 \rceil = \mathbf{2\text{ Sprints (4 calendar weeks / 20 working days)}}$$
  *(Or `25 dev-days` = ~`25` story points if 1 ideal dev-day $\approx$ 1 normalized team point, leaving 5 dev-days of QA/UAT hardening margin inside Sprint 2!)*
- **Engineering Insight:** Even with 2 developers working in parallel, `+25` dev-days is *not* finished in 12.5 days of magic compression once public authentication, PII security reviews, and Customer UAT (`Sprint Review`) are factored in—demonstrating why deferring it protected Release 1's 32-day launch!

---

## 7. Practical Examples *(Level 4: Real-World Application)*

### 7.1 General Non-CaterPro Example — Hospital Appointment Booking System
Consider a clinic building an online appointment app via Scrum:
- **Product Goal:** Enable patients to book and reschedule specialist visits without calling the reception desk.
- **Sample Backlog Item (User Story):** *"As a returning patient, I want to view open doctor slots by specialty so that I can book an appointment without calling reception."*
- **Acceptance Criteria:** (1) Only future slots ≥ 2 hours ahead appear; (2) double-booking the same doctor/slot is blocked server-side; (3) booking generates a unique reference code.
- **Why Agile Works Here:** Patients often struggle with calendar filter layouts; releasing specialty search in Sprint 1 lets patients test it in **Sprint Review** before the team builds SMS reminders in Sprint 2.

### 7.2 College Lecture Example — CEMS (`Day 25 §4–11, pp. 2–4`)
In Day 25's CEMS running case:
- **Accountabilities:** Product Owner orders student/organizer needs; Scrum Master removes a blocked staging test environment; Developers design, code, test, and integrate event browsing and registration.
- **Sprint 1 Plan (16 points):** Focuses strictly on the student registration journey (5 stories/tasks) and **explicitly defers** attendance export reports and animated landing-page effects to later Sprints because preventing overbooking protects core correctness and user trust (`p. 3`).

### 7.3 Direct CaterPro Application (Case Study 130) — Hybrid Delivery Justification (`Release 1` vs. `Release 2`)
Why doesn't CaterPro simply run *everything* in free-form Scrum from Day 1, and where DOES Scrum fit CaterPro cleanly?

1. **Why Release 1 (32 Working Days) Uses Plan-Driven CPM + Iterative Feedback (`Day 25 §2`):**
   - Release 1 has **fixed, non-negotiable dependencies** (`Requirements A → Master Data B → Quotation C → Testing G → Training H`) and **explicit scope** (`11 FRs`, `6 NFRs`, eliminating the `₹9,72,000/yr` outdated-price loss and `2` Large Kitchen Team double-bookings).
   - Per Day 25 §2 (`p. 1`), *"Stable scope, formal dependencies, or fixed approvals may favor [a plan-driven approach]."* However, CaterPro still applies Agile habits *inside* Release 1 (`R-02` mitigation): early UI walkthroughs with Sales Staff and Kitchen Lead (`Day 6` Prototype principle) prevent end-of-project rejection!
2. **Why Release 2 (`Customer Portal`, `+25 Dev Days`, `DEC-02`) Is Ideal for Scrum (`04_Business_Case` §5.7):**
   - Unlike internal invoicing rules, customer self-service UX (menu browsing, mobile inquiry customization, quote preview) involves high **requirements uncertainty**.
   - **Illustrative Release 2 Scrum Backlog (`Product Goal`: Let vetted catering clients browse packages and submit verified inquiry drafts directly):**

| Rank | Backlog Item / User Story (`FR-EXT-01` Breakdown) | Priority Rationale (`Day 25 §8`) | Est. Pts | Target Sprint |
|---:|---|---|---:|---|
| 1 | *As a returning client, I want secure OTP login so that my inquiry history and PII stay protected.* | **High (Risk & Security Foundation)** | 5 | Sprint 1 |
| 2 | *As a prospective client, I want to browse active packages pulled from `MasterData` (`IPriceLookup`) so that I see real current prices.* | **High (Value + `NFR-01` alignment)** | 5 | Sprint 1 |
| 3 | *As a client, I want to see advisory date availability (`ICapacityQuery`) when selecting a wedding date so that I know if the Large Team is already booked.* | **High (Dependency + Trust)** | 5 | Sprint 1 |
| 4 | *As a client, I want to submit a menu inquiry draft to Sales Staff so that I receive a formal PDF quote faster.* | **Medium-High (Core Portal Outcome)** | 5 | Sprint 2 |
| 5 | *As a client, I want to track my quote/booking status and advance receipt summary online.* | **Medium (Completes Self-Service Loop)** | 5 | Sprint 2 |
| 6 | *Visual photo gallery animations & theme filters.* | **Low (Deferrable Polish)** | 3 | Backlog |

- **Sprint 1 Goal (Release 2):** *"Authenticated clients can browse live master menu packages and check advisory date availability safely."*
- **Notice Loose Coupling Payoff:** Because Release 1 separated `IPriceLookup` and `ICapacityQuery` (`DEC-06`), Release 2 Sprint 1 plugs directly into those read-only interfaces without ever putting public web users near `CapacityService`'s internal ACID booking lock!

---

## 8. Comparisons, Advantages & Limitations *(Level 4: Critical Analysis)*

### 8.1 Plan-Driven vs. Agile Approaches (`Day 25 §2, p. 1`)

| Dimension | Plan-Driven Approach (Typical) | Agile Approach (Typical) | CaterPro Mapping |
|---|---|---|---|
| **Planning** | More detail established early (WBS, CPM) | High-level direction + frequent replanning | **Rel 1:** 32d CPM baseline; **Rel 2:** Sprint Planning |
| **Delivery** | Larger delivery near the end | Small usable increments delivered regularly | **Rel 1** internal MVP first → **Rel 2** Portal increment |
| **Requirements** | Change requires formal CCB re-planning | Backlog reordered as needs evolve | Rel 1 freezes `DEC-02` via CCB; Rel 2 orders stories |
| **Feedback** | At formal milestones or final UAT | Frequent feedback during development (Sprint Review) | UI mockups in `A`/`C` + Rel 2 Sprint Reviews |
| **Progress Evidence** | Plan & milestone tracking (`M1`–`M4`) | Working product, completed backlog items, Sprint Goals | `M1`–`M4` in Rel 1; Done Increments in Rel 2 |
| **Best Fit** | Stable scope, formal dependencies, fixed approvals | Uncertain or evolving needs benefiting from short cycles | Rel 1 = stable internal cure; Rel 2 = uncertain portal UX |

### 8.2 Advantages & Limitations of Scrum / Agile PM

| Advantages | Limitations & Risks |
|---|---|
| Rapid stakeholder visibility via working Increments every 1–4 weeks. | Can fail badly if Product Owner is unavailable or stakeholders cannot attend Sprint Reviews. |
| Reduces wasted effort on low-value features through continuous backlog ordering. | Poor fit when hard external dependency chains (`Master Data → Quotation`) leave zero scope flexibility without careful planning. |
| Surface integration and quality flaws early via strict **Definition of Done**. | Easily degenerates into "chaotic coding without documentation" if teams misread the Agile Manifesto (`Day 25 §1, §13`). |
| Built-in team learning via Sprint Retrospectives prevents repeating process mistakes. | Velocity and Story Points are frequently abused by managers to compare or pressure individual developers (`Day 25 §9, §13`). |

---

## 9. Common Misconceptions & Examination Mistakes

1. **Mistake: *"Agile means Scrum, and Scrum means no documentation or upfront planning."***
   - *Correction (`Day 25 §1, §3, §4`):* Scrum is only **one** framework under Agile (Kanban and XP are others). Agile plans continuously rather than stopping after Week 1, and still requires clear architecture notes, acceptance criteria, and release docs.
2. **Mistake: *"Story Points equal hours (e.g., 1 Story Point = 4 hours)."***
   - *Correction (`Day 25 §9, p. 3`):* Story points measure relative **complexity, uncertainty, and effort**—not clock time. Converting points rigidly to hours destroys team-relative sizing and encourages gaming.
3. **Mistake: *"Velocity is an individual performance target to compare coders."***
   - *Correction (`Day 25 §9, §13`):* Velocity belongs to the **whole cross-functional team** and is solely a planning forecast aid. Using it to rank programmers destroys peer code review and encourages inflating estimates.
4. **Mistake: *"Sprint Review and Sprint Retrospective are the same end-of-Sprint meeting."***
   - *Correction (`Day 25 §5, p. 2`):* **Sprint Review** inspects the **Product Increment** with external stakeholders; **Sprint Retrospective** is internal to the Scrum Team to improve **how the team works**.
5. **Mistake: *"The Daily Scrum is a status report for the Scrum Master or Manager."***
   - *Correction (`Day 25 §5, p. 2`):* Daily Scrum is strictly **by the Developers, for the Developers** to inspect progress toward the Sprint Goal and adapt the day's plan.
6. **Mistake: *"A task is Done once the developer finishes coding it."***
   - *Correction (`Day 25 §11–12, p. 4`):* Work is Done **only** when it satisfies the full **Definition of Done** (AC verified, peer-reviewed, tested, merged, defect-free).

---

## 10. Engineering-Level Insights & Judgement *(Level 5: Professional Engineering Judgement)*

1. **Why Hybrid PM Is Often Superior to Dogmatic Purity:**
   In real engineering organizations, insisting *"we are 100% Agile so we refuse dependency networks"* or *"we are 100% Waterfall so we won't show Sales Staff a prototype until Day 29"* both fail. CaterPro demonstrates mature engineering judgement: using **CPM + Milestones (`M1`–`M4`)** to govern hard Release 1 dependencies (`B → C`, `D → E`), while embedding **early UI prototypes**, **strict DoD quality gates**, and **Scrum sprints for Release 2's Customer Portal (`DEC-02`)**.
2. **Never Cut DoD to "Save" Velocity:**
   When a team runs late on Day 9 of a 10-day Sprint, weak teams silently skip code review or concurrency testing (`NFR-05`) just to drag cards into `Done`. That creates **hidden technical debt** (`Day 20 §9`) and escapes critical defects into production. If time runs short, protect **DoD** and negotiate *scope* with the Product Owner (moving an unfinished lower-priority story back to the Product Backlog)—**never** compromise quality!

---

## 11. Difficult Viva Questions & Detailed Model Answers *(Level 5: Day 30 4-Part Pattern)*

*(Structured per Day 30 §4: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / State Limitation**.)*

### VQ-28.1: *"You used a 32-day CPM schedule for CaterPro Release 1, yet you propose Scrum for Release 2. Isn't that contradictory?"*
1. **Define:** Plan-driven scheduling uses fixed sequential/parallel activity durations (`CPM`) upfront, whereas Scrum uses iterative Sprints (`≤ 1 month`) to refine evolving priorities through frequent stakeholder feedback (`Day 25 §2`).
2. **Explain How:** As Day 25 §2 explicitly states, real projects frequently combine approaches depending on scope stability, dependency rigidity, and uncertainty.
3. **Apply to CaterPro:** Release 1 solves well-defined internal bottlenecks (`11 FRs`, `6 NFRs`) dominated by rigid technical/data dependencies (`Master Data B → Quotation C` and `Booking D → Payment E`). Release 2 (`Customer Portal`, `+25 dev days`, `DEC-02`) introduces external customer UX uncertainty and public security trade-offs.
4. **Justify / Limitation:** Using CPM in Release 1 guards the dual critical paths and `M1` Master Data gate, while running Scrum in Release 2 lets the Owner inspect portal usability at every 2-week Sprint Review before adding cosmetic extras. *Trade-off:* Switching frameworks across releases requires updating team cadence and governance rules at the Release 1 closure gate.

### VQ-28.2: *"What is the exact difference between Acceptance Criteria and the Definition of Done?"*
1. **Define:** **Acceptance Criteria (AC)** are feature-specific conditions a single Product Backlog item must satisfy, whereas the **Definition of Done (DoD)** is a shared, product-wide quality standard that *every* Increment must pass (`Day 25 §6–7, §12`).
2. **Explain How:** AC verify functional behavior (*"what does this specific story do?"*), while DoD verifies engineering readiness (*"is this code peer-reviewed, tested, merged, free of critical bugs, and documented?"*).
3. **Apply to CaterPro:** For CaterPro Story `FR-05` (*Confirm Booking*), an AC says *"Second simultaneous Large Team confirmation on the same date is rejected with `409 Conflict`."* The DoD additionally demands peer review of `CapacityService`, passing `TC-NFR05-01` (100-thread race test), merge to `main`, and updated API docs.
4. **Justify / Limitation:** Without both, passing functional clicks on a developer's laptop could still ship unreviewed, unmerged, or fragile code into production.

### VQ-28.3: *"Suppose during Sprint 1 of Release 2, the Catering Owner demands a brand-new live WhatsApp chatbot mid-Sprint. How should the Scrum Team respond?"*
1. **Define:** A **Sprint Goal** is the team's single coherent commitment inside a fixed Sprint timebox, managed alongside a **Sprint Backlog** (`Day 25 §5–6`).
2. **Explain How:** New requests enter the **Product Backlog** managed by the Product Owner, who evaluates value, urgency, and dependencies for the *next* Sprint rather than casually disrupting an active Sprint (`Day 25 §13`).
3. **Apply to CaterPro:** If Sprint 1's goal is *"Authenticated clients browse live menu prices and check advisory date availability safely,"* inserting a WhatsApp bot mid-Sprint threatens Sprint 1's capacity (`15 net dev-days`) and security testing. The PO records the chatbot in the Product Backlog and prioritizes it for Sprint 3+.
4. **Justify / Limitation:** Protecting the active Sprint maintains sustainable pace and predictable Increment quality; *exception:* only if a requirement makes the current Sprint Goal completely obsolete would the PO cancel or renegotiate Sprint scope transparently with the team.

---

## 12. Chapter Summary & Quick Revision Notes

- **Agile ≠ No Planning:** Agile replans iteratively in short increments while preserving scope, quality, risk, and dependency management (`Day 25 §1`).
- **Scrum 3-5-3-3 Skeleton:**
  - **3 Accountabilities:** Product Owner (value/backlog), Scrum Master (effectiveness/impediments), Developers (usable Done Increment).
  - **5 Events:** Sprint (container ≤ 1 month), Sprint Planning, Daily Scrum (for Developers), Sprint Review (product feedback), Sprint Retrospective (process improvement).
  - **3 Artefacts + 3 Commitments:** Product Backlog (**Product Goal**), Sprint Backlog (**Sprint Goal**), Increment (**Definition of Done**).
- **User Story Formula:** *As a [type of user], I want [capability], so that [benefit].* Always pair with testable Acceptance Criteria.
- **Metrics Integrity:** Story Points = relative complexity/uncertainty/effort (**not hours**); Velocity = team planning aid (**not developer KPI**); DoD is **non-negotiable**.
- **CaterPro Bridge:** Release 1 uses 32-day CPM (`DEC-02`); Release 2 Customer Portal (`+25 dev days`) executes cleanly via 2-week Scrum Sprints after Release 1 stabilizes.

---

## 13. Practice Questions with Full Solutions

### PQ-28.1 *(Conceptual — Day 25 §15)*
**Question:** Identify all three Scrum Artefacts, their exact corresponding Commitments, and explain how weakening the Definition of Done corrupts Velocity.  
**Solution:**  
1. **Product Backlog** → **Product Goal** (future product state).  
2. **Sprint Backlog** → **Sprint Goal** (single coherent Sprint objective).  
3. **Increment** → **Definition of Done (DoD)** (required quality state).  
*Impact of Weakening DoD:* If a team marks unreviewed or untested stories as "Done" just to boost Sprint completion, Velocity becomes inflated illusion—accumulating hidden defects and integration debt that will crash productivity in later Sprints (`Day 25 §12–13`).

### PQ-28.2 *(Numerical — Capacity & Velocity Forecasting)*
**Question:** A Scrum team has 3 Developers. Across the past three 2-week Sprints (full 10 working days each, 100% attendance), they completed **22, 24, and 26** story points meeting DoD. In Sprint 4, one developer takes 5 days of planned leave (50% reduced availability for that member). Compute: (a) average historical Velocity, (b) Sprint 4 availability ratio, and (c) realistic Sprint 4 Story Point commitment.  
**Solution:**  
- **(a) Average Velocity:** $\bar{V} = \frac{22 + 24 + 26}{3} = \mathbf{24\text{ story points/sprint}}$.  
- **(b) Baseline vs. Sprint 4 Developer-Days:** Baseline = $3 \times 10 = 30\text{ dev-days}$. Sprint 4 = $10 + 10 + 5 = 25\text{ dev-days}$. Availability ratio = $\frac{25}{30} = \frac{5}{6} \approx \mathbf{83.33\%}$.  
- **(c) Realistic Sprint 4 Commitment:** $24 \times \frac{25}{30} = \mathbf{20\text{ story points}}$. *(Overcommitting to 24 points ignores capacity loss, violating Day 25 §9 & §13!)*

### PQ-28.3 *(Applied CaterPro User Story Design)*
**Question:** Write one Release 2 Customer Portal User Story (`FR-EXT-01`) with at least 4 testable Acceptance Criteria ensuring consistency with CaterPro's loose coupling (`ICapacityQuery`) and `NFR-01` price currency.  
**Solution:**  
- **User Story:** *As a prospective catering customer, I want to view current menu packages and advisory kitchen availability for my event date on the Release 2 portal so that I can prepare an accurate inquiry without waiting for a callback.*  
- **Acceptance Criteria:**
  1. Only `isActive = true` `MenuPackage` and `MenuItem` records with prices fetched from active `PriceSchedule` via `IPriceLookup` are displayed (`NFR-01`).
  2. Entering `guestCount < 20` or `> 1,000` (`ASM-02`) or `eventDate < today + 3` (`ASM-03`) displays a clear inline validation error without submitting an inquiry.
  3. Advisory availability calls `ICapacityQuery.checkAdvisoryAvailability()` in read-only mode—**no** `CapacityAllocation` lock (`HELD` or `LOCKED`) is created by portal browsing (`DEC-06`).
  4. When the Large Kitchen Team is already `LOCKED` for a `150–1,000` guest date, the portal displays *"Date unavailable for large events"* and suggests alternate open dates.

---

## 14. Source Traceability Log

| Section / Concept | Primary Source File & Exact Heading / Page | Attribution Classification |
|---|---|---|
| Agile PM definition & 6-dimension Plan-Driven vs. Agile comparison | `Day_25_Agile_Project_Management_Scrum_and_Sprint_Planning_Student_Book.pdf` — `§1`–`§2` (p. 1) | `[College-Sourced]` |
| Agile Manifesto values & 5 practical principles | `Day_25_..._Student_Book.pdf` — `§3` (pp. 1–2) | `[College-Sourced]` |
| Scrum 3 Accountabilities, 5 Events, 3 Artefacts & Commitments | `Day_25_..._Student_Book.pdf` — `§4`–`§6` (pp. 2–3) | `[College-Sourced]` |
| User Story template, AC vs. Test Plans, Backlog prioritization | `Day_25_..._Student_Book.pdf` — `§7`–`§8` (p. 3) | `[College-Sourced]` |
| Story points, Capacity, Velocity, Sprint Goal & CEMS 16-pt plan | `Day_25_..._Student_Book.pdf` — `§9`–`§10` (pp. 3–4) | `[College-Sourced]` |
| Scrum Board, 6-item Student DoD & 8 Common Scrum Mistakes | `Day_25_..._Student_Book.pdf` — `§11`–`§13` (p. 4) | `[College-Sourced]` |
| Explicit mathematical Sprint capacity & multi-sprint release equations | Standard Agile Planning Math (`C_eff`, `V_bar`, `N_sprints`) | `[Supplementary SE Standard]` |
| CaterPro Release 1 (`32d` CPM) vs. Release 2 Portal (`+25 dev days`) & interface seams | `SWE PS 1.png`, `DECISION_LOG.md` (`DEC-02`, `DEC-06`), `04_Business_Case_and_Scope_Decision.md` (§5) | `[Case Study Fact & Project Decision]` |
