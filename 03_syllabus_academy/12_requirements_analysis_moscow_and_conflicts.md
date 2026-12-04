# Chapter 12: Requirements Analysis, MoSCoW Prioritisation, and Conflict Resolution

**Chapter:** 12 of 32  
**Syllabus Module & Topic:** Module II — Requirements Engineering (Topic 2.5: *Requirement Analysis*; Lecture Extension E1: *MoSCoW Prioritisation, Value-vs-Effort Matrix & Stakeholder Conflict Resolution*)  
**Primary College Source PDF:** `Day_12_Requirements_Analysis_Prioritisation_and_Conflict_Resolution_Student_Book.pdf` (pp. 1–7)  
**Supporting College Sources:** `Day_9_Requirements_Engineering_Process_Student_Book.pdf` (§7, p. 5); `Day_11_Requirements_Elicitation_Techniques_and_Stakeholder_Analysis_Student_Book.pdf` (§12, pp. 5–6)  
**Related CaterPro Deliverables:** [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) (§3.2–3.3, §4, §5) | [04_Business_Case_and_Scope_Decision.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/04_Business_Case_and_Scope_Decision.md) (§5) | [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md) (`DEC-02`, `DEC-07`) | [ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md) (`ASM-02`–`ASM-04`) | [06_Risk_Register_and_Closure_Note.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/06_Risk_Register_and_Closure_Note.md) (`ISS-03`)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Distinguish **requirements elicitation** (discovering candidate needs) from **requirements analysis** (examining, clarifying, resolving, and prioritising them).
2. Apply the **8 quality checks** for requirements—correctness, completeness, unambiguity, consistency, feasibility, verifiability, traceability, and priority—to transform vague stakeholder notes into testable specifications.
3. Detect and resolve **ambiguity, missing edge details, inconsistency, duplication, and hidden dependencies** using structured follow-up prompts and simple behavioural flow models.
4. Apply **MoSCoW prioritisation** (*Must Have*, *Should Have*, *Could Have*, *Won't Have This Time*) and the **Value-versus-Effort matrix** balanced against risk, dependencies, and legal/business obligations.
5. Execute a neutral **7-step stakeholder conflict resolution process** and cleanly separate **Assumptions**, **Constraints**, and **Open Issues** without guessing hidden business policies.
6. Defend CaterPro's MoSCoW allocation and the formal deferral of the **+25-day Online Customer Portal (`DEC-02`)** in an external faculty viva.

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **The 6-Stage Requirements Engineering Process** ([Chapter 09](09_requirements_engineering_process.md)): Requirements analysis sits at Stage 3 (*Analysis and Negotiation*), immediately after Elicitation and before Specification (SRS).
- **Functional vs. Non-Functional Requirements** ([Chapter 10](10_functional_and_non_functional_requirements.md)): Why FRs specify behaviour and NFRs require measurable targets rather than vague adjectives.
- **Stakeholder Elicitation Techniques** ([Chapter 11](11_requirements_elicitation_and_stakeholder_analysis.md)): How interviews, observation, workshops, and existing document inspection produce raw, messy candidate notes.

---

## 3. Level 1: Absolute Beginner Explanation & Real-World Analogy

Imagine you are building a **custom house** for a large family of four adults and two grandparents. During your first week, you interview everyone separately and write down their exact words in a notebook:
- **Father says:** *"Make sure the kitchen is huge and modern."*
- **Mother says:** *"Keep building costs low, and make sure we move in within 6 months."*
- **Grandfather says:** *"I want my bedroom on the ground floor with zero stairs."*
- **Teenager says:** *"I want a rooftop swimming pool and home cinema."*

If you hand that raw notebook straight to bricklayers and plumbers, **the project will collapse into chaos**:
- What does *"huge and modern"* mean—120 sq ft or 400 sq ft? Modular cabinets or granite slabs?
- Can you build a rooftop swimming pool AND move in within 6 months on a low budget? **No**—the wishes conflict with time and cost constraints!
- Nobody explained what happens if Grandfather's bathroom shares plumbing with the ground-floor kitchen.

Before laying a single brick, a good architect sits everyone at one table to **examine every wish**, ask sharp clarifying questions, **spot contradictions**, sort wishes into *"must build right now"* vs. *"build in Phase 2 if money allows"*, and record agreed rules on paper.

In software engineering, **interviewing the family** is **Requirements Elicitation**. Sitting down to **untangle contradictions, replace vague wishes with exact numbers, check dependencies, resolve disagreements, and decide what enters Release 1** is **Requirements Analysis**.

> **Core Idea (`Day 12` p. 2):** *Elicitation discovers candidate needs; analysis examines them carefully so the team can decide what they mean, whether they fit together, how important they are, and whether they can realistically be delivered.*

---

## 4. Level 2: Technical Definitions & Core Problem Solved

### 4.1 Formal Definitions (`Day 12` §2, §14, pp. 2, 6)

- **Requirements Analysis:** The systematic examination, refinement, modelling, prioritisation, and negotiation of raw requirements gathered from stakeholders and other sources so that the team understands the problem, removes contradictions, fills missing details, assesses feasibility, and prepares clear inputs for the SRS.
- **Ambiguity:** Wording that allows more than one reasonable interpretation by different readers (e.g., *"recent events"* or *"fast system"*).
- **Inconsistency:** A conflict between two requirements, business rules, or constraints such that both cannot be satisfied simultaneously under the same conditions.
- **Dependency:** A relationship in which one requirement, capability, or approval relies on another requirement, service, data source, or decision before it can function or be built.
- **MoSCoW:** A structured release prioritisation method grouping requirements into four categories: **M**ust have, **S**hould have, **C**ould have, and **W**on't have this time.
- **Trade-off:** A conscious engineering or business decision that balances competing goals, values, costs, risks, schedules, or constraints.
- **Assumption:** A belief treated as true for planning or design purposes until formally confirmed with an authorised source.
- **Constraint:** A non-negotiable boundary or restriction (legal, budgetary, technological, policy, or schedule) that the solution must respect.
- **Open Issue:** An unresolved question or policy gap requiring a stakeholder decision or further evidence, tracked with an owner and due date.

### 4.2 Elicitation vs. Analysis Side-by-Side (`Day 12` §2, p. 2)

| Dimension | Requirements Elicitation | Requirements Analysis |
|---|---|---|
| **Primary Purpose** | Discovers what stakeholders say, do, need, and expect. | Checks whether candidate requirements are clear, complete, consistent, feasible, and valuable. |
| **Typical Mindset** | Open listening, observation, collecting diverse perspectives. | Critical questioning, logic checking, resolving conflicts, prioritising scope. |
| **CEMS Example (`Day 12` p. 2)** | A coordinator says: *"Registrations should close when the event is full."* | Analyst asks: *What counts as full? How are two simultaneous registrations for the last seat handled? What error message does the student see?* |
| **Output Artefacts** | Raw interview notes, observation logs, collected forms, candidate requirement lists. | Refined requirement statements, MoSCoW priorities, workflow models, resolved conflict decisions, assumptions/constraints/open-issue logs. |

### 4.3 The Core Problem Solved
Raw stakeholder interviews are **always** incomplete, ambiguous, repetitive, and internally contradictory—not because stakeholders are careless, but because different staff roles see different slices of daily work. Without rigorous requirements analysis:
1. Developers silently **guess** missing business rules (inventing hidden policies without owner approval).
2. Testers cannot write pass/fail checks because words like *"fast"*, *"easy"*, or *"recent"* have no objective boundaries.
3. Teams attempt to build **100% of every stakeholder's wish list simultaneously**, blowing past fixed schedules and budgets.

---

## 5. Level 3: Deep Conceptual Mechanics, Reasoning & Principles

### 5.1 The 8 Quality Checks for Every Requirement (`Day 12` §3, p. 2)

Before any candidate requirement enters an SRS, an analyst subjects it to **eight diagnostic questions**:

| # | Quality Check | Diagnostic Question to Ask | Example Failure (`Day 12` p. 2) |
|---:|---|---|---|
| **1** | **Correct / Necessary** | Does this represent a real stakeholder need, business goal, or genuine constraint? | A developer or vocal user asks for a fancy dashboard widget with no clear business purpose. |
| **2** | **Complete** | Is enough information present (triggers, inputs, rules, edge outcomes) to understand expected behaviour? | *"Allow cancellation"* omits deadline, refund/advance rule, and capacity reopening. |
| **3** | **Unambiguous** | Would a developer, tester, and business owner all interpret the sentence identically? | *"Show recent events"* does not define whether *"recent"* means last 7 days, next 30 days, or time zone. |
| **4** | **Consistent** | Does it conflict with any other requirement, rule, or constraint? | One rule allows unlimited registrations; another enforces strict venue safety capacity. |
| **5** | **Feasible** | Can it realistically be built within available technology, budget, schedule, and policy? | Promising infinite concurrency or a 25-day public portal inside a fixed 32-day schedule. |
| **6** | **Verifiable** | Can QA inspect, measure, or execute a clear pass/fail test to prove satisfaction? | *"The system must be excellent / modern / user-friendly."* |
| **7** | **Traceable** | Can the requirement be linked backward to a stakeholder source and forward to design/tests? | An orphan requirement appears with no known requester or rationale. |
| **8** | **Prioritised** | Is its relative release importance explicitly ranked? | A minor colour preference is scheduled with the same urgency as access control or locking. |

### 5.2 Detecting Ambiguity, Missing Details, Inconsistency, Duplication & Dependencies (`Day 12` §4–5, pp. 2–3)

Analysis is **not merely polishing grammar** (`Day 12` p. 2). It is logical fault-finding across five structural defects:

1. **Ambiguity & Missing Edge Details:**
   Stakeholders naturally speak in happy-path shorthand. Whenever you read a raw requirement, apply **Day 12's 6 Follow-Up Prompts** (`p. 3`):
   - *What exactly does this term mean in this context?* (e.g., What does "large event" mean in guest count?)
   - *What should happen before, during, and after this action?* (Preconditions, state change, post-action side effects)
   - *What if the normal condition is not met?* (Exception and failure paths—zero capacity, duplicate submission, invalid dates)
   - *Who is allowed to perform this action?* (Role-Based Access Control / authorisation)
   - *What evidence would prove that the requirement is satisfied?* (Testability / measurable NFR criteria)
   - *Which rule or stakeholder source supports this requirement?* (Traceability / authority)

2. **Inconsistency (Contradiction):**
   Occurs when two statements cannot both hold simultaneously. Example: Rule A states *"all students may register for any event"*, while Rule B states *"departmental workshops allow only students from that department."* Resolution requires clarifying scope conditions (public events vs. restricted workshops) or overturning an outdated policy.

3. **Duplication:**
   Two stakeholders often phrase the exact same need differently (`"Sales must look up live rates"` vs. `"Prevent manual price entry in quotes"`). Keeping duplicate requirement IDs creates **drift risk**: if one ID is updated later and the second isn't, developers implement contradictory code. **Rule (`Day 12` p. 3):** Consolidate into **one authoritative requirement ID** and preserve links to both stakeholder sources.

4. **Dependencies:**
   Requirements rarely live in isolation. A requirement may depend on:
   - **Data sources** (Quotation generation depends on verified Price & Menu Master Data),
   - **Other functional capabilities** (Sending booking confirmation depends on payment verification and team locking),
   - **Technical services** (Email confirmation depends on an SMTP/notification gateway—what happens if email delivery fails after DB commit?),
   - **Human approvals** (Discount overrides depend on Owner authorization).

### 5.3 Behavioural Flow Modelling During Analysis (`Day 12` §6, pp. 3–4)

Long text paragraphs hide missing branches. Sketching a simple step-by-step **expected behaviour table** during analysis forces unresolved questions to the surface *before* design begins.

**Day 12 CEMS Registration Flow (`pp. 3–4`):**
1. **Browse:** Student views published events and eligibility, date, venue, and capacity status.
2. **Select:** Student picks an event and requests registration.
3. **Validate:** System checks authentication, eligibility, duplicate registration, and remaining capacity.
4. **Decide:** If valid and capacity remains, save registration; otherwise reject with clear reason.
5. **Confirm:** Show result; if notifications are in scope, send confirmation *after* the outcome is committed.

Notice how walking through these 5 steps immediately exposes hidden questions (`Day 12` p. 4): *Can guests register without signing in? What happens if the last seat is taken between Step 1 (Browse) and Step 3 (Validate)? Does an email server outage roll back the registration?* **Rule:** Record these as **Open Issues** instead of silently guessing.

### 5.4 MoSCoW Prioritisation & Value-vs-Effort Analysis (`Day 12` §7–8, p. 4)

Because time, budget, and staff capacity are finite, every project must draw a crisp boundary around **Release 1** vs. later releases.

#### A. MoSCoW Categories (`Day 12` §7, p. 4)
| Letter | Category | Exact Engineering Meaning | Release Implication |
|---|---|---|---|
| **M** | **Must have** | Non-negotiable, essential for Release 1 to be viable, safe, legal, or solve the core business crisis. | **Mandatory:** If even one *Must* fails, Release 1 cannot launch. |
| **S** | **Should have** | High business/operational value, important, yet Release 1 can function temporarily with a manual workaround if absolutely forced. | **Expected:** Planned inside Release 1 baseline unless severe crisis forces scope trade-off. |
| **C** | **Could have** | Desirable enhancement or convenience feature if schedule/effort buffer remains after Musts and Shoulds. | **Optional:** First candidate dropped if timeline tightens. |
| **W** | **Won't have this time** | Explicitly **excluded from the current release** by formal scope decision. | **Deferred:** Kept visible in backlog for Release 2+; prevents silent scope creep. |

> **Critical Insight (`Day 12` p. 4):** *"Won't have this time" does NOT mean "never built." It means the team made a deliberate, justified release-boundary decision.*

#### B. Value-versus-Effort Matrix & Risk/Dependency Modifiers (`Day 12` §8, p. 4)
When sorting candidates—especially deciding between *Should*, *Could*, and *Won't*—teams compare **Business Value** against **Implementation Effort, Risk, and Dependencies**:

| | **Lower Effort** | **Higher Effort** |
|---|---|---|
| **Higher Value** | **Strong Early Candidate** *(Quick wins; Must/Should core)* | **Plan Carefully; May Be Strategic** *(Evaluate schedule & risk; e.g., defer to Release 2 if baseline threatens core delivery)* |
| **Lower Value** | **Consider If Capacity Remains** *(Typical Could-have)* | **Usually Defer or Reconsider** *(Strong Won't-have candidate)* |

**Why Effort Alone Cannot Decide Priority (`Day 12` §8, p. 4 & Knowledge Check Q7, p. 6):**
- A legally, security-, or data-integrity-mandated requirement (like **RBAC / Audit Logging**) may have high hidden effort or low daily visibility, yet still be **Must Have**.
- A seemingly "low-effort" feature may carry extreme risk if it depends on an unstable external third-party API.
- An enabler requirement (like **Price & Menu Master Data**) unlocks downstream modules (`Quotation`) and therefore must be scheduled early even though users don't buy food directly from a master-data screen.

### 5.5 Resolving Stakeholder Conflicts — The 7-Step Process (`Day 12` §9, pp. 4–5)

Conflicts are **normal and healthy** in Requirements Engineering because different groups optimise different metrics (Sales wants speed; Kitchen wants strict safety margins; Owner wants growth AND zero cost leaks). **Never let an analyst silently resolve a business policy dispute by guessing!**

Follow **Day 12's 7-Step Practical Resolution Process** (`p. 5`):
1. **State conflicting requirements neutrally** and identify their exact stakeholder sources (no blaming).
2. **Ask each stakeholder what underlying goal or risk** their request protects (move from *positions* to *interests*).
3. **Identify non-negotiable constraints** (safety, law, fixed budget, fixed CPM schedule, technical limits).
4. **Generate realistic options** and evaluate each option's benefits, costs, schedule impacts, and risks.
5. **Agree on the authorised decision-maker** (or escalation route) when consensus is not automatic.
6. **Record the decision, rationale, affected requirement IDs, and any deferred items** in a Decision Log (`DEC-*`).
7. **Update the requirements** and validate the revised wording with all affected stakeholders.

### 5.6 Separating Assumptions, Constraints, and Open Issues (`Day 12` §10, p. 5)

| Item | Definition (`Day 12` p. 5) | CEMS Example (`Day 12` p. 5) | Required Engineering Action |
|---|---|---|---|
| **Assumption** | A belief treated as true until confirmed. | *"Every student has a college email account."* | Record in an Assumptions Register; confirm with IT/Owner or prepare an alternative. |
| **Constraint** | A firm boundary limiting the solution space. | *"Must use the college-approved identity provider."* | Record the source/authority and factor its impact into design and schedule. |
| **Open Issue** | An unresolved question not yet decided. | *"Can a student cancel after the deadline?"* | Assign a named **owner** and **due date**; track until converted into a requirement or closed. |

> **Golden Rule (`Day 12` p. 5):** *Do not hide uncertainty. A visible open issue is infinitely safer than an undocumented assumption that explodes during testing.*

---

## 6. Level 3 (Cont.): Quantitative Frameworks & Step-by-Step Worked Examples

*(Methodology Classification Note: Core requirements analysis, quality checks, MoSCoW categorisation, and conflict negotiation taught in `Day 12` are **qualitative and analytical classification methods**. However, engineers routinely attach **quantitative Value–Effort scoring** `[Supplementary SE Standard]` and **quantitative schedule/financial impact math** `[CaterPro Case Study]` to make trade-off decisions objective rather than political.)*

### 6.1 Quantitative Value-vs-Effort & Schedule-Impact Formulas `[Supplementary SE Standard]`

When comparing competing scope candidates (such as **Internal Core** vs. **Customer Portal**):
1. **Relative Priority Index (Weighted Value-Effort Ratio):**
   $$\text{Priority Score} = \frac{\text{Business Value }(1\text{–}10)}{\text{Effort Days or Story Points}}$$
   *(Used strictly as a decision-support signal alongside risk and dependencies—never blindly without checking Must-have compliance/safety rules!)*
2. **Schedule Expansion Percentage ($\Delta S\%$):**
   $$\Delta S\% = \frac{\text{Added Duration}}{\text{Baseline Duration}} \times 100\%$$
3. **Monthly Cost of Delay (CoD):**
   $$\text{Monthly Cost of Delay} = \frac{\text{Annual Quantified Loss Preventable by Core}}{12}$$

### 6.2 Step-by-Step Worked Example — Quantifying the CaterPro Customer Portal Conflict (`DEC-02`)

Suppose the Catering Owner asks during Day 2 Requirements Analysis: *"Why not include the Online Customer Portal in Release 1 so clients can browse menus and request bookings online?"* Meanwhile, Sales and Kitchen staff want the internal quotation/capacity tool first. Let us compute the exact quantitative impact using **fixed Case Study 130 figures** (`SWE PS 1.png`):

1. **Step 1 — Baseline Release 1 Schedule (Internal Core):**
   From the 8 fixed project tasks (`A=5, B=8, C=10, D=12, E=6, F=5, G=6, H=3`), the critical path duration is:
   $$T_{\text{Rel1}} = 32\text{ working days}$$
2. **Step 2 — Portal Additional Development Impact:**
   Case Study 130 states the Customer Portal requires **+25 additional development days**. Even conservatively ignoring proportional increases to Testing (`G`) and security verification, raw timeline expansion is:
   $$\Delta S\% = \frac{25\text{ days}}{32\text{ days}} \times 100\% = \mathbf{+78.125\%} \quad (\approx \mathbf{+78\%})$$
   $$\text{Projected Minimum Duration} = 32 + 25 = \mathbf{57+\text{ working days}}$$
   *(In a 5-day workweek per `ASM-01`, 32 working days $\approx 6.4$ weeks; 57+ working days pushes delivery past **11.4+ working weeks**, nearly 3 calendar months.)*
3. **Step 3 — Quantified Cost of Delay (Monthly Leakage):**
   From CaterPro's quotation error data (`600 events/yr × 18% outdated quotes = 108 affected quotes × ₹9,000 avg loss`):
   $$L_{\text{annual}} = 108 \times ₹9,000 = ₹9,72,000/\text{year}$$
   $$\text{Monthly Cost of Delay} = \frac{₹9,72,000}{12} = \mathbf{₹81,000/\text{month}}$$
   Delaying Release 1 by an extra 25+ working days (~1.25 working months) exposes the company to roughly **~₹1,00,000+ in avoidable outdated-price losses** plus continued exposure to Large Kitchen Team double-bookings during peak wedding seasons—while delivering **zero** extra protection against internal Word/diary failures!

---

## 7. Level 4: Practical Examples (General, CEMS & CaterPro)

### 7.1 General Non-CaterPro Example — Hospital Outpatient Appointment App
Suppose a clinic interviews a Receptionist, a Doctor, and Patients:
- **Raw Notes:**
  1. *"Patients should book appointments quickly."* → **Ambiguous & Unverifiable.** (Analyzed: *"95% of appointment search and booking submissions shall respond in ≤ 2.0 seconds under 50 concurrent patient requests."*)
  2. *"Patients can cancel anytime."* vs. *"Doctors need a 24-hour guaranteed schedule."* → **Stakeholder Conflict!**
  3. *"Show doctor profiles."* and *"Allow patients to see doctor specialties."* → **Duplication** (merge into one requirement ID).
  4. *"Send SMS reminders."* → **Dependency** on verified mobile number + external SMS gateway (Open Issue: what if SMS fails?).
- **Conflict Resolution:** Instead of letting patients cancel 5 minutes before a slot (hurting doctors) or banning all cancellations (hurting patients), the Clinic Director decides: *Patients may self-cancel free of charge up to 12 hours before the appointment; cancellations <12 hours require phone verification with Reception and free the slot immediately.*
- **MoSCoW:** Booking/Slot Locking = *Must Have*; 12-hr Cancellation = *Must Have*; Doctor Ratings/Reviews = *Could Have*; Telehealth Video Consultation (+30 days) = *Won't Have This Time (Release 2)*.

### 7.2 CEMS College Note Example (`Day 12` §4–5, §9, §11, pp. 3–5)
Let us trace how `Day 12` transforms raw CEMS feedback (`p. 5`):
1. **Raw Statement 1:** *"No event can have too many people."*
   - **Analysis Issues:** Ambiguous (*"too many"* depends on venue/event), incomplete (ignores simultaneous registrations for the last seat), missing failure message.
   - **Conflict (`Day 12` §9, p. 4):** Students want registration open until the event starts; Coordinators require a strict venue fire-safety capacity limit.
   - **Resolution (`Day 12` p. 4):** Registration stays open *until published capacity is reached*; once `registeredCount == capacity`, an atomic capacity check rejects new requests and displays a clear `"Event Full"` message.
2. **Raw Statement 2:** *"Send messages when something changes."*
   - **Analysis Questions (`Day 12` p. 5):** Which changes trigger notifications (time/venue change vs. minor typo)? Who receives them (registered students, coordinators)? Which channel (email vs. SMS)? What happens if delivery fails?
3. **MoSCoW on CEMS (`Day 12` §7, p. 4):**
   - *Must Have:* Prevent over-capacity registration; enforce authorised event publishing.
   - *Should Have:* Send email confirmation (if on-screen confirmation already exists).
   - *Could Have:* Suggest events based on student interests.
   - *Won't Have This Time:* Integrate with an external ticket marketplace.

### 7.3 Direct CaterPro Case Study 130 Application

#### A. Transforming Raw Catering Notes into Verified SRS Requirements
| Raw Stakeholder Statement (`SWE PS 1.png`) | Defect Found (Day 12 Checks) | Analysis Questions Asked | Final Refined Requirement / Assumption |
|---|---|---|---|
| *"Sales often use old Word prices; stop quotation losses."* | **Incomplete & Unverifiable** (how are prices updated, what happens to already-sent quotes?) | Who can edit prices? Should already-issued quotes change if prices rise tomorrow? | `FR-01` (Owner Master Data with effective dates) + `FR-02` (auto-fetch active rates) + `FR-03` (freeze `unitPriceSnapshot` on `ISSUED` for 7 days) + `NFR-01` (`0%` stale rate, `≤ 5s` propagation). |
| *"Prevent double-booking of our only large kitchen team."* | **Ambiguous & Missing Rules** (what guest count needs the Large Team? What about 2 sales staff clicking simultaneously?) | What exact guest range triggers the Large Team vs. Standard Teams? What lead time applies? | Documented explicit thresholds in `ASSUMPTIONS_REGISTER.md` (`ASM-02`: `150–1,000` Large [1 team], `20–149` Standard [2 teams]; `ASM-03`: `3–365d` lead) + `FR-04`, `FR-05`, `NFR-05` (`0` concurrent double-bookings). |
| *"System should be fast and easy for staff."* | **Ambiguous & Unverifiable** (fails `SWE PS 2.png` rule against `"shall be fast"`) | Fast on which task? How many concurrent users? How do we measure "easy"? | `NFR-04` (`p95 ≤ 2.0s` at `20` concurrent sessions) + `NFR-03` (`≥ 90%` staff complete Quote-to-Confirm in `≤ 3 min` with `≤ 1` recoverable error). |
| *"Track advance payments before confirming."* | **Incomplete** (what minimum advance percentage confirms a booking?) | Can a ₹100 token lock the sole Large Kitchen Team for a ₹5,00,000 wedding? | `ASM-04` + `BR-05` + `FR-07`: Cumulative verified advance **`≥ 25%` of quoted `totalAmount`** required to move `Provisional → Confirmed`. |

#### B. Step-by-Step Resolution of CaterPro's Central Conflict (`ISS-03` → `DEC-02`)
Applying **Day 12's 7-Step Conflict Resolution Process** (`p. 5`) to the Customer Portal dilemma (`SWE PS 1.png`):
1. **Neutral Statement:** Owner requested an online Customer Portal (`FR-EXT-01`, `+25` dev days) so clients can self-serve online; Sales & Kitchen staff requested an internal-only Release 1 first.
2. **Underlying Goals:** Owner wants modern digital client experience and reduced admin phone calls; Staff want zero stale-price quotes (`₹9,72,000/yr` pain) and zero Large Kitchen Team clashes before trusting external exposure.
3. **Constraints:** Fixed `32-working-day` baseline (`SWE PS 1.png`), `2` developers (`ASM-09`), strict reliability (`NFR-05`), and `+25` dev days cost for the portal.
4. **Options Evaluated:** (Option 1) Include Portal in Rel 1 (`57+` days, high `R-02` & PII risk); (Option 2) Defer Portal to Rel 2 (`32` days, immediate cure of internal leaks); (Option 3) Read-only static menu page only.
5. **Decision-Maker:** **Catering Company Owner (Business Sponsor)**, advised by PM and Staff SMEs.
6. **Recorded Decision (`DEC-02`):** **Option 2 — Defer Customer Portal to Release 2** (`MoSCoW: Won't Have This Time` for Release 1). Mitigate client communication in Rel 1 via instant branded PDF quotation export (`FR-03`).
7. **Updated Artefacts:** Reflected in `01_SRS_CaterPro.md` (§1.2, §4), `04_Business_Case_and_Scope_Decision.md` (§5), `07_architecture_layered_caterpro` (future Release 2 API Gateway endpoint), and `06_Risk_Register_and_Closure_Note.md` (`ISS-03` closed).

#### C. Complete CaterPro MoSCoW Allocation (`01_SRS_CaterPro.md` §4)
| MoSCoW Band | Count | CaterPro Requirements Included | Justification |
|---|---:|---|---|
| **Must Have** | **13** | `FR-01`–`FR-07`, `FR-09`, `NFR-01`, `NFR-02`, `NFR-03`, `NFR-05`, `NFR-06` | Directly eliminates `₹9,72,000/yr` outdated pricing and Large Kitchen Team double-bookings, enforces `≥25%` deposits, and secures RBAC/audit logs. |
| **Should Have** | **3** | `FR-08` (Event Checklists), `FR-10` (Calendar & Payment Views), `NFR-04` (`≤ 2s` p95) | High operational value explicitly requested in problem statement; `F` (`Checklist`) sits parallel with 1-day float inside the 32-day plan. |
| **Could Have** | **1** | `FR-11` (Expiring Quote / Hold Timeout Alerts & Owner Overrides) | Helpful operational reminders delivered if sprint buffer remains after Must/Should sign-off. |
| **Won't Have (This Time)** | **1** | `FR-EXT-01` (**Online Customer Portal, +25 dev days**) | Deferred cleanly to Release 2 per `DEC-02`. |

---

## 8. Level 4 (Cont.): Comparisons, Advantages & Limitations

### 8.1 Comparison of Prioritisation Methods
| Technique | How It Works | Best Used When | Key Limitation |
|---|---|---|---|
| **MoSCoW** (`Day 12` §7) | Groups items into 4 categorical release buckets (*M, S, C, W*). | Fixed-deadline projects needing a crisp MVP vs. Release 2 cut line (like CaterPro 32d vs. Portal). | Stakeholders tend to label *everything* "Must Have" unless disciplined rules are enforced. |
| **Value vs. Effort Matrix** (`Day 12` §8) | Plots business value against implementation cost/effort in a 2×2 grid. | Comparing candidate enhancements and selecting quick wins (*Should* vs. *Could*). | Overlooks hidden legal, security, or architectural dependency mandates unless weighted separately. |
| **100-Dollar / Cumulative Voting** `[Supp. SE]` | Stakeholders allocate 100 virtual points across candidate items. | Multiple peer stakeholders need forced trade-off discipline. | Vocal or dominant stakeholders can skew point allocation; ignores technical prerequisites. |

### 8.2 Advantages & Limitations of Structured Requirements Analysis
- **Advantages:** Exposes fatal flaws (like missing guest limits or concurrency clashes) when fixing them costs minutes on paper instead of weeks in code; prevents silent guessing by developers; establishes an objective Release 1 scope shield against scope creep (`Risk R-05`).
- **Limitations:** Takes dedicated stakeholder time early in Activity `A` (5 days in CaterPro); cannot predict every future requirement shift in fast-changing markets (which is why controlled Change Management in Chapter 14 remains essential).

---

## 9. Common Misconceptions & Examination Mistakes

1. **Misconception: "Requirements analysis just means rewriting stakeholder notes in neat English."**
   - *Reality (`Day 12` p. 2):* Polishing grammar leaves missing rules intact. Analysis checks logic, preconditions, error branches, concurrency, feasibility, and dependencies.
2. **Misconception: "If a feature is marked *Won't Have This Time*, we threw it away permanently."**
   - *Reality (`Day 12` p. 4):* *W* explicitly means *deferred out of the current release* (`DEC-02` puts CaterPro's Customer Portal in Release 2).
3. **Misconception: "Low-effort features always deserve highest priority."**
   - *Reality (`Day 12` p. 6 Q7):* Value, legal/security rules, external dependencies, and architectural prerequisites override raw effort alone.
4. **Misconception: "If the Owner and Staff disagree, the Business Analyst picks whichever sounds nicer."**
   - *Reality (`Day 12` p. 5):* Analysts must **never** silently guess business policy. Facilitate neutral trade-off evaluation and obtain a formal decision from the authorised owner (`DEC-02`).
5. **Exam Trap — Hiding Unverified Numbers Inside Requirements Without Disclosing Assumptions:**
   - Writing `"150 guests requires Large Team"` as if it came straight from `SWE PS 1.png` violates `AGENTS.md` §9. Always separate case-study facts from explicitly documented assumptions (`ASSUMPTIONS_REGISTER.md` `ASM-02`).

---

## 10. Level 5: Engineering-Level Insights & Judgement

1. **Why "Master Data First" Is a Dependency Discovery, Not a Mere Preference:**
   During analysis of CaterPro, a beginner might prioritize the visible Quotation UI screen first because sales staff ask for it loudly. Dependency analysis reveals that `FR-02` (*auto-fetch active rates*) is mathematically useless—and even dangerous—without `FR-01` (*verified Price & Menu Master Data*). That is why Case Study 130 places `B (8d)` strictly before `C (10d)` on **Critical Path 1 (`A→B→C→G→H`)**.
2. **Why `Provisional` vs. `Confirmed` Separates Tentative Sales From Hard Locks:**
   Analysing the interaction between quoting (`FR-02`) and booking (`FR-05`) prevents a devastating design bug: if creating a quote immediately locked the sole Large Kitchen Team, three exploratory phone calls for the same wedding Saturday would block real paying clients! Analysis reveals three distinct capacity commitments: **Advisory Read (`Quoted`) → Temporary 48h Hold (`Provisional`) → Hard Transactional Lock (`Confirmed` after `≥25%` advance)**.
3. **Resisting "All-Must-Have Inflation":**
   In real industry projects, if >60–70% of effort sits in *Must Have*, the project has zero schedule safety margin. In CaterPro, moving `FR-08` (*Checklists*) and `FR-10` (*Views*) to **Should Have**, `FR-11` (*Alerts*) to **Could Have**, and `FR-EXT-01` (*Portal*) to **Won't Have** preserves genuine engineering prioritisation while honoring Case Study 130's 32-day delivery.

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Structured strictly using the Day 30 4-Part Viva Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / State Trade-off or Limitation**)*

### Q1. How does Requirements Analysis differ from Elicitation, and why couldn't you jump straight from interviews to writing code?
1. **Define:** *Elicitation* discovers raw stakeholder wants and workflows, whereas *Requirements Analysis* systematically examines those candidate inputs for clarity, completeness, consistency, feasibility, verifiability, dependencies, and priority (`Day 12` §2–3).
2. **Explain How:** The analyst interrogates raw notes using follow-up prompts (boundaries, preconditions, concurrency, failures, authorised roles), builds simple flow checks, separates assumptions from constraints, and resolves conflicts before coding starts.
3. **Apply to CaterPro:** In interviews, the Owner said *"stop stale quotes and consider a portal"*, and Kitchen Lead said *"stop double-booking our Large Team."* Analysis uncovered missing exact rules (`ASM-02` `20–149` / `150–1,000` guests, `ASM-03` `3–365d` lead, `ASM-04` `≥25%` advance), exposed the concurrency requirement (`NFR-05`), and turned vague `"fast"` expectations into `NFR-04` (`p95 ≤ 2.0s` at `20` sessions).
4. **Justify / Limitation:** Jumping straight to coding would force developers to guess guest thresholds and capacity locking silently, recreating the exact Software Crisis. *Limitation:* Thorough analysis consumes upfront time (`5 days` in Activity `A`), so analysts must timebox discussions and track unresolved questions as explicit Open Issues rather than delaying indefinitely.

### Q2. Explain MoSCoW prioritisation and defend why you put `FR-08` (Event Checklists) in *Should Have* and the Customer Portal in *Won't Have This Time*.
1. **Define:** *MoSCoW* (`Day 12` §7) categorises requirements by release criticality into *Must Have* (essential for viable/safe launch), *Should Have* (important, short-term workaround possible), *Could Have* (desirable if buffer exists), and *Won't Have This Time* (explicitly deferred out of current release).
2. **Explain How:** Each requirement is evaluated against business crisis impact, dependency chains, schedule capacity, and operational risk rather than stakeholder loudness alone.
3. **Apply to CaterPro:** `FR-01`–`FR-07` & `FR-09` are **Must Have** because failing any of them leaves the `₹9,72,000/yr` stale-price leak or Large Team double-bookings uncured. `FR-08` (Checklists) is **Should Have** because it is planned inside the 32-day schedule (`Activity F = 5d`, `1d float`), yet in an emergency manual paper checklists could temporarily bridge a single day without corrupting pricing or team locks. `FR-EXT-01` (Customer Portal) is **Won't Have This Time (`DEC-02`)** because `+25` dev days expands the 32-day schedule by `+78%` (`57+` days) and exposes unstable master data externally.
4. **Justify / Limitation:** This guarantees CaterPro solves the internal `₹81,000/month` bleeding within 32 working days while keeping Release 2 ready via our API Gateway seam. *Trade-off:* Customers still receive PDF quotations emailed by Sales in Release 1 rather than browsing an online self-service portal immediately.

### Q3. Walk me through how an analyst resolves a stakeholder conflict without taking sides arbitrarily—illustrate using CaterPro.
1. **Define:** A *stakeholder conflict* occurs when two legitimate groups hold incompatible requirements driven by differing operational priorities (`Day 12` §9).
2. **Explain How:** Day 12 prescribes a 7-step neutral process: state conflict neutrally → surface underlying goals/risks → identify hard constraints → evaluate options against cost/schedule/risk → confirm the authorised decision owner → record decision & rationale → update and re-validate requirements.
3. **Apply to CaterPro (`ISS-03` / `DEC-02`):** The Owner wanted an online Customer Portal, whereas Sales and Kitchen staff wanted the internal system reliable first. Clarifying goals showed the Owner wanted modernization while staff needed to stop manual Word price errors and diary clashes first. Against the 32-day constraint and `+25-day` portal estimate (`+78%` delay), the **Catering Company Owner** approved deferring the portal to Release 2 while keeping branded PDF quote exports (`FR-03`) in Release 1.
4. **Justify / Limitation:** Recording `DEC-02` prevents the BA from silently overriding the Owner and protects the team from mid-project scope creep (`Risk R-05`). *Limitation:* Deferral requires disciplined governance—if the Owner later reverses `DEC-02` mid-build, formal Change Control must re-baseline the schedule.

### Q4. Why is it dangerous to treat an undocumented Assumption as a Requirement or a Case-Study Fact?
1. **Define:** An *Assumption* is an unconfirmed belief treated temporarily as true, whereas a *Constraint* is an authoritative boundary and a *Requirement* is an agreed, verified system capability (`Day 12` §10).
2. **Explain How:** Recording assumptions visibly in an Assumptions Register assigns verification responsibility before coding locks them into database constraints.
3. **Apply to CaterPro:** Case Study 130 mentions *one Large Kitchen Team* and requires guest-count and date BVA without printing exact numbers. Rather than pretending `20–149` / `150–1,000` guests (`ASM-02`), `3–365d` lead time (`ASM-03`), or `25%` advance (`ASM-04`) were fixed facts from `SWE PS 1.png`, we segregated them in `ASSUMPTIONS_REGISTER.md` to be ratified with the Kitchen Lead and Owner during Activity `A`.
4. **Justify / Limitation:** Explicit transparency obeys `AGENTS.md` §9 and ensures that if the Owner says *"Actually our Large Team threshold is 200 guests, not 150"*, QA knows immediately which BVA values (`199/200/201`) to update. *Limitation:* Leaving assumptions unverified beyond Activity `A` risks expensive rework inside critical task `D (12d)`.

---

## 12. Chapter Summary & Quick Revision Notes

- **Elicitation vs. Analysis:** Elicitation gathers raw needs; Analysis tests them for **8 qualities** (Correct, Complete, Unambiguous, Consistent, Feasible, Verifiable, Traceable, Prioritised).
- **6 Analysis Prompts:** Define exact term meanings; check before/during/after; check failure/exception cases; check authorised roles; define test evidence; verify stakeholder source.
- **Defect Trio:** Hunt down **Inconsistencies** (contradictory rules), **Duplicates** (consolidate under 1 ID), and **Dependencies** (data/service prerequisites).
- **MoSCoW:** **M**ust (viable core), **S**hould (important, temporary workaround exists), **C**ould (if capacity remains), **W**on't have this time (explicitly deferred scope—not abandoned forever!).
- **Value vs. Effort:** Low effort ≠ automatic top priority; legal, security, risk, and dependencies (like Master Data `B` unlocking Quotation `C`) govern sequencing.
- **7-Step Conflict Resolution:** Neutral statement → Goals/risks → Constraints → Options analysis → Decision owner → Record (`DEC-02`) → Update & re-validate.
- **Assumptions vs. Constraints vs. Open Issues:** Confirm assumptions (`ASM-*`), respect constraints, assign owners + due dates to open issues (`ISS-*`).

---

## 13. Practice Questions with Full Solutions

### Question 1 (Diagnostic Analysis — Ambiguity, Missing Rules & Refinement)
Analyse the following raw catering stakeholder note using Day 12's 8 quality checks and 6 follow-up prompts, then rewrite it as a clean, testable requirement:
> *"Sales staff should give discounts to loyal wedding clients when needed, and the system should warn if the kitchen is busy."*

**Solution:**
1. **Problems Identified:**
   - **Ambiguous Terms:** What defines a *"loyal wedding client"*? What counts as *"when needed"*? How busy is *"busy"* (1 Standard Team free or 0 Large Teams free)?
   - **Missing Authorisation / Security:** Can any junior salesperson give an unlimited 80% discount without Owner approval?
   - **Incomplete Behaviour:** Should the warning *block* booking or only *advise* during quoting? What happens if two users confirm simultaneously?
   - **Combined Concerns (Non-Singular):** Discount governance and kitchen-capacity warning are two separate requirements bundled into one sentence!
2. **Clarification Questions:**
   - What maximum discount (if any) can `SALES` apply independently, and who approves overrides (`OWNER`)?
   - Must every discount be recorded in an audit trail?
   - Does `"busy"` mean checking advisory team availability (`Standard` vs. `Large`) by guest count and event date?
3. **Refined Split Requirements (Traceable to CaterPro):**
   - **Discount Override (`FR-09` / `FR-11`):** *"The system shall restrict discretionary quotation discount overrides above standard catalogue rates exclusively to authenticated `OWNER` accounts and log the old rate, override rate, reason, actor ID, and timestamp in an immutable `AuditLog`."*
   - **Capacity Warning (`FR-04`):** *"During quotation and booking entry, the system shall evaluate `guestCount` (`20–149` Standard vs. `150–1,000` Large) and `eventDate` against active `CapacityAllocation` records and display a clear advisory conflict warning (plus suggested free dates) when `0` matching teams remain available."*

---

### Question 2 (Quantitative Prioritisation & Schedule Impact)
A small software team has a strict **20-day** Release 1 budget and four candidate features after Must-Have authentication (`5 days`) is already locked in (leaving **15 days** available):
- Feature X (*Core Booking & Double-Book Lock*): Effort = `9 days`, Business Value = `10/10`, Dependency: None.
- Feature Y (*Automated Invoice PDF Export*): Effort = `4 days`, Business Value = `7/10`, Dependency: Feature X.
- Feature Z (*Custom UI Theme Colour Picker*): Effort = `2 days`, Business Value = `2/10`, Dependency: None.
- Feature P (*Mobile Push Notification App*): Effort = `12 days`, Business Value = `8/10`, Dependency: Requires external Firebase setup + X.

Assign **MoSCoW** priorities for Release 1 (15 remaining days) and justify using Value-vs-Effort and dependencies.

**Solution:**
1. **Compute Value/Effort Ratios & Check Effort Fit:**
   - Feature X: $\text{Ratio} = 10 / 9 = 1.11$ (Highest value, prevents core double-booking).
   - Feature Y: $\text{Ratio} = 7 / 4 = 1.75$ (High value, depends on X).
   - Feature Z: $\text{Ratio} = 2 / 2 = 1.00$ (Very low business value, cosmetic).
   - Feature P: $\text{Ratio} = 8 / 12 = 0.67$ (High effort, risky external setup).
2. **MoSCoW Allocation within 15-day Budget:**
   - **Feature X → Must Have (`9 days`, cumulative `9/15`):** Essential core product capability; unlocks Feature Y.
   - **Feature Y → Should Have (`4 days`, cumulative `13/15`):** High operational value (`1.75` ratio), fits cleanly inside remaining `6 days`, temporary workaround (plain screen print) exists if delayed.
   - **Feature Z → Could Have (`2 days`, cumulative `15/15`):** Low effort (`2d`) and fits only if X and Y finish on time without bugs; otherwise drop first!
   - **Feature P → Won't Have This Time (`12 days`):** Including P pushes total remaining effort to `9 + 4 + 12 = 25 days` vs. `15 days` available (**+66.7% schedule overrun**), delaying X and Y. Defer cleanly to Release 2!

---

### Question 3 (Stakeholder Conflict Resolution)
Apply Day 12's 7-step resolution workflow to a CEMS conflict: **Students** ask for unrestricted multi-event registration on the exact same hour so they can decide last-minute which hall to attend; **Organizers** want a hard block preventing one student from booking two overlapping time slots because empty reserved seats waste limited auditorium capacity.

**Solution:**
1. **Neutral Statement:** Students request simultaneous registration across overlapping event slots; Organizers request single-slot exclusivity per time window.
2. **Underlying Goals:** Students want flexibility when plans shift; Organizers want accurate headcount planning and fair seat access for peers.
3. **Constraints:** Limited auditorium capacity, fairness policy, zero manual seat policing on event day.
4. **Options Evaluated:**
   - *Option A (Unrestricted):* Causes "ghost bookings" and wasted seats.
   - *Option B (Hard Overlapping Block + Self-Cancellation Window):* Blocks concurrent overlap, *but* lets a student cancel up to 24h before an event to switch cleanly.
5. **Decision Maker:** College Student Affairs Dean / Faculty Advisor (Policy Owner).
6. **Decision & Rationale:** Adopt **Option B**—enforce single overlapping slot per student while adding a self-service cancel/switch rule (`≥ 24h` prior) to protect both seat fairness and student flexibility.
7. **Update & Validate:** Update CEMS SRS capacity/cancellation FRs, verify with Student Council & Organizers, and add overlap + 24h cancel test cases.

---

## 14. Source Traceability Log

| Concept / Fact in Chapter 12 | Exact Source Artefact | Section / Page | Classification Tag |
|---|---|---|---|
| Elicitation vs. Analysis comparison, core idea | `Day_12_Requirements_Analysis_Prioritisation_and_Conflict_Resolution_Student_Book.pdf` | §1–2, p. 2 | `[College-Sourced]` |
| 8 Quality Checks for Requirements | `Day_12_Requirements_Analysis_Prioritisation_and_Conflict_Resolution_Student_Book.pdf` | §3, p. 2 | `[College-Sourced]` |
| Ambiguity prompts, Inconsistency/Duplicate/Dependency, 5-step flow | `Day_12_Requirements_Analysis_Prioritisation_and_Conflict_Resolution_Student_Book.pdf` | §4–6, pp. 2–4 | `[College-Sourced]` |
| MoSCoW definitions, Value-vs-Effort 2×2 matrix, Risk/Dependency considerations | `Day_12_Requirements_Analysis_Prioritisation_and_Conflict_Resolution_Student_Book.pdf` | §7–8, p. 4 | `[College-Sourced]` |
| 7-Step Conflict Resolution Process & Assumptions/Constraints/Open Issues table | `Day_12_Requirements_Analysis_Prioritisation_and_Conflict_Resolution_Student_Book.pdf` | §9–10, pp. 4–5 | `[College-Sourced]` |
| CEMS raw notes refinement & capacity conflict | `Day_12_Requirements_Analysis_Prioritisation_and_Conflict_Resolution_Student_Book.pdf` | §9, §11, pp. 4–5 | `[College-Sourced]` |
| Weighted Priority Score ($\text{Value} \div \text{Effort}$), Cumulative Voting, Schedule % math | Standard SE / PM Engineering Practice | — | `[Supplementary SE Standard]` |
| CaterPro 600 events, 18%, ₹9,000, ₹9,72,000, 32d CPM, +25d Portal, `DEC-02`, `ASM-02`–`04`, `ISS-03` | `SWE PS 1.png`, `01_SRS_CaterPro.md`, `04_Business_Case_and_Scope_Decision.md`, `DECISION_LOG.md`, `ASSUMPTIONS_REGISTER.md` | Verified baseline | `[CaterPro Project-Specific]` |
