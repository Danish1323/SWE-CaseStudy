# Chapter 14: Requirements Validation, Feasibility Study, and Requirements Management

**Chapter:** 14 of 32  
**Syllabus Module & Topic:** Module II — Requirements Engineering (Topics 2.7: *Feasibility Study*, 2.8: *Requirement Validation*, 2.9: *Requirement Management*; Lecture Extension E2: *Controlled Change Management*)  
**Primary College Source PDF:** `Day_14_Requirements_Validation_Feasibility_and_Management_Student_Book.pdf` (pp. 1–6)  
**Supporting College Sources:** `Day_9_Requirements_Engineering_Process_Student_Book.pdf` (§5, §9–10, pp. 3–7); `Day_13_Software_Requirements_Specification_SRS_Student_Book.pdf` (§9–12, pp. 5–6)  
**Related CaterPro Deliverables:** [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) (§5) | [04_Business_Case_and_Scope_Decision.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/04_Business_Case_and_Scope_Decision.md) (§2–5) | [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md) (`DEC-02`) | [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Distinguish **Verification** (*"Are we building/specifying it right?"*) from **Validation** (*"Are we building the right system for stakeholder needs?"*).
2. Apply **five requirements validation techniques** (reviews/walkthroughs, prototyping, test-case derivation, model/scenario validation, and acceptance-criteria review) plus the **11-point validation checklist**.
3. Conduct a **5-dimension Feasibility Study** (Technical, Economic, Operational, Schedule, Legal/Policy) and select among the **six official feasibility outcomes** rather than asking only *"Can we code it?"*
4. Execute **Requirements Management** across the lifecycle using unique IDs, **versioning**, **baselines**, **traceability**, and clear **governance roles**.
5. Run a disciplined **7-step Change-Control Workflow** with multi-area **Impact Analysis** so post-baseline changes never destabilise design or schedules silently.
6. Defend CaterPro's **5-dimension Customer Portal Feasibility Assessment (`DEC-02`)** and annual loss justification (`₹9,72,000/yr`) in an external viva.

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **RE Process Overview** ([Chapter 09](09_requirements_engineering_process.md)): Where Feasibility (Stage 1), Validation (Stage 5), and Management (Stage 6) operate across the RE lifecycle.
- **Requirements Analysis & MoSCoW** ([Chapter 12](12_requirements_analysis_moscow_and_conflicts.md)): How candidate needs are clarified and scoped.
- **SRS Structure & RTM** ([Chapter 13](13_software_requirements_specification_srs.md)): The baseline document and traceability links being validated and managed.

---

## 3. Level 1: Absolute Beginner Explanation & Real-World Analogy

Imagine opening a brand-new **neighbourhood bakery**:
- **Verification** is reading your recipe cards carefully to check that every ingredient has exact gram measurements, baking temperatures, and oven times—nothing says *"add a pinch of mystery spice"* or *"bake until nice."*
- **Validation** is baking a small sample tray and letting your **actual customers taste it**! Maybe your recipe was 100% grammatically precise (verified), *yet* you accidentally wrote 300 grams of salt instead of sugar, or your neighbourhood wanted gluten-free bread instead of cupcakes. Perfect spelling on the wrong product still fails!
- **Feasibility Study** is checking *before* you sign a 3-year shop lease: Do we have commercial ovens (**Technical**)? Will daily cake sales actually cover rent and flour (**Economic**)? Do our bakers know how to operate the new mixer (**Operational**)? Can we renovate before Diwali wedding rush (**Schedule**)? And do we have municipal FSSAI food safety permits (**Legal / Policy**)?
- **Requirements Management & Change Control** is what happens when a customer asks mid-order: *"Can we switch this 2-tier vanilla cake to a 4-tier eggless mango cake for tomorrow morning?"* You don't just nod blindly—you check oven capacity, extra ingredient cost, delivery schedule, and baking staff availability *before* promising *"Yes."*

> **Core Idea (`Day 14` p. 2):** *Validation asks whether the requirements describe the system stakeholders actually need; feasibility asks whether the proposed solution is practical; requirements management controls requirements and changes throughout the project.*

---

## 4. Level 2: Technical Definitions & Core Problem Solved

### 4.1 Formal Definitions (`Day 14` §2, §6, §8, §10, §14, pp. 2–6)

- **Verification:** Checking whether work products (such as an SRS, UML model, or code) are specified or produced **correctly against rules, syntax, and criteria** (*"Are we building/specifying the product right?"*).
- **Validation:** Checking whether documented requirements or finished systems actually represent **what stakeholders need in their real-world workflow** (*"Are we building the right product?"*).
- **Feasibility Study:** A structured evaluation conducted before committing major resources to assess whether a proposed system or scope option is practical, realistic, affordable, and worthwhile across technical, economic, operational, schedule, and legal/policy dimensions.
- **Requirements Management:** The ongoing process of recording, organising, tracking, communicating, and controlling requirements—and changes to them—from initial elicitation through delivery and maintenance.
- **Change Request (CR):** A formally recorded proposal to add, modify, defer, or remove an existing requirement or baseline rule.
- **Impact Analysis:** Systematic investigation of everything a proposed Change Request will touch across business rules, data schemas, design, code, UI, reports, schedule, cost, risks, and regression tests.
- **Baseline:** An agreed, version-numbered reference edition of requirements used to control future changes (`Day 14` §10, p. 5).
- **Version History:** A chronological audit trail recording version numbers, dates, authors, summaries of change, reviewers, and approval status.

### 4.2 Verification vs. Validation Side-by-Side (`Day 14` §2, p. 2)

| Concept | Central Question (`Day 14` p. 2) | Requirements Example | Danger If Missing |
|---|---|---|---|
| **Verification** | Are the requirements and work products specified **correctly and consistently**? | Reviewing an SRS for unique IDs, zero contradictory guest thresholds, measurable NFRs, and RTM links. | Well-intentioned features are written so vaguely (`"shall be fast"`) that developers cannot build or test them reliably. |
| **Validation** | Do the requirements describe the **right system** for real stakeholder needs? | Sitting with Sales Staff and Kitchen Lead to walk through booking & advance scenarios step-by-step. | An SRS can be 100% consistent and unambiguous yet specify a workflow that staff refuse to use in real life. |

---

## 5. Level 3: Deep Conceptual Mechanics, Reasoning & Principles

### 5.1 Five Requirements Validation Techniques (`Day 14` §3.1–3.5, p. 2)

1. **Requirements Reviews and Walkthroughs (`§3.1`):**
   Stakeholders and team members inspect each requirement aloud together:
   - Check which genuine business need each item supports.
   - Probe terms, preconditions, outcomes, and error paths.
   - Log every finding with an **owner**, **corrective action**, and **status**.
   - Revise and re-circulate updates for confirmation.
2. **Prototyping (`§3.2`):**
   Using paper sketches, wireframes, or clickable UI mockups so non-technical users react to a *visible* workflow rather than abstract paragraphs. Watch where users hesitate or misclick—that reveals missing labels or unrealistic assumptions (`Day 6` Prototype synergy).
3. **Test-Case Derivation (`§3.3`):**
   Attempt to write a concrete pass/fail test case from every single requirement *before coding starts*. **Diagnostic rule:** If QA cannot state what input and observable output proves pass vs. fail, the requirement is incomplete or ambiguous!
4. **Model and Scenario Validation (`§3.4`):**
   Walk step-by-step through Use Cases, Activity swimlanes, Sequence calls, or State-Machine transitions with end users—testing **happy paths**, **alternate paths**, **error/rejection conditions**, and **role permissions**.
5. **Acceptance Criteria Review (`§3.5`):**
   Agree upfront on observable, objective conditions (such as Gherkin `Given–When–Then` scenarios or measurable NFR thresholds) required for UAT sign-off.

### 5.2 The 11-Point Validation Checklist (`Day 14` §4, pp. 2–3)

An SRS passes validation only when every check passes (and if gaps appear, **validation loops back** iteratively to elicitation/analysis):
1. Does each requirement support a real business goal, stakeholder need, policy, or constraint?
2. Are all relevant stakeholders represented in the review?
3. Is wording clear, singular (atomic where practical), and unambiguous?
4. Are normal, alternate, and error scenarios covered?
5. Are requirements feasible and mutually consistent?
6. Can each requirement be verified using objective evidence or a defined review method?
7. Are security, privacy, accessibility, performance, and operational needs addressed?
8. Are assumptions, dependencies, exclusions, and unresolved issues visible?
9. Are MoSCoW priorities and approval status recorded?
10. Have corrections been re-reviewed by the appropriate stakeholders?
11. Does traceability link backward to sources and forward to planned verification?

### 5.3 The 5 Dimensions of a Feasibility Study (`Day 14` §6–7, pp. 3–4)

> **Critical Insight (`Day 14` p. 3):** *"Feasibility is not just 'Can we code it?' A technically possible solution may still be too expensive, too late, difficult to operate, or inconsistent with policy."*

| Feasibility Dimension | Core Diagnostic Questions (`Day 14` p. 3) | Real-World Failure Example |
|---|---|---|
| **1. Technical** | Can available technology, team skills, infrastructure, and external integrations reliably build and run it? | Promising real-time payment gateway sync or concurrent locking when the team lacks concurrency/security tooling. |
| **2. Economic** | Do quantified/operational benefits justify development, hosting, training, and ongoing maintenance costs? | Spending ₹20 lakhs to automate a manual form that loses ₹10,000/year. |
| **3. Operational** | Does it fit real staff workflows? Will staff adopt and sustain it with realistic training and support? | Building a complex 12-screen flow for busy catering staff who revert to paper diaries during rush hours. |
| **4. Schedule** | Can the committed scope be designed, integrated, tested, and trained before the hard business deadline? | Accepting +25 extra dev days inside a 32-day fixed delivery window. |
| **5. Legal / Policy** | Does the system obey applicable laws, contracts, tax/audit retention, privacy/PII rules, and company policies? | Storing unencrypted customer payment details or allowing unauthorized staff to alter audited prices. |

**Six Official Feasibility Outcomes (`Day 14` p. 4):**
1. **Proceed** (all 5 dimensions viable as proposed)
2. **Proceed with conditions** (e.g., proceed *only* after prototype confirmation of concurrency locks)
3. **Investigate further** (e.g., run a 3-day technical spike or get vendor cost estimates)
4. **Revise scope** (e.g., deliver Internal Release 1 now; defer Customer Portal to Release 2)
5. **Choose an alternative** (e.g., exportable PDF quotes instead of live customer web portal)
6. **Do not proceed** (terminate proposal because benefits never justify costs/risks)

### 5.4 Requirements Management, Change Control & Governance Roles (`Day 14` §8–11, pp. 4–5)

**Requirements Management does NOT mean banning changes (`Day 14` p. 4).** It ensures changes are **visible, evaluated, authorised, and traced** through a **7-Step Change-Control Workflow** (`§9, p. 4`):

```mermaid
flowchart LR
    S1["1. Raise and Record CR"] --> S2["2. Clarify Reason and Benefit"]
    S2 --> S3["3. Impact Analysis (Scope, Design, Data, Tests, Cost, Schedule, Risk)"]
    S3 --> S4{"4. Governance Decision"}
    S4 -->|"Approve"| S5["5. Update Req and Version"]
    S4 -->|"Defer / Reject / Need Info"| S5B["Log Decision and Notify"]
    S5 --> S6["6. Update RTM, Plans and Tests"]
    S6 --> S7["7. Communicate and Verify Post-Build"]
```

**Six-Area Impact Analysis Lens (`Day 14` pp. 4–5):** Every change request must examine: (1) *Business rules*, (2) *Data / status*, (3) *Capacity / concurrency*, (4) *Communication / alerts*, (5) *Reports / dashboards*, and (6) *Testing / regression*.

**Governance Roles (`Day 14` §11, p. 5):**
- **Stakeholder / Product Owner:** Clarifies business need, priority, and acceptance within authority.
- **Business / Requirements Analyst:** Elicits, analyses, documents, validates, and maintains traceability.
- **Developer / Architect:** Assesses technical feasibility, dependencies, and design/code effort impact.
- **Tester / QA:** Evaluates verifiability, writes acceptance tests, and identifies regression impact.
- **Project Manager / Team Lead:** Coordinates change workflow and assesses cost, schedule, and CPM float impact.
- **Approver / Governance Owner:** Holds final sign-off authority for scope, budget, or policy shifts.

---

## 6. Level 3 (Cont.): Feasibility Calculations & Step-by-Step Worked Examples

*(Methodology Classification Note: Requirements validation checklists and change-control workflows are **qualitative procedural disciplines**. In contrast, **Economic Feasibility** and **Schedule Feasibility** require rigorous **quantitative arithmetic** `[CaterPro Case Study + Supplementary SE Standard]`. Per `AGENTS.md` §5.D, CaterPro does not invent unverified software build costs or artificial ROI percentages; instead, it quantifies verified annual business loss alongside exact schedule expansion.)*

### 6.1 Feasibility Formulas

1. **Annual Operational Error Loss (`SWE PS 1.png` / `04_Business_Case_and_Scope_Decision.md`):**
   $$Q_{\text{affected}} = N_{\text{events}} \times r_{\text{err}}$$
   $$L_{\text{annual}} = Q_{\text{affected}} \times L_{\text{avg}}$$
2. **Standard Economic Feasibility Metrics `[Supplementary SE Standard]`** *(used when project implementation cost $C_{\text{dev}}$ is known)*:
   $$\text{Net Annual Benefit} = \text{Annual Benefit (Savings)} - \text{Annual Operating Cost}$$
   $$\text{Payback Period (Years)} = \frac{\text{Initial Development Cost }(C_{\text{dev}})}{\text{Net Annual Benefit}}$$
   $$\text{ROI (\%)} = \frac{\text{Total Net Benefit Over Horizon} - C_{\text{dev}}}{C_{\text{dev}}} \times 100\%$$
3. **Schedule Feasibility Buffer / Overrun Ratio:**
   $$\text{Schedule Impact (\%)} = \frac{T_{\text{new}} - T_{\text{baseline}}}{T_{\text{baseline}}} \times 100\%$$

### 6.2 Step-by-Step Worked Examples

#### Worked Example A — CaterPro Economic Feasibility Baseline (Fixed Case-Study Data)
Using exact figures from `SWE PS 1.png` (`600` annual events, all quoted; `18%` outdated-price error rate; `₹9,000` average loss/affected event):
1. **Total Quotations per Year:** $Q_{\text{total}} = 600$ (per *"assume all quoted"*).
2. **Affected Quotations Using Outdated Prices:**
   $$Q_{\text{affected}} = 600 \times \frac{18}{100} = 600 \times 0.18 = \mathbf{108\text{ affected events/year}}$$
3. **Estimated Annual Financial Loss:**
   $$L_{\text{annual}} = 108 \times ₹9,000 = \mathbf{₹9,72,000/\text{year}} \quad (\text{or }\mathbf{₹81,000/\text{month}})$$
4. **Why This Justifies Economic Feasibility Without Inventing Costs (`AGENTS.md` §5.D):**
   Because Case Study 130 provides no vendor development budget ($C_{\text{dev}}$), we must **not** fabricate a cost or fake Payback Period. Instead, the Business Case establishes that avoiding up to **₹9,72,000/year** (plus eliminating Large Kitchen Team double-booking penalties) creates a substantial economic ceiling justifying a lean **32-working-day** internal build (`2` developers, `1` PM/BA, `1` QA per `ASM-09`), while candidly explaining why `₹9,72,000` is an **estimate** rather than a guaranteed saving (`ASM-05`).

#### Worked Example B — General Cost-Benefit Payback Calculation `[Supplementary SE Standard]`
Suppose an external client (unrelated to CaterPro) proposes an inventory system costing **$C_{\text{dev}} = ₹6,00,000$** upfront plus **$₹60,000/\text{year}$** cloud/support cost, saving **$₹3,60,000/\text{year}$** in spoiled stock:
1. **Net Annual Benefit:** $₹3,60,000 - ₹60,000 = \mathbf{₹3,00,000/\text{year}}$.
2. **Payback Period:** $\frac{₹6,00,000}{₹3,00,000/\text{yr}} = \mathbf{2.0\text{ years}}$.
3. **3-Year Net ROI:** $\frac{(₹3,00,000 \times 3) - ₹6,00,000}{₹6,00,000} \times 100\% = \frac{₹3,00,000}{₹6,00,000} \times 100\% = \mathbf{+50\%}$.
   *(Decision: Economically feasible over a 3-year horizon if schedule and operational readiness pass.)*

---

## 7. Level 4: Practical Examples (General, CEMS & CaterPro)

### 7.1 General Non-CaterPro Example — Biometric Attendance Rollout in Rural Clinics
A health NGO proposes facial-recognition attendance tablets across 40 rural clinics in 30 days:
- **Technical:** Facial recognition works offline? Needs local caching if 4G drops.
- **Economic:** Tablet hardware + licensing exceeds ₹18L vs. existing manual register cost.
- **Operational:** Nurses wear surgical masks on duty! Biometric face-scan fails during mask use $\rightarrow$ **High Operational Risk** unless replaced by badge NFC/PIN!
- **Schedule:** 40-clinic hardware procurement + training cannot complete in 30 days.
- **Outcome:** **Choose an Alternative / Revise Scope** — switch to simple PIN/NFC check-in and pilot 5 clinics first. Notice how validation + operational feasibility saved the project before a single line of facial-recognition code was written!

### 7.2 CEMS College Note Example (`Day 14` §5, §7, §9, pp. 3–5)
1. **CEMS Requirement Validation (`Day 14` §5, p. 3):**
   - *Initial statement:* `"Students can register for events easily."`
   - *Validation findings:* Missing eligibility/sign-in rules, duplicate registration rule, capacity rule, measurable usability target, and pass/fail testability.
   - *Refined & Validated statements:* (a) `"The system shall allow an authenticated eligible student to register when capacity is available."` (b) `"After submission, the system shall display whether registration succeeded or was rejected."`
2. **CEMS 5-Dimension Feasibility (`Day 14` §7, p. 4):**
   - *Technical:* Core web workflow achievable, *but* concurrent registration locking needs a small technical prototype proof.
   - *Operational:* Users manage parts digitally, *but* adoption needs walkthroughs and short user guides.
   - *Schedule:* A limited first release fits the college fest deadline if **Must-have** scope is prioritised with a buffer.
3. **CEMS Change Request Impact Analysis (`Day 14` §9, pp. 4–5):**
   - *CR:* `"Allow students to cancel event registrations."`
   - *Impacts identified across all 6 areas:* Business rules (cancellation deadline/exceptions), Data/status (`Cancelled` status vs. deleting record so audit history stays), Capacity (seat freed immediately?), Communication (student email + coordinator alert?), Reports (exclude cancelled from active headcount), and Testing (`TC-CAN-01` + permission/deadline regression tests).

### 7.3 Direct CaterPro Case Study 130 Application

#### A. CaterPro 5-Dimension Feasibility Matrix — Release 1 (Internal) vs. Release 1 + Customer Portal (`DEC-02`)
| Feasibility Dimension | Option A: Release 1 Internal System (32 Working Days) | Option B: Include Online Customer Portal (+25 Dev Days) | Verdict & Rationale (`DEC-02`, `04_Business_Case`) |
|---|---|---|---|
| **Technical** | **Feasible:** Layered Client–Server web app with ACID DB row locks (`DEC-06`, `ASM-07`) proven in staging concurrency test (`TC-NFR05-01`). | **Risky in Rel 1:** Adds public authentication, PII encryption, rate limiting, CSRF/anti-bot hardening before internal data stabilizes. | Defer Portal; implement API Gateway seam so Rel 2 plugs in cleanly. |
| **Economic** | **Strongly Justified:** Directly stops `₹9,72,000/yr` (`₹81,000/mo`) stale-price errors + double-bookings (`ISS-01`, `ISS-02`). | **Delays Savings:** Captures **zero** extra internal loss reduction while delaying ₹81,000/mo recovery by ~1.25+ months. | Internal core captures 100% of quantified `₹9.72L/yr` leakage first. |
| **Operational** | **High Adoption Fit:** Staff requested internal tool first (`SWE PS 1.png`); UI timed for `≤ 3 min` quote-to-confirm (`NFR-03`). | **High Resistance Risk (`R-02`):** Forces untrained staff to handle live web inquiries alongside learning internal workflows; exposes unverified prices externally. | Honor staff readiness; supply PDF quotes (`FR-03`) for customers in Rel 1. |
| **Schedule** | **Feasible:** Meets exact `32-working-day` CPM baseline (`A+B+C+G+H` & `A+D+E+G+H`). | **Infeasible for Baseline:** `+25 dev days` increases timeline `+78.1%` (`32d → 57+ working days`), plus extra QA (`G`) time. | **Violates fixed 32-day schedule constraint (`AGENTS.md` §3).** |
| **Legal / Policy** | **Low Exposure:** Internal RBAC (`OWNER`, `SALES`, `KITCHEN_LEAD`), immutable 7-yr financial `AuditLog` (`NFR-06`). | **High Exposure:** Public internet customer PII privacy & unauthenticated price-list scraping risks. | Harden security first internally; open public portal in Release 2. |
| **Feasibility Outcome** | **PROCEED** *(with prototype/UAT validation gates)* | **REVISE SCOPE / DEFER TO RELEASE 2 (`Won't Have`)** | Approved by **Catering Company Owner** (`DEC-02`). |

#### B. Worked Validation of a CaterPro Requirement (`Day 14` §4–5 Pattern)
- *Initial Raw Note:* `"Ensure the large kitchen team is never double-booked."`
- *Validation Walkthrough with Kitchen Lead & Sales (`§3.1, §3.4`):*
  - Asked: *How many guests require the Large Team?* $\rightarrow$ Documented `150–1,000` (`ASM-02`).
  - Asked: *What if two sales staff click Confirm on the same Saturday?* $\rightarrow$ Added server-side ACID DB row lock (`NFR-05`, `04_sequence_confirm_booking`).
  - Asked: *What if a provisional client cancels?* $\rightarrow$ Added `BookingState` release rule (`FR-06`, `BR-06`).
  - *Test-Case Derivation Check (`§3.3`):* Immediately produces `TC-BVA-G04/05/06` (`149/150/151`), `DT-R8` (*Block Double-Book*), and `TC-NFR05-01` (*100-thread race test*).

#### C. Worked CaterPro Post-Baseline Change Request (`Day 14` §9 Pattern)
Suppose during Week 3, Sales raises **`CR-01`:** *"Allow `OWNER` to override the minimum 3-day event lead time (`ASM-03`) for last-minute corporate VIP lunches."*
1. **Record & Clarify:** Raised by Sales Lead; VIP corporate clients occasionally request 48-hour emergency lunches if a Standard Kitchen Team sits idle.
2. **6-Area Impact Analysis:**
   - *Business Rules:* `BR-03` allows exception *only* if `OWNER` authenticates override (`FR-11`) and `1` Standard Team is verified free.
   - *Data / Status:* `AuditLog` captures override flag, `OWNER` ID, and reason (`FR-09`).
   - *Capacity:* Does **not** bypass `NFR-05` kitchen team capacity lock—cannot override a full team!
   - *Communication:* Kitchen Lead receives high-priority alert (`FR-11`) on `< 3`-day bookings.
   - *Reports:* Override count appears in Owner governance summary.
   - *Testing & Schedule:* Adds 2 test cases (`TC-BVA-D01` regular `SALES` rejected + `TC-FR11-02` `OWNER` override allowed); fits inside `BookingCapacity` (`D`) / `FR-11` (`Could Have`) without shifting `32-day` CPM finish.
3. **Decision & Traceability:** Approved by PM & Owner; SRS `v1.1` updated (`BR-03`, `FR-11`), RTM updated, regression tests added.

---

## 8. Level 4 (Cont.): Comparisons, Advantages & Limitations

### 8.1 Comparing Validation Techniques
| Technique | Strongest At Catching | Blind Spot / Limitation |
|---|---|---|
| **Reviews & Walkthroughs** | Ambiguities, missing error paths, policy mismatches, cross-role conflicts. | Participants may gloss over dense prose unless guided by a checklist (`Day 14` §4). |
| **Prototyping** | Usability confusion (`NFR-03`), confusing screen layouts, hidden workflow assumptions. | Users may mistake a clickable mockup for finished software and pressure skipping engineering (`Day 6` risk). |
| **Test-Case Derivation** | Untestable adjectives (*"easy, fast"*), missing numeric boundaries (`149/150`). | Only validates what you already know to ask; won't discover unmentioned business needs. |
| **Model / Scenario Validation** | Missing states (`Expired`, `Cancelled`), concurrency races (`Provisional` vs `Confirmed`). | Requires explaining simple diagram flow clearly to non-technical stakeholders. |

### 8.2 Advantages & Limitations of Feasibility Studies & Change Control
- **Advantages:** Prevents multi-month failures caused by non-technical blockers (legal bans, staff rejection, unrealistic deadlines); shields baselines from silent scope creep (`Risk R-05`).
- **Limitations:** Early feasibility relies on estimates (e.g., `+25` days for the portal, `₹9,72,000/yr` historical error projection); over-bureaucratic change control on tiny cosmetic typos slows teams down if lightweight triage isn't used.

---

## 9. Common Misconceptions & Examination Mistakes

1. **Misconception: "Verification and Validation mean the exact same thing."**
   - *Reality (`Day 14` p. 2):* **Verification** = *"Are work products specified/built correctly against specs?"* (e.g., SRS formatting, unique IDs, unit tests). **Validation** = *"Do requirements/products meet real stakeholder needs?"* (e.g., Kitchen Lead confirming workflow accuracy).
2. **Misconception: "Feasibility Study only checks whether programmers have the technical skill to code it."**
   - *Reality (`Day 14` p. 3):* A technically simple feature can still fail **Schedule** (`+25` days breaking a 32-day deadline), **Operational** (staff refusing to adopt it), **Economic**, or **Legal/Policy** checks!
3. **Misconception: "Requirements Management exists to freeze requirements and reject every change."**
   - *Reality (`Day 14` p. 4):* Requirements management makes changes *visible, impact-analysed, authorised, versioned, and traced*—it prevents *uncontrolled* chaos, not legitimate adaptation.
4. **Misconception: "If a stakeholder emails a developer directly to tweak a booking rule, the developer should just code it right away to be helpful."**
   - *Reality (`Day 14` p. 5):* Informal side-channel changes bypass RTM, tests, and capacity safety checks, creating hidden discrepancies between SRS, UML, code, and QA!

---

## 10. Level 5: Engineering-Level Insights & Judgement

1. **Why Validation Must Test Failure Paths, Not Only Happy Paths:**
   When reviewing requirements with a Catering Owner, everyone agrees happily on *"Quote → Advance → Confirmed."* Experienced engineers deliberately probe **failure paths**: *What happens at `24.99%` advance? What happens if two users book the last team concurrently? What happens if a `Provisional` hold sits unpaid for 48 hours?* Every single critical CaterPro safeguard (`FR-05`, `FR-06`, `FR-07`, `NFR-05`) was discovered by validating exception scenarios (`Day 14` §3.4).
2. **Why Feasibility Is a Multi-Gate Filter Rather Than a One-Time Checkbox:**
   At Day 2, feasibility evaluated whether the Customer Portal fit Release 1 (`DEC-02`). At Milestone `M1` (Day 13), operational/data readiness checks whether Master Data (`B`) is clean enough for `Quotation (C)`. At Release 2 entry (`04_Business_Case` §5.7), feasibility checks 30–60 days of clean live internal pricing telemetry *before* opening the public portal.
3. **Lightweight vs. Heavyweight Change Control:**
   Don't use a 10-page committee board for changing a PDF font color, *and* don't allow a verbal hallway nod to alter `ASM-04` (`25%` advance threshold) or `DEC-02` (Portal scope). Calibrate change approval authority strictly to impact on **scope, schedule/CPM float, risk, and safety**.

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Day 30 4-Part Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Trade-off**)*

### Q1. Explain the difference between Verification and Validation, and show how you applied both to CaterPro's requirements.
1. **Define:** *Verification* checks whether specifications and artefacts conform correctly to rules, formatting, and internal consistency, whereas *Validation* checks whether those requirements accurately capture the real system stakeholders actually need (`Day 14` §2).
2. **Explain How:** Verification uses checklists, ID uniqueness audits, and consistency checks; Validation uses stakeholder walkthroughs, prototypes, scenario stepping, and test-case derivation.
3. **Apply to CaterPro:** We *verified* `01_SRS_CaterPro.md` using Day 13's 9-item review checklist, verifying exact counts (`11 FRs`, `6 measurable NFRs`), zero vague `"shall be fast"` wording, and `100%` RTM links. We *validated* requirements through scenario walkthroughs with Owner, Sales, and Kitchen Lead—confirming that 48h `Provisional` holds, `≥25%` advance deposits, and `UnitPriceSnapshot` freezing match real catering negotiations, and deriving BVA (`149/150`) and Decision Table tests (`DT-R1`–`DT-R8`).
4. **Justify / Limitation:** Skipping verification produces untestable specs; skipping validation produces polished software nobody uses. *Limitation:* Because CaterPro is documentation-first (`DEC-01`), dynamic runtime UAT (`VER-NFR03-01`) remains a planned exit gate for Activity `G` rather than already executed.

### Q2. Walk me through a 5-Dimension Feasibility Study for CaterPro's Customer Portal (+25 dev days). Why didn't you say "We know web development, so it's feasible"?
1. **Define:** A *Feasibility Study* assesses practicality across **Technical, Economic, Operational, Schedule, and Legal/Policy** dimensions before committing resources (`Day 14` §6).
2. **Explain How:** Even if a feature is technically codeable, failing any single critical dimension triggers one of six outcomes—such as *Revise Scope* or *Proceed with Conditions*.
3. **Apply to CaterPro (`DEC-02`):** While building a web portal is *technically* achievable in principle, it fails **Schedule** (`+25 dev days` pushes a 32-day baseline `+78%` to `57+` days), hurts **Economic Timing** (delays stopping `₹81,000/month` stale-price leakage), fails **Operational Readiness** (staff explicitly demanded the internal system first; exposing unverified master data hurts reputation), and raises **Legal/Policy** PII/security exposure. Hence the feasibility verdict is **Revise Scope**—deliver Internal Release 1 in 32 days and defer the Portal to Release 2.
4. **Justify / Limitation:** Solving internal leakage first delivers earliest financial protection with lowest adoption risk. *Trade-off:* Release 1 customers still receive PDF quotations via Sales Staff rather than logging into a web portal.

### Q3. What happens if the Catering Owner requests a major requirement change on Day 18 (mid-build)? Walk through your Change-Control Workflow.
1. **Define:** *Requirements Management* and *Change Control* provide a structured, traceable process for evaluating, approving, and propagating changes after a baseline is signed (`Day 14` §8–9).
2. **Explain How:** Follow Day 14's 7 steps: Raise CR $\rightarrow$ Clarify Benefit $\rightarrow$ Conduct 6-area Impact Analysis (rules, data, capacity, communication, reports, tests + CPM schedule) $\rightarrow$ Decision (Approve/Defer/Reject) $\rightarrow$ Version SRS $\rightarrow$ Update RTM/UML/Tests $\rightarrow$ Communicate & verify.
3. **Apply to CaterPro:** If on Day 18 the Owner asks to add an external UPI payment gateway webhook into `Payment tracking (E)`, impact analysis reveals `E (6d)` sits directly on **Critical Path 2 (`A→D→E→G→H`)** with `0` float! Expanding `E` by 4 days immediately delays `G (Testing)` and `H (Day 32 System Live)` to Day 36, adds external failure/retry risks, and alters `PaymentRecord` and tests.
4. **Justify / Limitation:** Presenting that exact CPM + risk impact lets the Owner decide intelligently to **Defer** gateway integration to Release 2 rather than silently breaking Day 32 Go-Live. *Limitation:* Requires stakeholder discipline not to bypass the PM via direct developer chats.

### Q4. In your Economic Feasibility / Business Case, you computed `₹9,72,000/year` lost due to outdated prices. Why didn't you compute an exact ROI percentage or Payback Period?
1. **Define:** *Economic Feasibility* weighs expected financial benefits against implementation and operating costs (`Day 14` §6).
2. **Explain How:** Computing exact Payback Period or ROI% requires *both* verified benefit estimates and reliable development/hosting cost budgets.
3. **Apply to CaterPro:** Using fixed Case Study 130 inputs (`600` events × `18%` outdated quotes = `108` quotes × `₹9,000`), we proved an estimated **`₹9,72,000/year`** (`₹81,000/month`) loss leakage. However, Case Study 130 intentionally omits software development salary/vendor budgets, and `AGENTS.md` §5.D strictly forbids inventing project costs or guaranteed ROI.
4. **Justify / Limitation:** Being honest about missing cost denominators preserves academic integrity while still proving compelling business justification for a lean 32-day internal build. *Limitation:* Before real procurement sign-off, the Catering Owner should attach vendor/team hourly quotes to complete a formal Payback calculation.

---

## 12. Chapter Summary & Quick Revision Notes

- **Verification vs. Validation:** Verification = *"Built/specified right?"* (conforms to rules); Validation = *"Right system?"* (fits stakeholder need).
- **5 Validation Techniques (`Day 14` §3):** Reviews/walkthroughs, Prototyping, Test-case derivation, Model/scenario walkthrough, Acceptance-criteria review.
- **5 Feasibility Dimensions (`Day 14` §6):** **T**echnical, **E**conomic, **O**perational, **S**chedule, **L**egal/Policy — leading to 6 possible outcomes (*Proceed, Proceed w/ conditions, Investigate further, Revise scope, Choose alternative, Do not proceed*).
- **Requirements Management (`Day 14` §8–10):** Tracks IDs, versions, approved **Baselines** (reference points, not permanent freezes), and bidirectional **Traceability**.
- **7-Step Change Control (`Day 14` §9):** Raise $\rightarrow$ Clarify $\rightarrow$ Impact Analysis (Rules, Data, Capacity, Comms, Reports, Tests, CPM Schedule) $\rightarrow$ Decide $\rightarrow$ Update SRS/Version $\rightarrow$ Update RTM/Tests $\rightarrow$ Communicate & verify.

---

## 13. Practice Questions with Full Solutions

### Question 1 (Verification vs. Validation + Test-Case Derivation — `Day 14` §2–3, §5)
Review this draft CaterPro requirement and apply Day 14's Validation Checklist (`§4`) and Worked Validation pattern (`§5`):
> *"FR-X: The system shall make booking cancellations easy and refund clients fairly."*

**Solution:**
1. **Verification Check:**
   - Fails **Unambiguity** (`"easy"`, `"fairly"` have no objective definitions).
   - Fails **Singularity** (mixes cancellation workflow with financial refund policy).
   - Fails **Verifiability** (QA cannot write a pass/fail test case!).
2. **Validation Check (Stakeholder Gaps):**
   - What happens to the locked `KitchenTeam` (`CapacityAllocation`) when a booking cancels?
   - Does `"fair refund"` depend on days remaining before `eventDate` (e.g., `≥ 30 days` vs. `< 7 days`), and who approves exceptional refunds (`OWNER` vs. `SALES`)?
   - Are cancelled bookings deleted or moved to `Cancelled` status with `AuditLog` preserved?
3. **Validated Replacement Requirements:**
   - `FR-06` *(Booking Cancellation & Capacity Release)*: *"When an authenticated `SALES` or `OWNER` cancels a `Provisional` or `Confirmed` `EventBooking`, the system shall transition state to `Cancelled`, retain immutable booking/payment history, immediately set `CapacityAllocation.allocationStatus = RELEASED`, and write an `AuditLog` entry."*
   - *(Refund Rule Open Issue / Policy):* Log an Open Issue assigned to `OWNER` to confirm cancellation refund tiers before coding financial refund disbursements.

---

### Question 2 (5-Dimension Feasibility Assessment — `Day 14` §6–7)
A university proposes adding **AI-Based Real-Time Facial Emotion Tracking** inside CEMS auditoriums during tech fests to measure whether students enjoy talks, delivered in **2 weeks** by 2 undergraduate interns on a **₹15,000** budget. Evaluate all 5 feasibility dimensions and pick one of Day 14's 6 outcomes.

**Solution:**
- **Technical:** **Low/Risky** — Live HD video feeds across auditoriums require GPU inference servers and lighting calibration; 2 interns in 2 weeks cannot reliably hit accuracy targets.
- **Economic:** **Unjustified** — ₹15,000 cannot buy multi-camera edge hardware or cloud GPU streaming; benefit is cosmetic compared to a ₹0 QR feedback survey.
- **Operational:** **Poor** — Auditorium staff must calibrate cameras; crowded entry angles cause false readings.
- **Schedule:** **Infeasible** — 2 weeks is completely insufficient for hardware procurement, model tuning, integration, and testing.
- **Legal / Policy:** **Severe Blocker** — Continuous biometric/facial surveillance of students without explicit legal consent violates institutional privacy policies!
- **Recommended Outcome (`Day 14` §7):** **Choose an Alternative** (or **Do Not Proceed** with facial emotion AI; replace with a 2-day QR-code post-event 5-star feedback form inside CEMS).

---

### Question 3 (Change Control Impact Analysis — `Day 14` §9)
A school library app already approved SRS v1.0 allowing students to borrow books for 14 days. A parent submits a Change Request: *"Allow students to auto-renew any borrowed book indefinitely online."* Walk through the 6-area Impact Analysis and recommend an outcome.

**Solution:**
- **6-Area Impact Analysis:**
  1. *Business Rules:* Unlimited renewals mean one student can hoard a scarce textbook all semester; needs `maxRenewals` cap and hold-queue check!
  2. *Data / Status:* Needs `renewalCount` and `lastRenewedAt` fields on `LoanRecord`.
  3. *Capacity / Availability:* Blocks waitlisted students from ever getting popular exam books unless prevented when another reservation exists.
  4. *Communication:* Due-date reminder notifications must reset upon renewal or notify rejection if waitlisted.
  5. *Reports:* Overdue aging reports must separate original loans from renewed loans.
  6. *Testing:* New boundary tests (`renewalCount = max vs max+1`), waitlist conflict tests, and regression tests on fine calculation.
- **Recommendation:** **Approve with Modified Scope (Proceed with Conditions)** — Allow up to `2` self-renewals *only if* zero waitlist holds exist on that title and overdue fines = `₹0`.

---

## 14. Source Traceability Log

| Concept / Fact in Chapter 14 | Exact Source Artefact | Section / Page | Classification Tag |
|---|---|---|---|
| Verification vs. Validation comparison & core idea | `Day_14_Requirements_Validation_Feasibility_and_Management_Student_Book.pdf` | §1–2, p. 2 | `[College-Sourced]` |
| 5 Requirements Validation Techniques & 11-item Checklist | `Day_14_Requirements_Validation_Feasibility_and_Management_Student_Book.pdf` | §3–4, pp. 2–3 | `[College-Sourced]` |
| Worked CEMS Validation Example | `Day_14_Requirements_Validation_Feasibility_and_Management_Student_Book.pdf` | §5, p. 3 | `[College-Sourced]` |
| 5 Feasibility Dimensions, Assessment Table & 6 Outcomes | `Day_14_Requirements_Validation_Feasibility_and_Management_Student_Book.pdf` | §6–7, pp. 3–4 | `[College-Sourced]` |
| Requirements Management, 7-Step Change Control, 6-Area CEMS Impact, Versioning/Baselines/RTM, 6 Roles | `Day_14_Requirements_Validation_Feasibility_and_Management_Student_Book.pdf` | §8–11, pp. 4–5 | `[College-Sourced]` |
| Net Benefit, Payback Period & ROI % formulas (general illustration) | Standard SE Economics / Project Management Literature | — | `[Supplementary SE Standard]` |
| CaterPro ₹9,72,000/yr calculation (`600 × 18% × ₹9,000`), `DEC-02` Portal 5-dimension comparison, zero fabricated costs | `SWE PS 1.png`, `04_Business_Case_and_Scope_Decision.md`, `DECISION_LOG.md`, `01_SRS_CaterPro.md` | Verified baseline | `[CaterPro Project-Specific]` |
