# Chapter 10: Functional & Non-Functional Requirements (and Measurable NFR Engineering)

**Chapter Metadata**
- **Chapter Number:** 10 of 32
- **Official Syllabus Module & Topic:** Module II — Requirements Engineering (`Functional Requirements`, `Non-functional Requirements`)
- **Primary College Source PDF:** `Day_10_Functional_and_Non_Functional_Requirements_Student_Book.pdf` (Pages 1–7; Sections 1–14)
- **Cross-Referenced College Sources:** `Day_9` §2, §8 (Requirement Criteria, pp. 2, 5–6), `Day_13` §6–7 (Writing FRs & NFRs, pp. 3–4), `Day_30` §4 (4-Part Viva Pattern, p. 2)
- **Related CaterPro Deliverables:** [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) (§3.2, §3.3, §4, §7) | [05_Test_Plan_and_Evidence.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/05_Test_Plan_and_Evidence.md) | [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Clearly define **Functional Requirements (FRs)** and **Non-Functional Requirements (NFRs)** and contrast them side-by-side (`What` vs. `How well / under what conditions`).
2. Recognize all **9 common NFR quality categories** (`Day 10` §3) and all **7 broader requirement categories** (`Business, User, Functional, Non-Functional, Interface, Data, Constraint` — `Day 10` §7).
3. Explain why vague statements (`"fast"`, `"easy"`, `"secure"`, `"always work"`) fail in engineering contracts and **construct measurable, verifiable NFRs step-by-step**.
4. Apply `Day 10`'s requirement writing pattern (`ID + system + behaviour/quality + condition + measurable criterion`) and 7-point review checklist.
5. Transform both FRs and NFRs directly into observable **Acceptance Tests** (`Precondition + Action + Expected Result`).
6. Explain, verify, and defend **every single one of CaterPro's 11 Functional Requirements (`FR-01`–`FR-11`) and 6 Measurable Non-Functional Requirements (`NFR-01`–`NFR-06`)** in complete examination detail.

---

## 2. Prerequisite Knowledge

Before reading this chapter, ensure you understand:
- **Software Quality Attributes (Chapter 08 / Day 8 §6):** Reliability, Usability, Performance, Security, Availability, Maintainability, Scalability, Portability.
- **The 6-Stage RE Process (Chapter 09 / Day 9):** Specifically Stage 3 (*Analysis*) and Stage 4 (*Specification*).

---

## 3. Absolute Beginner Explanation & Real-World Analogy (Level 1)

Imagine ordering a **custom delivery van** for a catering business:
- What **services/tasks** must the van perform?
  - *"Carry 40 hot food containers," "Keep ice cream frozen in a rear compartment," "Lock the rear doors with a key."*
  - These are **Functional Requirements**—the concrete *actions and jobs* the van must do.
- Now suppose the builder delivers a van that *technically* carries 40 boxes and has a key lock, **but**:
  - Its top speed is 12 km/h,
  - The engine stalls every 20 minutes on highways,
  - Picking the door lock takes a paperclip, and
  - Loading one box requires climbing over the driver's seat!

Why did the van fail completely even though every "function" existed? Because you never specified **how well** those functions must operate under real conditions:
- *"Maintain ≥ 80 km/h highway speed while loaded with 1,000 kg," "Achieve ≥ 99.5% trip completion without mechanical breakdown," "Comply with dual-deadbolt commercial lock standard," "Load/unload 40 boxes in ≤ 10 minutes."*
- Those are **Non-Functional Requirements (NFRs)**!

In software, **FRs tell developers *what buttons and rules* to build**, while **NFRs shape the entire architecture, database locking, security checks, and user-interface ergonomics** under which those buttons operate (`Day 10` §2–3, p. 2).

---

## 4. Technical Definitions & Core Problem Solved (Level 2)

### 4.1 Core Definitions (`Day 10` §2–3 & §13, pp. 2, 6)
- **Functional Requirement (FR):** A statement specifying a **service, task, calculation, response, or behavior** that a system must provide when triggered by a user or system event (`Day 10` §2, p. 2).
- **Non-Functional Requirement (NFR):** A statement specifying a **quality attribute, operating condition, or constraint** (such as performance, availability, security, usability, or reliability) that governs how well the system delivers its functions (`Day 10` §3, p. 2).
- **Acceptance Criterion:** An objective, observable condition or evidence rule used to decide whether a requirement passes or fails verification (`Day 10` §13, p. 6).
- **Traceability:** The ability to link each uniquely ID'd requirement upstream to its stakeholder origin and downstream to design components and test cases (`Day 10` §13, p. 6).

### 4.2 Side-by-Side Comparison (`Day 10` §4, p. 3)

| Dimension | Functional Requirement (FR) | Non-Functional Requirement (NFR) |
|---|---|---|
| **Core Focus** | **What** the system does | **How well**, under what conditions, or within what constraints it operates |
| **Typical Wording** | *"The system shall allow / calculate / display / save / prevent…"* | *"The system shall respond within / maintain ≥ X% / restrict / achieve…"* |
| **CEMS Example (`Day 10` p. 3)** | *"Students can register for events."* | *"Registration confirmation shall display within 2 seconds under agreed normal load."* |
| **How Verified** | Verify functional behavior, logic rules & outputs (BVA, EP, Decision Tables) | Measure or audit quality attributes against numeric criteria (load, uptime, UAT, race tests) |
| **Engineering Impact** | Defines features, screens, APIs, and domain rules | Drives **system architecture** (DB locks, indexes, caching, RBAC filters, UX flow) |

> [!NOTE]
> **Overlap in Practice (`Day 10` §4, p. 3 & §12 Q2/Q6, p. 6):** A rule like *"Only authorized coordinators shall publish events"* describes observable system behavior (so it can sit in FRs or access rules) while directly enforcing the **Security** quality attribute. Classify it consistently by primary purpose and keep security traceability visible!

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles (Level 3)

### 5.1 Anatomy of a Strong Functional Requirement (`Day 10` §2 & §6, pp. 2, 4)
Every strong FR answers five analytical questions (`Day 10` §2, p. 2):
1. **Who** interacts with the system? *(Actor)*
2. **What action** can they perform? *(Verb)*
3. **What information** is used or produced? *(Object / Data)*
4. **What rules or conditions** apply? *(Preconditions / Guard)*
5. **What happens** on success or failure? *(Postcondition / Error handling)*

**Writing Formula (`Day 10` §6, p. 4):**
$$\text{Requirement} = \text{Unique ID} + \text{System} + \text{Required Behaviour/Quality} + \text{Condition} + \text{Measurable Criterion (when relevant)}$$

*Example (`Day 10` p. 2):* `"The system shall allow a coordinator [Actor] to publish [Action] an approved [Condition] event [Object]."`

### 5.2 The 9 Common NFR Categories (`Day 10` §3, pp. 2–3)
1. **Performance:** Response time, throughput, CPU/memory resource limits.
2. **Security:** Authentication, role-based authorization (RBAC), confidentiality, integrity, audit logging.
3. **Usability / Accessibility:** Ease of learning, task completion speed, clear corrective error guidance, inclusive access.
4. **Reliability:** Failure-free consistent operation over time; atomicity (failed requests leave zero partial/corrupt records).
5. **Availability:** Percentage of scheduled time the service is operational and reachable.
6. **Scalability:** Ability to handle growth in concurrent users or stored data without breaking performance SLAs.
7. **Maintainability:** Ease of diagnosing, changing, and verifying rules (modular code, automated tests, documentation).
8. **Compatibility / Portability:** Supported client browsers, tablets, devices, and OS platforms.
9. **Privacy / Compliance:** Policy-compliant handling, access restriction, and retention of personal or financial data.

### 5.3 How to Construct a Measurable NFR — Step-by-Step Method (`Day 10` §5–6, pp. 3–4 & Case Study 130)

Case Study 130 (`SWE PS 2.png`) strictly warns: **"no 'the system shall be fast'"**! Why? Because `"fast"`, `"easy"`, `"robust"`, `"secure"`, and `"always work"` are *unverifiable opinions* (`Day 10` §5, p. 3).

Use this **5-Step Measurable NFR Construction Recipe** every time:

1. **Step 1 — Pinpoint the Quality Attribute & Business Risk:** Ask *What hurts the business if this fails?* (e.g., slow quoting makes customers hang up).
2. **Step 2 — Choose an Objective Metric:** Pick latency percentile (`p95`), percentage uptime, failure count (`0` double-bookings), task time (`≤ 3 min`), or error rate (`0%`).
3. **Step 3 — Define Workload / Operating Context:** Speed means nothing without stating *under how many users and how much data*! (`e.g., 20 concurrent staff, ≥ 3,000 bookings` or `08:00–22:00 IST`).
4. **Step 4 — Specify Measurement Method & Verification Test:** State *how* QA measures it (HTTP `/health` telemetry, automated load script, timed UAT observation, 100-thread race stress test).
5. **Step 5 — Attach Business Rationale & Stakeholder Agreement (`Day 10` p. 3 & p. 6 Q8):** Never invent arbitrary numbers! Agree on targets justified by real business risk, budget, and feasibility.

*Transformation Examples from `Day 10` §5 (p. 3):*
- Vague: *"The system should be fast."* → Measurable: *"The event list shall load within **2 seconds** for **95% of requests** under the agreed normal-load test."*
- Vague: *"The registration process should be easy."* → Measurable: *"In usability testing, **at least 90%** of representative first-time users shall complete registration **without assistance**."*
- Vague: *"The system should always work."* → Measurable: *"The service shall meet an agreed monthly availability target (e.g., `≥ 99.5%`), with measurement period and planned maintenance windows explicitly defined."*

### 5.4 The 7-Point Requirement Review Checklist (`Day 10` §6, p. 4)
Before accepting any FR or NFR into an SRS, check all 7 criteria:
1. **Clear:** Would two different engineers interpret it identically?
2. **Necessary:** Does it trace to a genuine stakeholder need, business goal, or policy?
3. **Feasible:** Can the team build and test it within budget and schedule?
4. **Consistent:** Does it avoid contradicting any other FR/NFR?
5. **Verifiable:** Can an objective test or audit prove pass/fail?
6. **Traceable:** Does it carry a unique ID linked to source and test cases?
7. **Prioritised:** Is its MoSCoW importance explicitly assigned?

### 5.5 Seven Requirement Categories Beyond Simple FR/NFR (`Day 10` §7, p. 4)
1. **Business Requirement:** High-level organizational goal (*e.g., eliminate `₹9,72,000/yr` stale-price leakage*).
2. **User Requirement:** Task/goal from user's perspective (*e.g., Sales Staff generates accurate quote during live call*).
3. **Functional Requirement:** Exact system service/behavior (`FR-01`–`FR-11`).
4. **Non-Functional Requirement:** Quality attribute / SLA (`NFR-01`–`NFR-06`).
5. **Interface Requirement:** UI screen fields or software API contracts (`IPriceLookup`, `ICapacityQuery`, PDF export).
6. **Data Requirement:** Entity attributes, constraints, uniqueness, retention (`7-year AuditLog`, unique `(teamId, eventDate)` lock).
7. **Constraint:** Mandatory fixed boundary (`32-working-day` baseline, Release 2 portal exclusion).

---

## 6. Mathematical Formulas & Step-by-Step Worked Examples

Unlike purely qualitative process chapters, **Measurable NFR Engineering (`NFR-01`–`NFR-06`)** relies directly on clear quantitative Service-Level & Threshold calculations!

### Formula 1: Scheduled Monthly Availability & Downtime Budget (`NFR-02`, `Day 20` p. 3)
$$\text{Availability (\%)} = \frac{\text{Total Scheduled Minutes} - \text{Unscheduled Downtime Minutes}}{\text{Total Scheduled Minutes}} \times 100\%$$
$$\text{Maximum Allowed Monthly Downtime} = \text{Total Scheduled Time} \times \left(1 - \frac{\text{Target Availability \%}}{100}\right)$$

**Worked CaterPro Calculation (`NFR-02`: `≥ 99.5%` availability during `08:00–22:00 IST`):**
1. Daily core operating window (`08:00` to `22:00` IST) = $22 - 8 = \mathbf{14\text{ hours/day}}$.
2. Over a standard 30-day month:
   $$\text{Total Scheduled Hours} = 30 \times 14 = \mathbf{420\text{ hours/month}} \quad (= 25,200\text{ minutes})$$
3. Allowed downtime margin at `99.5%` target ($100\% - 99.5\% = 0.5\% = 0.005$):
   $$\text{Max Unscheduled Downtime} = 420\text{ hours} \times 0.005 = \mathbf{2.1\text{ hours/month}} \quad (= \mathbf{126\text{ minutes/month}})$$
4. Verification (`VER-NFR02-01`): Automated HTTP `/health` probes run every 60 seconds (`420 × 60 = 25,200` checks/month); if failed probes outside pre-announced maintenance exceed **126 minutes**, `NFR-02` fails!

### Formula 2: Percentile Response Latency (`NFR-04` — `p95 ≤ 2.0s`)
Why use **95th percentile (`p95`)** instead of simple *average* latency?
- Suppose `19` requests finish in `0.2s` and `1` request hangs for `18.2s`: the average looks misleadingly acceptable (`1.1s`), while 1 in 20 customer calls stalls terribly!
- Under `NFR-04` (`TC-NFR04-01`), across **500** simulated requests under **20 concurrent staff sessions**:
  $$\text{Max requests permitted to exceed } 2.0\text{s} = 500 \times (1 - 0.95) = 500 \times 0.05 = \mathbf{25\text{ requests}}$$
  At least **475 of 500 responses (`95%`)** must finish in `≤ 2.0 seconds`.

### Formula 3: Usability Task Success Rate (`NFR-03`) & Advance Threshold (`FR-07`, `ASM-04`)
- **Usability (`NFR-03`):** Across $N = 10$ representative staff trials, $\text{Success Rate} = \frac{\text{Pass Trials}}{10} \times 100\% \ge 90\%$ means **at least 9 out of 10** trials finish (*5-item quote → capacity check → ≥25% advance → confirm booking*) in **`≤ 3 minutes`** with **`≤ 1`** recoverable validation error.
- **Advance Deposit Gate (`FR-07`, `ASM-04`):** For an event quoted at $\text{totalAmount} = ₹1,80,000$:
  $$\text{Minimum Advance to Confirm} = 0.25 \times ₹1,80,000 = \mathbf{₹45,000}$$
  A cumulative payment of `₹44,999` (`24.9994%`) keeps the booking in `Provisional` (`TC-FR07-02` pattern); `₹45,000` (`25.00%`) unlocks `Confirmed` (subject to team lock).

---

## 7. Practical Examples

### 7.1 General Example (Non-CaterPro): Online Banking Bill-Pay Feature
- **FR:** *"The system shall allow an authenticated account holder to transfer up to `₹1,00,000` per day to a verified beneficiary and immediately deduct the sender's balance."*
- **Measurable NFR (Security + Atomicity):** *"100% of funds-transfer transactions exceeding `₹10,000` shall require valid 6-digit OTP verification expiring in `≤ 120 seconds`, and any mid-transfer network failure shall leave sender and receiver ledger sums unchanged (`0` half-completed transfers)."*

### 7.2 College Note Running Example: CEMS Requirement Catalogue & Acceptance Tests (`Day 10` §8–9, pp. 4–5)
From `Day 10` pp. 4–5:
- **`FR-01`:** *The system shall display published events to students.* (`Must`)
- **`FR-02`:** *The system shall allow a student to register for an event with available capacity.* (`Must`) → *Test Idea:* Given event with open seats, submit valid registration → Saved & confirmation shown.
- **`FR-03`:** *The system shall reject registration when event capacity is reached.* (`Must`) → *Test Idea:* Given full event, submit registration → Rejected with clear message.
- **`FR-04`:** *The system shall allow authorised coordinators to create and update events.* (`Must`)
- **`NFR-01` (Performance):** *95% of event-list requests shall complete within `2 seconds` under agreed normal-load test.* (`Should`)
- **`NFR-02` (Security):** *Only authorised coordinator accounts shall publish events.* (`Must`) → *Test Idea:* Sign in as student & try publish → Denied.
- **`NFR-03` (Usability):** *Error messages shall identify the problem and explain the next corrective action.* (`Should`)
- **`NFR-04` (Reliability):** *A failed registration shall not be recorded as confirmed.* (`Must`)

*(Notice `Day 10` p. 5 emphasizes: priorities are project decisions, not fixed properties of the requirement type!)*

### 7.3 Direct CaterPro Case Study 130 Application — All 11 FRs & 6 Measurable NFRs in Full Detail

Case Study 130 (`SWE PS 1.png`) explicitly requires **exactly 11 Functional Requirements and 6 Non-Functional Requirements**, prioritized with **MoSCoW**, with every NFR carrying a measurable target, measurement method, verification method, and rationale (`01_SRS_CaterPro.md` §3.2–3.3).

#### A. Complete Catalogue of CaterPro's 11 Functional Requirements (`FR-01`–`FR-11`)

| ID | Title | Full Requirement Statement ("The system shall...") | Source & MoSCoW | Design Module / Classes | Linked Test Case(s) |
|---|---|---|---|---|---|
| **`FR-01`** | **Menu & Price Master Data Management** | The system shall allow an authenticated `Owner / Manager` to create, update, activate, and deactivate `MenuItem`, `MenuPackage`, and `PriceSchedule` records with unit prices (`> 0`) and `effectiveFrom`/`effectiveTo` dates, recording every change in `AuditLog`. | `SWE PS 1.png`; Owner Interview — **Must Have** | `MasterData` (`MenuItem`, `MenuPackage`, `PriceSchedule`, `MasterDataService`) | `TC-FR01-01`, `TC-FR01-02` |
| **`FR-02`** | **Menu-Based Quotation Calculation (Active Master Prices)** | The system shall allow `Sales Staff` to create a `Quotation` by selecting a `Customer`, `eventDate`, `guestCount`, and menu items/packages, automatically retrieving current unit prices from `PriceSchedule` via `IPriceLookup` and computing line totals, taxes, and grand total without permitting arbitrary manual base-price editing. | `SWE PS 1.png` (Word stale-price loss); Sales — **Must Have** | `Quotation` (`QuotationService`, `Quotation`, `IPriceLookup`) | `TC-FR02-01`, `TC-FR02-02`, `TC-NFR01-01` |
| **`FR-03`** | **Quotation Price-Snapshot Locking, Validity & PDF Export** | When `Sales Staff` transitions a `Quotation` to `ISSUED`, the system shall freeze `unitPriceSnapshot` values on all `QuotationLineItem` records, assign a 7-day `validUntil` expiry date, prevent further edits to issued quotes (requiring a new quote version for revisions), and export a formatted printable PDF quotation. | `SWE PS 1.png`; `ASM-04` — **Must Have** | `Quotation` (`Quotation`, `QuotationLineItem`) | `TC-FR03-01`, `TC-FR03-02` |
| **`FR-04`** | **Event Date & Kitchen-Capacity Availability Validation** | The system shall evaluate `guestCount` (`20–1,000` per `ASM-02`), `eventDate` booking lead time (`3–365` calendar days ahead per `ASM-03`), and active `KitchenTeam` allocations on that date (`1` Large Team for `150–1,000` guests; `2` Standard Teams for `20–149` guests) to return explicit availability status and capacity conflict warnings during quoting and booking. | `SWE PS 1.png` (capacity check & BVA); Kitchen Lead — **Must Have** | `BookingCapacity` (`CapacityService`, `KitchenTeam`, `ICapacityQuery`) | `TC-BVA-G01..G09`, `TC-BVA-D01..D06`, `TC-DT-01..08` |
| **`FR-05`** | **Booking Creation & Server-Side Double-Booking Prevention** | The system shall allow `Sales Staff` to create an `EventBooking` (from an `ISSUED` quotation or direct entry) and confirm it only after `CapacityService` acquires a server-side transactional database lock on an available matching `KitchenTeam` for `eventDate`, strictly blocking any second concurrent or overlapping booking for the single Large Kitchen Team. | `SWE PS 1.png` (twice double-booked); Day 28 p. 2 — **Must Have** | `BookingCapacity` (`BookingService`, `CapacityService`, `CapacityAllocation`) | `TC-FR05-01`, `TC-FR05-02`, `TC-NFR05-01` |
| **`FR-06`** | **Booking Lifecycle State Transitions, Rescheduling & Cancellation** | The system shall enforce valid `EventBooking` state transitions across `Quoted`, `Provisional` (48-hour hold), `Confirmed`, `InPreparation`, `Completed`, `Cancelled`, and `Expired`, automatically releasing any held or locked `CapacityAllocation` upon `Cancelled` or `Expired` transition and recording an `AuditLog` entry. | `SWE PS 1.png` (State diagram); Day 17 — **Must Have** | `BookingCapacity` (`EventBooking`, `CapacityAllocation`) | `TC-ST-01`–`TC-ST-06` |
| **`FR-07`** | **Advance Deposit & Balance Payment Tracking** | The system shall allow `Sales Staff` to record `PaymentRecord` entries (amount, mode, unique receipt reference number, timestamp), require cumulative verified advance payments of **`≥ 25%` of quoted `totalAmount`** (`ASM-04`) to transition a booking to `Confirmed`, and automatically recompute `advancePaid` and `balanceDue`. | `SWE PS 1.png` (advance payment); Owner — **Must Have** | `Payment` (`PaymentService`, `PaymentRecord`) | `TC-FR07-01`, `TC-FR07-02`, `TC-FR07-03`, `TC-DT-03..07` |
| **`FR-08`** | **Event Preparation Checklist Generation & Task Tracking** | Upon booking transition to `Confirmed`, the system shall automatically generate an `EventChecklist` populated with standard preparation `ChecklistItem` tasks matched to guest tier and menu category, and allow `Kitchen Team Lead` to assign tasks, mark completion timestamps, and track percentage completion. | `SWE PS 1.png` (event checklists); Kitchen Lead — **Should Have** | `Checklist` (`ChecklistService`, `EventChecklist`, `ChecklistItem`) | `TC-FR08-01`, `TC-FR08-02` |
| **`FR-09`** | **Role-Based Access Control (RBAC) & Immutable Audit Logging** | The system shall authenticate `StaffUser` accounts across three distinct roles (`OWNER`, `SALES`, `KITCHEN_LEAD`), restrict privileged actions (master-price edits & discount overrides to `OWNER`; payments to `SALES`/`OWNER`; checklists to `KITCHEN_LEAD`), and write immutable `AuditLog` entries for all price, override, payment, and booking-state events. | `SWE PS 1.png` Stakeholders; Day 13 — **Must Have** | `SecurityAudit` (`StaffUser`, `AuditLog`) | `TC-FR09-01`, `TC-FR09-02`, `TC-NFR06-01` |
| **`FR-10`** | **Event Calendar, Kitchen Schedule & Payment Summary Views** | The system shall provide searchable daily, weekly, and monthly views displaying confirmed/provisional bookings, `KitchenTeam` utilization (`Large` vs. `Standard` slots free), and outstanding `balanceDue` payment filters to replace the physical booking diary. | `SWE PS 1.png` (diary replacement); Sales & Kitchen — **Should Have** | `BookingCapacity` (`BookingService`, Schedule queries) | `TC-FR10-01`, `TC-FR10-02` |
| **`FR-11`** | **Expiring Quote, Provisional Timeout & Checklist Readiness Alerts** | The system shall generate operational alerts for quotations within 24 hours of expiry, `Provisional` holds exceeding 48 hours without `≥ 25%` advance, bookings with overdue balances, and `Confirmed` events within 48 hours of `eventDate` having incomplete `EventChecklist` items, while permitting `OWNER` to log approved discount/capacity overrides. | `SWE PS 1.png`; Operational governance — **Could Have** | `Quotation` & `BookingCapacity` | `TC-FR11-01`, `TC-FR11-02` |

*(Deferred Item — NOT counted inside the 11 Release 1 FRs: **`FR-EXT-01` [Won't Have This Time — Release 2]:** Online Customer Self-Service Portal (`+25` dev days) deferred per `DEC-02`.)*

#### B. Complete Catalogue of CaterPro's 6 Measurable Non-Functional Requirements (`NFR-01`–`NFR-06`)

Every single CaterPro NFR obeys the mandatory **5-Part Contract (`ID + Measurable Target + Measurement Method + Verification Method + Rationale`)** (`AGENTS.md` §5.A & `01_SRS_CaterPro.md` §3.3). *(Note: specific SLA bounds below are `[Project SRS Target / Assumption]` derived from Case Study domains and Day 10/13 guidelines.)*

| NFR ID | Quality Category & MoSCoW | Measurable Requirement & Exact Numeric Target | Measurement Method | Verification Method (Test ID) | Business Rationale |
|---|---|---|---|---|---|
| **`NFR-01`** | **Price Accuracy & Currency** *(Must Have)* | **100%** of newly created `QuotationLineItem` rows shall retrieve unit prices directly from active `PriceSchedule` records (`0%` stale-price lookups), and approved `Owner` master-price edits shall propagate to all subsequent draft quotes within **`≤ 5 seconds`**. | Automated price-freshness timestamp delta check and audit comparing quoted line unit rate vs. active `PriceSchedule` rate at creation timestamp. | Integration & System Tests `TC-NFR01-01`, `TC-NFR01-02` (edit dish price `₹650→₹720`; verify new draft reflects `₹720` in `≤ 5s` while issued quote locks `₹650`). | Directly eliminates the `18%` outdated-price error rate across `600` events causing an estimated **`₹9,72,000/yr`** loss (`ISS-01`). |
| **`NFR-02`** | **Availability** *(Must Have)* | CaterPro Release 1 shall maintain **`≥ 99.5%` scheduled availability** (`≤ 2.1 hours` / `126 min` unscheduled downtime per 30-day month) during core catering hours (`08:00–22:00 IST`), excluding pre-announced maintenance (`≤ 2 hours/month` off-peak). | Monthly uptime formula (`Available Minutes ÷ Total Scheduled Minutes × 100%`) computed from automated 60-second HTTP `/health` endpoint probes. | Operational SLA audit & simulated service-restart failover verification (`VER-NFR02-01`). | Live customer phone quoting and kitchen prep execution happen daily; outages force staff back to paper diaries (`R-10`). |
| **`NFR-03`** | **Usability** *(Must Have)* | **`≥ 90%`** of representative staff (`Sales Staff` and `Kitchen Team Lead`) shall complete a standard end-to-end task (*5-item quote → capacity check → ≥25% advance → confirm booking*) in **`≤ 3 minutes`** with **`≤ 1` recoverable validation error** and zero facilitator help post-training. | Timed task-completion observation & error counting across `≥ 10` representative staff UAT trials (matching `Day 10` p. 3 pattern). | Structured UAT Usability Protocol & Observation Checklist (`VER-NFR03-01`) during Testing (`G`) / Training (`H`). | Directly mitigates Risk `R-02` (staff resistance) by making CaterPro measurably faster than Word + paper diary. |
| **`NFR-04`** | **Response Performance** *(Should Have)* | The **95th percentile (`p95`)** server response time for quotation calculation, kitchen capacity checks, and booking confirmation API calls shall be **`≤ 2.0 seconds`** under a simulated peak internal workload of **`20 concurrent staff sessions`** (on a DB with `≥ 3,000` historical bookings). | Automated load-test timing script capturing `p50`, `p95`, and `p99` server latency percentiles across `500` simulated requests (`Day 13` `NFR-PERF-01`). | Performance load test (`TC-NFR04-01`) in staging environment prior to Milestone `M3` sign-off. | Replaces untestable `"shall be fast"` (`SWE PS 2.png`) with an objective latency SLA supporting live customer phone calls. |
| **`NFR-05`** | **Reliability & Concurrency Integrity** *(Must Have)* | Under concurrent booking submissions for the same `eventDate` and guest tier, **`0` double-bookings** (`0%` failure rate) of the sole Large Kitchen Team (or `> 2` Standard Teams) shall occur, enforced strictly via server-side ACID database locking. | Concurrent race stress test firing simultaneous `confirmBooking()` threads for the last available team slot on an identical `eventDate`. | 100-thread concurrency stress test (`TC-NFR05-01`) asserting **exactly `1` `201 Confirmed`** and **`99` `409 Conflict`** responses. | Directly prevents recurrence of last year's two catastrophic Large Kitchen Team double-bookings (`ISS-02`, `R-03`). |
| **`NFR-06`** | **Security & Auditability** *(Must Have)* | **`100%`** of protected server actions shall verify authenticated RBAC roles (`OWNER`, `SALES`, `KITCHEN_LEAD`), denying **`100%`** of unauthorized cross-role mutations (`HTTP 403`) and writing **`100%`** of price edits, overrides, payments, and cancellations to append-only `AuditLog` within the same transaction. | Role-permission negative test matrix + DB completeness check confirming zero unlogged sensitive mutations. | Security negative tests (`TC-FR09-01`, `TC-NFR06-01`, `TC-NFR06-02`) attempting unauthorized price edits & verifying `AuditLog` rows. | Prevents rogue pricing edits, unauthorized discounting, and silent booking deletions (`FR-09`). |

---

## 8. Comparisons, Advantages & Limitations (Level 4)

### 8.1 Benefits of Clear FR + Measurable NFR Discipline
- **Eliminates Ambiguous Disputes:** Instead of arguing whether `1.8s` feels "fast," both client and developer check `TC-NFR04-01` (`p95 ≤ 2.0s`).
- **Drives Architectural Fitness Early:** Knowing `NFR-05` demands `0` double-bookings under 100 concurrent threads tells the architect on Day 5 to design database row locking (`SELECT ... FOR UPDATE`), not brittle UI button hiding!
- **Prevents Orphan Scope:** Fixing exact numbered counts (`11 FRs + 6 NFRs`) with RTM links ensures nothing goes untested.

### 8.2 Limitations & Practical Caution (`Day 10` §5 & §10, pp. 3, 5)
- **Target Inflation Danger (`Day 10` §10):** Inventing unrealistic numbers without business justification (e.g., demanding `"99.999% uptime"` or `"0.05s response"` for a 10-person catering office) explodes server cost unnecessarily. Targets must reflect realistic domain risk, budget, and feasibility!
- **Classification Overlap:** Some statements straddle FR and NFR (`FR-09` RBAC + `NFR-06` Security Audit). Do not waste hours debating label purity—capture both the *system action* and the *measurable quality constraint* cleanly.

---

## 9. Common Misconceptions & Examination Mistakes (`Day 10` §10, p. 5)

All six mistakes warned against in `Day 10` §10 (p. 5) plus key exam traps:
1. **Listing features only and forgetting NFRs:** Shipping all 11 FRs without `NFR-01`–`NFR-06` yields a slow, insecure, double-booking app.
2. **Confusing UI design choices with requirements:** Writing *"Use a blue Confirm button"* dictates visual design rather than the actual stakeholder need (`Day 10` §10).
3. **Using absolute words (`"always"`, `"never"`, `"100% uptime"`) without realistic boundaries:** Saying *"CaterPro shall always work 24/7 forever"* is unachievable; `NFR-02` properly bounds **`≥ 99.5%`** during **`08:00–22:00 IST` excluding pre-announced maintenance**!
4. **Combining multiple behaviors into one giant requirement:** Packing menu editing, quotation calculation, PDF export, and payment tracking into one sentence destroys testability and traceability.
5. **Inventing SLA numbers without stakeholder agreement or rationale:** Every number in `NFR-01`–`NFR-06` carries an explicit rationale linking to business pain.
6. **Assuming every NFR has identical priority:** `NFR-01` (Price Accuracy) and `NFR-05` (Zero Double-Booking) are **Must Have** for CaterPro, whereas `NFR-04` (`≤ 2.0s` p95 latency) is **Should Have**.

---

## 10. Engineering-Level Insights & Judgement (Level 5)

Look at why **CaterPro's NFRs govern architectural design far more powerfully than individual screens**:
- You can implement `FR-02` (Quotation Calculation) in a plain Excel macro, a local desktop tool, or a client–server web app.
- **It is `NFR-01` (`≤ 5s` centralized master-price propagation), `NFR-05` (`0` concurrent double-bookings across multiple sales desks), and `NFR-06` (server-enforced RBAC + immutable audit)** that *rule out* standalone Excel/Word files and mandate our **Modular Layered Client–Server Architecture with an ACID Relational Database (`DEC-06`)**!
In senior engineering reviews, always examine the **NFRs first**—they are the hidden load-bearing beams of system architecture.

---

## 11. Difficult Viva Questions & Detailed Model Answers (Day 30 4-Part Pattern)

### Q1. Why does Case Study 130 forbid *"The system shall be fast"*? Walk through how you turned that into CaterPro's measurable NFRs.
- **(1) Define:** A **Non-Functional Requirement (NFR)** specifies a quality attribute, condition, or constraint—never just a feature (`Day 10` §3, p. 2). Vague phrases like `"fast"` or `"user-friendly"` cannot be objectively verified (`Day 10` §5, p. 3).
- **(2) Explain How:** To make an NFR testable, an engineer specifies **5 components**: Quality Attribute + Numeric Target + Workload/Operating Context + Measurement Method + Verification Test & Rationale (`AGENTS.md` §5.A; `Day 10` §6).
- **(3) Apply to CaterPro:** In CaterPro, `"fast"` became **`NFR-04`**: *95th percentile (`p95`) server response time `≤ 2.0 seconds` for quote calculation, capacity checks, and booking confirmation under `20` concurrent staff sessions (`≥ 3,000` DB rows)*, verified by staging load test `TC-NFR04-01`. Meanwhile `"user-friendly"` became **`NFR-03`**: *`≥ 90%` of trained staff finish a 5-item Quote-to-Confirm workflow in `≤ 3 minutes` with `≤ 1` recoverable error during UAT (`VER-NFR03-01`)*.
- **(4) Justify / Trade-off:** Specifying `p95 ≤ 2.0s` at `20` sessions avoids both extremes—untestable adjectives on one hand, and wildly expensive `< 50ms` microsecond targets (`Day 10` §10) unnecessary for an internal office app.

### Q2. Notice that `FR-09` (RBAC & Audit Logging) and `NFR-06` (Security & Auditability) both address role security. Is that a duplication mistake?
- **(1) Define:** **Functional Requirements** state concrete actions the system executes; **Non-Functional Requirements** state system-wide quality constraints and guarantees across all operations (`Day 10` §4, p. 3).
- **(2) Explain How:** `Day 10` (§4, p. 3 & §12 Q6, p. 6) explicitly explains that access-control/security rules naturally bridge both views: a requirement can express a specific observable action (*FR*) while enforcing a global security quality standard (*NFR*).
- **(3) Apply to CaterPro:** **`FR-09`** defines the *functional mechanisms* (`StaffUser` authentication, role permission matrix across `OWNER`/`SALES`/`KITCHEN_LEAD`, and writing `AuditLog` entries). **`NFR-06`** establishes the *measurable cross-cutting SLA*: `100%` of protected server routes verify RBAC (`100%` unauthorized HTTP `403` denials) and `100%` of sensitive mutations log atomically inside the same DB transaction (`TC-NFR06-01`).
- **(4) Justify / Trade-off:** Keeping both linked cleanly in `REQUIREMENTS_TRACEABILITY.md` guarantees developers build the RBAC screens (`FR-09`) *and* QA runs negative security bypass probes across every endpoint (`NFR-06`), without bloating the exact `11 FR / 6 NFR` count.

### Q3. Why did you make `NFR-02` (`≥ 99.5%` availability) apply during `08:00–22:00 IST` rather than `100% 24/7`?
- **(1) Define:** **Availability** measures the percentage of scheduled operational time that a service is functioning and accessible when needed (`Day 10` §3, §13, pp. 3, 6).
- **(2) Explain How:** `Day 10` (§5, §10, pp. 3, 5) explicitly warns against absolute demands like `"always work"` or `"100% uptime"` without defining measurement period, realistic target, and planned maintenance windows—because `100%` uptime requires multi-region active-active failover costing huge sums.
- **(3) Apply to CaterPro:** Catering sales staff and kitchen leads operate primarily during `08:00–22:00 IST` (`420` hours per 30-day month). Targeting **`≥ 99.5%`** allows **`2.1 hours` (`126 minutes`)** of unscheduled downtime margin plus off-peak scheduled maintenance (`22:00–08:00`) for safe database backups (`R-08`) and patches.
- **(4) Justify / Trade-off:** This target keeps single-server/cloud deployment economical for a ~600-event company while still preventing prolonged daytime outages that could force staff back onto paper diaries (`R-10`).

### Q4. Explain how `FR-03` (Price-Snapshot Locking) and `NFR-01` (Active Master-Price Lookup) interact—don't they contradict each other?
- **(1) Define:** `NFR-01` requires `100%` of newly created quotation lines to fetch current `PriceSchedule` rates within `≤ 5 seconds`, while `FR-03` freezes `unitPriceSnapshot` when a quotation transitions to `ISSUED` (`01_SRS_CaterPro.md` §3.2–3.3).
- **(2) Explain How:** They govern **two different lifecycle states**: *draft creation* vs. *issued customer commitment*. Changing menu prices should update *future/draft* quotes instantly (`NFR-01`) without silently altering a legal price already printed and handed to a bride's family yesterday (`FR-03`)!
- **(3) Apply to CaterPro:** If `Owner` updates `"Royal Veg Thali"` from `₹650` to `₹720` today, `TC-FR03-01` & `TC-NFR01-01` verify that yesterday's `ISSUED` PDF quote stays locked at `₹650` for its 7-day `validUntil` window, while any new draft created `3 seconds` later fetches `₹720` via `IPriceLookup`.
- **(4) Justify / Trade-off:** Reconciling both protects the company from stale-price leakage (`₹9,72,000/yr`) *and* prevents customer pricing disputes after quote delivery.

---

## 12. Chapter Summary & Quick Revision Notes

- **FR = What the system does** (`Actor + Action + Object + Condition + Outcome`); **NFR = How well / constraints**.
- **9 NFR Categories (`Day 10` §3):** Performance, Security, Usability, Reliability, Availability, Scalability, Maintainability, Compatibility/Portability, Privacy/Compliance.
- **7 Extended Requirement Types (`Day 10` §7):** Business, User, Functional, Non-Functional, Interface, Data, Constraint.
- **5-Step Measurable NFR Formula:** Attribute + Numeric Target + Workload/Context + Measurement Method + Verification & Rationale *(NO `"shall be fast"`!)*.
- **CaterPro's Exact 11 FRs:** `FR-01` Master Data, `FR-02` Quote Calc, `FR-03` Snapshot/PDF, `FR-04` Capacity/Date Check, `FR-05` Atomic Booking Lock, `FR-06` State Lifecycle, `FR-07` `≥25%` Advance & Balance, `FR-08` Event Checklists, `FR-09` RBAC & Audit, `FR-10` Calendar/Schedule Views, `FR-11` Alerts/Overrides *(plus `FR-EXT-01` Portal deferred to Rel 2)*.
- **CaterPro's Exact 6 Measurable NFRs:** `NFR-01` Price Accuracy (`100%`, `≤5s`), `NFR-02` Availability (`≥99.5%`, `08:00–22:00 IST`), `NFR-03` Usability (`≥90%` in `≤3 min`, `≤1` error), `NFR-04` Latency (`p95 ≤2.0s` @ `20` sessions), `NFR-05` Concurrency (`0` double-bookings), `NFR-06` Security/Audit (`100%` RBAC + atomic `AuditLog`).

---

## 13. Practice Questions with Full Solutions

1. **Q1 (`Day 10` Classroom Activity Adaptation):** Classify each statement as `FR`, `NFR`, `Constraint`, or `Vague/Ambiguous`, and fix any vague one:
   - *(a)* *"CaterPro must look modern and feel snappy on office laptops."*
   - *(b)* *"Release 1 must execute within the fixed 32-working-day CPM baseline excluding the Customer Portal."*
   - *(c)* *"The system shall allow `Sales Staff` to record advance deposits and compute `balanceDue`."*
   - *(d)* *"95% of capacity availability checks shall respond in `≤ 2.0s` across 20 concurrent staff sessions."*
   - **Solution:**
     - (a) **Vague / Ambiguous** (`"modern"` and `"snappy"` untestable). *Fix:* Split into `NFR-03` Usability (`≥ 90%` staff complete Quote-to-Confirm in `≤ 3 min`) and `NFR-04` Performance (`p95 ≤ 2.0s` under `20` concurrent sessions).
     - (b) **Constraint** (fixed schedule & scope boundary, `DEC-02`).
     - (c) **Functional Requirement (`FR-07`)** (describes concrete actor, action, and computation).
     - (d) **Non-Functional Requirement (`NFR-04` — Performance)** (measurable metric, percentage, latency target, and workload).

2. **Q2 (Numerical SLA Problem):** Suppose CaterPro operates `08:00–22:00 IST` (`14 hours/day`) across a **30-day** month (`420 scheduled hours`). During that month, two unscheduled database outages occur lasting **45 minutes** and **95 minutes**, plus a scheduled Sunday maintenance patch at `02:00 AM` lasting **1 hour**. Does CaterPro pass `NFR-02` (`≥ 99.5%` scheduled availability)? Show every step.
   - **Solution:**
     1. *Exclude off-peak maintenance:* `02:00 AM` is outside `08:00–22:00 IST` (`0` scheduled minutes lost).
     2. *Total unscheduled downtime:* $45 + 95 = \mathbf{140\text{ minutes}}$.
     3. *Total scheduled minutes:* $420\text{ hours} \times 60 = \mathbf{25,200\text{ minutes}}$.
     4. *Achieved Availability:*
        $$\text{Availability} = \frac{25,200 - 140}{25,200} \times 100\% = \frac{25,060}{25,200} \times 100\% \approx \mathbf{99.44\%}$$
     5. *Verdict:* **FAILS `NFR-02`!** (`99.44% < 99.5%`, and `140 min` exceeds the `126 min` [`2.1 hr`] monthly downtime budget by `14 minutes`.)

3. **Q3 (Acceptance Test Conversion — `Day 10` §9):** Write structured acceptance tests (`Precondition + Action + Expected Result`) for CaterPro `FR-05` (Double-Booking Prevention) and `FR-07` (`≥ 25%` Advance Gate).
   - **Solution:**
     - **`FR-05` (`TC-FR05-02` Negative):** *Precondition:* Large Kitchen Team (`LARGE-1`) is already `LOCKED` on `2027-02-14` for Booking A. *Action:* Sales Staff submits confirmation for Booking B (`250` guests, `≥ 25%` advance paid) on `2027-02-14`. *Expected Result:* System rejects confirmation (`HTTP 409 Conflict`), displays `"Large Kitchen Team already booked on 2027-02-14"`, leaves Booking B unconfirmed, and retains zero duplicate locks.
     - **`FR-07` (`TC-FR07-02` Negative Boundary):** *Precondition:* Provisional booking `totalAmount = ₹1,00,000`. *Action:* Record `₹24,999` (`24.999%`) payment and invoke `confirmBooking()`. *Expected Result:* Payment row is saved (`balanceDue = ₹75,001`), but state transition to `Confirmed` is blocked (`Provisional` retained) with message requiring `≥ 25%` (`₹25,000`) advance.

---

## 14. Source Traceability Log

| Concept / Fact Covered in Chapter 10 | Exact Source Document | Section / Page | Classification |
|---|---|---|---|
| FR & NFR definitions, 5 FR questions, 9 NFR categories, FR vs. NFR side-by-side | `Day_10_Functional_and_Non_Functional_Requirements_Student_Book.pdf` | §1–§4, pp. 1–3 | `[College-Sourced]` |
| Vague vs. verifiable examples, writing pattern, 7-item checklist, 7 categories beyond FR/NFR | `Day_10_Functional_and_Non_Functional_Requirements_Student_Book.pdf` | §5–§7, pp. 3–4 | `[College-Sourced]` |
| CEMS 8-req catalogue, Priority decision principle, Acceptance tests, 6 Common Mistakes | `Day_10_Functional_and_Non_Functional_Requirements_Student_Book.pdf` | §8–§10, pp. 4–5 | `[College-Sourced]` |
| CaterPro exact `11 FRs` (`FR-01`–`FR-11`) & `6 measurable NFRs` (`NFR-01`–`NFR-06`) + `FR-EXT-01` | `SWE PS 1.png`; `SWE PS 2.png`; `01_SRS_CaterPro.md` | §3.2–§3.3, §4, §7 | `[Case Study Mandate & SRS Baseline]` |
| Exact numeric SLA targets (`99.5%`, `≤5s`, `≤3 min`, `p95 ≤2.0s`) & guest/date/advance limits (`ASM-02..04`) | `01_SRS_CaterPro.md`; `ASSUMPTIONS_REGISTER.md` | `ASM-02`–`ASM-04` | `[Project SRS Target / Assumption]` |
