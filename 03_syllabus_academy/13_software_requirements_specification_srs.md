# Chapter 13: Software Requirements Specification (SRS) — IEEE 830 & Practical Structure

**Chapter:** 13 of 32  
**Syllabus Module & Topic:** Module II — Requirements Engineering (Topic 2.6: *Software Requirement Specification (SRS)*)  
**Primary College Source PDF:** `Day_13_Software_Requirements_Specification_SRS_Student_Book.pdf` (pp. 1–7)  
**Supporting Standards:** IEEE Std 830-1998 (*IEEE Recommended Practice for Software Requirements Specifications*) `[Supplementary SE Standard]`  
**Related CaterPro Deliverables:** [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) | [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md) | [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md) (`DEC-03`) | [RTM_CaterPro.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/RTM_CaterPro.xlsx)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Explain the exact **purpose of an SRS** and how **six distinct project audiences** (sponsors, end users, designers, QA testers, project managers, and operations support) rely on it.
2. Compare and reconcile **Day 13's 10-Section Common SRS Structure** with the formal **IEEE Std 830-1998** outline (`DEC-03`).
3. Write uniquely identified, atomic, testable **Functional Requirements (FRs)** and measurable **Non-Functional Requirements (NFRs)** avoiding implementation bias and vague adjectives.
4. Distinguish genuine **requirements** from **technology/design decisions**, **assumptions**, **constraints**, and **ambiguous statements** (`Day 13` §8, p. 4).
5. Construct a **Requirement Catalogue** (with IDs, MoSCoW priorities, status lifecycle, sources, and verification ideas) and a **Requirements Traceability Matrix (RTM)**.
6. Apply the **9-point SRS Review Checklist** and explain what **SRS Approval (Baseline)** and post-approval **Change Control** mean in practice.

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **Functional vs. Non-Functional Requirements** ([Chapter 10](10_functional_and_non_functional_requirements.md)): The structural difference between *what* the software does and *how well* it performs.
- **Requirements Analysis & MoSCoW Prioritisation** ([Chapter 12](12_requirements_analysis_moscow_and_conflicts.md)): How raw, conflicting stakeholder wishes are refined, checked for quality, and scoped into Release 1 vs. Release 2 before writing the formal SRS.

---

## 3. Level 1: Absolute Beginner Explanation & Real-World Analogy

Imagine hiring a custom tailor to stitch a bespoke suit—or hiring a construction contractor to renovate a restaurant kitchen—based purely on a 30-second phone chat: *"Make a nice modern kitchen for about 500 plates, shouldn't take long, keep it safe."*

What happens two weeks later?
- The contractor installs gas stoves where you expected induction cooktops (**incompatible assumptions**).
- You expected stainless steel prep counters, while the contractor bought cheap laminate (**unagreed quality expectations**).
- The contractor finishes on Day 40, and you argue about whether *"about 500 plates"* included dessert plating (**scope dispute**).
- Worse, nobody can inspect the finished kitchen objectively because no blueprint ever defined *"modern"* or *"safe."*

Before ordering tiles or cutting steel, smart clients and engineers sign an **Official Specification Blueprint**—a written contract describing *every* room boundary, electrical outlet, water pressure requirement, safety standard, and inspection test **without yet dictating which brand of screwdriver the plumber uses**.

In Software Engineering, that official blueprint is the **Software Requirements Specification (SRS)**. As `Day 13` (p. 2) emphasizes:
> **Core Idea:** *An SRS is a structured description of what a software system must do and the qualities, interfaces, rules, and constraints it must satisfy. It is a shared reference—not simply a casual wish list of features.*

---

## 4. Level 2: Technical Definitions & Core Problem Solved

### 4.1 Formal Definitions (`Day 13` §2, §10, §15, pp. 2, 5, 7)

- **Software Requirements Specification (SRS):** A formal, structured document that records the agreed functional behaviours, non-functional quality attributes, external interfaces, data rules, business constraints, and verification criteria for a software system (`Day 13` §2, §15).
- **Requirement ID:** A unique, persistent alphanumeric identifier (such as `FR-01` or `NFR-05`) assigned to a single requirement so it can be referenced unambiguously across design, code, tests, and change requests (`Day 13` §6, §15).
- **Requirement Baseline:** An approved, version-controlled edition of the SRS serving as the official reference point against which design, testing, and future changes are measured (`Day 13` §11, §15). *Note: A baseline is NOT frozen forever; it means changes follow formal change control.*
- **Traceability:** The ability to trace a requirement backward to its stakeholder origin/rationale and forward to architecture modules, UML diagrams, code, and test cases (`Day 13` §10, §15).
- **Requirements Traceability Matrix (RTM):** A structured table linking each Requirement ID to its source, priority, design component, test case ID, and verification status (`Day 13` §10).
- **Acceptance Criteria:** Observable, pass/fail conditions or test evidence used to verify whether a requirement is satisfied (`Day 13` §15).

### 4.2 Why Teams Prepare an SRS & Who Uses It (`Day 13` §2–3, p. 2)

Saying *"Build a catering app"* leaves dozens of invisible traps. Preparing an SRS solves five structural engineering problems:
1. Establishes a **shared understanding** of scope (what is inside Release 1 vs. explicitly outside).
2. **Reduces ambiguity** so sales, designers, developers, and testers do not invent incompatible assumptions.
3. Supports **accurate planning, effort estimation, architecture, coding, and testing**.
4. Makes **review, sign-off, and change control** systematic rather than verbal chaos.
5. Preserves **requirement IDs and traceability** throughout maintenance and future releases.

Every stakeholder reads the **same SRS** for a **different engineering purpose** (`Day 13` §3, p. 2):

| Audience | How They Use the SRS (`Day 13` p. 2) |
|---|---|
| **Business Owner / Sponsor** | Verifies that system goals, scope boundaries, and ROI drivers (e.g., stopping `₹9,72,000/yr` loss) are captured. |
| **End Users / Representatives** | Confirms daily workflows, screens, error messages, and operational rules match real work. |
| **Developers / Designers** | Uses FRs, NFRs, data rules, and interfaces to design cohesive modules and database constraints. |
| **Testers / QA Team** | Derives test conditions, Boundary Value Analysis, Decision Tables, and acceptance pass/fail gates. |
| **Project Manager** | Uses scope, MoSCoW priorities, and dependencies for WBS planning, CPM scheduling, and change control. |
| **Operations / Support** | Understands uptime expectations, RBAC roles, backup/retention rules, and operational constraints. |

---

## 5. Level 3: Deep Conceptual Mechanics, Reasoning & Principles

### 5.1 Reconciling Day 13's Common SRS Structure with IEEE Std 830-1998 (`DEC-03`)

In academic and industry examinations, two SRS templates appear side by side:
1. **College Notes `Day 13` (§4, pp. 2–3):** Teaches a clear, practical **10-Section Common SRS Structure** tailored for small-to-medium projects.
2. **IEEE Std 830-1998 `[Supplementary SE Standard]`:** The classic international standard referenced explicitly by Case Study 130 (`SWE PS 2.png`: *"A complete IEEE 830-style SRS"*), organized into three top-level chapters (`1. Introduction`, `2. Overall Description`, `3. Specific Requirements`) plus Appendices.

Rather than choosing one and violating the other, **CaterPro Decision `DEC-03`** adopts an **IEEE 830-1998 top-level skeleton enriched with every Day 13 section and template**. Below is the exact reconciliation:

| IEEE Std 830-1998 Section `[Supplementary SE Standard]` | Equivalent `Day 13` Common SRS Section (`pp. 2–3`) `[College-Sourced]` | Core Contents Required |
|---|---|---|
| **1. Introduction** (`1.1 Purpose`, `1.2 Scope`, `1.3 Definitions`, `1.4 References`, `1.5 Overview`) | **§1. Introduction** | Purpose, In-Scope vs. Out-of-Scope boundary, terminology glossary, source references, document roadmap. |
| **2. Overall Description** (`2.1 Product Perspective`, `2.2 Product Functions`, `2.3 User Characteristics`, `2.4 Constraints`, `2.5 Assumptions & Dependencies`) | **§2. Overall Description** | System context (replacing Word + diary), high-level capabilities, user classes (`OWNER`, `SALES`, `KITCHEN_LEAD`), operating environment, constraints, assumptions. |
| **3.1 External Interface Requirements** | **§4. External Interface Requirements** | User interfaces (UI views), software/API interfaces (`IPriceLookup`, `ICapacityQuery`), hardware/printer & HTTPS comms interfaces. |
| **3.2 Functional Requirements** | **§3. Functional Requirements** | Uniquely identified observable behaviours (`FR-01`–`FR-11`) with inputs, conditions, and outcomes. |
| **3.3 Performance & 3.5 Software System Attributes** | **§6. Non-Functional Requirements** | Measurable targets (`NFR-01`–`NFR-06`) for price accuracy, availability, usability, latency, concurrency, security. |
| **3.4 Design Constraints & Business Policies** | **§7. Business Rules and Constraints** | Domain policies (`BR-01`–`BR-06`), guest/date limits, advance deposit rules, schedule/stack constraints. |
| **3.2 / 3.4 Logical Database Requirements** | **§5. Data Requirements** | Core entities, mandatory fields, validation constraints, unique indexes, retention periods, ownership. |
| **Cross-Referenced UML Package** | **§8. Models / Use Cases** | Use cases, class relationships, workflows, state lifecycles clarifying complex requirements. |
| **Verification / Qualification Provisions** | **§9. Acceptance and Verification** | Release acceptance gates, measurable verification methods, test references. |
| **Appendices** | **§10. Appendices / Traceability** | Requirement catalogue, source links, revision history, and Requirements Traceability Matrix (RTM). |

> **Professor's Note (`Day 13` p. 3):** *"Do not add sections merely to make the document longer. Choose a structure that makes the requirements easy to find, review, verify, and maintain."*

### 5.2 IEEE 830 Desirable Characteristics of a Good SRS `[Supplementary SE Standard]` + Day 13 Rules

IEEE 830-1998 defines **eight formal properties** of a high-quality SRS (which align closely with Day 12's 8 requirement checks):
1. **Correct:** Every stated requirement reflects a genuine business or stakeholder need.
2. **Unambiguous:** Every requirement has *one and only one* interpretation.
3. **Complete:** Includes all significant behaviours, NFRs, constraints, and responses to **both valid and invalid inputs**.
4. **Consistent:** No internal contradictions in terminology, numeric boundaries, or business rules.
5. **Ranked for Importance and/or Stability:** Prioritised (e.g., MoSCoW) so teams know what is essential vs. deferrable.
6. **Verifiable:** There exists a finite, cost-effective process (test, inspection, probe, UAT timing) to check satisfaction.
7. **Modifiable:** Organized cleanly with unique IDs and zero duplicate prose so future edits don't cause inconsistency.
8. **Traceable:** Backward-traceable (source/rationale) and forward-traceable (design/tests).

### 5.3 Good Requirement-Writing Practices (`Day 13` §6–7, pp. 3–4)

1. **Assign a Unique Persistent ID:** Use prefixes like `FR-01`, `FR-02`, or `NFR-01` (`NFR-PERF-01`). Never renumber existing IDs if one is deleted; mark it retired/deprecated instead.
2. **Use Precise Binding Language ("Shall") & Define Terms:** Use *"shall"* for mandatory requirements, define domain terms in §1.3 (e.g., *Price Snapshot*, *Large Kitchen Team*).
3. **State Preconditions and Expected Outcomes Clearly:** Specify *who*, *under what condition*, *what happens*, and *what happens on failure*.
4. **Keep Each Requirement Singular (Atomic):** Do not combine master price editing, PDF generation, and payment reconciliation inside one giant paragraph (`FR-01` vs. `FR-02` vs. `FR-07`).
5. **Describe *What* (Behaviour), Not *How* (Implementation Detail):** Avoid locking into specific programming libraries or UI widget styles unless mandated as an official constraint.
6. **Attach Source, Priority, and Verification Method:** A requirement without a test idea is an untested wish.

### 5.4 Separating Requirements, Design Decisions, Assumptions, and Constraints (`Day 13` §8, p. 4)

One of the most frequent student mistakes in SRS writing is mixing **architecture/technology preferences** or **unconfirmed beliefs** directly into Functional Requirements. `Day 13` (§8, p. 4) provides an exact diagnostic filter:

| Statement | Classification (`Day 13` p. 4) | How to Treat It in the SRS |
|---|---|---|
| *"Students must be able to register for available events."* | **Functional Requirement** | Keep in SRS §3 (`FR-*`): describes observable behaviour. |
| *"Use React and Node.js."* | **Technology / Design Decision** | **Exclude from FRs!** Belongs in Design/Architecture unless formally mandated as an organisational constraint. |
| *"All students have college email accounts."* | **Assumption** | Log in §2.6 / Assumptions Register until IT confirms it. |
| *"The system must use the college's approved identity provider."* | **Constraint** | Record in §2.5 / §7 with its policy owner; binds design. |
| *"The system should be modern."* | **Ambiguous Statement** | Reject from SRS until clarified into observable UI/usability targets. |
| *"The event list shall meet the agreed response-time target."* | **Non-Functional Requirement** | Keep in §6 (`NFR-*`) *only* after filling in exact measurable latency and concurrency load. |

### 5.5 Requirement Catalogue, Status Lifecycle, Review & Change Control (`Day 13` §9–12, pp. 5–6)

A living SRS tracks every requirement through a formal status lifecycle (`Day 13` §9, p. 5):
`Proposed` $\rightarrow$ `Under Review` $\rightarrow$ `Approved` $\rightarrow$ `Implemented` $\rightarrow$ `Verified` *(or `Deferred` / `Rejected`)*.

**Day 13's 9-Item SRS Review Checklist (`pp. 5–6`):**
Before approving an SRS baseline, representatives from business, end users, design, and QA verify:
1. Do purpose and scope match the agreed business problem?
2. Are all relevant user classes and stakeholders represented?
3. Are functional requirements clear and sufficiently complete?
4. Are quality attributes, interfaces, data rules, and constraints included?
5. Are requirements feasible, consistent, prioritised, and verifiable?
6. Are assumptions, dependencies, and open issues visible?
7. Does each requirement have a unique ID and clear source?
8. Can QA testers derive concrete pass/fail checks or acceptance criteria?
9. Have unresolved disagreements and excluded (out-of-scope) features been documented?

Once approved as a **Baseline**, post-approval changes follow **Day 13's 8-Step Change Control Chain** (`§12, p. 6`):
$$\text{Change Request} \rightarrow \text{Clarify Need} \rightarrow \text{Impact Analysis} \rightarrow \text{Assess Value/Risk/Cost/Schedule} \rightarrow \text{Approve / Defer / Reject} \rightarrow \text{Update SRS \& Version} \rightarrow \text{Update RTM, Plans \& Tests} \rightarrow \text{Communicate Decision}$$

---

## 6. Level 3 (Cont.): Quantitative Verification Expressions & Worked Examples

*(Methodology Classification Note: Structuring and authoring an SRS is predominantly a **qualitative specification discipline**. However, an IEEE 830 SRS MUST contain **quantitative measurability expressions** inside every Non-Functional Requirement `[College-Sourced & Case Study 130]` and **quantitative Traceability Coverage tracking** `[Supplementary SE Standard]` so QA can objectively verify compliance.)*

### 6.1 Quantitative Formulas Inside SRS NFRs & Traceability Auditing

1. **Monthly Service Availability Percentage (`NFR-02`, `Day 20` p. 3 & `01_SRS_CaterPro.md`):**
   $$\text{Availability (\%)} = \frac{\text{Total Scheduled Minutes} - \text{Unscheduled Downtime Minutes}}{\text{Total Scheduled Minutes}} \times 100\%$$
2. **Usability Task Success Rate (`NFR-03`):**
   $$\text{Task Success Rate (\%)} = \frac{\text{Completed Trials Within Latency \& Error Bounds}}{\text{Total Representative Staff Trials}} \times 100\%$$
3. **Requirements Traceability Coverage (`RTM Audit` `[Supplementary SE Standard]`):**
   $$\text{Test Coverage of Requirements (\%)} = \frac{\text{Number of SRS Requirements Mapped to } \ge 1 \text{ Test Case}}{\text{Total Approved SRS Requirements}} \times 100\%$$

### 6.2 Step-by-Step Worked Calculations Using CaterPro SRS Metrics

#### Example A: Verifying `NFR-02` (Availability Downtime Budget)
CaterPro operates during core sales and kitchen hours: **08:00 to 22:00 IST** (**14 hours/day**) across a **30-day month**, targeting **$\ge 99.5\%$ availability** (`01_SRS_CaterPro.md` §3.3).
1. **Total Scheduled Monthly Minutes:**
   $$T_{\text{scheduled}} = 30\text{ days} \times 14\text{ hours/day} \times 60\text{ minutes/hour} = \mathbf{25,200\text{ minutes/month}}$$
2. **Maximum Permitted Unscheduled Downtime at 99.5%:**
   $$T_{\text{downtime, max}} = 25,200 \times (1 - 0.995) = 25,200 \times 0.005 = \mathbf{126\text{ minutes/month}} = \mathbf{2.1\text{ hours/month}}$$
   *(Verify against `01_SRS_CaterPro.md` Table 3.2: **`≤ 2.1 hours` unscheduled downtime per 30-day month**—exact match!)*
3. **Pass/Fail Check:** Suppose automated `/health` probes record `84 minutes` (`1.4 hours`) of unscheduled downtime in March:
   $$\text{Measured Availability} = \frac{25,200 - 84}{25,200} \times 100\% = \frac{25,116}{25,200} \times 100\% = \mathbf{99.67\%} \ge 99.5\% \implies \textbf{PASS}$$

#### Example B: Verifying CaterPro RTM Coverage (`01_SRS_CaterPro.md` Appendix B)
CaterPro SRS contains **11 FRs** (`FR-01`–`FR-11`) and **6 NFRs** (`NFR-01`–`NFR-06`), totaling **$11 + 6 = 17$ Release 1 requirements** (`FR-EXT-01` is explicitly tracked as deferred to Release 2).
- Checking `05_Test_Plan_and_Evidence.md` §8: Every single one of the `11` FRs maps to `2–23` test cases (`FR-04` maps to `23` BVA + Decision Table tests), and every one of the `6` NFRs maps to a dedicated test/verification protocol (`TC-NFR01-01`, `VER-NFR02-01`, `VER-NFR03-01`, `TC-NFR04-01`, `TC-NFR05-01`, `TC-NFR06-01`).
- **RTM Coverage:** $\frac{17}{17} \times 100\% = \mathbf{100\%\text{ bidirectional traceability}}$.

---

## 7. Level 4: Practical Examples (General, CEMS & CaterPro)

### 7.1 General Non-CaterPro Example — University Library Book Reservation SRS Snippet
- **Bad SRS Draft:** *"Students can borrow books quickly using PostgreSQL and React, and librarians love the clean dashboard."* (Mixes implementation stack, vague speed, untestable emotion.)
- **IEEE 830 / Day 13 Compliant Snippet:**
  - `FR-LIB-01` *(Must)*: *"The system shall allow an authenticated `Student` with `< 5` active loans and `₹0` overdue fines to place a 48-hour hold on an `AVAILABLE` book copy."* *(Verify: Attempt hold with 4 loans vs. 5 loans vs. ₹50 fine.)*
  - `NFR-LIB-PERF-01` *(Should)*: *"95% of catalog ISBN searches across a database of 100,000 titles shall return results within ≤ 1.5 seconds under 100 concurrent student queries."*
  - **Design Constraint (Separate §7):** *"Authentication shall integrate with the university's existing SAML 2.0 Single Sign-On service."* (Do NOT hardcode `"React"` unless mandated as a corporate stack constraint!)

### 7.2 CEMS College Note Example (`Day 13` §5–7, §10, pp. 3–5)
Day 13 walks through a complete miniature SRS for **College Event Management System (CEMS)**:
- **Purpose (§5.1):** Central platform for students to discover published events and register when capacity remains, and for authorised coordinators to manage events/registrations.
- **Scope Boundary (§5.2):** *In scope:* event listing, event details, student registration, capacity checks, coordinator event management, RBAC, basic reporting. *Out of scope:* external ticket marketplace integration, online payments, personalised event recommendations.
- **User Classes (§5.3):** `Student`, `Event coordinator`, `Administrator`, `IT support`.
- **Sample FRs (§6, pp. 3–4):**
  - `FR-01`: *"The system shall display published events to an authenticated student."*
  - `FR-03`: *"The system shall allow an eligible student to register for an event when capacity is available."*
  - `FR-04`: *"The system shall reject a registration request when the event has reached its capacity."*
  - `FR-05`: *"The system shall permit only authorised coordinator accounts to create or publish events."*
- **Sample NFRs (§7, p. 4):**
  - `NFR-PERF-01`: *"Under the agreed normal-load test, 95% of event-list requests shall complete within two seconds."*
  - `NFR-REL-01`: *"A failed registration attempt shall not be stored as a confirmed registration."*
  - `NFR-USE-01`: *"Registration errors shall identify the issue and explain the corrective action in clear language."*
- **CEMS RTM (§10, p. 5):** Links `FR-04` (Source: *Coordinator workshop*) $\rightarrow$ *Capacity validation* $\rightarrow$ `TC-CAP-01` (*Approved*).

### 7.3 Direct CaterPro Case Study 130 Application (`01_SRS_CaterPro.md`)

CaterPro's SRS (`CATERPRO-SRS-v1.0`) demonstrates a textbook implementation of **IEEE 830 + Day 13 Reconciliation (`DEC-03`)**:

1. **Clear Scope Boundary (§1.2):**
   - *In Scope (Release 1, 32 Working Days):* Menu/Price Master Data (`FR-01`), Menu Quotation Calculation & Snapshot/PDF (`FR-02`, `FR-03`), Kitchen Availability & Double-Booking Prevention (`FR-04`, `FR-05`), Booking State Lifecycle (`FR-06`), `≥25%` Advance & Balance Tracking (`FR-07`), Auto Event Checklists (`FR-08`), RBAC & Audit Logs (`FR-09`), Operational Views (`FR-10`), and Operational Alerts/Overrides (`FR-11`).
   - *Explicitly Out-of-Scope (`DEC-02`):* Online Customer Self-Service Portal (`FR-EXT-01`, `+25` dev days) deferred to Release 2 (`Won't Have This Time`), plus general-ledger accounting and live payment gateways.

2. **Exact 11 Functional Requirements (`FR-01`–`FR-11`) Structured Cleanly:**
   Notice how every FR maps cleanly to a concrete problem in `SWE PS 1.png`:
   - `FR-01`–`FR-03` cure the **18% Word stale-price error (`₹9,72,000/yr`)** by forcing quotes to pull active `PriceSchedule` rates via `IPriceLookup` and freeze `unitPriceSnapshot` on `ISSUED` quotes (valid 7 days) with PDF export.
   - `FR-04`–`FR-06` cure **paper-diary double-bookings of the sole Large Kitchen Team** via guest/date checks (`ASM-02`, `ASM-03`), server-side transactional DB locks, and explicit states (`Quoted → Provisional → Confirmed → InPreparation → Completed / Cancelled / Expired`).
   - `FR-07`–`FR-11` fulfill advance deposit enforcement (`≥25%` per `ASM-04`), automated checklists (`FR-08`), `OWNER`/`SALES`/`KITCHEN_LEAD` RBAC + immutable `AuditLog` (`FR-09`), replacement diary views (`FR-10`), and expiry/hold alerts (`FR-11`).

3. **Exact 6 Measurable NFRs (`NFR-01`–`NFR-06`) — Zero Vague Adjectives:**
   Every NFR specifies **Metric + Target + Measurement Method + Verification ID + Business Rationale**:
   - `NFR-01` (**Price Accuracy**): `100%` active `PriceSchedule` lookup (`0%` stale rate), master price edits reflected in new drafts within `≤ 5 seconds` (`TC-NFR01-01`).
   - `NFR-02` (**Availability**): `≥ 99.5%` scheduled uptime (`≤ 2.1 hrs` unscheduled downtime/month) during `08:00–22:00 IST` (`VER-NFR02-01`).
   - `NFR-03` (**Usability**): `≥ 90%` representative staff complete Quote $\rightarrow$ Capacity Check $\rightarrow$ Advance $\rightarrow$ Confirm in `≤ 3 minutes` with `≤ 1` recoverable error (`VER-NFR03-01`).
   - `NFR-04` (**Response Performance**): `p95 ≤ 2.0 seconds` for quote calc, capacity check, and confirmation under `20` concurrent staff sessions across `≥ 3,000` historical bookings (`TC-NFR04-01`).
   - `NFR-05` (**Reliability & Concurrency**): `0` double-bookings under `100` simultaneous booking attempts via ACID database locks (`TC-NFR05-01`).
   - `NFR-06` (**Security & Auditability**): `100%` RBAC enforcement (`403` on unauthorized mutations) and `100%` transactional `AuditLog` capture (`TC-NFR06-01`).

4. **Bidirectional RTM (`01_SRS_CaterPro.md` Appendix B & `REQUIREMENTS_TRACEABILITY.md`):**
   Every requirement links to its Design Class/Module, UML Diagrams, and specific Test Cases (e.g., `FR-04` $\rightarrow$ `BookingCapacity` (`CapacityService`, `KitchenTeam`) $\rightarrow$ `UC-04`, Class, `Seq-Quote`, `Seq-Book` $\rightarrow$ `TC-BVA-G01..G09`, `TC-BVA-D01..D06`, `TC-DT-01..08`).

---

## 8. Level 4 (Cont.): Comparisons, Advantages & Limitations

### 8.1 Comparing SRS Structural Formats
| Aspect | IEEE Std 830-1998 `[Supp. SE]` | Day 13 Common 10-Section SRS `[College-Sourced]` | CaterPro Hybrid (`DEC-03`) |
|---|---|---|---|
| **Best Strength** | Globally recognised, rigorous external interface & qualification taxonomy. | Lean, modern inclusion of dedicated **Data Requirements**, **Business Rules**, and **RTM** sections. | Satisfies BOTH external IEEE 830 examiner expectations and internal Day 13 templates seamlessly. |
| **Risk if Used Alone** | Can feel verbose if smaller teams blindly copy empty sub-sections. | Doesn't explicitly mention IEEE 830 section numbering expected in formal audits. | Requires a clean Appendix Cross-Map (`01_SRS_CaterPro.md` Appendix A) so readers locate items effortlessly. |

### 8.2 Advantages & Limitations of Writing a Formal SRS
- **Advantages:** Creates an objective contract before coding; enables parallel development (`Quotation` vs. `BookingCapacity`) around agreed interfaces; gives QA exact pass/fail targets (`NFR-01`–`NFR-06`); prevents *"he said, she said"* disputes.
- **Limitations:** Cannot freeze real-world business evolution permanently; poorly maintained SRS documents go stale ("shelfware") if teams skip Day 13's Change Control workflow (`§12`) and code directly from verbal corridor chats.

---

## 9. Common Misconceptions & Examination Mistakes

1. **Misconception: "An SRS should pick the programming language, UI framework, and database engine inside the Functional Requirements."**
   - *Reality (`Day 13` p. 4):* `"Use React and Node.js"` is a **design/technology choice**, NOT a requirement, unless mandated by an approved policy constraint. Keep FRs solution-neutral!
2. **Misconception: "Writing *'The system shall be fast, secure, and user-friendly'* satisfies NFRs."**
   - *Reality (`SWE PS 2.png` & `Day 13` p. 4):* Unmeasurable adjectives make QA verification impossible. Always supply numeric threshold + load/condition + test method.
3. **Misconception: "Once stakeholders sign the SRS, requirements can NEVER change."**
   - *Reality (`Day 13` p. 6):* Approval establishes a **baseline**, not a permanent freeze. Changes occur via documented Change Request $\rightarrow$ Impact Analysis $\rightarrow$ Approval $\rightarrow$ SRS/RTM Update.
4. **Misconception: "Out-of-scope items shouldn't be mentioned in the SRS."**
   - *Reality (`Day 13` p. 3, p. 6):* Explicitly listing Out-of-Scope items (`FR-EXT-01: Customer Portal`) is essential to stop developers or clients from assuming they are included!
5. **Exam Mistake — Missing Negative Behaviour & Data Rules:**
   - Writing *"FR-03: System allows registration"* without specifying what happens when capacity is full (`FR-04` reject) or advance is `< 25%` (`FR-07` block confirmation) leaves half the system unspecified.

---

## 10. Level 5: Engineering-Level Insights & Judgement

1. **Why Immutability Rules (`BR-04` Snapshot Locking) Belong Inside Requirements, Not Just Database Design:**
   Consider a subtle catering dilemma: *Sales sends a quote at ₹650/plate on Monday (`ISSUED`). On Wednesday, tomato prices spike and the Owner updates `PriceSchedule` to ₹720/plate (`FR-01`).* Should Monday's already-sent quote automatically jump to ₹720, or stay frozen at ₹650 for 7 days? That is a **business rule and contractual requirement** (`FR-03`, `BR-04`), NOT a programmer's guess! Capturing `unitPriceSnapshot` freezing directly in SRS §3.2/§3.4 guarantees `NFR-01` stops stale lookups *without* breaking existing customer trust.
2. **How SRS Modularity Enables Parallel Project Scheduling:**
   Notice how CaterPro's 32-day schedule runs `Quotation (C)` and `Booking & Capacity (D)` in parallel (`ASM-09`). That parallelism would dissolve into integration chaos unless SRS §3.1 (`IPriceLookup`, `ICapacityQuery`), §3.4 (`BR-01`–`BR-06`), and §3.5 (`Data Requirements`) act as an unambiguous **contract** between Developer 1 and Developer 2!
3. **Traceability as an Impact-Analysis Radar (`Day 13` p. 6):**
   When someone proposes changing a rule later (e.g., *"Can customers pay a 15% advance instead of 25%?"*), the RTM instantaneously lights up every linked artefact: `FR-07` $\rightarrow$ `PaymentRecord.verifyMinimumAdvance()` $\rightarrow$ `04_sequence_confirm_booking` $\rightarrow$ `DT-R3..R7` $\rightarrow$ `TC-FR07-01..02`. Without an RTM, teams miss half the affected test cases and introduce regression defects.

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Day 30 4-Part Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Trade-off**)*

### Q1. Your Case Study asks for an "IEEE 830-style SRS", yet College Notes Day 13 teaches a 10-section Common SRS Structure without naming IEEE 830. How did you resolve this?
1. **Define:** *IEEE Std 830-1998* is the formal international SRS specification standard organized around Introduction, Overall Description, and Specific Requirements, whereas *Day 13's Common SRS Structure* is a practical 10-section template tailored for academic and small-to-medium projects.
2. **Explain How:** Following the source hierarchy (`AGENTS.md` §2), we structured the SRS using IEEE 830's top-level layout (`§1 Introduction`, `§2 Overall Description`, `§3 Specific Requirements`) while integrating all 10 Day 13 sections (including explicit Data Requirements, Business Rules, Acceptance criteria, and RTM) and documenting a 1-to-1 cross-map (`DEC-03`).
3. **Apply to CaterPro:** In `01_SRS_CaterPro.md` Appendix A, every IEEE 830 sub-clause maps transparently to Day 13's 10 sections (`§1`–`§10`), backed by `FR-01`–`FR-11`, `NFR-01`–`NFR-06`, `BR-01`–`BR-06`, and Appendix B's RTM.
4. **Justify / Limitation:** This satisfies *both* external examiners checking IEEE 830 compliance and internal faculty grading against Day 13 lecture checklists without duplicating content. *Trade-off:* Cross-referencing UML models (`§8` in Day 13) to Deliverable 02 avoids bloating the SRS PDF while keeping single-source integrity.

### Q2. Why must every Non-Functional Requirement in an SRS be measurable, and how did you avoid vague NFRs in CaterPro?
1. **Define:** A *Non-Functional Requirement (NFR)* specifies how well the system performs its functions—covering qualities such as accuracy, availability, usability, latency, concurrency integrity, and security (`Day 13` §7).
2. **Explain How:** Every NFR must replace subjective adjectives (*"fast, easy, reliable"*) with a **measurable target, defined workload/window, measurement method, and pass/fail verification test**.
3. **Apply to CaterPro:** Case Study 130 (`SWE PS 2.png`) explicitly forbids `"the system shall be fast"`. Therefore, all 6 CaterPro NFRs carry hard numbers: `NFR-01` (`0%` stale prices, `≤5s` master-price propagation), `NFR-02` (`≥99.5%` uptime during `08:00–22:00 IST`), `NFR-03` (`≥90%` staff finish Quote-to-Confirm in `≤3 min` with `≤1` error), `NFR-04` (`p95 ≤ 2.0s` at `20` sessions), `NFR-05` (`0` concurrent double-bookings), and `NFR-06` (`100%` RBAC denial + audit log).
4. **Justify / Limitation:** Measurable NFRs allow QA to execute objective pass/fail verification (`TC-NFR01-01` through `TC-NFR06-01`). *Limitation:* Because CaterPro is documentation-first (`DEC-01`), these targets define staging acceptance gates ready for Activity `G` rather than claims of already-executed benchmarks.

### Q3. What is the difference between a Functional Requirement, a Constraint, an Assumption, and a Design Choice inside an SRS?
1. **Define:** Per `Day 13` §8 (p. 4), an *FR* states required observable system behaviour; a *Constraint* is an externally imposed boundary; an *Assumption* is an unconfirmed belief treated temporarily as true; and a *Design Choice* is an internal technical solution decision.
2. **Explain How:** Separating these four prevents developers from treating unconfirmed assumptions as facts or turning arbitrary UI/framework preferences into rigid requirements.
3. **Apply to CaterPro:** `"Allow Sales to calculate menu quotes using active prices"` is a **Functional Requirement (`FR-02`)**. `"Complete Release 1 within 32 working days without the +25-day Portal"` is a **Schedule/Scope Constraint** (`SRS §2.5`, `DEC-02`). `"150–1,000 guests require the single Large Kitchen Team"` is an **Explicit Assumption (`ASM-02`)** awaiting Owner/Kitchen confirmation. `"Implement using Layered Client–Server with ACID DB row locks"` is an **Architecture/Design Decision (`DEC-06`, `ASM-07`)**.
4. **Justify / Limitation:** Keeping them cleanly tagged ensures traceability and honors `AGENTS.md` §9 (*never disguise assumptions as case-study facts*). *Limitation:* Constraints still restrict architecture, so SRS §2.5 records genuine constraints separately from FRs.

### Q4. If an SRS is "Approved" and signed by the Catering Owner, why do you still need a Requirements Traceability Matrix (RTM) and Change Control?
1. **Define:** *SRS Approval* establishes a versioned *Baseline* (`Day 13` §11), an *RTM* connects requirements to sources, design modules, and test cases (`Day 13` §10), and *Change Control* is the formal workflow for evaluating post-baseline modifications (`Day 13` §12).
2. **Explain How:** Approval means everyone agrees on the starting blueprint—not that real-world catering rules will never shift. Whenever a change request arrives, the RTM reveals every affected module and test case during impact analysis before approval.
3. **Apply to CaterPro:** If the Owner later asks to lower the advance deposit from `25%` to `15%`, the RTM immediately traces `FR-07` to `PaymentRecord.verifyMinimumAdvance()`, `04_sequence_confirm_booking`, Decision Table columns `DT-R3..R7`, and test cases `TC-FR07-01..02`.
4. **Justify / Limitation:** This prevents silent "shadow edits" that break consistency between the SRS, UML, and Test Plan. *Trade-off:* Formal change control adds a small administrative step, so projects must distinguish minor wording typos from scope/rule changes affecting cost, risk, or the 32-day schedule.

---

## 12. Chapter Summary & Quick Revision Notes

- **SRS Core Purpose:** Shared reference defining *what* the software must do, its qualities, interfaces, data rules, and constraints—used by Owners, Users, Developers, QA, PM, and Support (`Day 13` §2–3).
- **10 Common Sections (`Day 13`) + IEEE 830 (`DEC-03`):** Intro, Overall Description, FRs, External Interfaces, Data Requirements, NFRs, Business Rules/Constraints, Models/Use Cases, Acceptance/Verification, Appendices/RTM.
- **6 Good Writing Practices (`Day 13` §6):** Unique ID, precise terms, explicit conditions & failure outcomes, singular/atomic scope, behaviour-over-implementation, linked source/priority/verification.
- **Keep Separate (`Day 13` §8):** FR vs. Design Decision (`"Use React"` = design) vs. Assumption vs. Constraint vs. Ambiguity vs. Measurable NFR.
- **RTM + 9-Item Checklist + Change Control:** Baseline $\ne$ frozen forever; changes flow through *Request $\rightarrow$ Clarify $\rightarrow$ Impact Analysis $\rightarrow$ Approve/Defer/Reject $\rightarrow$ Update SRS & RTM $\rightarrow$ Communicate*.

---

## 13. Practice Questions with Full Solutions

### Question 1 (Classify & Fix Mixed Statements — `Day 13` §8 Pattern)
Classify each statement collected for a Railway Parcel Booking system as **FR**, **NFR**, **Design Decision**, **Assumption**, **Constraint**, or **Ambiguous**, and fix any defective item:
1. *"Use MongoDB and Tailwind CSS for the parcel tracking system."*
2. *"The system shall calculate parcel freight cost based on weight slab and destination zone."*
3. *"Every parcel booking counter has a barcode scanner plugged in."*
4. *"The parcel search screen must be ultra-responsive."*
5. *"All booking records must be retained for 7 years per Indian GST audit law."*

**Solution:**
1. **Design / Technology Decision** — Remove from FRs; move to Architecture Decision Record unless mandated by an approved enterprise standard.
2. **Functional Requirement (FR)** — Valid behaviour (`FR-PAR-01`). Improve slightly by adding verification idea (e.g., verify weight `5 kg` to Zone B matches tariff table).
3. **Assumption** — Record in Assumptions Register and verify hardware availability at every parcel counter before launch (if confirmed mandatory by Railways, record hardware interface constraint).
4. **Ambiguous Statement** — Rewrite as a measurable **NFR**: *"95% of parcel tracking searches by Waybill ID shall return current status within ≤ 1.5 seconds under 50 concurrent clerk sessions."*
5. **Legal / Policy Constraint (plus Data Retention Rule)** — Document in SRS §2.5 / §7 Business Rules & Data Retention (`7-year immutable retention`).

---

### Question 2 (Quantitative NFR Verification & RTM Coverage)
A Catering SRS defines `NFR-AV`: *"≥ 99.0% uptime during operational hours (`07:00–23:00`, `16 hours/day`) over a 30-day month."*
1. Compute the **maximum allowed unscheduled downtime in hours and minutes** per 30-day month.
2. If an outage lasts **310 minutes** in April (30 days), does the system pass or fail `NFR-AV`? Show exact steps.

**Solution:**
1. **Total Scheduled Monthly Minutes:**
   $$30\text{ days} \times 16\text{ hours/day} \times 60\text{ min/hour} = \mathbf{28,800\text{ minutes}}$$
2. **Maximum Allowed Downtime for `99.0%` Availability:**
   $$28,800 \times (1 - 0.990) = 28,800 \times 0.01 = \mathbf{288\text{ minutes}} = \mathbf{4.8\text{ hours}}$$
3. **Evaluate 310 Minutes Outage:**
   $$\text{Measured Availability} = \frac{28,800 - 310}{28,800} \times 100\% = \frac{28,490}{28,800} \times 100\% = \mathbf{98.92\%}$$
   Since $98.92\% < 99.0\%$ (exceeded `288 min` budget by `22 min`), the system **FAILS** `NFR-AV`.

---

### Question 3 (Post-Approval Change Control Impact Analysis — `Day 13` §12)
After CaterPro's SRS `v1.0` baseline is approved, a sales manager submits a change request: *"Allow Sales Staff to mark a confirmed wedding booking as 'On Hold — Pending Menu Revision' without releasing the Large Kitchen Team."* Using Day 13's Change Control Chain, identify **5 affected artefacts/areas** and recommend a governance decision.

**Solution:**
- **Impact Analysis via RTM:**
  1. **SRS FRs & Business Rules (`FR-06`, `BR-06`):** Introduces a new booking state or sub-state (`Confirmed` vs. `OnHold_MenuRevision`), altering `Valid Transitions`.
  2. **UML State-Machine Diagram (`06_state_booking_lifecycle`):** Must add transition rules, guard conditions, and timeout limits (otherwise indefinite holds tie up the single Large Team!).
  3. **Capacity & Pricing (`FR-03`, `FR-05`):** Does revising the menu expire the old `PriceSchedule` snapshot and trigger current `IPriceLookup` rates? What if guest count crosses `149 ↔ 150`?
  4. **Kitchen Checklist (`FR-08`):** Checklist already auto-generated at `Confirmed` (`04_sequence_confirm_booking`) would go stale and require regeneration/sync.
  5. **Testing (`05_Test_Plan_and_Evidence.md`):** New State-Transition (`TC-ST-*`) and Decision-Table (`DT-*`) regression tests required.
- **Recommended Decision:** Either **Defer** to Release 2 or **Reject as a redundant state**, explaining that a confirmed booking already holds `LOCKED` capacity (`NFR-05`) and menu revisions can be modeled cleanly as an `OWNER`-audited revision on an existing `Confirmed` booking with checklist re-sync—avoiding schedule disruption to `D (12d)` and `G (6d)`.

---

## 14. Source Traceability Log

| Concept / Fact in Chapter 13 | Exact Source Artefact | Section / Page | Classification Tag |
|---|---|---|---|
| Definition, purpose, and 6 user audiences of SRS | `Day_13_Software_Requirements_Specification_SRS_Student_Book.pdf` | §1–3, p. 2 | `[College-Sourced]` |
| Common 10-Section SRS Structure | `Day_13_Software_Requirements_Specification_SRS_Student_Book.pdf` | §4, pp. 2–3 | `[College-Sourced]` |
| CEMS Example SRS, FRs, NFRs, 6 good writing practices | `Day_13_Software_Requirements_Specification_SRS_Student_Book.pdf` | §5–7, pp. 3–4 | `[College-Sourced]` |
| Separating Requirements, Design, Assumptions & Constraints | `Day_13_Software_Requirements_Specification_SRS_Student_Book.pdf` | §8, p. 4 | `[College-Sourced]` |
| Requirement Catalogue fields, statuses, RTM, 9-item Review Checklist, Approval, Change Control chain | `Day_13_Software_Requirements_Specification_SRS_Student_Book.pdf` | §9–12, pp. 5–6 | `[College-Sourced]` |
| IEEE Std 830-1998 3-part structure & 8 desirable SRS qualities; RTM Coverage % metric | IEEE Std 830-1998 | Standard §4–5 | `[Supplementary SE Standard]` |
| Availability % formula (`Available ÷ Scheduled × 100`) | `Day_20_Software_Quality_Assurance_Metrics_and_Maintenance_Student_Book.pdf` | §6, p. 3 | `[College-Sourced]` |
| CaterPro IEEE 830 ↔ Day 13 reconciliation (`DEC-03`), 11 FRs, 6 NFRs, 25,200 min/2.1 hr check, RTM | `01_SRS_CaterPro.md`, `DECISION_LOG.md`, `REQUIREMENTS_TRACEABILITY.md`, `05_Test_Plan_and_Evidence.md` | Verified baseline | `[CaterPro Project-Specific]` |
